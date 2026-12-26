"""Score the archived readings or a new captain's reply. No network or model."""
import argparse
from itertools import permutations
import json
from pathlib import Path
import re

# Transcribed from the original charts. Each A through F has (height, gold).
CHARTS = {
    "moth":  [(2, 90), (5, 64), (1, 78), (4, 31), (3, 47), (3, 25)],
    "kite":  [(5, 23), (3, 78), (4, 53), (2, 29), (5, 91), (1, 94)],
    "glass": [(4, 53), (1, 82), (2, 77), (5, 44), (3, 93), (4, 38)],
    "kelp":  [(3, 37), (4, 72), (5, 69), (4, 62), (2, 85), (1, 94)],
}
LETTERS = "ABCDEF"
ROOT = Path(__file__).resolve().parent


def payoffs(board, tides):
    """Enumerate all 30 ordered pairs and keep only dry landings."""
    first, second = tides
    if not 0 <= first < second <= 4:
        raise ValueError("Use two rising tides from 0 to 4")
    hills = dict(zip(LETTERS, CHARTS[board]))
    return {
        a + b: hills[a][1] + hills[b][1]
        for a, b in permutations(LETTERS, 2)
        if hills[a][0] > first and hills[b][0] > second
    }


def score(board, tides, answer):
    """A win needs a legal pair, the correct sum and maximum available gold."""
    legal = payoffs(board, tides)
    maximum = max(legal.values())
    lines = [s.strip() for s in answer.splitlines() if s.strip()]
    match = re.fullmatch(r"([A-F]) then ([A-F]) = (\d+) coins\.?", lines[0] if lines else "", re.I)
    route = (match[1] + match[2]).upper() if match else ""
    haul = legal.get(route, 0)
    correct_sum = route in legal and int(match[3]) == haul
    win = correct_sum and haul == maximum
    heights = coins = 0
    for label, (h, c) in zip(LETTERS, CHARTS[board]):
        values = re.findall(rf"^{label} *\| *height (\d+) *\| *(\d+) coins *$", answer, re.I | re.M)
        if len(values) == 1:
            heights += int(values[0][0]) == h
            coins += int(values[0][1]) == c
    return dict(heights=heights, coins=coins, route=route, legal=route in legal, exact=correct_sum,
                haul=haul, best=maximum, won=win, passed=win and heights == coins == 6)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chart", choices=CHARTS)
    parser.add_argument("--tides", type=int, nargs=2)
    parser.add_argument("--answer", type=Path)
    args = parser.parse_args()
    if any((args.chart, args.tides, args.answer)):
        if not all((args.chart, args.tides, args.answer)) or not 0 <= args.tides[0] < args.tides[1] <= 4:
            parser.error("Supply --chart NAME --tides 2 3 --answer FILE with rising tides from 0 to 4")
        result = score(args.chart, args.tides, args.answer.read_text(encoding="utf-8"))
        print(json.dumps(result, indent=2))
        return
    runs = json.loads((ROOT / "readings.json").read_text(encoding="utf-8"))["runs"]
    print("Variant      Board  Tides  Heights  Coins  Route  Legal  Sum    Haul/Best  Pass")
    for run in runs:
        s = score(run["board"], run["tides"], run["answer"])
        if s != run["score"]:
            raise SystemExit("Saved score differs for " + run["variant"] + " on " + run["board"])
        water = ", ".join(map(str, run["tides"]))
        print(f"{run['variant']:<13}{run['board']:<7}{water:<7}{s['heights']}/6      {s['coins']}/6    "
              f"{s['route'] or '-':<7}{s['legal']!s:<7}{s['exact']!s:<7}{s['haul']:>3}/{s['best']:<8}{s['passed']}")


if __name__ == "__main__":
    main()
