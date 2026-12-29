# Day 60 — Rotting Oranges (Python).
# Self-test (no network): python3 rotting_oranges.py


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


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('example', oranges_rotting([[2,1,1],[1,1,0],[0,1,1]]), 4)
    check('unreachable', oranges_rotting([[2,1,1],[0,1,1],[1,0,1]]), -1)
    check('none fresh', oranges_rotting([[0,2]]), 0)
    check('single fresh', oranges_rotting([[1]]), -1)
    check('line spreads', oranges_rotting([[2,1,1,1]]), 3)
    check('two sources', oranges_rotting([[2,1,1,1,2]]), 2)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
