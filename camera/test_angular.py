import unittest
import numpy as np
from angular import patterns
from relief import match,tracks

class AngularTest(unittest.TestCase):
    def test_pairs(self):
        seq=list(patterns(270,259,200))
        self.assertEqual(len(seq),38)
        d={p['label']:p for p in seq}
        self.assertEqual(len(d),38)
        self.assertEqual([seq[i]['k'] for i in (0,-1)],[1,1])
        for r in (2,4):
            for i in range(4):
                a,b=[d[f'p{r}_{j}'] for j in (i,i+4)]
                self.assertEqual((a['x']+b['x'],a['y']+b['y']),(540,518))

    def test_motion(self):
        ref=np.random.default_rng(42).integers(0,256,(128,128),dtype=np.uint8)
        pts=np.float32([[46,57],[80,82]])
        flow=match(ref,np.roll(ref,(2,-3),(0,1)),pts)
        np.testing.assert_allclose(flow,[[-3,2],[-3,2]],atol=.1)
        self.assertTrue(np.isnan(match(ref,np.zeros_like(ref),pts)).all())

    def test_no_texture(self):
        with self.assertRaisesRegex(ValueError,'Sem textura'):
            tracks({'center':np.zeros((128,128,3),np.float32)})

class ExposureTest(unittest.TestCase):
    def test_saturated_pair_repeats_with_matched_background(self):
        from unittest.mock import patch,Mock
        from angular import capture_group
        from PIL import Image
        j=Mock(records=[],status={},roi=(0,0,16,16),total=3)
        j.panel.last=j.panel.display_frame.return_value={'id':1,'done':0}
        j.fresh.return_value=(1,3,Image.new('RGB',(16,16),(50,130,100)))
        def shot(p,kind):
            clip=.02 if len(j.records)==2 else 0
            j.records.append(dict(pattern=p,controls=j.settings,frames=[dict(clipped=clip)]))
        j.shot=shot
        group=[dict(k=7,label='left'),dict(k=8,label='right')]
        with patch('controls.controls',side_effect=lambda dev,c:c):
            capture_group(j,'metades',group,200,1000)
        self.assertTrue(all(r['rejected'] for r in j.records[:3]))
        self.assertEqual([r['controls']['exposure'] for r in j.records[3:]],[110]*3)
        self.assertEqual(j.records[-1]['dark_label'],j.records[3]['pattern']['label'])

    def test_clipped_blue_probe_reduces_exposure_before_capture(self):
        from unittest.mock import patch,Mock
        from angular import capture_group
        from PIL import Image
        j=Mock(records=[],status={},roi=(0,0,16,16),total=2)
        j.panel.last=j.panel.display_frame.return_value={'id':1,'done':0}
        j.fresh.side_effect=[(1,3,Image.new('RGB',(16,16),(10,15,b))) for b in (255,150)]
        def shot(p,kind):
            j.records.append(dict(pattern=p,controls=j.settings,frames=[dict(clipped=0)]))
        j.shot=shot
        with patch('controls.controls',side_effect=lambda dev,c:c):
            capture_group(j,'cores',[dict(k=5,label='white')],1000,2500)
        self.assertEqual([r['controls']['exposure'] for r in j.records],[450,450])

class MemoryTest(unittest.TestCase):
    def test_persistent_start_and_limit(self):
        import exposure_memory as m
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'exp.json'
            key=m.key('angular',True,255,40)
            rec=dict(pattern=dict(k=5,label='center'),controls=dict(exposure=100),
                     frames=[dict(peak995=110,clipped=0)])
            m.remember(key,[rec],'001',path)
            self.assertEqual(m.start(key,50,500,path),(108,True))
            self.assertEqual(m.start(key,50,99,path),(99,True))
            self.assertEqual(m.start(m.key('angular',False,255,40),50,500,path),(50,False))
            rec['frames'][0]['clipped']=1
            m.remember(key,[rec],'002',path)
            self.assertEqual(m.read(path)[key]['run'],'001')
