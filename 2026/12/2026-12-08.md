# Day 39 — 2026-12-08

## Topic: Search in Rotated Sorted Array (Python)

**Problem:** Find a target in a sorted array that was rotated at an unknown pivot — `[4, 5, 6, 7, 0, 1, 2]`, target `0` → index `4` — in O(log n), returning `-1` if it is absent.

## What I learned

- Rotation breaks the sorted order in exactly one place, so at any midpoint one half is still sorted and the other is not — the sorted half is the one I can reason about.
- The test `nums[lo] <= nums[mid]` tells me the left half is sorted; otherwise the right half must be, because the pivot can only sit in one of them.
- Once I know which half is sorted, the target either lies inside that half's range — so I narrow to it — or it must be in the other half, which is the same "halve the search space" idea as Day 5's Binary Search, just with one extra check per step.
- The comparison uses `<=` on the left edge on purpose: with no duplicates, `nums[lo] == nums[mid]` only happens on a single-element half, which is still sorted, so the branch stays correct.
- Cost is O(log n) time and O(1) space — the same shape as Day 35's Rotate Array, which rotated the array in place, except here I never move anything, I only decide where to look.

## Code

See [`search_rotated.py`](search_rotated.py) in this folder.

```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```

## Example

`[4, 5, 6, 7, 0, 1, 2]`, target `0` → `4`. Target `3` → `-1`. `[3, 1]`, target `1` → `1`.

## Next

Day 40 topic to be chosen — the next batch after this refill.
