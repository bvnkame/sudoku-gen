# sudoku-gen

A small, dependency-free Python Sudoku generator and solver. Puzzles always have exactly one solution (checked by a solver that stops at two), and a quick heuristic labels them easy, medium or hard.

```
python sudoku_gen.py --clues 32 --seed 1
pytest -q
```

- Most-constrained-cell backtracking, fast enough for 9x9 on a phone-class CPU.
- Seeded, so the same seed gives the same puzzle (handy for "daily puzzle" features).
- Single file, MIT license.

## Why this exists

We write this kind of code for the puzzle games and learning apps at [NabiGame Studio](https://nabigame.com/) (Da Nang, Vietnam). If you want to play rather than read code, our [Sudoku Blossom](https://nabigame.com/g/sudoku-blossom) game and other [puzzle apps](https://nabigame.com/games.html) are free on Google Play, and the studio blog has [guides for puzzle and training apps](https://nabigame.com/blog.html).
