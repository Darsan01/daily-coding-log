# Day 47 — Jump Game (Python).
# Decide whether the last index is reachable when each element says
# how far you may jump forward from there: track the furthest index
# reachable so far, and fail as soon as the current index is beyond it.
# Self-test (no network): python3 jump_game.py


def can_jump(nums):
    furthest = 0
    for i, jump in enumerate(nums):
        if i > furthest:
            return False
        furthest = max(furthest, i + jump)
        if furthest >= len(nums) - 1:
            return True
    return True


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example: [2, 3, 1, 1, 4] can reach the end.
    check('example', can_jump([2, 3, 1, 1, 4]), True)
    # 2. Textbook failure: [3, 2, 1, 0, 4] is stuck at index 3.
    check('stuck', can_jump([3, 2, 1, 0, 4]), False)
    # 3. Single element: already at the last index.
    check('single', can_jump([0]), True)
    # 4. One big jump from the start.
    check('big jump', can_jump([5, 0, 0, 0]), True)
    # 5. Zero at the start with more to go.
    check('zero start', can_jump([0, 1]), False)
    # 6. Reachable only via a later jump: [1, 1, 2, 0, 1].
    check('late jump', can_jump([1, 1, 2, 0, 1]), True)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
