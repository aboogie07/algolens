"""
name: Breadth-First Search
category: graphs
time: O(V + E)
space: O(V)
difficulty: intermediate
tags: [graph-traversal, shortest-path-unweighted, queue]
description: >
  Explores a graph level by level from a start node using a FIFO queue,
  visiting all neighbors of a node before moving further out.
"""

from collections import deque


def run(graph, start=None):
    """Yield a trace of BFS's execution.

    graph: dict[node] -> list[neighbor]
    start: starting node (defaults to the first key in graph)

    Each yielded dict has:
      step: "visit" | "enqueue" | "done"
      node: the node involved
      visited: snapshot of visited-order so far
      frontier: snapshot of the current queue contents
    """
    if not graph:
        yield {"step": "done", "visited": [], "frontier": []}
        return

    start = start if start is not None else next(iter(graph))
    visited_order = []
    seen = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        visited_order.append(node)
        yield {
            "step": "visit",
            "node": node,
            "visited": visited_order[:],
            "frontier": list(queue),
        }
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
                yield {
                    "step": "enqueue",
                    "node": neighbor,
                    "visited": visited_order[:],
                    "frontier": list(queue),
                }

    yield {"step": "done", "visited": visited_order[:], "frontier": []}
