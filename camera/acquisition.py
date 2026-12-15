from pathlib import Path
import datetime, time, threading, json, shutil, uuid
import numpy as np
from PIL import Image
from controls import locked,preview_mode,controls
from optics import fit_center, geometry, displacement, orientation,dpc

ROOT=Path(__file__).parent/'experiments'

def save(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False))

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def previous_center():
    """Only reuse measured line profiles as a starting point, never manual settings."""
    for path in sorted(ROOT.glob('*/calibration.json'),reverse=True):
        try:
            fit=json.loads(path.read_text())['center']
            axes=fit['axes']
            if all(axes[a]['width']>0 and 0<=fit['c'+a]<=465 for a in 'xy'):
                return dict(id=path.parent.name,x=round(fit['cx']),y=round(fit['cy']))
        except (OSError,ValueError,TypeError,KeyError,OverflowError):
            continue
    return None

class LocalMiss(Exception):
    pass

class Acquisition:
    def __init__(self,panel,device,fresh):
        self.panel,self.device,self.fresh=panel,device,fresh
        self.gate=threading.Lock()
        self.status={}
        self.cancel=threading.Event()
        self.pause=False

    def start(self,p):
        if not self.gate.acquire(False): raise ValueError('Aquisição em curso')
        self.cancel.clear()
        self.pause=False
        self.status=dict(token=uuid.uuid4().hex,running=True,progress=0,points=[],readings=[],stage='Início')
        threading.Thread(target=self.run,args=(p,),daemon=True).start()
        return self.status['token']

    def check(self):
        if self.cancel.is_set(): raise InterruptedError('Cancelado')

    def shot(self,p,group='raw',frames=None):
        self.check()
        if self.pause:
            self.panel.clear()
            while self.pause:
                self.check()
                time.sleep(.15)
        start=time.monotonic()
        result=dict(self.panel.display_frame(p))
        self.status['pattern']=p
        c=self.cfg
        result.update(controls=dict(self.settings),roi=list(self.roi),geometry=geometry(p.get('x',233),p.get('y',233),c),utc=now(),frames=[])
        cutoff=result['done']+max(1.1,c["settle"]/1000,self.settings['exposure']/10000)
        images=[]
        seq=0
        stamp=cutoff
        roi=self.roi
        number=len(self.records)
        save(self.folder/'patterns'/f'{number:05}.json',p)
        for j in range((frames or c['frames'])+c['discard']):
            self.check()
            seq,stamp,img=self.fresh(seq,stamp)
            if j<c['discard']: continue
            if not self.panel.get_status()['connected'] or self.panel.last.get('id')!=result['id']:
                raise ValueError('Perda de sincronização da tela')
            self.panel.heartbeat=time.monotonic()
            path=f'{group}/{number:05}_{j:03}.png'
            a=np.asarray(img.crop(roi))
            images.append(a)
            t=time.monotonic()
            img.save(self.folder/path,compress_level=1)
            result['frames'].append(dict(path=path,seq=seq,received=stamp,utc=now(),save_s=time.monotonic()-t,
                rgb=a.mean((0,1)).tolist(),peak995=float(np.percentile(a.max(2),99.5)),clipped=float((a.max(2)>=250).mean())))
        stack=np.stack(images)
        mean=np.median(stack,0) if c.get('median') else stack.mean(0)
        gray=mean@np.array([.299,.587,.114])
        result.update(mean=float(gray.mean()),std=float(gray.std()),temporal=float(stack.std(0).mean()),
            row_std=float(gray.mean(1).std()),duration=time.monotonic()-start)
        self.records.append(result)
        with (self.folder/'logs'/'shots.jsonl').open('a') as f: print(json.dumps(result),file=f)
        left=max(0,self.total-len(self.records))
        self.status.update(progress=len(self.records),total=self.total,remaining=round(left*np.mean([r['duration'] for r in self.records])),
            readings=self.status['readings']+[[p['k'],p.get('level',0),round(result['mean'],2),round(result['frames'][-1]['clipped'],4)]])
        return gray

    def photo(self):
        self.status['stage']='Fotometria'
        self.total+=21
        dark=self.shot(dict(k=1),'dark',5)
        np.save(self.folder/'dark/mean.npy',dark)
        noise=self.records[-1]['temporal']
        ranges={}
        for k in (25,26,27,2):
            rows=[]
            for level in (16,48,96,160,255):
                gray=self.shot(dict(k=k,level=level),'flat',max(3,self.cfg['frames']))
                record=self.records[-1]
                signal=float((gray-dark).mean())
                rows.append(dict(level=level,signal=signal,clip=max(f['clipped'] for f in record['frames']),
                    noise=record['temporal'],uniformity_cv=record['std']/max(1,signal),row_std=record['row_std']))
            ranges[str(k)]=dict(samples=rows,useful=[r['level'] for r in rows if r['signal']>max(3,noise*5) and r['clip']<.01])
        self.cal['photo']=dict(offset=float(dark.mean()),noise=noise,channels=ranges)
        self.status['photo']=self.cal['photo']
        if not ranges['2']['useful']: raise ValueError('Sem faixa branca útil. Ajuste exposição e verifique a montagem.')

    def center(self):
        """Locate the acceptance area by sweeping four expanding circular edges."""
        self.status['stage']='Centro · bordas móveis'
        c=self.cfg
        levels=self.cal['photo']['channels']['2']['useful'] if 'photo' in self.cal else [160]
        if not levels: raise ValueError('Sem faixa branca útil')
        level=max(levels)
        self.total+=2+4*7
        base=self.shot(dict(k=1),'dark',3).mean()
        full=self.shot(dict(k=2,level=level)).mean()-base
        noise=max(2,self.cal.get('photo',{}).get('noise',self.records[-1]['temporal'])*4)
        if max(f['clipped'] for f in self.records[-1]['frames'])>.01:
            raise ValueError('Referência saturada. Reduza a exposição.')
        if full<noise*3: raise ValueError('Referência branca insuficiente')
        def read(x,y,r):
            return float(self.shot(dict(k=5,x=int(x),y=int(y),r=int(r),level=level)).mean()-base)
        distances=[]
        for x,y in [(0,233),(465,233),(233,0),(233,465)]:
            lo,hi=0,466
            for _ in range(7):
                r=(lo+hi)//2
                signal=read(x,y,r)
                if signal>=full/2: hi=r
                else: lo=r
                self.status['edge']=[x,y,r,round(signal,2)]
            distances.append((lo+hi)/2)
        a,b,d,e=distances
        cx=round(232.5+(a*a-b*b)/930)
        cy=round(232.5+(d*d-e*e)/930)
        self.cal['edge_search']=dict(distances=distances,cx=cx,cy=cy,level=level)
        if np.hypot(cx-232.5,cy-232.5)>230: raise ValueError('Abertura na borda do painel')
        self.status['stage']=f'Centro provisório ({cx}, {cy}) · mapa local'
        points=[]
        radius=6
        def spot(x,y):
            value=read(x,y,radius)
            points.append([x,y,value])
            self.status['points']=points.copy()
            return value
        self.total+=1
        peak=spot(cx,cy)
        while peak<noise*3 and radius<48:
            radius*=2
            self.total+=1
            points.clear()
            peak=spot(cx,cy)
        if peak<noise*3: raise ValueError('Sinal local insuficiente para refinar')
        self.total+=8*4
        for t in np.arange(8)*np.pi/4:
            expand=True
            lo,hi=0,radius*2
            for step in range(4):
                r=hi if step==0 or expand else (lo+hi)//2
                x,y=round(cx+r*np.cos(t)),round(cy+r*np.sin(t))
                if np.hypot(x-232.5,y-232.5)>232: break
                v=spot(x,y)
                expand=v>peak/2 and r==hi
                if v>peak/2: lo=r
                else: hi=r
                if expand: hi*=2
        fit=fit_center(points)
        fit['spot_radius']=radius
        fit['warning']='Limite efetivo da ROI e da fonte finita. Não equivale à pupila física.'
        fit.update(target=c.get('target'),roi=list(self.roi),level=level)
        self.cal['center']=fit
        self.status['center']=fit
        c.update(cx=fit['cx'],cy=fit['cy'],radius=fit['radius'])

    def lines(self,seed=None):
        from optics import line_center,profile_levels
        self.total=2+2*(11 if seed else 18)+1
        search=self.cal['search']=dict(seed=seed,axes={})
        self.status['search']=search
        self.status['stage']='Referências do alvo'
        level=160
        self.panel.clear()
        time.sleep(1.5)
        def references():
            dark=self.shot(dict(k=1),'dark',3).mean()
            noise=float(np.std([np.dot(f['rgb'],[.299,.587,.114]) for f in self.records[-1]['frames']]))
            white=self.shot(dict(k=2,level=level)).mean()-dark
            return dark,noise,white
        dark,noise,white=references()
        # Keep the original ROI and measure both references again after changing exposure.
        if white<45 and self.device and self.settings['exposure']<2000:
            previous=self.settings
            exposure=min(2000,round(previous['exposure']*min(4,85/max(white,1e-6))))
            for trial in (exposure,previous['exposure']):
                self.check()
                self.status['stage']=f'Ajustando exposição · {trial/10:g} ms'
                self.panel.clear()
                self.settings=controls(self.device,dict(exposure=trial))
                if self.settings['exposure']!=trial: raise ValueError('Exposição não confirmada')
                if self.cancel.wait(1.6): self.check()
                self.total+=2
                dark,noise,white=references()
                if max(f['clipped'] for f in self.records[-1]['frames'])<=.01: break
            self.cal['metered_controls']=self.settings
        if white<=noise*8 and self.cfg.get('target') and self.cfg['width']<512:
            tx,ty=[int(self.cfg['target'][key]) for key in ('x','y')]
            side=512
            x=max(0,min(2592-side,tx-side//2))
            y=max(0,min(1944-side,ty-side//2))
            self.roi=x,y,x+side,y+side
            self.status['neighborhood']=self.cal['neighborhood']=list(self.roi)
            self.status['stage']='Alvo escuro · medindo vizinhança'
            self.total+=2
            dark,noise,white=references()
        if white<=noise*8 or self.records[-1]['frames'][-1]['clipped']>.01:
            raise ValueError('Referência inadequada. Ajuste exposição ou escolha um alvo mais transparente.')
        profiles=self.cal['profiles']={}
        centers={}
        class Saturated(Exception): pass
        for axis,k,edge in [('y',17,9),('x',18,7)]:
            self.status['stage']='Faixa '+axis.upper()
            def at(pos,kind):
                p=dict(k=kind,x=233,y=233,r=466,w=1,level=line_level if kind==k else level)
                p[axis]=pos
                value=float(self.shot(p).mean()-dark)
                if kind==k and any(f['clipped']>.01 for f in self.records[-1]['frames']):
                    raise Saturated()
                return value
            local=seed is not None and 9<=seed[axis]<=456
            if seed and not local: self.total+=7
            def coarse():
                self.status['stage']='Busca completa · '+axis.upper()
                lo,hi=0,466
                for _ in range(7):
                    pos=(lo+hi)//2
                    if at(pos,edge)>white/2: hi=pos
                    else: lo=pos
                return (lo+hi)//2
            mid=seed[axis] if local else coarse()
            def sweep():
                profile=profiles[axis]=[]
                self.status['stage']=('Horizontal · Y' if axis=='y' else 'Vertical · X')+' · 1 px'
                if local: self.status['stage']='Busca local · '+self.status['stage']
                def measure(pos):
                    if not 0<=pos<466: raise ValueError('Perfil cortado na borda do painel')
                    profile.append([pos,at(pos,k)])
                    profile.sort()
                    self.status['profiles']={key:list(rows) for key,rows in profiles.items()}
                for offset in (0,-3,3,-6,6,-9,9):
                    measure(mid+offset)
                    if local and offset==3 and max(v for _,v in profile)<=noise*4:
                        raise LocalMiss()
                # Extend tails if the angular response spans a wider region.
                for direction in (-1,1):
                    for distance in (12,18,27,40,60,90,135,202):
                        if profile[0 if direction<0 else -1][1]<=max(noise*3,max(v for _,v in profile)*.15): break
                        if local and distance>12: raise LocalMiss()
                        self.total+=1
                        measure(mid+direction*distance)
                try:
                    levels=profile_levels(profile,noise)
                except ValueError as exc:
                    if local: raise LocalMiss() from exc
                    raise
                threshold=levels['threshold']
                spans=[(a,b) for (a,u),(b,v) in zip(profile,profile[1:]) if (u>=threshold)!=(v>=threshold)]
                if len(spans)!=2 and local: raise LocalMiss()
                if len(spans)!=2: raise ValueError('Perfil ambíguo ou fraco. Ajuste a exposição.')
                for a,b in spans:
                    while b-a>3:
                        pos=(a+b)//2
                        self.total+=1
                        measure(pos)
                        if (dict(profile)[pos]>=threshold)==(dict(profile)[a]>=threshold): a=pos
                        else: b=pos
                    for pos in range(a+1,b): measure(pos)
                try:
                    result=line_center(profile,noise)
                except ValueError as exc:
                    if local: raise LocalMiss() from exc
                    raise
                if local and abs(result['center']-mid)>4: raise LocalMiss()
                centers[axis]=result
                self.status['thresholds']={a:r['threshold'] for a,r in centers.items()}
            while True:
                try:
                    for line_level in (255,160,96):
                        start=len(self.records)
                        try:
                            sweep()
                            centers[axis]['level']=line_level
                            break
                        except Saturated:
                            self.total+=len(self.records)-start
                    else:
                        raise ValueError('Linha saturada. Reduza a exposição.')
                    search['axes'][axis]='local' if local else 'completa'
                    break
                except LocalMiss:
                    local=False
                    self.total=len(self.records)+7+11+1+(11 if axis=='y' else 0)
                    mid=coarse()
        x,y=centers['x']['center'],centers['y']['center']
        radius=min(v['width'] for v in centers.values())/2
        if np.hypot(x-232.5,y-232.5)>232: raise ValueError('Interseção fora do painel')
        spot=0
        level=255
        value=self.shot(dict(k=3,x=round(x),y=round(y),r=0,level=level)).mean()-dark
        if value<=noise*5: self.status["warning"]="Pixel único mantido. Sinal insuficiente para confirmação óptica."
        fit=dict(cx=x,cy=y,radius=radius,axes=centers,spot_radius=spot,level=level,
            confirmation=float(value),roi=list(self.roi),target=self.cfg['target'],
            warning='Centro de resposta da ROI. Largura a meia altura, sem calibração absoluta.')
        self.cal['center']=fit
        self.status['center']=fit

    def angular(self,mode):
        c=self.cfg
        def spot(x,y):
            return dict(c['pattern'],k=5,x=round(x),y=round(y))
        x,y=c['cx'],c['cy']
        if mode=='orientation':
            self.status['stage']='Orientação experimental'
            self.total+=41
            ref=self.shot(spot(x,y))
            source,response=[],[]
            for radius,n in [(c['radius']*.45,8),(c['radius']*.55,16),(c['radius']*.8,16)]:
                for angle in np.arange(n)*2*np.pi/n:
                    p=spot(x+radius*np.cos(angle),y+radius*np.sin(angle))
                    shift,quality=displacement(ref,self.shot(p))
                    if quality>10:
                        source.append([p['x']-x,p['y']-y])
                        response.append(shift)
            if len(source)<24: raise ValueError('Pouca textura ou correlação fraca')
            fit=orientation(source,response)
            fit['warning']='Deslocamento aparente. Confirmar com alvo e desfocagem oposta. Ambiguidade de 180°.'
            self.cal['candidate']=fit
            self.status['candidate']=fit
            return
        if mode=='dpc':
            if not c.get('verified'): raise ValueError('Valide a orientação e sincronização primeiro')
            self.total+=5
            self.shot(dict(k=1),'dark')
            M=np.asarray(c['M'])
            if np.linalg.cond(M)>5: raise ValueError('Matriz mal condicionada')
            for k,axis in [(7,0),(8,0),(7,1),(8,1)]:
                angle=np.degrees(np.arctan2(*M[axis,::-1]))
                self.shot(dict(spot(x,y),k=k,rot=round(angle),r=round(c['radius'])))
            process(self.folder,self.records)
            return
        seq=[]
        if mode=='rgb': seq=[dict(k=k,level=c['pattern']['level']) for k in (25,26,27)]
        elif mode=='test': seq=[dict(k=k,level=c['pattern']['level']) for k in (1,2,1)]+[spot(x,y),spot(x+75,y),spot(x-75,y),dict(k=1)]
        else:
            for r in np.linspace(c['rmax'],c['rmin'],c['rings']):
                for j in range(c['positions']):
                    f=j/c['positions']
                    t=2*np.pi*f
                    a=r
                    if mode=='spiral': a=c['rmin']+f*(r-c['rmin']);t*=3
                    dx,dy=a*np.cos(t),a*np.sin(t)
                    if mode=='grid':
                        side=int(np.ceil(np.sqrt(c['positions'])))
                        dx,dy=(np.array([j%side,j//side])/max(side-1,1)*2-1)*r
                    if np.hypot(x+dx-232.5,y+dy-232.5)<=233: seq.append(spot(x+dx,y+dy))
        if c.get('reverse'):seq.reverse()
        if not seq: raise ValueError('Nenhuma posição visível')
        self.total+=len(seq)*c['repeat']
        for p in seq*c['repeat']: self.shot(p)

    def run(self,c):
        self.folder=ROOT/(time.strftime('%Y%m%d-%H%M%S-')+uuid.uuid4().hex[:6])
        self.cfg=c
        self.records=[]
        self.cal={}
        self.total=0
        try:
            self.folder.mkdir(parents=True)
            for name in 'raw dark flat patterns processed reconstruction logs'.split(): (self.folder/name).mkdir()
            self.status.update(id=self.folder.name,stage=c['mode'])
            x,y,w,h=[int(c[k]) for k in ('left','top','width','height')]
            if min(x,y)<0 or min(w,h)<16 or x+w>2592 or y+h>1944: raise ValueError('ROI inválida')
            if c['mode']=='angular3d' and (w,h)!=(512,512): raise ValueError('Use ROI 512 × 512')
            self.roi=x,y,x+w,y+h
            if not (1<=c['frames']<=10 and 1<=c['discard']<=10 and 0<=c['settle']<=3000 and
                    1<=c['positions']<=1024 and 1<=c['repeat']<=20 and 1<=c['rings']<=20):raise ValueError('Parâmetros inválidos')
            if shutil.disk_usage(ROOT).free<2e9+16e6*c['frames']*c['positions']*c['rings']*c['repeat']: raise ValueError('Espaço insuficiente')
            with locked(self.device,c) as self.settings:
                save(self.folder/'metadata.json',dict(utc=now(),version='0.2',camera='MD500 RGB8 de YUYV 2592x1944',
                     display=self.panel.get_device_info(),controls=self.settings,config=c))
                mode=c['mode']
                if mode in ('auto','photo'): self.photo()
                if mode=='center':
                    prev=validated(c['profile'])
                    old=json.loads((prev/'metadata.json').read_text())
                    if old['controls']!=self.settings or any(old['config'][k]!=c[k] for k in ('left','top','width','height')):
                        raise ValueError('Use a mesma ROI e controles da fotometria')
                    self.cal['photo']=json.loads((prev/'calibration.json').read_text())['photo']
                if mode=='angular3d':
                    import angular
                    angular.capture(self)
                if mode=='cell_probes':
                    import angular
                    angular.cell_probes(self)
                elif mode=='target': self.lines(previous_center())
                elif mode in ('center','auto'):self.center()
                elif mode not in ('photo','angular3d'):self.angular(mode)
            if mode=='angular3d':
                self.panel.clear()
                save(self.folder/'acquisition.json',self.records)
                self.status['stage']='Processando disparidade experimental'
                import relief,viewer
                out=self.folder/'reconstruction/angular-v2'
                out.mkdir()
                try:
                    _,report=relief.analyze(self.folder,out)
                except ValueError as exc:
                    self.check()
                    viewer.generate(self.folder,failure=str(exc))
                    self.status['warning']='Somente imagens 2D'
                    raise
                if self.cancel.is_set(): raise ValueError('Cancelado')
                viewer.generate(self.folder)
                if not report['accepted']: self.status['warning']='Sem validação independente'
            self.status['stage']='Concluído'
        except Exception as e:
            self.status['stage']=str(e)
        finally:
            try:
                if c.get('mode')=='target' and 'center' in self.cal and not self.cancel.is_set():
                    fit=self.cal['center']
                    preview_mode(self.device,True)
                    self.panel.draw_pixel(round(fit['cx']),round(fit['cy']),r=0,level=255)
                else: self.panel.clear()
            except Exception: self.status['warning']='Sem confirmação de apagamento'
            try:
                save(self.folder/'acquisition.json',self.records)
                save(self.folder/'calibration.json',self.cal)
            finally:
                self.status['running']=False
                self.gate.release()

def validated(name):
    if not name or Path(name).name!=name or name=='..' or not (ROOT/name).is_dir(): raise ValueError('Selecione um experimento')
    return ROOT/name

def process(folder,records):
    if [r['pattern']['k'] for r in records]!=[1,7,8,7,8]: raise ValueError('Selecione uma aquisição DPC')
    def load(r):
        return np.mean([np.asarray(Image.open(folder/f['path']).convert('L'),dtype='float32') for f in r['frames']],0)
    out=folder/'processed'/uuid.uuid4().hex[:8]
    out.mkdir()
    arrays=dpc([load(r) for r in records[1:]],load(records[0]))
    np.savez(out/'dpc.npz',**arrays)
    for k,v in arrays.items():
        scaled=v*255 if k in ('valid','magnitude') else 128+v*(40 if k=='direction' else 127)
        Image.fromarray(np.nan_to_num(scaled).clip(0,255).astype('uint8')).save(out/(k+'.png'))
    return out.name
