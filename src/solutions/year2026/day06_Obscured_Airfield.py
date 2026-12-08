from collections.abc import Iterable
from collections import defaultdict
from itertools import permutations

from aoc import bfs
from aoc.runner import run_day
from aoc.extra_itertools import last


def parse_edges(s: str) -> Iterable[tuple[int, int]]:
    a, bs = s.split('-')
    for b in bs.split(','):
        yield int(a), int(b)


def parse_system(input_: str) -> dict[int, set[int]]:
    result:dict[int, set[int]] = defaultdict(set)
    for line in input_.splitlines():
        for a, b in parse_edges(line):
            result[a].add(b)
            result[b].add(a)
    return result


def star1(input_: str) -> str:
    system = parse_system(input_)
    corners = [x for x, ns in system.items() if len(ns) == 2]
    result = last(x for _, x in bfs.walk(corners, lambda x: system[x]))
    return str(result)


EXPECTED_1 = (47, 30)
EXPECTED_2 = (29, 59)
EXPECTED_3 = (56, 35)


def star2(input_: str) -> str:
    system = parse_system(input_)
    corners = [x for x, ns in system.items() if len(ns) == 2]
    for top_left, top_right in permutations(corners, 2):
        grid:dict[int, tuple[int, int]] = {}
        top_border = bfs.find_path(top_left, top_right, lambda x: system[x])
        if top_border is None:
            raise Exception(f"Can not build the border from {top_left} to {top_right}")
        for col, item in enumerate(top_border):
            grid[item] = (0, col)
        for state in bfs.walk_state(top_border, lambda x: system[x.cur]):
            if state.prev is None:
                continue
            prev_pos = grid[state.prev]
            grid[state.cur] = (prev_pos[0]+1, prev_pos[1])
        actual_1, actual_2, actual_3 = grid[1], grid[2], grid[3]
        dx, dy = actual_1[0] - EXPECTED_1[0], actual_1[1] - EXPECTED_1[1]
        if EXPECTED_2[0] + dx != actual_2[0] or EXPECTED_2[1] + dy != actual_2[1]:
            continue
        if EXPECTED_3[0] + dx != actual_3[0] or EXPECTED_3[1] + dy != actual_3[1]:
            continue
        actual_2026 = grid[2026]
        return f"{actual_2026[0]-dx},{actual_2026[1]-dy}"
    raise Exception('Solution not found')


if __name__ == '__main__':
    run_day(2026, 6, star1, star2)
