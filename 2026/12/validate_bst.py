# Day 58 — Validate Binary Search Tree (Python).
# Self-test (no network): python3 validate_bst.py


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


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('valid [2,1,3]', is_valid_bst(TreeNode(2, TreeNode(1), TreeNode(3))), True)
    check('invalid deep node', is_valid_bst(TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))), False)
    check('single node', is_valid_bst(TreeNode(1)), True)
    check('empty tree', is_valid_bst(None), True)
    check('duplicate on right', is_valid_bst(TreeNode(2, None, TreeNode(2))), False)
    check('valid deeper tree', is_valid_bst(TreeNode(10, TreeNode(5, TreeNode(3), TreeNode(7)), TreeNode(15))), True)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
