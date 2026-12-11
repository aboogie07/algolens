"""
name: Depth-First Search
category: graphs
time: O(V + E)
space: O(V)
difficulty: intermediate
tags: [graph-traversal, stack, recursion]
description: >
  Explores a graph by going as deep as possible along each branch before
  backtracking, using a stack (or recursion).
"""


def run(graph, start=None):
    """Yield a trace of DFS's execution (iterative version).

    graph: dict[node] -> list[neighbor]
    start: starting node (defaults to the first key in graph)

    Each yielded dict has:
      step: "visit" | "push" | "done"
      node: the node involved
      visited: snapshot of visited-order so far
      frontier: snapshot of the current stack contents
    """
    if not graph:
        yield {"step": "done", "visited": [], "frontier": []}
        return

    start = start if start is not None else next(iter(graph))
    visited_order = []
    seen = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        visited_order.append(node)
        yield {
            "step": "visit",
            "node": node,
            "visited": visited_order[:],
            "frontier": list(stack),
        }
        # Push neighbors in reverse so the first neighbor is processed first
        neighbors = list(reversed(graph.get(node, [])))
        for neighbor in neighbors:
            if neighbor not in seen:
                stack.append(neighbor)
                yield {
                    "step": "push",
                    "node": neighbor,
                    "visited": visited_order[:],
                    "frontier": list(stack),
                }

    yield {"step": "done", "visited": visited_order[:], "frontier": []}
