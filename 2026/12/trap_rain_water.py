# Day 41 — Trapping Rain Water (Python).
# Two pointers walk in from both ends, tracking the tallest bar seen
# so far on each side: water at a position is bounded by the shorter
# of the two maxima, minus the bar's own height.
# Self-test (no network): python3 trap_rain_water.py


def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual} (expected {expected})")

    # 1. Textbook example.
    check("example [0,1,0,2,1,0,1,3,2,1,2,1]", trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
    # 2. Two basins.
    check("[4,2,0,3,2,5]", trap([4, 2, 0, 3, 2, 5]), 9)
    # 3. Empty input.
    check("empty []", trap([]), 0)
    # 4. Strictly rising — nothing is trapped.
    check("rising [1,2,3]", trap([1, 2, 3]), 0)
    # 5. Single valley.
    check("[3,0,2]", trap([3, 0, 2]), 2)
    # 6. Symmetric bowl.
    check("[2,0,2]", trap([2, 0, 2]), 2)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
