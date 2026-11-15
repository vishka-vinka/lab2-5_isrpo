import unittest
from triangle import area, perimeter


class TriangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        """Площадь треугольника с основанием 0 равна 0"""
        self.assertEqual(area(0, 10), 0)

    def test_zero_height_area(self):
        """Площадь треугольника с высотой 0 равна 0"""
        self.assertEqual(area(10, 0), 0)

    def test_zero_perimeter(self):
        """Периметр треугольника 0,0,0 равен 0"""
        self.assertEqual(perimeter(0, 0, 0), 0)

    def test_area_10_5(self):
        """Площадь треугольника a=10, h=5 равна 25"""
        self.assertEqual(area(10, 5), 25)

    def test_area_3_4(self):
        """Площадь треугольника a=3, h=4 равна 6"""
        self.assertEqual(area(3, 4), 6)

    def test_area_float(self):
        """Площадь треугольника a=5, h=3 равна 7.5 (дробный результат)"""
        self.assertAlmostEqual(area(5, 3), 7.5)

    def test_perimeter_3_4_5(self):
        """Периметр треугольника 3,4,5 равен 12"""
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_perimeter_1_1_1(self):
        """Периметр равностороннего треугольника со стороной 1 равен 3"""
        self.assertEqual(perimeter(1, 1, 1), 3)

    def test_perimeter_float(self):
        """Периметр с дробными сторонами"""
        self.assertAlmostEqual(perimeter(2.5, 3.5, 4.0), 10.0)

    def test_negative_side(self):
        """Одна из сторон отрицательна"""
        self.assertEqual(area(-3, 4), -6)
        self.assertAlmostEqual(perimeter(-2, 3, 4), 5)

    def test_negative_sides(self):
        """Все стороны и высота отрицательны"""
        self.assertEqual(area(-3, -4), 6)
        self.assertAlmostEqual(perimeter(-2, -3, -4), -9)

    


if __name__ == '__main__':
    unittest.main()
