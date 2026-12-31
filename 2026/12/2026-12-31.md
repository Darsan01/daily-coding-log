# Day 62 — 2026-12-31

## Topic: K Closest Points to Origin (Python)

**Problem:** Given points on a plane and a number k, return the k points closest to the origin (0, 0). `[[1,3],[-2,2]]` with k=1 gives `[[-2,2]]`.

## What I learned

- Compare squared distances (x*x + y*y) and skip the square root — ordering is the same and the maths stays in integers.
- A max-heap of size k keeps the k best points seen so far, with the worst of them on top ready to be evicted.
- Python heaps are min-heaps, so store the negative distance to flip the order.
- Only a point closer than the current worst earns a place; everything else is discarded in O(1) comparison.
- Cost is O(n log k) time and O(k) space — much better than sorting everything when k is small, like Day 32 Kth Largest but keeping the whole shortlist.

## Code

See [`k_closest_points.py`](k_closest_points.py) in this folder.

```python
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
```

## Example

`[[1,3],[-2,2]]`, k=1 -> `[[-2,2]]`. `[[3,3],[5,-1],[-2,4]]`, k=2 -> `[[-2,4],[3,3]]` (sorted for display).

## Next

Day 63 topic to be chosen — the next batch after this refill.
