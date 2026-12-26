#!/usr/bin/env python3
"""Check saved star positions, negative examples and simulated postcard requests."""

from hashlib import sha256
import json
from pathlib import Path
import sys

from PIL import Image

from recipe_validation import MockNanoGPT, Workflow, graph_path, image_response, read_graph

GRAPH_PATH = graph_path("constellation-check")
EVIDENCE = Path(GRAPH_PATH).parents[1] / "evidence" / "constellation-check"
sys.path.insert(0, str(EVIDENCE))
from measure import check, find_stars

NODES = {n["id"]: n for n in read_graph(GRAPH_PATH)["nodes"]}
assert NODES["initial"]["fields"]["text"] == "W"


def matches(letter, stars):
    return all(check(letter, stars).values())


# Same star count, different silhouette. Missing, mismatched or bunched
# stars must fail even when the intended letter looks plausible.
w = [(.14, .20), (.32, .50), (.50, .21), (.68, .49), (.86, .19)]
m = [(x, .70-y) for x, y in w]
assert matches("W", w) and matches("M", m)
assert not matches("M", w) and not matches("W", m)
assert matches("V", [w[0], (.50, .51), w[-1]])
assert not matches("M", m[:2] + m[3:])
assert not matches("W", w[:2] + [(.33, .20)] + w[3:])
assert not matches("W", w[:-1] + [(.86, .37)])
assert not matches("W", [(x, .3) for x, _ in w])

# Re-read each saved artifact and compare its bright points to the run log.
# Stars, scenery and lines were also reviewed by eye.
trials = json.loads((EVIDENCE / "trials.json").read_text(encoding="utf-8"))
assert len(trials) == 8
assert {t["run"] for t in trials if t["selected"]} == {"path-w", "path-m", "sea-v", "snow-m"}
saved = set()
for trial in trials:
    letter = trial["letter"]
    assert trial["checks"] == check(letter, trial["starCenters"])
    assert trial["brightnessPassed"] == matches(letter, trial["brightnessCenters"])
    assert trial["passed"] == all(trial["checks"].values())
    visual = trial["visual"]
    expected = 3 if letter == "V" else 5
    assert trial["puzzlePassed"] == (
        trial["passed"] and visual["correctShape"] and visual["majorStars"] == expected
        and visual["sceneFeatures"] == 3 and not visual["connectingLines"]
        and not visual["printedAnswer"]
    )
    if trial["selected"]:
        assert "file" in trial and trial["puzzlePassed"]
    if "file" not in trial:
        continue
    path = EVIDENCE / trial["file"]
    assert sha256(path.read_bytes()).hexdigest() == trial["sha256"]
    with Image.open(path) as card:
        stars = find_stars(card)
        lights = find_stars(card, brightness_only=True)
    assert stars == [tuple(xy) for xy in trial["starCenters"]]
    assert lights == [tuple(xy) for xy in trial["brightnessCenters"]]
    assert matches(letter, lights) == trial["brightnessPassed"]
    if trial["run"] == "sea-v":
        assert len(lights) == 7 and len(stars) == 3
    assert matches(letter, stars) == trial["passed"], trial["run"]
    if trial["selected"]:
        saved.add(letter)
        assert matches(letter, stars)
        assert all(not matches(other, stars) for other in "WMV" if other != letter)
assert saved == set("WMV")


def simulate(inputs):
    place = inputs.get("Place to remember", NODES["setting"]["fields"]["text"])
    initial = inputs.get("Secret initial", NODES["initial"]["fields"]["text"])
    # A single pixel simulates delivery, never a visual test.
    pixel = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4"
             "nGN4t8EBAARuAd91Bbt1AAAAAElFTkSuQmCC")
    mock = MockNanoGPT().start()
    try:
        mock.script("POST", "/v1/images/generations", [image_response(b64_list=[pixel])])
        workflow = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="test-key")
        assert not workflow.warnings, workflow.warnings
        result = workflow.run(inputs)
        assert not result.errors, result.errors
        assert not mock.requests_to("/api/v1/chat/completions")
        request, = mock.requests_to("/v1/images/generations")
        assert request.json["model"] == "meta/muse-image-2"
        assert request.json["n"] == 1 and request.json["size"] == "1:1"
        assert request.json["prompt"] == place + NODES["j0"]["fields"]["sep"] + initial
        assert result.nodes["paint"].out["image"]
    finally:
        mock.stop()


simulate({})
simulate({"Secret initial": "M"})
simulate({"Place to remember": "A red cottage under a silver waterfall.", "Secret initial": "V"})
print(f"Checked {len(trials)} trials, star geometry, saved cards and three simulated requests.")
