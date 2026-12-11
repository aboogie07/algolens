"""
name: Dijkstra's Algorithm
category: graphs
time: O((V + E) log V)
space: O(V)
difficulty: intermediate
tags: [shortest-path, weighted, priority-queue]
description: >
  Finds the shortest path from a start node to all other nodes in a
  weighted graph with non-negative edge weights, using a priority queue.
"""

import heapq


def run(graph, start=None, goal=None):
    """Yield a trace of Dijkstra's algorithm.

    graph: dict[node] -> list of (neighbor, weight) tuples
           or dict[node] -> dict[neighbor] = weight
    start: starting node
    goal: optional target node (stops early when reached)

    Each yielded dict has:
      step: "visit" | "relax" | "done"
      node: current node
      dist: current best distances
      frontier: nodes still in the priority queue (approx)
    """
    if not graph:
        yield {"step": "done", "visited": [], "dist": {}}
        return

    # Normalize graph to dict-of-dicts
    adj = {}
    for u, neighbors in graph.items():
        if isinstance(neighbors, dict):
            adj[u] = neighbors
        else:
            adj[u] = {v: w for v, w in neighbors}

    start = start if start is not None else next(iter(adj))
    dist = {node: float("inf") for node in adj}
    dist[start] = 0
    visited_order = []
    pq = [(0, start)]  # (distance, node)
    seen = set()

    while pq:
        d, node = heapq.heappop(pq)
        if node in seen:
            continue
        seen.add(node)
        visited_order.append(node)
        yield {
            "step": "visit",
            "node": node,
            "dist": {k: (v if v != float("inf") else None) for k, v in dist.items()},
            "visited": visited_order[:],
            "frontier": [n for _, n in pq],
        }

        if goal is not None and node == goal:
            break

        for neighbor, weight in adj.get(node, {}).items():
            new_dist = dist[node] + weight
            if new_dist < dist.get(neighbor, float("inf")):
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
                yield {
                    "step": "relax",
                    "node": neighbor,
                    "from": node,
                    "weight": weight,
                    "dist": {k: (v if v != float("inf") else None) for k, v in dist.items()},
                    "visited": visited_order[:],
                    "frontier": [n for _, n in pq],
                }

    yield {
        "step": "done",
        "visited": visited_order[:],
        "dist": {k: (v if v != float("inf") else None) for k, v in dist.items()},
        "frontier": [],
    }
