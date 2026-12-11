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
      step: "split" | "merge" | "done"
      range: the [low, high] segment being processed
      array: a snapshot of the full array at this point
    """
    arr = list(arr)

    def _merge_sort(low, high):
        if high - low <= 1:
            return
        mid = (low + high) // 2
        yield {"step": "split", "range": [low, high], "mid": mid, "array": arr[:]}
        yield from _merge_sort(low, mid)
        yield from _merge_sort(mid, high)

        # Merge
        left = arr[low:mid]
        right = arr[mid:high]
        i = j = 0
        k = low
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
            yield {"step": "merge", "range": [low, high], "array": arr[:]}
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
            yield {"step": "merge", "range": [low, high], "array": arr[:]}
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
            yield {"step": "merge", "range": [low, high], "array": arr[:]}

    if len(arr) > 1:
        yield from _merge_sort(0, len(arr))
    yield {"step": "done", "array": arr[:]}
