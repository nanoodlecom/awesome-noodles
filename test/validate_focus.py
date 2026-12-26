"""Check the three model requests, the focus pair and measured examples offline."""

import base64
from io import BytesIO
import json
from pathlib import Path
import runpy

from PIL import Image

from recipe_validation import ROOT, MockNanoGPT, Workflow, graph_path, image_response, read_graph


def picture(color):
    path = Path(__file__).parent / "fixtures" / f"composition-{color}.png"
    return base64.b64encode(path.read_bytes()).decode()


first, second, master = picture("blue"), picture("red"), picture("green")
path = graph_path("focus-check")
inputs = {n["name"]: n["fields"]["text"] for n in read_graph(path)["nodes"] if n["type"] == "text"}
route = "/v1/images/generations"
with MockNanoGPT() as mock:
    workflow = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
    assert not workflow.warnings, workflow.warnings
    changes = {
        "Scene": "A green dragonfly on the left and a copper frog on the right.",
        "Camera direction": "Frame both from just above the pond.",
        "Soften the right side": "Show sharp detail on the left.",
        "Soften the left side": "Show sharp detail on the right.",
    }
    for overrides in ({}, {"Scene": changes["Scene"]}, changes):
        mock.reset()
        mock.script("POST", route, [image_response(b64_list=[reply]) for reply in (master, first, second)])
        result = workflow.run(overrides)
        assert not result.errors, result.errors
        assert len(mock.requests) == 3
        paint, *edits = (r.json for r in mock.requests_to(route))
        expected = inputs | overrides
        for request in [paint, *edits]:
            assert request["model"] == "meta/muse-image-2"
            assert request["size"] == "16:9"
            assert request["n"] == 1
        assert "imageDataUrl" not in paint
        assert paint["prompt"] == expected["Scene"] + "\n\n" + expected["Camera direction"]
        assert {edit["prompt"] for edit in edits} == {expected["Soften the right side"], expected["Soften the left side"]}
        for edit in edits:
            assert edit["imageDataUrl"] == "data:image/png;base64," + master
        # Either branch may reach the server first. The mock returns blue first.
        colors = {edits[0]["prompt"]: (30, 90, 215), edits[1]["prompt"]: (210, 40, 35)}
        encoded = result["Focus pair"].url.split(",", 1)[1]
        with Image.open(BytesIO(base64.b64decode(encoded))) as output:
            assert output.size == (3, 16)
            assert output.getpixel((1, 0))[:3] == colors[expected["Soften the right side"]]
            assert output.getpixel((1, 15))[:3] == colors[expected["Soften the left side"]]
            assert max(output.getpixel((1, 8))[:3]) < 70

evidence = ROOT / "evidence" / "focus-check"
measure = runpy.run_path(str(evidence / "measure.py"))
score = measure["score"]
score_pair = measure["score_pair"]


# Identical pictures, missing color and moved characters must fail, even with sharp edges.
def control(near, offset=0):
    def pixel(x, y):
        if 120 + offset <= x < 240 + offset and 110 <= y < 250:
            return (255, 55, 55) if near and (x // 3) % 2 else (140, 5, 5)
        if 420 <= x < 540 and 100 <= y < 240:
            return (64, 245, 245) if not near and (x // 3) % 2 else (5, 135, 135)
        return (15, 15, 15)

    result = Image.new("RGB", (640, 360))
    result.putdata([pixel(x, y) for y in range(360) for x in range(640)])
    return result


near = control(True)
far = control(False)
assert score(near, far, "tide")["passed"]
assert not score(near, near, "tide")["passed"]
assert not score(far, near, "tide")["passed"]
shifted = score(near, control(False, 40), "tide")
assert not shifted["passed"] and shifted["shift_percent"][0] > 3 and min(shifted["focus_gain"]) >= 2
assert not score(near, far, "forest")["passed"]

saved = json.loads((evidence / "scores.json").read_text())
for trial in saved:
    if "pair" in trial:
        with Image.open(evidence / trial["pair"]) as pair:
            found = score_pair(pair, trial["gap"], trial["palette"])
    else:
        with Image.open(evidence / trial["near"]) as a, Image.open(evidence / trial["far"]) as b:
            found = score(a, b, trial["palette"])
    assert found["passed"] == trial["preview"]["passed"] == trial["original"]["passed"]
    # Small WebP decoder differences can affect boundary colors and fine detail.
    for metric in ("detail_top", "detail_bottom", "focus_gain", "sharp_to_soft", "shift_percent"):
        for actual, expected in zip(found[metric], trial["preview"][metric], strict=True):
            assert abs(actual - expected) <= max(0.08, 0.03 * expected), (trial["label"], metric, actual, expected)
assert [trial["selected"] for trial in saved] == [False] * 4 + [True, True]
assert [trial["preview"]["passed"] for trial in saved] == [False, False, True, True, True, True]
assert saved[4]["inputs"] == {n["id"]: n["fields"]["text"] for n in read_graph(path)["nodes"] if n["type"] == "text"}
assert [k for k, v in saved[4]["inputs"].items() if saved[5]["inputs"][k] != v] == ["setting"]
print(f"Both edits got the original picture. The storyboard order and {len(saved)} measurements passed.")
