# Day 64 — Decode Ways (Python).
# Self-test (no network): python3 decode_ways.py


def num_decodings(s):
    prev2, prev1 = 1, 1  # ways for empty prefix, then first digit handled in loop
    if s[0] == '0':
        return 0
    for i in range(1, len(s)):
        current = 0
        if s[i] != '0':
            current += prev1
        if 10 <= int(s[i-1:i+1]) <= 26:
            current += prev2
        prev2, prev1 = prev1, current
    return prev1


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('two ways', num_decodings('12'), 2)
    check('three ways', num_decodings('226'), 3)
    check('leading zero', num_decodings('06'), 0)
    check('ten', num_decodings('10'), 1)
    check('single', num_decodings('7'), 1)
    check('zero inside', num_decodings('2101'), 1)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
