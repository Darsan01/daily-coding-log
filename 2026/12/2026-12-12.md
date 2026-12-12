# Day 43 — 2026-12-12

## Topic: Binary Tree Inorder Traversal (Python)

**Problem:** Return the values of a binary tree in inorder — left subtree, then the node, then the right subtree — so `[1, null, 2, 3]` (1 with a right child 2, which has a left child 3) gives `[1, 3, 2]`.

## What I learned

- Inorder is defined by the visit order, not by the shape: every node's left subtree is fully visited before the node itself, and the right subtree only after it, which is why an inorder walk of a binary search tree comes out sorted.
- The iterative version keeps the same order with an explicit stack instead of recursion: go as far left as possible, pushing each node, then pop, visit, and step right — the stack is just the call stack made visible.
- The outer loop runs while there is a current node or anything on the stack, because after visiting a node its right subtree still has to be walked, and the stack is what remembers where to come back to.
- A left chain visits in reverse insertion order and a right chain in insertion order, which is a good sanity check: `[1, 2, 3]` comes out for both, just reached by different paths.
- Cost is O(n) time and O(h) space, where h is the tree height — the same shape as Day 26's Maximum Depth, which also walked the tree, except here the work is the visit order itself.
- This is a different walk from Day 42's level-order traversal, which visits by depth using a queue; inorder uses a stack and visits by position in the tree.

## Code

See [`inorder_traversal.py`](inorder_traversal.py) in this folder.

```python
def inorder_traversal(root):
    result = []
    stack = []
    current = root
    while stack or current:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.val)
        current = current.right
    return result
```

## Example

`[1, null, 2, 3]` → `[1, 3, 2]`. Balanced tree `1, 2, 3, 4, 5` → `[4, 2, 5, 1, 3]`. Empty tree → `[]`.

## Next

Day 44 topic to be chosen — the next batch after this refill.
