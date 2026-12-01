import unittest

from solutions.year2026.day01 import star1


class TestYear2026Day01(unittest.TestCase):

    def test_star1(self):
        actual = star1('')
        self.assertEqual(actual, 'hello, world')


if __name__ == '__main__':
    unittest.main()
