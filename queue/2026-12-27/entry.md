# Day 58 — 2026-12-27

## Topic: Validate Binary Search Tree (Python)

**Problem:** Check whether a binary tree is a valid binary search tree: every value in a node's left subtree must be smaller, and every value in its right subtree larger.

## What I learned

- Checking only parent against children is not enough — a node deep in the left subtree could still be larger than the root, so each node must be tested against bounds inherited from all its ancestors.
- The recursion carries a (low, high) window: going left tightens the high bound to the current value, going right tightens the low bound, and a value outside its window fails the whole tree.
- Starting bounds of negative and positive infinity mean the root itself is unconstrained, which handles any root value cleanly.
- Strict inequalities matter: equal values on either side break the BST property as defined here, so the check is `low < value < high`, not `<=`.
- Cost is O(n) time and O(h) stack space for tree height h — the same recursive walk as Day 26's Maximum Depth, but carrying bounds down instead of returning a height up.

## Code

See [`validate_bst.py`](validate_bst.py) in this folder.

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root):
    def check(node, low, high):
        if node is None:
            return True
        if not low < node.val < high:
            return False
        return (check(node.left, low, node.val)
                and check(node.right, node.val, high))

    return check(root, float("-inf"), float("inf"))
```

## Example

`[2, 1, 3]` → True. `[5, 1, 4, null, null, 3, 6]` → False, because 3 sits in 5's right subtree but is smaller than 5.

## Next

Day 59 topic to be chosen — the next batch after this refill.
