import unittest
from main import *


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculate()

    def test_addition(self):
        self.assertEqual(self.calc.addition(5, 3), 8)

    def test_subtraction(self):
        self.assertEqual(self.calc.subtraction(10, 4), 6)

    def test_multiplication(self):
        self.assertEqual(self.calc.multiplication(7, 6), 42)

    def test_division(self):
        self.assertEqual(self.calc.division(20, 4), 5)
        self.assertEqual(self.calc.division(10, 0), "Error. 0 is not allowed as a divisor.")

if __name__ == '__main__':
    unittest.main()