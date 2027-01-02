# Day 65 — 2027-01-03

## Topic: Word Search (Python)

**Problem:** Given a grid of letters and a word, return True if the word can be traced through horizontally or vertically adjacent cells, using each cell at most once.

## What I learned

- Try every cell as the starting letter, then depth-first search matches the word one character at a time.
- Before recursing, blank the current cell (or mark it visited) so the path cannot reuse it, then restore it on the way back — the undo step is the whole backtracking idea, like Day 57 Subsets.
- A branch dies as soon as a letter mismatches or the path steps off the grid, which prunes most of the search early.
- Reaching the end of the word means a full path exists, so True propagates straight back up.
- Worst case is O(rows x cols x 4^length), but mismatches cut it down hard in practice.

## Code

See [`word_search.py`](word_search.py) in this folder.

```python
def exist(board, word):
    rows, cols = len(board), len(board[0])
    def search(r, c, index):
        if index == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[index]:
            return False
        board[r][c] = '#'
        found = any(search(r+dr, c+dc, index+1)
                    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)))
        board[r][c] = word[index]
        return found
    return any(search(r, c, 0) for r in range(rows) for c in range(cols))
```

## Example

Board `ABCE / SFCS / ADEE`: `"ABCCED"` -> `True`, `"SEE"` -> `True`, `"ABCB"` -> `False`.

## Next

Day 66 topic to be chosen — the next batch after this refill.
