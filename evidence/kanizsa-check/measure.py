"""Check the geometry of four notched stickers on pure white. Requires Pillow."""
from itertools import product
from math import atan, degrees
from pathlib import Path
from statistics import mean, median
import json
import sys

from PIL import Image, ImageChops, ImageFilter

HALF = 320


def cut(mask, x, y, radius):
    """Look for a straight horizontal cut in the inward half of a disk."""
    probes = range(round(radius * .25), round(radius * .80))
    edges = []
    for i in probes:
        ys = range(round(y + radius * .45), round(y - radius * .45), -1)
        point = next((j for j in ys if 0 <= j < HALF and mask[x + i, j]), None)
        if point is None or abs(point - y) > .20 * radius:
            continue
        edges.append((i, point))
    if len(edges) < .90 * len(probes):
        return None
    mid = mean(i for i, j in edges)
    level = median(j for i, j in edges)
    slope = sum((i - mid) * (j - level) for i, j in edges) / sum((i - mid)**2 for i, j in edges)
    if abs(degrees(atan(slope))) > 5 or abs(level - y) > .10 * radius:
        return None
    return level


def corner(piece):
    """Each corner is reflected to the top left so its missing quarter faces southeast."""
    box = piece.filter(ImageFilter.MedianFilter(5)).getbbox()
    if box is None:
        return None
    l, t, r, b = box
    x, y = (l + r) // 2, (t + b) // 2
    radius = (r - l + b - t) // 4
    if radius < HALF * .18 or abs((r - l) - (b - t)) > .20 * radius:
        return None
    pixels = piece.load()
    # A square with a missing quarter could pass the notch test. Each outer
    # diagonal should be full just inside the arc and clear outside it.
    for sx, sy in ((-1, 1), (-1, -1), (1, -1)):
        band = range(round(radius * .80), round(radius * .90))
        if mean(bool(pixels[x + sx*i, y + sy*j]) for i, j in product(band, repeat=2)) > .10:
            return None
    # Leave the faint antialiased boundaries out of the sector coverage test.
    distances = range(round(radius * .05), round(radius * .85))
    offsets = [(i, j) for i, j in product(distances, repeat=2) if i*i + j*j < (.85*radius)**2]
    ratios = [sum(bool(pixels[x + sx*i, y + sy*j]) for i, j in offsets) / len(offsets)
              for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    horizontal = cut(pixels, x, y, radius)
    vertical = cut(piece.transpose(Image.Transpose.TRANSPOSE).load(), y, x, radius)
    notch = (ratios[0] <= .02 and min(ratios[1:]) >= .85
             and horizontal is not None and vertical is not None)
    return dict(x=x, y=y, radius=radius, notch=notch, h=horizontal, v=vertical)


def white(region, threshold=235):
    return sum(region.histogram()[threshold:]) / (region.width * region.height)


def measure(image):
    if image.width != image.height:
        raise ValueError('The print must be square.')
    size = HALF * 2
    rgb = image.convert('RGB').resize((size, size), Image.Resampling.LANCZOS)
    r, g, b = rgb.split()
    light = ImageChops.darker(ImageChops.darker(r, g), b)
    mask = light.point(lambda v: 255 if v < 180 else 0)
    corners = []
    for i, j in product((0, 1), repeat=2):
        square = mask.crop((i*HALF, j*HALF, (i+1)*HALF, (j+1)*HALF))
        if i:
            square = square.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        if j:
            square = square.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        corners.append(corner(square))
    summary = {'disks': sum(c is not None for c in corners),
               'notches': sum(bool(c and c['notch']) for c in corners), 'passes': False}
    if None in corners:
        return summary
    tl, bl, tr, br = corners
    gaps = []
    pure_gaps = []
    widths = []
    aligned = 0
    spans = []
    for a, b, axis, flip in ((tl, tr, 'h', False), (bl, br, 'h', True),
                              (tl, bl, 'v', False), (tr, br, 'v', True)):
        patch = light if axis == 'h' else light.transpose(Image.Transpose.TRANSPOSE)
        if flip:
            patch = patch.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        u, v = ('x', 'y') if axis == 'h' else ('y', 'x')
        span = size - a[u] - b[u]
        spans.append(span)
        left = a[u] + a['radius']
        right = size - b[u] - b['radius']
        width = right - left
        y = round((a[v] + b[v]) / 2)
        widths.append(width)
        gap = None
        if width > 5:
            strip = patch.crop((left + width//4, y - 10, right - width//4, y + 10))
            gap = white(strip)
            pure_gaps.append(white(strip, 255))
        gaps.append(gap)
        if (a[axis] is not None and b[axis] is not None and abs(a[axis] - b[axis]) <= .03 * span
                and gap is not None and gap >= .999):
            aligned += 1
    inset = round(.03 * mean(spans))
    inner = light.crop((max(tl['x'], bl['x']) + inset, max(tl['y'], tr['y']) + inset,
                        size - max(tr['x'], br['x']) - inset, size - max(bl['y'], br['y']) - inset))
    surface = white(inner)
    square = min(spans) >= .95 * max(spans)
    target_size = max(c['radius'] for c in corners) <= .45 * HALF
    summary.update(sides=aligned, square=square, size_ok=target_size,
                   shortest_gap_at_640=min(widths),
                   center_white_pct=round(surface * 100, 4),
                   center_pure_white_pct=round(white(inner, 255) * 100, 4),
                   min_gap_pure_white_pct=round(min(pure_gaps) * 100, 4) if len(pure_gaps) == 4 else None,
                   min_gap_white_pct=None if None in gaps else round(min(gaps) * 100, 4),
                   passes=summary['notches'] == 4 and aligned == 4 and surface >= .999 and square and target_size)
    return summary


if __name__ == '__main__':
    for name in sys.argv[1:] or sorted(Path(__file__).parent.glob('*.webp')):
        with Image.open(name) as image:
            print(Path(name).name, json.dumps(measure(image)))
