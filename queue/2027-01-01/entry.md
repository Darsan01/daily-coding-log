# Day 63 — 2027-01-01

## Topic: Lowest Common Ancestor of a Binary Tree (Python)

**Problem:** Given a binary tree and two nodes in it, find their lowest common ancestor — the deepest node that has both in its subtree (a node counts as its own descendant).

## What I learned

- The recursion answers one question per node: does this subtree contain p, q, or the meeting point itself?
- If a node is p or q, return it straight away — it is a candidate ancestor, and anything deeper cannot contain the other node above it.
- Search both sides. If both return a node, this node is where the two paths meet, so it is the answer.
- If only one side returns a node, pass it up unchanged — the meeting point is either below or not in this branch at all.
- Cost is O(n) time and O(height) stack space, the same divide-and-conquer shape as Day 26 Maximum Depth.

## Code

See [`lowest_common_ancestor.py`](lowest_common_ancestor.py) in this folder.

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left is not None and right is not None:
        return root
    return left if left is not None else right
```

## Example

Tree `3(5(6,2(7,4)),1(0,8))`: LCA of 5 and 1 is `3`; LCA of 5 and 4 is `5`.

## Next

Day 64 topic to be chosen — the next batch after this refill.
