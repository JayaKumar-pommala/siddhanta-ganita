import unittest
from fractions import Fraction as F
from src.units import kala_to_vikala,vikala_to_kala
from src.prana import nadi_to_prana,prana_to_nadi,vinadi_to_prana
from src.calendar_counts import received_cycle_counts,body_ahoratra
from src.plane_geometry import circumference_ab

class Cycle15Pass2(unittest.TestCase):
    def test_subdivision_roundtrip(self):
        for x in (0,1,-1,F(7,11),21600):
            self.assertEqual(vikala_to_kala(kala_to_vikala(x)),x)
            self.assertEqual(prana_to_nadi(nadi_to_prana(x)),x)
    def test_time_subdivisions(self):
        self.assertEqual(vinadi_to_prana(60),360)
        self.assertEqual(nadi_to_prana(60),21600)
    def test_cycle_counts(self):
        c=received_cycle_counts()
        self.assertEqual((c.lunar_months,c.solar_months,c.intercalary_months,c.lunar_days,c.omitted_tithis),(53433336,51840000,1593336,1603000080,25082252))
    def test_body_ahoratra(self):
        self.assertEqual(body_ahoratra(F(5,2),900),F(86405,4))
        self.assertEqual(body_ahoratra(-60,1800),21540)
        self.assertEqual(body_ahoratra(0,1800),21600)
    def test_body_invalid(self):
        for motion,rising in [(60,0),(60,-1),(-21600,1800)]:
            with self.assertRaises(ValueError):body_ahoratra(motion,rising)
    def test_ab_circumference(self):
        self.assertEqual(circumference_ab(20000),62832)
        self.assertEqual(circumference_ab(1),F(3927,1250))
        with self.assertRaises(ValueError):circumference_ab(0)
    def test_float_rejection(self):
        for f in (kala_to_vikala,vikala_to_kala,nadi_to_prana,vinadi_to_prana,prana_to_nadi):
            with self.assertRaises(TypeError):f(0.5)
