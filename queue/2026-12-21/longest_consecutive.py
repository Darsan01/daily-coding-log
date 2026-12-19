# Day 52 — Longest Consecutive Sequence (Python).
# Find the longest run of consecutive integers in an unsorted list in
# O(n): put the values in a set, start a run only at a value whose
# predecessor is missing, then walk upward counting.
# Self-test (no network): python3 longest_consecutive.py


def longest_consecutive(nums):
    values = set(nums)
    best = 0
    for value in values:
        if value - 1 not in values:
            length = 1
            while value + length in values:
                length += 1
            best = max(best, length)
    return best


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example: [100, 4, 200, 1, 3, 2] -> run 1-4, length 4.
    check('example', longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
    # 2. Empty list.
    check('empty', longest_consecutive([]), 0)
    # 3. Single element.
    check('single', longest_consecutive([9]), 1)
    # 4. Duplicates do not extend a run.
    check('duplicates', longest_consecutive([1, 2, 2, 3, 3, 3]), 3)
    # 5. Two runs, the longer one wins: [0, 3, 7, 2, 5, 8, 4, 6, 0, 1].
    check('two runs', longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9)
    # 6. Negatives count too: [-2, -1, 0, 5] -> run -2 to 0, length 3.
    check('negatives', longest_consecutive([-2, -1, 0, 5]), 3)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
