import unittest
from fractions import Fraction as F
from src.chakravala import State,chakravala,small_kshepa_completion
from src.astronomy_math import reference_rising_derived
from src.zero_retained import RetainedZeroTrace,solve_retained_example
from src.instrument_plan import globe_construction_plan

class Pass4(unittest.TestCase):
    def test_offsets(self):
        for d,s in [(2,State(2,1,2)),(3,State(1,1,-2)),(5,State(3,1,4)),(61,State(39,5,-4)),(12,State(4,1,4)),(2,State(2,2,-4))]:
            p=small_kshepa_completion(d,s);self.assertEqual(p.x*p.x-d*p.y*p.y,1)
        with self.assertRaises(ValueError): small_kshepa_completion(5,State(1,1,2))
    def test_shortcut_optional(self):
        old,new=chakravala(61),chakravala(61,small_kshepa=True)
        self.assertEqual(old.solution,new.solution);self.assertEqual(len(old.multipliers),6);self.assertEqual(len(new.multipliers),1)
        self.assertEqual(new.completion_method,'small_kshepa_reconstruction')
    def test_rising(self):
        p=reference_rising_derived();self.assertEqual(sum(p),5400);self.assertTrue(all(abs(x-y)<2 for x,y in zip(p,(1670,1795,1935))))
    def test_retained_zero(self):
        x,t=solve_retained_example(63);self.assertEqual(x,14);self.assertEqual(t.displayed_zero,0);self.assertEqual(t.restore_prescribed_sequence(),63)
        self.assertEqual(RetainedZeroTrace(3).scale(0).restore_prescribed_sequence(),0)
        with self.assertRaises(TypeError): RetainedZeroTrace(2.0)
    def test_instrument_plan(self):
        self.assertEqual(globe_construction_plan(15)['chosen_globe_radius'],F(15,2));self.assertTrue(globe_construction_plan(15)['unresolved'])
        with self.assertRaises(ValueError):globe_construction_plan(0)
