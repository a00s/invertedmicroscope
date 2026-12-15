"""Cross-check matched directional images without merging raw colour channels."""
import warnings
import numpy as np
from cell_map import translate,track,hp,estimate,score_group

ROI=np.s_[110:414,110:450]

def independent(ref,images,keys):
    """Align the central anchors of each colour before measuring its view offsets."""
    fields={k:hp(images[k]) for k in keys}
    centers=[keys[0],keys[-1]]
    anchors=np.array([track(ref,fields[k]) for k in centers])
    if anchors[:,2].min()<.45:
        raise ValueError(f'Centro incompatível em {keys[0]}')
    base=np.mean([translate(fields[k],*anchor[:2]) for k,anchor in zip(centers,anchors)],0)
    drift={k:xy for k,xy in zip(keys,np.linspace(anchors[0,:2],anchors[1,:2],len(keys)))}
    offsets={k:track(base,val) for k,val in fields.items()}
    for k in keys[1:-1]:
        if np.linalg.norm(np.array(offsets[k][:2])-drift[k])<6 or offsets[k][2]<.28:
            raise ValueError('Pouca textura em '+k)
    fit=estimate(score_group(base,fields,offsets,keys[1:-1],drift))
    fused=np.median([translate(fields[k],*offsets[k][:2]) for k in keys],axis=0)
    return fit,offsets,base,fused

def consensus(fits,threshold=3):
    z,s,m=np.array(fits).transpose(1,0,2,3)
    useful=(s>.55)&(m>.045)&(abs(z)<9.5)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        med=np.nanmedian(np.where(useful,z,np.nan),axis=0)
        agree=useful&(abs(z-med)<=1.25)
        value=np.nanmedian(np.where(agree,z,np.nan),axis=0)
    return np.where(agree.sum(0)>=threshold,value,np.nan),agree

def keys(prefix):
    return [prefix+'Ref']+[prefix+str(i)+tag for i in range(4) for tag in 'ab']+[prefix+'End']

def spectrum(ref,extra):
    result={}
    for color in 'GRB':
        result[color]=independent(ref,extra,[color+str(i) for i in range(6)])
    for name in ('needle2','needle3','blue_oblique','blue_middle','blue_single','vertical','horizontal'):
        if name+'End' in extra:result[name]=independent(ref,extra,keys(name))
    return result

def validate(ref,extra,disp,mask):
    import cv2 as cv
    measurements=spectrum(ref,extra)
    a=disp[ROI]
    maps={}
    summary={}
    for name,(fit,offsets,base,fused) in measurements.items():
        z,agree=consensus([fit],threshold=1)
        valid=mask[ROI]&np.isfinite(z)
        both=valid&np.isfinite(a)
        delta=abs(z[both]-a[both])
        summary[name]=dict(covered=int(valid.sum()),overlap=int(both.sum()),
            median_error=float(np.median(delta)) if len(delta) else None,
            within=int((delta<=1.25).sum()),shifts=offsets)
    def register(name,z):
        valid=np.isfinite(z)&mask[ROI]
        valid&=cv.boxFilter(valid.astype(np.float32),-1,(7,7))>.65
        full=np.full(mask.shape,np.nan)
        full[ROI][valid]=z[valid]
        maps[name]=full
    if 'needle3' in measurements:
        local=[measurements[k][0] for k in ('G','needle2','needle3')]
        z,agree=consensus(local,threshold=3)
        register('Verde · segunda série',z)
    if 'blue_single' in measurements:
        checks=[measurements[k][0] for k in ('B','blue_oblique','blue_middle','blue_single')]
        z,agree=consensus(checks,threshold=3)
        register('Azul · independente',z)
        confirmed=(abs(z-a)<=1.25)&np.isfinite(a)
        register('Acordo verde e azul',np.where(confirmed,a,np.nan))
    if 'vertical' in measurements and 'horizontal' in measurements:
        lines=[measurements[k][0] for k in ('vertical','horizontal','G')]
        z,agree=consensus(lines,threshold=3)
        register('Verde · luz lateral',z)
    if 'Verde · luz lateral' in maps and 'Azul · independente' in maps:
        # Do not count the green/blue intersection as a separate observation.
        layers=np.stack([disp,maps['Verde · segunda série'],maps['Azul · independente'],maps['Verde · luz lateral']])
        for name,field in combine_maps(layers).items():
            register(name,field[ROI])
    return measurements,summary,maps

def combine_maps(layers):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        spread=np.nanmax(layers,axis=0)-np.nanmin(layers,axis=0)
        median=np.nanmedian(layers,axis=0)
    count=np.isfinite(layers).sum(0)
    return {name:np.where((count>=n)&(spread<=1.25),median,np.nan)
            for name,n in [('Concordância · 2 ou mais',2),('União exploratória',1)]}
