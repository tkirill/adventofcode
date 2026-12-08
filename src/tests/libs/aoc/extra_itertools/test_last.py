import unittest

from aoc.extra_itertools import last


class TestLast(unittest.TestCase):

    def test_empty(self):
        actual = last([])
        self.assertIsNone(actual)

    def test_non_empty(self):
        actual = last(range(10))
        self.assertEqual(actual, 9)


if __name__ == '__main__':
    unittest.main()
