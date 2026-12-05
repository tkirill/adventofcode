import unittest

from aoc.runner import read_input
from solutions.year2026.day05_Rhythmic_Factory import star1, star2


class TestYear2026Day05(unittest.TestCase):

    def test_star1(self):
        input_ = read_input(2026, 5)
        actual = star1(input_)
        self.assertEqual(actual, '27409')

    def test_star2(self):
        input_ = read_input(2026, 5)
        actual = star2(input_)
        self.assertEqual(actual, '40426197')


if __name__ == '__main__':
    unittest.main()
