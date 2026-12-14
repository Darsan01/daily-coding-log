# Day 45 — 2026-12-14

## Topic: Merge K Sorted Lists (Python)

**Problem:** Merge k sorted linked lists into one sorted list — `[[1, 4, 5], [1, 3, 4], [2, 6]]` → `[1, 1, 2, 3, 4, 4, 5, 6]`.

## What I learned

- A min-heap holding one head per list is enough: the smallest unmerged node overall is always one of those heads, so popping it and pushing that list's next node keeps the invariant true after every step.
- The heap entries are `(value, list index, node)` — the index is a tie-breaker so the heap never tries to compare two nodes when their values are equal, which would fail because nodes have no ordering.
- The merged list is built by relinking the original nodes, not by copying values, so no new list nodes are created except the dummy head that makes the first attach step uniform.
- Empty lists and an empty input are handled by the same code: nothing is pushed for an empty list, and an empty heap means the dummy's `next` is `None`, which is the correct empty result.
- Cost is O(N log k) time for N total nodes across k lists, and O(k) extra space for the heap — the same heap idea as Day 32's Kth Largest, which also kept only k candidates in the heap.
- This generalises Day 14's Merge Two Sorted Lists, which only had to compare two heads at a time; with k lists the heap does that comparison for all of them at once.

## Code

See [`merge_k_lists.py`](merge_k_lists.py) in this folder.

```python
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
```

## Example

`[[1, 4, 5], [1, 3, 4], [2, 6]]` → `[1, 1, 2, 3, 4, 4, 5, 6]`. `[[5, 10], [1, 2, 3]]` → `[1, 2, 3, 5, 10]`.

## Next

Day 46 topic to be chosen — the next batch after this refill.
