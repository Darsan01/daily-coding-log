# Day 57 — 2026-12-26

## Topic: Subsets (Python)

**Problem:** Return every subset of a list of distinct numbers — `[1, 2, 3]` has 8 subsets, from `[]` to `[1, 2, 3]`.

## What I learned

- Each element is either in or out, so n elements give 2^n subsets — the count doubles with every new element, which the tests confirm for n = 3.
- Backtracking walks those choices: at each index, branch once including the element and once excluding it, recording a copy of the current path when every element has been decided.
- Appending `path[:]` rather than `path` itself matters — the same list keeps being mutated as the recursion unwinds, so storing a reference would corrupt every recorded subset.
- The include/exclude tree is the same shape as Day 37's Word Break recursion, except here every leaf is a valid answer instead of a yes/no check.
- Cost is O(n * 2^n) time (copying each subset) and O(n) recursion depth, which is unavoidable when the output itself has 2^n entries.

## Code

See [`subsets.py`](subsets.py) in this folder.

```python
def subsets(nums):
    result = []

    def backtrack(index, path):
        if index == len(nums):
            result.append(path[:])
            return
        path.append(nums[index])
        backtrack(index + 1, path)
        path.pop()
        backtrack(index + 1, path)

    backtrack(0, [])
    return result
```

## Example

`[1, 2, 3]` → 8 subsets including `[]` and `[1, 2, 3]`. `[0]` → `[[0], []]`.

## Next

Day 58 topic to be chosen — the next batch after this refill.
