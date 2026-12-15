"""Generate local self-contained report for a completed angular stack."""
from pathlib import Path
import base64,io,json
from relief import load,align,gray,normalize
from optics import dpc
import numpy as np
import cv2 as cv
from PIL import Image

def png(arr):
    b=io.BytesIO()
    Image.fromarray(arr.astype('uint8')).save(b,'PNG')
    return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()

def generate(folder,failure=None):
    out=folder/'reconstruction/angular-v2'
    if failure:
        s=dict(disp=np.empty((0,0)),stack=[],marks=np.empty((0,4)))
        rep=dict(failure=failure)
        (out/'report.json').write_text(json.dumps(rep))
    else:
        s=np.load(out/'volume.npz')
        rep=json.loads((out/'report.json').read_text())
    m=json.loads((folder/'metadata.json').read_text())
    v=load(folder)[0]
    if not failure:v,_=align(v)
    imgs={}
    for k in ('center','center4','center2','end','ring','left','right','top','bottom','white','red','green','blue','cyan','magenta','yellow'):
        if k not in v:continue
        a=v[k]
        if k in ('white','red','green','blue','cyan','magenta','yellow'):
            imgs[k]=png(np.clip(a*255/max(1,np.percentile(a,99.8)),0,255))
        else: imgs[k]=png(normalize(gray(a)))
    for i in range(8):
        imgs['p'+str(i)]=png(normalize(gray(v['p4_'+str(i)])))
    # Compare as acquired, without inferring any axial coordinates.
    avg=np.mean([gray(v[k]) for k in ('center','center4','center2','end')],0)
    imgs['average']=png(normalize(cv.GaussianBlur(avg,(0,0),1.6)))
    for axis,i,j in [('pairX',0,4),('pairY',2,6)]:
        a,b=[gray(v['p2_'+str(n)]) for n in (i,j)]
        a=a/max(.01,a.mean())
        b=b/max(.01,b.mean())
        diff=(a-b)/np.maximum(.05,a+b)
        imgs[axis]=png(normalize(cv.GaussianBlur(diff,(0,0),2)))
    outline=folder/'contour.json'
    if 'left' in v:
        raw=[gray(v[k]) for k in ('left','right','top','bottom')]
        comp=dpc(raw,0)
        np.savez_compressed(out/'directional.npz',**comp)
        for k in ('horizontal','vertical','magnitude'):
            a=comp[k]
            if k=='magnitude':imgs[k]=png(np.nan_to_num(np.clip(a*400,0,255)))
            else:
                t=np.nan_to_num(a).clip(-.6,.6)/.6
                rgb=np.stack([119+120*t,125-75*abs(t),125-120*t],axis=2)
                rgb[~comp['valid']]=0
                imgs[k]=png(rgb)
    disp=s['disp']
    y,x=np.where(np.isfinite(disp))
    pts=np.c_[x,y,disp[y,x]].astype(int).tolist()
    focus=[png(np.clip(128+57*a,0,255)) for a in s['stack']]
    shots=json.loads((folder/'acquisition.json').read_text())
    clipped=[shot['pattern']['label'] for shot in shots
             if not shot.get('rejected') and any(frame.get('clipped',0)>=.01 for frame in shot['frames'])]
    exposures={shot['pattern']['label']:shot['controls']['exposure']/10
               for shot in shots if not shot.get('rejected')}
    data=dict(outline=json.loads(outline.read_text()) if outline.exists() else None,exposures=exposures,clipped=clipped,id=folder.name,imgs=imgs,planes=focus,points=pts,report=rep,
        setup=m['controls'],roi=m['config'],marks=s['marks'].round(2).tolist())
    page=Path(__file__).with_name('volume.html').read_text().replace('/*DATA*/',json.dumps(data,separators=(',',':')).replace('<','\\u003c'))
    (out/'index.html').write_text(page)
    print(out,len(page))
if __name__=='__main__':
    import sys
    for name in sys.argv[1:]:generate(Path(name))
