from collections.abc import Callable, Iterable
from collections import deque


def bfs[State](start: State, get_next: Callable[[State], Iterable[State]]) -> Iterable[tuple[int, State]]:
    return bfs_multi([start], get_next)


def bfs_multi[State](start: Iterable[State], get_next: Callable[[State], Iterable[State]]) -> Iterable[tuple[int, State]]:
    visited = set(start)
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
        distance += 1


def bfs_trace[State](start: State, dest: State, get_next: Callable[[State], Iterable[State]]) -> list[State]:
    parents:dict[State, State | None] = {start: None}
    q = deque(parents.keys())
    while q:
        cur = q.popleft()
        for nxt in get_next(cur):
            if nxt in parents:
                continue
            parents[nxt] = cur
            q.append(nxt)
    result:list[State] = []
    cur = dest
    while cur:
        result.append(cur)
        cur = parents[cur]
    result.reverse
    return result


def bfs_extended[State](start: Iterable[State], get_next: Callable[[State], Iterable[State]]) -> Iterable[tuple[int, State, State | None]]:
    parents:dict[State, State | None] = {s: None for s in start}
    q = deque(parents.keys())
    distance = 0
    while q:
        cur = q.popleft()
        yield distance, cur, parents[cur]
        for nxt in get_next(cur):
            if nxt in parents:
                continue
            parents[nxt] = cur
            q.append(nxt)
        distance += 1
