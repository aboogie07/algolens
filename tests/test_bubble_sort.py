import random

from algolens.algorithms.sorting import bubble_sort


def final_array(trace):
    last = None
    for step in trace:
        last = step
    return last["array"]


def test_sorts_correctly():
    arr = [5, 3, 8, 1, 9, 2]
    result = final_array(bubble_sort.run(arr))
    assert result == sorted(arr)


def test_empty_and_single():
    assert final_array(bubble_sort.run([])) == []
    assert final_array(bubble_sort.run([7])) == [7]


def test_already_sorted_short_circuits():
    arr = [1, 2, 3, 4, 5]
    steps = list(bubble_sort.run(arr))
    swap_steps = [s for s in steps if s["step"] == "swap"]
    assert swap_steps == []


def test_randomized():
    for _ in range(20):
        arr = [random.randint(-50, 50) for _ in range(random.randint(0, 15))]
        assert final_array(bubble_sort.run(arr)) == sorted(arr)


def test_trace_never_loses_or_duplicates_elements():
    arr = [4, 4, 2, 2, 9, 1]
    for step in bubble_sort.run(arr):
        assert sorted(step["array"]) == sorted(arr)
