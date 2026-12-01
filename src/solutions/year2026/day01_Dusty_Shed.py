from collections import Counter
import math

from aoc.runner import run_day
from aoc import extra_itertools


def star1(input_: str) -> str:
    ids = [int(x) for x in input_.splitlines()]
    counter = Counter(ids)
    most_common = [x for x, _ in counter.most_common(3)]
    return str(math.prod(most_common))


def star2(input_: str) -> str:
    ids = [int(x) for x in input_.splitlines()]
    counter = Counter(ids)
    least_common = [x for x, _ in extra_itertools.least_common(counter, 3)]
    return str(math.prod(least_common))


if (__name__ == '__main__'):
    run_day(2026, 1, star1, star2)
