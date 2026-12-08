from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol, Self


class Scalar(Protocol):
    def __add__(self, other: Self, /) -> Self: ...
    def __sub__(self, other: Self, /) -> Self: ...


@dataclass(frozen=True)
class Vector2D[TScalar: Scalar]:

    x: TScalar
    y: TScalar

    def __add__(self, other: Self) -> Self:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.__class__(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Self) -> Self:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.__class__(self.x - other.x, self.y - other.y)
    
    def increment(self, v: TScalar) -> Self:
        return self.__class__(self.x + v, self.y + v)
    
    def decrement(self, v: TScalar) -> Self:
        return self.__class__(self.x - v, self.y - v)


def splat[TScalar: Scalar](v: TScalar) -> Vector2D[TScalar]:
    return Vector2D(v, v)


def default[TScalar: Scalar](factory: Callable[[], TScalar]) -> Vector2D[TScalar]:
    return Vector2D(factory(), factory())


def zero() -> Vector2D[int]:
    return Vector2D(0, 0)


def row_col[TScalar: Scalar](row: TScalar, col: TScalar) -> Vector2D[TScalar]:
    return Vector2D(col, row)