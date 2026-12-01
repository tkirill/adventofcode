from aoc.runner import run_day


def star1(input_: str) -> str:
    return input_


def star2(input_: str) -> str:
    return str(len(input_))


if (__name__ == '__main__'):
    run_day(2026, 1, star1, star2)
