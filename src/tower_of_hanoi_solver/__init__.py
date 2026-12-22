"""Tower of Hanoi solver via recursion and optimal move analysis, built from scratch."""

from .hanoi import HanoiError, minimum_moves, solve

__version__ = "0.1.0"

__all__ = ["HanoiError", "solve", "minimum_moves"]
