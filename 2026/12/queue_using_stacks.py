# Day 59 — Implement Queue using Stacks (Python).
# Self-test (no network): python3 queue_using_stacks.py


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


def _demo():
    q = MyQueue()
    q.push(1)
    q.push(2)
    return [q.peek(), q.pop(), q.empty(), q.pop(), q.empty()]


def _interleaved():
    q = MyQueue()
    q.push(1)
    q.push(2)
    first = q.pop()
    q.push(3)
    return [first, q.pop(), q.pop(), q.empty()]


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('peek/pop/empty sequence', _demo(), [1, 1, False, 2, True])
    check('interleaved push after pop', _interleaved(), [1, 2, 3, True])
    check('empty at start', MyQueue().empty(), True)
    check('single element peek', (lambda q: (q.push(7), q.peek())[1])(MyQueue()), 7)
    check('order preserved', (lambda q: (q.push(1), q.push(2), q.push(3), [q.pop(), q.pop(), q.pop()])[3])(MyQueue()), [1, 2, 3])
    check('not empty after push', (lambda q: (q.push(9), q.empty())[1])(MyQueue()), False)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
