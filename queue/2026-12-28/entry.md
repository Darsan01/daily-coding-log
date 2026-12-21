# Day 59 — 2026-12-28

## Topic: Implement Queue using Stacks (Python)

**Problem:** Build a first-in-first-out queue using only two last-in-first-out stacks, with push, pop, peek and empty.

## What I learned

- One stack receives pushes; the other serves pops. When the out-stack is empty, everything is poured from the in-stack into it, which reverses the order so the oldest element lands on top.
- Pouring only when the out-stack is empty is the key detail — each element moves stacks at most once, so pop and peek are amortised O(1) even though a single pour costs O(n).
- Peek uses the same pour-then-look step as pop, just without removing the top, so both share one helper.
- Empty means both stacks are empty: elements can be sitting in either one, so checking only one stack would give wrong answers.
- It is the mirror of Day 36's Min Stack — there one stack was augmented to answer a queue-like question, here two stacks combine to reverse each other's order.

## Code

See [`queue_using_stacks.py`](queue_using_stacks.py) in this folder.

```python
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, value):
        self.in_stack.append(value)

    def _pour(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

    def pop(self):
        self._pour()
        return self.out_stack.pop()

    def peek(self):
        self._pour()
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack
```

## Example

Push 1, push 2, peek → 1, pop → 1, empty → False, pop → 2, empty → True.

## Next

Day 60 topic to be chosen — the next batch after this refill.
