import unittest

from aoc import vector2d


class TestVector2DUtils(unittest.TestCase):

    def test_zero(self):
        actual = vector2d.zero()
        self.assertEqual(actual.x, 0)
        self.assertEqual(actual.y, 0)
    
    def test_splat(self):
        actual = vector2d.splat(1)
        self.assertEqual(actual.x, 1)
        self.assertEqual(actual.y, 1)

    def test_default(self):
        actual = vector2d.default(int)
        self.assertEqual(actual.x, 0)
        self.assertEqual(actual.y, 0)

    def test_row_col(self):
        actual = vector2d.row_col(10, 20)
        self.assertEqual(actual.x, 20)
        self.assertEqual(actual.y, 10)
    
if __name__ == '__main__':
    unittest.main()
