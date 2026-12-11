# Day 42 — 2026-12-11

## Topic: Binary Tree Level Order Traversal (Python)

**Problem:** Return a binary tree's values grouped by depth, level by level — `[3, 9, 20, null, null, 15, 7]` → `[[3], [9, 20], [15, 7]]`.

## What I learned

- Breadth-first traversal needs a queue, not a stack: a queue hands nodes back in the order they were found, so all of one level is processed before any of the next, which is the opposite of the depth-first shape in Day 24's Invert Binary Tree.
- The level boundary is just the queue's length at the start of each round — snapshotting `len(queue)` before the inner loop means the children appended during that round belong to the next level, not this one.
- A missing child is skipped with a `None` check before it is enqueued, so `None` never enters the queue and can never be mistaken for a real node.
- An empty tree is a special case worth handling first: returning `[]` up front keeps the main loop simple, since it can then assume a real root is always in the queue.
- Cost is O(n) time and O(n) space — every node is visited once, and the queue at its widest holds a whole level, the same "one level at a time" grouping that Day 26's Maximum Depth measured by counting levels.

## Code

See [`level_order.py`](level_order.py) in this folder.

```python
from collections import deque

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)
    return result
```

## Example

`[3, 9, 20, null, null, 15, 7]` → `[[3], [9, 20], [15, 7]]`. `[1, 2, 3, 4, 5]` → `[[1], [2, 3], [4, 5]]`. Empty tree → `[]`.

## Next

Day 43 topic to be chosen — the next batch after this refill.
