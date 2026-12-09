from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Vector2D:

    x: int
    y: int

    def __add__(self, other: Any) -> Vector2D:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Any) -> Vector2D:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.__class__(self.x - other.x, self.y - other.y)
    
    def increment(self, v: int) -> Vector2D:
        return self.__class__(self.x + v, self.y + v)
    
    def decrement(self, v: int) -> Vector2D:
        return self.__class__(self.x - v, self.y - v)


def splat(v: int) -> Vector2D:
    return Vector2D(v, v)


def default(factory: Callable[[], int]) -> Vector2D:
    return Vector2D(factory(), factory())


def zero() -> Vector2D:
    return Vector2D(0, 0)


def row_col(row: int, col: int) -> Vector2D:
    return Vector2D(col, row)