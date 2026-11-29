# Day 42 — Binary Tree Level Order Traversal (Python).
# Breadth-first traversal with a queue: process one level at a time,
# appending each node's children, so the result groups nodes by depth.
# Self-test (no network): python3 level_order.py
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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


def build(values):
    """Build a tree from a level-order list (None = missing child)."""
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual} (expected {expected})")

    # 1. Textbook example.
    check("example [3,9,20,None,None,15,7]",
          level_order(build([3, 9, 20, None, None, 15, 7])), [[3], [9, 20], [15, 7]])
    # 2. Empty tree.
    check("empty []", level_order(build([])), [])
    # 3. Single node.
    check("single [1]", level_order(build([1])), [[1]])
    # 4. Full tree.
    check("full [1,2,3,4,5]", level_order(build([1, 2, 3, 4, 5])),
          [[1], [2, 3], [4, 5]])
    # 5. Right-leaning chain.
    check("chain [1,None,2,None,3]", level_order(build([1, None, 2, None, 3])),
          [[1], [2], [3]])
    # 6. Left-leaning chain.
    check("left [1,2,None,3]", level_order(build([1, 2, None, 3])),
          [[1], [2], [3]])

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
