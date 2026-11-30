from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol, Self


class Scalar(Protocol):
    def __add__(self, other: Self, /) -> Self: ...


@dataclass(frozen=True)
class Vector2D[TScalar: Scalar]:

    v1: TScalar
    v2: TScalar

    def __add__(self, other: Self) -> Self:
        if not isinstance(other, self.__class__):
            raise NotImplemented
        return self.__class__(self.v1 + other.v1, self.v2 + other.v2)
    
    def increment(self, v: TScalar) -> Self:
        return self.__class__(self.v1 + v, self.v2 + v)


def splat[TScalar: Scalar](v: TScalar) -> Vector2D[TScalar]:
    return Vector2D(v, v)
    
def default[TScalar: Scalar](factory: Callable[[], TScalar]) -> Vector2D[TScalar]:
    return Vector2D(factory(), factory())

def zero() -> Vector2D[int]:
    return Vector2D(0, 0)