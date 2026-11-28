import unittest
from fractions import Fraction as F
from src.lilavati_field_areas import *
from src.lilavati_advanced_triangles import admissible_straight_sides

class Cycle11Reconstructed(unittest.TestCase):
    def test_164(self):
        self.assertFalse(admissible_straight_sides([3,6,9]))
        self.assertFalse(admissible_straight_sides([3,6,2,12]))
    def test_167(self):
        p,q,h,a=field_triangle(14,13,15)
        self.assertEqual((p,q,h.radicand,a.radicand),(5,9,144,7056))
    def test_168(self):
        p,q,h,a=field_triangle(9,10,17)
        self.assertEqual((p,q,h.radicand,a.radicand),(-6,15,64,1296))
    def test_169_170(self):
        self.assertEqual(side_product_area([14,13,15]).radicand,7056)
        self.assertEqual(side_product_area([14,9,13,12]).radicand,19800)
        self.assertEqual(equal_height_area(14,9,12),138)
    def test_172_174(self):
        for d,e,a in [(30,40,600),(14,48,336)]:
            other,area=equal_side_diagonals(25,d)
            self.assertEqual((other.radicand,area.radicand),(e*e,a*a))
        self.assertEqual(side_product_area([25]*4).radicand,625**2)
        self.assertEqual(equal_height_area(8,8,6),48)
    def test_175(self):
        self.assertEqual(side_product_area([11,22,13,20]).radicand,62920)
        self.assertTrue(250**2 < 62920 < 251**2)
        self.assertEqual(equal_height_area(22,11,12),198)
        self.assertEqual(F(5*12,2)+6*12+F(16*12,2),198)
    def test_triangle_grid(self):
        for b in range(2,16):
            for l in range(1,16):
                for r in range(1,16):
                    if abs(l-r)<b<l+r:
                        p,q,h,a=field_triangle(b,l,r)
                        self.assertEqual(p+q,b)
                        self.assertEqual(h.radicand+p*p,l*l)
                        self.assertEqual(h.radicand+q*q,r*r)
                        self.assertEqual(a,side_product_area([b,l,r]))
    def test_invalid(self):
        for fn,args in [(field_triangle,(1,1,2)),(side_product_area,([1,2,3],)),(equal_side_diagonals,(5,10)),(equal_height_area,(1,2,0))]:
            with self.assertRaises(ValueError): fn(*args)
