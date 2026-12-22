import unittest

from tax import add_tax


class TestTax(unittest.TestCase):
    def test_standard_tax(self):
        self.assertEqual(add_tax(100, 10), 110)

    def test_zero_tax(self):
        self.assertEqual(add_tax(100, 0), 100)

    def test_decimal_amount(self):
        self.assertEqual(add_tax(50, 20), 60)


if __name__ == "__main__":
    unittest.main()
