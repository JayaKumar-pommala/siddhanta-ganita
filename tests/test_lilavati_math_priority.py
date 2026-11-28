import unittest
from fractions import Fraction as F
from src.lilavati_arithmetic import square_by_places,cube_by_places,square_by_parts,cube_by_parts,cube_of_square_root
from src.lilavati_math import progression_layout

class PriorityMathTests(unittest.TestCase):
    def test_positional_powers(self):
        for n in range(1000):
            for fn,k in ((square_by_places,2),(cube_by_places,3)):
                value,trace=fn(n); self.assertEqual(value,n**k)
                for a,b,terms in trace: self.assertEqual(sum(terms),(a+b)**k)
        for n in (-1,1.5,True):
            for fn in (square_by_places,cube_by_places):
                with self.assertRaises(ValueError): fn(n)
    def test_alternatives(self):
        for a in range(-10,11):
            for b in range(-10,11):
                self.assertEqual(square_by_parts(a,b),(a+b)**2)
                self.assertEqual(cube_by_parts(a,b),(a+b)**3)
        for i in range(21): self.assertEqual(cube_of_square_root(F(i,3)),F(i,3)**6)
        with self.assertRaises(ValueError): cube_of_square_root(-1)
    def test_progression_layout(self):
        self.assertEqual(progression_layout(4,5,15),(74,39,585))
        self.assertEqual(progression_layout(7,5,8),(42,F(49,2),196))
        with self.assertRaises(ValueError): progression_layout(1,1,0)
        for n in range(1,31):
            vals=[F(3,2)+i*F(7,3) for i in range(n)]
            self.assertEqual(progression_layout(vals[0],F(7,3),n),(vals[-1],sum(vals)/n,sum(vals)))
