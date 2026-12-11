from dataclasses import dataclass
import re
from collections import defaultdict
import abc
from typing import Self
from collections.abc import Iterable, Callable

from aoc.runner import run_day
from aoc.vector2d import Vector2D
from aoc import bfs


@dataclass
class Op(abc.ABC):

    @abc.abstractmethod
    def can_resolve(self, positions: dict[str, Vector2D]) -> bool: ...

    @abc.abstractmethod
    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D: ...


@dataclass
class OffsetOp(Op):

    source: str
    offset: Vector2D

    def can_resolve(self, positions: dict[str, Vector2D]) -> bool:
        return self.source in positions

    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D:
        return positions[self.source] + self.offset


@dataclass
class BinaryOp(Op):

    arg_names: tuple[str, str]
    func: Callable[[int, int], int]

    def can_resolve(self, positions: dict[str, Vector2D]) -> bool:
        return all(x in positions for x in self.arg_names)

    def resolve(self, positions: dict[str, Vector2D]) -> Vector2D:
        a, b = [positions[x] for x in self.arg_names]
        return Vector2D(self.func(a.x, b.x), self.func(a.y, b.y))


@dataclass(frozen=True)
class InstructionABC(abc.ABC):

    name: str

    @abc.abstractmethod
    def get_relations(self) -> Iterable[tuple[str, str, Op]]: ...

    @classmethod
    @abc.abstractmethod
    def try_parse(cls, s: str) -> Self | None: ...


@dataclass(frozen=True)
class CoordInstruction(InstructionABC):

    pos: Vector2D

    def get_relations(self) -> Iterable[tuple[str, str, Op]]:
        return []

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

    def get_relations(self) -> Iterable[tuple[str, str, Op]]:
        yield self.source, self.name, OffsetOp(self.source, self.offset)
        yield self.name, self.source, OffsetOp(self.name, Vector2D(-self.offset.x, -self.offset.y))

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

    def get_relations(self) -> Iterable[tuple[str, str, Op]]:
        yield self.a, self.name, BinaryOp((self.a, self.b), lambda x, y: (x + y) // 2)
        yield self.name, self.a, BinaryOp((self.b, self.name), lambda x, y: y + y - x)

        yield self.b, self.name, BinaryOp((self.a, self.b), lambda x, y: (x + y) // 2)
        yield self.name, self.b, BinaryOp((self.a, self.name), lambda x, y: y + y - x)

        yield self.a, self.b, BinaryOp((self.a, self.name), lambda x, y: y + y - x)
        yield self.b, self.a, BinaryOp((self.b, self.name), lambda x, y: y + y - x)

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
    relations:dict[str, dict[str, list[Op]]] = defaultdict(lambda: defaultdict(list))
    instructions_index:dict[str, InstructionABC] = dict()

    for instruction in instructions:
        instructions_index[instruction.name] = instruction
        match instruction:
            case CoordInstruction(name, pos):
                positions[name] = pos
            case _:
                for src, dst, op in instruction.get_relations():
                    relations[src][dst].append(op)

    def get_next(name: str) -> Iterable[str]:
        for n in relations[name]:
            for op in relations[name][n]:
                if op.can_resolve(positions):
                    positions[n] = op.resolve(positions)
                    yield n
                    break
    for _ in bfs.walk(list(positions.keys()), get_next):
        pass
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
