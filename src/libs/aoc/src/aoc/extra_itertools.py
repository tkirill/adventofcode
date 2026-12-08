from collections import Counter, deque
from collections.abc import Iterable


def least_common[TKey](counter: Counter[TKey], n: int | None = None) -> list[tuple[TKey, int]]:
    if n is None:
        return counter.most_common()[::-1]
    if n <= 0:
        return []
    return counter.most_common()[:-n-1:-1]


def last[TValue](values: Iterable[TValue], n: int=1) -> TValue | None:
    result = None
    for cur in values:
        result = cur
    return result


def lastn[TValue](values: Iterable[TValue], n: int=1) -> list[TValue]:
    buf = deque[TValue](values, maxlen=n)
    return list(buf)
