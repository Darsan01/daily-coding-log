# Day 54 — Move Zeroes (Python).
# Self-test (no network): python3 move_zeroes.py


def move_zeroes(nums):
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0
    return nums


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('example', move_zeroes([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0])
    check('single zero', move_zeroes([0]), [0])
    check('no zeroes', move_zeroes([1, 2]), [1, 2])
    check('all zeroes', move_zeroes([0, 0, 0]), [0, 0, 0])
    check('zeroes at front', move_zeroes([0, 0, 1]), [1, 0, 0])
    check('negatives kept in order', move_zeroes([-1, 0, -2, 0, 3]), [-1, -2, 3, 0, 0])

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
