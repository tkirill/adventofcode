from itertools import pairwise

from aoc.runner import run_day
from aoc.modulo import circular_distance


PATTERN = 'roygbv'


def star1(input_: str) -> str:
    program = [0] + [PATTERN.find(x) for x in input_.strip()]
    result = sum(circular_distance(cur, nxt, len(PATTERN)) for cur, nxt in pairwise(program))
    return str(result)


def star2(input_: str) -> str:
    program = [PATTERN.find(x) for x in input_.strip()]
    program.sort(key=lambda x: circular_distance(0, x, len(PATTERN)), reverse=True)
    program.insert(0, 0)
    result = sum(circular_distance(cur, nxt, len(PATTERN)) for cur, nxt in pairwise(program))
    return str(result)


if (__name__ == '__main__'):
    run_day(2026, 2, star1, star2)
