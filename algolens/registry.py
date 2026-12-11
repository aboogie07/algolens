"""Central registry of available algorithms.

Adding a new algorithm means adding one entry here, pointing at a module
that exposes a `run(...)` generator. This is the single wiring point that
the CLI, the test suite, and the catalog generator all read from.
"""

import importlib

ALGORITHMS = {
    "bubble_sort": "algolens.algorithms.sorting.bubble_sort",
    "merge_sort": "algolens.algorithms.sorting.merge_sort",
    "binary_search": "algolens.algorithms.searching.binary_search",
    "bfs": "algolens.algorithms.graphs.bfs",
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
