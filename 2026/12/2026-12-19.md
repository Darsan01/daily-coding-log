# Day 50 — 2026-12-19

## Topic: Single Number (Python)

**Problem:** Every number in a list appears twice except one — `[4, 1, 2, 1, 2]` → `4`.

## What I learned

- XOR cancels pairs: `a ^ a = 0` and `a ^ 0 = a`, so XOR-ing the whole list leaves exactly the number that appears once.
- The order of the XORs does not matter — XOR is commutative and associative — so a single left-to-right pass is enough, with no sorting and no second scan.
- The trick only works because the duplicate appears exactly twice: if a value appeared three times, its XOR would not cancel out.
- The running value fits in one variable, so the extra space is O(1) — no hash map needed, unlike Day 2's Valid Anagram counting approach.
- The empty list has no answer, so it is the one edge case to guard — the problem guarantees a single number exists, but the code returns 0 for `[]` rather than crashing.
- Cost is O(n) time and O(1) extra space, and the same XOR-cancelling idea is the core of finding a missing number in a range.

## Code

See [`single_number.py`](single_number.py) in this folder.

```python
def single_number(nums):
    result = 0
    for num in nums:
        result ^= num
    return result
```

## Example

`[4, 1, 2, 1, 2]` → `4`. `[2, 2, 1]` → `1`. `[1]` → `1`.

## Next

Day 51 topic to be chosen — the next batch after this refill.
