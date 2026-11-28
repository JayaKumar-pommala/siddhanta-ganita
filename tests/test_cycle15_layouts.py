import unittest
from src.lilavati_arithmetic import addition_layout,subtraction_layout

class Cycle15Layouts(unittest.TestCase):
    def test_source_example(self):
        total,trace=addition_layout([2,5,32,193,18,10,100]);self.assertEqual(total,360)
        self.assertEqual(subtraction_layout(10000,total)[0],9640)
        self.assertTrue(trace)
    def test_carry_borrow(self):
        self.assertEqual(addition_layout([999,1])[0],1000)
        self.assertEqual(subtraction_layout(1000,1)[0],999)
        self.assertEqual(addition_layout([0])[0],0)
        self.assertEqual(subtraction_layout(0,0)[0],0)
    def test_invalid(self):
        for values in ([],[-1],[True],[1.5]):
            with self.assertRaises(ValueError):addition_layout(values)
        with self.assertRaises(ValueError):subtraction_layout(1,2)
