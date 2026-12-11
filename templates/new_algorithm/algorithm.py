"""
name: <Human-Readable Name>
category: <sorting | searching | graphs | dynamic-programming | ...>
time: O(?)
space: O(?)
difficulty: <beginner | intermediate | advanced>
tags: [tag-one, tag-two]
description: >
  One or two sentences describing what the algorithm does and how.
"""

# Copy this file into algolens/algorithms/<category>/<your_algorithm>.py
# and fill in the metadata header above. It is parsed by
# algolens/catalog/generate_catalog.py to build CATALOG.md, and by the
# CLI's `list` command, so keep the field names exactly as shown.


def run(arr):
    """Yield a trace of the algorithm's execution.

    Each yielded dict should at minimum have:
      step: a short string describing what just happened, e.g. "compare"
      array: a snapshot of the data structure at this point

    Add any other keys your algorithm needs (e.g. "indices", "range",
    "node") -- the CLI renderer and tests read whichever keys you yield.

    End the generator with a final {"step": "done", ...} so
    callers can easily grab the final state.
    """
    arr = list(arr)
    # TODO: implement the algorithm here, yielding a step dict at each
    # meaningful point (comparisons, swaps, placements, visits, etc.)
    yield {"step": "done", "array": arr[:]}
