import unittest

from aoc.modulo import mod1


class TestMod1(unittest.TestCase):

    def test_value_is_zero_returns_modulus(self):
        actual = mod1(0, 5)
        self.assertEqual(actual, 5)

    def test_value_is_less_than_modulus_returns_value(self):
        actual = mod1(1, 5)
        self.assertEqual(actual, 1)

    def test_value_is_equal_modulus_returns_modulus(self):
        actual = mod1(5, 5)
        self.assertEqual(actual, 5)

    def test_value_is_greater_than_modulus_returns_reminder(self):
        actual = mod1(6, 5)
        self.assertEqual(actual, 1)

    def test_value_is_twice_the_modulus_returns_modulus(self):
        actual = mod1(6, 5)
        self.assertEqual(actual, 1)


if __name__ == '__main__':
    unittest.main()
