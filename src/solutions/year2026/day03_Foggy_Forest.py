from itertools import combinations, permutations

from aoc.runner import run_day


def star1(input_: str) -> str:
    forest = [list(s) for s in input_.splitlines()]
    result = 0
    for row in range(len(forest)):
        trees = [col for col in range(len(forest[row])) if forest[row][col] == '#']
        for left_col, right_col in combinations(trees, 2):
            bottom_row = row + right_col - left_col
            if bottom_row >= len(forest):
                continue
            if forest[bottom_row][left_col] == '#' and forest[bottom_row][right_col] == '#':
                result += 1
    return str(result)


def star2(input_: str) -> str:
    forest = [list(s) for s in input_.splitlines()]
    result = 0
    trees = set[tuple[int, int]]()
    for row in range(len(forest)):
        for col in range(len(forest[row])):
            if forest[row][col] == '#':
                trees.add((row, col))
    for a, b in permutations(trees, 2):
        row_diff = b[0] - a[0]
        col_diff = b[1] - a[1]
        if b[0] < a[0] or b[1] <= a[1]:
            continue
        c = (a[0] + col_diff, a[1] - row_diff)
        d = (b[0] + col_diff, b[1] - row_diff)
        if c in trees and d in trees:
            result += 1
    return str(result)


if (__name__ == '__main__'):
    run_day(2026, 3, star1, star2)
