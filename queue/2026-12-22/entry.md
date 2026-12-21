# Day 53 — 2026-12-22

## Topic: Missing Number (Python)

**Problem:** Find the one number missing from a list containing n distinct numbers taken from 0 to n — `[3, 0, 1]` gives 2.

## What I learned

- XOR cancels pairs: `x ^ x = 0` and `x ^ 0 = x`, so XOR-ing every index 0..n together with every value in the list leaves only the missing number standing.
- That works because every present number appears twice in the combined XOR (once as an index, once as a value) and cancels itself out, while the missing one appears only as an index.
- The sum formula `n(n+1)/2 - sum(nums)` also works, but XOR never risks overflow in languages with fixed-size integers, which is why it is the version worth remembering.
- Edge cases fall out naturally: `[0]` gives 1 and `[1]` gives 0, with no special-casing, because the loop still XORs both the index and the value.
- Cost is O(n) time and O(1) space — the same single-pass, constant-memory shape as Day 50's Single Number, which used the identical cancellation trick.

## Code

See [`missing_number.py`](missing_number.py) in this folder.

```python
def missing_number(nums):
    result = len(nums)
    for i, value in enumerate(nums):
        result ^= i ^ value
    return result
```

## Example

`[3, 0, 1]` → 2. `[0, 1]` → 2. `[9, 6, 4, 2, 3, 5, 7, 0, 1]` → 8.

## Next

Day 54 topic to be chosen — the next batch after this refill.
