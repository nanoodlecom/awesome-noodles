"""Check saved responses, or pass a chart name and a new step-surveyor.txt file."""
import argparse
import json
import re
from decimal import Decimal
from pathlib import Path

# Ground truth for the original drawings, from string six to string one.
# In a shape X means mute and 0 means open. In a fingering - means unlabeled.
CHARTS = {
    "amber": ("X21202", "-213-4"),
    "indigo": ("XX0230", "------"),
    "rose": ("320003", "21---3"),
    "ink": ("X02030", "------"),
    "fern": ("XX0232", "---132"),
}
STRINGS = ("6 low E", "5 A", "4 D", "3 G", "2 B", "1 high E")
FINGERS = {"index": "1", "middle": "2", "ring": "3", "little": "4", "pinky": "4"}


def score(chart, answer):
    shape, hand = CHARTS[chart]
    lines = [line.strip() for line in answer.splitlines() if line.strip()]
    actions = fingers = extras = 0
    for i, string in enumerate(STRINGS):
        row = lines[i] if i < len(lines) else ""
        match = re.fullmatch(
            rf"{string}\s*[-–—]\s*(mute|open|fret ([1-9][0-9]*))"
            r"(?:,?\s+(index|middle|ring|little|pinky)(?: finger)?)?\.?", row, re.I
        )
        if not match:
            continue
        action, fret, finger = match.groups()
        mark = fret or ("X" if action.lower() == "mute" else "0")
        actions += mark == shape[i]
        if finger:
            fingers += FINGERS[finger.lower()] == hand[i]
            extras += hand[i] == "-"
    first = next(6 - i for i, mark in enumerate(shape) if mark != "X")
    start = len(lines) > 6 and lines[6].lower() == f"start on string {first}."
    return actions, int(start), fingers, extras


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chart", nargs="?", choices=CHARTS)
    parser.add_argument("reading", nargs="?", type=Path)
    args = parser.parse_args()
    if args.chart and not args.reading:
        parser.error("Supply the reader's text file after the chart name.")
    if args.chart:
        runs = [{"variant": "new", "chart": args.chart,
                 "answer": args.reading.read_text(encoding="utf-8")}]
    else:
        recorded = Path(__file__).with_name("readings.json").read_text(encoding="utf-8")
        runs = json.loads(recorded, parse_float=Decimal)["runs"]

    print("Variant  Diagram   Strings  Start  Fingers  Extra labels  USD")
    for run in runs:
        chart = run["chart"]
        actions, start, fingers, extras = score(chart, run["answer"])
        total = len(CHARTS[chart][1].replace("-", ""))
        labels = f"{fingers}/{total}" if total else "-"
        price = f"{run['usd']:.10f}" if "usd" in run else "-"
        print(f"{run['variant']:<9}{chart:<10}{actions}/6      {start}/1    "
              f"{labels:<9}{extras}             {price}")
        if args.chart and (actions, start, fingers, extras) != (6, 1, total, 0):
            raise SystemExit("Check the six lines, printed fingers and first string against the drawing.")


if __name__ == "__main__":
    main()
