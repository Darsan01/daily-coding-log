# Day 39 — Search in Rotated Sorted Array (Python).
# A sorted array rotated at an unknown pivot: at each step, one half
# is still sorted, so binary search can decide which half holds the target.
# Self-test (no network): python3 search_rotated.py


def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        # Left half is sorted.
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        # Otherwise the right half is sorted.
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual} (expected {expected})")

    # 1. Textbook example.
    check("example [4,5,6,7,0,1,2] target 0", search([4, 5, 6, 7, 0, 1, 2], 0), 4)
    # 2. Target absent.
    check("absent [4,5,6,7,0,1,2] target 3", search([4, 5, 6, 7, 0, 1, 2], 3), -1)
    # 3. Single element, present.
    check("single [1] target 1", search([1], 1), 0)
    # 4. Single element, absent.
    check("single [1] target 0", search([1], 0), -1)
    # 5. Target in the sorted right half.
    check("right half [4,5,1,2,3] target 2", search([4, 5, 1, 2, 3], 2), 3)
    # 6. Two elements, rotated.
    check("two [3,1] target 1", search([3, 1], 1), 1)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
