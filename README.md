# AlgoLens

**A step-traced algorithm library, terminal visualizer, and auto-generated
catalog — built to be forked, extended, and read in a code review.**

AlgoLens implements classic algorithms as Python generators that yield
their own intermediate state at every meaningful step (a comparison, a
swap, a node visit). That one idea powers three things from a single
source of truth:

- A **CLI** that plays any algorithm's trace back in your terminal.
- A **catalog** (`CATALOG.md`) auto-generated from each algorithm's
  metadata docstring — no hand-maintained list to go stale.
- A **test suite** that asserts against the trace itself, including
  complexity-sanity checks (e.g. binary search never takes more than
  `O(log n)` probes).

## Why this exists

You mean apart from acting as a 'demo' project for a resume responsible for
delegating and administrating Bloomberg terminals? There are additional purposes.
Tracing algorithm execution by hand with scattered `print()` statements
while studying for interviews is tedious and throwaway. AlgoLens makes
the trace a first-class, reusable object: write the algorithm once, get
a terminal visualization, a catalog entry, and a verifiable test for free.

## Buy me a coffee this winter → https://buymeacoffee.com/imannequin

## Find us on YouTube → https://www.youtube.com/@IMannequiNYT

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
```

```bash
$ python -m algolens.cli.main run bfs --graph "A:B,C B:D C:D D:" --start A --speed instant
VISIT      node=A      visited=[A]        queue=[]
ENQUEUE    node=B      visited=[A]        queue=[B]
ENQUEUE    node=C      visited=[A]        queue=[B,C]
VISIT      node=B      visited=[A,B]      queue=[C]
ENQUEUE    node=D      visited=[A,B]      queue=[C,D]
VISIT      node=C      visited=[A,B,C]    queue=[D]
VISIT      node=D      visited=[A,B,C,D]  queue=[]
DONE                   visited=[A,B,C,D]  queue=[]
```

```bash
$ python -m algolens.cli.main list
Registered algorithms:
  bubble_sort     category=sorting   time=O(n^2)
  merge_sort      category=sorting   time=O(n log n)
  binary_search   category=searching time=O(log n)
  bfs             category=graphs    time=O(V + E)
```

See [CATALOG.md](CATALOG.md) for the full auto-generated catalog with
time/space complexity, difficulty, and tags for every algorithm.

## Install

```bash
git clone https://github.com/<your-username>/algolens.git
cd algolens
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

## Usage

```bash
# Sorting
python -m algolens.cli.main run bubble_sort --input 9,1,4,2,7 --speed normal
python -m algolens.cli.main run merge_sort  --input 9,1,4,2,7 --speed fast

# Searching (array is sorted automatically before the search)
python -m algolens.cli.main run binary_search --input 3,9,1,7,5 --target 7

# Graph traversal
python -m algolens.cli.main run bfs --graph "A:B,C B:D C:D D:" --start A

# List everything that's registered
python -m algolens.cli.main list
```

Speeds: `slow`, `normal` (default), `fast`, `instant`.

## Project layout

```
algolens/
  algorithms/
    sorting/      bubble_sort.py, merge_sort.py
    searching/    binary_search.py
    graphs/       bfs.py
  cli/            main.py (argument parsing), render.py (terminal output)
  catalog/        generate_catalog.py -> writes CATALOG.md
  registry.py     single place every algorithm is wired in
templates/new_algorithm/   copy-paste starting point for new algorithms
tests/                     one test file per algorithm + catalog tests
.github/workflows/ci.yml   runs tests and checks CATALOG.md isn't stale
```

## Contributing

Adding a new algorithm is a five-minute, copy-the-template task — see
[CONTRIBUTING.md](CONTRIBUTING.md) for the exact steps. Good first
contributions: a new sorting algorithm (insertion sort, quicksort), DFS
to pair with BFS, or a CLI rendering improvement.

## Regenerating the catalog

```bash
python -m algolens.catalog.generate_catalog
```

This reads every registered algorithm's module docstring and rewrites
`CATALOG.md`. CI fails a PR if the committed `CATALOG.md` is stale
relative to the code, so always regenerate before committing.

## Running tests

```bash
pip install pytest
pytest -v
```

## Roadmap ideas

- [ ] DFS, Dijkstra's algorithm, A*
- [ ] Quicksort, insertion sort, heap sort
- [ ] `--export gif` for sharing traces outside the terminal
- [ ] A hosted GitHub Pages demo rendering traces as animated SVGs
- [ ] Dynamic programming category (knapsack, LCS, edit distance)

## License

MIT — see [LICENSE](LICENSE).
