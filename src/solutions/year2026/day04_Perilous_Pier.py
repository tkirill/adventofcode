from aoc.runner import run_day


def try_select_pattern_char(barcode: str, pattern_length: int, offset: int) -> str | None:
    candidate = None
    for pos in range(offset, len(barcode), pattern_length):
        if barcode[pos] == '?':
            continue
        if candidate and barcode[pos] != candidate:
            return None
        candidate = barcode[pos]
    return candidate or 'r'


def try_find_pattern(barcode: str, pattern_length: int) -> str | None:
    pattern:list[str] = []
    for offset in range(pattern_length):
        candidate = try_select_pattern_char(barcode, pattern_length, offset)
        if not candidate:
            return None
        pattern.append(candidate)
    return ''.join(pattern)


def find_shortest_sequence(barcode: str) -> str:
    for pattern_length in range(1, len(barcode)+1):
        pattern = try_find_pattern(barcode, pattern_length)
        if pattern:
            return pattern
    raise Exception(f"pattern not found for barcode '{barcode}'")


def star1(input_: str) -> str:
    result = sum(len(find_shortest_sequence(x)) for x in input_.splitlines())
    return str(result)


def star2(input_: str) -> str:
    barcode = ''.join(input_.splitlines())
    result = len(find_shortest_sequence(barcode))
    return str(result)


if (__name__ == '__main__'):
    run_day(2026, 4, star1, star2)
