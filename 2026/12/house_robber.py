# Day 44 — House Robber (Python).
# Houses in a row, never rob two adjacent ones: at each house the
# best total is either skip it (keep the previous best) or rob it
# (its value plus the best from two houses back). Two variables
# carry that forward, so no table is needed.
# Self-test (no network): python3 house_robber.py


def rob(nums):
    prev_best = 0
    best_before_prev = 0
    for amount in nums:
        new_best = max(prev_best, best_before_prev + amount)
        best_before_prev = prev_best
        prev_best = new_best
    return prev_best


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example.
    check('[1, 2, 3, 1]', rob([1, 2, 3, 1]), 4)
    # 2. Textbook example, longer street.
    check('[2, 7, 9, 3, 1]', rob([2, 7, 9, 3, 1]), 12)
    # 3. No houses.
    check('[]', rob([]), 0)
    # 4. One house.
    check('[5]', rob([5]), 5)
    # 5. Ends beat the middle.
    check('[2, 1, 1, 2]', rob([2, 1, 1, 2]), 4)
    # 6. Two big houses separated by small ones.
    check('[100, 1, 1, 100]', rob([100, 1, 1, 100]), 200)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
