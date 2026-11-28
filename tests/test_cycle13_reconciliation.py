"""Cross-check recovered and reconstructed source-linked profiles; no new historical attribution."""
import csv,unittest
from pathlib import Path
from fractions import Fraction as F
from src.lilavati_quadrilateral_measure import (abadha_measure,four_factor_phala,equal_side_diagonal,equal_height_phala,equal_diagonal_rectangle,is_aksetra)
from src.lilavati_field_areas import (field_triangle,side_product_area,equal_side_diagonals,equal_height_area)
from src.lilavati_advanced_triangles import (admissible_straight_sides,legs_from_hypotenuse,pcl_half_sum_legs)
from src.lilavati_timber_heaps import (longitudinal_saw_area,transverse_saw_area,grain_heap_estimate,lamp_ground_distance)
from src.lilavati_procedures import lamp_height

class Cycle13Reconciliation(unittest.TestCase):
    def test_signed_triangle_and_area_profiles(self):
        for b in range(1,21):
            for l in range(1,21):
                for r in range(1,21):
                    if is_aksetra(b,l,r):
                        self.assertFalse(admissible_straight_sides((b,l,r)))
                        continue
                    self.assertEqual(abadha_measure(b,l,r),field_triangle(b,l,r))
                    profile,value=four_factor_phala(b,l,r)
                    self.assertEqual(profile,'स्पष्ट')
                    self.assertEqual(value,side_product_area((b,l,r)))
    def test_four_side_profile(self):
        for a in range(1,9):
            for b in range(1,9):
                for c in range(1,9):
                    for d in range(1,9):
                        sides=(a,b,c,d)
                        if is_aksetra(*sides):continue
                        profile,value=four_factor_phala(*sides)
                        self.assertEqual(profile,'अस्फुट')
                        self.assertEqual(value,side_product_area(sides))
    def test_equal_side_and_equal_height(self):
        for a in range(1,31):
            for d in range(1,2*a):self.assertEqual(equal_side_diagonal(a,d),equal_side_diagonals(a,d))
        for b in range(1,11):
            for t in range(1,11):
                for h in range(1,11):self.assertEqual(equal_height_phala(b,t,h,parallel=True),equal_height_area(b,t,h))
        with self.assertRaises(ValueError):equal_height_phala(22,11,12,parallel=False)
        self.assertEqual(equal_diagonal_rectangle(6,8)[1],48)
    def test_commentary_is_separate_exact_profile(self):
        for a in range(2,31):
            for b in range(1,a):
                x,y,c=2*a*b,a*a-b*b,a*a+b*b
                self.assertEqual(pcl_half_sum_legs(c,x+y),legs_from_hypotenuse(c,x+y))
    def test_cycle12_native_table(self):
        table=Path(__file__).resolve().parents[1]/'data/cycle12_native_examples.csv'
        with table.open(encoding='utf-8') as f: records=list(csv.DictReader(f))
        self.assertEqual(len(records),16)
        for row in records:
            case=row['case'];v=list(map(int,row['input'].split(';')))
            if case=='longitudinal':out=longitudinal_saw_area(*v)
            elif case=='transverse':out=transverse_saw_area(*v)
            elif case=='lamp height':out=lamp_height(*v)
            elif case=='ground distance':out=lamp_ground_distance(*v)
            else:
                position,grain=case.split();out=grain_heap_estimate(v[0],grain,position)
            self.assertEqual(out,F(row['expected']),case)
