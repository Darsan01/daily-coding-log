# Day 40 — Longest Palindromic Substring (Python).
# Expand around every possible centre (odd and even): a palindrome
# grows outwards from its middle, so the longest one is found by
# trying each centre and keeping the widest expansion.
# Self-test (no network): python3 longest_palindrome.py


def longest_palindrome(s):
    if len(s) < 2:
        return s
    best = s[0]

    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    for i in range(len(s)):
        for candidate in (expand(i, i), expand(i, i + 1)):
            if len(candidate) > len(best):
                best = candidate
    return best


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Odd-length palindrome.
    check('"babad"', longest_palindrome("babad"), "bab")
    # 2. Even-length palindrome.
    check('"cbbd"', longest_palindrome("cbbd"), "bb")
    # 3. Single character.
    check('"a"', longest_palindrome("a"), "a")
    # 4. No palindrome longer than one character.
    check('"ac"', longest_palindrome("ac"), "a")
    # 5. Whole string is a palindrome.
    check('"racecar"', longest_palindrome("racecar"), "racecar")
    # 6. Palindrome at the start.
    check('"sbbd"', longest_palindrome("sbbd"), "bb")

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
