"""Remeasure the stored strips and their square reveals. No model calls."""
import argparse
from pathlib import Path
import re
import struct
import subprocess

from PIL import Image

HERE = Path(__file__).resolve().parent
PAIRS = {
    'wide': 'COMET',
    'square': 'COMET',
    'one': 'COMET',
    'two': 'TIDE',
}


def sun_size(image):
    """Return width and height of the largest four-connected vermilion patch."""
    width, height = image.size
    pixels = struct.iter_unpack("BBB", image.convert("RGB").tobytes())
    mask = bytearray(r >= 150 and 5 * r >= 8 * max(g, b) for r, g, b in pixels)
    best = (0, 0, 0)
    start = 0
    while (seed := mask.find(b'\x01', start)) != -1:
        stack = [seed]
        start = seed + 1
        size = 0
        left, right, top, bottom = width, 0, height, 0
        while stack:
            p = stack.pop()
            if not mask[p]:
                continue
            mask[p] = 0
            y, x = divmod(p, width)
            size += 1
            left, right = min(left, x), max(right, x)
            top, bottom = min(top, y), max(bottom, y)
            if x > 0:
                stack.append(p - 1)
            if x + 1 < width:
                stack.append(p + 1)
            if y > 0:
                stack.append(p - width)
            if y + 1 < height:
                stack.append(p + width)
        best = max(best, (size, right - left + 1, bottom - top + 1))
    if best[0] < 0.001 * width * height:
        raise ValueError('No sizeable red sun found')
    return best[1:]


def read_picture(path, expected, ocr):
    with Image.open(path) as image:
        size = image.size
        w, h = sun_size(image)
    if ocr:
        text = subprocess.check_output(
            ['tesseract', str(path), 'stdout', '-l', 'eng', '--psm', '11'], encoding='utf-8'
        )
        hit = expected in re.findall('[A-Z]+', text.upper())
        print(f'  {path.name} whole-word match: {hit}')
    return size, w, h


def check_pair(name, word, ocr):
    strip, sw, sh = read_picture(HERE / f'{name}-strip.jpg', word, ocr)
    card, rw, rh = read_picture(HERE / f'{name}-reveal.jpg', word, ocr)
    if strip != (3072, 256) or card != (768, 768):
        raise ValueError(f'{name} has unexpected frame sizes {strip} and {card}')
    aspect = sw / sh
    roundness = min(rw, rh) / max(rw, rh)
    print(f'{name}: sun on strip {sw} × {sh} ({aspect:.2f}:1), '
          f'sun on card {rw} × {rh} (roundness {roundness:.3f})')
    return aspect >= 10 and roundness >= 0.90


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ocr', action='store_true', help='also report Tesseract whole-word reads')
    args = parser.parse_args()
    for name, word in PAIRS.items():
        passed = check_pair(name, word, args.ocr)
        if name in ('one', 'two') and not passed:
            raise SystemExit(f'The {name} pair missed a geometric target')
