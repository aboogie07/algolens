"""AlgoLens CLI: run an algorithm and watch its trace in the terminal.

Usage:
  python -m algolens.cli.main run bubble_sort --input 5,3,8,1
  python -m algolens.cli.main run binary_search --input 1,3,5,7,9,11 --target 7
  python -m algolens.cli.main run bfs --graph "A:B,C B:D C:D D:" --start A
  python -m algolens.cli.main list
"""

import argparse
import sys

from algolens import registry
from algolens.cli import render

GRAPH_ALGORITHMS = {"bfs"}


def parse_int_list(text):
    return [int(x) for x in text.split(",") if x.strip() != ""]


def parse_graph(text):
    """Parse "A:B,C B:D C:D D:" into {"A": ["B", "C"], "B": ["D"], ...}."""
    graph = {}
    for token in text.split():
        node, _, neighbors = token.partition(":")
        graph[node] = [n for n in neighbors.split(",") if n]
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
            f"  {name:<15} "
            f"category={meta.get('category', '?'):<10} "
            f"time={meta.get('time', '?')}"
        )
    return 0


def cmd_run(args):
    module = registry.load(args.algorithm)

    if args.algorithm in GRAPH_ALGORITHMS:
        if not args.graph:
            print("error: --graph is required for graph algorithms", file=sys.stderr)
            return 1
        graph = parse_graph(args.graph)
        trace = module.run(graph, start=args.start)
        render.play(trace, speed=args.speed, is_graph=True)
        return 0

    if not args.input:
        print("error: --input is required for this algorithm", file=sys.stderr)
        return 1
    arr = parse_int_list(args.input)

    if args.algorithm == "binary_search":
        trace = module.run(sorted(arr), target=args.target)
    else:
        trace = module.run(arr)
    render.play(trace, speed=args.speed, is_graph=False)
    return 0


def build_parser():
    parser = argparse.ArgumentParser(prog="algolens")
    sub = parser.add_subparsers(dest="command", required=True)

    list_parser = sub.add_parser("list", help="List registered algorithms")
    list_parser.set_defaults(func=cmd_list)

    run_parser = sub.add_parser("run", help="Run an algorithm and show its trace")
    run_parser.add_argument("algorithm", help="Algorithm name, e.g. bubble_sort")
    run_parser.add_argument("--input", help="Comma-separated ints, e.g. 5,3,8,1")
    run_parser.add_argument("--target", type=int, default=None,
                             help="Search target (binary_search only)")
    run_parser.add_argument("--graph", help='Graph spec, e.g. "A:B,C B:D C:D D:"')
    run_parser.add_argument("--start", default=None, help="Start node (graph algorithms)")
    run_parser.add_argument(
        "--speed", choices=["slow", "normal", "fast", "instant"], default="normal"
    )
    run_parser.set_defaults(func=cmd_run)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
