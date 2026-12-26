"""Trace a hidden W, M or V from the biggest amber stars on a square postcard."""

import argparse
from pathlib import Path

from PIL import Image


def find_stars(image, *, brightness_only=False):
    """Return the centers of prominent bright regions as fractions of the card."""
    width, height = image.size
    if width != height or width < 200:
        raise ValueError("Use a square postcard at least 200 pixels wide.")
    pad = round(width * .02)
    limit = round(height * 2 / 3)
    sky = image.convert("RGB").crop((0, 0, width, limit))
    channels = iter(sky.tobytes())
    pixels = zip(channels, channels, channels)
    hot = {i for i, (r, g, b) in enumerate(pixels) if r >= 210 and g >= 160 and b >= 35}

    # Flood-fill each bright core once. Areas touching the frame or
    # extending into the landscape are rejected below.
    groups = []
    while hot:
        fringe = [hot.pop()]
        members = []
        while fringe:
            i = fringe.pop()
            members.append(i)
            for j in (i-1, i+1, i-width, i+width):
                if j in hot:
                    fringe.append(j)
                    hot.remove(j)
        if len(members) < .000040 * width * height:
            continue
        ys, xs = zip(*(divmod(i, width) for i in members))
        if min(xs) < pad or max(xs) >= width-pad or min(ys) < pad or max(ys) >= limit-1:
            continue
        dx, dy = max(xs)-min(xs)+1, max(ys)-min(ys)+1
        if min(dx, dy) < .010 * width or max(dx, dy) > .12 * width:
            continue
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        if not brightness_only:
            # The rays of a four-point star hug its horizontal and vertical
            # axes. Solid windows, lanterns and stripes fill the corners too.
            cross = sum(abs(x-cx) < dx/10 or abs(y-cy) < dy/10 for x, y in zip(xs, ys))
            if cross < .70 * len(members):
                continue
        groups.append((round(cx / width, 4), round(cy / height, 4), len(members)))
    # A small sparkle near a major star should not count as another vertex.
    biggest = max((n for _, _, n in groups), default=0)
    return sorted((x, y) for x, y, n in groups if n >= biggest / 8)


def check(letter, points):
    """Test a silhouette without knowing how the stars were found."""
    n = {"V": 3, "W": 5, "M": 5}[letter]
    if len(points) != n:
        return {"star_count": False}
    xs, ys = zip(*sorted(points))
    rise = max(ys) - min(ys)
    # Image y increases downwards. W and V start high, M starts low.
    top, bottom = (ys[1::2], ys[::2]) if letter == "M" else (ys[::2], ys[1::2])
    return {
        "star_count": True,
        "span": xs[-1] - xs[0] >= .35 and rise >= .12,
        "gaps": all(b - a >= .06 for a, b in zip(xs, xs[1:])),
        "peaks": min(bottom) - max(top) >= rise / 3,
        "ends": abs(ys[-1] - ys[0]) <= rise * .35,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("letter", choices=["M", "W", "V"], type=str.upper)
    parser.add_argument("image", type=Path)
    parser.add_argument("--brightness-only", action="store_true",
                        help="Repeat the first check without filtering for star-shaped lights.")
    args = parser.parse_args()
    try:
        with Image.open(args.image) as image:
            stars = find_stars(image, brightness_only=args.brightness_only)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Found {len(stars)} prominent stars, from left to right.")
    for number, (x, y) in enumerate(stars, 1):
        print(f"{number}   {x:5.1%} from left   {y:5.1%} from top")
    failures = [test for test, ok in check(args.letter, stars).items() if not ok]
    if failures:
        print("Review the pattern by eye. Failed checks include " + ", ".join(failures) + ".")
        return 1
    print(f"These positions fit {args.letter}. Check the scene and look for giveaway lines by eye.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
