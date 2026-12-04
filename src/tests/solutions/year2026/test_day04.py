import unittest

from aoc.runner import read_input
from solutions.year2026.day04_Perilous_Pier import star1, star2


class TestYear2026Day04(unittest.TestCase):

    def test_star1(self):
        input_ = read_input(2026, 4)
        actual = star1(input_)
        self.assertEqual(actual, '8005')

    def test_star2(self):
        input_ = read_input(2026, 4)
        actual = star2(input_)
        self.assertEqual(actual, '1965')


if __name__ == '__main__':
    unittest.main()
