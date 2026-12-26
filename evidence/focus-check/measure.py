"""Compare detail and placement in the two stills of a focus pull. Uses Pillow only."""

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter, ImageStat

SIZE = (640, 360)
# Left and right 40% strips, both between a quarter and four fifths of the way down.
BOXES = ((32, 90, 288, 288), (352, 90, 608, 288))
# Approximate hue centers and tolerances in degrees, near character first.
PALETTES = {"tide": ((0, 24), (180, 34)), "forest": ((49, 23), (280, 39))}


def detail(image):
    """Mean brightness lost or gained when softening the picture by one pixel."""
    gray = image.convert("L")
    residual = ImageChops.difference(gray, gray.filter(ImageFilter.GaussianBlur(1)))
    return [ImageStat.Stat(residual.crop(b)).mean[0] for b in BOXES]


def center(image, side, hue, radius):
    """Track a colored character by the center of its bright, saturated pixels."""
    w, h = image.size
    x0 = side * (w // 2)
    patch = image.crop((x0, 0, x0 + w // 2, h)).convert("HSV")
    accept = {i for i in range(256) if abs((i * 360 / 255 - hue + 180) % 360 - 180) <= radius}
    x = y = count = 0
    data = iter(patch.tobytes())
    for i, (color, saturation, value) in enumerate(zip(data, data, data)):
        if saturation >= 90 and value >= 65 and color in accept:
            y += i // patch.width
            x += i % patch.width
            count += 1
    if count < w * h / 200:
        return None
    return x0 + x / count, y / count


def ratio(a, b):
    return a / max(b, 0.01)


def score(first, second, palette):
    frames = [im.convert("RGB").resize(SIZE, Image.Resampling.LANCZOS) for im in (first, second)]
    a, b = [detail(frame) for frame in frames]
    gains = [ratio(a[0], b[0]), ratio(b[1], a[1])]
    contrast = [ratio(a[0], a[1]), ratio(b[1], b[0])]
    movement = []
    for i, (hue, radius) in enumerate(PALETTES[palette]):
        p, q = (center(frame, i, hue, radius) for frame in frames)
        movement.append(100 * math.dist(p, q) / math.hypot(*SIZE) if p and q else None)

    def rounded(values):
        return [None if v is None else round(v, 3) for v in values]

    return {
        "detail_top": rounded(a),
        "detail_bottom": rounded(b),
        "focus_gain": rounded(gains),
        "sharp_to_soft": rounded(contrast),
        "shift_percent": rounded(movement),
        "passed": min(gains) >= 2 and min(contrast) >= 1.5 and all(x is not None and x <= 3 for x in movement),
    }


def score_pair(pair, gap, palette):
    """Read a stacked PNG or WebP with a known divider height."""
    if gap < 0 or gap >= pair.height or (pair.height - gap) % 2:
        raise ValueError("Use two equal frames with a nonnegative gap between them")
    h = (pair.height - gap) // 2
    return score(pair.crop((0, 0, pair.width, h)), pair.crop((0, h + gap, pair.width, pair.height)), palette)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palette", choices=PALETTES)
    parser.add_argument("near", type=Path, help="top frame or stacked pair")
    parser.add_argument("far", type=Path, nargs="?", help="bottom frame if separate")
    parser.add_argument("--gap", type=int, default=12, help="divider height for a stacked pair")
    args = parser.parse_args()
    with Image.open(args.near) as first:
        if args.far is None:
            scores = score_pair(first, args.gap, args.palette)
        else:
            with Image.open(args.far) as second:
                scores = score(first, second, args.palette)
    print(json.dumps(scores, indent=2))
