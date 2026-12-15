# Day 46 — 2026-12-15

## Topic: Course Schedule (Python)

**Problem:** Given `numCourses` and prerequisites `[a, b]` meaning take `b` before `a`, decide whether all courses can be finished — `2, [[1, 0]]` → `True`, but `2, [[1, 0], [0, 1]]` → `False` because the two courses block each other.

## What I learned

- Prerequisites form a directed graph, and the question is really whether that graph has a cycle: a cycle means no course in it can ever be taken first, so the schedule is impossible.
- Kahn's algorithm answers it without searching for the cycle directly: count each course's remaining prerequisites, start with the zero-count courses, and take them one by one, dropping the count of everything that depended on them.
- A course only joins the queue when its count hits exactly zero, so it is never taken before all of its prerequisites — the queue order itself is a valid schedule when one exists.
- The final check is just a count: if the number taken equals `numCourses`, every course was reachable; if some remain, they are stuck behind a cycle, as in the two-course and three-course test cases.
- Cost is O(V + E) time and space, one pass over the courses and one over the prerequisites — the same graph walk as Day 34's Number of Islands, except here the edges are directed prerequisites rather than neighbouring grid cells.
- This is a different use of a queue from Day 42's level-order traversal: there the queue ordered a tree by depth, here it orders courses by readiness.

## Code

See [`course_schedule.py`](course_schedule.py) in this folder.

```python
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
```

## Example

`2, [[1, 0]]` → `True`. `2, [[1, 0], [0, 1]]` → `False`. `4, [[1, 0], [2, 0], [3, 1], [3, 2]]` → `True`.

## Next

Day 47 topic to be chosen — the next batch after this refill.
