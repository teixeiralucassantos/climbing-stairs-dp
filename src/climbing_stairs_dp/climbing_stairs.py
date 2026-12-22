"""Counting the number of distinct ways to climb a staircase of
`n` steps, taking either 1 or 2 steps at a time, built from
scratch via bottom-up dynamic programming - the result sequence is
exactly the Fibonacci sequence in disguise, computed here with
O(1) extra space rather than a full table, since only the two most
recent values are ever needed."""

from __future__ import annotations

__all__ = ["count_climbing_ways", "ClimbingStairsError"]


class ClimbingStairsError(ValueError):
    """Raised when `n` is negative."""


def count_climbing_ways(n: int) -> int:
    """Returns the number of distinct ways to reach step `n` of a
    staircase, taking either 1 or 2 steps at a time, starting from
    step `0`.

    The number of ways to reach step `i` is the number of ways to
    reach step `i - 1` (then take one final 1-step) plus the
    number of ways to reach step `i - 2` (then take one final
    2-step) - every way of reaching step `i` ends with one of
    exactly those two final moves, and the two cases are mutually
    exclusive and collectively exhaustive, so they can simply be
    added. Only the two most recently computed values are ever
    needed to compute the next one, so two rolling variables
    (`previous_two`, `previous_one`) are enough - no array of size
    `n` is allocated.
    """
    if n < 0:
        raise ClimbingStairsError("n must be non-negative")

    if n == 0:
        return 1

    previous_two, previous_one = 1, 1

    for _ in range(2, n + 1):
        previous_two, previous_one = previous_one, previous_two + previous_one

    return previous_one
