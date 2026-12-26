"""Check a generated Life seed against one of the two published scenes.

Run with Python 3.11+ and the standard library. No network or model calls.
"""

import argparse
from collections import Counter
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
HALF = 12
TURNS = 64


def requested(scene):
    """Build the intended seed independently from the natural language brief."""
    if scene == "pinwheel":
        ring = {(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y}
        wing = {(-6, -10), (-5, -9), (-7, -8), (-6, -8), (-5, -8)}
        for _ in range(4):
            ring.update(wing)
            wing = {(-y, x) for x, y in wing}
        return ring
    if scene == "acorn":
        acorn = {(-2, -1), (0, 0), (-3, 1), (-2, 1), (1, 1), (2, 1), (3, 1)}
        return acorn | {(x + dx, y) for x in (-7, 7) for y in (-7, 7) for dx in (-1, 0, 1)}
    raise ValueError(f"Unknown scene {scene!r}")


def parse(pattern):
    """Read the player's small Life 1.05 subset, without running any supplied code."""
    if len(pattern) > 8192:
        raise ValueError("Keep the seed below 8193 characters.")
    # A paid run padded two *.* rows. Ignore horizontal padding only.
    lines = [line.strip(" \t") for line in re.split(r"\r?\n", pattern.strip())]
    if lines[:2] != ["#Life 1.05", "#N"]:
        raise ValueError("Expected #Life 1.05 and #N on separate lines.")
    live = set()
    width = None
    for line in lines[2:]:
        coords = re.fullmatch(r"#P (-?[0-9]{1,2}) (-?[0-9]{1,2})", line)
        if coords:
            if width == 0:
                raise ValueError("Empty block.")
            x, y = map(int, coords.groups())
            width = 0
            continue
        if width is None or not re.fullmatch(r"[.*]{1,25}", line):
            raise ValueError("Expected #P x y or a row of stars and dots.")
        if width and len(line) != width:
            raise ValueError("Use equal width rows within each block.")
        width = len(line)
        if not (-HALF <= x <= HALF + 1 - width and -HALF <= y <= HALF):
            raise ValueError("A block fell outside the board.")
        live.update((x + i, y) for i, cell in enumerate(line) if cell == "*")
        y += 1
    if not width or not live:
        raise ValueError("Expected a seed with live cells.")
    return live


def evolve(board):
    """Count outward from every live cell. The browser counts inward at every site."""
    around = Counter(
        (x + dx, y + dy)
        for x, y in board
        for dx in (-1, 0, 1)
        for dy in (-1, 0, 1)
        if (dx or dy) and abs(x + dx) <= HALF and abs(y + dy) <= HALF
    )
    return {p for p, n in around.items() if n == 3 or (n == 2 and p in board)}


def replay(seed):
    frames = [seed]
    for _ in range(TURNS):
        frames.append(evolve(frames[-1]))
    return frames


def score(pattern, scene):
    wanted = requested(scene)
    try:
        actual = parse(pattern)
    except ValueError as exc:
        return {"valid": False, "error": str(exc), "exact_turns": 0, "prefix": 0, "passed": False}
    reference, output = replay(wanted), replay(actual)
    matches = [ref == result for ref, result in zip(reference[1:], output[1:])]
    counts = list(map(len, output))
    return {
        "valid": True,
        "missing": len(wanted - actual),
        "extra": len(actual - wanted),
        "exact_turns": sum(matches),
        "prefix": matches.index(False) if False in matches else TURNS,
        "peak": max(counts),
        "peak_turn": counts.index(max(counts)),
        "end": counts[-1],
        "passed": wanted == actual and all(matches),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=("pinwheel", "acorn"))
    parser.add_argument("seed", nargs="?", type=Path, help="Text file with the model's reply")
    args = parser.parse_args()
    path = args.seed or HERE / f"{args.scene}.lif"
    result = score(path.read_text(encoding="utf-8"), args.scene)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["passed"] else 1)
