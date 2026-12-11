from algolens.algorithms.graphs import a_star


def final(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_reaches_goal():
    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"C": 1, "D": 3},
        "C": {"D": 1},
        "D": {},
    }
    result = final(a_star.run(graph, start="A", goal="D"))
    assert result["step"] == "done"
    assert result["path"][0] == "A"
    assert result["path"][-1] == "D"
    assert result["cost"] is not None
