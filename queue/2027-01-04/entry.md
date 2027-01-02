# Day 66 — 2027-01-04

## Topic: Edit Distance (Python)

**Problem:** Given two words, return the minimum number of single-character insertions, deletions or substitutions to turn one into the other: `"horse"` to `"ros"` takes `3`.

## What I learned

- `dp[i][j]` is the cost of converting the first i letters of one word into the first j of the other — a grid of smaller versions of the same problem.
- Matching letters cost nothing extra: `dp[i][j] = dp[i-1][j-1]`.
- Otherwise take the cheapest of delete, insert and substitute, each costing 1 plus the neighbouring cell it comes from.
- The first row and column are the base cases: turning a word into an empty string costs one deletion per letter.
- Cost is O(m x n) time and space, the two-string DP cousin of Day 64 Decode Ways.

## Code

See [`edit_distance.py`](edit_distance.py) in this folder.

```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

## Example

`"horse"` -> `"ros"` is `3`. `"intention"` -> `"execution"` is `5`.

## Next

Day 67 topic to be chosen — the next batch after this refill.
