# Day 64 — 2027-01-02

## Topic: Decode Ways (Python)

**Problem:** Letters map to numbers (A=1 ... Z=26). Given a digit string, count how many ways it can be decoded: `"226"` gives `3` (BZ, VF, BBF).

## What I learned

- `dp[i]` counts the ways to decode the first i digits, so the answer builds left to right like Day 30 Coin Change.
- A single digit can extend every previous decoding — unless it is 0, which no letter maps to.
- A two-digit pair can also extend the count when it falls between 10 and 26, which is where the extra ways come from.
- Zeroes are the trap: `"06"` is invalid, and a 0 only survives as part of 10 or 20.
- Only the last two counts matter, so two variables replace the table: O(n) time, O(1) space.

## Code

See [`decode_ways.py`](decode_ways.py) in this folder.

```python
def num_decodings(s):
    prev2, prev1 = 1, 1  # ways for empty prefix, then first digit handled in loop
    if s[0] == '0':
        return 0
    for i in range(1, len(s)):
        current = 0
        if s[i] != '0':
            current += prev1
        if 10 <= int(s[i-1:i+1]) <= 26:
            current += prev2
        prev2, prev1 = prev1, current
    return prev1
```

## Example

`"12"` -> `2`. `"226"` -> `3`. `"06"` -> `0`.

## Next

Day 65 topic to be chosen — the next batch after this refill.
