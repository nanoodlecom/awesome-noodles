"""Check a miniature cut list against its original scene. Uses only the standard library."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def match(pattern, row):
    fields = re.fullmatch(pattern, row.strip())
    if not fields:
        raise ValueError("Unexpected line " + row[:100])
    return fields.groups()


def layout(brief):
    """Compute exact miniature dimensions before placing individually rounded pieces."""
    _, scale, board, gap, _, *items = brief.strip().splitlines()
    divisor = int(match(r"Scale 1:([1-9]\d*)", scale)[0])
    bw, bh = map(int, match(r"Backdrop (\d+) x (\d+) mm", board))
    spacing = int(match(r"Gap (\d+) mm", gap)[0])
    pieces = []
    for row in items:
        letter, name, dimensions = map(str.strip, row.split("|"))
        w, h = (Fraction(n.strip()) * 10 / divisor for n in dimensions.split("x"))
        # For positive dimensions, floor(x + 1/2) rounds exact halves upward.
        pieces.append((letter, name, int(w + Fraction(1, 2)), int(h + Fraction(1, 2))))
    if not 2 <= len(pieces) <= 5 or [p[0] for p in pieces] != list("ABCDE"[:len(pieces)]):
        raise ValueError("Use 2–5 consecutive pieces starting with A")
    if min(bw, bh, *(min(w, h) for _, _, w, h in pieces)) < 1:
        raise ValueError("Every piece and the board need at least one millimetre on each side")
    width = sum(p[2] for p in pieces) + (len(pieces) - 1) * spacing
    height = max(p[3] for p in pieces)
    board = max(bw, width), max(bh, height)
    x = (board[0] - width) // 2
    placed = []
    for letter, name, w, h in pieces:
        placed.append((letter, name, w, h, x))
        x += w + spacing
    return placed, (width, height, *board), "KEEP" if board == (bw, bh) else "ENLARGE"


def read_list(answer):
    *rows, need, board, decision = [s.strip() for s in answer.splitlines() if s.strip()]
    pieces, labeled = [], 0
    for row in rows:
        letter, name, size, edge = map(str.strip, row.split("|"))
        w, h = map(int, match(r"(\d+)\s*[x×]\s*(\d+) mm", size))
        # A bare offset still counts toward numeric accuracy. Record separately
        # whether a reader can tell what that measurement means.
        x = int(match(r"(?:left )?(\d+) mm", edge)[0])
        labeled += edge.startswith("left ")
        pieces.append((letter, name, w, h, x))
    sizes = tuple(int(d) for tag, line in (("NEED", need), ("BOARD", board))
                  for d in match(tag + r" (\d+)\s*[x×]\s*(\d+) mm", line))
    return pieces, sizes, decision, labeled


def score(brief, answer):
    target, dims, decision = layout(brief)
    try:
        drawn, sizes, fit, labeled = read_list(answer)
    except ValueError:
        return {"pass": False, "error": "Missing or malformed cut list"}
    if [row[:2] for row in drawn] != [row[:2] for row in target]:
        return {"pass": False, "error": "Wrong item count, order or names"}
    cuts = [abs(a[i] - b[i]) for a, b in zip(target, drawn) for i in (2, 3)]
    starts = [abs(a[4] - b[4]) for a, b in zip(target, drawn)]
    backing = [abs(a - b) for a, b in zip(dims, sizes)]
    error = max(cuts + starts + backing)
    return {"cuts": cuts.count(0), "starts": starts.count(0), "backdrop": backing.count(0),
            "labeledStarts": labeled,
            "correctDecision": fit == decision, "maxErrorMm": error,
            "pass": not error and fit == decision}


def height_error(brief, bounds):
    """Supplementary art check from manually marked pixel tops and bottoms."""
    pieces, _, _ = layout(brief)
    heights = [p[3] for p in pieces]
    tallest = heights.index(max(heights))
    pixels = [bottom - top for top, bottom in bounds]
    if len(pixels) != len(pieces) or min(pixels) <= 0:
        raise ValueError("Mark a visible extent for each piece")
    errors = [abs(h / heights[tallest] - p / pixels[tallest])
              for i, (h, p) in enumerate(zip(heights, pixels)) if i != tallest]
    return round(100 * sum(errors) / len(errors), 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, metavar="FILE",
                        help="Optional pair of files containing a scene brief and its cut list")
    args = parser.parse_args()
    if args.files:
        if len(args.files) != 2:
            parser.error("Give a brief file and a cut list file")
        result = score(*(p.read_text(encoding="utf-8") for p in args.files))
        print(result)
        return 0 if result["pass"] else 1
    for row in json.loads((HERE / "trials.json").read_text(encoding="utf-8")):
        brief = (HERE / row["brief"]).read_text(encoding="utf-8")
        actual = score(brief, row["answer"])
        art = row["art"]
        if sha256((HERE / art["file"]).read_bytes()).hexdigest() != art["sha256"]:
            raise SystemExit("Changed picture for " + row["trial"])
        if art["boundsPx"]:
            actual["heightErrorPoints"] = height_error(brief, art["boundsPx"])
        print(row["trial"], actual)
        if actual != row["score"]:
            raise SystemExit("Recorded score changed for " + row["trial"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
