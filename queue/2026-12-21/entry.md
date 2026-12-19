# Day 52 — 2026-12-21

## Topic: Longest Consecutive Sequence (Python)

**Problem:** Find the longest run of consecutive integers in an unsorted list — `[100, 4, 200, 1, 3, 2]` gives 4 (the run 1–4).

## What I learned

- Sorting would work but costs O(n log n); a set gives O(1) lookups, so the whole problem can be done in O(n) if each run is only walked once.
- The trick is to start a run only at its beginning: a value starts a run only if `value - 1` is not in the set, so every run is counted from its first element and never re-walked.
- Walking upward from a start is just "while the next number is in the set, keep going" — the set lookup is what makes each step cheap.
- Duplicates are harmless because the set collapses them before anything is counted; they can never inflate a run's length.
- Negative numbers need no special handling — the same predecessor check works at −2 as at 100, which the test with `[-2, -1, 0, 5]` confirms.
- Cost is O(n) time and O(n) space for the set, a different trade from Day 21's Top K Frequent, which also used a set-like count but for frequency, not adjacency.

## Code

See [`longest_consecutive.py`](longest_consecutive.py) in this folder.

```python
def longest_consecutive(nums):
    values = set(nums)
    best = 0
    for value in values:
        if value - 1 not in values:
            length = 1
            while value + length in values:
                length += 1
            best = max(best, length)
    return best
```

## Example

`[100, 4, 200, 1, 3, 2]` → 4. `[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]` → 9. `[]` → 0.

## Next

Day 53 topic to be chosen — the next batch after this refill.
