"""Small dependency-free Sudoku generator and solver (MIT).

Generates puzzles with a unique solution and a rough difficulty rating.
  python sudoku_gen.py --clues 32 --seed 1
"""
import argparse
import random

N = 9


def candidates(g, r, c):
    used = set(g[r]) | {g[i][c] for i in range(N)}
    br, bc = r // 3 * 3, c // 3 * 3
    used |= {g[i][j] for i in range(br, br + 3) for j in range(bc, bc + 3)}
    return [v for v in range(1, 10) if v not in used]


def solve(g, rng=None, limit=1):
    """Return up to `limit` solutions (list of grids). Picks the most constrained empty cell first."""
    sols = []

    def rec():
        best, opts = None, None
        for r in range(N):
            for c in range(N):
                if g[r][c] == 0:
                    o = candidates(g, r, c)
                    if best is None or len(o) < len(opts):
                        best, opts = (r, c), o
                        if len(o) <= 1:
                            break
            if opts is not None and len(opts) <= 1:
                break
        if best is None:
            sols.append([row[:] for row in g])
            return len(sols) >= limit
        if rng:
            rng.shuffle(opts)
        r, c = best
        for v in opts:
            g[r][c] = v
            if rec():
                g[r][c] = 0
                return True
        g[r][c] = 0
        return False

    rec()
    return sols


def generate(clues=32, seed=None):
    rng = random.Random(seed)
    grid = [[0] * N for _ in range(N)]
    full = solve(grid, rng)[0]
    cells = [(r, c) for r in range(N) for c in range(N)]
    rng.shuffle(cells)
    left = N * N
    for r, c in cells:
        if left <= clues:
            break
        keep, full[r][c] = full[r][c], 0
        if len(solve([row[:] for row in full], limit=2)) != 1:
            full[r][c] = keep  # removing it would allow a second solution
        else:
            left -= 1
    return full


def rate(puzzle):
    """Rough difficulty: share of empty cells that have exactly one candidate at the start."""
    empty = [(r, c) for r in range(N) for c in range(N) if puzzle[r][c] == 0]
    singles = sum(len(candidates(puzzle, r, c)) == 1 for r, c in empty)
    ratio = singles / max(1, len(empty))
    return "easy" if ratio > 0.5 else "medium" if ratio > 0.25 else "hard"


def show(g):
    return "\n".join(" ".join(str(v) if v else "." for v in row) for row in g)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--clues", type=int, default=32)
    ap.add_argument("--seed", type=int)
    a = ap.parse_args()
    p = generate(a.clues, a.seed)
    print(show(p))
    print("difficulty:", rate(p))
    print("solved:\n" + show(solve([r[:] for r in p])[0]))
