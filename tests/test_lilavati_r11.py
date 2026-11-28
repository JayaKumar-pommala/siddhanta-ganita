import unittest
from fractions import Fraction as F
from src.lilavati_proportion_and_geometry import diagonal_from_altitude
from src.lilavati_math import circle_measures,diameter_from_circumference
from src.lilavati_root_and_remainder import source_unit_parts,source_unit_value
class Revision11(unittest.TestCase):
 def test_diagonal_branch(self):
  self.assertEqual(diagonal_from_altitude(75,68,F(308,5),foot_direction=1),(F(144,5),5929))
  self.assertEqual(diagonal_from_altitude(10,5,4,foot_direction=-1),(-3,185))
  for args in [(10,3,4),(10,5,2)]:
   with self.assertRaises(ValueError):diagonal_from_altitude(*args,foot_direction=1)
 def test_circle_profiles(self):
  for p in ('sthula','sukshma'):
   self.assertEqual(diameter_from_circumference(circle_measures(7,p)[0],p),7)
  with self.assertRaises(ValueError):diameter_from_circumference(7,'unknown')
 def test_unit_inverse(self):
  v=F(175,192);a,r=source_unit_parts(v,(16,16,4,20))
  self.assertEqual(source_unit_value(a,(16,16,4,20),r),v)
  with self.assertRaises(ValueError):source_unit_value((0,16),(16,))
