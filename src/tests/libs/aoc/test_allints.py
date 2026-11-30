import unittest

from aoc.io import allints


class TestAllints(unittest.TestCase):

    def test_empty_str_returns_empty_list(self):
        actual = allints('')
        self.assertListEqual(actual, [])
    
    def test_positive_single_digit(self):
        actual = allints('1')
        self.assertListEqual(actual, [1])
    
    def test_negative_single_digit(self):
        actual = allints('-1')
        self.assertListEqual(actual, [-1])
    
    def test_positive_number(self):
        actual = allints('12')
        self.assertListEqual(actual, [12])
    
    def test_negative_number(self):
        actual = allints('-12')
        self.assertListEqual(actual, [-12])
    
    def test_multiple_numbers(self):
        actual = allints('-3 0 12')
        self.assertListEqual(actual, [-3, 0, 12])


if __name__ == '__main__':
    unittest.main()
