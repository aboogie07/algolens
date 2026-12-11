"""
name: Bubble Sort
category: sorting
time: O(n^2)
space: O(1)
difficulty: beginner
tags: [comparison-sort, in-place, stable]
description: >
  Repeatedly steps through the list, compares adjacent elements, and swaps
  them if they are in the wrong order. Passes repeat until no swaps occur.
"""


def run(arr):
    """Yield a trace of bubble sort's execution.

    Each yielded dict has:
      step: "compare" | "swap" | "done"
      indices: the index pair involved (absent for "done")
      array: a snapshot of the array at this point
    """
    arr = list(arr)
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            yield {"step": "compare", "indices": [j, j + 1], "array": arr[:]}
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                yield {"step": "swap", "indices": [j, j + 1], "array": arr[:]}
        if not swapped:
            break
    yield {"step": "done", "array": arr[:]}
