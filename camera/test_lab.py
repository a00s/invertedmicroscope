"""Synthetic tests only. No USB, camera or experiment storage required."""
import unittest
from unittest.mock import patch
import tempfile,json
import numpy as np
from optics import geometry,orientation,line_center,fit_center,displacement,dpc
from patterns import render,active
from acquisition import save,Path
from display import DisplayController

class Lab(unittest.TestCase):
    def test_patterns(self):
        for k in range(1,31):
            img,args,packed=render(dict(k=k,mask='010/111/010'))
            self.assertEqual(packed.nbytes,434312)
            self.assertFalse(img[~active].any())
            self.assertEqual(img.any(),k!=1)
    def test_lines(self):
        for k,mode in [(17,'H'),(18,'V')]:
            img,args,_=render(dict(k=k,w=1,r=466))
            self.assertEqual(args[0],mode)
            self.assertEqual(np.count_nonzero(img[:,:,0]),466)
    def test_profiles(self):
        profile=[(i,max(0,6-abs(i-307))) for i in range(297,318)]
        self.assertAlmostEqual(line_center(profile,.15)['center'],307)
        with self.assertRaises(ValueError):line_center([(1,1),(2,1),(3,1)],.5)
    def test_shifted_circle(self):
        pts=[[x,y,100/(1+np.exp((np.hypot(x-215,y-251)-82)/7))] for x in range(40,420,15) for y in range(40,420,15)]
        f=fit_center(pts)
        np.testing.assert_allclose([f['cx'],f['cy']],[215,251],atol=1)
    def test_model(self):
        g=geometry(300,200,dict(cx=200,cy=200,pitch=.0775,h=30,index=1,na=.25))
        self.assertAlmostEqual(g['mm'][0],7.75)
        self.assertAlmostEqual(g['limit_mm'],7.746,places=3)
    def test_transform(self):
        points=np.array([[1,0],[0,1],[0,-1],[-1,0]])
        for t in (0,.157,1.56,4.71):
            for mirror in (-1,1):
                M=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])@np.diag([mirror,1])
                fit=orientation(points,points@M.T+[12,4])
                np.testing.assert_allclose(M@fit['inverse'],np.eye(2),atol=1e-10)
                self.assertEqual(fit['mirror'],mirror<0)
    def test_shift(self):
        a=np.random.default_rng(42).normal(size=(128,128))
        self.assertEqual(displacement(a,np.roll(a,(3,-5),axis=(0,1)))[0],[-5,3])
    def test_dpc(self):
        a=np.array([[10,30],[255,10]])
        b=np.array([[30,10],[255,10]])
        v=dpc([a,b,a,b],0)
        self.assertTrue(v['horizontal'][0,0]>0>v['horizontal'][0,1])
        self.assertTrue(np.isnan(v['horizontal'][1,0]))
    def test_timeout(self):
        d=DisplayController()
        with patch.object(d,'connect'),patch.object(d,'receive',side_effect=TimeoutError),patch.object(d,'link'):
            with self.assertRaises(TimeoutError):d.clear()
            self.assertEqual(d.last,{})
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'calibration.json'
            data={'center':[129,152],'target':[512,100]}
            save(path,data)
            self.assertEqual(json.loads(path.read_text()),data)


class LineSweep(unittest.TestCase):
    def test_saturated_retry(self):
        from acquisition import Acquisition
        a=Acquisition(None,None,None)
        a.cfg={'target':{'x':10,'y':20}}
        a.records=[]; a.cal={};a.roi=(0,0,128,128)
        def shot(p,*args):
            k=p['k']
            clip=0
            if k in (7,9): v=90 if p['x' if k==7 else 'y']>270 else 0
            elif k in (17,18):
                v=max(0,10-abs(p['x' if k==18 else 'y']-270))
                if p['level']==255 and k==17:clip=.1
            else:v=0 if k==1 else 90
            a.records.append(dict(frames=[dict(rgb=[v]*3,clipped=clip)]))
            return np.array([v])
        a.shot=shot
        with patch.object(a,'panel'),patch('acquisition.time.sleep'):
            a.lines()
        self.assertEqual(a.cal['center']['axes']['y']['level'],160)
        self.assertEqual(a.cal['center']['axes']['x']['level'],255)
        self.assertEqual(a.cal["center"]["level"],255)
        self.assertEqual(a.cal["center"]["spot_radius"],0)
        img,args,_=render(dict(k=3,x=269,y=307,level=255))
        self.assertEqual(np.count_nonzero(img.any(axis=2)),1)
        self.assertEqual(args,("D",255,269,307,0,65535))

class Synchronization(unittest.TestCase):
    def test_discards_and_source(self):
        from acquisition import Acquisition
        from PIL import Image
        from unittest.mock import Mock
        import time
        panel=Mock()
        panel.last={'id':22}
        panel.get_status.return_value={'connected':True}
        t=time.monotonic()
        panel.display_frame.return_value={'done':t,'id':22}
        calls=[]
        def fresh(prev,cutoff):
            calls.append(cutoff)
            return prev+1,cutoff+.45,Image.new('RGB',(16,16),(prev+1,)*3)
        a=Acquisition(panel,None,fresh)
        a.cfg=dict(settle=1100,discard=2,frames=1,h=0,cx=0,cy=0,pitch=.078)
        a.roi=(0,0,16,16)
        a.settings={'exposure':500}
        a.status={'readings':[]}
        a.records=[]
        a.total=1
        with tempfile.TemporaryDirectory() as temp:
            a.folder=Path(temp)
            for name in ('raw','patterns','logs'):(a.folder/name).mkdir()
            result=a.shot(dict(k=5))
            self.assertAlmostEqual(result.mean(),3)
            self.assertEqual(len(calls),3)
            self.assertGreaterEqual(calls[0],t+1.1)
            panel.get_status.return_value={'connected':False}
            with self.assertRaises(ValueError):a.shot(dict(k=5))
            self.assertEqual(len(a.records),1)

class SearchHistory(unittest.TestCase):
    def test_local_and_moved(self):
        from acquisition import Acquisition
        for sx,sy,expected in [(270,270,[]),(268,271,[]),(200,270,[7]),(40,400,[7,9])]:
            a=Acquisition(None,None,None)
            a.cfg={'target':{'x':10,'y':20}}
            a.records=[]; a.cal={};a.roi=(0,0,64,64)
            kinds=[]
            def shot(p,*args):
                k=p['k']
                kinds.append(k)
                if k in (7,9): v=90 if p['x' if k==7 else 'y']>270 else 0
                elif k in (17,18): v=max(0,10-abs(p['x' if k==18 else 'y']-270))
                else:v=0 if k==1 else 90
                a.records.append(dict(frames=[dict(rgb=[v]*3,clipped=0)]))
                return np.array([v])
            a.shot=shot
            with patch.object(a,'panel'),patch('acquisition.time.sleep'):
                a.lines(dict(x=sx,y=sy,id='synthetic'))
            self.assertEqual(sorted(set(kinds)&{7,9}),expected)
            self.assertEqual(kinds[-1],3)
            for q in ['cx','cy']:self.assertAlmostEqual(a.cal['center'][q],270,delta=.6)
    def test_history(self):
        from acquisition import previous_center
        with tempfile.TemporaryDirectory() as t,patch('acquisition.ROOT',Path(t)):
            self.assertIsNone(previous_center())
            for name in ['001','002','003']:(Path(t)/name).mkdir()
            save(Path(t)/'001/calibration.json',{'center':dict(cx=272,cy=308,axes={k:dict(width=10) for k in 'xy'})})
            save(Path(t)/'002/calibration.json',{})
            (Path(t)/'003/calibration.json').write_text('{')
            self.assertEqual(previous_center(),dict(id='001',x=272,y=308))

class ExposureRetry(unittest.TestCase):
    def test_dim_and_saturated(self):
        from acquisition import Acquisition
        from unittest.mock import Mock
        for saturated in (True,False):
            a=Acquisition(Mock(),'synthetic',None)
            a.cfg=dict(target=dict(x=20,y=20),width=64)
            a.roi=(0,0,64,64)
            a.records=[]; a.cal={}; a.settings=dict(exposure=500)
            def shot(p,*args):
                k=p['k']
                high=a.settings['exposure']>500
                clip=0
                if k==1:v=0
                elif k==2:
                    v=85 if high else 25
                    clip=float(high and saturated)
                elif k in (7,9):v=100 if p['x' if k==7 else 'y']>270 else 0
                elif k in (17,18):v=max(0,10-abs(p['x' if k==18 else 'y']-270))
                else:v=1
                a.records.append(dict(frames=[dict(rgb=[v]*3,clipped=clip)]))
                return np.array([v])
            a.shot=shot
            with patch('acquisition.controls',side_effect=lambda d,c:c),patch('acquisition.time.sleep'),patch.object(a.cancel,'wait',return_value=False):
                a.lines()
            self.assertEqual(a.cal['metered_controls']['exposure'],500 if saturated else 1700)
            self.assertEqual(a.cal['center']['spot_radius'],0)

class RelativeContrast(unittest.TestCase):
    def test_scale_and_offset(self):
        points=[(x,max(0,1-abs(x-10)/6)) for x in range(21)]
        for scale,base in [(1,0),(.07,2),(22,18)]:
            fit=line_center([(x,y*scale+base) for x,y in points],.002)
            self.assertAlmostEqual(fit['center'],10)
            self.assertAlmostEqual(fit['threshold'],base+scale*5/12)
    def test_noise_and_spike(self):
        for v in ([0,.01,.02,.01,0],[0,0,10,0,0]):
            with self.assertRaises(ValueError):line_center(list(enumerate(v)),.01)
