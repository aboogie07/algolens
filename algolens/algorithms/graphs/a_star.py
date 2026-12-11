"""
name: A* Search
category: graphs
time: O((V + E) log V)
space: O(V)
difficulty: advanced
tags: [shortest-path, informed-search, heuristic]
description: >
  Finds the shortest path from start to goal using a heuristic estimate
  of remaining cost. Combines Dijkstra's algorithm with best-first search.
"""

import heapq


def run(graph, start=None, goal=None, heuristic=None):
    """Yield a trace of A* search.

    graph: dict[node] -> dict[neighbor] = weight  (or list of (neighbor, weight))
    start, goal: nodes
    heuristic: callable(node, goal) -> estimated cost (default: 0, i.e. Dijkstra)

    Each yielded dict has:
      step: "visit" | "expand" | "done"
      node: current node
      g: cost from start
      f: g + h
      path: current path reconstruction info
    """
    if not graph:
        yield {"step": "done", "path": [], "cost": None}
        return

    # Normalize
    adj = {}
    for u, neighbors in graph.items():
        if isinstance(neighbors, dict):
            adj[u] = neighbors
        else:
            adj[u] = {v: w for v, w in neighbors}

    start = start if start is not None else next(iter(adj))
    if goal is None:
        # Pick a different node as goal if possible
        nodes = list(adj.keys())
        goal = nodes[-1] if len(nodes) > 1 else start

    if heuristic is None:
        heuristic = lambda n, g: 0

    g_score = {node: float("inf") for node in adj}
    g_score[start] = 0
    f_score = {node: float("inf") for node in adj}
    f_score[start] = heuristic(start, goal)

    came_from = {}
    open_set = [(f_score[start], start)]
    open_set_hash = {start}
    closed = set()
    visited_order = []

    while open_set:
        _, current = heapq.heappop(open_set)
        if current not in open_set_hash:
            continue
        open_set_hash.discard(current)

        visited_order.append(current)
        yield {
            "step": "visit",
            "node": current,
            "g": g_score[current],
            "f": f_score[current],
            "visited": visited_order[:],
            "frontier": list(open_set_hash),
        }

        if current == goal:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            yield {
                "step": "done",
                "path": path,
                "cost": g_score[goal],
                "visited": visited_order[:],
                "frontier": [],
            }
            return

        closed.add(current)

        for neighbor, weight in adj.get(current, {}).items():
            if neighbor in closed:
                continue
            tentative_g = g_score[current] + weight
            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic(neighbor, goal)
                if neighbor not in open_set_hash:
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
                    open_set_hash.add(neighbor)
                yield {
                    "step": "expand",
                    "node": neighbor,
                    "from": current,
                    "g": g_score[neighbor],
                    "f": f_score[neighbor],
                    "visited": visited_order[:],
                    "frontier": list(open_set_hash),
                }

    yield {
        "step": "done",
        "path": [],
        "cost": None,
        "visited": visited_order[:],
        "frontier": [],
    }
