"""Score human transcriptions and measure ad dimensions and punctuation contrast.

Requires Pillow. This does not run a model or try to recognize letters.
"""

import hashlib
import json
from pathlib import Path
from statistics import median

from PIL import Image


HERE = Path(__file__).resolve().parent
RATIOS = {"post": 1, "banner": 16 / 9, "poster": 2 / 3}


def luminance(rgb):
    def linear(value):
        c = value / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = map(linear, rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def dot_contrast(image, center):
    """Compare a patch inside the dot with a nearby ring outside it."""
    x, y, radius = center
    inner, ring = [], []
    for dy in range(-2 * radius, 2 * radius + 1):
        for dx in range(-2 * radius, 2 * radius + 1):
            distance = (dx * dx + dy * dy) ** 0.5 / radius
            if distance <= 0.5:
                inner.append(luminance(image.getpixel((x + dx, y + dy))))
            if 1.25 <= distance <= 1.6:
                ring.append(luminance(image.getpixel((x + dx, y + dy))))
    a, b = median(inner), median(ring)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def checks(row, key, size):
    width, height = size
    return {
        "headline": row["headline"].replace("\n", " ") == key["headline"],
        "offer": row["offer"] == key["offer"] and row["offer_after_headline"],
        "no_extra_text": row["extra"] == "",
        "label": row["label"] == key["label"],
        "package": row["package_clear"],
        "logo": row["logo"] == key["logo"],
        "ratio": abs(width / height / RATIOS[row["format"]] - 1) <= 0.01,
        "layout": row["layout_ok"],
        "set_and_props": row["set_ok"],
        "readable_at_360": row["readable_at_360"],
    }


def verify(row, key):
    path = HERE / row["file"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
        raise ValueError(f"Unexpected file contents for {path.name}")
    with Image.open(path) as image:
        if image.size != (row["width"], row["height"]):
            raise ValueError(f"Unexpected dimensions for {path.name}")
        scores = checks(row, key, image.size)
        contrast = dot_contrast(image.convert("RGB"), row["dot"]) if row["dot"] else None
    if sum(scores.values()) != row["score"]:
        raise ValueError(f"Unexpected total for {path.name}")
    if contrast is not None and abs(contrast - row["contrast"]) > 0.08:
        raise ValueError(f"Unexpected punctuation contrast for {path.name}")
    return scores, contrast


def main():
    record = json.loads((HERE / "scores.json").read_text(encoding="utf-8"))
    for campaign in record["runs"]:
        points = 0
        for row in campaign["images"]:
            scores, contrast = verify(row, record["keys"][campaign["product"]])
            failed = ", ".join(k for k, v in scores.items() if not v) or "all passed"
            dot = f"{contrast:.2f}" if contrast is not None else "no dot"
            points += sum(scores.values())
            print(f"{row['file']}   {sum(scores.values())}/10   dot contrast {dot}   {failed}")
        print(f"{campaign['trial']}   {points}/30\n")


if __name__ == "__main__":
    main()
