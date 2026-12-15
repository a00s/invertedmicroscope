"""Experimental fixed-focus angular acquisition in physical panel coordinates."""
import math
import exposure_memory as memory

def patterns(cx,cy,level):
    def pattern(name,k=5,dx=0,dy=0,r=1,**kw):
        return dict(label=name,k=k,x=cx+dx,y=cy+dy,r=r,level=level,**kw)
    yield pattern('dark',1)
    yield pattern('center')
    for radius in (4,2):
        for j in (0,4,2,6,1,5,3,7):
            t=j*math.pi/4
            yield pattern(f'p{radius}_{j}',dx=round(radius*math.cos(t)),dy=round(radius*math.sin(t)))
        yield pattern(f'center{radius}')
    for j in (4,0,6,2):
        yield pattern(f'check{j}',dx=round(4*math.cos(j*math.pi/4)),dy=round(4*math.sin(j*math.pi/4)))
    for k,name in enumerate(('left','right','top','bottom'),7):
        yield pattern(name,k,r=5)
    yield pattern('ring',6,r=6,inner=4)
    for name,color in [('red','R'),('green','G'),('blue','B'),('cyan','GB'),('yellow','RG'),('magenta','RB')]:
        yield pattern(name,r=2,**{ch:255 if ch in color else 0 for ch in 'RGB'})
    yield pattern('white',r=2)
    yield pattern('end')
    yield pattern('black',1)

def capture(job):
    c=job.cfg
    x,y=round(c['cx']),round(c['cy'])
    if math.hypot(x-232.5,y-232.5)>226:raise ValueError('Centro próximo demais da borda')
    sequence=list(patterns(x,y,int(c['pattern']['level'])))
    if c.get('green_only'):
        for p in sequence:
            if p['k']!=1:p.update(R=0,G=255,B=0)
    if c.get("detail") or c.get('green_only'):
        sequence=sequence[:24]+sequence[-2:]
    base=job.settings['exposure']
    # Keep one exposure across all angular pairs, repeats and central references.
    groups=[('angular',sequence[:24]+sequence[-2:],base)]
    if not (c.get('detail') or c.get('green_only')):
        groups.extend([('metades',sequence[24:28],max(1,base//9)),
                       ('anel',sequence[28:29],max(1,base//12)),
                       ('cores',sequence[29:36],max(1,base*5//13))])
    job.total=len(sequence)+len(groups)-1
    for name,group,initial in groups:
        profile=memory.key(name,c.get('green_only'),group[1]['level'] if len(group)>1 else group[0]['level'],job.settings['gain'])
        e,cached=memory.start(profile,initial,base)
        start=len(job.records)
        capture_group(job,name,group,e,base,cached)
        try:
            row=memory.remember(profile,job.records[start:],job.folder.name)
            job.status.setdefault('exposures',{})[name]=dict(cached=cached,start=e,result=row)
        except OSError as exc:
            job.status['warning']='Não foi possível salvar exposição: '+str(exc)

def capture_group(job,name,group,initial,base,cached=False):
    import time
    import numpy as np
    from controls import controls
    e=initial
    probe=group[-1] if name=='cores' else next(p for p in group if p['k']!=1)
    for attempt in range(10):
        job.check()
        job.status['stage']=f"Multiangular · {name} · {e/10:g} ms · "+('memória' if cached and not attempt else 'medindo')
        job.settings=controls(job.device,dict(exposure=e))
        if job.settings['exposure']!=e:raise ValueError('Exposição não confirmada')
        ack=job.panel.display_frame(probe)
        _,_,im=job.fresh(0,ack['done']+2.1)
        if job.panel.last.get('id')!=ack['id']:raise ValueError('Iluminação alterada')
        a=np.asarray(im.crop(job.roi)).max(axis=2)
        peak=float(np.percentile(a,99.5))
        if peak>=245:
            if e==1:break
            e=max(1,int(e*.45))
            continue
        if not cached and peak<105 and e<base and attempt==0:
            e=min(base,int(e*min(3,165/max(1,peak))))
            continue
        dark='dark_'+name
        batch=group if name=='angular' else [dict(k=1,label=dark)]+group
        start=len(job.records)
        for p in batch:
            job.status['stage']=f"Multiangular · {p['label']} · {e/10:g} ms"
            job.shot(p,'dark' if p['k']==1 else 'raw')
            record=job.records[-1]
            if name!='angular':record['dark_label']=dark
            if max(f['clipped'] for f in record['frames'])>=.01:
                for r in job.records[start:]:r['rejected']=True
                job.total+=len(job.records)-start
                break
        else:
            if name=='angular' and job.records[start+1]['mean']-job.records[start]['mean']<1:
                raise ValueError('Sem transmissão central. Localize o alvo novamente.')
            return
        if e==1:break
        e=max(1,int(e*.55))
    raise ValueError('Saturação persistente em '+name+'. Reduza o brilho do painel.')


def cell_probes(job):
    """Green point sources at two short baselines plus concentric annuli."""
    c=job.cfg
    x,y=round(c['cx']),round(c['cy'])
    if math.hypot(x-232.5,y-232.5)>221:
        raise ValueError('Centro próximo demais da borda para os anéis')
    base=job.settings['exposure']
    level=int(c['pattern']['level'])
    def point(label,dx=0,dy=0):
        return dict(label=label,k=3,x=x+dx,y=y+dy,r=0,R=0,G=255,B=0,level=level)
    seq=[point('zero')]
    for r in (1,2):
        for j,(dx,dy) in enumerate([(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(-1,1),(1,-1)]):
            seq.append(point(f's{r}_{j}',r*dx,r*dy))
        seq.append(point('zero'+str(r)))
    groups=[]
    for radius in [4,5,6,7,9,12]:
        p=dict(point('ring'+str(radius)),k=6,inner=radius-1,r=radius)
        groups.append((p['label'],[p],max(1,base//(7 if radius<6 else 2))))
    groups.append(("pontos",seq,base))
    if c.get('probe_set') in ('slopes','blue'):
        # Interleaved opposite pairs at intermediate distances from the optical axis.
        groups=[]
        for radius,angles in [('oblique',[(2,1),(1,2),(-1,2),(-2,1)]),
                              ('middle',[(3,0),(0,3),(2,2),(-2,2)])]:
            seq=[dict(point(radius+'Ref'),k=5,r=1)]
            for j,(dx,dy) in enumerate(angles):
                for sign,tag in [(1,'a'),(-1,'b')]:
                    seq.append(dict(point(f'{radius}{j}{tag}',sign*dx,sign*dy),k=5,r=1))
            seq.append(dict(point(radius+'End'),k=5,r=1))
            groups.append((radius,seq,base))
    elif c.get('probe_set')=='narrow':
        groups=[]
        for r in (2,3):
            name=f'needle{r}'
            seq=[point(name+'Ref')]
            for j,(dx,dy) in enumerate([(r,1),(1,r),(-1,r),(-r,1)]):
                for sign,tag in [(1,'a'),(-1,'b')]:
                    seq.append(point(name+str(j)+tag,sign*dx,sign*dy))
            seq.append(point(name+'End'))
            groups.append((name,seq,base))
    elif c.get('probe_set')=='lateral':
        groups=[]
        # Constrain the emitter to a short line parallel to each axis.
        for mode,tag in [(18,'vertical'),(17,'horizontal')]:
            def bar(label,dx=0,dy=0):
                return dict(point(tag+label,dx,dy),k=mode,r=1,w=1)
            seq=[bar('Ref')]
            for j,(dx,dy) in enumerate([(2,0),(0,2),(2,1),(-2,1)]):
                seq.extend([bar(str(j)+'a',dx,dy),bar(str(j)+'b',-dx,-dy)])
            seq.append(bar('End'))
            groups.append((tag,seq,base))
    elif c.get('probe_set')=='bands':
        # Non-overlapping azimuth pairs well outside or near the nominal pass band.
        groups=[]
        for radius in (5,6,8):
            seq=[]
            for j in (0,2,1,3):
                seq.append(dict(point(f'sector{radius}_{j}'),k=12,annular=True,inner=radius-2,
                                r=radius,angle=j*90-45,end=j*90+45))
            groups.append((f'sector{radius}',seq,base//2 if radius==5 else base))
    elif c.get('probe_set')=='spectrum':
        groups=[]
        for channel in ('G','R','B'):
            seq=[]
            for j,(dx,dy) in enumerate([(0,0),(2,0),(-2,0),(0,2),(0,-2),(0,0)]):
                seq.append(dict(point(f'{channel}{j}',dx,dy),k=5,r=1,
                                **{k:255 if k==channel else 0 for k in 'RGB'}))
            groups.append((f'channel{channel}',seq,base))
    if c.get('probe_set')=='blue':
        seq=[point('singleRef')]
        for j,(dx,dy) in enumerate([(2,0),(0,2),(2,2),(-2,2)]):
            for sign,tag in [(1,'a'),(-1,'b')]:
                seq.append(point('single'+str(j)+tag,sign*dx,sign*dy))
        seq.append(point('singleEnd'))
        groups.append(('single',seq,base))
        groups=[('blue_'+name,[dict(p,label='blue_'+p['label'],G=0,B=255) for p in group],e)
                for name,group,e in groups]
    job.total=sum(len(g)+1 for _,g,_ in groups)
    for name,group,initial in groups:
        profile=memory.key(name,True,level,job.settings['gain'])
        e,cached=memory.start(profile,initial,base)
        start=len(job.records)
        capture_group(job,name,group,e,base,cached)
        try:
            memory.remember(profile,job.records[start:],job.folder.name)
        except OSError as exc:
            job.status['warning']=str(exc)
