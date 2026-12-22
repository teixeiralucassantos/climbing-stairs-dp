from functools import lru_cache

import pytest

from climbing_stairs_dp import ClimbingStairsError, count_climbing_ways


@lru_cache(maxsize=None)
def _brute_force(n):
    if n == 0 or n == 1:
        return 1
    return _brute_force(n - 1) + _brute_force(n - 2)


class TestCountClimbingWays:
    def test_zero_steps_has_one_way_do_nothing(self):
        assert count_climbing_ways(0) == 1

    def test_one_step_has_one_way(self):
        assert count_climbing_ways(1) == 1

    def test_two_steps_has_two_ways(self):
        assert count_climbing_ways(2) == 2

    def test_a_few_more_small_cases(self):
        assert count_climbing_ways(3) == 3
        assert count_climbing_ways(4) == 5
        assert count_climbing_ways(5) == 8

    def test_a_negative_n_raises(self):
        with pytest.raises(ClimbingStairsError):
            count_climbing_ways(-1)


class TestAgainstAMemoizedRecursiveReference:
    def test_many_values_of_n_match_a_naive_recursive_reference(self):
        """The core correctness property: the O(1)-extra-space
        rolling-variable approach must match a straightforward (if
        exponential without memoization) recursive definition -
        "ways to reach n is ways to reach n-1 plus ways to reach
        n-2" - directly, across a range of n values."""
        for n in range(25):
            assert count_climbing_ways(n) == _brute_force(n)
