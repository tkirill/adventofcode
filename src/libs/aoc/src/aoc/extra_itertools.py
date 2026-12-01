from collections import Counter

def least_common[TKey](counter: Counter[TKey], n: int | None = None) -> list[tuple[TKey, int]]:
    if n is None:
        return counter.most_common()[::-1]
    if n <= 0:
        return []
    return counter.most_common()[:-n-1:-1]
