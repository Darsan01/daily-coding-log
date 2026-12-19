# Day 51 — Roman to Integer (Python).
# Convert a Roman numeral to an integer: add each symbol's value,
# except a smaller symbol before a larger one, which subtracts
# (IV = 4, IX = 9, XL = 40).
# Self-test (no network): python3 roman_to_integer.py


VALUES = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


def roman_to_int(s):
    total = 0
    previous = 0
    for char in reversed(s):
        value = VALUES[char]
        if value < previous:
            total -= value
        else:
            total += value
        previous = value
    return total


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example: III = 3.
    check('III', roman_to_int('III'), 3)
    # 2. Subtraction pair: IV = 4.
    check('IV', roman_to_int('IV'), 4)
    # 3. Textbook example: LVIII = 58.
    check('LVIII', roman_to_int('LVIII'), 58)
    # 4. Textbook example: MCMXCIV = 1994.
    check('MCMXCIV', roman_to_int('MCMXCIV'), 1994)
    # 5. Single symbol.
    check('M', roman_to_int('M'), 1000)
    # 6. Mixed pairs: XLII = 42.
    check('XLII', roman_to_int('XLII'), 42)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
