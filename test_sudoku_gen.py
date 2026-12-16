from sudoku_gen import generate, solve, rate


def test_unique_and_valid():
    for seed in range(3):
        p = generate(34, seed)
        assert sum(v != 0 for r in p for v in r) >= 17
        sols = solve([r[:] for r in p], limit=2)
        assert len(sols) == 1
        s = sols[0]
        assert all(sorted(r) == list(range(1, 10)) for r in s)
        assert rate(p) in ("easy", "medium", "hard")
