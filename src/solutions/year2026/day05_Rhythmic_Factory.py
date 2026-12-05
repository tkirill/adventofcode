from collections.abc import Callable, Iterable
import functools
from itertools import product

from aoc.runner import run_day
from aoc.algorithms import bfs


def button_append(digit: int, value: int) -> int:
    return value * 10 + digit


def button_mul(factor: int, value: int) -> int:
    return value * factor


def button_div(factor: int, value: int) -> int:
    return value // factor


def button_replace(old: int, new: int, value: int) -> int:
    return int(str(value).replace(str(old), str(new)))


def button_oct(value: int) -> int:
    return int(f"{value:o}")


def button_bksp(value: int) -> int:
    return value // 10


def parse_button(line: str) -> Callable[[int], int]:
    if line == '[oct]':
        return button_oct
    if line == '[bksp]':
        return button_bksp
    if line[1] == '*':
        factor = int(line[2])
        return functools.partial(button_mul, factor)
    if line[1] == '/':
        factor = int(line[2])
        return functools.partial(button_div, factor)
    if '->' in line:
        old, new = int(line[1]), int(line[-2])
        return functools.partial(button_replace, old, new)
    return functools.partial(button_append, int(line[1]))


def press_buttons(buttons: list[Callable[[int], int]]) -> int:
    cur = 0
    for button in buttons:
        cur = button(cur)
    return cur


def get_next_buttons(buttons: list[Callable[[int], int]], value: int) -> Iterable[int]:
    for b in buttons:
        new = b(value)
        if new <= 9999:
            yield new


def star1(input_: str) -> str:
    buttons = [parse_button(s) for s in input_.split()]
    unique_results:set[int] = set()
    for combination_length in range(1, 4):
        combinations = product(buttons, repeat=combination_length)
        unique_results.update(press_buttons(list(c)) for c in combinations)
    return str(sum(unique_results))


def star2(input_: str) -> str:
    buttons = [parse_button(s) for s in input_.split()]
    result = sum(x for _, x in bfs(0, lambda x: get_next_buttons(buttons, x)))
    return str(result)


if __name__ == '__main__':
    run_day(2026, 5, star1, star2)
