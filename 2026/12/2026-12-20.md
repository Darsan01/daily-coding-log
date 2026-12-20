# Day 51 — 2026-12-20

## Topic: Roman to Integer (Python)

**Problem:** Convert a Roman numeral to an integer — `MCMXCIV` is 1994, `LVIII` is 58.

## What I learned

- Reading right to left makes the subtraction rule simple: a symbol smaller than the one already seen is subtracted, everything else is added.
- The only state needed is the previous symbol's value — no lookahead, no index juggling, and no special-casing of the six subtraction pairs (IV, IX, XL, XC, CD, CM).
- The pairs fall out of the rule automatically: in `MCMXCIV`, the C before M subtracts 100, the X before C subtracts 10, and the I before V subtracts 1.
- A dictionary maps each symbol to its value once, so the conversion itself is just a loop over that table — the same lookup-table shape as Day 18's Group Anagrams used for counting letters.
- Empty input is not a valid Roman numeral, so the function assumes at least one symbol; a single symbol like `M` just returns its value.
- Cost is O(n) time and O(1) space beyond the fixed seven-entry table.

## Code

See [`roman_to_integer.py`](roman_to_integer.py) in this folder.

```python
VALUES = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

def roman_to_int(s):
    total = 0
    previous = 0
    for char in reversed(s):
        value = VALUES[char]
        if value < previous:
            total -= value
        else:
            total += value
        previous = value
    return total
```

## Example

`III` → 3. `IV` → 4. `LVIII` → 58. `MCMXCIV` → 1994. `XLII` → 42.

## Next

Day 52 topic to be chosen — the next batch after this refill.
