"""Check a light/dark 4 × 4 ceramic tile layout from the saved image.

Print the tile plan with Python alone. Checking a picture needs Pillow.
The artwork must fill a square, with a light ground for
each A and a dark ground for each B. Check the motifs separately by eye.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
from statistics import median


def expand(seed):
    """Grow each letter once, using the existing two rows as a seed."""
    if not re.fullmatch(r"[AB]{2}/[AB]{2}", seed):
        raise ValueError("Give two A/B pairs separated by /, for example AB/BA")
    blocks = {"A": ("AB", "BA"), "B": ("BA", "AB")}
    return tuple(blocks[left][i] + blocks[right][i]
                 for left, right in seed.split("/") for i in (0, 1))


def ring_median(cell):
    # Four 1/8-width bands. Ignore the outer grout and the central motif.
    x1, x2, x6, x7 = [round(cell.width * i / 8) for i in (1, 2, 6, 7)]
    y1, y2, y6, y7 = [round(cell.height * i / 8) for i in (1, 2, 6, 7)]
    bands = [(x1, y1, x7, y2), (x1, y6, x7, y7),
             (x1, y2, x2, y6), (x6, y2, x7, y6)]
    return median(y for box in bands for y in cell.crop(box).tobytes())


def read_tiles(image):
    if image.width != image.height or image.width < 128:
        raise ValueError("Use a square mural at least 128 pixels wide")
    gray = image.convert("L")
    edge = [round(gray.width * i / 4) for i in range(5)]
    values = []
    for row in range(4):
        cells = []
        for col in range(4):
            tile = gray.crop((edge[col], edge[row], edge[col+1], edge[row+1]))
            cells.append(ring_median(tile))
        values.append(cells)
    return values


def classify(values):
    return tuple("".join("A" if y >= 155 else "B" if y <= 105 else "?"
                         for y in row) for row in values)


def score(expected, values):
    observed = classify(values)
    count = sum(x == y for x, y in zip("".join(expected), "".join(observed)))
    margin = min(y - 155 if tile == "A" else 105 - y
                 for row, levels in zip(expected, values) for tile, y in zip(row, levels))
    return observed, count, margin


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("seed", help="Two letter pairs, for example AB/BA")
    parser.add_argument("file", type=Path, nargs="?", help="Optional square mural image")
    args = parser.parse_args()
    try:
        expected = expand(args.seed)
    except ValueError as error:
        parser.error(str(error))
    if args.file is None:
        print("A = light, B = dark. Plan for 8 of each.")
        for row in expected:
            print(" ".join(row))
        return 0
    try:
        from PIL import Image, ImageOps
        with Image.open(args.file) as image:
            values = read_tiles(ImageOps.exif_transpose(image))
    except ImportError:
        parser.error("Install Pillow to check a picture.")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    observed, count, margin = score(expected, values)
    print("Target  Read  Median luma by column")
    for want, got, levels in zip(expected, observed, values):
        print(f"{want}    {got}  " + " ".join(f"{y:5.1f}" for y in levels))
    print(f"{count}/16 backgrounds match, smallest brightness margin {margin:+g}.")
    print("Check the grid and motifs by eye.")
    return int(count != 16)


if __name__ == "__main__":
    raise SystemExit(main())
