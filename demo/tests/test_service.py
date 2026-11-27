import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from garage import GarageService  # noqa: E402


class TestGarageService(unittest.TestCase):
    def setUp(self):
        self.service = GarageService()
        self.service.add_car("peugeot", "208", 2019, 45000)
        self.service.add_car("renault", "Clio", 2015, 98000)

    def test_add_normalizes_brand(self):
        car = self.service.add_car("  citroen ", "Xsara", 2001)
        self.assertEqual(car.brand, "Citroen")

    def test_add_rejects_old_year(self):
        with self.assertRaises(ValueError):
            self.service.add_car("ford", "T", 1908)

    def test_search(self):
        self.assertEqual(len(self.service.search("clio")), 1)
        self.assertEqual(self.service.search(""), [])

    def test_remove(self):
        self.assertTrue(self.service.remove(1))
        self.assertIsNone(self.service.find(1))


if __name__ == "__main__":
    unittest.main()
