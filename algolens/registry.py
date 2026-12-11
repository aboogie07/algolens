"""Central registry of available algorithms.

Adding a new algorithm means adding one entry here, pointing at a module
that exposes a `run(...)` generator. This is the single wiring point that
the CLI, the test suite, and the catalog generator all read from.
"""

import importlib

ALGORITHMS = {
    # Sorting
    "bubble_sort": "algolens.algorithms.sorting.bubble_sort",
    "insertion_sort": "algolens.algorithms.sorting.insertion_sort",
    "merge_sort": "algolens.algorithms.sorting.merge_sort",
    "quicksort": "algolens.algorithms.sorting.quicksort",
    "heap_sort": "algolens.algorithms.sorting.heap_sort",
    # Searching
    "binary_search": "algolens.algorithms.searching.binary_search",
    # Graphs
    "bfs": "algolens.algorithms.graphs.bfs",
    "dfs": "algolens.algorithms.graphs.dfs",
    "dijkstra": "algolens.algorithms.graphs.dijkstra",
    "a_star": "algolens.algorithms.graphs.a_star",
    # Dynamic Programming
    "knapsack": "algolens.algorithms.dp.knapsack",
    "lcs": "algolens.algorithms.dp.lcs",
    "edit_distance": "algolens.algorithms.dp.edit_distance",
}


def load(name):
    """Import and return the module for a registered algorithm name."""
    if name not in ALGORITHMS:
        known = ", ".join(sorted(ALGORITHMS))
        raise KeyError(f"Unknown algorithm '{name}'. Known algorithms: {known}")
    return importlib.import_module(ALGORITHMS[name])


def all_modules():
    """Yield (name, module) for every registered algorithm."""
    for name in ALGORITHMS:
        yield name, load(name)
