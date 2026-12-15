import unittest, tempfile, struct
from pathlib import Path
import numpy as np
from cell_map import blur,translate,track,score_group,estimate
from cell_mesh import export_glb,geometry
from cell_check import consensus
from patterns import render

class MapTests(unittest.TestCase):
    def test_large_translation(self):
        ref=blur(np.random.default_rng(42).normal(size=(512,512)).astype('float32'),2)
        result=track(ref,translate(ref,-48,21))
        np.testing.assert_allclose(result[:2],[48,-21],atol=.1)
        self.assertGreater(result[2],.99)

    def test_disparity_sign_and_drift(self):
        ref=blur(np.random.default_rng(7).normal(size=(512,512)).astype('float32'),2)
        offsets={};drift={};images={}
        for i,(dx,dy) in enumerate([(24,0),(-24,0),(0,24),(0,-24)]):
            offsets[i]=[dx+5,dy-4,1]
            drift[i]=(5,-4)
            images[i]=translate(ref,-dx*1.125-5,-dy*1.125+4)
        z,s,m=estimate(score_group(ref,images,offsets,list(images),drift))
        np.testing.assert_allclose(np.median(z),3,atol=.05)
        self.assertGreater(np.mean(s),.99)
        self.assertGreater(np.median(m),.4)

    def test_disagreement(self):
        def sample(z):
            return np.array([[[z]],[[.8]],[[.08]]])
        z,_=consensus([sample(d) for d in [1,1.1,1.2,6]])
        self.assertAlmostEqual(z.item(),1.1)
        z,_=consensus([sample(d) for d in [-5,0,4]])
        self.assertTrue(np.isnan(z.item()))

    def test_mesh_gaps(self):
        z=np.zeros((5,5));z[2,2]=np.nan
        surface=np.full((5,5),128)
        pts,faces,col=geometry(z,surface)
        self.assertEqual(len(faces),26)
        self.assertTrue(np.all(faces<len(pts)))
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'shape.glb'
            export_glb(f,z,surface)
            self.assertEqual(struct.unpack('<4sII',f.read_bytes()[:12]),(b'glTF',2,f.stat().st_size))

    def test_annular_sectors(self):
        sectors=[render(dict(k=12,r=8,inner=6,annular=True,x=205,y=176,angle=i*90-45,end=i*90+45))[0].astype(int) for i in range(4)]
        ring=render(dict(k=6,r=8,inner=6,x=205,y=176))[0]
        np.testing.assert_array_equal(sum(sectors),ring)

    def test_combine_does_not_fill_conflicts(self):
        from cell_check import combine_maps
        layers=np.array([[[np.nan,1,1,1]],[[np.nan,np.nan,1.4,4]]])
        agreement,union=combine_maps(layers).values()
        np.testing.assert_allclose(agreement,[[np.nan,np.nan,1.2,np.nan]],equal_nan=True)
        np.testing.assert_allclose(union,[[np.nan,1,1.2,np.nan]],equal_nan=True)
