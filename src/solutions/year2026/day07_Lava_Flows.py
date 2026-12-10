from dataclasses import dataclass
import re
from collections import defaultdict
import abc
from typing import Self
from collections.abc import Iterable

from aoc.runner import run_day
from aoc.vector2d import Vector2D
from aoc import bfs


@dataclass(frozen=True)
class InstructionABC(abc.ABC):

    name: str

    @abc.abstractmethod
    def can_resolve(self, positions: dict[str, Vector2D]) -> bool: ...

    @abc.abstractmethod
    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D: ...

    @classmethod
    @abc.abstractmethod
    def try_parse(cls, s: str) -> Self | None: ...


@dataclass(frozen=True)
class CoordInstruction(InstructionABC):

    pos: Vector2D

    def can_resolve(self, positions: dict[str, Vector2D]) -> bool:
        return True

    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D:
        return self.pos

    @classmethod
    def try_parse(cls, s: str) -> Self | None:
        if (m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", s)) is None:
            return None
        name, x, y = m.groups()
        return cls(name, Vector2D(int(x), int(y)))


@dataclass(frozen=True)
class OffsetInstruction(InstructionABC):

    source: str
    offset: Vector2D

    def can_resolve(self, positions: dict[str, Vector2D]) -> bool:
        return self.source in positions

    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D:
        return positions[self.source] + self.offset

    @classmethod
    def try_parse(cls, s: str) -> Self | None:
        if (m := re.fullmatch(r"([A-Z]+) is ([-+]?\d+),([-+]?\d+) from ([A-Z]+)", s)) is None:
            return None
        name, x, y, src = m.groups()
        return cls(name, src, Vector2D(int(x), int(y)))


@dataclass(frozen=True)
class BetweenInstruction(InstructionABC):

    a: str
    b: str

    def can_resolve(self, positions: dict[str, Vector2D]) -> bool:
        return self.a in positions and self.b in positions

    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D:
        tmp = positions[self.a] + positions[self.b]
        return Vector2D(tmp.x // 2, tmp.y // 2)

    @classmethod
    def try_parse(cls, s: str) -> Self | None:
        if (m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", s)) is None:
            return None
        name, a, b = m.groups()
        return cls(name, a, b)


INSTRUCTION_TYPES: tuple[type[InstructionABC], ...] = (
    CoordInstruction,
    OffsetInstruction,
    BetweenInstruction,
)


def parse_instruction(s: str) -> InstructionABC:
    for cls in INSTRUCTION_TYPES:
        if (parsed := cls.try_parse(s)) is not None:
            return parsed
    raise ValueError(f"Unknown instruction: {s!r}")


def eval_instructions(instructions: list[InstructionABC]) -> dict[str, Vector2D]:
    positions:dict[str, Vector2D] = dict()
    relations:dict[str, list[str]] = defaultdict(list)
    instructions_index:dict[str, InstructionABC] = dict()

    for instruction in instructions:
        instructions_index[instruction.name] = instruction
        match instruction:
            case CoordInstruction(name, pos):
                positions[name] = pos
            case OffsetInstruction(name, src, _):
                relations[src].append(name)
            case BetweenInstruction(name, a, b):
                relations[a].append(name)
                relations[b].append(name)
            case _:
                raise ValueError(f"Unknown instruction type: {instruction}")

    def get_next(name: str) -> Iterable[str]:
        for n in relations[name]:
            instruction = instructions_index[n]
            if instruction.can_resolve(positions):
                yield n
    for _, n in bfs.walk(list(positions.keys()), get_next):
        positions[n] = instructions_index[n].resolve(positions)
    return positions


def star1(input_: str) -> str:
    instructions = [parse_instruction(s) for s in input_.splitlines()]
    positions = eval_instructions(instructions)
    result = positions['SHOVEL']
    return f"{result.x},{result.y}"


def star2(input_: str) -> str:
    return ''


if (__name__ == '__main__'):
    run_day(2026, 7, star1, star2)
