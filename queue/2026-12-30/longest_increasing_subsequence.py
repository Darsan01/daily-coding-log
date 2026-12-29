# Day 61 — Longest Increasing Subsequence (Python).
# Self-test (no network): python3 longest_increasing_subsequence.py


def length_of_lis(nums):
    from bisect import bisect_left
    tails = []
    for value in nums:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('example', length_of_lis([10,9,2,5,3,7,101,18]), 4)
    check('second example', length_of_lis([0,1,0,3,2,3]), 4)
    check('all equal', length_of_lis([7,7,7,7]), 1)
    check('sorted', length_of_lis([1,2,3,4,5]), 5)
    check('reversed', length_of_lis([5,4,3,2,1]), 1)
    check('empty', length_of_lis([]), 0)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
