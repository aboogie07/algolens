import random

from algolens.algorithms.sorting import insertion_sort


def final_array(trace):
    last = None
    for step in trace:
        last = step
    return last["array"]


def test_sorts_correctly():
    arr = [5, 3, 8, 1, 9, 2]
    assert final_array(insertion_sort.run(arr)) == sorted(arr)


def test_empty_and_single():
    assert final_array(insertion_sort.run([])) == []
    assert final_array(insertion_sort.run([7])) == [7]


def test_randomized():
    for _ in range(15):
        arr = [random.randint(-30, 30) for _ in range(random.randint(0, 12))]
        assert final_array(insertion_sort.run(arr)) == sorted(arr)
