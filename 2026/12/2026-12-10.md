# Day 41 — 2026-12-10

## Topic: Trapping Rain Water (Python)

**Problem:** Given bar heights, work out how much rain water is trapped between them — `[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` → `6` units.

## What I learned

- Water at any position is trapped only up to the shorter of the tallest bar on its left and the tallest bar on its right, minus the bar's own height — a bar with no taller bar on either side traps nothing.
- Two pointers walking in from the ends work because the side with the lower bar is always the limiting side: whatever is trapped there is decided by that side's maximum, so that pointer can move on safely.
- Updating the running maximum before adding the water matters — `left_max` is the tallest bar seen so far on that side, and `left_max - height[left]` can never go negative once the maximum includes the current bar.
- The pointer that moves is always the one on the lower side, which is the same "move the weaker pointer" idea as Day 23's Container With Most Water, except here the trapped amount accumulates instead of a single area being measured.
- Cost is O(n) time and O(1) extra space — the two-pointer walk replaces the obvious approach of precomputing a left-maximum and right-maximum array for every position.

## Code

See [`trap_rain_water.py`](trap_rain_water.py) in this folder.

```python
def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
```

## Example

`[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` → `6`. `[4, 2, 0, 3, 2, 5]` → `9`. `[2, 0, 2]` → `2`. `[1, 2, 3]` → `0`.

## Next

Day 42 topic to be chosen — the next batch after this refill.
