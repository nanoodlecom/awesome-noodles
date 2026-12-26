"""Compare saved replies to the two exercises, without a provider or SDK."""

import hashlib
from itertools import zip_longest
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent


def events(beats):
    """One event per onset. A dash sustains the previous onset."""
    result = []
    for beat in beats:
        if beat == "-" and result:
            result[-1][1] += 1
        else:
            result.append([beat, 1])
    return result


def score(bars, text):
    """All comparisons are positional within each bar. Penalize extras too."""
    actual = []
    for n, line in enumerate(text.strip().splitlines(), 1):
        match = re.fullmatch(rf"Bar {n}\s*\|\s*(.+)", line.strip())
        if not match or not re.fullmatch(r"(?:[A-G][45]|\?)(?:\s+(?:[A-G][45]|\?|-))*", match[1]):
            actual = []  # A refusal or malformed chart cannot be played.
            break
        actual.append(match[1])
    pitch = duration = pair = notes = beat = ticks = exact = 0
    for wanted, got in zip_longest(bars, actual, fillvalue=""):
        key, row = wanted.split(), got.split()
        ke, revents = events(key), events(row)
        notes += max(len(ke), len(revents))
        ticks += max(len(key), len(row))
        exact += key == row
        beat += sum(a == b for a, b in zip(key, row))
        for (p, d), (q, t) in zip(ke, revents):
            pitch += p == q
            duration += d == t
            pair += p == q and d == t
    return {
        "pitch": f"{pitch}/{notes}",
        "duration": f"{duration}/{notes}",
        "both": f"{pair}/{notes}",
        "beat": f"{beat}/{ticks}",
        "bar": f"{exact}/{max(len(bars), len(actual))}",
    }


def main():
    keys = json.loads((HERE / "key.json").read_text())
    for name, item in keys.items():
        image = (HERE / (name + ".png")).read_bytes()
        if hashlib.sha256(image).hexdigest() != item["sha256"]:
            raise ValueError(f"Different fixture: {name}")
    for trial in json.loads((HERE / "readings.json").read_text()):
        result = score(keys[trial["sample"]]["bars"], trial["reply"])
        print(trial["name"], trial["sample"], result)
        if result != trial["measured"]:
            raise ValueError(f"Stale scores for {trial['name']}")


if __name__ == "__main__":
    main()
