# Day 48 — 2026-12-17

## Topic: Add Two Numbers (Python)

**Problem:** Add two non-negative integers stored as linked lists in reverse digit order — `[2, 4, 3]` (342) + `[5, 6, 4]` (465) = `[7, 0, 8]` (807).

## What I learned

- Reverse order is a gift: the least significant digit comes first, so the addition walks the lists in exactly the order a carry travels.
- The carry is just integer division by 10, and the digit kept is the remainder — the same two operations, every step, with no special case for the last digit.
- The loop condition has three parts (`l1 or l2 or carry`) because the lists can run out at different times and a final carry can still create a new most-significant digit, as in 999 + 1 = 1000.
- A dummy head node removes the "is this the first node?" branch: every result node is attached the same way, and the answer is `dummy.next`.
- The `total` starts from the carry, then adds each list's digit only if that list still has nodes — a missing digit contributes 0, which is why different-length lists need no padding.
- Cost is O(max(m, n)) time and O(max(m, n)) space for the result, and it reuses the small Node class shape from Day 6's Reverse Linked List.

## Code

See [`add_two_numbers.py`](add_two_numbers.py) in this folder.

```python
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
```

## Example

`[2, 4, 3]` + `[5, 6, 4]` → `[7, 0, 8]`. `[9, 9, 9]` + `[1]` → `[0, 0, 0, 1]`. `[0]` + `[0]` → `[0]`.

## Next

Day 49 topic to be chosen — the next batch after this refill.
