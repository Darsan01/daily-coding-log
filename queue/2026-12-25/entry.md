# Day 56 — 2026-12-25

## Topic: Pascal's Triangle (Python)

**Problem:** Build the first n rows of Pascal's triangle, where each number is the sum of the two above it — 5 rows end with `[1, 4, 6, 4, 1]`.

## What I learned

- Every row starts and ends with 1, and each interior value is `prev[j-1] + prev[j]` from the row above, so only the previous row is ever needed to build the next.
- Row lengths grow by one each time, which is why the total number of values is 1 + 2 + ... + n rather than n squared.
- The triangle is also the binomial coefficients in disguise: row n holds the coefficients of `(a + b)^n`, which is why `[1, 4, 6, 4, 1]` looks familiar from expanding a fourth power.
- Building row by row from the stored previous row is dynamic programming in its simplest form — the same reuse idea as Day 15's Climbing Stairs, where each answer was built from the two before it.
- Cost is O(n^2) time and O(n^2) space if every row is kept, or O(n) extra space if only the last row is needed.

## Code

See [`pascals_triangle.py`](pascals_triangle.py) in this folder.

```python
def pascals_triangle(num_rows):
    rows = []
    for i in range(num_rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows
```

## Example

1 row → `[[1]]`. 5 rows → `[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]`.

## Next

Day 57 topic to be chosen — the next batch after this refill.
