# Day 63 — Lowest Common Ancestor of a Binary Tree (Python).
# Self-test (no network): python3 lowest_common_ancestor.py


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


n7, n4, n6, n0, n8 = TreeNode(7), TreeNode(4), TreeNode(6), TreeNode(0), TreeNode(8)
n2 = TreeNode(2, n7, n4)
n5 = TreeNode(5, n6, n2)
n1 = TreeNode(1, n0, n8)
root = TreeNode(3, n5, n1)


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('split at root', lowest_common_ancestor(root, n5, n1).val, 3)
    check('ancestor itself', lowest_common_ancestor(root, n5, n4).val, 5)
    check('deep pair', lowest_common_ancestor(root, n7, n4).val, 2)
    check('right side', lowest_common_ancestor(root, n0, n8).val, 1)
    check('same node', lowest_common_ancestor(root, n6, n6).val, 6)
    check('leaf and root', lowest_common_ancestor(root, n6, root).val, 3)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
