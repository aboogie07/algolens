from algolens.algorithms.graphs import dijkstra


def final(trace):
    last = None
    for step in trace:
        last = step
    return last


def test_simple_path():
    # A --1-- B --1-- C
    #  \           /
    #   ----4-----
    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"C": 1},
        "C": {},
    }
    result = final(dijkstra.run(graph, start="A"))
    assert result["step"] == "done"
    assert result["dist"]["A"] == 0
    assert result["dist"]["B"] == 1
    assert result["dist"]["C"] == 2
