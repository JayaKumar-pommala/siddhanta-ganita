import unittest
from fractions import Fraction as F
from src.lilavati_measurements import convert_native,named_place_value,nivartana_square_area,UNIT_PROFILES

class MeasurementTest(unittest.TestCase):
    def test_original_relations(self):
        self.assertEqual(convert_native(1,'niska','varataka',profile='currency'),20480)
        self.assertEqual(convert_native(1,'yojana','angula',profile='length'),768000)
        self.assertEqual(convert_native(1,'cubic_hasta','kudava',profile='capacity'),1024)
        self.assertEqual(convert_native(1,'ghataka','yava',profile='weight_lil3'),84)
        self.assertEqual(convert_native(1,'pala','gunja',profile='weight_lil4'),320)
        self.assertEqual(nivartana_square_area(),400)
        self.assertEqual(named_place_value('परार्ध'),10**17)
    def test_roundtrip(self):
        for profile,units in UNIT_PROFILES.items():
            for a in units:
                for b in units:
                    for x in (0,1,F(13,7)):
                        self.assertEqual(convert_native(convert_native(x,a,b,profile=profile),b,a,profile=profile),x)
    def test_invalid(self):
        with self.assertRaises(ValueError):convert_native(1,'pala','valla',profile='weight_lil3')
        with self.assertRaises(ValueError):convert_native(-1,'pana','niska',profile='currency')
        with self.assertRaises(ValueError):named_place_value('unknown')
        with self.assertRaises(ValueError):nivartana_square_area(0)
