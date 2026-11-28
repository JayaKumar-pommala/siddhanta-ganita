import unittest
from fractions import Fraction as F
from src.lilavati_triangle_constructions import *
from validation.prime_cycle09 import remainder_power,screen_base_two,exact_trial_factor

class Cycle09(unittest.TestCase):
    def test_alternate_squares(self):
        for a in range(-15,16):
            for b in range(-15,16):
                self.assertEqual(square_sum_difference(F(a,3),F(b,7)),(F(a,3)**2+F(b,7)**2,F(a,3)**2-F(b,7)**2))
    def test_approximate_original(self):
        self.assertEqual(approximate_fraction_root(F(169,8),100),F(3677,800))
        self.assertEqual(approximate_fraction_root(F(169,8),100,'floor'),F(3676,800))
    def test_root_bounds(self):
        for p in range(1,51):
            for q in range(1,21):
                x=F(p,q);scale=10; den=x.denominator*scale
                f=approximate_fraction_root(x,scale,'floor');r=approximate_fraction_root(x,scale)
                self.assertLessEqual(f*f,x);self.assertGreater((f+F(1,den))**2,x)
                self.assertLessEqual(max(F(0),r-F(1,2*den))**2,x)
                self.assertGreaterEqual((r+F(1,2*den))**2,x)
    def test_given_leg_original(self):
        for method,cases in [('ratio',[(2,16,20),(3,9,15),(5,5,13)]),('difference',[(2,35,37),(4,16,20),(6,9,15)])]:
            for t,k,c in cases:self.assertEqual(triangle_given_leg(12,t,method),(12,k,c))
    def test_given_hypotenuse_original(self):
        self.assertEqual(triangle_given_hypotenuse(85,2),(51,68,85))
        self.assertEqual(triangle_given_hypotenuse(85,4),(75,40,85))
        self.assertEqual(triangle_given_hypotenuse(85,2,'second'),(68,51,85))
    def test_triangle_parameters(self):
        for a in range(2,41):
            for t in range(2,21):
                for method in ('first','second'):
                    p,q,c=triangle_given_hypotenuse(F(a,3),F(t,1),method);self.assertEqual(p*p+q*q,c*c)
                for m,v in [('ratio',F(t,1)),('difference',F(a,t))]:
                    p,q,c=triangle_given_leg(a,v,m);self.assertEqual(p*p+q*q,c*c)
    def test_bamboo(self):
        self.assertEqual(broken_bamboo(32,16),(12,20))
        for s in range(2,51):
            for b in range(1,s):
                u,v=broken_bamboo(s,b);self.assertEqual(u+v,s);self.assertEqual(u*u+b*b,v*v)
    def test_invalid(self):
        for f,args in [(triangle_given_leg,(12,1)),(triangle_given_hypotenuse,(85,1)),(broken_bamboo,(32,32)),(approximate_fraction_root,(-1,10))]:
            with self.assertRaises(ValueError):f(*args)
    def test_remainder_power(self):
        for n in range(2,70):
            for e in range(50):self.assertEqual(remainder_power(2,e,n),pow(2,e,n))
    def test_screen_and_fallback(self):
        self.assertEqual(screen_base_two(341),('composite',31,True))
        self.assertEqual(screen_base_two(2047)[0],'inconclusive')
        self.assertEqual(exact_trial_factor(2047),23)
        for n in range(2,2000):
            s,f,_=screen_base_two(n)
            if s=='composite':self.assertIsNotNone(exact_trial_factor(n))
            if f:self.assertEqual(n%f,0)
