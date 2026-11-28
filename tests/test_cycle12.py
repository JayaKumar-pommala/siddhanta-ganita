import unittest
from fractions import Fraction as F
from src.lilavati_timber_heaps import *
from src.lilavati_procedures import lamp_height

class Cycle12Tests(unittest.TestCase):
    def test_saw_originals(self):
        self.assertEqual(longitudinal_saw_area(20,16,100,4),F(25,2))
        self.assertEqual(transverse_saw_area(32,16,9),8)
    def test_open_heaps(self):
        self.assertEqual([grain_heap_estimate(60,g) for g in ('coarse','fine','awned')],[600,F(6000,11),F(2000,3)])
    def test_corner_heaps(self):
        for pos,c,m in [('wall',30,2),('inner',15,4),('outer',45,F(4,3))]:
            for grain,ans in [('coarse',600),('fine',F(6000,11)),('awned',F(2000,3))]:
                self.assertEqual(grain_heap_estimate(c,grain,pos),ans/m)
    def test_lamp_original(self):
        self.assertEqual(lamp_ground_distance(12,66,16),72)
        self.assertEqual(lamp_height(12,72,16),66)
    def test_scaled_measurements(self):
        for s in range(1,31):
            self.assertEqual(longitudinal_saw_area(20*s,16*s,100*s,4),F(25,2)*s*s)
            self.assertEqual(transverse_saw_area(32*s,16*s,9),8*s*s)
            for g in ('coarse','fine','awned'):
                self.assertEqual(grain_heap_estimate(60*s,g),grain_heap_estimate(60,g)*s**3)
        for g in range(1,11):
            for h in range(g+1,g+11):
                for s in range(1,11):
                    d=lamp_ground_distance(g,h,s)
                    self.assertEqual(lamp_height(g,d,s),h)
    def test_invalid(self):
        for fn,args in [(longitudinal_saw_area,(1,1,1,0)),(transverse_saw_area,(1,0,1)),(grain_heap_estimate,(0,)),(lamp_ground_distance,(12,12,3))]:
            with self.assertRaises(ValueError): fn(*args)
