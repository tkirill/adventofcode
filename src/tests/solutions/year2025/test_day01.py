import unittest

from aoc.runner import read_input
from solutions.year2025.day01_Secret_Entrance import star1, star2


class TestYear2025Day01(unittest.TestCase):

    def test_star1(self):
        input_ = read_input(2025, 1)
        actual = star1(input_)
        self.assertEqual(actual, '1139')

    def test_star2(self):
        input_ = read_input(2025, 1)
        actual = star2(input_)
        self.assertEqual(actual, '6684')


if __name__ == '__main__':
    unittest.main()
