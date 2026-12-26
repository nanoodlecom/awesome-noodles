"""Replay the 12 saved comparisons offline, without credentials or provider requests."""

import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def signature(graph):
    """Include stored defaults, prompts, models and wiring, independent of canvas layout."""
    data = {
        "nodes": {n["id"]: [n["type"], n.get("fields", {})] for n in graph["nodes"] if n["type"] != "comment"},
        "wires": sorted([l["from"]["node"], l["from"]["port"], l["to"]["node"], l["to"]["port"]]
                        for l in graph["links"]),
    }
    body = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("ascii")
    return hashlib.sha256(body).hexdigest()


def verify_log():
    groups = defaultdict(list)
    with (HERE / "trials.tsv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    for row in rows:
        groups[row["workflow"]].append(row)
    if len(groups) != 12 or len({(r["workflow"], r["trial"]) for r in rows}) != len(rows):
        raise ValueError("Missing workflow or repeated trial")
    if Counter(r["status"] for r in rows) != {"complete": 80, "rejected": 4, "partial": 2, "empty reply": 1}:
        raise ValueError("Check the trial outcomes")
    print("Workflow                 Trials   Same graph   Model steps   Reported USD")
    for slug, trials in groups.items():
        graph = json.loads((ROOT / "graphs" / (slug + ".noodle-graph.json")).read_text(encoding="utf-8"))
        digest = signature(graph)
        same = [r for r in trials if r["graph_sha256"] == digest and r["status"] == "complete"]
        if not any(r["purpose"] == "fresh input" for r in same):
            raise ValueError(f"{slug} no longer matches the graph used on a fresh input")
        completed = sum(int(r["completed_steps"]) for r in trials)
        price = sum(Decimal(r["reported_usd"] or "0") for r in trials)
        print(f"{slug:<24}{len(trials):>7}{len(same):>13}{completed:>14}{price:>15.10f}")
    steps = sum(int(r["completed_steps"]) for r in rows)
    reported = sum(Decimal(r["reported_usd"] or "0") for r in rows)
    if steps != 106 or reported != Decimal("0.4414111753"):
        raise ValueError("Check step counts or partial pricing in the trial log")
    print(f"Total {len(rows)} attempts, {steps} completed model steps, USD {reported} reported. Some audio costs are missing.")


def score_samples(ocr):
    # Reuse each recipe's own scorer, including its original failures and controls.
    def check(slug, script, *args):
        print(f"\n{slug}", *args, flush=True)
        subprocess.run([sys.executable, "-B", script, *args], check=True, cwd=HERE.parent / slug)

    for slug in ("bar-chart-audit", "fret-check", "sheet-music-check", "metro-map-audit", "read-my-lips"):
        check(slug, "score.py")
    check("clean-voice-rescue", "measure.py")
    cues = HERE.parent / "echo-check"
    clips = [str(f.relative_to(cues)) for pattern in ("trials/*", "*-countdown.wav", "*-echo.wav")
             for f in sorted(cues.glob(pattern)) if f.is_file()]
    check("echo-check", "measure.py", *clips)
    for scene in ("pinwheel", "acorn"):
        check("life-check", "check.py", scene)
    check("chladni-check", "measure.py", "--gold", "8", "plain.webp", "ripples.webp", "dust-bloom.webp", "repeat.webp")
    check("chladni-check", "measure.py", "6", "soft-signal.webp")
    check("kanizsa-check", "measure.py")
    check("kanizsa-check", "measure.py", "turned.png")
    with (HERE.parent / "rewrite-check/trials.csv").open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["file"]:
                check("rewrite-check", "measure.py", row["seed"], row["file"])
    os.environ.setdefault("OMP_THREAD_LIMIT", "1")
    check("anamorphosis-check", "check_samples.py", *(["--ocr"] if ocr else []))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger-only", action="store_true", help="Verify the trial log and graph fingerprints with Python alone")
    parser.add_argument("--ocr", action="store_true", help="Include the optional Tesseract English word check")
    args = parser.parse_args()
    verify_log()
    if not args.ledger_only:
        score_samples(args.ocr)
