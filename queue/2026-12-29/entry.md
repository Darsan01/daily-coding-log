# Day 60 — 2026-12-29

## Topic: Rotting Oranges (Python)

**Problem:** Given a grid of empty cells (0), fresh oranges (1) and rotten oranges (2), every minute each rotten orange rots its fresh neighbours. Return the minutes until none are fresh, or -1 if some can never rot.

## What I learned

- Start the queue with every rotten orange at once: multi-source BFS makes all of them spread in parallel, minute by minute.
- Process the queue one level at a time — each level is exactly one minute, so the level count is the answer.
- Count fresh oranges up front and decrement as they rot; if the count never reaches zero, those oranges were walled off and the answer is -1.
- Marking a cell rotten when it is enqueued (not when dequeued) stops the same orange entering the queue twice.
- Cost is O(rows x cols) time and space — every cell is visited at most once, a grid cousin of Day 34 Number of Islands.

## Code

See [`rotting_oranges.py`](rotting_oranges.py) in this folder.

```python
def oranges_rotting(grid):
    from collections import deque
    rows, cols = len(grid), len(grid[0])
    queue, fresh = deque(), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1
```

## Example

`[[2,1,1],[1,1,0],[0,1,1]]` -> `4`. `[[2,1,1],[0,1,1],[1,0,1]]` -> `-1`. `[[0,2]]` -> `0`.

## Next

Day 61 topic to be chosen — the next batch after this refill.
