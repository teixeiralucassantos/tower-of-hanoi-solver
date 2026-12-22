from collections import deque

import pytest

from tower_of_hanoi_solver import HanoiError, minimum_moves, solve


def _simulate(disk_count, moves, source="A", target="C", auxiliary="B"):
    pegs = {source: list(range(disk_count, 0, -1)), target: [], auxiliary: []}
    for frm, to in moves:
        if not pegs[frm]:
            return False
        disk = pegs[frm].pop()
        if pegs[to] and pegs[to][-1] < disk:
            return False
        pegs[to].append(disk)
    return pegs[target] == list(range(disk_count, 0, -1))


def _bfs_minimum_moves(n: int) -> int:
    """An independent reference: a breadth-first search over the
    actual state graph (every legal arrangement of disks across 3
    pegs), used to confirm that 2^n - 1 really is the shortest
    possible solution, not merely a solution the recursive
    algorithm happens to produce."""
    if n == 0:
        return 0
    start = (tuple(range(n, 0, -1)), (), ())
    goal = tuple(range(n, 0, -1))
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        state, distance = queue.popleft()
        if state[2] == goal:
            return distance
        for i in range(3):
            if not state[i]:
                continue
            disk = state[i][-1]
            for j in range(3):
                if i == j or (state[j] and state[j][-1] < disk):
                    continue
                new_state = list(state)
                new_state[i] = state[i][:-1]
                new_state[j] = state[j] + (disk,)
                new_state = tuple(new_state)
                if new_state not in visited:
                    visited.add(new_state)
                    queue.append((new_state, distance + 1))
    raise AssertionError("goal unreachable")


class TestMinimumMoves:
    def test_the_classic_formula(self):
        assert [minimum_moves(n) for n in range(6)] == [0, 1, 3, 7, 15, 31]

    def test_a_negative_disk_count_is_rejected(self):
        with pytest.raises(HanoiError):
            minimum_moves(-1)


class TestSolve:
    def test_zero_disks_needs_no_moves(self):
        assert solve(0) == []

    def test_the_move_count_matches_minimum_moves(self):
        for n in range(8):
            assert len(solve(n)) == minimum_moves(n)

    def test_every_move_in_the_sequence_is_legal_and_reaches_the_goal(self):
        for n in range(7):
            assert _simulate(n, solve(n))

    def test_a_negative_disk_count_is_rejected(self):
        with pytest.raises(HanoiError):
            solve(-1)

    def test_custom_peg_names_are_honored(self):
        moves = solve(2, source="X", target="Z", auxiliary="Y")
        pegs_used = {peg for move in moves for peg in move}
        assert pegs_used == {"X", "Y", "Z"}


class TestOptimalityAgainstIndependentBFS:
    def test_two_to_the_n_minus_one_is_actually_the_minimum_not_just_a_solution(self):
        """The core property worth verifying: 2^n - 1 is claimed to
        be optimal, not merely achievable. This checks that claim
        against an independent breadth-first search over the real
        state graph of legal disk arrangements, for several small
        n, confirming no shorter solution exists."""
        for n in range(5):
            assert minimum_moves(n) == _bfs_minimum_moves(n)
