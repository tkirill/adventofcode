import unittest
from collections import Counter

from aoc.extra_itertools import least_common


class TestAllints(unittest.TestCase):

    def test_empty_counter_returns_empty(self):
        counter = Counter[int]()
        actual = least_common(counter)
        self.assertListEqual(actual, [])

    def test_empty_counter_request_n_items_returns_empty(self):
        counter = Counter[int]()
        actual = least_common(counter, 10)
        self.assertListEqual(actual, [])

    def test_request_few_items(self):
        counter = Counter({'a': 5, 'b': 4, 'c': 3, 'd': 2})
        actual = least_common(counter, 2)
        self.assertListEqual(actual, [('d', 2), ('c', 3)])

    def test_request_a_lot_of_items(self):
        counter = Counter({'a': 5, 'b': 4})
        actual = least_common(counter, 3)
        self.assertListEqual(actual, [('b', 4), ('a', 5)])


if __name__ == '__main__':
    unittest.main()
