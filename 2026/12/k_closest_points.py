# Day 62 — K Closest Points to Origin (Python).
# Self-test (no network): python3 k_closest_points.py


def k_closest(points, k):
    import heapq
    heap = []
    for x, y in points:
        distance = x * x + y * y
        if len(heap) < k:
            heapq.heappush(heap, (-distance, x, y))
        elif distance < -heap[0][0]:
            heapq.heapreplace(heap, (-distance, x, y))
    return sorted([x, y] for _, x, y in heap)


def main():
    failures = 0

    def check(name, actual, expected):
        nonlocal failures
        ok = actual == expected
        if not ok:
            failures += 1
        print(f"{'pass' if ok else 'FAIL'}: {name} = {actual!r} (expected {expected!r})")

    check('example', k_closest([[1,3],[-2,2]], 1), [[-2,2]])
    check('k of two', k_closest([[3,3],[5,-1],[-2,4]], 2), [[-2,4],[3,3]])
    check('all points', k_closest([[1,0],[0,1]], 2), [[0,1],[1,0]])
    check('origin itself', k_closest([[0,0],[2,2]], 1), [[0,0]])
    check('negatives', k_closest([[-1,-1],[3,4]], 1), [[-1,-1]])
    check('tie kept', k_closest([[1,1],[-1,-1],[5,5]], 2), [[-1,-1],[1,1]])

    total = 6
    print(f"{total - failures}/{total} tests passed" if failures == 0
          else f"{failures} test(s) failed")
    raise SystemExit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
