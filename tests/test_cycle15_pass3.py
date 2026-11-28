import unittest
from fractions import Fraction as F
from src.chakravala import State,bhavana_difference
from src.astronomy_math import ksitijya,chara_from_ksitijya,manda_periphery,manda_magnitude
from src.jya import jya

class Pass3(unittest.TestCase):
    def test_difference(self):
        self.assertEqual(bhavana_difference(2,State(3,2,1),State(1,1,-1)),State(-1,1,-1))
        with self.assertRaises(ValueError):bhavana_difference(2,State(1,1,1),State(1,1,-1))
    def test_ksiti(self):
        self.assertEqual(ksitijya(1800,-12),-1719)
        with self.assertRaises(ValueError):ksitijya(5401,12)
    def test_chara(self):
        self.assertEqual(chara_from_ksitijya(-1719,3438),-1800)
        self.assertEqual(chara_from_ksitijya(3438,3438),5400)
        with self.assertRaises(ValueError):chara_from_ksitijya(3439,3438)
    def test_periphery(self):
        self.assertEqual(manda_periphery(1800,14,13),F(27,2))
        self.assertEqual(jya(manda_magnitude(1800,14,13)),F(1719)*F(27,2)/360)
        with self.assertRaises(ValueError):manda_periphery(0,-1,13)
