import unittest

from main import add, average, divide, multiply, parse_number, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(2, 5), -3)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(0, -4), 0)

    def test_divide(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_average(self):
        self.assertAlmostEqual(average([2, 4, 6]), 4)

    def test_average_single_number(self):
        self.assertEqual(average([-3]), -3)

    def test_divide_by_zero(self):
        with self.assertRaisesRegex(ValueError, "Деление на ноль"):
            divide(5, 0)

    def test_average_empty_list(self):
        with self.assertRaisesRegex(ValueError, "Список пуст"):
            average([])

    def test_invalid_number(self):
        with self.assertRaisesRegex(ValueError, "корректное число"):
            parse_number("abc")

    def test_non_finite_number(self):
        for text in ("nan", "inf", "-inf"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_number(text)


if __name__ == "__main__":
    unittest.main()
