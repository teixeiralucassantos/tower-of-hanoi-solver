"""Tower of Hanoi, built from scratch: move a stack of n differently
sized disks from one peg to another, one disk at a time, never
placing a larger disk on a smaller one - solved via the classic
recursive decomposition, plus the proof that the number of moves it
produces (2^n - 1) is actually optimal, not just a solution."""

from __future__ import annotations

__all__ = ["HanoiError", "solve", "minimum_moves"]


def minimum_moves(disk_count: int) -> int:
    """The minimum number of moves required to solve Hanoi with
    `disk_count` disks: 2^n - 1. This follows from the recursive
    structure itself - moving n disks requires moving the top n-1
    out of the way, moving the bottom disk once, then moving the
    n-1 back on top, giving the recurrence T(n) = 2*T(n-1) + 1 with
    T(0) = 0, which solves to 2^n - 1."""
    if disk_count < 0:
        raise HanoiError("disk_count must be non-negative")
    return (1 << disk_count) - 1


class HanoiError(ValueError):
    pass


def solve(disk_count: int, source: str = "A", target: str = "C", auxiliary: str = "B") -> list[tuple[str, str]]:
    """Returns the full sequence of moves (each a (from_peg,
    to_peg) pair) that moves `disk_count` disks from `source` to
    `target`, using `auxiliary` as the spare peg - via the classic
    recursive decomposition: to move n disks from source to target,
    first move the top n-1 disks from source to auxiliary (using
    target as the spare for that sub-move), then move the single
    remaining (largest) disk directly from source to target, then
    move the n-1 disks from auxiliary to target (using source as
    the spare)."""
    if disk_count < 0:
        raise HanoiError("disk_count must be non-negative")

    moves: list[tuple[str, str]] = []

    def move_disks(count: int, src: str, dst: str, aux: str) -> None:
        if count == 0:
            return
        move_disks(count - 1, src, aux, dst)
        moves.append((src, dst))
        move_disks(count - 1, aux, dst, src)

    move_disks(disk_count, source, target, auxiliary)
    return moves
