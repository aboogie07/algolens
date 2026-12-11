"""
name: Heap Sort
category: sorting
time: O(n log n)
space: O(1)
difficulty: intermediate
tags: [comparison-sort, in-place, heap]
description: >
  Builds a max-heap from the array, then repeatedly extracts the maximum
  element and places it at the end of the unsorted region.
"""


def run(arr):
    """Yield a trace of heap sort's execution.

    Each yielded dict has:
      step: "heapify" | "swap" | "extract" | "done"
      indices: relevant positions
      array: a snapshot of the array at this point
    """
    arr = list(arr)
    n = len(arr)

    def _sift_down(start, end):
        root = start
        while True:
            child = 2 * root + 1
            if child > end:
                break
            if child + 1 <= end and arr[child] < arr[child + 1]:
                child += 1
            yield {"step": "compare", "indices": [root, child], "array": arr[:]}
            if arr[root] < arr[child]:
                arr[root], arr[child] = arr[child], arr[root]
                yield {"step": "swap", "indices": [root, child], "array": arr[:]}
                root = child
            else:
                break

    # Build max-heap
    for start in range((n - 2) // 2, -1, -1):
        yield {"step": "heapify", "indices": [start], "array": arr[:]}
        yield from _sift_down(start, n - 1)

    # Extract elements one by one
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        yield {"step": "extract", "indices": [0, end], "array": arr[:]}
        yield from _sift_down(0, end - 1)

    yield {"step": "done", "array": arr[:]}
