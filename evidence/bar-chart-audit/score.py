"""Compare model answers to chart text transcribed by hand and the source files."""
from collections import Counter
from decimal import Decimal
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
CASES = {
    "coffee": {
        "Title": "Sunday orders", "Unit": "cups", "Espresso": "27", "Latte": "86",
        "Mocha": "19", "Flat white": "?", "Cold brew": "84", "Filter": "44",
    },
    "seats": {
        "Title": "Seats filled", "Unit": "%", "Sky loft": "91.5", "Dock 4": "75.0",
        "Studio": "68.2", "Courtyard": "61.9", "North hall": "44.6",
    },
    "depot": {
        "Title": "Packing line", "Unit": "kits", "Bay 1": "1,024", "Bay 2": "967",
        "Bay 5": "1,180", "Bay 10": "1,109",
    },
}
HEADER = ("Action", "Item", "Chart", "Source")


def number(text):
    if re.fullmatch(r"(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?", text):
        return Decimal(text.replace(",", ""))
    return text


def expected(case):
    rows = (HERE / f"{case}.txt").read_text(encoding="utf-8").splitlines()
    source = dict(row.split(": ", 1) for row in rows)
    assert len(source) == len(rows)
    chart = CASES[case]
    truth = Counter()
    for label in source.keys() | chart.keys():
        value = number(chart.get(label, "-"))
        target = number(source.get(label, "-"))
        if label not in source:
            action = "EXTRA"
        elif label not in chart:
            action = "ADD"
        elif value == "?":
            action = "CHECK"
        else:
            action = "OK" if value == target else "FIX"
        truth[action, label, value, target] += 1
    return truth


def parse(answer):
    lines = [tuple(s.strip() for s in line.split("|")) for line in answer.splitlines() if line.strip()]
    if not lines or lines.pop(0) != HEADER:
        raise ValueError("Expected the Action | Item | Chart | Source header")
    return Counter((action, label, number(seen), number(target)) for action, label, seen, target in lines)


def score(case, answer):
    truth = expected(case)
    rows = parse(answer)
    matched = truth & rows

    def alerts(items):
        return sum(n for row, n in items.items() if row[0] != "OK")

    return {
        "correct": matched.total(), "expected": truth.total(), "unexpected": (rows - truth).total(),
        "true_alerts": alerts(matched), "missed_alerts": alerts(truth - rows), "false_alerts": alerts(rows - truth),
    }


if __name__ == "__main__":
    trials = json.loads((HERE / "trials.json").read_text(encoding="utf-8"))
    for run in trials["runs"]:
        result = score(run["case"], run["result"])
        print(
            f"{run['case']:<7} {run['variant']:<7} "
            f"{result['correct']}/{result['expected']} rows, "
            f"{result['unexpected']} unexpected rows, "
            f"{result['true_alerts']} correct alerts, "
            f"{result['missed_alerts']} missed, "
            f"{result['false_alerts']} incorrect or incomplete"
        )
