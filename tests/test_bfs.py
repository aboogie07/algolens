from algolens.algorithms.graphs import bfs


def visited_order(graph, start=None):
    last = None
    for step in bfs.run(graph, start=start):
        last = step
    return last["visited"]


def test_visits_every_reachable_node():
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    order = visited_order(graph, start="A")
    assert set(order) == {"A", "B", "C", "D"}
    assert order[0] == "A"


def test_respects_level_order():
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    order = visited_order(graph, start="A")
    assert order.index("B") < order.index("D")
    assert order.index("C") < order.index("D")


def test_disconnected_node_not_visited():
    graph = {"A": ["B"], "B": [], "C": []}
    order = visited_order(graph, start="A")
    assert "C" not in order


def test_empty_graph():
    assert visited_order({}) == []
