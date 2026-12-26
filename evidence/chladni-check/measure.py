"""Read a square sand print before lettering. Run with Pillow and Python 3.11+."""

import argparse
import math
import statistics
from pathlib import Path

from PIL import Image, ImageFilter


def measure(image, petals):
    """Count bright ridges and test agreement one petal around the center."""
    if image.width != image.height:
        raise ValueError("Use the square print before adding type.")
    if petals < 2 or 360 % petals:
        raise ValueError("Choose a petal count greater than one that divides 360.")

    gray = image.convert("L").resize((256, 256), Image.Resampling.LANCZOS)
    pixels = gray.filter(ImageFilter.GaussianBlur(1)).load()
    angles = [(math.cos(math.radians(i)), math.sin(math.radians(i))) for i in range(360)]
    previous, ridges = [True] * 360, [0] * 360
    shift = 360 // petals
    cross = norm = 0.0
    for radius in range(1, 127):
        row = [pixels[round(127.5 + radius * dx), round(127.5 + radius * dy)] for dx, dy in angles]
        # Don't let an empty background or circular bands inflate the score.
        mean = statistics.fmean(row)
        centered = [value - mean for value in row]
        cross += sum(v * centered[i - shift] for i, v in enumerate(centered))
        norm += sum(v * v for v in centered)
        for i, value in enumerate(row):
            bright = value > 65
            if bright and not previous[i]:
                ridges[i] += 1
            previous[i] = bright

    return statistics.median(ridges), cross / norm if norm else 0.0


def turquoise_share(image):
    """Diagnostic only for the gold and turquoise palette at thumbnail size."""
    thumb = image.convert("RGB").resize((256, 256), Image.Resampling.BICUBIC)
    gold = turquoise = 0
    data = thumb.convert("HSV").tobytes()
    for h, s, v in zip(data[::3], data[1::3], data[2::3]):
        if s > 80 and v > 80:
            gold += 10 <= h <= 46
            turquoise += 109 <= h <= 145
    return turquoise / (gold + turquoise) if gold + turquoise else None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("petals", type=int)
    parser.add_argument("prints", nargs="+", type=Path)
    parser.add_argument("--gold", action="store_true", help="report turquoise share among turquoise and gold")
    args = parser.parse_args()
    for path in args.prints:
        with Image.open(path) as image:
            ridges, correlation = measure(image, args.petals)
            detail = ""
            if args.gold:
                ratio = turquoise_share(image)
                detail = f"  turquoise {ratio:.1%}" if ratio is not None else "  no matching colors"
        print(f"{path.name}  median ridges {ridges:g}  rotation correlation {correlation:.3f}{detail}")
