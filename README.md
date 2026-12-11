# AlgoLens

**Watch algorithms run, step by step, right in your terminal.**

AlgoLens turns classic algorithms into Python generators that show you every comparison, swap, visit, and table fill.  
One implementation gives you three things:

- A live **terminal visualization**
- An auto-generated **catalog** of time/space complexity
- Tests that check the real execution trace

Great for interview prep or simply understanding how algorithms work.

---

### Quick start (30 seconds)

```bash
git clone https://github.com/aboogie07/algolens.git
cd algolens
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
```

Now try it:

```bash
# Sorting
algolens run bubble_sort --input 5,3,8,1 --speed fast
algolens run quicksort --input 9,1,4,2,7 --speed normal

# Searching
algolens run binary_search --input 3,9,1,7,5 --target 7

# Graphs
algolens run bfs --graph "A:B,C B:D C:D D:" --start A --speed instant
algolens run dijkstra --graph "A:B=1,C=4 B:C=1 C:" --start A

# Dynamic Programming
algolens run knapsack --weights 2,3,4 --values 3,4,5 --capacity 5
algolens run lcs --s1 "AGGTAB" --s2 "GXTXAYB"
algolens run edit_distance --s1 "kitten" --s2 "sitting"

# List everything
algolens list
```

Speeds: `slow` · `normal` · `fast` · `instant`

Optional GIF export (needs Pillow):

```bash
pip install algolens[gif]
algolens run bubble_sort --input 5,3,8,1 --speed instant --export demo.gif
```

---

### What just happened? (Explain like I’m 5)

Imagine you have a messy pile of numbers and you want them in order.

A normal program just says “here’s the sorted list.”  
AlgoLens is different — it **shows you every single thing the algorithm does**:

- “I’m looking at these two numbers…”
- “They are in the wrong order → swap!”
- “Looking at the next pair…”

You can slow it down or speed it up.  
It’s like watching a slow-motion video of the algorithm’s brain.

The same idea works for searching, walking through graphs, and filling in the big tables used by dynamic-programming algorithms.

---

### What’s included

| Category              | Algorithms                                      |
|-----------------------|-------------------------------------------------|
| Sorting               | Bubble, Insertion, Merge, Quick, Heap           |
| Searching             | Binary Search                                   |
| Graphs                | BFS, DFS, Dijkstra, A*                          |
| Dynamic Programming   | 0/1 Knapsack, LCS, Edit Distance (Levenshtein)  |

Full details (complexities, tags, descriptions) → [CATALOG.md](CATALOG.md)

---

### Project layout

```
algolens/
  algorithms/
    sorting/      bubble_sort, insertion_sort, merge_sort, quicksort, heap_sort
    searching/    binary_search
    graphs/       bfs, dfs, dijkstra, a_star
    dp/           knapsack, lcs, edit_distance
  cli/            terminal player + optional GIF export
  catalog/        builds CATALOG.md automatically
  registry.py     single place every algorithm is registered
templates/        copy-paste starter for new algorithms
tests/            one test file per algorithm + catalog checks
docs/             GitHub Pages demo scaffold
```

---

### Contributing

Adding a new algorithm is a short copy-the-template task.  
See [CONTRIBUTING.md](CONTRIBUTING.md).

---

### Regenerating the catalog

```bash
python -m algolens.catalog.generate_catalog
```

CI fails if the committed `CATALOG.md` is stale.

---

### Running tests

```bash
pip install pytest
pytest -v
```

---

### Roadmap status

- [x] DFS, Dijkstra, A*
- [x] Quicksort, insertion sort, heap sort
- [x] `--export gif` (optional Pillow dependency)
- [x] GitHub Pages demo scaffold (`docs/`)
- [x] Dynamic programming category (knapsack, LCS, edit distance)

---

### License

MIT — see [LICENSE](LICENSE).

---

**Support the project**  
If AlgoLens helped you, you can [buy me a coffee](https://buymeacoffee.com/imannequin) or check the [YouTube channel](https://www.youtube.com/@IMannequiNYT).
