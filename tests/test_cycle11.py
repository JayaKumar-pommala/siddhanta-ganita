"""Exact original examples and independently computed comparison identities."""
import unittest
from fractions import Fraction as F
from src.karani import Karani,rational_root
from src.lilavati_quadrilateral_measure import (
    is_aksetra,abadha_measure,four_factor_phala,equal_side_diagonal,
    equal_diagonal_rectangle,equal_height_phala)
from src.lilavati_procedures import triangle_measure
from src.lilavati_proportion_and_geometry import parallel_side_geometry

class Cycle11(unittest.TestCase):
    def test_164_two_impossible_examples(self):
        self.assertTrue(is_aksetra(3,6,2,12))
        self.assertTrue(is_aksetra(2,6,3,12))
        self.assertTrue(is_aksetra(3,6,9))
        self.assertFalse(is_aksetra(3,6,8))
        self.assertFalse(is_aksetra(2,6,3,10))
    def test_167_internal(self):
        self.assertEqual(abadha_measure(14,13,15),(5,9,Karani(144),Karani(7056)))
    def test_168_external(self):
        self.assertEqual(abadha_measure(9,10,17),(-6,15,Karani(64),Karani(1296)))
        self.assertEqual(abadha_measure(9,17,10),(15,-6,Karani(64),Karani(1296)))
    def test_170_coarse_and_actual(self):
        self.assertEqual(four_factor_phala(14,9,13,12),('अस्फुट',Karani(19800)))
        self.assertEqual(equal_height_phala(14,9,12,parallel=True),138)
        self.assertEqual(four_factor_phala(14,13,15),('स्पष्ट',Karani(7056)))
        self.assertTrue(140**2<19800<141**2)
    def test_174_rhombi(self):
        for p,q,area in [(30,40,600),(14,48,336)]:
            self.assertEqual(equal_side_diagonal(25,p),(Karani(q*q),Karani(area*area)))
        self.assertEqual(equal_diagonal_rectangle(25,25),(Karani(1250),625))
        self.assertEqual(equal_diagonal_rectangle(6,8),(Karani(100),48))
    def test_171_nonunique(self):
        # Same four sides, three different areas and diagonal pairs.
        self.assertEqual(len({600,336,625}),3)
        self.assertEqual(four_factor_phala(25,25,25,25),('अस्फुट',Karani(625**2)))
    def test_175_overhang(self):
        self.assertEqual(four_factor_phala(11,22,13,20),('अस्फुट',Karani(62920)))
        self.assertEqual(equal_height_phala(22,11,12,parallel=True),198)
        self.assertEqual(F(5*12,2)+6*12+F(16*12,2),198)
        self.assertTrue(250**2<62920<251**2)
        x,h2,*_=parallel_side_geometry(22,11,13,20)
        self.assertEqual((x,h2),(-5,144))
    def test_triangle_grid(self):
        for b in range(1,21):
            for l in range(1,21):
                for r in range(1,21):
                    if 2*max(b,l,r)>=b+l+r: continue
                    x,y,h,A=abadha_measure(b,l,r)
                    self.assertEqual(x+y,b)
                    self.assertEqual(l*l-x*x,r*r-y*y)
                    self.assertEqual((x,y,h,A),triangle_measure(b,l,r))
                    self.assertEqual(four_factor_phala(b,l,r)[1],A)
    def test_equal_side_grid(self):
        for a in range(1,31):
            for p in range(1,2*a):
                q,area=equal_side_diagonal(a,p)
                self.assertEqual(q.radicand+p*p,4*a*a)
                self.assertEqual(area.radicand,p*p*q.radicand/4)
    def test_boundaries(self):
        for args in [(0,2,2),(-1,2,2),(1,2,3),(1,2,4)]:
            with self.assertRaises(ValueError): abadha_measure(*args)
            with self.assertRaises(ValueError): four_factor_phala(*args)
        for p in (0,10,11):
            with self.assertRaises(ValueError): equal_side_diagonal(5,p)
        with self.assertRaises(ValueError): equal_height_phala(11,22,12,parallel=False)
        with self.assertRaises(ValueError): equal_height_phala(11,22,0,parallel=True)
        with self.assertRaises(ValueError): equal_diagonal_rectangle(0,1)
        self.assertEqual(abadha_measure(3,4,5),(0,3,Karani(16),Karani(36)))

if __name__=='__main__': unittest.main()
