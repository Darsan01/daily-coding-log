# Day 54 — 2026-12-23

## Topic: Move Zeroes (Python)

**Problem:** Move every 0 in a list to the end, in place, keeping the non-zero values in their original order — `[0, 1, 0, 3, 12]` becomes `[1, 3, 12, 0, 0]`.

## What I learned

- One pointer writes, the other reads: `write` marks where the next non-zero value belongs, and scanning left to right copies each non-zero value into that slot.
- Because values are copied in scan order, their relative order is preserved for free — stability comes from never jumping ahead.
- After the scan, everything from `write` to the end is filled with zeroes; the count is exactly the number of zeroes skipped, so nothing is lost or duplicated.
- Doing it in place means no second list: the same array is compacted at the front and padded at the back.
- Cost is O(n) time and O(1) extra space — a gentler cousin of Day 49's Remove Duplicates, which used the same slow/fast pointer compaction on a sorted list.

## Code

See [`move_zeroes.py`](move_zeroes.py) in this folder.

```python
def move_zeroes(nums):
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0
    return nums
```

## Example

`[0, 1, 0, 3, 12]` → `[1, 3, 12, 0, 0]`. `[0]` → `[0]`. `[1, 2]` → `[1, 2]`.

## Next

Day 55 topic to be chosen — the next batch after this refill.
