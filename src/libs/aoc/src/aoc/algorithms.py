from collections.abc import Callable, Iterable
from collections import deque
from typing import Self
from dataclasses import dataclass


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


@dataclass(frozen=True)
class BfsInternalState[Node]:

    cur: Node
    distance: int
    visited: dict[Node, Node | None]

    @property
    def prev(self) -> Node | None:
        return self.visited[self.cur]


def bfs_state[State](start: Iterable[State], get_next: Callable[[BfsInternalState[State]], Iterable[State]]) -> Iterable[BfsInternalState[State]]:
    parents:dict[State, State | None] = {s: None for s in start}
    q = deque(parents.keys())
    distance = 0
    while q:
        cur = q.popleft()
        cur_state = BfsInternalState(cur, distance, parents)
        yield cur_state
        for nxt in get_next(cur_state):
            if nxt in parents:
                continue
            parents[nxt] = cur
            q.append(nxt)
        distance += 1


class BfsBuilder[State]:

    __initial: list[State] | None
    __get_next: Callable[[BfsInternalState[State]], Iterable[State]] | None

    def __init__(self):
        self.__initial = None
        self.__get_next = None

    def initial(self, value: State):
        self.__initial = [value]

    def initial_many(self, values: Iterable[State]):
        self.__initial = list(values)

    def get_next(self, callback: Callable[[State], Iterable[State]]):
        self.__get_next = lambda state: callback(state.cur)

    def get_next_state(self, callback: Callable[[BfsInternalState[State]], Iterable[State]]):
        self.__get_next = callback

    def run(self) -> Iterable[State]:
        for state in self.run_state():
            yield state.cur

    def run_state(self) -> Iterable[BfsInternalState[State]]:
        if self.__initial is None:
            raise ValueError("Initial is not specified")
        if self.__get_next is None:
            raise ValueError("get_next is not specified")
        return bfs_state(self.__initial, self.__get_next)
