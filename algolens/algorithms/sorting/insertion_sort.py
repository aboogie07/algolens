"""
name: Insertion Sort
category: sorting
time: O(n^2)
space: O(1)
difficulty: beginner
tags: [comparison-sort, in-place, stable]
description: >
  Builds a sorted prefix one element at a time by inserting each new element
  into its correct position among the already-sorted elements to its left.
"""


def run(arr):
    """Yield a trace of insertion sort's execution.

    Each yielded dict has:
      step: "compare" | "shift" | "insert" | "done"
      indices: relevant indices
      array: a snapshot of the array at this point
    """
    arr = list(arr)
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        yield {"step": "compare", "indices": [j, i], "array": arr[:], "key": key}
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            yield {"step": "shift", "indices": [j, j + 1], "array": arr[:], "key": key}
            j -= 1
            if j >= 0:
                yield {"step": "compare", "indices": [j, i], "array": arr[:], "key": key}
        arr[j + 1] = key
        yield {"step": "insert", "indices": [j + 1], "array": arr[:], "key": key}
    yield {"step": "done", "array": arr[:]}
