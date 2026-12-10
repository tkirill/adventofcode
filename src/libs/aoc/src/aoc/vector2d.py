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
    
    @classmethod
    def splat(cls, v: int) -> Vector2D:
        return Vector2D(v, v)

    @classmethod
    def default(cls, factory: Callable[[], int]) -> Vector2D:
        return Vector2D(factory(), factory())

    @classmethod
    def zero(cls) -> Vector2D:
        return Vector2D(0, 0)

    @classmethod
    def row_col(cls, row: int, col: int) -> Vector2D:
        return Vector2D(col, row)
