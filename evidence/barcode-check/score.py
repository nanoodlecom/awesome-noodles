"""Score the saved shelf label reports. Pass --scan to decode the sample bars in OpenCV."""

import argparse
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADER = ("Product", "Printed", "Stock", "Scan", "Action")

# Product, visible text (spaces removed), payload, bar-only rectangle (x1, y1, x2, y2).
# The paper exercise withholds all scanner readings from the workflow.
LABELS = {
    "soap": [
        ("Mint Soap", "004927138600", "004927138600", (48, 153, 532, 323)),
        ("Oat Soap", "004927318846", "004927138846", (606, 153, 1090, 323)),
        ("Clay Soap", "004927139027", "004927138600", (48, 551, 532, 721)),
        ("Pine Soap", "004927138846", "004927138846", (606, 551, 1090, 721)),
    ],
    "paper": [
        ("Dot Pad", "018000605620", "018000605620", (301, 34, 785, 196)),
        ("Grid Pad", "?", "018000605798", (301, 293, 785, 455)),
        ("Line Pad", "018000605620", "018000605620", (301, 552, 785, 714)),
    ],
    "tea": [
        ("Green Tea", "028365015040", "028365015040", (13, 153, 497, 337)),
        ("Red Tea", "028365015224", "028365015224", (501, 153, 985, 337)),
        ("Black Tea", "028365015682", "028365015682", (989, 153, 1473, 337)),
    ],
}


def read_bars():
    """Independent decoder for these known rectangles, separate from the workflow."""
    import cv2
    import numpy as np

    reader = cv2.barcode_BarcodeDetector()
    for case, labels in LABELS.items():
        photo = cv2.imread(str(ROOT / f"{case}.png"), cv2.IMREAD_GRAYSCALE)
        for name, _, payload, (x1, y1, x2, y2) in labels:
            box = np.array([[[x1, y2], [x1, y1], [x2, y1], [x2, y2]]], dtype=np.float32)
            ok, values, kinds = reader.decodeWithType(photo, box)
            if not ok or list(kinds) != ["UPC_A"] or list(values) != [payload]:
                raise ValueError(f"{name} expected {payload}, got {values}")
            print(f"{case:<6} {name:<11} {values[0]}")


def action(printed, stock, scan):
    if printed == "?":
        return "READ AGAIN"
    if scan not in ("-", stock):
        return "RESCAN" if printed == stock else "CHECK BOTH"
    if printed != stock:
        return "FIX PRINT"
    return "PRINT OK" if scan == "-" else "MATCH"


def columns(text):
    return [tuple(part.strip() for part in row.split("|"))
            for row in text.splitlines() if row.strip()]


def expected(case):
    header, *rows = columns((ROOT / f"{case}.txt").read_text(encoding="utf-8"))
    stock_list = {name: (stock, scan) for name, stock, scan in rows}
    if header != ("Product", "Stock", "Scan") or len(stock_list) != len(rows):
        raise ValueError(f"Invalid stock list for {case}")
    truth = []
    for name, printed, payload, _ in LABELS[case]:
        stock, scan = stock_list.pop(name)
        if scan != ("-" if case == "paper" else payload):
            raise ValueError(f"Unexpected scanner data for {name}")
        truth.append((name, printed, stock, scan, action(printed, stock, scan)))
    if stock_list:
        raise ValueError(f"Unexpected products in {case}")
    return truth


def score(case, result):
    truth = expected(case)
    rows = columns(result)
    header_ok = bool(rows) and rows[0] == HEADER
    if header_ok:
        rows.pop(0)
    exact = (Counter(truth) & Counter(rows)).total()
    complete = [row for row in rows if len(row) == 5]

    def count(column):
        known = Counter((row[0], row[column]) for row in truth)
        actual = Counter((row[0], row[column]) for row in complete)
        return (known & actual).total()

    def alerts(records):
        return Counter(row[0] for row in records if row[4] not in ("MATCH", "PRINT OK"))

    missed = (alerts(truth) - alerts(complete)).total()
    false = (alerts(complete) - alerts(truth)).total()
    scans = {row[0]: row[3] for row in truth}
    invented = sum(row[3] != "-" and row[3] != scans.get(row[0]) for row in complete)
    return {
        "rows": exact, "expected": len(truth), "extras": len(rows) - exact,
        "printed": count(1), "actions": count(4), "missed": missed, "false": false,
        "invented_scans": invented, "pass": header_ok and exact == len(rows) == len(truth),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="store_true", help="Also check bar pixels with OpenCV")
    args = parser.parse_args()
    if args.scan:
        read_bars()
    data = json.loads((ROOT / "trials.json").read_text(encoding="utf-8"))
    for run in data["runs"]:
        result = score(run["case"], run["output"])
        if result != run["score"]:
            raise ValueError(f"Score changed for {run['case']} {run['version']}")
        print(f"{run['case']:<6} {run['version']:<10} "
              f"{result['rows']}/{result['expected']} exact rows, "
              f"{result['actions']} correct actions, {result['missed']} missed, "
              f"{result['false']} false alerts, {result['invented_scans']} invented scans")


if __name__ == "__main__":
    main()
