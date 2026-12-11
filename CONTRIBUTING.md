# Contributing to AlgoLens

Thanks for considering a contribution! The most common and most welcome
contribution is **adding a new algorithm**. The project is deliberately
structured so this is a copy-paste-fill-in task.

## Adding a new algorithm

1. **Copy the template.**
   ```bash
   cp templates/new_algorithm/algorithm.py algolens/algorithms/<category>/<your_algorithm>.py
   cp templates/new_algorithm/test_algorithm.py tests/test_<your_algorithm>.py
   ```
   Use an existing category (`sorting`, `searching`, `graphs`, `dp`) or create a
   new one — just add an `__init__.py` to the new folder.

2. **Fill in the metadata header.** Every algorithm file starts with a
   docstring block (`name`, `category`, `time`, `space`, `difficulty`,
   `tags`, `description`). This is parsed automatically to build
   `CATALOG.md` and power the CLI's `list` command — keep the field names
   exactly as shown in the template.

3. **Implement `run(...)` as a generator.** Yield a dict at each
   meaningful step (comparison, swap, visit, enqueue, table fill, etc.)
   with at least a `step` key. End with a `{"step": "done", ...}` yield.

4. **Register it.** Add one line to `ALGORITHMS` in `algolens/registry.py`:
   ```python
   "your_algorithm": "algolens.algorithms.<category>.your_algorithm",
   ```

5. **Write tests.** Fill in `tests/test_<your_algorithm>.py`. At minimum:
   correctness on a normal input, correctness on an empty/trivial input,
   and (where meaningful) a sanity check tied to the algorithm's complexity.

6. **Regenerate the catalog and run tests.**
   ```bash
   python -m algolens.catalog.generate_catalog
   pytest -v
   ```
   Commit the updated `CATALOG.md` along with your change — CI checks that
   it isn't stale.

7. **Open a PR.** Keep it small; single-algorithm PRs are easiest to review.

## Other ways to contribute

- CLI renderer improvements (color themes, better DP table view, etc.)
- New categories (trees, string algorithms, …)
- Better GIF export or animated SVG export
- Docs and examples

## Code style

Keep algorithm implementations readable over clever — this project's
whole point is that people can read the trace and understand what's
happening. Prefer explicit loops over one-liners in the `run()` bodies.

## Code of conduct

Be respectful and constructive in issues and PR reviews.
