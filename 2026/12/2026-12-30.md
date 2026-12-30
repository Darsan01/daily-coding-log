# Day 61 — 2026-12-30

## Topic: Longest Increasing Subsequence (Python)

**Problem:** Given a list of numbers, return the length of the longest strictly increasing subsequence — values in order, not necessarily side by side. `[10,9,2,5,3,7,101,18]` gives `4` (2, 3, 7, 101).

## What I learned

- Keep a list `tails`, where `tails[k]` is the smallest possible ending value of an increasing subsequence of length k+1.
- For each value, binary-search where it belongs: replacing a larger tail keeps future options open, because a smaller ending is always at least as good.
- Appending means this value extends the longest subsequence found so far, so the answer grows by one.
- `tails` itself is not a real subsequence — only its length is the answer, which is the part that feels like a trick until it clicks.
- Cost is O(n log n) time and O(n) space, beating the O(n^2) DP that compares every pair.

## Code

See [`longest_increasing_subsequence.py`](longest_increasing_subsequence.py) in this folder.

```python
def length_of_lis(nums):
    from bisect import bisect_left
    tails = []
    for value in nums:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)
```

## Example

`[10,9,2,5,3,7,101,18]` -> `4`. `[0,1,0,3,2,3]` -> `4`. `[7,7,7,7]` -> `1`.

## Next

Day 62 topic to be chosen — the next batch after this refill.
