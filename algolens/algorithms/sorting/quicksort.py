"""
name: Quicksort
category: sorting
time: O(n log n) average, O(n^2) worst
space: O(log n)
difficulty: intermediate
tags: [comparison-sort, divide-and-conquer, in-place]
description: >
  Picks a pivot, partitions the array so elements smaller than the pivot
  come before it and larger ones after, then recursively sorts the two sides.
"""


def run(arr):
    """Yield a trace of quicksort's execution.

    Each yielded dict has:
      step: "pivot" | "compare" | "swap" | "partition" | "done"
      indices / pivot_index: relevant positions
      array: a snapshot of the array at this point
    """
    arr = list(arr)

    def _quicksort(low, high):
        if low >= high:
            return
        # Choose last element as pivot
        pivot = arr[high]
        yield {"step": "pivot", "indices": [high], "pivot_index": high, "array": arr[:]}

        i = low
        for j in range(low, high):
            yield {"step": "compare", "indices": [j, high], "pivot_index": high, "array": arr[:]}
            if arr[j] < pivot:
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    yield {"step": "swap", "indices": [i, j], "pivot_index": high, "array": arr[:]}
                i += 1
        arr[i], arr[high] = arr[high], arr[i]
        yield {"step": "partition", "indices": [i], "pivot_index": i, "array": arr[:]}

        yield from _quicksort(low, i - 1)
        yield from _quicksort(i + 1, high)

    if len(arr) > 1:
        yield from _quicksort(0, len(arr) - 1)
    yield {"step": "done", "array": arr[:]}
