from algolens.algorithms.dp import knapsack


def final(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_classic_example():
    # items: weight 2/3/4/5  value 3/4/5/6   capacity 5
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    result = final(knapsack.run(weights, values, 5))
    assert result["step"] == "done"
    assert result["max_value"] == 7  # items 0 and 1 (2+3=5 weight, 3+4=7 value)
