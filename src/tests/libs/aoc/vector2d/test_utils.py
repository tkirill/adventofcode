import unittest

from aoc import vector2d


class TestVector2DUtils(unittest.TestCase):

    def test_zero(self):
        sut = vector2d.zero()
        self.assertEqual(sut.x, 0)
        self.assertEqual(sut.y, 0)
    
    def test_splat(self):
        sut = vector2d.splat(1)
        self.assertEqual(sut.x, 1)
        self.assertEqual(sut.y, 1)
    
if __name__ == '__main__':
    unittest.main()
