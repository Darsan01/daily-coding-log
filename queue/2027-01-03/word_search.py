# Day 65 — Word Search (Python).
# Self-test (no network): python3 word_search.py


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


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('found long', exist([list('ABCE'),list('SFCS'),list('ADEE')], 'ABCCED'), True)
    check('found short', exist([list('ABCE'),list('SFCS'),list('ADEE')], 'SEE'), True)
    check('reuse blocked', exist([list('ABCE'),list('SFCS'),list('ADEE')], 'ABCB'), False)
    check('single cell', exist([['A']], 'A'), True)
    check('missing letter', exist([['A','B']], 'C'), False)
    check('snake path', exist([list('AB'),list('CD')], 'ABDC'), True)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
