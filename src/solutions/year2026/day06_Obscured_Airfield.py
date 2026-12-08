from collections.abc import Iterable
from collections import defaultdict
from itertools import permutations

from aoc import bfs
from aoc.runner import run_day
from aoc.extra_itertools import last
from aoc.vector2d import Vector2D
from aoc import vector2d


EXPECTED = {
    1: vector2d.row_col(47, 30),
    2: vector2d.row_col(29, 59),
    3: vector2d.row_col(56, 35)
}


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


def calculate_coordinates(system: dict[int, set[int]], top_left: int, top_right: int) -> dict[int, Vector2D[int]]:
    result:dict[int, Vector2D[int]] = {}
    top_border = bfs.find_path(top_left, top_right, lambda x: system[x])
    if top_border is None:
        raise Exception(f"Can not build the border from {top_left} to {top_right}")
    for col, item in enumerate(top_border):
        result[item] = vector2d.row_col(0, col)
    for state in bfs.walk_state(top_border, lambda x: system[x.cur]):
        if state.prev is None:
            continue
        prev_pos = result[state.prev]
        result[state.cur] = prev_pos + vector2d.row_col(1, 0)
    return result


def try_calculate_offset(coordinates: dict[int, Vector2D[int]], expected: dict[int, Vector2D[int]]) -> Vector2D[int] | None:
    offset = None
    for x, e in expected.items():
        actual = coordinates[x]
        if offset is None:
            offset = actual - e
        elif actual - e != offset:
            return None
    return offset


def star1(input_: str) -> str:
    system = parse_system(input_)
    corners = [x for x, ns in system.items() if len(ns) == 2]
    result = last(x for _, x in bfs.walk(corners, lambda x: system[x]))
    return str(result)


def star2(input_: str) -> str:
    system = parse_system(input_)
    corners = [x for x, ns in system.items() if len(ns) == 2]
    for top_left, top_right in permutations(corners, 2):
        coordinates = calculate_coordinates(system, top_left, top_right)
        offset = try_calculate_offset(coordinates, EXPECTED)
        if offset is None:
            continue
        actual_2026 = coordinates[2026] - offset
        return f"{actual_2026.y},{actual_2026.x}"
    raise Exception('Solution not found')


if __name__ == '__main__':
    run_day(2026, 6, star1, star2)
