"""Empirical relative disparity for a marked ROI. No axial calibration."""
from pathlib import Path
import cv2 as cv
import json
import numpy as np
from scipy.interpolate import splprep,splev

def read_frames(folder):
    records=json.loads((folder/'acquisition.json').read_text())
    out={}
    for s in records:
        if s.get('rejected'):continue
        k=s['pattern']['label']
        x,y,X,Y=s['roi']
        # The spectrum test keeps each emitter separate, including its dark.
        group=s.get('dark_label','').removeprefix('dark_')
        channel=0 if group.startswith('blue_') else {'channelR':2,'channelB':0}.get(group,1)
        a=np.array([cv.imread(str(folder/f['path']))[y:Y,x:X,channel] for f in s['frames']],np.float32)
        out[k]=a.mean(0)
    return {s['pattern']['label']:out[s['pattern']['label']]-(
        out[s['dark_label']] if s.get('dark_label') else (out['dark']+out['black'])/2)
        for s in records if not s.get('rejected') and s['pattern']['k']!=1}

def blur(a,s):return cv.GaussianBlur(a,(0,0),s)
def hp(a):
    smooth=blur(a,2)
    return (smooth+3)/np.maximum(3,blur(smooth,18)+3)-1

def track(ref,a):
    # A displacement of 75 pixels is allowed in either direction.
    score=cv.matchTemplate(a[67:469,67:469],ref[142:394,142:394],cv.TM_CCOEFF_NORMED)
    _,best,_,(x,y)=cv.minMaxLoc(score)
    def sub(v):
        l,m,r=v
        return float(.5*(l-r)/(l-2*m+r+1e-10))
    if min(x,y,150-x,150-y)<1:raise ValueError('Deslocamento fora do intervalo')
    return (x-75+sub(score[y,x-1:x+2]),y-75+sub(score[y-1:y+2,x]),best)

def translate(a,dx,dy):
    return cv.warpAffine(a,np.float32([[1,0,-dx],[0,1,-dy]]),a.shape[::-1],borderMode=cv.BORDER_REFLECT)

def outline(xy):
    tck,_=splprep(np.array(xy+[xy[0]]).T,s=0,per=True)
    path=np.array(splev(np.arange(512)/512,tck)).T
    return cv.fillPoly(np.zeros((512,512),np.uint8),[np.rint(path).astype(np.int32)],1).astype(bool),path

def score_group(ref,views,offsets,keys,drift,span=41):
    """Residual shifts in image px at a 24 px baseline. Mean of local NCCs."""
    def box(a):return cv.boxFilter(a,-1,(span,span))
    window=np.s_[110:414,110:450]
    a=ref[window]
    u=box(a)
    var=np.maximum(0,box(a*a)-u*u)
    curves=np.zeros((21,*a.shape),np.float32)
    for k in keys:
        x,y,_=offsets[k]
        dx,dy=drift[k]
        for j,r in enumerate(range(-10,11)):
            b=translate(views[k],x+(x-dx)*r/24,y+(y-dy)*r/24)[window]
            m=box(b)
            denom=np.sqrt(var*np.maximum(0,box(b*b)-m*m)+1e-10)
            curves[j]+=(box(a*b)-u*m)/denom
    return curves/len(keys)

def estimate(curve):
    best=curve.argmax(0)
    yy,xx=np.indices(best.shape)
    m=curve[best,yy,xx]
    l=curve[np.maximum(0,best-1),yy,xx]
    r=curve[np.minimum(20,best+1),yy,xx]
    z=best-10+np.clip(.5*(l-r)/np.minimum(l-2*m+r,-1e-6),-.5,.5)
    margin=m-np.max(np.where(abs(np.arange(21)[:,None,None]-best)>3,curve,-2),0)
    return z,m,margin

def analyze(a,mask,extra=None):
    ref=hp(a['center'])
    v={k:hp(b) for k,b in a.items()}
    offsets={k:track(ref,b) for k,b in v.items()}
    central=['center','center4','center2','end']
    avg=np.mean([translate(a[k],*offsets[k][:2]) for k in central],0)
    ref=hp(avg)
    if extra:
        for k,b in extra.items():
            if k.startswith(('zero','s1_','s2_','oblique','middle')):
                v[k]=hp(b)
                offsets[k]=track(ref,v[k])
    groups=[[f'p2_{i}' for i in idx] for idx in ((0,2,4,6),(1,3,5,7))]
    groups+=[[f'p4_{i}' for i in (0,2,4,6)],[f'check{i}' for i in (0,2,4,6)]]
    if extra:groups+=[[f's2_{i}' for i in range(4)],[f's1_{i}' for i in range(8)]]
    expanded=extra and 'middleEnd' in extra
    if expanded:
        groups+=[[f's2_{i}' for i in range(4,8)]]
        for direction in ('oblique','middle'):
            groups.append([direction+str(i)+suffix for i in range(4) for suffix in 'ab'])
    # Interpolate time drift between the bracketing central shots of each run.
    drift={}
    def anchors(keys,centers):
        positions=[keys.index(k) for k in centers]
        for i,k in enumerate(keys):
            drift[k]=[float(np.interp(i,positions,[offsets[t][axis] for t in centers])) for axis in (0,1)]
    anchors(list(a),central)
    if extra:
        anchors([k for k in extra if k.startswith(('zero','s1_','s2_'))],['zero','zero1','zero2'])
    if expanded:
        for name in ('oblique','middle'):
            anchors([k for k in extra if k.startswith(name)],[name+'Ref',name+'End'])
    fits=[]
    for group in groups:
        fits.append(estimate(score_group(ref,v,offsets,group,drift)))
    roi=np.s_[110:414,110:450]
    cell=mask[roi]
    z,score,margin=np.array(fits).transpose(1,0,2,3)
    good=(score>.55)&(margin>.045)&(abs(z)<9.5)
    for i in range(len(groups)):
        q=cell&good[i]
        print(groups[i][0],round(q.sum()/cell.sum(),3),np.percentile(z[i,q],[5,50,95]) if q.any() else '-')
    # Only retain regions consistent across disjoint sets of light sources.
    # Compare cardinal sources at the two different radii AND the repeat.
    valid=good[0]&good[2]&good[3]&cell
    valid &= (abs(z[0]-z[2])<=2)&(abs(z[2]-z[3])<=1)
    if extra:
        # Independently check the same baseline with a single emitter,
        # then use a third direction set for a cross-check.
        valid=good[0]&good[4]&(abs(z[4]-z[0])<=2)&cell
        valid &= ((good[2]&good[3]&(abs(z[0]-z[2])<=2)&(abs(z[2]-z[3])<=1)) |
                  (good[1]&(abs(z[0]-z[1])<=2)))
    if expanded:
        # Require three independent angular samplings, including a single
        # emitter and at least one multi-emitter probe at intermediate radius.
        zsets=z[[0,4,6,7,8]]
        usable=good[[0,4,6,7,8]]
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',RuntimeWarning)
            consensus=np.nanmedian(np.where(usable,zsets,np.nan),axis=0)
            agree=usable&(abs(zsets-consensus)<=1.25)
            median=np.nanmedian(np.where(agree,zsets,np.nan),axis=0)
        valid=cell&(agree.sum(0)>=3)&agree[1:3].any(0)&agree[3:].any(0)
    valid &= cv.boxFilter(valid.astype(np.float32),-1,(7,7))>.65
    disp=np.full(mask.shape,np.nan)
    disp[roi][valid]=(median if expanded else np.mean(z[[0,4] if extra else [0,2]],axis=0))[valid]
    print('coverage',valid.sum(),cell.sum(),np.percentile(disp[np.isfinite(disp)],[5,50,95]) if valid.any() else '-')
    return avg,disp,offsets,z,score,margin

def pack(a):
    import base64
    return base64.b64encode(cv.imencode('.png',a)[1]).decode()

def stretch(a):
    lo,hi=np.percentile(a,[.5,99.5])
    return np.uint8(np.clip((a-lo)*255/max(.01,hi-lo),0,255))

def publish(folder,v,ring,extra=None):
    out=folder/'reconstruction'/'explore'
    out.mkdir(exist_ok=True,parents=True)
    mask,path=outline(json.loads((folder/'outline.json').read_text()))
    avg,disp,o,z,score,margin=analyze(v,mask,extra)
    views={'Média central':stretch(blur(avg,1.35)),'Contraste local':stretch(hp(avg))}
    for k in ('center','center4','center2','end'):
        views['Referência '+str(len(views)-1)]=stretch(blur(v[k],1.35))
    for k in ['p2_0','p2_4','p2_2','p2_6']:
        views['Fonte '+k]=stretch(hp(v[k]))
    for k,a in ring.items():
        if k.startswith('ring'):views['Anel · '+k[4:]+' px']=stretch(blur(a,1.65))
    if extra:
        views['Ponto central']=stretch(hp(extra['zero']))
        if 'middleEnd' in extra:
            keys=[k for k in o if k.startswith(('p2_','oblique','middle')) and not k.endswith(('Ref','End'))]
            aligned=[translate(hp((v if k in v else extra)[k]),*o[k][:2]) for k in keys]
            views['Síntese · 24 direções']=stretch(np.median(aligned,axis=0))
            for k in ('oblique0a','oblique0b','middle0a','middle0b','middle1a','middle1b'):
                views['Incidência · '+k]=stretch(hp(extra[k]))
    if extra:
        for r in (5,6,8):
            keys=[f'sector{r}_{i}' for i in range(4)]
            if not all(k in extra for k in keys):continue
            for i,k in enumerate(keys):
                views[f'Setor {r} · {90*i}°']=stretch(blur(extra[k],1.6))
            for idx,axis in enumerate('XY'):
                u,w=(blur(extra[keys[j]],2) for j in (idx,idx+2))
                views[f'Setor {r} · diferença {axis}']=stretch((u-w)/np.maximum(8,u+w))
        for color,name in [('G','Verde'),('R','Vermelho'),('B','Azul')]:
            if color+'5' not in extra:continue
            for j,axis in enumerate(['centro','+X','−X','+Y','−Y','final']):
                views[name+' · '+axis]=stretch(hp(extra[color+str(j)]))
    layers={'Verde · principal':disp}
    textures={'Verde · principal':views.get('Síntese · 24 direções',views['Média central'])}
    if extra and 'B5' in extra:
        from cell_check import validate
        checks,metrics,maps=validate(hp(avg),extra,disp,mask)
        layers.update(maps)
        (out/'quality.json').write_text(json.dumps(metrics,indent=2))
        for name,tag in [('G','Verde'),('R','Vermelho'),('B','Azul')]:
            views[tag+' · alinhado']=stretch(checks[name][2])
        for name,tag in [('needle2','Verde · pontual 2'),('needle3','Verde · pontual 3'),
                         ('blue_oblique','Azul · oblíqua'),('blue_middle','Azul · intermediária'),('blue_single','Azul · pontual'),('vertical','Linha vertical'),('horizontal','Linha horizontal')]:
            if name in checks:views[tag]=stretch(checks[name][3])
        if 'horizontal' in checks and 'vertical' in checks:
            image=stretch((checks['horizontal'][3]+checks['vertical'][3])/2)
            views['Linhas · síntese']=image
            textures['Verde · luz lateral']=image
        if 'blue_single' in checks:
            image=stretch(np.median([checks[k][3] for k in ('blue_oblique','blue_middle','blue_single')],axis=0))
            views['Azul · síntese']=image
            textures['Azul · independente']=image
        if 'needle3' in checks:
            textures['Verde · segunda série']=views['Verde · pontual 2']
    n=int(np.isfinite(disp).sum())
    cap=json.loads((folder/'metadata.json').read_text())['config']
    data=dict(id=folder.name,version=__import__('time').time_ns()//1000000,
              count=n,total=int(mask.sum()),outline=path.round(1).tolist(),
              views={k:pack(a) for k,a in views.items()},spot=[cap['target']['x']-cap['left'],cap['target']['y']-cap['top']],
              points=[[int(x),int(y),round(float(disp[y,x]),2)] for y,x in zip(*np.where(np.isfinite(disp)))],
              extra=bool(extra),target=cap['target'],source=[round(cap['cx']),round(cap['cy'])])
    data['method']='Ajuste global até 75 px. Deslocamento residual para referência de 24 px. Comparação das quatro direções cardinais a 2 px com disco e ponto único, confirmada por diagonais ou por ângulos a 4 px repetidos.'
    if extra and 'middleEnd' in extra:
        data['method']='Ajuste global até 75 px. Deslocamento residual normalizado a uma referência de 24 px. Cada ponto deve concordar em ao menos 3 de 5 grupos, incluindo um emissor isolado e iluminação oblíqua ou intermediária. Correlação média acima de 0,55 e diferença máxima de 1,25 px em relação à mediana. Pode haver erro sistemático comum entre as séries.'
    from cell_mesh import export_glb
    tx=views.get('Síntese · 24 direções',views['Média central'])
    data['triangles']=export_glb(out/'disparidade.glb',disp,tx)
    data['layers']={}
    for i,(name,field) in enumerate(layers.items()):
        yy,xx=np.where(np.isfinite(field))
        texture=textures.get(name,tx)
        file='disparidade.glb' if i==0 else f'mapa-{i}.glb'
        if i and len(xx)>3:export_glb(out/file,field,texture)
        data['layers'][name]=dict(points=[[int(x),int(y),round(float(field[y,x]),2)] for y,x in zip(yy,xx)] if i else None,
                                 file=file)
        cv.imwrite(str(out/f'textura-{i}.png'),texture)
    np.savez_compressed(out/'layers.npz',**layers)
    cv.imwrite(str(out/'media.png'),views['Média central'])
    cv.imwrite(str(out/'sintese.png'),tx)
    np.savez_compressed(out/'analysis.npz',disp=disp,z=z,score=score,margin=margin,avg=avg,mask=mask)
    (out/'offsets.json').write_text(json.dumps(o,indent=2))
    tmp=out/'live.tmp'
    tmp.write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
    tmp.replace(out/'live.json')
    stamp=out/'version.tmp'
    stamp.write_text(str(data['version']))
    stamp.replace(out/'version.json')
    (out/'index.html').write_text(Path(__file__).with_name('explore.html').read_text())
    return data

if __name__=='__main__':
    import sys
    d=Path(sys.argv[1])
    other={}
    for folder in sys.argv[2:]:
        other.update(read_frames(Path(folder)))
    publish(d,read_frames(d),other,other or None)
