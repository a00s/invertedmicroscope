"""Verifica o curso local com envelopes simplificados e tampões removidos."""
import numpy as np
from gerar import (parts, box, face, rear, zc, focuswheel, objective_mount,
                   top, bottom, clamp_x, clamp_z, yhole, FOCUS_MOUNT_Z)
from itertools import combinations
p={i.name:i.solid for i in parts if i.plate==12}
p.update(rail=box(-3.48,3.48,51.21,56,222.2,276.99),block=box(-8.5,8.5,face,rear,zc-11.165,zc+11.165)-box(-4,4,51.21,56,230,270),wheel=focuswheel.translate((0,37,210)),rms=objective_mount.translate((0,0,244.5)),tower=top+bottom)
moving=lambda k:k=='block' or k=='rms' or 'Grampo' in k or 'Sapata' in k
for z in (226.6,272.6):
 for x in (-7.1,7.1):
    p[f'bridge{x}/{z}']=yhole(4,45.7,61.7,x,z)+yhole(7.5,41.7,45.7,x,z)+yhole(8.09,58.5,61.7,x,z,6)
for x in (-15,15):
 for z in (209,217,229,237):
    p[f'splice{x}/{z}']=yhole(7.5,59,62,x,z)
for z in FOCUS_MOUNT_Z:
 p[f'mount{z}']=yhole(4,56.25,76.25,0,z)+yhole(8.09,56.25,59.45,0,z,6)
for x in (-clamp_x,clamp_x):
    for z in clamp_z:
        p[f'GrampoBolt{x}/{z}'] = (yhole(4,39.3,55.3,x,z)
                                  + yhole(8,35.3,39.3,x,z)
                                  + yhole(8.09,52.1,55.3,x,z,6))
        # Apertar antes de montar o porta-objetiva, que bloqueia a chave inferior.
        if (yhole(8,0,35.3,x,z) ^ p['LWL7B · Sapata M5']).volume() > .001:
            raise ValueError('Acesso bloqueado ao parafuso do grampo')
for a,b in combinations(p,2):
    if moving(b) and not moving(a):
        a,b=b,a
    offsets = np.linspace(-6,0,25) if moving(a)!=moving(b) else [0]
    for d in offsets:
        v=(p[a].translate((0,0,d))^p[b]).volume()
        if v>.001:
            raise ValueError(f'Interferência {a} / {b} em {d} mm: {v} mm³')
print('LWL7B: 25 posições em 6 mm sem interferência nos volumes modelados.')
