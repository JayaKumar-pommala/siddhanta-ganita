import unittest
from fractions import Fraction as F
from src.lilavati_advanced_triangles import *

class Cycle10Tests(unittest.TestCase):
    def test_original_meeting(self): self.assertEqual(equal_path_meeting(9,27),(12,15))
    def test_original_lotus(self): self.assertEqual(leg_and_hypotenuse_difference(2,F(1,2)),(F(15,4),F(17,4)))
    def test_original_journey(self): self.assertEqual(equal_journey_rise(100,200),(50,250))
    def test_original_legs(self):
        self.assertEqual(legs_from_hypotenuse(17,23),(8,15))
        self.assertEqual(legs_from_hypotenuse(13,7,'difference'),(5,12))
    def test_original_cords(self):
        for l,x,y in [(5,3,2),(10,6,4),(15,9,6),(20,12,8)]: self.assertEqual(crossed_cords(15,10,l),(6,x,y))
        self.assertEqual(crossed_cords(15,10),6)
    def test_admissibility(self):
        self.assertFalse(admissible_straight_sides([3,6,9]))
        self.assertFalse(admissible_straight_sides([3,6,10]))
        self.assertTrue(admissible_straight_sides([3,4,5]))
    def test_parametric_invariants(self):
        for h in range(1,21):
            for b in range(h+1,h+21):
                x,c=equal_path_meeting(h,b); self.assertEqual(h*h+x*x,c*c);self.assertEqual(x+c,b)
                k,c=leg_and_hypotenuse_difference(b,h); self.assertEqual(b*b+k*k,c*c);self.assertEqual(c-k,h)
                r,c=equal_journey_rise(h,b);self.assertEqual((h+r)**2+b*b,c*c);self.assertEqual(r+c,h+b)
                y,u,v=crossed_cords(h,b,10);self.assertEqual(u+v,10);self.assertEqual(y,b*u/10);self.assertEqual(y,h*v/10)
    def test_rational_triangle_recovery(self):
        for a in range(2,21):
            for b in range(1,a):
                x,y,c=2*a*b,a*a-b*b,a*a+b*b
                self.assertEqual(legs_from_hypotenuse(c,x+y),tuple(sorted((x,y))))
                self.assertEqual(legs_from_hypotenuse(c,abs(x-y),'difference'),tuple(sorted((x,y))))
    def test_invalid(self):
        for fn,args in [(equal_path_meeting,(4,4)),(leg_and_hypotenuse_difference,(3,4)),(equal_journey_rise,(0,2)),(legs_from_hypotenuse,(5,11)),(crossed_cords,(1,0)),(admissible_straight_sides,([1,2],))]:
            with self.assertRaises(ValueError): fn(*args)

    def test_pcl_half_sum_rule(self):
        self.assertEqual(pcl_half_sum_legs(17,23),(8,15))
        for a in range(2,21):
            for b in range(1,a):
                x,y,c=2*a*b,a*a-b*b,a*a+b*b
                self.assertEqual(pcl_half_sum_legs(c,x+y),legs_from_hypotenuse(c,x+y))
        for c,s in [(0,1),(5,5),(5,8),(1,1)]:
            with self.assertRaises(ValueError): pcl_half_sum_legs(c,s)
    def test_equal_legs_and_guards(self):
        self.assertEqual(legs_from_hypotenuse(F(5),F(7),'sum'),(3,4))
        self.assertEqual(legs_from_hypotenuse(5,1,'difference'),(3,4))
        with self.assertRaises(ValueError): legs_from_hypotenuse(1,0,'difference')
        with self.assertRaises(ValueError): crossed_cords(1,2,0)
        with self.assertRaises(ValueError): admissible_straight_sides([1,1,0])
