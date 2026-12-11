"""
name: Binary Search
category: searching
time: O(log n)
space: O(1)
difficulty: beginner
tags: [divide-and-conquer, sorted-input]
description: >
  Repeatedly halves a sorted array's search range by comparing the target
  to the midpoint value.
"""


def run(arr, target=None):
    """Yield a trace of binary search's execution.

    arr must be sorted ascending. If target is None, the middle value of
    arr is used so the demo always succeeds.

    Each yielded dict has:
      step: "narrow" | "found" | "not_found"
      range: the [low, high] bounds currently in play
      mid: the index checked this step (absent for "not_found")
      array: the (unmodified) array, for display purposes
    """
    arr = list(arr)
    if target is None:
        target = arr[len(arr) // 2] if arr else None

    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        yield {"step": "narrow", "range": [low, high], "mid": mid, "array": arr[:]}
        if arr[mid] == target:
            yield {"step": "found", "range": [low, high], "mid": mid, "array": arr[:]}
            return
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    yield {"step": "not_found", "range": [low, high], "array": arr[:]}
