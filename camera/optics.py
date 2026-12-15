import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import Delaunay

def geometry(x,y,c):
    dx=(x-c['cx'])*c['pitch']
    dy=(y-c['cy'])*c.get('pitchY',c['pitch'])
    if c['h']<=0: return dict(mm=[dx,dy])
    a=np.arctan2(np.hypot(dx,dy),c['h'])
    return dict(mm=[dx,dy],theta=float(np.degrees(a)),phi=float(np.degrees(np.arctan2(dy,dx))),
        NA=float(c['index']*np.sin(a)),limit_mm=float(c['h']*np.tan(np.arcsin(c['na']/c['index']))))

def fit_center(samples):
    points=np.array(samples,float)
    xy=points[:,:2]
    z=points[:,2]
    lo,hi=np.percentile(z,[5,95])
    if hi-lo<2: raise ValueError('Sinal insuficiente para detectar a borda')
    mid=(hi+lo)/2
    edges=set()
    for a,b,c in Delaunay(xy).simplices:
        for i,j in [(a,b),(b,c),(a,c)]:
            if (z[i]>mid)!=(z[j]>mid): edges.add(tuple(sorted((i,j))))
    boundary=np.array([xy[i]+(xy[j]-xy[i])*(mid-z[i])/(z[j]-z[i]) for i,j in edges])
    if len(boundary)<10: raise ValueError('Borda insuficiente')
    def err(q): return np.linalg.norm(boundary-q[:2],axis=1)-q[2]
    fit=least_squares(err,[*boundary.mean(0),100],loss='soft_l1',f_scale=3)
    x,y,r=fit.x
    angles=np.arctan2(*(boundary-[x,y]).T)
    gap=np.diff(np.sort(np.r_[angles,angles+2*np.pi])).max()
    rms=np.sqrt(np.mean(fit.fun**2))
    if gap>2.6 or rms>r*.17 or not 0<r<350 or np.linalg.cond(fit.jac)>8:
        raise ValueError('Cobertura ou circularidade insuficiente. Confira o mapa e ajuste manualmente.')
    return dict(cx=x,cy=y,radius=r,rms=rms,coverage=360-np.degrees(gap),boundary=boundary.tolist())

def orientation(source,response):
    a,b=np.asarray(source,float),np.asarray(response,float)
    coeff,_,rank,_=np.linalg.lstsq(np.c_[a,np.ones(len(a))],b,rcond=None)
    M=coeff[:2].T
    pred=a@M.T+coeff[2]
    rms=np.sqrt(np.mean(np.sum((b-pred)**2,axis=1)))
    scale=np.linalg.norm(M,axis=0)
    if rank<3 or np.linalg.cond(M)>5 or rms>.2*np.linalg.norm(b-b.mean(0),axis=1).mean():
        raise ValueError('Resposta direcional inconsistente')
    return dict(M=M.tolist(),inverse=np.linalg.inv(M).tolist(),offset=coeff[2].tolist(),
        rotation=np.degrees(np.arctan2(M[1,0],M[0,0]))%360,mirror=bool(np.linalg.det(M)<0),
        scale=scale.tolist(),condition=np.linalg.cond(M),residual=rms,
        orthogonality_error=np.degrees(np.arccos(np.clip(M[:,0]@M[:,1]/scale.prod(),-1,1)))-90)

def displacement(a,b):
    # Phase correlation, source reference a and shifted image b
    window=np.outer(np.hanning(a.shape[0]),np.hanning(a.shape[1]))
    def fft(x): return np.fft.rfft2((x-x.mean())*window)
    f=fft(b)*fft(a).conj()
    corr=np.fft.irfft2(f/(abs(f)+1e-8),s=a.shape,axes=(0,1))
    pos=np.array(np.unravel_index(corr.argmax(),a.shape))
    shift=(pos+np.array(a.shape)//2)%a.shape-np.array(a.shape)//2
    return shift[::-1].tolist(),float(corr.max()/(corr.std()+1e-9))

def dpc(images,dark,flats=None):
    raw=np.asarray(images,dtype=np.float32)
    bg=np.asarray(dark,dtype=np.float32)
    v=raw-bg
    valid=(raw.max(0)<250)&(v.min(0)>2)
    if flats is not None:
        norm=np.asarray(flats,dtype=np.float32)-bg
        valid &= (norm.min(0)>2)&(np.max(flats,axis=0)<250)
        v/=np.maximum(norm,1)
    else:
        v/=np.maximum(np.mean(v,axis=(1,2),keepdims=True),1)
    l,r,t,b=v
    x=np.where(valid,(r-l)/(r+l+1e-7),np.nan)
    y=np.where(valid,(t-b)/(t+b+1e-7),np.nan)
    return dict(horizontal=x,vertical=y,magnitude=np.hypot(x,y),direction=np.arctan2(y,x),valid=valid)

def profile_levels(profile,noise):
    # Relative contrast across all sampled positions of one axis at one exposure.
    values=np.asarray(profile,float)[:,1]
    if len(values)<5 or not np.isfinite(values).all(): raise ValueError('Perfil incompleto')
    low,high=np.percentile(values,[10,90])
    amplitude=high-low
    if amplitude<=4*noise:
        raise ValueError('Contraste da linha indistinguível do ruído')
    return dict(low=float(low),high=float(high),threshold=float((low+high)/2),
                signal=float(amplitude),noise=float(noise))

def line_center(profile,noise):
    x,y=np.array(sorted(profile),float).T
    levels=profile_levels(profile,noise)
    threshold=levels['threshold']
    if (y>=threshold).sum()<2: raise ValueError('Pico isolado na linha')
    crossings=np.where(np.diff((y>=threshold).astype(int)))[0]
    if len(crossings)!=2 or y[0]>=threshold or y[-1]>=threshold:
        raise ValueError('Duas bordas não identificadas')
    ends=[float(x[j]+(threshold-y[j])*(x[j+1]-x[j])/(y[j+1]-y[j])) for j in crossings]
    return dict(center=sum(ends)/2,width=ends[1]-ends[0],edges=ends,**levels)
