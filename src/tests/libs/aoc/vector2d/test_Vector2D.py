import unittest

from aoc import vector2d
from aoc.vector2d import Vector2D


class TestVector2D(unittest.TestCase):

    def test_ctor(self):
        sut = Vector2D(1, 2)
        self.assertEqual(sut.x, 1)
        self.assertEqual(sut.y, 2)
    
    def test_add_other_type(self):
        sut = vector2d.zero()
        self.assertRaises(TypeError, lambda: sut + 'hello') # type: ignore
    
    def test_add_scalar(self):
        sut = vector2d.zero()
        actual = sut.increment(1)
        self.assertEqual(actual.x, 1)
        self.assertEqual(actual.y, 1)
    
    def test_add(self):
        actual = Vector2D(1, 2) + Vector2D(3, 4)
        self.assertEqual(actual.x, 4)
        self.assertEqual(actual.y, 6)
    
    def test_sub_scalar(self):
        sut = vector2d.zero()
        actual = sut.decrement(1)
        self.assertEqual(actual.x, -1)
        self.assertEqual(actual.y, -1)
    
    def test_sub(self):
        actual = Vector2D(1, 2) - Vector2D(4, 3)
        self.assertEqual(actual.x, -3)
        self.assertEqual(actual.y, -1)


if __name__ == '__main__':
    unittest.main()
