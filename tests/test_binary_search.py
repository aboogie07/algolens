from algolens.algorithms.searching import binary_search


def steps(trace):
    return list(trace)


def test_finds_existing():
    arr = [1, 3, 5, 7, 9, 11]
    result = steps(binary_search.run(arr, target=7))
    assert any(s["step"] == "found" for s in result)
    found = next(s for s in result if s["step"] == "found")
    assert arr[found["mid"]] == 7


def test_not_found():
    arr = [1, 3, 5, 7, 9]
    result = steps(binary_search.run(arr, target=4))
    assert result[-1]["step"] == "not_found"


def test_complexity_bound():
    """Binary search should never take more than ~log2(n) + 2 probes."""
    import math
    arr = list(range(0, 1024, 2))  # 512 elements
    result = steps(binary_search.run(arr, target=500))
    probes = sum(1 for s in result if s["step"] == "narrow")
    assert probes <= math.log2(len(arr)) + 2
