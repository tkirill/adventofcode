from aoc.runner import run_day


def star1(input_: str) -> str:
    steps = [(x[0], int(x[1:])) for x in input_.splitlines()]
    cur = 50
    result = 0
    for direction, distance in steps:
        delta = distance if direction == 'R' else -distance
        cur = (cur + delta % 100 + 100) % 100
        if cur == 0:
            result += 1
    return str(result)



def star2(input_: str) -> str:
    steps = [(x[0], int(x[1:])) for x in input_.splitlines()]
    cur = 50
    result = 0
    for direction, distance in steps:
        d, m = divmod(distance, 100)
        result += d
        delta = m if direction == 'R' else -m
        prev = cur
        cur += delta
        if cur > 99 or cur <= 0 and prev > 0:
            result += 1
        cur = (cur + 100) % 100
    return str(result)


if (__name__ == '__main__'):
    run_day(2025, 1, star1, star2)
