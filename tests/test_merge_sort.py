import random

from algolens.algorithms.sorting import merge_sort


def final_array(trace):
    last = None
    for step in trace:
        last = step
    return last["array"]


def test_sorts_correctly():
    arr = [5, 3, 8, 1, 9, 2]
    assert final_array(merge_sort.run(arr)) == sorted(arr)


def test_empty_and_single():
    assert final_array(merge_sort.run([])) == []
    assert final_array(merge_sort.run([7])) == [7]


def test_randomized():
    for _ in range(20):
        arr = [random.randint(-50, 50) for _ in range(random.randint(0, 25))]
        assert final_array(merge_sort.run(arr)) == sorted(arr)


def test_trace_array_length_is_stable():
    arr = [4, 4, 2, 2, 9, 1]
    for step in merge_sort.run(arr):
        assert len(step["array"]) == len(arr)
