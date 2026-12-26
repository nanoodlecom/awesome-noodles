"""Re-score the first line of the actual replies against the animation cues.

Optional: python score.py reef PEAR CHILI PEAR PLUM
"""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The codes supplied to make_clip.py. These stay outside the workflow.
BEATS = {"orbit": "OO M AH EE", "reef": "EE AH EE OO", "eclipse": "X X X X"}
ALT = {"OO": "PLUM", "M": "SAGE", "EE": "PEAR", "AH": "CHILI"}


def key(clip):
    tokens = BEATS[clip].split()
    mapping = ALT if clip == "reef" else {"X": "?"}
    return [mapping.get(token, token) for token in tokens]


def hits(clip, guesses):
    if len(guesses) != 4:
        return 0
    return sum(a == b for a, b in zip(key(clip), guesses))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", nargs="?", choices=sorted(BEATS))
    parser.add_argument("guesses", nargs="*")
    args = parser.parse_args()
    if args.clip:
        if len(args.guesses) != 4:
            parser.error("supply exactly four labels")
        print(f"{hits(args.clip, args.guesses)}/4. Key {' '.join(key(args.clip))}.")
        return
    records = json.loads((HERE / "trials.json").read_text())
    for clip, digest in records["clips"].items():
        if hashlib.sha256((HERE / f"{clip}.mp4").read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Changed movie: {clip}")
    for run in records["runs"]:
        clip = run["clip"]
        guess = run["reply"].partition("\n")[0].split()
        count = hits(clip, guess)
        metric = "passes on covered beats" if clip == "eclipse" else "labels correct"
        print(f'{run["model"]} {clip} --- {count}/4 {metric}, USD {run["costUsd"]}')
        if count != run["matches"]:
            raise SystemExit("Score mismatch")


if __name__ == "__main__":
    main()
