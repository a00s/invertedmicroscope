"""Export only measured locations as a triangle mesh, without hole filling."""
from pathlib import Path
import numpy as np
import json,struct

def geometry(disp,texture=None):
    y,x=np.where(np.isfinite(disp))
    z=disp[y,x].astype(np.float32)
    lookup=np.full(disp.shape,-1,int)
    lookup[y,x]=np.arange(len(x))
    i,j,k,l=lookup[:-1,:-1],lookup[1:,:-1],lookup[1:,1:],lookup[:-1,1:]
    tris=np.concatenate([np.stack(t,-1).reshape(-1,3) for t in ((i,j,k),(i,k,l))])
    tris=tris[(tris>=0).all(1)]
    tris=tris[np.ptp(z[tris],axis=1)<.7]
    pos=np.c_[x-275,265-y,z].astype('<f4')
    col=np.tile([.51,.835,.816],(len(x),1))
    return pos,tris.astype('<u4'),col

def export_glb(file,disp,texture=None,exaggeration=1):
    pos,tris,col=geometry(disp,texture)
    if not len(tris):raise ValueError('Sem malha')
    pos[:,2]*=exaggeration
    pos/=256
    gl={'asset':{'version':'2.0','generator':'MD500 · disparity'},'scene':0,
        'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':'Deslocamento relativo · Z relativo'}],
        'meshes':[{'primitives':[{'attributes':{'POSITION':0,'COLOR_0':1},'indices':2,'material':0}]}],
        'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.9},'extensions':{'KHR_materials_unlit':{}}}],
        'extensionsUsed':['KHR_materials_unlit'],'bufferViews':[],'accessors':[],
        'extras':{'warning':'Image displacement only, not physical geometry. No calibrated scale.','zScale':exaggeration}}
    blob=bytearray()
    for i,arr in enumerate((pos,(col**2.2).astype('<f4'),tris.ravel())):
        gl['bufferViews'].append(dict(buffer=0,byteOffset=len(blob),byteLength=arr.nbytes,target=34963 if i==2 else 34962))
        blob.extend(arr.tobytes())
        gl['accessors'].append(dict(bufferView=i,componentType=5125 if i==2 else 5126,count=len(arr),type='SCALAR' if i==2 else 'VEC3'))
    gl['accessors'][0].update(min=pos.min(0).tolist(),max=pos.max(0).tolist())
    gl['buffers']=[dict(byteLength=len(blob))]
    hdr=json.dumps(gl,ensure_ascii=False).encode()
    hdr+=b' '*(-len(hdr)%4)
    Path(file).write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(hdr)+len(blob),len(hdr),b'JSON')+hdr+struct.pack('<I4s',len(blob),b'BIN\0')+blob)
    return len(tris)
