"""Terminal rendering for algorithm step traces."""

import time

RESET = "\033[0m"
HIGHLIGHT = "\033[1;33m"  # bold yellow
DIM = "\033[2m"

SPEEDS = {"slow": 1.0, "normal": 0.4, "fast": 0.08, "instant": 0.0}


def render_array_step(step, highlight_key="indices"):
    """Render one array-based step (sorting/searching) as a single line."""
    array = step.get("array", [])
    highlight = set(step.get(highlight_key, []))
    if "mid" in step:
        highlight.add(step["mid"])

    cells = []
    for idx, value in enumerate(array):
        text = f"{value}"
        if idx in highlight:
            cells.append(f"{HIGHLIGHT}[{text}]{RESET}")
        else:
            cells.append(f" {text} ")
    label = step["step"].upper()
    return f"{DIM}{label:<10}{RESET} " + " ".join(cells)


def render_graph_step(step):
    """Render one graph-traversal step as a single line."""
    label = step["step"].upper()
    node = step.get("node", "")
    visited = ",".join(str(v) for v in step.get("visited", []))
    frontier = ",".join(str(v) for v in step.get("frontier", []))
    node_part = f"node={node}" if node != "" else ""
    return (
        f"{DIM}{label:<10}{RESET} {node_part:<10} "
        f"visited=[{visited}]  queue=[{frontier}]"
    )


def play(trace, speed="normal", is_graph=False):
    """Print each step of a trace with a short delay between steps."""
    delay = SPEEDS.get(speed, SPEEDS["normal"])
    for step in trace:
        line = render_graph_step(step) if is_graph else render_array_step(step)
        print(line)
        if delay:
            time.sleep(delay)
