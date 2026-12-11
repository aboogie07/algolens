"""Terminal rendering for algorithm step traces."""

import time

RESET = "\033[0m"
HIGHLIGHT = "\033[1;33m"  # bold yellow
DIM = "\033[2m"
GREEN = "\033[32m"
CYAN = "\033[36m"

SPEEDS = {"slow": 1.0, "normal": 0.4, "fast": 0.08, "instant": 0.0}


def render_array_step(step, highlight_key="indices"):
    """Render one array-based step (sorting/searching) as a single line."""
    array = step.get("array", [])
    highlight = set(step.get(highlight_key, []) or [])
    if "mid" in step:
        highlight.add(step["mid"])
    if "pivot_index" in step:
        highlight.add(step["pivot_index"])

    cells = []
    for idx, value in enumerate(array):
        text = f"{value}"
        if idx in highlight:
            cells.append(f"{HIGHLIGHT}[{text}]{RESET}")
        else:
            cells.append(f" {text} ")
    label = step["step"].upper()
    return f"{DIM}{label:<12}{RESET} " + " ".join(cells)


def render_graph_step(step):
    """Render one graph-traversal step as a single line."""
    label = step["step"].upper()
    node = step.get("node", "")
    visited = ",".join(str(v) for v in step.get("visited", []))
    frontier = ",".join(str(v) for v in step.get("frontier", step.get("queue", [])))
    node_part = f"node={node}" if node != "" else ""
    extra = ""
    if "dist" in step and step["dist"]:
        # Show a few distances
        dists = {k: v for k, v in step["dist"].items() if v is not None}
        if dists:
            extra = " dist=" + str(dists)
    if "g" in step:
        extra += f" g={step['g']} f={step.get('f', '?')}"
    if "path" in step and step["step"] == "done":
        extra = f" path={step['path']} cost={step.get('cost')}"
    return (
        f"{DIM}{label:<12}{RESET} {node_part:<10} "
        f"visited=[{visited}]  frontier=[{frontier}]{extra}"
    )


def render_dp_step(step):
    """Render one DP step (compact)."""
    label = step["step"].upper()
    if step["step"] == "done":
        extras = []
        if "max_value" in step:
            extras.append(f"max_value={step['max_value']}")
        if "chosen_items" in step:
            extras.append(f"chosen={step['chosen_items']}")
        if "length" in step:
            extras.append(f"length={step['length']} lcs={step.get('lcs')}")
        if "distance" in step:
            extras.append(f"distance={step['distance']}")
        return f"{GREEN}{label:<12}{RESET} " + "  ".join(extras)

    i = step.get("i", "?")
    j = step.get("w", step.get("j", "?"))
    val = step.get("value", "")
    extra = ""
    if "match" in step:
        extra = " MATCH" if step["match"] else ""
    if "operation" in step:
        extra = f" ({step['operation']})"
    if "taken" in step:
        extra = " TAKE" if step["taken"] else " SKIP"
    return f"{DIM}{label:<12}{RESET} cell=({i},{j}) value={val}{extra}"


def play(trace, speed="normal", kind="array"):
    """Print each step of a trace with a short delay between steps.

    kind: "array" | "graph" | "dp"
    """
    delay = SPEEDS.get(speed, SPEEDS["normal"])
    for step in trace:
        if kind == "graph":
            line = render_graph_step(step)
        elif kind == "dp":
            line = render_dp_step(step)
        else:
            line = render_array_step(step)
        print(line)
        if delay:
            time.sleep(delay)


def export_gif(trace, path, kind="array", cell_size=40, delay_ms=400):
    """Export an array-based trace as an animated GIF (requires Pillow).

    Only supports simple array visualizations for now.
    """
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise RuntimeError(
            "GIF export requires Pillow. Install with: pip install algolens[gif]"
        )

    steps = list(trace)
    if not steps:
        return

    # Determine max array length and value range for layout
    arrays = [s.get("array", []) for s in steps if "array" in s]
    if not arrays:
        raise RuntimeError("No array data in trace — GIF export currently supports array algorithms only.")

    max_len = max(len(a) for a in arrays)
    flat = [v for a in arrays for v in a]
    min_v, max_v = min(flat), max(flat)

    width = max(200, max_len * cell_size + 40)
    height = 120
    images = []

    for step in steps:
        arr = step.get("array", [])
        highlight = set(step.get("indices", []) or [])
        if "mid" in step:
            highlight.add(step["mid"])

        img = Image.new("RGB", (width, height), color=(30, 30, 40))
        draw = ImageDraw.Draw(img)

        # Title
        label = step.get("step", "").upper()
        draw.text((10, 8), label, fill=(200, 200, 200))

        for idx, val in enumerate(arr):
            x = 20 + idx * cell_size
            y = 50
            # Color bar height proportional to value
            if max_v != min_v:
                h = int(40 * (val - min_v) / (max_v - min_v)) + 10
            else:
                h = 30
            color = (255, 200, 50) if idx in highlight else (80, 140, 220)
            draw.rectangle([x, y + 40 - h, x + cell_size - 4, y + 40], fill=color)
            draw.text((x + 4, y + 42), str(val), fill=(220, 220, 220))

        images.append(img)

    if images:
        images[0].save(
            path,
            save_all=True,
            append_images=images[1:],
            duration=delay_ms,
            loop=0,
        )
        print(f"Wrote GIF → {path} ({len(images)} frames)")
