from dataclasses import dataclass
import re
from collections import defaultdict

from aoc.runner import run_day
from aoc.vector2d import Vector2D
from aoc import bfs


@dataclass(frozen=True)
class CoordInstruction:

    pos: Vector2D


@dataclass(frozen=True)
class OffsetInstruction:

    source: str
    offset: Vector2D


@dataclass(frozen=True)
class BetweenInstruction:

    a: str
    b: str


def parse_instruction(s: str) -> tuple[str, CoordInstruction | OffsetInstruction | BetweenInstruction]:
    if ' is at ' in s:
        name, x, y = re.match(r'([A-Z]+) is at (\d+),(\d+)', s).groups() # type: ignore
        return name, CoordInstruction(Vector2D(int(x), int(y)))
    if 'from' in s:
        name, x, y, src = re.match(r'([A-Z]+) is ([-+]\d+),([-+]\d+) from ([A-Z]+)', s).groups() # type: ignore
        return name, OffsetInstruction(src, Vector2D(int(x), int(y)))
    name, a, b = re.match(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', s).groups() # type: ignore
    return name, BetweenInstruction(a, b)


def read_instructions(input_: str) -> dict[str, Vector2D]:
    result:dict[str, Vector2D] = dict()
    instructions:dict[str, list[tuple[str, CoordInstruction | OffsetInstruction | BetweenInstruction]]] = defaultdict(list)
    for line in input_.splitlines():
        name, instruction = parse_instruction(line)
        match instruction:
            case CoordInstruction(pos):
                result[name] = pos
            case OffsetInstruction(src, _):
                instructions[src].append((name, instruction))
            case BetweenInstruction(a, b):
                instructions[a].append((name, instruction))
                instructions[b].append((name, instruction))
    return result


def star1(input_: str) -> str:
    instructions = read_instructions(input_)
    result = instructions['SHOVEL']
    return f"{result.x},{result.y}"


def star2(input_: str) -> str:
    return ''


if (__name__ == '__main__'):
    run_day(2026, 7, star1, star2)
