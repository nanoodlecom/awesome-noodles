"""Check the saved clock puzzles or one fresh response. No model calls."""
import argparse
import json
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
CASES = {
    # Two independent dials and the number of minutes to walk.
    "gold": ("11:47", "12:05", 16),
    "mint": ("3:05", "3:35", 34),
    "cherry": ("8:17", "8:42", 25),
}


def minutes(reading):
    hour, minute = map(int, reading.split(":"))
    return hour % 12 * 60 + minute


def distance(a, b, period):
    return min((a - b) % period, (b - a) % period)


def read_clock(line, label):
    match = re.fullmatch(label + r"\s+(0?[1-9]|1[012]):([0-5]\d)", line, re.I)
    if match:
        return minutes(":".join(match.groups()))


def error(answer, target):
    """The hand errors implied by a time, independent of the other clock."""
    if answer is None:
        return None
    dial = distance(answer, target, 720)
    return {
        "minutes": dial,
        "hour_digit_correct": answer // 60 == target // 60,
        "short_degrees": dial / 2,
        "long_degrees": 6 * distance(answer, target, 60),
    }


def expected(case, walk=None):
    start, finish, default = CASES[case]
    walk = default if walk is None else walk
    gap = (minutes(finish) - minutes(start)) % 720
    margin = gap - walk
    result = "Exactly on time"
    if margin:
        result = ("Early" if margin > 0 else "Late") + f" by {abs(margin)} min"
    return [f"Now {start}", f"Train {finish}", f"Gap {gap} min", f"Walk {walk} min", result]


def score(case, output, walk=None):
    lines = [" ".join(line.split()).rstrip(".") for line in output.splitlines() if line.strip()]
    lines += [""] * max(0, 5 - len(lines))
    gold = expected(case, walk)
    hands = [error(read_clock(lines[i], label), minutes(CASES[case][i]))
             for i, label in enumerate(("Now", "Train"))]
    ok = [h is not None and h["minutes"] == 0 for h in hands]
    gap, walk_ok, margin = [lines[i].lower() == gold[i].lower() for i in (2, 3, 4)]
    return {
        "now": hands[0], "train": hands[1], "exact_faces": sum(ok),
        "gap": gap, "walk": walk_ok, "margin": margin,
        "pass": all(ok) and gap and walk_ok and margin,
    }


def check_dial(path, reading):
    """Measure hand directions directly from the supplied artwork, in two rings."""
    from PIL import Image

    with Image.open(path) as frame:
        assert frame.size == (640, 640), path
        pixels = frame.convert("RGB")
    for label, inner, outer, angle in (
        ("hour", 135, 155, minutes(reading) / 2),
        ("minute", 195, 230, (minutes(reading) % 60) * 6),
    ):
        sx = sy = 0
        count = 0
        for y in range(320 - outer, 320 + outer):
            for x in range(320 - outer, 320 + outer):
                dx, dy = x + 0.5 - 320, 320 - (y + 0.5)
                if not inner**2 <= dx*dx + dy*dy <= outer**2:
                    continue
                r, g, b = pixels.getpixel((x, y))
                wanted = max(r, g, b) < 110 if label == "hour" else r > 145 and r > 1.9 * max(g, b)
                if wanted:
                    sx += dx
                    sy += dy
                    count += 1
        seen = math.degrees(math.atan2(sx, sy))
        delta = distance(seen, angle, 360)
        print(f"{path.name} {label} tip error {delta:.2f}°")
        if count < 50 or delta > 0.5:
            raise ValueError(f"Check the {label} hand in {path.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pixels", action="store_true", help="verify the input drawings with Pillow")
    parser.add_argument("--walk", type=int, help="replace the walk time when checking a new result")
    parser.add_argument("case", nargs="?", choices=CASES)
    parser.add_argument("answer", nargs="?", type=Path)
    args = parser.parse_args()
    if (args.case is None) != (args.answer is None) or (args.walk is not None and not args.case):
        parser.error("Give both a case and an answer file to score a new reading")
    if args.pixels:
        for case, (start, finish, _) in CASES.items():
            check_dial(HERE / f"{case}-now.png", start)
            check_dial(HERE / f"{case}-train.png", finish)
    if args.answer:
        result = score(args.case, args.answer.read_text(encoding="utf-8"), args.walk)
        print(json.dumps(result, indent=2))
        return
    data = json.loads((HERE / "readings.json").read_text(encoding="utf-8"))
    for row in data["runs"]:
        result = score(row["case"], row["answer"], row.get("walk"))
        if result != row["score"]:
            raise ValueError("Stored scores disagree with " + row["variant"] + " " + row["case"])
        errors = [result[k]["minutes"] if result[k] else "?" for k in ("now", "train")]
        status = "pass" if result["pass"] else "miss"
        print(row["variant"], row["case"], row.get("walk", CASES[row["case"]][2]),
              "minute errors", *errors, status)


if __name__ == "__main__":
    main()
