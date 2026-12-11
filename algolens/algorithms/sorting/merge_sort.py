"""
name: Merge Sort
category: sorting
time: O(n log n)
space: O(n)
difficulty: intermediate
tags: [comparison-sort, divide-and-conquer, stable]
description: >
  Recursively splits the array into halves, sorts each half, then merges
  the two sorted halves back together.
"""


def run(arr):
    """Yield a trace of merge sort's execution.

    Each yielded dict has:
      step: "split" | "compare" | "place" | "done"
      range: the [start, end) slice being worked on (absent for "done")
      array: a snapshot of the full working array at this point
    """
    arr = list(arr)
    yield from _sort(arr, 0, len(arr))
    yield {"step": "done", "array": arr[:]}


def _sort(arr, start, end):
    if end - start <= 1:
        return
    mid = (start + end) // 2
    yield {"step": "split", "range": [start, end], "array": arr[:]}
    yield from _sort(arr, start, mid)
    yield from _sort(arr, mid, end)
    yield from _merge(arr, start, mid, end)


def _merge(arr, start, mid, end):
    left = arr[start:mid]
    right = arr[mid:end]
    i = j = 0
    k = start
    while i < len(left) and j < len(right):
        yield {"step": "compare", "range": [start, end], "array": arr[:]}
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        yield {"step": "place", "range": [start, end], "array": arr[:]}
        k += 1
    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1
        yield {"step": "place", "range": [start, end], "array": arr[:]}
    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1
        yield {"step": "place", "range": [start, end], "array": arr[:]}
