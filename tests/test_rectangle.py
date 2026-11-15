import unittest
from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        """Площадь прямоугольника со стороной 0 равна 0"""
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_zero_perimeter(self):
        """Периметр прямоугольника 0x0 равен 0"""
        res = perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        """Площадь квадрата 10x10 равна 100"""
        res = area(10, 10)
        self.assertEqual(res, 100)

    def test_area_1x1(self):
        """Площадь прямоугольника 1x1 равна 1"""
        self.assertEqual(area(1, 1), 1)

    def test_area_2x3(self):
        """Площадь прямоугольника 2x3 равна 6"""
        self.assertEqual(area(2, 3), 6)

    def test_perimeter_1x1(self):
        """Периметр прямоугольника 1x1 равен 4"""
        self.assertEqual(perimeter(1, 1), 4)

    def test_perimeter_2x3(self):
        """Периметр прямоугольника 2x3 равен 10"""
        self.assertEqual(perimeter(2, 3), 10)

    def test_perimeter_5x7(self):
        """Периметр прямоугольника 5x7 равен 24"""
        self.assertEqual(perimeter(5, 7), 24)

    def test_commutativity_area(self):
        """Площадь не зависит от порядка сторон"""
        self.assertEqual(area(3, 7), area(7, 3))

    def test_commutativity_perimeter(self):
        """Периметр не зависит от порядка сторон"""
        self.assertEqual(perimeter(3, 7), perimeter(7, 3))

    def test_float_sides(self):
        """Работа с дробными сторонами"""
        self.assertAlmostEqual(area(2.5, 4.0), 10.0)
        self.assertAlmostEqual(perimeter(2.5, 4.0), 13.0)

    def test_negative_side(self):
        """Одна из сторон отрицательна"""
        self.assertAlmostEqual(area(-2, 3), -6)
        self.assertAlmostEqual(perimeter(-2, 3), 2)

    def test_negative_sides(self):
        """Обе стороны отрицательны"""
        self.assertAlmostEqual(area(-2, -3), 6)
        self.assertAlmostEqual(perimeter(-2, -3), -10)


if __name__ == '__main__':
    unittest.main()
