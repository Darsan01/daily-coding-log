# Day 49 — 2026-12-18

## Topic: Remove Duplicates from Sorted Array (Python)

**Problem:** Remove duplicates from a sorted list in place and return the new length — `[1, 1, 2]` becomes length 2 with `[1, 2]` at the front.

## What I learned

- Sorted input does the hard work: duplicates are always neighbours, so a duplicate is just a value equal to the one before it — no set or second pass is needed.
- Two pointers split the job: the fast pointer reads every element once, the slow pointer only moves when a genuinely new value is found, so it always points at the next write slot.
- Comparing against `nums[write - 1]` (the last value kept) rather than the previous read element is the key detail — it is the kept list, not the raw list, that decides what counts as new.
- The function returns a length, not a new list: the caller only trusts the first `k` entries, and whatever sits beyond them is leftover, not part of the answer.
- The empty list is the only edge case that needs a guard — with no elements there is no first value to keep, so it returns 0 up front.
- Cost is O(n) time and O(1) extra space, the same two-pointer shape as Day 35's Rotate Array, except here the pointers move at different speeds.

## Code

See [`remove_duplicates.py`](remove_duplicates.py) in this folder.

```python
def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
```

## Example

`[1, 1, 2]` → length 2, `[1, 2]`. `[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]` → length 5, `[0, 1, 2, 3, 4]`. `[]` → 0.

## Next

Day 50 topic to be chosen — the next batch after this refill.
