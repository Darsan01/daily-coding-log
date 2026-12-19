# Day 50 — Single Number (Python).
# Every element appears twice except one: XOR the whole list and the
# pairs cancel out (a ^ a = 0, a ^ 0 = a), leaving the single number.
# Self-test (no network): python3 single_number.py


def single_number(nums):
    result = 0
    for num in nums:
        result ^= num
    return result


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example: [2, 2, 1] -> 1.
    check('[2, 2, 1]', single_number([2, 2, 1]), 1)
    # 2. Single number in the middle: [4, 1, 2, 1, 2] -> 4.
    check('[4, 1, 2, 1, 2]', single_number([4, 1, 2, 1, 2]), 4)
    # 3. Single element.
    check('[1]', single_number([1]), 1)
    # 4. Negative numbers cancel the same way.
    check('[-1, -1, -2]', single_number([-1, -1, -2]), -2)
    # 5. Single number first.
    check('[7, 3, 3]', single_number([7, 3, 3]), 7)
    # 6. Longer list, single at the end.
    check('[5, 5, 9, 9, 8]', single_number([5, 5, 9, 9, 8]), 8)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
