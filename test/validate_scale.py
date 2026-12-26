"""Check miniature dimensions, both prompt wires and the saved arithmetic offline."""
from base64 import b64decode
import json
import runpy
import xml.etree.ElementTree as ET

from recipe_validation import (ROOT, MockNanoGPT, Workflow, chat_response, graph_path,
                               image_response, read_graph)

folder = ROOT / "evidence" / "scale-check"
checks = runpy.run_path(str(folder / "score.py"))
layout, score = checks["layout"], checks["score"]
path = graph_path("scale-check")
fields = {n["id"]: n["fields"] for n in read_graph(path)["nodes"]}
trials = json.loads((folder / "trials.json").read_text(encoding="utf-8"))
prompts = json.loads((folder / "instructions.json").read_text(encoding="utf-8"))


def scene(file):
    return (folder / file).read_text(encoding="utf-8").strip()


# Fixed keys also check the scorer itself. Round the door's 162.5 mm up.
post = scene("post-office.txt")
cinema = scene("cinema.txt")
assert fields["setting"]["text"] == post
assert [row[2:] for row in layout(post)[0]] == [
    (37, 72, 4), (63, 163, 45), (30, 50, 112), (38, 80, 146)]
assert layout(post)[1:] == ((180, 163, 188, 175), "KEEP")
assert [row[2:] for row in layout(cinema)[0]] == [(52, 118, 0), (40, 62, 57), (32, 50, 102)]
assert layout(cinema)[1:] == ((134, 118, 134, 140), "ENLARGE")
short = post.replace("188 x 175", "187 x 150")
assert layout(short)[0][0][-1] == 3
assert layout(short)[1:] == ((180, 163, 187, 163), "ENLARGE")
# The suggested 1:24 remix leaves the miniature gaps at 4 mm.
assert layout(post.replace("1:12", "1:24"))[1:] == ((96, 81, 188, 175), "KEEP")

for scenario in ("post-office", "cinema"):
    shapes, dims, _ = layout(scene(scenario + ".txt"))
    root = ET.parse(folder / (scenario + ".svg")).getroot()
    for letter, _, w, h, left in shapes:
        rect = root.find(f".//*[@id='{letter}']")
        assert (rect.get("width"), rect.get("height")) == (str(w), str(h))
        group = root.find(f".//*[@id='{letter}']/..")
        assert group.get("transform") == f"translate({left} {dims[3] - h})"

for row in trials:
    brief = scene(row["brief"])
    result = score(brief, row["answer"])
    result["heightErrorPoints"] = checks["height_error"](brief, row["art"]["boundsPx"])
    assert result == row["score"]
card = next(row["answer"] for row in trials if row["trial"] == "moon-steps")
assert not score(post, card.split("\n", 1)[1])["pass"]
assert not score(post, card.replace("D |", "C |"))["pass"]
for before, after in (("163 mm |", "162 mm |"), ("left 45", "left 46"),
                      ("180 x 163", "188 x 163"), ("KEEP", "ENLARGE")):
    assert not score(post, card.replace(before, after))["pass"]

# Reuse the actual cut lists and a tiny mock picture to check the original and edited briefs.
png = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII="
chat, draw = "/api/v1/chat/completions", "/v1/images/generations"
for name in ("moon-combined", "tide-combined"):
    trial = next(row for row in trials if row["trial"] == name)
    brief, plan = scene(trial["brief"]), trial["answer"]
    assert fields["director"]["system"] == prompts[trial["instructions"]]
    assert fields["j0"]["sep"] == prompts[trial["artPrompt"]]
    assert fields["director"]["maxTokens"] == prompts["maxTokens"]
    assert fields["director"]["temperature"] == prompts["temperature"]
    with MockNanoGPT() as mock:
        mock.script("POST", chat, [chat_response(plan)])
        mock.script("POST", draw, [image_response(b64_list=[png])])
        workflow = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
        assert not workflow.warnings, workflow.warnings
        result = workflow.run({} if brief == post else {"setting.text": brief})
        assert not result.errors, result.errors
        request, = mock.requests_to(chat)
        assert request.json["model"] == trial["planModel"]
        assert request.json["messages"][-1]["content"] == brief
        assert result.nodes["director"].out["text"] == plan
        paint, = mock.requests_to(draw)
        assert paint.json["prompt"] == plan + fields["j0"]["sep"] + brief
        assert paint.json["model"] == trial["artModel"] == "meta/muse-image-2"
        assert paint.json["size"] == "1:1" and paint.json["n"] == 1
        assert result.nodes["paint"].out["image"].bytes() == b64decode(png)
print("Two miniature scenes passed the dimension, placement and request checks.")
