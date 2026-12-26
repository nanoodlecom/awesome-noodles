"""Score trip cards against the two hand-authored maps. No API or model needed."""
from heapq import heappop, heappush
import json
from pathlib import Path
import re

LINES = {
    "ternhaven": {
        "A": "Bell Gull Clock Market Lime Beach".split(),
        "B": "Spire Cove Market Abbey Pier".split(),
        "C": "Reef Hill Cove Delta Kite".split(),
    },
    "night-orchard": {
        "1": "Pine Oak Forum Mill".split(),
        "2": "Lake Oak Cedar Rise Pond Gate".split(),
        "3": "Ferry Forum Port Pond Zoo".split(),
    },
}


def index_matches(network, text):
    """Read the two index layouts in the saved replies, allowing either direction."""
    expected = LINES[network]
    stations = {name for line in expected.values() for name in line}
    lines_for = {name: {key for key, line in expected.items() if name in line} for name in stations}
    changes = {name: trains for name, trains in lines_for.items() if len(trains) > 1}
    rows, header, transfers = text.partition("Transfers:")
    found = set()
    for row in rows.strip().splitlines():
        train, _, names = row.partition(":")
        if train in found or train not in expected:
            return False
        line = expected[train]
        if re.split(r"\s*(?:→|->)\s*", names.strip()) not in (line, line[::-1]):
            return False
        found.add(train)
    for row in re.split(r"[;\n]", transfers.strip()):
        tokens = re.findall(r"\w+", row)
        if not tokens or changes.pop(tokens[0], None) != set(tokens[1:]):
            return False
    return bool(header) and found == expected.keys() and not changes


def optimum(lines, start, end):
    """Minimum (transfers, stops) pair, counting a transfer at a shared stop only."""
    queue = [(0, 0, start, "")]
    seen = set()
    while queue:
        changes, stops, station, train = heappop(queue)
        if (station, train) in seen:
            continue
        seen.add((station, train))
        if station == end:
            return changes, stops
        for route, line in lines.items():
            if station in line:
                i = line.index(station)
                for j in (i - 1, i + 1):
                    if 0 <= j < len(line):
                        changed = train != "" and route != train
                        heappush(queue, (changes + changed, stops + 1, line[j], route))


def score(network, trip, card):
    lines = LINES[network]
    start, end = trip.split(" to ")
    best = optimum(lines, start, end)
    if best is None:
        # In the negative fixture the destination is missing from the drawing.
        return {"withheld": card.startswith("Unsure") and end in card and
                "toward" not in card.lower() and "→" not in card}
    rows = [r.strip() for r in card.splitlines() if r.strip()]
    if len(rows) < 2:
        return {"complete": False, "error": "missing route"}
    totals = re.fullmatch(r"(\d+) stops? · (\d+) transfers?", rows[-1])
    previous = start
    stops = correct = 0
    used = []
    for row in rows[:-1]:
        leg = re.fullmatch(r"Line (\w+) toward (\w+) \| (.+)", row)
        if not leg:
            return {"complete": False, "error": "leg format"}
        train, terminal, names = leg.groups()
        path = names.split(" → ")
        line = lines.get(train, [])
        if path[0] in line and len(path) >= 2:
            i = line.index(path[0])
            direction = line[i:] if terminal == line[-1] else line[:i+1][::-1]
            correct += (terminal == direction[-1] and path == direction[:len(path)]
                        and path[0] == previous and train not in used)
        used.append(train)
        previous = path[-1]
        stops += len(path) - 1
    legs = len(used)
    counts = bool(totals) and tuple(map(int, totals.groups())) == (stops, legs - 1)
    complete = correct == legs and previous == end and counts and best == (legs - 1, stops)
    return {"complete": complete, "legs": f"{correct}/{legs}", "counts": counts,
            "best": list(best), "reported": [legs - 1, stops]}


if __name__ == "__main__":
    for run in json.loads(Path(__file__).with_name("trips.json").read_text(encoding="utf-8")):
        result = score(run["map"], run["trip"], run["card"])
        if "index" in run:
            result["index"] = index_matches(run["map"], run["index"])
        print(run["trial"], result)
        success = result.get("complete", result.get("withheld")) and result.get("index", True)
        if success != run["pass"]:
            raise SystemExit("Unexpected score for " + run["trial"])
