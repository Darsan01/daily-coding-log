# Day 49 — Remove Duplicates from Sorted Array (Python).
# In a sorted list, duplicates sit next to each other, so one pass
# with a slow write pointer and a fast read pointer keeps the first
# copy of each value and returns the new length, in place.
# Self-test (no network): python3 remove_duplicates.py


def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example: [1, 1, 2] -> length 2, front [1, 2].
    nums = [1, 1, 2]
    check('example', (remove_duplicates(nums), nums[:2]), (2, [1, 2]))
    # 2. Longer run: [0, 0, 1, 1, 1, 2, 2, 3, 3, 4] -> 5, [0, 1, 2, 3, 4].
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    check('long', (remove_duplicates(nums), nums[:5]), (5, [0, 1, 2, 3, 4]))
    # 3. Empty list.
    check('empty', remove_duplicates([]), 0)
    # 4. Single element.
    check('single', remove_duplicates([7]), 1)
    # 5. No duplicates at all.
    nums = [1, 2, 3]
    check('none', (remove_duplicates(nums), nums[:3]), (3, [1, 2, 3]))
    # 6. All the same value.
    nums = [5, 5, 5, 5]
    check('all same', (remove_duplicates(nums), nums[:1]), (1, [5]))

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
