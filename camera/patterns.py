import numpy as np

Y,X=np.ogrid[:466,:466]
active=(X-232.5)**2+(Y-232.5)**2<=233**2
names='Preto|Branco|Pixel|Ponto|Disco|Anel|Esquerda|Direita|Superior|Inferior|Quadrante|Setor|Opostos|Cardinais|Multiponto|Anéis|Horizontal|Vertical|Linha giratória|Ponto giratório|Circular|Grade|Espiral|Aleatório|Vermelho|Verde|Azul|Máscara|Gradiente|Gradiente radial'.split('|')

def params(p):
    def get(k,default,lo,hi):
        v=int(p.get(k,default))
        if not lo<=v<=hi: raise ValueError(k)
        return v
    return dict(k=get('k',5,1,30),x=get('x',233,0,465),y=get('y',233,0,465),
        r=get('r',22,0,466),inner=get('inner',10,0,466),w=get('w',4,1,466),
        angle=get('angle',0,-360,360),end=get('end',90,-360,360),rot=get('rot',0,-360,360),
        n=get('n',16,1,512),step=get('step',15,1,466),i=get('i',0,0,1000000),
        level=get('level',80,0,255),rgb=[get(c,255,0,255) for c in 'RGB'],
        mask=p.get('mask',''))

def render(p):
    a=params(p)
    k,x,y,r,b,w,start,end,rot,n,step,i,level,rgb,mask=a.values()
    rgb={1:[0]*3,2:[255]*3,25:[255,0,0],26:[0,255,0],27:[0,0,255]}.get(k,rgb)
    dx,dy=X-x,Y-y
    t=np.deg2rad(rot)
    u=dx*np.cos(t)+dy*np.sin(t)
    v=dy*np.cos(t)-dx*np.sin(t)
    d=np.hypot(dx,dy)
    m=d<=r
    if k in (1,2,25,26,27): m=active
    elif k==3: m=d==0
    elif k==6: m &= d>=b
    elif 7<=k<=11: m &= [u<0,u>=0,v<0,v>=0,(u>=0)&(v>=0)][k-7]
    elif k==12:
        if p.get('annular'): m &= d>=b
        m &= (np.degrees(np.arctan2(v,u))-start)%360<((end-start)%360 or 360)
    elif 13<=k<=15:
        count={13:2,14:4}.get(k,n)
        da=(np.arctan2(v,u)*count+np.pi)%(2*np.pi)-np.pi
        m=d*d+r*r-2*d*r*np.cos(da/count)<=w*w
    elif k==16: m &= (d>=b)&((d-b)%step<w)
    elif k in (17,18,19): m &= abs(u if k==18 else v)<=w/2
    elif 20<=k<=24:
        f=(i%n)/n
        theta=2*np.pi*f*(3 if k==23 else 1)+t
        radius=r*f if k==23 else r
        if k==24:
            rng=np.random.default_rng(i)
            theta=2*np.pi*rng.random()
            radius=r*np.sqrt(rng.random())
        cx,cy=radius*np.cos(theta),radius*np.sin(theta)
        if k==22:
            side=int(np.ceil(np.sqrt(n)))
            cx,cy=(np.array([i%side,(i%n)//side])-(side-1)/2)*step
        m=(dx-cx)**2+(dy-cy)**2<=w*w
    elif k==28:
        rows=mask.strip().split('/')
        if not rows or len(set(map(len,rows)))!=1 or not rows[0] or set(mask)-set('01/'): raise ValueError('Máscara binária 101/010')
        arr=np.array([list(row) for row in rows])=='1'
        j=np.floor(v/step+len(arr)/2).astype(int)
        l=np.floor(u/step+len(arr[0])/2).astype(int)
        m=(j>=0)&(j<len(arr))&(l>=0)&(l<len(arr[0]))&arr[j%len(arr),l%len(arr[0])]
    elif k==29: m=m*(.5+u/max(1,2*r))
    elif k==30: m=m*(1-d/max(r,1))
    img=((m*active)[:,:,None]*rgb).astype('uint16')
    packed=((img[:,:,0]>>3)<<11)|((img[:,:,1]>>2)<<5)|(img[:,:,2]>>3)
    color=(rgb[0]>>3)<<11|(rgb[1]>>2)<<5|(rgb[2]>>3)
    mode='F' if k in (1,2,25,26,27) else 'D' if k in (3,4,5) else 'B'
    if rot==0 and r==466 and k in (7,9,17,18) and ((k in (9,17) and x==233) or (k in (7,18) and y==233)):
        mode={7:'v',9:'h',17:'H',18:'V'}[k]
        r=w//2
    return img.astype('uint8'),(mode,level if k!=1 else 0,x,y,0 if k==3 else r,color),packed.astype('>u2')
