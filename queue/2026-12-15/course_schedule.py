# Day 46 — Course Schedule (Python).
# Can all courses be finished given prerequisites [a, b] (take b
# before a)? Kahn's algorithm: count how many prerequisites each
# course still has, start with the courses that have none, and
# repeatedly take one, dropping it from its dependants' counts.
# If every course is taken, there is no cycle; if some remain,
# a cycle blocks them.
# Self-test (no network): python3 course_schedule.py

from collections import deque


def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    in_degree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    queue = deque(course for course in range(num_courses)
                  if in_degree[course] == 0)
    taken = 0
    while queue:
        course = queue.popleft()
        taken += 1
        for nxt in graph[course]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    # 1. One prerequisite, no cycle.
    check('simple', can_finish(2, [[1, 0]]), True)
    # 2. Two courses depend on each other.
    check('two-cycle', can_finish(2, [[1, 0], [0, 1]]), False)
    # 3. Diamond of prerequisites.
    check('diamond', can_finish(
        4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True)
    # 4. One course, no prerequisites.
    check('single', can_finish(1, []), True)
    # 5. Three-cycle.
    check('three-cycle', can_finish(
        3, [[0, 1], [1, 2], [2, 0]]), False)
    # 6. Chain with an unrelated course.
    check('chain', can_finish(
        5, [[1, 0], [2, 1], [3, 2]]), True)

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
