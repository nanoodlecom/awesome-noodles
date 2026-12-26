"""Optional browser test. Uses only the saved player, replies and local Chromium."""

import json
import os
from pathlib import Path
from random import Random

from playwright.sync_api import sync_playwright

from check import SQUARES, evaluate, oracle


HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "trials.json").read_text(encoding="utf-8"))
page_url = (HERE / "play.html").as_uri()


def at(page, square):
    return page.locator('[data-square="' + square + '"]')


def compare(page):
    # The browser explores fixed offsets from the start. Python builds all edges
    # using coordinate differences and works back from the finish.
    rand = Random(234)
    boards = list(data["courses"].values())
    for _ in range(200):
        a, b, *walls = rand.sample(SQUARES, rand.randrange(2, 15))
        course = {"start": a, "finish": b, "blocked": walls, "first": rand.choice(SQUARES)}
        valid = oracle(course)["open"]
        if valid and len(boards) % 2:
            course["first"] = rand.choice(valid)
        boards.append(course)
    found = page.evaluate("boards => boards.map(solve)", boards)
    for course, answer in zip(boards, found):
        lines = ["OPEN " + (" ".join(answer["openings"]) or "NONE")]
        for path, name in (("mine", "YOU"), ("best", "BEST")):
            route = answer[path]
            if route:
                lines.append(f"{name} {len(route)-1} " + " ".join(route))
            elif name == "YOU" and not answer["legal"]:
                lines.append("YOU ILLEGAL")
            else:
                lines.append(name + " NONE")
        lines.append("EXTRA " + answer["extra"])
        measured = evaluate(course, "\n".join(lines))
        assert measured["score"] == 6, (course, lines, measured)
    print(f"Browser matched the Python oracle on {len(boards)} courses.")


def exercise(page):
    assert page.locator(".square").count() == 36
    assert page.locator("#reveal").is_disabled()
    assert page.locator("#compare").is_hidden()
    at(page, "B4").click()
    assert "blocked" in page.locator("#status").inner_text()
    at(page, "C2").click()
    assert page.locator("#history").inner_text() == "A2"
    page.locator("#hint").click()
    assert page.locator(".hint").count() == 2
    for sq in ("C1", "C3"):
        assert "possible jump" in at(page, sq).get_attribute("aria-label")
    for sq in ("C1", "E2", "C3", "D5", "F6"):
        at(page, sq).click()
    assert "save 2 jumps" in page.locator("#status").inner_text()
    page.locator("#reveal").click()
    assert page.locator("#count").inner_text() == "5 jumps"
    page.locator("#fast").click()
    assert page.locator("#routeText").inner_text() == "A2 → C3 → D5 → F6"
    page.locator("#close").click()
    page.locator("#undo").click()
    assert page.locator("#count").inner_text() == "4 jumps"
    page.locator("#reset").click()
    at(page, "A2").focus()
    for key in ("ArrowRight", "ArrowRight", "ArrowUp", "Enter"):
        page.keyboard.press(key)
    assert page.locator("#history").inner_text() == "A2 → C3"
    page.locator("#lab summary").click()
    for name in ("pine", "lantern", "island"):
        page.select_option("#course", name)
        page.locator("#sample").click()
        raw = page.locator("#reply").input_value()
        course = data["courses"][name]
        assert any(t["reply"] == raw and t["course"] == name for t in data["trials"])
        assert evaluate(course, raw)["score"] == 6
        assert "All six" in page.locator("#report").inner_text()
        assert page.locator("#routeText").inner_text() == " → ".join(raw.splitlines()[1].split()[2:])
    page.locator("#reply").fill(raw.replace("EXTRA 0", "EXTRA 2"))
    page.locator("#check").click()
    assert "5/6" in page.locator("#report").inner_text()
    page.locator("#mistake").click()
    miscount = page.locator("#reply").input_value()
    assert any(t["reply"] == miscount and t["course"] == "island" for t in data["trials"])
    page.locator("#check").click()
    assert "4/6" in page.locator("#report").inner_text()
    fixed = miscount.replace("YOU 3", "YOU 4").replace("EXTRA -1", "EXTRA 0")
    page.locator("#reply").fill(fixed)
    page.locator("#check").click()
    assert "All six" in page.locator("#report").inner_text()
    page.locator("#reply").fill("<p>Not a route</p>")
    page.locator("#check").click()
    assert "Previous board retained" in page.locator("#report").inner_text()
    page.locator("#spec").fill("Start A1\nFinish F6\nBlocked B3 C2")
    page.locator("#apply").click()
    assert "unreachable" in page.locator("#status").inner_text()
    page.locator("#shuffle").click()
    assert page.locator("#count").inner_text() == "0 jumps"
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")


with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=os.environ.get("NANOODLE_CHROME"))
    for width, height in [(1300, 820), (375, 740)]:
        page = browser.new_page(viewport={"width": width, "height": height}, offline=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(page_url)
        if width == 1300:
            compare(page)
        exercise(page)
        assert not errors, errors
        print(f"Controls, saved replies and invalid answers passed at {width}px.")
        page.close()
    browser.close()
