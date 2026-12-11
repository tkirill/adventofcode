from collections.abc import Callable, Iterable, Iterator, Hashable
from collections import deque
from dataclasses import dataclass


def walk[Node: Hashable](start: Node | list[Node], get_next: Callable[[Node], Iterable[Node]]) -> Iterator[tuple[int, Node]]:
    for state in walk_state(start, lambda x: get_next(x.cur)):
        yield state.distance, state.cur


def find_path[Node: Hashable](start: Node | list[Node], dest: Node, get_next: Callable[[Node], Iterable[Node]]) -> list[Node] | None:
    for state in walk_state(start, lambda x: get_next(x.cur)):
        if state.cur != dest:
            continue
        return state.get_path()
    return None


@dataclass(frozen=True)
class BfsState[Node: Hashable]:

    distance: int
    cur: Node
    visited: dict[Node, Node | None]

    @property
    def prev(self) -> Node | None:
        return self.visited[self.cur]

    def get_path(self) -> list[Node]:
        result: list[Node] = [self.cur]
        while True:
            prev = self.visited.get(result[-1])
            if prev is None:
                break
            result.append(prev)
        result.reverse()
        return result


def walk_state[Node: Hashable](start: Node | list[Node], get_next: Callable[[BfsState[Node]], Iterable[Node]]) -> Iterator[BfsState[Node]]:
    initial = start if isinstance(start, list) else [start]
    parents: dict[Node, Node | None] = {s: None for s in initial}
    q = deque(parents.keys())
    distance = 0
    while q:
        for _ in range(len(q)):
            cur = q.popleft()
            cur_state = BfsState(distance, cur, parents)
            yield cur_state
            for nxt in get_next(cur_state):
                if nxt in parents:
                    continue
                parents[nxt] = cur
                q.append(nxt)
        distance += 1
