import unittest

from aoc.extra_itertools import lastn


class TestLastn(unittest.TestCase):

    def test_empty(self):
        values:list[int] = []
        actual = lastn(values)
        self.assertListEqual(actual, [])

    def test_less_than_n(self):
        actual = lastn(range(5), n=11)
        self.assertListEqual(actual, [0, 1, 2, 3, 4])

    def test_more_than_n(self):
        actual = lastn(range(5), n=3)
        self.assertListEqual(actual, [2, 3, 4])


if __name__ == '__main__':
    unittest.main()
