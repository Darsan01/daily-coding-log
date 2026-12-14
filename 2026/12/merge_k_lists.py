# Day 45 — Merge K Sorted Lists (Python).
# Push the head of every list into a min-heap, repeatedly pop the
# smallest node, attach it to the answer, and push that list's next
# node. The heap always holds the smallest unmerged node of each
# list, so the output comes out sorted. A counter breaks ties so
# the heap never has to compare two nodes directly.
# Self-test (no network): python3 merge_k_lists.py

import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    head = None
    tail = None
    for value in values:
        node = ListNode(value)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def to_list(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def merge_k_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Textbook example.
    check('textbook', to_list(merge_k_lists(
        [build([1, 4, 5]), build([1, 3, 4]), build([2, 6])])),
        [1, 1, 2, 3, 4, 4, 5, 6])
    # 2. No lists at all.
    check('no lists', to_list(merge_k_lists([])), [])
    # 3. One empty list.
    check('one empty list', to_list(merge_k_lists([build([])])), [])
    # 4. Two single-node lists.
    check('two singles', to_list(merge_k_lists(
        [build([1]), build([0])])), [0, 1])
    # 5. Uneven lengths.
    check('uneven', to_list(merge_k_lists(
        [build([5, 10]), build([1, 2, 3])])), [1, 2, 3, 5, 10])
    # 6. Negative values.
    check('negatives', to_list(merge_k_lists(
        [build([-1, 0]), build([-2])])), [-2, -1, 0])

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
