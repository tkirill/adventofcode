import os.path
from collections.abc import Callable


def read_input(year: int, day: int) -> str:
    filepath = os.path.join('inputs', str(year), f"{day:02d}.txt")
    with open(filepath, 'r', encoding='utf8') as f:
        return f.read()


def run_day(year: int, day: int, star1: Callable[[str], str], star2: Callable[[str], str]):
    input_ = read_input(year, day)
    print('Star 1:', star1(input_))
    print('Star 2:', star2(input_))
