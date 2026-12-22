# climbing-stairs-dp

Counting the number of distinct ways to climb a staircase of `n`
steps, taking either 1 or 2 steps at a time, built entirely from
scratch via bottom-up dynamic programming.

## Decisions worth knowing

- **The number of ways to reach step `i` is the number of ways to
  reach step `i - 1` plus the number of ways to reach step
  `i - 2`** - every way of reaching step `i` ends with one of
  exactly those two final moves (a last 1-step or a last 2-step),
  and the two cases are mutually exclusive and collectively
  exhaustive, so the counts simply add.
- **This recurrence is exactly the Fibonacci sequence in
  disguise** - a point worth naming explicitly, since recognizing
  the connection immediately tells you the time and space
  complexity options available, and confirms the sequence of
  values (`1, 1, 2, 3, 5, 8, 13, ...`) without needing to re-derive
  it from scratch.
- **Only the two most recently computed values are ever needed**
  to compute the next one, so two rolling variables are enough -
  no array of size `n` is allocated, giving O(1) extra space
  instead of the O(n) a full DP table would use.

## Usage

```python
from climbing_stairs_dp import count_climbing_ways

count_climbing_ways(5)  # 8
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a staircase-climbing
scenario, base cases (`n=0`, `n=1`, `n=2`), a negative-`n` error
case, and a broader check against an independent memoized
recursive reference across a range of `n` values.

- `test_many_values_of_n_match_a_naive_recursive_reference` is
  the strongest available correctness check - confirming the O(1)-
  space rolling-variable approach matches the straightforward
  recursive definition directly.

## Known limitations

- `n` must be non-negative; `ClimbingStairsError` is raised
  otherwise, since "ways to climb a staircase of negative height"
  has no sensible interpretation.
- Only supports steps of exactly 1 or 2; a caller wanting an
  arbitrary set of allowed step sizes would need a more general
  (though structurally similar) dynamic programming formulation.
