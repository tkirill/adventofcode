import unittest

from aoc.runner import read_input
from solutions.year2026.day06_Obscured_Airfield import star1, star2


class TestYear2026Day06(unittest.TestCase):

    def test_star1_sample1(self):
        input_ = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
'''
        actual = star1(input_)
        self.assertEqual(actual, '6')

    def test_star1(self):
        input_ = read_input(2026, 6)
        actual = star1(input_)
        self.assertEqual(actual, '1024')

    def test_star2(self):
        input_ = read_input(2026, 6)
        actual = star2(input_)
        self.assertEqual(actual, '34,52')


if __name__ == '__main__':
    unittest.main()
