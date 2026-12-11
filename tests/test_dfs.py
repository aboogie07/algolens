from algolens.algorithms.graphs import dfs


def final(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_basic_traversal():
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    result = final(dfs.run(graph, start="A"))
    assert result["step"] == "done"
    assert set(result["visited"]) == {"A", "B", "C", "D"}
    assert result["visited"][0] == "A"


def test_empty_graph():
    result = final(dfs.run({}))
    assert result["visited"] == []
