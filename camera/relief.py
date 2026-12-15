"""Experimental angular disparity. Output units are image pixels, not length."""
from pathlib import Path
import numpy as np
from PIL import Image
import cv2 as cv
import json

def normalize(a):
    lo,hi=np.percentile(a,[2,98])
    return np.clip((a-lo)*255/max(.01,hi-lo),0,255).astype('uint8')

def load(folder,partial=False):
    if partial:
        records=[json.loads(line) for line in (folder/'logs/shots.jsonl').read_text().splitlines()]
    else: records=json.loads((folder/'acquisition.json').read_text())
    views,coords={},{}
    backgrounds={}
    for shot in records:
        if shot.get('rejected'):continue
        p=shot['pattern']
        k=p['label']
        if 'dark_label' in shot:backgrounds[k]=shot['dark_label']
        if p['k']!=1:coords[k]=[p['x'],p['y']]
        images=[]
        for f in shot['frames']:
            with Image.open(folder/f['path']) as im:
                images.append(np.asarray(im.crop(shot['roi']),np.float32))
        views[k]=np.mean(images,0)
    dark=(views['dark']+views.get('black',views['dark']))/2
    return {k:v-views.get(backgrounds.get(k),dark) for k,v in views.items()},coords

def gray(a):return a@np.array([.299,.587,.114],np.float32)

def local(a):
    # Local contrast normalization limits the effect of broad shading.
    a=cv.GaussianBlur(a,(0,0),1.25)
    hp=a-cv.GaussianBlur(a,(0,0),7)
    scale=np.sqrt(cv.GaussianBlur(hp**2,(0,0),9))
    return np.clip(128+48*hp/(scale+np.percentile(scale,65)*.3+1e-4),0,255).astype('uint8')

def match(ref,view,points):
    opts=dict(winSize=(23,23),maxLevel=2,criteria=(3,30,.01))
    q,st,_=cv.calcOpticalFlowPyrLK(ref,view,points,None,**opts)
    rev,valid,_=cv.calcOpticalFlowPyrLK(view,ref,q,None,**opts)
    ok=(st.ravel()>0)&(valid.ravel()>0)&(np.linalg.norm(rev-points,axis=1)<1)
    ok&=(np.linalg.norm(q-points,axis=1)<30)&(q.min(1)>11)&(q<np.array(view.shape[::-1])-12).all(1)
    for i in np.flatnonzero(ok):
        a,b=[cv.getRectSubPix(im,(19,19),tuple(pt)).astype('float32') for im,pt in [(ref,points[i]),(view,q[i])]]
        a-=a.mean();b-=b.mean()
        ok[i]=np.sum(a*b)>.65*np.linalg.norm(a)*np.linalg.norm(b)
    return np.where(ok[:,None],q-points,np.nan)

def tracks(views):
    ref=local(gray(views['center']))
    pts=cv.goodFeaturesToTrack(ref,2500,.018,6,blockSize=9)
    if pts is None:raise ValueError('Sem textura')
    pts=pts.reshape(-1,2)
    pts=pts[(pts.min(1)>12)&(pts<np.array(ref.shape[::-1])-13).all(1)]
    flows={k:match(ref,local(gray(v)),pts) for k,v in views.items() if k.startswith(('p','check','center','end'))}
    return pts,flows

def fit(pts,flows,coords):
    # Fit a per-landmark Jacobian using opposite pairs, with a second radius held out.
    def pairs(radius):
        differences=[]; axes=[]
        for j in range(4):
            k,f=f'p{radius}_{j}',f'p{radius}_{j+4}'
            differences.append((flows[k]-flows[f])/2)
            axes.append((np.array(coords[k])-coords[f])/2)
        return np.array(axes)/4,np.array(differences).transpose(1,0,2)
    axes,d=pairs(4)
    inner,e=pairs(2)
    J=[];idx=[];errors=[]
    for i,row in enumerate(d):
        ok=np.isfinite(row[:,0])
        if ok.sum()<3:continue
        model=np.linalg.lstsq(axes[ok],row[ok],rcond=None)[0]
        err=np.linalg.norm(axes[ok]@model-row[ok],axis=1)
        if err.max()>1.4:continue
        J.append(model);idx.append(i);errors.append(err.max())
    if len(idx)<5:raise ValueError('Poucas correspondências consistentes')
    J=np.array(J); idx=np.array(idx)
    # Closest orthogonal map to the principal shared response. Sign arbitrary.
    _,sing,v=np.linalg.svd(J.reshape(len(J),4),full_matrices=False)
    u,_,vt=np.linalg.svd(v[0].reshape(2,2))
    basis=u@vt
    if basis.flat[np.argmax(abs(basis))]<0:basis=-basis
    slope=np.sum(J*basis,axis=(1,2))/2
    residual=np.linalg.norm(J-slope[:,None,None]*basis,axis=(1,2))
    delta=e[idx]-(inner@basis)[None,:,:]*slope[:,None,None]
    ref=np.linalg.norm(delta,axis=2)
    repeated=np.array([np.linalg.norm(flows['check'+str(j)]-flows['p4_'+str(j)],axis=1)[idx] for j in (0,2,4,6)]).T
    drift=np.linalg.norm(flows['end'][idx],axis=1)
    good=(residual<1.6)&(drift<1.5)&((ref<1.2).sum(1)>=2)&((repeated<1.5).sum(1)>=2)
    report=dict(features=len(pts),paired=len(idx),accepted=int(good.sum()),basis=basis.tolist(),
        shared_fraction=float(sing[0]**2/(sing**2).sum()),median_drift_px=float(np.nanmedian(drift)),
        repeat_error_px=float(np.nanmedian(repeated)),inner_error_px=float(np.nanmedian(ref)))
    if good.any():report['percentiles_px']=np.percentile(slope[good],[5,50,95]).tolist()
    return np.c_[pts[idx[good]],slope[good],residual[good]],report

def volume(views,coords,basis):
    # Shift-and-add refocusing and independent patch correlation tests.
    keys=[f'p4_{j}' for j in range(8)]+[f'p2_{j}' for j in range(8)]+[f'check{j}' for j in (0,2,4,6)]
    offsets=(np.array([coords[k] for k in keys])-coords['center'])@basis/4
    def box(a):return cv.boxFilter(a,-1,(19,19))
    def standard(a):
        v=cv.GaussianBlur(gray(a),(0,0),1.4)
        v-=box(v)
        return v/np.sqrt(box(v*v)+.06)
    center=standard(views['center'])
    h,w=center.shape
    src=[standard(views[k]) for k in keys]
    zs=np.arange(-18,19)
    def warp(a,d):
        return cv.warpAffine(a,np.float32([[1,0,-d[0]],[0,1,-d[1]]]),(w,h),borderMode=cv.BORDER_REFLECT)
    for_z=[]; scores=[]
    for z in zs:
        shifted=np.array([warp(a,d*z) for a,d in zip(src,offsets)])
        avg=shifted[:16].mean(0)
        for_z.append(avg)
        scores.append([box(center*g.mean(0)) for g in (shifted[:8],shifted[8:16],shifted[16:])])
    scores=np.asarray(scores)
    best=scores.argmax(0)
    peaks=scores.max(0)
    confidence=scores[:,0].max(0)
    margin=confidence-np.max(np.where(abs(np.arange(len(zs))[:,None,None]-best[0])>3,scores[:,0],-2),0)
    valid=(confidence>.48)&(peaks[1]>.45)&(peaks[2]>.42)&(margin>.09)
    valid&=(abs(best[0]-best[1])<=2)&(abs(best[0]-best[2])<=2)&(np.abs(zs[best[0]])<17)
    valid[:30]=False;valid[-30:]=False;valid[:,:30]=False;valid[:,-30:]=False
    valid&=cv.boxFilter(valid.astype('float32'),-1,(7,7))>.55
    # Reject local motion or contrast changes across repeated central exposures.
    ref=local(gray(views['center']))
    for k in ('center4','center2','end'):
        candidate=local(gray(views[k]))
        flow=cv.calcOpticalFlowFarneback(ref,candidate,None,.5,3,21,4,7,1.5,0)
        valid&=np.linalg.norm(flow,axis=2)<1.5
        a,b=ref.astype('float32')-128,candidate.astype('float32')-128
        valid&=box(a*b)>.60*np.sqrt(box(a*a)*box(b*b)+1e-6)
    return zs,np.asarray(for_z),scores,np.where(valid,zs[best[0]],np.nan),confidence


def align(views):
    ref=local(gray(views['center']))
    pts=cv.goodFeaturesToTrack(ref,1500,.02,6,blockSize=9).reshape(-1,2)
    keys=list(views)
    anchors={'center':[0.,0.]}
    for key in ('center4','center2','end'):
        flow=match(ref,local(gray(views[key])),pts)
        if np.isfinite(flow[:,0]).sum()<30:raise ValueError('Referência de deriva inconsistente')
        anchors[key]=np.nanmedian(flow,0).tolist()
    positions=[keys.index(k) for k in anchors]
    corrected={}
    for i,k in enumerate(keys):
        dx,dy=[np.interp(i,positions,vals) for vals in zip(*anchors.values())]
        corrected[k]=cv.warpAffine(views[k],np.float32([[1,0,-dx],[0,1,-dy]]),ref.shape[::-1],borderMode=cv.BORDER_REFLECT)
    return corrected,anchors

def analyze(folder,out):
    v,c=load(folder)
    v,anchors=align(v)
    pts,flows=tracks(v)
    marks,report=fit(pts,flows,c)
    report['drift']=anchors
    if report['shared_fraction']<.7:raise ValueError('Respostas sem direção comum')
    z,stack,scores,disp,confidence=volume(v,c,np.asarray(report['basis']))
    report['coverage']=float(np.isfinite(disp).mean())
    print(report,flush=True)
    (out/'report.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed(out/'volume.npz',z=z,stack=stack,scores=scores,disp=disp,confidence=confidence,marks=marks)
    return v,report

if __name__=='__main__':
    import sys
    d=Path(sys.argv[1])
    out=d/'reconstruction'/'angular-v2'
    out.mkdir(exist_ok=True)
    analyze(d,out)
