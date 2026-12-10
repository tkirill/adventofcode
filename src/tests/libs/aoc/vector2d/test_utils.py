import unittest

from aoc.vector2d import Vector2D


class TestVector2DUtils(unittest.TestCase):

    def test_zero(self):
        actual = Vector2D.zero()
        self.assertEqual(actual.x, 0)
        self.assertEqual(actual.y, 0)
    
    def test_splat(self):
        actual = Vector2D.splat(1)
        self.assertEqual(actual.x, 1)
        self.assertEqual(actual.y, 1)

    def test_default(self):
        actual = Vector2D.default(int)
        self.assertEqual(actual.x, 0)
        self.assertEqual(actual.y, 0)

    def test_row_col(self):
        actual = Vector2D.row_col(10, 20)
        self.assertEqual(actual.x, 20)
        self.assertEqual(actual.y, 10)
    
if __name__ == '__main__':
    unittest.main()
