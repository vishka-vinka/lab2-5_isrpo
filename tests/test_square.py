import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):
    def test_zero_area(self):
        """Площадь квадрата со стороной 0 равна 0"""
        self.assertEqual(area(0), 0)

    def test_zero_perimeter(self):
        """Периметр квадрата со стороной 0 равен 0"""
        self.assertEqual(perimeter(0), 0)

    def test_area_1(self):
        """Площадь квадрата со стороной 1 равна 1"""
        self.assertEqual(area(1), 1)

    def test_perimeter_1(self):
        """Периметр квадрата со стороной 1 равен 4"""
        self.assertEqual(perimeter(1), 4)

    def test_area_10(self):
        """Площадь квадрата со стороной 10 равна 100"""
        self.assertEqual(area(10), 100)

    def test_perimeter_10(self):
        """Периметр квадрата со стороной 10 равен 40"""
        self.assertEqual(perimeter(10), 40)

    def test_area_large(self):
        """Площадь квадрата со стороной 1000 равна 1 000 000"""
        self.assertEqual(area(1000), 1_000_000)

    def test_float_side(self):
        """Работа с дробной стороной"""
        self.assertAlmostEqual(area(2.5), 6.25)
        self.assertAlmostEqual(perimeter(2.5), 10.0)

    def test_negative_sides(self):
        """Отрицательная сторона"""
        self.assertAlmostEqual(area(-10), 100)
        self.assertAlmostEqual(perimeter(-10), -40)


if __name__ == '__main__':
    unittest.main()
