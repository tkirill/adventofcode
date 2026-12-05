from collections.abc import Callable, Iterable
from collections import deque


def bfs[State](start: State, get_next: Callable[[State], Iterable[State]]) -> Iterable[tuple[int, State]]:
    visited = {start}
    q = deque(visited)
    distance = 0
    while q:
        cur = q.popleft()
        yield distance, cur
        for nxt in get_next(cur):
            if nxt in visited:
                continue
            visited.add(nxt)
            q.append(nxt)
