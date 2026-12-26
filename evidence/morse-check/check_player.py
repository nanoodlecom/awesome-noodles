#!/usr/bin/env python3
"""Check local Lantern Post playback in Chromium with a simulated clock."""

from pathlib import Path
import os

from playwright.sync_api import sync_playwright

from score import MORSE, reference

PAGE = Path(__file__).with_name("player.html").resolve().as_uri()
CLOCK = """
// Frame-by-frame playback without waiting in real time.
let ms = 0, callback = null;
Object.defineProperty(performance, 'now', {value: () => ms});
window.requestAnimationFrame = f => { callback = f; return 1 };
window.cancelAnimationFrame = () => { callback = null };
window.tick = dt => { ms += dt; if (callback) callback(ms); };
"""


def practice_card(phrase):
    rows = reference(phrase)
    signal = ' / '.join(' '.join(MORSE[c] for c in w) for w in phrase.split())
    card = ["HINT Try tapping.", "SEND " + signal, "ANSWER " + phrase]
    card.extend(f"{ch} {code} {bars} +{gap}" for ch, code, bars, gap in rows)
    return "\n".join(card)


def expected_light(phrase):
    return "".join(bars + "·"*gap for _, _, bars, gap in reference(phrase))


def check(page):
    page.add_init_script(CLOCK)
    page.goto(PAGE)
    assert page.locator("#hint").is_hidden()
    assert not page.locator("#groups strong:visible").count()
    saved = page.evaluate("samples")
    items = [practice_card(ch) for ch in sorted(MORSE)] + [practice_card("A I"), *saved]
    for source in items:
        phrase = source.split("ANSWER ")[1].splitlines()[0]
        expected = expected_light(phrase)
        for duration in [180, 240, 320]:
            got = page.evaluate("""({source, duration}) => {
              $('pace').value = String(duration);
              showCard(parseCard(source));
              $('play').click();
              let observed = '';
              // Advance through scheduled beats and read the actual lamp state.
              for (let i=0; i<200 && playing; i++) {
                tick(duration);
                if (playing) observed += document.body.classList.contains('lit') ? '█' : '·';
              }
              if (playing || document.body.classList.contains('lit')) throw Error('Light did not stop');
              return observed;
            }""", {"source": source, "duration": duration})
            assert got == expected, (phrase, duration, got, expected)

    # Paste a bad final gap, fix it and load the same card.
    source = practice_card("A I")
    page.locator("#open").click()
    page.locator("#paste").fill(source.replace("+0", "+3"))
    page.locator("#load").click()
    assert "Check row 2" in page.locator("#loadError").inner_text()
    page.locator("#paste").fill(source.replace("SEND .-", "SEND --"))
    page.locator("#load").click()
    assert "SEND signal differs" in page.locator("#loadError").inner_text()
    page.locator("#paste").fill(source.replace("Try tapping.", "A I"))
    page.locator("#load").click()
    assert "leaves out" in page.locator("#loadError").inner_text()
    page.locator("#paste").fill(source)
    page.locator("#load").click()
    assert page.locator("#importer").is_hidden()
    page.locator("#hintButton").click()
    assert page.locator("#hint").inner_text() == "Try tapping."
    page.locator("#reveal").click()
    assert page.locator("#groups strong:visible").all_inner_texts() == ["A", "I"]

    def advance(beats):
        page.evaluate("n => tick(n * unit)", beats)

    page.locator("#key").focus()
    for down, up in [(1, 1), (3, 7), (1, 1), (1, 0)]:
        page.keyboard.down("Space")
        advance(down)
        page.keyboard.up("Space")
        advance(up)
    assert page.locator("#count").inner_text() == "4/4 holds · 3/3 rests"

    # A dot held too long and a short rest between words should both be caught.
    for down, up in [(3, 1), (3, 3), (1, 1), (1, 0)]:
        page.keyboard.down("Space")
        advance(down)
        page.keyboard.up("Space")
        advance(up)
    assert page.locator("#count").inner_text() == "3/4 holds · 2/3 rests"
    assert "Group 1" in page.locator("#feedback").inner_text()

    # A single-letter drill ends without the word break. Use a real pointer.
    page.locator("#range").select_option("0")
    page.locator("#key").hover()
    for down, up in [(1, 1), (3, 0)]:
        page.mouse.down()
        advance(down)
        page.mouse.up()
        advance(up)
    assert page.locator("#count").inner_text() == "2/2 holds · 1/1 rests"
    # Repeat the same drill with touch contact rather than mouse movement.
    page.locator("#reset").click()
    page.locator("#key").scroll_into_view_if_needed()
    box = page.locator("#key").bounding_box()
    point = {"x": box["x"] + 15, "y": box["y"] + 15}
    device = page.context.new_cdp_session(page)
    for down, up in [(1, 1), (3, 0)]:
        device.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [point]})
        advance(down)
        device.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        advance(up)
    assert page.locator("#count").inner_text() == "2/2 holds · 1/1 rests"
    page.locator("#sample").select_option("0")
    for width in [320, 375, 1024, 1440]:
        page.set_viewport_size({"width": width, "height": 850})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
        assert page.evaluate("groups.every(g => g.scrollWidth <= g.clientWidth)"), width
    print(f"Checked {len(items)} signals at three speeds, input validation, keys, gaps, pointer and touch.")


def main():
    if not __debug__:
        raise SystemExit("Enable Python assertions for this test.")
    with sync_playwright() as pw:
        options = {}
        if os.getenv("NANOODLE_CHROME"):
            options["executable_path"] = os.environ["NANOODLE_CHROME"]
        browser = pw.chromium.launch(**options)
        page = browser.new_page(has_touch=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("**/*", lambda route: route.continue_() if route.request.url == PAGE else route.abort())
        check(page)
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    main()
