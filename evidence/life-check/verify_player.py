"""Optional offline browser verification. See README.md for setup."""

import json
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from check import HALF, TURNS, replay, requested


HERE = Path(__file__).resolve().parent
# Read actual pixel centers, so a correct state array with the board drawn
# transposed or a frame out of date would still fail.
SAMPLE = """() => {
    const ctx = document.querySelector('canvas').getContext('2d');
    const pixels = ctx.getImageData(0, 0, 750, 750).data;
    return Array.from({length:625}, (_, i) => {
        const offset = 4 * (750 * (15 + 30*Math.floor(i/25)) + 15 + 30*(i%25));
        return Array.from(pixels.slice(offset,offset+3));
    });
}"""


def verify(page, name):
    page.locator("#" + name).click()
    page.locator("#start").click()
    assert page.locator("#seed").input_value().strip() == (HERE / f"{name}.lif").read_text().strip()
    previous = requested(name)
    for t, cells in enumerate(replay(previous)):
        if t:
            page.locator("#step").click()
        assert page.locator("#turn").inner_text() == f"Turn {t} / {TURNS}"
        assert page.locator("#alive").inner_text() == f"{len(cells)} alive"
        assert page.locator("#new").inner_text() == f"{len(cells - previous)} new"
        for i, rgb in enumerate(page.evaluate(SAMPLE)):
            p = (i % 25 - HALF, i // 25 - HALF)
            color = [35, 56, 69]
            if p in cells:
                color = [216, 255, 118] if p in previous else [121, 239, 224]
            assert rgb == color, (name, t, p, rgb, color)
        previous = cells
    print(f"{name} matched every cell from turn 0 through {TURNS}")


with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=os.environ.get("NANOODLE_CHROME"))
    page = browser.new_page(reduced_motion="reduce")
    page.goto((HERE / "player.html").as_uri())
    for scene in ("pinwheel", "acorn"):
        verify(page, scene)
    # Paste Nano’s original reply including both padded rows.
    trials = json.loads((HERE / "trials.json").read_text())
    raw = next(t["reply"] for t in trials if t["scene"] == "pinwheel" and t["placementHints"])
    page.locator("#seed").fill(raw)
    page.locator("#load").click()
    page.locator("#start").click()
    assert page.locator("#alive").inner_text() == "28 alive"
    assert page.locator("#notice.error").count() == 0
    before = page.locator("#seed").input_value()
    canvas = page.locator("canvas")
    size = canvas.bounding_box()["width"]
    canvas.click(position={"x": size/2, "y": size*11.5/25})
    assert page.locator("#alive").inner_text() == "27 alive"
    page.locator("#scrub").press("End")
    page.locator("#scrub").press("ArrowLeft")
    page.locator("#scrub").press("ArrowLeft")
    assert page.locator("#alive").inner_text() == "11 alive"
    assert page.locator("#seed").input_value() != before
    page.locator("#undo").click()
    assert page.locator("#seed").input_value() == before
    page.locator("#scrub").press("End")
    page.locator("#scrub").press("ArrowLeft")
    page.locator("#scrub").press("ArrowLeft")
    assert page.locator("#alive").inner_text() == "152 alive"
    print("Pinwheel at turn 62 had 11 cells after the flip and 152 after Undo")
    page.locator("#seed").fill("#Life 1.05\n#N\n#P 12 0\n**")
    page.locator("#load").click()
    expect(page.locator("#notice")).to_contain_text("Previous replay retained")
    browser.close()
