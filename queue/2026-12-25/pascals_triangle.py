# Day 56 — Pascal's Triangle (Python).
# Self-test (no network): python3 pascals_triangle.py


def pascals_triangle(num_rows):
    rows = []
    for i in range(num_rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('one row', pascals_triangle(1), [[1]])
    check('two rows', pascals_triangle(2), [[1], [1, 1]])
    check('five rows', pascals_triangle(5), [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]])
    check('last of six rows', pascals_triangle(6)[-1], [1, 5, 10, 10, 5, 1])
    check('zero rows', pascals_triangle(0), [])
    check('row sums double', sum(pascals_triangle(5)[4]), 16)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
