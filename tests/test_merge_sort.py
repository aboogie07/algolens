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
    assert final_array(merge_sort.run([42])) == [42]


def test_randomized():
    for _ in range(15):
        arr = [random.randint(-40, 40) for _ in range(random.randint(0, 12))]
        assert final_array(merge_sort.run(arr)) == sorted(arr)
