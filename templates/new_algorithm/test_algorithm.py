"""Template test file — rename and fill in for your algorithm."""

import random

from algolens.algorithms.<category> import <your_algorithm>


def final_state(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_basic_correctness():
    # TODO: replace with a real input and expected output
    result = final_state(<your_algorithm>.run([3, 1, 2]))
    assert result["array"] == [1, 2, 3]


def test_empty_or_trivial():
    # TODO
    pass


def test_randomized():
    # TODO
    pass
