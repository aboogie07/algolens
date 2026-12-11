# AlgoLens

**A step-traced algorithm library, terminal visualizer, and auto-generated catalog — built to be forked, extended, and reviewed.**

AlgoLens implements classic algorithms as Python generators that yield their intermediate state at every meaningful step (comparison, swap, node visit, etc.). One implementation powers three things:

- A **CLI** that plays any algorithm’s trace in your terminal
- A **catalog** (`CATALOG.md`) auto-generated from each algorithm’s metadata docstring
- A **test suite** that asserts against the trace itself, including complexity-sanity checks (e.g. binary search never exceeds `O(log n)` probes)

## Why this exists

Hand-tracing algorithms with scattered `print()` statements while studying for interviews is tedious and disposable. AlgoLens treats the execution trace as a first-class, reusable object: write the algorithm once and get a terminal visualization, catalog entry, and verifiable tests for free.

## Demo

```bash
$ python -m algolens.cli.main run bubble_sort --input 5,3,8,1 --speed fast
COMPARE     5   [3]   8   1
SWAP        3   5   [8]   1
COMPARE     3   5   [8][1]
SWAP        3   5   [1]   8
COMPARE    [3]  5    1    8
COMPARE     3  [5]  [1]   8
SWAP        3   1   [5]   8
COMPARE    [3]  1    5    8
SWAP        1   3    5    8
DONE        1   3    5    8
Bash

$ python -m algolens.cli.main run bfs --graph "A:B,C B:D C:D D:" --start A --speed instant
VISIT      node=A      visited=[A]        queue=[]
ENQUEUE    node=B      visited=[A]        queue=[B]
ENQUEUE    node=C      visited=[A]        queue=[B,C]
VISIT      node=B      visited=[A,B]      queue=[C]
ENQUEUE    node=D      visited=[A,B]      queue=[C,D]
VISIT      node=C      visited=[A,B,C]    queue=[D]
VISIT      node=D      visited=[A,B,C,D]  queue=[]
DONE                   visited=[A,B,C,D]  queue=[]
Bash

$ python -m algolens.cli.main list
Registered algorithms:
  bubble_sort     category=sorting   time=O(n^2)
  merge_sort      category=sorting   time=O(n log n)
  binary_search   category=searching time=O(log n)
  bfs             category=graphs    time=O(V + E)

See CATALOG.md [blocked] for the full auto-generated catalog (time/space complexity, difficulty, tags).


# Install
Bash
git clone https://github.com/<your-username>/algolens.git
cd algolens
python -m venv .venv && source .venv/bin/activate
pip install -e .
Usage
Bash

# Sorting
python -m algolens.cli.main run bubble_sort --input 9,1,4,2,7 --speed normal
python -m algolens.cli.main run merge_sort  --input 9,1,4,2,7 --speed fast

# Searching (input is sorted automatically)

python -m algolens.cli.main run binary_search --input 3,9,1,7,5 --target 7

# Graph traversal

python -m algolens.cli.main run bfs --graph "A:B,C B:D C:D D:" --start A

# List registered algorithms

python -m algolens.cli.main list
Speeds: slow · normal (default) · fast · instant

Project layout
Text
algolens/
  algorithms/
    sorting/      bubble_sort.py, merge_sort.py
    searching/    binary_search.py
    graphs/       bfs.py
  cli/            main.py, render.py
  catalog/        generate_catalog.py  → writes CATALOG.md
  registry.py     single registration point
templates/new_algorithm/   starter template for new algorithms
tests/                     one test file per algorithm + catalog tests
.github/workflows/ci.yml   tests + CATALOG.md freshness check
Contributing
Adding a new algorithm is a short, copy-the-template task — see CONTRIBUTING.md [blocked].

Good first contributions:

Insertion sort, quicksort, or heap sort
DFS (to pair with BFS)
CLI rendering improvements
Regenerating the catalog
Bash
python -m algolens.catalog.generate_catalog
CI fails if the committed CATALOG.md is stale, so regenerate before committing.

Running tests
Bash
pip install pytest
pytest -v
Roadmap
DFS, Dijkstra, A*
Quicksort, insertion sort, heap sort
--export gif for sharing traces
GitHub Pages demo with animated SVG traces
Dynamic programming category (knapsack, LCS, edit distance)
License
MIT — see LICENSE [blocked].

Support the project
If AlgoLens is useful, consider [buying me a coffee](https://buymeacoffee.com/imannequin) or checking out the [YouTube channel](https://www.youtube.com/@IMannequiNYT) for related content.

Text

### Key improvements made
- Removed the awkward “Bloomberg terminals / resume” aside — it undercut the technical tone.
- Tightened language throughout for clarity and professionalism.
- Moved support links to a short, non-intrusive footer so they don’t compete with the actual content.
- Kept the asks appropriately sized (one line + two links).
- Fixed small inconsistencies and made the structure cleaner for GitHub rendering.
