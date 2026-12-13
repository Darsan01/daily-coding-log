# Day 44 — 2026-12-13

## Topic: House Robber (Python)

**Problem:** Houses in a row hold amounts of money, but robbing two adjacent houses triggers the alarm — `[2, 7, 9, 3, 1]` → `12` (rob houses 2 and 9, plus 1, skipping the neighbours).

## What I learned

- At each house there are only two choices, and the best total so far is all I need to decide: skip this house and keep the previous best, or rob it and add it to the best from two houses back.
- The two variables are the whole state — `prev_best` is the best total up to the previous house, `best_before_prev` is the best up to the one before that — so the table from a textbook DP never has to be stored.
- Updating them in the right order matters: the new best is computed first, then the old best slides one step back, otherwise robbing a house would count its own neighbour as "two back".
- The greedy trap is taking the biggest house first: `[100, 1, 1, 100]` is worth `200` by taking both ends, which a greedy pick of the first `100` alone would miss by blocking the second.
- Cost is O(n) time and O(1) space — the same "keep only what the next step needs" shape as Day 15's Climbing Stairs, which also carried two running values forward.
- This is a different DP from Day 30's Coin Change: there the same coin could be reused and order did not matter, here each house is used at most once and adjacency is the constraint.

## Code

See [`house_robber.py`](house_robber.py) in this folder.

```python
def rob(nums):
    prev_best = 0
    best_before_prev = 0
    for amount in nums:
        new_best = max(prev_best, best_before_prev + amount)
        best_before_prev = prev_best
        prev_best = new_best
    return prev_best
```

## Example

`[1, 2, 3, 1]` → `4`. `[2, 7, 9, 3, 1]` → `12`. `[100, 1, 1, 100]` → `200`.

## Next

Day 45 topic to be chosen — the next batch after this refill.
