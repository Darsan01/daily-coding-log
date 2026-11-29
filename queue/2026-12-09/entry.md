# Day 40 — 2026-12-09

## Topic: Longest Palindromic Substring (Python)

**Problem:** Return the longest substring of a string that reads the same forwards and backwards — `"babad"` → `"bab"`, `"cbbd"` → `"bb"`.

## What I learned

- A palindrome is defined by its centre, not its ends: expanding outwards from a middle character (or between two characters) grows the palindrome one matching pair at a time, and stops at the first mismatch.
- Every position gives two centres to try — odd-length, centred on the character itself, and even-length, centred between it and the next character — so no palindrome is missed, which is why `"cbbd"` finds `"bb"` even though it has no single middle character.
- Keeping only the best expansion so far means I never store all the palindromes, just the longest one seen — the same "track the best, not everything" shape as Day 3's Maximum Subarray.
- The expansion helper returns `s[left + 1:right]` because the loop overshoots by one on both sides when it stops; slicing back by one on each side is what recovers the actual palindrome.
- Cost is O(n²) time in the worst case (every centre expands) and O(1) extra space — slower than Day 4's Valid Palindrome check, which only had to test one string, because here the palindrome itself has to be found first.

## Code

See [`longest_palindrome.py`](longest_palindrome.py) in this folder.

```python
def longest_palindrome(s):
    if len(s) < 2:
        return s
    best = s[0]

    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    for i in range(len(s)):
        for candidate in (expand(i, i), expand(i, i + 1)):
            if len(candidate) > len(best):
                best = candidate
    return best
```

## Example

`"babad"` → `"bab"`. `"cbbd"` → `"bb"`. `"racecar"` → `"racecar"`. `"ac"` → `"a"`.

## Next

Day 41 topic to be chosen — the next batch after this refill.
