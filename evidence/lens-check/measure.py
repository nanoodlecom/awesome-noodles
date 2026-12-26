"""Measure shared details and texture in the three lens cards. Requires Pillow."""
from pathlib import Path
import json
import re
import sys

from PIL import Image, ImageChops, ImageStat


def load(path):
    with Image.open(path) as img:
        if img.width != img.height:
            raise ValueError(f"{path} is not a square picture")
        return img.convert("RGB")


def crop_error(card, revealed, zoom):
    """Compare normalized crops to allow for separate JPEG encodes."""
    side = revealed.width
    pad = (side - side // zoom) // 2
    center = revealed.crop((pad, pad, side - pad, side - pad))
    size = (128, 128)
    target = center.resize(size, Image.Resampling.LANCZOS)
    guess = card.resize(size, Image.Resampling.LANCZOS)
    return sum(ImageStat.Stat(ImageChops.difference(target, guess)).mean) / 3


def texture(card):
    """Contrast range and share of high-contrast neighboring pixels."""
    gray = card.convert("L").resize((160, 160), Image.Resampling.LANCZOS)
    w, h = gray.size
    pixels = sorted(gray.tobytes())
    span = pixels[len(pixels) * 95 // 100] - pixels[len(pixels) * 5 // 100]
    edges = 0
    for dx, dy in ((0, 1), (1, 0)):
        prev = gray.crop((0, 0, w - dx, h - dy))
        curr = gray.crop((dx, dy, w, h))
        edges += sum(ImageChops.difference(prev, curr).histogram()[12:])
    return span, 100 * edges / ((w - 1) * h + (h - 1) * w)


def measure(close, hint, answer):
    close_error = crop_error(close, answer, 8)
    hint_error = crop_error(hint, answer, 2)
    span, edges = texture(close)
    return {
        "close_error": round(close_error, 3),
        "hint_error": round(hint_error, 3),
        "both_match": max(close_error, hint_error) <= 6,
        "close_span": span,
        "close_edge_pct": round(edges, 2),
        "texture_target": span >= 45 and edges >= 4,
    }


def guess_counts(trial):
    """Count recognizable object names, keeping missing replies separate."""
    names = set(trial["accepted_nouns"])
    pair = [trial["guesses"][name] for name in ("Mistral", "Ling")]
    if any(len(row) != 3 for row in pair):
        raise ValueError("Expected three guesses per player")
    matches, answers = [], []
    for replies in zip(*pair):
        replies = [s.casefold() for s in replies if s and s.strip()]
        answers.append(len(replies))
        matches.append(sum(bool(names.intersection(re.findall(r"[a-z]+", text))) for text in replies))
    return {"guesses_received": answers, "correct": matches,
            "progression_target": answers == [2, 2, 2] and matches[0] == 0
            and matches[1] >= 1 and matches[2] == 2}


def check_samples():
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / "scores.json").read_text(encoding="utf-8"))
    for trial in manifest["trials"]:
        name = trial["id"]
        imgs = [load(root / f"{name}-{s}.jpg") for s in (1, 2, 3)]
        if [im.width for im in imgs] != [512, 768, 1024]:
            raise ValueError(f"Unexpected card sizes for {name}")
        metrics = {**measure(*imgs), **guess_counts(trial)}
        print(name, json.dumps(metrics))
        for key, value in metrics.items():
            # A different JPEG decoder can shift the last few digits.
            expected = trial["scores"][key]
            if value == expected:
                continue
            tol = {"close_error": .1, "hint_error": .1, "close_edge_pct": .3, "close_span": 2}.get(key)
            if tol is None or abs(value - expected) > tol:
                raise ValueError(f"{name} {key} differs from the saved score")


if __name__ == "__main__":
    if len(sys.argv) == 4:
        print(json.dumps(measure(*map(load, sys.argv[1:])), indent=2))
    elif len(sys.argv) == 1:
        check_samples()
    else:
        raise SystemExit("Use no arguments or three files in close-up, hint, reveal order.")
