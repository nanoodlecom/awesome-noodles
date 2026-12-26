"""Check the saved trial ledger and recipe measurements without making model calls."""

import argparse
from collections import Counter
import csv
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parents[1]
signature = runpy.run_path(str(HERE.parent / "recheck.py"))["signature"]
UNIT = Decimal("0.0000000001")
COLUMNS = ("workflow trial selected_graph status model_steps completed_steps outputs empty_outputs "
           "warnings reported_usd price_exact trial_sha256 executable_sha256").split()
# Each recipe keeps its own measured results, including the unsuccessful attempts.
SCORES = {
    "barcode-check": ("trials", "runs", "usd"),
    "caption-the-clip": ("trials", "runs", "costUsd"),
    "clock-check": ("readings", "runs", "costUsd"),
    "constellation-check": ("trials", None, "paidUSD"),
    "contour-check": ("readings", "runs", "usd"),
    "float-check": ("trials", "runs", "costUsd"),
    "focus-check": ("scores", None, "cost_usd"),
    "knight-check": ("trials", "trials", "costUsd"),
    "lens-check": ("scores", None, None),
    "morse-check": ("trials", "runs", "usd"),
    "one-photo-whole-campaign": ("scores", "runs", "cost_usd"),
    "reframe-the-clip": ("trials", "runs", "cost_usd"),
    "scale-check": ("trials", None, "meteredUsd"),
}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def prices(slug):
    name, key, field = SCORES[slug]
    data = json.loads((EVIDENCE / slug / (name + ".json")).read_bytes(), parse_float=Decimal)
    if slug == "lens-check":
        return ([data["one_photo_usd"]] * len(data["trials"])
                + list(data["blind_reading_costs_usd"].values()))
    trials = data[key] if key else data
    if slug == "caption-the-clip":
        trials = trials + [data["overlap"]]
    # The two local focus controls did not make a model request.
    return [Decimal(t[field]) for t in trials if slug != "focus-check" or t[field] != 0]


def model_steps(graph):
    return sorted([n["id"], n["type"], n["fields"]["model"]] for n in graph["nodes"]
                  if n.get("fields", {}).get("model"))


def describe(steps):
    return ",".join(f"{node}={model}" for node, _, model in steps)


def output_status(count, empty):
    if count == empty:
        return "empty"
    return "partial" if empty else "complete"


def extract(folder, slug, selected):
    """Reduce a local trial to the public ledger fields, omitting inputs and replies."""
    require(re.fullmatch(r"[a-z0-9-]+", folder.name), slug + " has an unexpected trial label")
    reservation = json.loads((folder / "reservation.json").read_bytes())
    raw = (folder / "graph.json").read_bytes()
    graph = json.loads(raw)
    steps = model_steps(graph)
    digest = signature(graph)
    require(reservation["slug"] == slug and reservation["sha256"] == sha256(raw).hexdigest()
            and steps == sorted(reservation["paid"]), slug + " reservation and graph differ")
    report = json.loads((folder / "report.json").read_bytes(), parse_float=Decimal)
    completed = [report["nodes"][node] for node, _, _ in steps
                 if report["nodes"].get(node, {}).get("status") == "done"]
    outputs = list(report["outputs"].values())
    empty = sum(not v or isinstance(v, str) and not v.strip() for v in outputs)
    failed = reservation["returncode"] or report["errors"] or report["runError"] or len(completed) != len(steps)
    status = "failed" if failed else output_status(len(outputs), empty)
    cost = report["costUsd"]
    exact = report["costExact"] and cost is not None and all(n["costUsd"] is not None for n in completed)
    if exact:
        # The runner passes JSON numbers through floating-point arithmetic.
        # Compare both USD totals at ten decimal places.
        subtotal = sum(n["costUsd"] for n in completed)
        require(Decimal(subtotal).quantize(UNIT) == Decimal(cost).quantize(UNIT), slug + " step costs differ")
    values = [slug, folder.name, "yes" if digest == selected else "no", status, describe(steps),
              len(completed), len(outputs), empty, len(report["warnings"]),
              "" if cost is None else f"{cost:.10f}", "yes" if exact else "no", sha256(raw).hexdigest(), digest]
    return dict(zip(COLUMNS, map(str, values), strict=True))


def check(current, runs):
    with (HERE / "trials.tsv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        rows = list(reader)
        require(reader.fieldnames == COLUMNS, "Unexpected ledger columns")
    require({r["workflow"] for r in rows} == SCORES.keys(), "Check the set of measured workflows")
    require(Counter(r["status"] for r in rows) == {"complete": 76, "partial": 4, "empty": 1},
            "Check the trial outcomes")
    changed = []
    print("Workflow                   Trials  Selected  Steps   Reported USD")
    for slug in SCORES:
        trials = [r for r in rows if r["workflow"] == slug]
        require(len({r["trial"] for r in trials}) == len(trials), slug + " repeated trial")
        selected = [r for r in trials if r["selected_graph"] == "yes"]
        require(len(selected) >= 2 and all(r["status"] == "complete" for r in selected),
                slug + " missing complete trials of the selected recipe")
        digest = selected[0]["executable_sha256"]
        for r in trials:
            require(all(re.fullmatch("[0-9a-f]{64}", r[k]) for k in ("trial_sha256", "executable_sha256")),
                    slug + " invalid fingerprint")
            require(r["selected_graph"] == ("yes" if r["executable_sha256"] == digest else "no"),
                    slug + " inconsistent selection")
            steps = r["model_steps"].split(",")
            require(int(r["completed_steps"]) == len(steps) and
                    all(re.fullmatch(r"[a-z0-9_-]+=[a-z0-9./_-]+", s) for s in steps), slug + " model steps")
            count, empty = int(r["outputs"]), int(r["empty_outputs"])
            require(0 <= empty <= count and r["status"] == output_status(count, empty), slug + " output count")
            require(r["price_exact"] == "yes" and re.fullmatch(r"\d+\.\d{10}", r["reported_usd"]),
                    slug + " check exact pricing")
        costs = [Decimal(r["reported_usd"]) for r in trials]
        require(Counter(costs) == Counter(prices(slug)), slug + " differs from the published measurements")
        if runs:
            source = sorted((runs / slug).glob("*/reservation.json"))
            require([extract(p.parent, slug, digest) for p in source] == trials, slug + " local trials differ")
        path = EVIDENCE.parent / "graphs" / (slug + ".noodle-graph.json")
        graph = json.loads(path.read_bytes()) if path.exists() else None
        if not graph or signature(graph) != digest:
            changed.append(slug)
        else:
            require(all(describe(model_steps(graph)) == r["model_steps"] for r in selected),
                    slug + " selected model steps differ")
        done = sum(int(r["completed_steps"]) for r in trials)
        print(f"{slug:<26}{len(trials):>7}{len(selected):>10}{done:>7}{sum(costs):>15.10f}")
    steps = sum(int(r["completed_steps"]) for r in rows)
    total = sum(Decimal(r["reported_usd"]) for r in rows)
    require(steps == 130 and total == Decimal("0.4201806220"), "Check metered step and USD totals")
    print(f"{len(rows)} trials, {steps} completed model steps, USD {total} reported.")
    selected = [r for r in rows if r["selected_graph"] == "yes"]
    print(f"Selected graphs covered by {len(selected)} complete trials, "
          f"USD {sum(Decimal(r['reported_usd']) for r in selected):.10f} reported.")
    print(f"{len(SCORES) - len(changed)}/{len(SCORES)} current recipes match the selected executable graphs.")
    if changed:
        print("Changed or missing recipes:", ", ".join(changed))
        require(not current, "Current recipes differ from the historical evidence")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current", action="store_true", help="Require all current recipes to match this release")
    parser.add_argument("--runs", type=Path, help="Also reconcile local metered trial folders, grouped by workflow")
    args = parser.parse_args()
    check(args.current, args.runs)
