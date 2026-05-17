from typing import List, Tuple
Move = Tuple[int,int]

def classic_hanoi(n: int, src: int = 0, dst: int = 2, aux: int = 1) -> List[Move]:
    moves: List[Move] = []
    def rec(k: int, a: int, b: int, c: int):
        if k == 0:
            return
        rec(k-1, a, c, b)
        moves.append((a,b))
        rec(k-1, c, b, a)
    rec(n, src, dst, aux)
    return moves

if __name__ == "__main__":
    for n in (3,4,5):
        m = classic_hanoi(n)
        print(f"n={n} classic moves={len(m)}")  # should be 2^n - 1
