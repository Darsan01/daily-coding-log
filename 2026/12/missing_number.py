# Day 53 — Missing Number (Python).
# Self-test (no network): python3 missing_number.py


def missing_number(nums):
    result = len(nums)
    for i, value in enumerate(nums):
        result ^= i ^ value
    return result


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('example [3,0,1]', missing_number([3, 0, 1]), 2)
    check('[0,1] missing 2', missing_number([0, 1]), 2)
    check('longer list', missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]), 8)
    check('single [0]', missing_number([0]), 1)
    check('single [1]', missing_number([1]), 0)
    check('missing in middle', missing_number([0, 2, 3, 4]), 1)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
