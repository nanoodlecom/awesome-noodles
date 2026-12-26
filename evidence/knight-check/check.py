"""Score a Night Mail reply with an independent shortest-path search.

Uses Python 3.11 or newer and the standard library. No API calls.
"""

import argparse
from collections import deque
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SQUARES = tuple(c + r for c in "ABCDEF" for r in "123456")
TESTS = ("openings", "your_path", "your_length", "best_path", "best_length", "extra")


def linked(a, b):
    # A product of 2 allows exactly the two integer offsets (1, 2) and (2, 1).
    return abs((ord(a[0]) - ord(b[0])) * (ord(a[1]) - ord(b[1]))) == 2


def oracle(course):
    """Run a single breadth-first search back from the finish."""
    start, finish, first = (course[k] for k in ("start", "finish", "first"))
    walls = set(course["blocked"])
    if not ({start, finish, first} | walls).issubset(SQUARES):
        raise ValueError("Expected squares A1 through F6.")
    if start == finish or {start, finish} & walls:
        raise ValueError("Choose different, unblocked start and finish squares.")
    board = set(SQUARES) - walls
    edges = {u: {v for v in board if linked(u, v)} for u in board}
    distance = {finish: 0}
    queue = deque([finish])
    while queue:
        u = queue.popleft()
        for v in edges[u] - distance.keys():
            distance[v] = distance[u] + 1
            queue.append(v)
    best = distance.get(start, "NONE")
    if first not in edges[start]:
        yours = "ILLEGAL"
    elif first not in distance:
        yours = "NONE"
    else:
        yours = 1 + distance[first]
    extra = str(yours - best) if isinstance(yours, int) else "-"
    return {"open": sorted(edges[start]), "you": yours, "best": best, "extra": extra}


def evaluate(course, reply):
    """Grade all legal ties, including a forced route that revisits the start."""
    key = oracle(course)
    marks = dict.fromkeys(TESTS, False)
    lines = [row.split() for row in (reply or "").strip().splitlines()]
    if len(lines) == 4 and [row[:1] for row in lines] == [["OPEN"], ["YOU"], ["BEST"], ["EXTRA"]]:
        marks["openings"] = sorted(lines[0][1:]) == (key["open"] or ["NONE"])
        for i, name, label in ((1, "you", "your"), (2, "best", "best")):
            expected = key[name]
            row = lines[i][1:]
            if isinstance(expected, str):
                # An impossible trip must be labeled instead of getting a fictitious path.
                path = length = row == [expected]
            else:
                route = row[1:]
                path = (
                    len(route) >= 2
                    and route[0] == course["start"]
                    and route[-1] == course["finish"]
                    and (i != 1 or route[1] == course["first"])
                    and all(p in SQUARES and p not in course["blocked"] for p in route)
                    and all(linked(a, b) for a, b in zip(route, route[1:]))
                )
                length = path and row[0] == str(len(route) - 1) == str(expected)
            marks[label + "_path"] = path
            marks[label + "_length"] = length
        marks["extra"] = lines[3][1:] == [key["extra"]]
    return {"score": sum(marks.values()), "checks": marks, "expected": key}


def main():
    data = json.loads((HERE / "trials.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", nargs="?", choices=sorted(data["courses"]))
    parser.add_argument("reply", nargs="?", type=Path)
    args = parser.parse_args()
    if args.reply:
        result = evaluate(data["courses"][args.course], args.reply.read_text(encoding="utf-8"))
        print(json.dumps(result, indent=2))
        return int(result["score"] != len(TESTS))
    changed = False
    for trial in data["trials"]:
        if args.course and args.course != trial["course"]:
            continue
        result = evaluate(data["courses"][trial["course"]], trial["reply"])
        missing = [k for k, passed in result["checks"].items() if not passed]
        print(trial["course"], trial["model"], f"{result['score']}/{len(TESTS)}", *missing)
        if result != trial["measurement"]:
            changed = True
            print("Saved measurement differs from the replay.")
    return int(changed)


if __name__ == "__main__":
    raise SystemExit(main())
