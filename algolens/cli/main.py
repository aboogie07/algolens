"""AlgoLens CLI: run an algorithm and watch its trace in the terminal.

Usage:
  algolens run bubble_sort --input 5,3,8,1
  algolens run binary_search --input 1,3,5,7,9 --target 7
  algolens run bfs --graph "A:B,C B:D C:D D:" --start A
  algolens run knapsack --weights 2,3,4 --values 3,4,5 --capacity 5
  algolens run lcs --s1 "AGGTAB" --s2 "GXTXAYB"
  algolens list
"""

import argparse
import sys

from algolens import registry
from algolens.cli import render

GRAPH_ALGORITHMS = {"bfs", "dfs", "dijkstra", "a_star"}
DP_ALGORITHMS = {"knapsack", "lcs", "edit_distance"}


def parse_int_list(text):
    return [int(x) for x in text.split(",") if x.strip() != ""]


def parse_graph(text):
    """Parse "A:B,C B:D C:D D:" into {"A": ["B", "C"], "B": ["D"], ...}.

    For weighted graphs use "A:B=1,C=4 B:D=2 ..."
    """
    graph = {}
    for token in text.split():
        node, _, rest = token.partition(":")
        neighbors = {}
        for part in rest.split(",") if rest else []:
            if not part:
                continue
            if "=" in part:
                n, _, w = part.partition("=")
                neighbors[n] = float(w)
            else:
                neighbors[part] = 1.0  # unweighted → weight 1
        # Store as dict for weighted, list for unweighted consistency
        if any(v != 1.0 for v in neighbors.values()):
            graph[node] = neighbors
        else:
            graph[node] = list(neighbors.keys())
    return graph


def cmd_list(_args):
    print("Registered algorithms:")
    for name, module in registry.all_modules():
        doc = (module.__doc__ or "").strip().splitlines()
        meta = {}
        for line in doc:
            if ":" in line:
                key, _, value = line.partition(":")
                meta[key.strip()] = value.strip()
        print(
            f"  {name:<16} "
            f"category={meta.get('category', '?'):<22} "
            f"time={meta.get('time', '?')}"
        )
    return 0


def cmd_run(args):
    module = registry.load(args.algorithm)

    # ---------- Graph algorithms ----------
    if args.algorithm in GRAPH_ALGORITHMS:
        if not args.graph:
            print("error: --graph is required for graph algorithms", file=sys.stderr)
            return 1
        graph = parse_graph(args.graph)
        kwargs = {"start": args.start}
        if args.algorithm in {"dijkstra", "a_star"} and args.goal:
            kwargs["goal"] = args.goal
        trace = module.run(graph, **kwargs)
        kind = "graph"

    # ---------- DP algorithms ----------
    elif args.algorithm in DP_ALGORITHMS:
        if args.algorithm == "knapsack":
            if not args.weights or not args.values or args.capacity is None:
                print("error: --weights, --values and --capacity required", file=sys.stderr)
                return 1
            weights = parse_int_list(args.weights)
            values = parse_int_list(args.values)
            trace = module.run(weights, values, args.capacity)
        elif args.algorithm in {"lcs", "edit_distance"}:
            if not args.s1 or not args.s2:
                print("error: --s1 and --s2 required", file=sys.stderr)
                return 1
            trace = module.run(args.s1, args.s2)
        kind = "dp"

    # ---------- Array algorithms (sorting / searching) ----------
    else:
        if not args.input:
            print("error: --input is required for this algorithm", file=sys.stderr)
            return 1
        arr = parse_int_list(args.input)
        if args.algorithm == "binary_search":
            trace = module.run(sorted(arr), target=args.target)
        else:
            trace = module.run(arr)
        kind = "array"

    # Materialize once if we need to both play and export
    if args.export:
        steps = list(trace)
        render.play(iter(steps), speed=args.speed, kind=kind)
        if args.export.endswith(".gif"):
            try:
                render.export_gif(iter(steps), args.export, kind=kind)
            except RuntimeError as e:
                print(f"warning: {e}", file=sys.stderr)
        else:
            # Simple text dump
            with open(args.export, "w") as f:
                for s in steps:
                    f.write(str(s) + "\n")
            print(f"Wrote trace → {args.export}")
    else:
        render.play(trace, speed=args.speed, kind=kind)

    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="algolens",
        description="Step-traced algorithm visualizer for the terminal.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    list_parser = sub.add_parser("list", help="List registered algorithms")
    list_parser.set_defaults(func=cmd_list)

    run_parser = sub.add_parser("run", help="Run an algorithm and show its trace")
    run_parser.add_argument("algorithm", help="Algorithm name, e.g. bubble_sort")
    run_parser.add_argument("--input", help="Comma-separated ints, e.g. 5,3,8,1")
    run_parser.add_argument("--target", type=int, default=None,
                            help="Search target (binary_search)")
    run_parser.add_argument("--graph", help='Graph spec, e.g. "A:B,C B:D=2 C:D D:"')
    run_parser.add_argument("--start", default=None, help="Start node (graphs)")
    run_parser.add_argument("--goal", default=None, help="Goal node (dijkstra / a_star)")
    run_parser.add_argument("--weights", help="Knapsack weights, e.g. 2,3,4")
    run_parser.add_argument("--values", help="Knapsack values, e.g. 3,4,5")
    run_parser.add_argument("--capacity", type=int, help="Knapsack capacity")
    run_parser.add_argument("--s1", help="First string (lcs / edit_distance)")
    run_parser.add_argument("--s2", help="Second string (lcs / edit_distance)")
    run_parser.add_argument(
        "--speed", choices=["slow", "normal", "fast", "instant"], default="normal"
    )
    run_parser.add_argument(
        "--export",
        help="Export trace to a file (.gif needs: pip install algolens[gif])",
    )
    run_parser.set_defaults(func=cmd_run)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
