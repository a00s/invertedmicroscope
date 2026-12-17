"""Gera o projeto 3MF e a visualização a partir das mesmas malhas em milímetros."""
from pathlib import Path
from dataclasses import dataclass
from uuid import uuid5, NAMESPACE_URL
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED
import json
import math
import sys

import manifold3d as m
import numpy as np
import trimesh

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
M4 = 4.5
M5 = 5.5
RAIL_FACE = 62
CAMERA_D = 23.65
LENS_D = 25.45
RMS_PITCH = 25.4 / 36
CAMERA_Z = 194
CAMERA_EXTRA_DROP = 32
FOCUS_SCREW_Y = 37
FOCUS_MOUNT_Z = (234, 258)
LED_ARM_HEIGHT = 10.5
LED_ARM_Z = 415 - LED_ARM_HEIGHT
LED_RAIL_Z = LED_ARM_Z + LED_ARM_HEIGHT/2

def box(x0, x1, y0, y1, z0, z1):
    return m.Manifold.cube((x1-x0, y1-y0, z1-z0)).translate((x0,y0,z0))

def cyl(d, z0, z1, x=0, y=0, n=96):
    return m.Manifold.cylinder(z1-z0,d/2,circular_segments=n).translate((x,y,z0))

def yhole(d, y0, y1, x, z, n=48):
    return cyl(d, 0, y1-y0, n=n).rotate((-90,0,0)).translate((x,y0,z))

def xhole(d, x0, x1, y, z, n=48):
    return cyl(d, 0, x1-x0, n=n).rotate((0,90,0)).translate((x0,y,z))

def prism(points,z0,z1):
    return m.CrossSection([points]).extrude(z1-z0).translate((0,0,z0))

def combine(parts):
    return m.Manifold.batch_boolean(parts,m.OpType.Add)

def cut(part, *holes):
    return m.Manifold.batch_boolean([part,*holes],m.OpType.Subtract)

def ring(d, inside, z0,z1):
    return cyl(d,z0,z1)-cyl(inside,z0-1,z1+1)

def thread(minor, major, pitch, z0, z1):
    """Sólido com perfil helicoidal trapezoidal e tampas para operações booleanas."""
    n = 120
    layers = math.ceil((z1-z0)/pitch*32)
    a = np.arange(n)*math.tau/n
    z = np.linspace(z0,z1,layers+1)
    phase = (z[:,None]/pitch-a[None,:]/math.tau+.5)%1-.5
    r = minor + (major-minor)*np.clip((.37-np.abs(phase))/.24,0,1)
    verts = np.column_stack(((r*np.cos(a)).ravel(),(r*np.sin(a)).ravel(),
                             np.repeat(z,n)))
    low, high = len(verts), len(verts)+1
    verts = np.vstack((verts,[0,0,z0],[0,0,z1]))
    a0 = np.arange(layers*n).reshape(layers,n)
    b0 = np.roll(a0,-1,axis=1)
    faces = np.vstack((np.stack((a0,b0,b0+n),axis=-1).reshape(-1,3),
                       np.stack((a0,b0+n,a0+n),axis=-1).reshape(-1,3),
                       np.column_stack((np.full(n,low),np.roll(np.arange(n),-1),np.arange(n))),
                       np.column_stack((np.full(n,high),layers*n+np.arange(n),layers*n+np.roll(np.arange(n),-1)))))
    return m.Manifold(m.Mesh(np.ascontiguousarray(verts,dtype=np.float32),
                              np.ascontiguousarray(faces,dtype=np.uint32)))

def slot(z0,z1):
    return combine([box(-2.7,2.7,60,74,z0,z1),
                    yhole(5.4,60,74,0,z0),yhole(5.4,60,74,0,z1)])

def rail(z0,z1,slots,fixed):
    body = combine([box(-29,29,62,72,z0,z1),
                    box(-29,-22,71,91,z0,z1),box(22,29,71,91,z0,z1)])
    return cut(body,*[slot(*span) for span in slots],
               *[yhole(M4,60,74,x,z) for x,z in fixed])

def arm(d, inside, h=10):
    body = combine([cyl(d,0,h),prism([(-d*.41,6),(d*.41,6),(19,62),(-19,62)],0,h),
                    box(-2.4,2.4,61.8,64.7,1,h-1)])
    # A emenda da ponta com o anel é chanfrada no plano da impressão.
    return cut(body,cyl(inside,-1,h+1),yhole(M4,52,67,0,h/2),
               box(-4.4,4.4,34,57,-1,h+1))

@dataclass
class Piece:
    name: str
    solid: m.Manifold
    plate: int
    bed: tuple
    color: str
    group: str = 'estrutura'
    shift: tuple = (0,0,0)
    turn: tuple = (0,0,0)
    visibility: str = ''
    angle: float = 0

parts = []
def add(name,solid,plate,bed,color,group='estrutura',shift=(0,0,0),turn=(0,0,0),visibility='',angle=0):
    parts.append(Piece(name,solid,plate,bed,color,group,shift,turn,visibility,angle))

blue, steel, teal, amber = '#2c536b','#6d8392','#26988e','#e39a43'

# Base com bolsos de lastro e soquete da coluna.
base = combine([box(-86,86,-73,103,0,10),box(-34,34,58,96,9,38)])
base = cut(base,box(-29.35,29.35,61.65,91.35,10,39),
           *[yhole(M4,56,74,x,23) for x in (-15,15)],
           *[yhole(12,71.9,97,x,23) for x in (-15,15)],
           *[box(x-18,x+18,-31,55,4,11) for x in (-58,58)])
add('Base com bolsos de lastro',base,2,(109,110),blue)

bottom = rail(10,223,[(78,197)],[(x,z) for x in (-15,15) for z in (23,209,217)])
top = rail(223,433,[(228,273),(304,427)],
           [(x,z) for x in (-15,15) for z in (229,237,287,297)])
# As faces dianteiras ficam sobre a mesa de impressão.
add('Coluna inferior',bottom,1,(48,110),blue,turn=(90,0,0))
add('Coluna superior',top,1,(130,110),blue,turn=(90,0,0))
for i,x in enumerate((-15,15)):
    splice = cut(box(-7,7,0,4,-21,21),
                 *[yhole(M4,-1,5,0,z) for z in (-14,-6,6,14)])
    add('Chapa da emenda '+str(i+1),splice,1,(185,52+60*i),steel,
        shift=(x,72,223),turn=(90,0,0))

stage = combine([box(-59,59,-32,37,0,8),
                 prism([(-59,30),(59,30),(25,62),(-25,62)],0,8),
                 box(-25,25,54,62,0,21)])
# Ø19 na face do U-Slide, Ø30 na entrada inferior. O cone dá passagem ao corpo da objetiva.
stage_opening = m.Manifold.cylinder(8,15,9.5,circular_segments=128)
stage = cut(stage,stage_opening,cyl(30,-1,.01,n=128),cyl(19,7.99,9,n=128),
            *[yhole(M4,51,65,x,z) for x in (-15,15) for z in (5,15)],
            *[box(x-4.1,x+4.1,43,57,-1,21) for x in (-15,15)])
# A face de apoio está em z=290.
add('Platina XY manual',stage,3,(75,61),blue,shift=(0,0,282))

# O furo guia a MD500 sem aperto. O ombro encosta na face inferior, em z=0.
camera_tab = combine([box(-34.10,-13,6,13,0,10),box(-50,-34,6,12,0,17),
                      # Os ressaltos mantêm o anel alinhado no rasgo de 4,8 mm.
                      *[yhole(4,4.2,6.2,-42,z) for z in (4,13)]])
camera = combine([cyl(37,0,10),camera_tab,camera_tab.mirror((1,0,0)),
                  *[box(x-5,x+5,-6,9,0,10) for x in (-21,21)]])
camera = cut(camera,cyl(CAMERA_D,-1,11),
             m.Manifold.cylinder(.7,12.25,CAMERA_D/2,circular_segments=96),
             *[yhole(M4,4,14,x,8.5) for x in (-42,42)],
             *[cyl(M4,-1,11,x,1) for x in (-21,21)])
add('Anel da MD500 com batente axial',camera,4,(55,27),teal,'camera',(0,0,CAMERA_Z))

# A forquilha entra pela frente e conserva uma passagem central para o USB.
camera_frame = combine([box(-25,-15.2,-9,18,-29.2,0),box(15.2,25,-9,18,-29.2,0),
                        box(-25,25,14.9,21,-29.2,-23)])
# Tetos chanfrados mantêm as guias imprimíveis sem suporte.
guide_roofs = [prism(points,-13.4,10).rotate((90,0,0)) for points in (
    [(-21,-23.25),(-14.5,-23.25),(-14.5,-16.75)],
    [(14.5,-16.75),(14.5,-23.25),(21,-23.25)],
)]
camera_frame = cut(camera_frame,box(-21.0,-14.5,-10,13.4,-27.05,-23.15),
                   box(14.5,21.0,-10,13.4,-27.05,-23.15),*guide_roofs,
                   box(-21.75,-20.65,-8.9,-5.7,-27.1,-23.1),
                   *[cyl(3.55,-12,1,x,1) for x in (-21,21)])
add('Guias inferiores da forquilha da MD500',camera_frame,3,(49,145),teal,'camera',(0,0,CAMERA_Z))
camera_fork = combine([box(-20.55,20.55,-26,13,-26.8,-23.45),
                       prism([(-20.35,-5.95),(-21.35,-7.2),(-21.35,-8.3),(-20.35,-8.7)],
                             -26.8,-23.45)])
camera_fork = cut(camera_fork,box(-7.1,7.1,-22.5,14,-28,-23),
                  box(-22,-17,-22,-19,-28,-23),
                  box(-18.75,-17,-20,2,-28,-23),
                  *[cyl(4.15,-28,-23,x,0) for x in (-9.8,9.8)])
add('Forquilha inferior com trava de dedo',camera_fork,9,(110,110),amber,'camfork',(0,0,CAMERA_Z))

# As molas podem ser trocadas sem mexer na calibração. Pés de TPU encaixam no garfo.
for i,height in enumerate((2.2,2.7,3.2)):
    spring = combine([box(-3.1,3.1,-4.05,4.05,0,height),cyl(4.05,-1.7,.1)])
    spring = cut(spring,box(-3.5,3.5,-3.18,3.18,.52,height-.62))
    label = str(height).replace('.',',')
    for j,x in enumerate((-9.8,9.8)):
        add(f'Mola TPU {label} mm · {j+1}',spring,7,(55+i*50,70+j*38),'#76a8bb','camfork',
            (x,0,CAMERA_Z-23.45),turn=(0,90,0),visibility='somente-mesa')

# A altura da câmera é calibrada uma vez e travada pelos dois M4.
bridge = box(-50,-34,-4,6,181-CAMERA_EXTRA_DROP,239.5)
slot_bottom = 190-CAMERA_EXTRA_DROP
camera_slot = combine([box(-44.4,-39.6,-5,7,slot_bottom,212),
                       yhole(4.8,-5,7,-42,slot_bottom),yhole(4.8,-5,7,-42,212)])
bridge = cut(bridge,camera_slot,*[cyl(3.55,225,241,x,1) for x in (-46,-38)])
add('Ponte longa esquerda da MD500',bridge,10,(35,110),teal,'obj',turn=(90,0,0))
add('Ponte longa direita da MD500',bridge.mirror((1,0,0)),10,(65,110),teal,'obj',turn=(90,0,0))

def fingerwheel(diameter, height, scallops=10):
    return cut(cyl(diameter,0,height),
               *[cyl(4.5,-1,height+1,
                     diameter*.5*math.cos(i*math.tau/scallops),
                     diameter*.5*math.sin(i*math.tau/scallops),n=32)
                 for i in range(scallops)])

# Manípulos trazem as porcas para a mão, além das nervuras traseiras da coluna.
thumb = combine([cyl(11,0,17),fingerwheel(30,8).translate((0,0,15))])
thumb = cut(thumb,cyl(5,-1,24),cyl(8.35,-1,3.55,n=6))
for name,group,height,bed in (
    ('lente inferior','lowerbase',334.5,(157,69)),('lente superior','lente2',366.5,(195,69)),
    ('LED','led',LED_RAIL_Z,(152,187))
):
    add(f'Manípulo traseiro {name}',thumb.rotate((-90,0,0)),3,bed,amber,group,
        (0,73,height),turn=(-90,0,0),visibility='segunda' if group=='lente2' else '')

# Dois M4 usam o rasgo central da torre. A roda fica presa axialmente.
rail_profile = [(-19,49),(19,49),(16.1,57),(-16.1,57)]
focusarm = combine([box(-23,23,56.99,62,204,273),
                    prism(rail_profile,225,272.99),
                    *[box(-8,8,31,58,z0,z1) for z0,z1 in ((205,209.7),(219.3,222))]])
focusarm = cut(focusarm,cyl(M5,204,225,0,FOCUS_SCREW_Y),
               *[yhole(M4,48,63,0,z) for z in FOCUS_MOUNT_Z],
               *[yhole(8.35,48,57.5,0,z,n=6) for z in FOCUS_MOUNT_Z],
               *[yhole(8,58.8,63,x,z) for x in (-15,15) for z in (209,217,229,237)])
# O curso fica no plano XY da impressão e as linhas nos flancos seguem a guia.
add('Guia da torre com berço fixo M5',focusarm,8,(48,54),teal,'objbase',turn=(-90,0,0))

# A sapata envolve os dois flancos da guia e desliza verticalmente.
guide_clearance = [(-19.45,48.65),(19.45,48.65),(15.70,59),(-15.70,59)]
shoe = cut(box(-23,23,44,56.8,-16,16),prism(guide_clearance,-17,17))
# O porta-objetiva imprime com o eixo RMS em Z. A sapata imprime deitada,
# com as linhas de camada paralelas ao curso. Duas superfícies planas unem
# as peças, apertadas por dois M4 fora do eixo óptico e do fuso de foco.
rms_joint_x = (-8,8)
rms_joint_y = 25
focus_rib = prism([(11,-9),(16,-4),(11,-4)],-2.5,2.5).rotate((90,0,90))
objective_mount = combine([cyl(30,-22,0),ring(28,22,-27,-21.95),
                           box(-50,-11.5,-7.5,7.5,-5,0),box(11.5,50,-7.5,7.5,-5,0),
                           box(-13,13,8,20,-5,0),box(-13,13,19.5,30,-2.5,0),focus_rib])
objective_mount = cut(objective_mount,thread(10.03,10.65,RMS_PITCH,-5.7,-1.05),
                      cyl(20.65,-1.55,1),
                      m.Manifold.cylinder(.5,10.31,10.72,circular_segments=96).translate((0,0,-.45)),
                      cyl(17.8,-28,-5.35),
                      *[cyl(M4,-6,1,x,1) for x in (-46,-38,38,46)],
                      *[cyl(M4,-6,1,x,rms_joint_y) for x in rms_joint_x])
add('Porta-objetiva RMS com eixo vertical',objective_mount,8,(108,119),teal,'obj',
    (0,0,244.5),turn=(180,0,0))

# As duas metades da junta somam 5 mm. A face inferior segue reta.
shoe_arm = prism([(20,-5),(45,-5),(45,0),(32.5,0),(30,-2.5),(20,-2.5)],
                 -13,13).rotate((90,0,90))
focus_carriage = cut(combine([shoe,shoe_arm]),
                     cyl(M5,-11,1,0,FOCUS_SCREW_Y),
                     m.Manifold.cylinder(3.35,2.70,5.25,circular_segments=72).translate((0,FOCUS_SCREW_Y,-3.3)),
                     *[cyl(M4,-11,1,x,rms_joint_y) for x in rms_joint_x],
                     box(-5,5,45,49,-17,17))
add('Sapata do foco com braço M5',focus_carriage,8,(54,169),teal,'obj',
    (0,0,244.5),turn=(90,0,0))

focuswheel = cut(fingerwheel(36,9),cyl(M5,-1,10),cyl(9.65,4.7,10,n=6))
add('Roda de foco M5 · peça de reposição',focuswheel,4,(148,28),amber,'wheel',(0,FOCUS_SCREW_Y,210))

# O colar superior conserva o assento no pescoço RMS.
# A saia inferior mais longa mantém a sobreposição na faixa baixa da câmera.
outer = combine([ring(34,30.2,-17,8.25),ring(34,28.28,8.05,13.25)])
inner = combine([ring(29.3,26.8,0,28),ring(29.3,23.7,0,2)])
add('Tubo escuro superior longo',outer,10,(115,110),steel,'obj',(0,0,204.25),visibility='tubo')
add('Tubo escuro inferior longo',inner,10,(170,110),steel,'camera',(0,0,CAMERA_Z+10),visibility='tubo')

lensarm = cut(arm(47,22,9),cyl(LENS_D,2,10),
              *[cyl(M4,-1,11,x,0) for x in (-17.5,17.5)],
              *[cyl(8.25,-1,3.4,x,0,n=6) for x in (-17.5,17.5)])
lenscap = cut(ring(47,23,0,2.6),*[cyl(M4,-1,4,x,0) for x in (-17.5,17.5)])
# O porta-lente desce por gravidade sobre a ponta de um M4 × 20.
lens_lower_base = combine([box(-19,19,35,62,-11,0),box(-19,19,57,62,-4,9),
                           box(-2.4,2.4,61.8,64.7,1,8),
                           box(17,29,44,55,-11,-1),box(21,42,37,54,-11,-1),
                           box(32,45,52,62,-11,-1)])
lens_lower_base = cut(lens_lower_base,box(25.65,36.35,40.65,50.35,-12,0),
                      cyl(M4,-12,0,39,57),cyl(8.35,-7.3,0,39,57,n=6),
                      yhole(M4,55,67,0,4.5))
add('Guia e porca da lente inferior',lens_lower_base,6,(180,157),teal,'lowerbase',
    (0,0,330))
lens_lower = combine([cyl(47,0,9),box(7,19,14,30,0,9),
                        prism([(7,25),(19,25),(36,41),(26,45)],3.6,9),
                        box(26,36,41,50,-13,9),box(29,45,47,62,3.4,9)])
lens_lower = cut(lens_lower,cyl(22,-1,10),cyl(LENS_D,2,10),
                 *[cyl(M4,-1,11,x,0) for x in (-17.5,17.5)],
                 *[cyl(8.25,-1,3.4,x,0,n=6) for x in (-17.5,17.5)])
add('Porta-lente 1 Ø25',lens_lower,6,(111,173),amber,'lente1',(0,0,330),turn=(180,0,0))
lower_knob = combine([cyl(10,0,6),fingerwheel(22,5,8).translate((0,0,5))])
lower_knob = cut(lower_knob,cyl(7.10,-1,3.8),cyl(3.75,-1,11))
lower_knob = combine([lower_knob,*[
    cyl(.68,.75,3.6,3.72*math.cos(i*math.tau/3),3.72*math.sin(i*math.tau/3),n=24)
    for i in range(3)
]])
add('Manípulo de altura da lente inferior',lower_knob.rotate((180,0,0)),6,(183,197),
    amber,'lowerknob',(39,57,313.6),turn=(180,0,0))
add('Anel de retenção lente 1',lenscap,5,(134,136),amber,'lente1',(0,0,339))
add('Porta-lente 2 Ø25',lensarm,5,(189,56),amber,'lente2',(0,0,362),visibility='segunda')
add('Anel de retenção lente 2',lenscap,5,(189,136),amber,'lente2',(0,0,371),visibility='segunda')

# O cartucho existente permanece em z=415. O assento deixa 0,83 mm
# entre o ponto mais alto da lente medida e a ponta modelada do LED.
led_lens_seat = 2
measured_lens_depth = 6.29
ledarm = cut(combine([arm(47,22,LED_ARM_HEIGHT),
                      *[cyl(11.2,0,LED_ARM_HEIGHT,x,0) for x in (-19,19)]]),
             cyl(LENS_D,led_lens_seat,LED_ARM_HEIGHT+1),
             *[cyl(M4,-1,LED_ARM_HEIGHT+1,x,0) for x in (-19,19)],
             *[cyl(8.35,-1,2.4,x,0,n=6) for x in (-19,19)])
cassette = combine([ring(32,14,0,4.9),box(-24.6,24.6,-6.5,6.5,0,4.9)])
cassette = cut(cassette,cyl(14,-1,6),cyl(20.25,1.3,6),
               *[cyl(M4,-1,6,x,0) for x in (-19,19)],
               *[box(x-1.6,x+1.6,-15,-.5,-1,2.8) for x in (-8.7,8.7)],
               *[box(x-2,x+2,-2.5,2.5,-1,2.8) for x in (-8.7,8.7)])
lid = combine([ring(32,16,0,3),box(-24.6,24.6,-5,5,0,3),
               *[box(-2.5,2.5,y-1.1,y+1.1,-1.7,.1) for y in (-8.5,8.5)]])
lid = cut(lid,cyl(16,-.05,4),*[cyl(M4,-1,4,x,0) for x in (-19,19)])
add('Braço inferior do LED com porta-lente Ø25',ledarm,5,(51,109),amber,'led',(0,0,LED_ARM_Z))
add('Cartucho do LED com canais de contato',cassette,5,(49,174),amber,'ledseat',(0,0,415))
add('Presilha do LED com dois parafusos',lid,5,(149,190),blue,'ledcap',(0,0,419.9),turn=(180,0,0))

# Uma lingueta lateral flexiona no plano de impressão e indexa o disco pela borda.
apertures = (9,1,2,3,5,9)
dia_arm = combine([arm(45,18.3,8),box(16,30,-7,7,0,8),
                   box(-5,4,-39.9,-20,0,8),box(3.9,24,-39.9,-37.9,0,8),
                   cyl(2.1,0,10.45,24,-37.45)])
dia_arm = cut(dia_arm,cyl(18.3,-1,9),cyl(M4,-1,9,24,0))

def aperture_number(number,angle):
    segments = (
        (-.85,.85,1.66,2.18),(.68,1.20,.08,1.91),(.68,1.20,-1.91,-.08),
        (-.85,.85,-2.18,-1.66),(-1.20,-.68,-1.91,-.08),
        (-1.20,-.68,.08,1.91),(-.85,.85,-.26,.26),
    )
    digits = {'0':'012345','1':'12','2':'01346','9':'012356','3':'01236','4':'1256','5':'02356','7':'012','8':'0123456'}
    value = str(number)
    for i,digit in enumerate(value):
        shift = (i-(len(value)-1)/2)*2.85
        for segment in digits[digit]:
            x0,x1,y0,y1 = segments[int(segment)]
            yield box(x0+shift,x1+shift,y0,y1,2.22,3).rotate((0,0,angle+90)).translate(
                (31.7*math.cos(math.radians(angle)),31.7*math.sin(math.radians(angle)),0))

dia_disc = cut(cyl(74,0,2.8,n=180),cyl(M4,-1,4),
               *[cyl(d,-1,4,-24*math.cos(i*math.tau/6),-24*math.sin(i*math.tau/6))
                 for i,d in enumerate(apertures)],
               *[cyl(4.0,-1,4,37.55*math.cos(math.radians(-90+i*60)),
                     37.55*math.sin(math.radians(-90+i*60))) for i in range(6)],
               *[mark for i,d in enumerate(apertures) if i for mark in aperture_number(d,-90+i*60)],
               box(-1.65,1.65,-32.2,-31.2,2.2,3),
               *[m.Manifold.cylinder(2.9-h,d/2,d/2+2.9-h,circular_segments=96)
                 .translate((-24*math.cos(i*math.tau/6),-24*math.sin(i*math.tau/6),h))
                 for i,d in enumerate(apertures) for h in [1.2 if i==0 else .6]])
darkfield_mask = combine([
    cyl(7,0,1.2),
    *[box(2.8,5,-.5,.5,0,1.2).rotate((0,0,angle)) for angle in (0,120,240)],
]).translate((-24,0,0))
dia_disc = combine([dia_disc,darkfield_mask])
add('Braço ajustável do diafragma',dia_arm,6,(55,70),teal,'dia',(0,0,307))
add('Disco do diafragma · campo escuro e cinco aberturas',dia_disc,11,(110,110),'#465261','diadisc',(-24,0,306.75))
dia_thumb = combine([cyl(11,0,10),fingerwheel(19,6,8).translate((0,0,8))])
dia_thumb = cut(dia_thumb,cyl(5,-1,15),cyl(8.35,-1,3.55,n=6))
add('Manípulo traseiro do diafragma',dia_thumb.rotate((-90,0,0)),6,(53,150),amber,'dia',
    (0,73,311),turn=(-90,0,0))

# Alternativa de bancada. Coordenadas montadas, roda no extremo superior.
LWL_H = 7.97  # altura montada medida com paquímetro
face = 56-LWL_H
rear = face+6.50
zc = 250.2
def lwl(name,part,x,y,angle=90):
    add('LWL7B · '+name,part,12,(x,y),teal,'lwl',turn=(angle,0,0))

# Porcas embutidas antes de assentar o trilho. Alívio das cabeças da emenda.
fixed = combine([box(-23,23,56,62,204,279),
                 box(-8,8,31,57,205,209.7),box(-8,8,31,56.5,219.3,222)])
fixed = cut(fixed,cyl(M5,204,225,0,37),
            *[yhole(M4,55,63,0,z) for z in FOCUS_MOUNT_Z],
            *[yhole(8.45,55,59.45,0,z,6) for z in FOCUS_MOUNT_Z],
            *[yhole(8,58.8,63,x,z) for x in (-15,15) for z in (209,217,229,237)])
for i,z in enumerate((226.6,272.6)):
    cap=box(-13,13,45.7,55.88,z-4.4,z+4.4)
    # Pontas do trilho em 222.2 e 276.99. Ressalto externo impede migração.
    a,b=277.15,278.8
    if i: cap=combine([cap,box(-4,4,50,55.88,a,b),box(-4,4,49,51,z,b)])
    cap=cut(cap,box(-3.62,3.62,51.21,57,222,277.15))
    for x in (-7.1,7.1):
        fixed=cut(fixed,yhole(M4,55,63,x,z),yhole(8.45,58.5,63,x,z,6))
        cap=cut(cap,yhole(M4,44,57,x,z))
    lwl('Ponte '+('superior' if i else 'inferior'),cap,105,35+i*28)
lwl('Base da coluna',fixed,43,60,-90)
spacer=cut(box(-6,6,72,76.25,228,264),*[yhole(M4,71,77,0,z) for z in FOCUS_MOUNT_Z])
lwl('Calço traseiro M4x20',spacer,150,45)

# Frente rígida e dois grampos independentes. As abas só apoiam nas bordas.
front=combine([shoe_arm.translate((0,0,244.5)),box(-23,23,43,face,237.2,263.2),
               *[box(x,x+13,39.3,face+1,237.2,263.2) for x in (-23,10)],
               box(-23,23,face-.2,face+2.6,237.2,263.2)])
front=cut(front,box(-8.65,8.65,face,52,zc-11.32,zc+11.32),
          box(-4.3,4.3,face,53,237,264),
          cyl(M5,232,246,0,37),
          m.Manifold.cylinder(3.35,2.70,5.25,circular_segments=72).translate((0,37,241.2)),
          *[cyl(M4,233,246,x,rms_joint_y) for x in rms_joint_x])
clamp_x = 17.5
clamp_z = (zc-5.5,zc+5.5)
for i,x in enumerate((-clamp_x,clamp_x)):
    jaw=combine([box(8.7,23,face+2.8,55.55,zc-11,zc+11),
                 box(4.5,10,rear,55.55,zc-6,zc+6)])
    for z in clamp_z:
        front=cut(front,yhole(M4,38,53,x,z))
        jaw=cut(jaw,yhole(M4,49,57,clamp_x,z),yhole(8.45,52.1,57,clamp_x,z,6))
    if not i: jaw=jaw.mirror((1,0,0))
    lwl('Grampo '+str(i+1),jaw,104+i*35,105,-90)
lwl('Sapata M5',front,48,154,-90)

PLATES = ['Colunas e emenda','Base com lastro','Platina XY e manípulos',
          'Anel da câmera e roda de reposição','Porta-lentes e LED','Diafragma e ajuste da lente inferior','Molas da câmera · usar TPU',
          'Foco manual','Forquilha curta da MD500','Curso ampliado da MD500','Disco do diafragma com campo escuro','Foco LWL7B experimental']
CORE = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
PROD = 'http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
BAMBU = 'http://schemas.bambulab.com/package/2021'
REL = 'http://schemas.openxmlformats.org/package/2006/relationships'
MODEL_REL = 'http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel'
IDENTITY = '1 0 0 0 1 0 0 0 1'

def xml(element):
    return ET.tostring(element,encoding='utf-8',xml_declaration=True)

def model_root():
    return ET.Element('model',{'unit':'millimeter','xmlns':CORE,'xmlns:p':PROD,
                              'xmlns:BambuStudio':BAMBU,'requiredextensions':'p'})

def meta(node,key,value):
    return ET.SubElement(node,'metadata',key=key,value=str(value))

def title(node,key,value):
    ET.SubElement(node,'metadata',name=key).text = value

def unique(key):
    return str(uuid5(NAMESPACE_URL,'microscopio-invertido/'+str(key)))

def mesh(solid):
    if solid.status() != m.Error.NoError or len(solid.decompose()) != 1:
        raise ValueError(f'Sólido inválido: {solid.status()}, {len(solid.decompose())} componentes')
    raw = solid.to_mesh()
    result = trimesh.Trimesh(vertices=raw.vert_properties[:,:3].astype(float),
                             faces=raw.tri_verts,process=False)
    if not result.is_watertight or not result.is_winding_consistent or result.volume <= 0:
        raise ValueError('Malha aberta ou com orientação inválida')
    return result

def fmt(v):
    return f'{v:.7g}'

def model_file(obj_id,vertices,faces):
    root = model_root()
    res = ET.SubElement(root,'resources')
    obj = ET.SubElement(res,'object',id=str(obj_id),type='model',attrib={'p:UUID':unique('mesh'+str(obj_id))})
    geometry = ET.SubElement(obj,'mesh')
    nodes = ET.SubElement(geometry,'vertices')
    for x,y,z in vertices:
        ET.SubElement(nodes,'vertex',x=fmt(x),y=fmt(y),z=fmt(z))
    nodes = ET.SubElement(geometry,'triangles')
    for i,j,k in faces:
        ET.SubElement(nodes,'triangle',v1=str(i),v2=str(j),v3=str(k))
    return xml(root)

def assembly():
    output = []
    for p in parts:
        try:
            geo = mesh(p.solid)
        except ValueError as exc:
            raise ValueError(f'{p.name}: {exc}') from exc
        output.append((p,geo))
    return output

def write_3mf(assembly,settings):
    document = model_root()
    title(document,'Application','Creality_Print V7.2.1.5476 Release')
    title(document,'BambuStudio:3mfVersion','1')
    title(document,'Title','Microscópio invertido K1C')
    resources = ET.SubElement(document,'resources')
    build = ET.SubElement(document,'build',{'p:UUID':unique('build')})
    config = ET.Element('config')
    refs = ET.Element('Relationships',xmlns=REL)
    plates = [ET.Element('plate') for _ in PLATES]
    bounds = [[] for _ in PLATES]
    for i,(plate,name) in enumerate(zip(plates,PLATES),1):
        meta(plate,'plater_id',i)
        meta(plate,'plater_name',name)
        meta(plate,'locked','false')
    assembled = ET.Element('assemble')
    path = ROOT/'Microscopio_K1C.3mf'
    with ZipFile(path,'w',ZIP_DEFLATED) as out:
        for i,(part,geo) in enumerate(assembly,1):
            geo = mesh(part.solid.rotate(part.turn))
            midpoint = geo.bounds.mean(axis=0)
            center = np.array([midpoint[0],midpoint[1],geo.bounds[0,2]])
            vertex = geo.vertices-center
            bed = np.array([*part.bed,0])
            lo,hi = geo.bounds-center+bed
            if np.any(lo[:2]<2) or np.any(hi[:2]>218) or hi[2]>250:
                raise ValueError(f'Fora da mesa: {part.name}: {lo} {hi}')
            for other,a,b in bounds[part.plate-1]:
                if np.all(np.minimum(hi[:2],b[:2])-np.maximum(lo[:2],a[:2])>0):
                    raise ValueError(f'Mesas sobrepostas: {part.name} / {other}')
            bounds[part.plate-1].append((part.name,lo,hi))
            print(f'{part.plate}  {part.name:42s} {hi-lo}')
            child, parent = i*2-1,i*2
            mesh_path = f'/3D/Objects/object_{i}.model'
            ET.SubElement(refs,'Relationship',Id=f'rel-{i}',Type=MODEL_REL,Target=mesh_path)
            out.writestr(mesh_path[1:],model_file(child,vertex,geo.faces))
            obj = ET.SubElement(resources,'object',id=str(parent),type='model',attrib={'p:UUID':unique(parent)})
            ET.SubElement(ET.SubElement(obj,'components'),'component',
                          {'p:path':mesh_path,'objectid':str(child),'p:UUID':unique('component'+str(i)),
                           'transform':IDENTITY+' 0 0 0'})
            x,y,z = bed
            column = (part.plate-1) % math.ceil(math.sqrt(len(PLATES)))
            row = (part.plate-1) // math.ceil(math.sqrt(len(PLATES)))
            transform = f'{IDENTITY} {fmt(x+264*column)} {fmt(y-264*row)} 0'
            ET.SubElement(build,'item',objectid=str(parent),transform=transform,printable='1',
                          attrib={'p:UUID':unique('item'+str(i))})
            node = ET.SubElement(config,'object',id=str(parent))
            meta(node,'name',part.name)
            meta(node,'extruder',2 if part.plate == 7 else 1)
            if part.plate in (4,8,9,10,11,12):
                meta(node,'layer_height','0.12')
            if part.solid is focus_carriage or part.solid is front:
                meta(node,'enable_support','1')
                meta(node,'support_on_build_plate_only','1')
                meta(node,'brim_type','outer_only')
                meta(node,'brim_width','4')
            if part.name.startswith(('Coluna','Tubo escuro')):
                meta(node,'brim_type','outer_only')
                meta(node,'brim_width','1.5' if part.name.startswith('Coluna') else '3')
            sub = ET.SubElement(node,'part',id=str(child),subtype='normal_part')
            meta(sub,'name',part.name)
            meta(sub,'matrix','1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1')
            ET.SubElement(sub,'mesh_stat',dict.fromkeys(('edges_fixed','degenerate_facets','facets_removed',
                                                        'facets_reversed','backwards_edges'),'0'))
            instance = ET.SubElement(plates[part.plate-1],'model_instance')
            meta(instance,'object_id',parent)
            meta(instance,'instance_id',0)
            meta(instance,'identify_id',i)
            ET.SubElement(assembled,'assemble_item',object_id=str(parent),instance_id='0',
                          transform=transform,offset='0 0 0')
        config.extend(plates)
        config.append(assembled)
        out.writestr('3D/3dmodel.model',xml(document))
        out.writestr('3D/_rels/3dmodel.model.rels',xml(refs))
        root_rel = ET.Element('Relationships',xmlns=REL)
        ET.SubElement(root_rel,'Relationship',Id='rel-model',Type=MODEL_REL,Target='/3D/3dmodel.model')
        out.writestr('_rels/.rels',xml(root_rel))
        types = ET.Element('Types',xmlns='http://schemas.openxmlformats.org/package/2006/content-types')
        for ext,typ in [('rels','application/vnd.openxmlformats-package.relationships+xml'),
                        ('model','application/vnd.ms-package.3dmanufacturing-3dmodel+xml'),
                        ('config','application/octet-stream')]:
            ET.SubElement(types,'Default',Extension=ext,ContentType=typ)
        out.writestr('[Content_Types].xml',xml(types))
        out.writestr('Metadata/project_settings.config',settings)
        out.writestr('Metadata/model_settings.config',xml(config))

def representation(geometry,name,group,position,color,visibility='',angle=0):
    geo = mesh(geometry)
    return dict(name=name,group=group,position=position,color=color,visibility=visibility,angle=angle,
                vertices=geo.vertices.astype('<f4').tobytes().hex(),
                faces=geo.faces.astype('<u4').tobytes().hex())

def hardware():
    metal = '#b7c1c9'
    items = []

    def show(solid,label,group,position,color=metal,visibility='ferragens'):
        items.append(representation(solid,label,group,position,color,visibility))

    def screw(d,length,group,position,label,orientation=(0,0,0),head=True):
        shape = cyl(d,-length,.1)
        if head:
            shape = combine([shape,cyl(d*1.72,0,d*.63)])
        show(shape.rotate(orientation),label,group,position)

    def nut(d,across,height,group,position,orientation=(0,0,0)):
        shape = (cyl(across/math.cos(math.pi/6),0,height,n=6)-cyl(d,-1,height+1))
        show(shape.rotate(orientation),f'Porca M{d}',group,position)

    for label,group,z in (

        ('lente inferior','lowerbase',334.5),('lente superior','lente2',366.5),('LED','led',LED_RAIL_Z),('diafragma','dia',311)
    ):
        screw(4,20,group,(0,57,z),f'M4 × 20 do trilho · {label}',(90,0,0))
        nut(4,7,3.2,group,(0,73,z),(-90,0,0))
    for x in (-15,15):
        for z,y,l in ((23,58,20),(209,62,20),(217,62,20),(229,62,20),(237,62,20),(287,57,20),(297,57,20)):
            screw(4,l,'estrutura',(x,y,z),'M4 × 20 · fixação estrutural',(90,0,0))
            nut(4,7,3.2,'estrutura',(x,76 if z in (209,217,229,237) else 72,z),(-90,0,0))

    lens_screw = combine([cyl(4,-20,.1),cyl(7,0,4)]).rotate((180,0,0))
    show(lens_screw,'M4 × 20 · altura da lente inferior','lowerknob',(39,57,313.4))
    nut(4,7,3.2,'lowerbase',(39,57,322.7))
    screw(4,16,'dia',(-24,0,303.95),'M4 × 16 · eixo do diafragma',(180,0,0))
    nut(4,7,3.2,'dia',(-24,0,315))
    for x in (-42,42):
        z = CAMERA_Z+8.5
        screw(4,20,'camera',(x,12,z),'M4 × 20 · calibração da MD500',(-90,0,0))
        nut(4,7,3.2,'camera',(x,-4,z),(90,0,0))
    for x in (-46,-38,38,46):
        screw(4,16,'obj',(x,1,244.5),'M4 × 16 · união da ponte ao carro')
    for x in (-21,21):
        screw(4,20,'camera',(x,1,CAMERA_Z+10),'M4 × 20 · fixação das guias inferiores')
    for group,z in (('lente1',341.6),('lente2',373.6)):
        for x in (-17.5,17.5):
            screw(4,12,group,(x,0,z),'M4 × 12 · anel de retenção da lente')
            nut(4,7,3.2,group,(x,0,z-11.6+3.4),(180,0,0))

    for x in (-19,19):
        screw(4,20,'ledscrews',(x,0,422.9),'M4 × 20 · presilha do LED')
        nut(4,7,3.2,'led',(x,0,LED_ARM_Z+2.4),(180,0,0))
    for z in FOCUS_MOUNT_Z:
        screw(4,20,'objbase',(0,72,z),'M4 × 20 · guia de foco na torre',(-90,0,0))
        nut(4,7,3.2,'objbase',(0,57.5,z),(90,0,0))
    for item in items:
        if item['group']=='objbase':
            item['guide']='printed'
    start=len(items)
    for z in FOCUS_MOUNT_Z:
        screw(4,20,'objbase',(0,76.25,z),'M4 × 20 · base LWL7B',(-90,0,0))
        nut(4,7,3.2,'objbase',(0,59.45,z),(90,0,0))
    for group,xs,zs,y,seat in [('objbase',(-7.1,7.1),(226.6,272.6),45.7,58.5),
                               ('obj',(-clamp_x,clamp_x),clamp_z,39.3,52.1)]:
        for x in xs:
            for z in zs:
                screw(4,16,group,(x,y,z),'M4 × 16 · LWL7B',(90,0,0))
                nut(4,7,3.2,group,(x,seat,z),(-90,0,0))
    for item in items[start:]:
        item['guide']='metal'
        if item['group']=='obj':
            x,y,_=item['position']
            item['split']=[0,-54,0] if y<50 else [0,34,0]
    lead = combine([cyl(4.95,-50,-2.5),m.Manifold.cylinder(2.8,2.4,4.7,circular_segments=72).translate((0,0,-2.8))])
    show(lead,'M5 × 50 escareado · fuso de ajuste fino','obj',(0,FOCUS_SCREW_Y,244.5))
    nut(5,8,3.9,'obj',(0,FOCUS_SCREW_Y,239.5),(180,0,0))
    nut(5,8,3.9,'wheel',(0,FOCUS_SCREW_Y,214.7))
    for x in rms_joint_x:
        screw(4,16,'obj',(x,rms_joint_y,244.5),'M4 × 16 · união do porta-objetiva à sapata')
        nut(4,7,3.2,'obj',(x,rms_joint_y,239.5),(180,0,0))
    return items


def write_view(assembly,bundle):
    import base64
    import gzip

    data = []
    for p,_ in assembly:
        if p.group == "lwl":
            moving = p.solid is front or 'Grampo' in p.name
            data.append(dict(representation(p.solid,p.name,'obj' if moving else 'objbase',
                                            p.shift,amber if moving else teal),guide='metal'))
            if moving:
                data[-1]['split']=[0,-28,0] if p.solid is front else [(-19 if p.name.endswith('1') else 19),8,0]
                if p.solid is not front:
                    data[-1]['color']='#b58bea'
            continue
        solid = p.solid
        if solid is dia_arm:
            solid = solid.rotate((0,180,0)).translate((0,0,8))
        elif solid is dia_disc:
            solid = solid.rotate((0,180,0))
        data.append(representation(solid,p.name,p.group,p.shift,p.color,p.visibility,p.angle))
        if solid is focusarm or solid is focus_carriage:
            data[-1]['guide']='printed'
    track=box(-3.48,3.48,51.21,56,222.2,276.99)
    block=box(-8.5,8.5,face,rear,zc-11.165,zc+11.165)-box(-4,4,51.21,56,230,270)
    for solid,label,group in [(track,'Trilho LWL7B','objbase'),(block,'Carrinho LWL7B','obj')]:
        data.append(dict(representation(solid,label,group,(0,0,0),'#cad4de' if group=='obj' else '#718999'),
                         guide='metal',split=[0,0,0]))
    # As molas já comprimidas aparecem na montagem, na altura do batente.
    compressed_pad = cut(box(-3.1,3.1,-4.05,4.05,0,1.7),
                         box(-3.5,3.5,-3.18,3.18,.43,1.16))
    data += [representation(compressed_pad,
                            'Mola TPU · compressão ilustrada','camfork',(x,0,CAMERA_Z-23.45),'#76a8bb')
             for x in (-9.8,9.8)]
    star = cut(cyl(19.68,0,1.7),
               *[cyl(4.5,-1,2.7,10.45*math.cos(math.radians(angle)),
                     10.45*math.sin(math.radians(angle)),n=40)
                 for angle in range(30,360,60)])
    data += [
        representation(combine([cyl(26.97,-21.75,0),cyl(23.14,-.1,13)]),
                       'AmScope MD500','camunit',(0,0,CAMERA_Z),'#222b32'),
        representation(combine([cyl(19.52,-4.5,.1),cyl(24.13,0,22),cyl(23,21.9,37),cyl(17,36.9,44.5)]),
                       'Objetiva 20× · envelope pelas fotos','obj',(0,0,244.5),'#d0bea6'),
        representation(box(-40.1,40.1,-13.1,13.1,0,1.25),'U-Slide','amostra',(0,0,290),'#a2e3d3'),
        representation(cyl(24.94,0,measured_lens_depth),'Lente inferior','lente1',(0,0,332),'#b6dad7'),
        representation(cyl(24.94,0,measured_lens_depth),'Terceira lente opcional','lente2',(0,0,364),'#b6dad7','segunda'),
        representation(cyl(24.94,0,measured_lens_depth),'Envelope da lente junto ao LED','ledlens',
                       (0,0,LED_ARM_Z+led_lens_seat),'#b6dad7'),
        representation(combine([star,cyl(5,-2.3,.1)]),
                       'LED estrela · emissor para baixo','ledchip',(0,0,416.3),'#d0d5da'),
        representation(cyl(4,-.38,0), 'Emissor do LED','ledchip',(0,0,414),'#ffe283'),
        *[representation(box(x-1.1,x+1.1,-13,1.4,0,.42),
                         f'Contato de lâmina {sign} · exemplo de posição','ledcontacts',
                         (0,0,416.02),color)
          for x,sign,color in [(-8.7,'+', '#e26051'),(8.7,'−','#64a8e8')]],
        representation(combine([box(-5,5,-4,4,-21.3,-.05),
                                box(-3,3,-32,0,-29,-20.8),
                                cyl(6,-29,-13)]),
                       'Envelope estimado do USB','usb',(0,0,CAMERA_Z-21.75),'#a16fd1'),
    ]
    data.extend(hardware())
    payload = base64.b64encode(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0)).decode()
    page = (SOURCE/'visual.html').read_text()
    script = bundle.read_text()
    (ROOT/'Microscopio_3D.html').write_text(page.replace('<!--GEOMETRIA-->',payload)
                                          .replace('/*VISUALIZADOR*/',script))

if __name__ == '__main__':
    assembly_data = assembly()
    write_3mf(assembly_data,(SOURCE/'Materiais_K1C.json').read_bytes())
    if len(sys.argv)>1:
        write_view(assembly_data,Path(sys.argv[1]))
