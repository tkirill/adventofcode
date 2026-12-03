from collections import Counter
from itertools import pairwise

from aoc.runner import run_day
from aoc.modulo import circular_distance


PATTERN = 'roygbv'


def star1(input_: str) -> str:
    program = [0] + [PATTERN.find(x) for x in input_.strip()]
    result = sum(circular_distance(cur, nxt, len(PATTERN)) for cur, nxt in pairwise(program))
    return str(result)


def star2(input_: str) -> str:
    program = input_.strip()
    budget = Counter(program)
    order = 'roygbvroygbv'
    cur = 0
    result = 0
    while budget:
        nxt_color = max(budget.keys(), key=lambda x: order.find(x, cur+1))
        result += order.find(nxt_color, cur+1) - cur
        result += len(order)//2 * (budget[nxt_color]-1)
        del budget[nxt_color]
        cur = order.find(nxt_color)
    return str(result)


if (__name__ == '__main__'):
    run_day(2026, 2, star1, star2)
