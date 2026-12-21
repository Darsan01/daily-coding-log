# Day 57 — Subsets (Python).
# Self-test (no network): python3 subsets.py


def subsets(nums):
    result = []

    def backtrack(index, path):
        if index == len(nums):
            result.append(path[:])
            return
        path.append(nums[index])
        backtrack(index + 1, path)
        path.pop()
        backtrack(index + 1, path)

    backtrack(0, [])
    return result


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('count for [1,2,3]', len(subsets([1, 2, 3])), 8)
    check('contains empty set', [] in subsets([1, 2, 3]), True)
    check('contains full set', [1, 2, 3] in subsets([1, 2, 3]), True)
    check('single element', sorted(subsets([0])), [[], [0]])
    check('empty input', subsets([]), [[]])
    check('count for four', len(subsets([1, 2, 3, 4])), 16)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
