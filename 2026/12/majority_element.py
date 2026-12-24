# Day 55 — Majority Element (Python).
# Self-test (no network): python3 majority_element.py


def majority_element(nums):
    candidate = None
    count = 0
    for value in nums:
        if count == 0:
            candidate = value
        count += 1 if value == candidate else -1
    return candidate


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('example [3,2,3]', majority_element([3, 2, 3]), 3)
    check('longer example', majority_element([2, 2, 1, 1, 1, 2, 2]), 2)
    check('single element', majority_element([1]), 1)
    check('all same', majority_element([5, 5, 5]), 5)
    check('majority at the end', majority_element([1, 2, 2]), 2)
    check('negatives', majority_element([-1, -1, 2]), -1)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
