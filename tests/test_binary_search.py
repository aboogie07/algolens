from algolens.algorithms.searching import binary_search


def run_result(arr, target):
    last = None
    for step in binary_search.run(arr, target=target):
        last = step
    return last


def test_finds_present_value():
    arr = [1, 3, 5, 7, 9, 11]
    result = run_result(arr, 7)
    assert result["step"] == "found"
    assert arr[result["mid"]] == 7


def test_reports_absent_value():
    arr = [1, 3, 5, 7, 9, 11]
    result = run_result(arr, 4)
    assert result["step"] == "not_found"


def test_empty_array():
    result = run_result([], 5)
    assert result["step"] == "not_found"


def test_step_count_is_logarithmic():
    arr = list(range(1024))
    steps = list(binary_search.run(arr, target=777))
    narrow_steps = [s for s in steps if s["step"] == "narrow"]
    # log2(1024) == 10, so a correct implementation should never need
    # more than ~11 probes even in the worst case.
    assert len(narrow_steps) <= 11
