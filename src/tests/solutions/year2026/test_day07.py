import unittest

from solutions.year2026.day07_Lava_Flows import star1


class TestYear2026Day07(unittest.TestCase):

    def test_star1_sample1(self):
        input_ = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''
        actual = star1(input_)
        self.assertEqual(actual, '10185,13797')

    def test_star1_sample2(self):
        '''в каждом уравнении две неизвестных, нужна система'''
        input_ = '''B is at 10,10
N is at 4,4
SHOVEL is between A and B
N is between A and SHOVEL
'''
        actual = star1(input_)
        self.assertEqual(actual, '6,6')

    def test_star1_sample3(self):
        '''Середина и смещение связывают одни и те же две неизвестных: SHOVEL = M - d/2.'''
        input_ = '''M is at 5,5
M is between SHOVEL and B
B is 4,2 from SHOVEL
'''
        actual = star1(input_)
        self.assertEqual(actual, '3,4')


if __name__ == '__main__':
    unittest.main()
