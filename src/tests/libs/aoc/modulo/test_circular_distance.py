import unittest

from aoc.modulo import circular_distance


class TestCircularDistance(unittest.TestCase):

    def test_same_point(self):
        actual = circular_distance(1, 1, 5)
        self.assertEqual(actual, 5)

    def test_same_point_zero(self):
        actual = circular_distance(0, 0, 5)
        self.assertEqual(actual, 5)

    def test_second_point_is_after_first_point(self):
        actual = circular_distance(1, 3, 5)
        self.assertEqual(actual, 2)

    def test_second_point_is_before_first_point(self):
        actual = circular_distance(3, 1, 5)
        self.assertEqual(actual, 3)

    def test_from_negative_to_positive(self):
        actual = circular_distance(-1, 1, 5)
        self.assertEqual(actual, 2)

    def test_point_beyond_modulus(self):
        actual = circular_distance(2, 8, 5)
        self.assertEqual(actual, 1)
         


if __name__ == '__main__':
    unittest.main()
