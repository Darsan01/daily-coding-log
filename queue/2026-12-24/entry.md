# Day 55 — 2026-12-24

## Topic: Majority Element (Python)

**Problem:** Find the element that appears more than n/2 times in a list — `[2, 2, 1, 1, 1, 2, 2]` gives 2. A majority is guaranteed to exist.

## What I learned

- Boyer-Moore voting keeps one candidate and a counter: seeing the candidate adds one, seeing anything else subtracts one, and a counter of zero means adopting the current value as the new candidate.
- The intuition is cancellation — pair every majority vote with a different value and both disappear, but a true majority has more votes than everything else combined, so it can never be fully cancelled.
- That is why the survivor at the end must be the majority, even though the counter along the way is not its real frequency.
- A hash map count (like Day 2's Valid Anagram counts) also solves it, but needs O(n) space; voting needs only two variables.
- Cost is O(n) time and O(1) space. The guarantee matters: without a promised majority, a second counting pass would be needed to verify the survivor.

## Code

See [`majority_element.py`](majority_element.py) in this folder.

```python
def majority_element(nums):
    candidate = None
    count = 0
    for value in nums:
        if count == 0:
            candidate = value
        count += 1 if value == candidate else -1
    return candidate
```

## Example

`[3, 2, 3]` → 3. `[2, 2, 1, 1, 1, 2, 2]` → 2. `[1]` → 1.

## Next

Day 56 topic to be chosen — the next batch after this refill.
