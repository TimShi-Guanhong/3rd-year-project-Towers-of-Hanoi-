from __future__ import annotations
from collections import deque
from dataclasses import dataclass
from typing import List, Tuple, Optional, Set

Move = Tuple[int, int]  # (src, dst)

def direction(src: int, dst: int) -> str:
    """Right if dst>src else Left (only adjacent moves allowed in our 3-peg line)."""
    return "R" if dst > src else "L"

@dataclass(frozen=True)
class State:
    pegs: Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...]]  # top is last element
    # store last two directions, e.g. ("R","R") or ("R", None)
    last1: Optional[str]
    last2: Optional[str]

def is_goal(state: State, n: int, target: int = 2) -> bool:
    return state.pegs[target] == tuple(range(n, 0, -1))

def top_disk(peg: Tuple[int, ...]) -> Optional[int]:
    return peg[-1] if peg else None

def can_place(d: int, peg: Tuple[int, ...]) -> bool:
    t = top_disk(peg)
    return t is None or d < t

def must_go_left(state: State) -> bool:
    return state.last1 == "R" and state.last2 == "R"

def legal_moves(state: State) -> List[Move]:
    """
    Generate legal moves under:
    - standard Hanoi disk rule
    - ONLY adjacent moves on line 0-1-2 (fits left/right definition cleanly)
    - directional constraint: if last two were R,R then next must be L
    """
    pegs = state.pegs
    candidates: List[Move] = [(0,1),(1,0),(1,2),(2,1)]  # adjacent only
    out: List[Move] = []

    need_left = must_go_left(state)

    for src, dst in candidates:
        d = top_disk(pegs[src])
        if d is None:
            continue
        if not can_place(d, pegs[dst]):
            continue

        dirc = direction(src, dst)
        if need_left and dirc != "L":
            continue

        out.append((src, dst))

    # deterministic order (important for reproducibility)
    # prefer left moves first when constrained, else fixed order
    return out

def apply_move(state: State, mv: Move) -> State:
    src, dst = mv
    pegs = [list(p) for p in state.pegs]
    disk = pegs[src].pop()
    pegs[dst].append(disk)

    dirc = direction(src, dst)
    new_last1 = dirc
    new_last2 = state.last1  # shift
    return State(pegs=(tuple(pegs[0]), tuple(pegs[1]), tuple(pegs[2])),
                 last1=new_last1,
                 last2=new_last2)

def solve_constrained(n: int, start: int = 0, target: int = 2) -> List[Move]:
    """
    BFS search for a valid solution.
    BFS gives shortest solution under the constraint (nice for analysis).
    """
    start_pegs = [tuple(), tuple(), tuple()]
    start_pegs[start] = tuple(range(n, 0, -1))
    start_state = State(pegs=(start_pegs[0], start_pegs[1], start_pegs[2]), last1=None, last2=None)

    q = deque([start_state])
    parent = {start_state: (None, None)}  # state -> (prev_state, move)
    visited: Set[State] = {start_state}

    while q:
        s = q.popleft()
        if is_goal(s, n, target):
            # reconstruct
            path: List[Move] = []
            cur = s
            while parent[cur][0] is not None:
                prev, mv = parent[cur]
                path.append(mv)  # type: ignore
                cur = prev  # type: ignore
            path.reverse()
            return path

        for mv in legal_moves(s):
            ns = apply_move(s, mv)
            if ns in visited:
                continue
            visited.add(ns)
            parent[ns] = (s, mv)
            q.append(ns)

    raise RuntimeError("No solution found under the given constraint (unexpected for small n).")

if __name__ == "__main__":
    for n in (3, 4, 5):
        moves = solve_constrained(n)
        print(f"n={n} constrained moves={len(moves)}")
