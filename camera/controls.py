import os,fcntl,struct
from contextlib import contextmanager

ids=dict(auto=0x9a0901,exposure=0x9a0902,dynamic=0x9a0903,awb=0x98090c,wb=0x98091a,gain=0x980913,backlight=0x98091c)
def controls(device,values=None):
    fd=os.open(device,os.O_RDWR)
    try:
        for key,v in (values or {}).items():
            fcntl.ioctl(fd,0xc008561c,struct.pack('Ii',ids[key],int(v)))
        return {k:struct.unpack('Ii',fcntl.ioctl(fd,0xc008561b,struct.pack('Ii',v,0)))[1] for k,v in ids.items()}
    finally: os.close(fd)

@contextmanager
def locked(device,p):
    old=controls(device)
    try:
        cfg=dict(auto=1,dynamic=0,awb=0,backlight=0,exposure=int(p.get('exposure',old['exposure'])),gain=int(p.get('gain',old['gain'])),wb=old['wb'])
        actual=controls(device,cfg)
        if cfg!=actual: raise ValueError(f'Controles divergentes {actual}')
        yield actual
    finally:
        controls(device,dict(auto=1,awb=0))
        controls(device,{k:v for k,v in old.items() if k not in ('auto','awb')})
        controls(device,dict(auto=old['auto'],awb=old['awb']))

def preview_mode(device,pixel):
    return controls(device,dict(auto=1,dynamic=0,awb=0,backlight=0,
                                exposure=2500 if pixel else 250,gain=40 if pixel else 0))

def auto_exposure(device,fresh,panel):
    """Meter the brightest RGB channel on a sparse grid of fresh frames."""
    import time
    import numpy as np
    if panel is None:
        current=controls(device)
        c=controls(device,dict(auto=1,dynamic=0,backlight=0,gain=0,
                               exposure=max(1,min(250,current['exposure']))))
        attempts=9
    else:
        state=panel.get_status()
        pattern=state['last'].get('pattern',{})
        if not state['connected'] or state['expired'] or pattern.get('k',1)==1 or pattern.get('level')==0:
            raise ValueError('Acenda o AMOLED antes de ajustar.')
        pixel=pattern['k']==3
        c=preview_mode(device,pixel)
        attempts=5
    for step in range(attempts):
        if panel is not None: panel.heartbeat=time.monotonic()
        _,_,image=fresh(0,time.monotonic()+2.1)
        if panel is not None and panel.last.get('id')!=state['last']['id']: raise ValueError('Iluminação alterada')
        a=np.asarray(image)[::8,::8].max(2)
        peak=float(np.percentile(a,99))
        clip=float((a>=250).mean())
        result=dict(exposure=c['exposure']/10,gain=c['gain'],clip=clip,peak=peak)
        if peak>=130 and clip<.01 and peak<=232: return result
        e,g=c['exposure'],c['gain']
        if clip>=.01 or peak>232:
            if g: g=max(0,g-30)
            else: e=max(1,int(e*(.42 if clip>.1 else .78)))
        elif e<2500: e=min(2500,round(e*min(4,180/max(peak,1))))
        else: g=min(60,g+20)
        if step==attempts-1 or (e,g)==(c['exposure'],c['gain']): break
        c=controls(device,dict(exposure=e,gain=g))
    if panel is None and clip>=.01 and c['exposure']<=1:
        result['warning']='Reduza a intensidade do LED'
        return result
    result['warning']='Pouca luz' if peak<130 else 'Ainda há áreas claras'
    return result
