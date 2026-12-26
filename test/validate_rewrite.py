#!/usr/bin/env python3
"""Check the saved mosaics, score failure cases and trace two offline runs."""

import csv
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

from PIL import Image

from recipe_validation import (
    MockNanoGPT, Workflow, graph_path, image_response, read_graph,
)

GRAPH_PATH = graph_path("rewrite-check")
SAMPLE = Path(GRAPH_PATH).parents[1] / "evidence" / "rewrite-check"
sys.path.insert(0, str(SAMPLE))
from measure import classify, expand, read_tiles, score

NODES = {n["id"]: n for n in read_graph(GRAPH_PATH)["nodes"]}


# Compute the arrangements again from cell parity. Every seed letter sets
# the upper left of one 2x2 block, the opposite corner repeats it.
for letters in product("AB", repeat=4):
    seed = "".join(letters[:2]) + "/" + "".join(letters[2:])
    layout = expand(seed)
    for y, row in enumerate(layout):
        for x, tile in enumerate(row):
            start = letters[(y // 2) * 2 + (x // 2)]
            assert (tile == start) == ((x + y) % 2 == 0), (seed, x, y)
    assert len(layout) == 4 and all(len(row) == 4 for row in layout)
    assert "".join(layout).count("A") == 8

for invalid in ("A/BA", "ABBA", "AB /BA", "AB/XB"):
    try:
        expand(invalid)
    except ValueError:
        continue
    raise AssertionError(invalid)

assert classify([[105, 106, 154, 155]]) == ("B??A",)
assert expand("AB/BA") == ("ABBA", "BAAB", "BAAB", "ABBA")
assert expand("BB/AB") == ("BABA", "ABAB", "ABBA", "BAAB")
assert NODES["seed"]["fields"]["text"] == "AB/BA"

# Recheck the recorded medians, including the placement failures. The
# selected design also has all four original files for pixel checks.
with (SAMPLE / "trials.csv").open(encoding="utf-8", newline="") as source:
    trials = list(csv.DictReader(source))
assert len(trials) == 13
assert {r["file"] for r in trials if r["file"]} == {
    "woodland.webp", "quarter.webp", "sea.webp", "lemon.webp",
}
for trial in trials:
    expected = expand(trial["seed"])
    assert trial["expected"] == "/".join(expected)
    recorded = [[float(trial[f"row{y}_col{x}"]) for x in range(1, 5)]
                for y in range(1, 5)]
    observed, count, margin = score(expected, recorded)
    assert "/".join(observed) == trial["backgrounds"]
    assert count == int(trial["background_matches"])
    assert margin == float(trial["minimum_margin"])
    if not trial["file"]:
        continue
    path = SAMPLE / trial["file"]
    assert sha256(path.read_bytes()).hexdigest() == trial["sha256"]
    with Image.open(path) as image:
        measured = read_tiles(image)
    assert classify(measured) == observed == expected, (path, observed)
    # A gray tile is ambiguous even if the missing tile can be inferred.
    measured[0][0] = 128
    assert score(expected, measured)[1] == 15


def simulate(inputs):
    seed = inputs.get("Seed square", NODES["seed"]["fields"]["text"])
    motifs = inputs.get("Tile motifs", NODES["setting"]["fields"]["text"])
    # A one-pixel response tests transport only.
    pixel = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4"
             "nGN4t8EBAARuAd91Bbt1AAAAAElFTkSuQmCC")
    mock = MockNanoGPT().start()
    try:
        mock.script("POST", "/v1/images/generations", [image_response(b64_list=[pixel])])
        wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="test-key")
        assert not wf.warnings, wf.warnings
        result = wf.run(inputs)
        assert not result.errors, result.errors
        assert not mock.requests_to("/api/v1/chat/completions")
        image, = mock.requests_to("/v1/images/generations")
        assert image.json["model"] == "meta/muse-image-2"
        assert image.json["size"] == "1:1" and image.json["n"] == 1
        assert image.json["prompt"] == motifs + NODES["j0"]["fields"]["sep"] + seed
        assert "Each A grows" in image.json["prompt"] and "Each B grows" in image.json["prompt"]
        assert result.nodes["paint"].out["image"]
    finally:
        mock.stop()


simulate({})
simulate({"Seed square": "BB/AB", "Tile motifs": "LIGHT green pears. DARK coral tulips."})
print("Checked 16 seeds, 13 measurements, four saved murals and two simulated requests.")
