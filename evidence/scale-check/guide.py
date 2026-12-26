"""Print a millimetre guide for a scene brief. Never runs or interprets model output."""
from html import escape
from pathlib import Path
import sys

from score import layout


def template(brief):
    pieces, (_, _, w, h), _ = layout(brief)
    title, scale, _, gap, *_ = brief.splitlines()
    title = title.strip()[:36]
    colors = ("#ae3525", "#1f4975", "#116e60", "#754177", "#946207")
    # Coordinates and physical dimensions share the same unit.
    width, height = w + 10, h + 45
    art = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="0 0 {width} {height}">',
        f'<title>{escape(title)} paper cutouts in millimetres</title>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g fill="#16304b" font-family="DejaVu Sans, sans-serif">',
    ]

    def text(x, y, value, size=3, anchor="start", weight=400):
        art.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
                   f'font-weight="{weight}">{escape(str(value))}</text>')

    def line(x1, y1, x2, y2, stroke="#16304b"):
        art.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width=".25"/>')

    if w < 85 or min(min(x[2], x[3]) for x in pieces) < 8:
        raise ValueError("For legible lettering, use a board at least 85 mm wide and pieces at least 8 mm on both sides.")
    text(5, 6, 'PAPER THEATRE     /     CUTTING GUIDE', 2.6, weight=700)
    text(5, 14, title[:w // 4], 5.7, weight=700)
    text(5, 20, f'{scale}     ·     {w} × {h} mm board     ·     {gap}', 2.8)
    art.append('<g transform="translate(5 29)">')
    art.append(f'<rect width="{w}" height="{h}" stroke="#16304b" stroke-width=".35" fill="white"/>')
    for x in range(0, w + 1, 5):
        big = x % 20 == 0
        line(x, -1.8 if big else -1, x, 0)
        if big:
            text(x, -2.6, x, 2.2, "middle")
    for y in range(10, h, 10):
        line(0, h - y, w, h - y, "#e4e7eb")
    for (letter, _, pw, ph, left), color in zip(pieces, colors):
        top = h - ph
        art.append(f'<g fill="{color}" transform="translate({left} {top})">')
        art.append(f'<rect id="{letter}" width="{pw}" height="{ph}" stroke="{color}" '
                   'stroke-width=".35" fill-opacity=".06"/>')
        size = min(9, pw / 3, ph / 4)
        text(pw / 2, ph / 2 - .15 * size, letter, size, "middle", 700)
        text(pw / 2, ph / 2 + .65 * size, f"{pw} × {ph}", min(3.2, size / 2, pw / 8), "middle", 700)
        art.append('</g>')
        text(left + pw / 2, h + 4, f"left {left}", min(2.8, pw / 6), "middle")
    art.append('</g>')
    text(5, height - 4, "Print at 100%   ·   Check the 20 mm bar", 2.5)
    line(w - 15, height - 5, w + 5, height - 5)
    for x in (w - 15, w + 5):
        line(x, height - 6.5, x, height - 3.5)
    art.append('</g></svg>')
    return "\n".join(art)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Give one scene brief file and redirect the output to an SVG file.")
    print(template(Path(sys.argv[1]).read_text(encoding="utf-8")))
