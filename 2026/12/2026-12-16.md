# Day 47 — 2026-12-16

## Topic: Jump Game (Python)

**Problem:** Given jumps allowed from each position, can you reach the last index? `[2, 3, 1, 1, 4]` can; `[3, 2, 1, 0, 4]` cannot.

## What I learned

- The only question that matters at each position is "how far can I already reach?" — a single `furthest` number summarises every jump taken so far.
- If the current index is beyond `furthest`, no earlier jump could land here, so the answer is False immediately — there is no way to recover by looking ahead.
- Otherwise the position extends the reach to `i + jump`, and the moment `furthest` covers the last index the answer is True without walking the rest.
- This is greedy, not search: the furthest reach is always at least as good as any shorter reach, so keeping just the maximum never throws away a winning route.
- The single-element list is already at the destination, which falls out of the loop naturally — the check `furthest >= len(nums) - 1` is true before any jump is needed.
- Cost is O(n) time and O(1) space, the same one-pass, running-best shape as Day 30's Coin Change reasoning, but with a reach instead of a count.

## Code

See [`jump_game.py`](jump_game.py) in this folder.

```python
def can_jump(nums):
    furthest = 0
    for i, jump in enumerate(nums):
        if i > furthest:
            return False
        furthest = max(furthest, i + jump)
        if furthest >= len(nums) - 1:
            return True
    return True
```

## Example

`[2, 3, 1, 1, 4]` → True. `[3, 2, 1, 0, 4]` → False. `[0]` → True. `[0, 1]` → False.

## Next

Day 48 topic to be chosen — the next batch after this refill.
