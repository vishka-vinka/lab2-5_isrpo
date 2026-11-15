import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    def test_zero_area(self):
        """Площадь круга с радиусом 0 равна 0"""
        res = area(0)
        self.assertEqual(res, 0)

    def test_zero_perimeter(self):
        """Длина окружности с радиусом 0 равна 0"""
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_unit_area(self):
        """Площадь круга с радиусом 1 равна pi"""
        res = area(1)
        self.assertAlmostEqual(res, math.pi)

    def test_unit_perimeter(self):
        """Длина окружности с радиусом 1 равна 2*pi"""
        res = perimeter(1)
        self.assertAlmostEqual(res, 2 * math.pi)

    def test_area(self):
        """Площадь круга с радиусом 10 равна 100*pi"""
        res = area(10)
        self.assertAlmostEqual(res, 100 * math.pi)

    def test_perimeter(self):
        """Длина окружности с радиусом 10 равна 20*pi"""
        res = perimeter(10)
        self.assertAlmostEqual(res, 20 * math.pi)

    def test_float_radius(self):
        """Работа с дробным радиусом"""
        self.assertAlmostEqual(area(2.5), math.pi * 2.5 * 2.5)
        self.assertAlmostEqual(perimeter(2.5), 2 * math.pi * 2.5)

    def test_negative_radius(self):
        """Отрицательный радиус: площадь математически положительна (r^2),
        но периметр отрицателен — фиксируем текущее поведение"""
        self.assertAlmostEqual(area(-1), math.pi)
        self.assertAlmostEqual(perimeter(-1), -2 * math.pi)


if __name__ == '__main__':
    unittest.main()
