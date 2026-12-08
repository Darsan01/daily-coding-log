# Day 43 — Binary Tree Inorder Traversal (Python).
# Walk a binary tree left, node, right, iteratively with an explicit
# stack: push left children until there is nothing left, visit the
# top of the stack, then move to its right subtree and repeat.
# Self-test (no network): python3 inorder_traversal.py


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. Balanced tree: 1 with left 2 (children 4, 5) and right 3.
    check('balanced', inorder_traversal(
        TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))),
        [4, 2, 5, 1, 3])
    # 2. Empty tree.
    check('empty', inorder_traversal(None), [])
    # 3. Single node.
    check('single', inorder_traversal(TreeNode(1)), [1])
    # 4. Right chain 1 -> 2 -> 3.
    check('right chain', inorder_traversal(
        TreeNode(1, None, TreeNode(2, None, TreeNode(3)))), [1, 2, 3])
    # 5. Left chain 3 -> 2 -> 1.
    check('left chain', inorder_traversal(
        TreeNode(3, TreeNode(2, TreeNode(1)))), [1, 2, 3])
    # 6. Textbook example [1, null, 2, 3].
    check('textbook', inorder_traversal(
        TreeNode(1, None, TreeNode(2, TreeNode(3)))), [1, 3, 2])

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
