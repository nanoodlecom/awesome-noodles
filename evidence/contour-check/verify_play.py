"""Optional offline browser test. See README.md for setup."""
import os
from itertools import combinations
from pathlib import Path
from playwright.sync_api import sync_playwright

from score import CHARTS, payoffs


HERE = Path(__file__).resolve().parent

# Check the game against the transcribed keys, including all tied routes.
ROUTES = """water => {
  tides = water
  const legal = {}
  for (let a=0; a<6; a++) for (let b=0; b<6; b++) {
    const gold = worth([a,b])
    if (gold) legal[letters[a]+letters[b]] = gold
  }
  return [legal, worth(bestPair())]
}"""

# Read actual pixels at the six summits. A submerged summit should no
# longer match any of the five swatches printed in the height key.
PIXELS = """water => {
  const canvas = document.querySelector('canvas')
  draw(canvas, board, water)
  const context = canvas.getContext('2d')
  const rgb = (x,y) => Array.from(context.getImageData(x,y,1,1).data).join(',')
  const key = [1,2,3,4,5].map(i => rgb(576 + 90*i,50))
  return [0,1,2,3,4,5].map(i => 1+key.indexOf(rgb(202 + 368*(i%3),266 + 320*Math.floor(i/3))))
}"""


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("NANOODLE_CHROME"))
        page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
        page.route("https://**", lambda route: route.abort())
        page.route("http://**", lambda route: route.abort())
        page.goto((HERE / "play.html").as_uri())
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        for i, (chart, hills) in enumerate(CHARTS.items()):
            page.locator("#board").select_option(value=str(i))
            assert [tuple(h) for h in page.evaluate("board.hills")] == hills
            for water in combinations(range(5), 2):
                actual, maximum = page.evaluate(ROUTES, water)
                expected = payoffs(chart, water)
                assert actual == expected and maximum == max(expected.values()), (chart, water)
            for level in range(5):
                assert page.evaluate(PIXELS, level) == [h if h > level else 0 for h, _ in hills]
        print("All 1,200 ordered routes and 120 summit colors matched across four maps.")
        page.locator("#board").select_option(value="0")
        hit = page.locator(".hit")
        for index in [4, 1]:
            hit.nth(index).tap()
        page.locator("#score").tap()
        assert "111 coins" in page.locator("#result").inner_text()
        page.locator("#rival summary").tap()
        page.locator("#opponent").fill("B then D = 95 coins")
        assert "win by 16" in page.locator("#comparison").inner_text()
        page.locator("#reset").tap()
        for index in [1, 4]:
            hit.nth(index).tap()
        page.locator("#score").tap()
        assert "E then B" in page.locator("#result").inner_text()
        page.locator("#low").press("End")
        assert page.locator("#levels").text_content() == "3 then 4"
        print("Tap order, flooded landings, rival comparison and tide controls passed.")
        page.locator("#shuffle").tap()
        seed, hills = page.evaluate("[board.seed, board.hills]")
        page.locator("#board").select_option(value="1")
        page.locator("#friends summary").tap()
        page.locator("#reef").fill(str(seed))
        page.locator("#find button").tap()
        assert page.evaluate("board.hills") == hills
        print("The reef number recreated the same six islands and coin labels.")
        browser.close()


if __name__ == "__main__":
    main()
