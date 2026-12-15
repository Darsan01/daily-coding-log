# Day 48 — Add Two Numbers (Python).
# Add two non-negative integers stored as linked lists in reverse
# digit order, walking both lists together and carrying the tens.
# Self-test (no network): python3 add_two_numbers.py


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def add_two_numbers(l1, l2):
    dummy = ListNode(0)
    current = dummy
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry = total // 10
        current.next = ListNode(total % 10)
        current = current.next
    return dummy.next


def build(values):
    dummy = ListNode(0)
    current = dummy
    for value in values:
        current.next = ListNode(value)
        current = current.next
    return dummy.next


def to_list(node):
    values = []
    while node:
        values.append(node.val)
        node = node.next
    return values


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example: 342 + 465 = 807.
    check('342+465', to_list(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))), [7, 0, 8])
    # 2. Zero + zero.
    check('0+0', to_list(add_two_numbers(build([0]), build([0]))), [0])
    # 3. Carry ripples the whole way: 999 + 1 = 1000.
    check('999+1', to_list(add_two_numbers(build([9, 9, 9]), build([1]))), [0, 0, 0, 1])
    # 4. Different lengths: 81 + 7 = 88.
    check('81+7', to_list(add_two_numbers(build([1, 8]), build([7]))), [8, 8])
    # 5. No carry at all: 123 + 456 = 579.
    check('123+456', to_list(add_two_numbers(build([3, 2, 1]), build([6, 5, 4]))), [9, 7, 5])
    # 6. Final carry creates a new digit: 5 + 5 = 10.
    check('5+5', to_list(add_two_numbers(build([5]), build([5]))), [0, 1])

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
