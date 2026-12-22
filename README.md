# tower-of-hanoi-solver

Tower of Hanoi, built entirely from scratch: move a stack of n
differently sized disks from one peg to another, one disk at a
time, never placing a larger disk on a smaller one - solved via the
classic recursive decomposition, with the claim that `2^n - 1` is
actually *optimal* (not just achievable) independently verified.

## Decisions worth knowing

- **The recursion follows directly from the problem's structure**:
  to move `n` disks from source to target, first move the top
  `n-1` out of the way onto the auxiliary peg, move the single
  remaining (largest) disk directly to the target, then move the
  `n-1` disks from auxiliary onto the target - each sub-move using
  whichever peg is currently free as its own spare.
- **`minimum_moves` is a formula (`2^n - 1`), not a count of the
  list `solve` returns** - this matters because it lets `solve`'s
  own move count be checked against an independent claim, rather
  than trivially agreeing with itself.
- **Optimality is independently verified via breadth-first search
  over the actual state graph**, not just asserted: for several
  small `n`, a BFS that explores every legal arrangement of disks
  across the three pegs confirms no shorter solution exists -
  proving `2^n - 1` is genuinely the minimum, not merely a move
  count this particular recursive algorithm happens to produce.

## Usage

```python
from tower_of_hanoi_solver import solve, minimum_moves

minimum_moves(5)   # 31
solve(3)            # [('A', 'C'), ('A', 'B'), ('C', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('A', 'C')]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: solving a 5-disk puzzle
with full move-legality simulation, the exponential-growth
demonstration (the legendary 64-disk version needs over 18
quintillion moves), custom peg names, and error handling.

- `test_two_to_the_n_minus_one_is_actually_the_minimum_not_just_a_solution`
  is the most important check here - it verifies optimality against
  an independently implemented breadth-first search over the real
  state space, rather than trusting the textbook formula's
  derivation alone.
- `test_every_move_in_the_sequence_is_legal_and_reaches_the_goal`
  simulates the actual peg contents move by move, confirming no
  move ever places a larger disk on a smaller one.

## Known limitations

- `solve` materializes the full move list, which is exponential in
  `disk_count` (`2^n - 1` moves) - impractical to enumerate much
  beyond the low tens of disks, even though `minimum_moves` itself
  computes the count for any size instantly via the closed-form
  formula.
- The independent BFS verification of optimality is itself
  exponential in the state space size, so it is only run for very
  small `n` (up to 4) in the tests.
