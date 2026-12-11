# Contributing to AlgoLens

Thanks for considering a contribution! The most common and most welcome
contribution is **adding a new algorithm**. The project is deliberately
structured so this is a copy-paste-fill-in task, not a "figure out the
architecture yourself" task.

## Adding a new algorithm

1. **Copy the template.**
   ```bash
   cp templates/new_algorithm/algorithm.py algolens/algorithms/<category>/<your_algorithm>.py
   cp templates/new_algorithm/test_algorithm.py tests/test_<your_algorithm>.py
   ```
   Use an existing category (`sorting`, `searching`, `graphs`) or create a
   new one if your algorithm doesn't fit — just add an `__init__.py` to the
   new folder.

2. **Fill in the metadata header.** Every algorithm file starts with a
   docstring block (`name`, `category`, `time`, `space`, `difficulty`,
   `tags`, `description`). This is parsed automatically to build
   `CATALOG.md` and power the CLI's `list` command — keep the field names
   exactly as shown in the template.

3. **Implement `run(...)` as a generator.** Yield a dict at each
   meaningful step (comparison, swap, visit, enqueue, etc.) with at least
   `step` and `array` (or an equivalent snapshot key for non-array
   structures, like `visited`/`frontier` for graphs). End with a
   `{"step": "done", ...}` yield.

4. **Register it.** Add one line to `ALGORITHMS` in `algolens/registry.py`:
   ```python
   "your_algorithm": "algolens.algorithms.<category>.your_algorithm",
   ```

5. **Write tests.** Fill in `tests/test_<your_algorithm>.py`. At minimum:
   correctness on a normal input, correctness on an empty/trivial input,
   and (where it's meaningful) a sanity check tied to the algorithm's
   stated complexity — see `tests/test_binary_search.py` for an example
   of asserting the step count stays within the expected `O(log n)` bound.

6. **Regenerate the catalog and run tests.**
   ```bash
   python -m algolens.catalog.generate_catalog
   pytest
   ```
   Commit the updated `CATALOG.md` along with your change — CI checks that
   it isn't stale.

7. **Open a PR.** Good first PRs are usually a single new algorithm file +
   its test + the registry line + a regenerated catalog. Keep them small;
   they're easier to review and merge quickly.

## Other ways to contribute

- **CLI renderer improvements** (`algolens/cli/render.py`) — color themes,
  a `--export gif` flag, a curses-based live view, etc.
- **New categories** — dynamic programming, string algorithms, trees.
- **Docs** — more worked examples in the README, a hosted GitHub Pages
  demo that renders traces as animated SVGs.

## Code style

Keep algorithm implementations readable over clever — this project's
whole point is that people can read the trace and understand what's
happening. Prefer explicit loops over one-liners in the `run()` bodies.

## Code of conduct

Be respectful and constructive in issues and PR reviews. Disagreements
about implementation approach are fine; keep them focused on the code.
