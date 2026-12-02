import unittest

from aoc.runner import read_input
from solutions.year2026.day02_Fulminating_Farmland import star1, star2


class TestYear2026Day02(unittest.TestCase):

    def test_star1(self):
        input_ = read_input(2026, 2)
        actual = star1(input_)
        self.assertEqual(actual, '3225')

    def test_star2(self):
        input_ = read_input(2026, 2)
        actual = star2(input_)
        self.assertEqual(actual, '5455')


if __name__ == '__main__':
    unittest.main()
