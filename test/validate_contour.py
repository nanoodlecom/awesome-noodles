#!/usr/bin/env python3
"""Replay the captain's replies locally and compare them with the board keys."""
import base64
import json
from pathlib import Path
from runpy import run_path

from PIL import Image
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path
from nanoodle.errors import NanoodleError

graph = graph_path("contour-check")
folder = Path(graph).resolve().parents[1] / "evidence" / "contour-check"
saved = json.loads((folder / "readings.json").read_text(encoding="utf-8"))
rules = run_path(str(folder / "score.py"))
score, payoffs = rules["score"], rules["payoffs"]

# Read summit colors against the key printed on each card. Neither the
# names nor coin amounts contain heights. Inspect the coin labels by eye.
for board, rows in rules["CHARTS"].items():
    with Image.open(folder / (board + ".png")) as image:
        assert image.size == (1140, 806)
        key = [image.getpixel((576 + 90 * level, 50)) for level in range(1, 6)]
        assert len(set(key)) == 5
        for i, (height, _) in enumerate(rows):
            assert image.getpixel((202 + 368 * (i % 3), 266 + 320 * (i // 3))) == key[height - 1]

# Dry on both stops, missing one chest, duplicate island, bad addition and a tie.
assert payoffs("moth", [2, 3])["EB"] == 111
assert not score("moth", [2, 3], "B then E = 111 coins")["legal"]
assert not score("moth", [2, 3], "B then B = 128 coins")["legal"]
assert not score("moth", [2, 3], "E then B = 110 coins")["exact"]
assert not score("moth", [2, 3], "B then D = 95 coins")["won"]
assert all(score("kelp", [2, 3], line)["won"]
           for line in ("B then C = 141 coins", "C then B = 141 coins"))

winner = saved["winner"]
selected = [r for r in saved["runs"] if r["variant"] == winner]
assert {r["board"] for r in selected} == set(rules["CHARTS"])
assert {tuple(r["tides"]) for r in selected if r["board"] == "moth"} == {(2, 3), (1, 2)}
for r in saved["runs"]:
    assert r["score"] == score(r["board"], r["tides"], r["answer"])

api = "/api/v1/chat/completions"
mock = MockNanoGPT().start()
try:
    workflow = Workflow.load(graph, api_key="offline-fixture", base_url=mock.base_url)
    assert not workflow.warnings, workflow.warnings
    try:
        workflow.run({})
    except NanoodleError as exc:
        assert "missing required input" in str(exc) and "Treasure map" in str(exc)
    else:
        raise AssertionError("An empty map should fail before spending")
    assert not mock.requests_to(api)
    mock.script("POST", api, [chat_response(r["answer"]) for r in selected])
    fields = saved["variants"][winner]
    for i, run in enumerate(selected, 1):
        png = folder / (run["board"] + ".png")
        inputs = {"chart.image": {"data": png.read_bytes(), "mime": "image/png"}}
        water = " then ".join(map(str, run["tides"]))
        if water != "2 then 3":
            inputs["setting.text"] = water
        result = workflow.run(inputs)
        assert not result.errors and result.outputs["Rival captain"] == run["answer"]
        calls = mock.requests_to(api)
        assert len(calls) == i
        body = calls[-1].json
        assert body["model"] == fields["model"]
        assert body["max_tokens"] == fields["maxTokens"]
        assert body["reasoning_effort"] == fields["reasoningEffort"]
        assert body["temperature"] == fields["temperature"]
        system, user = body["messages"]
        assert system == {"role": "system", "content": fields["system"]}
        assert user["role"] == "user"
        question, upload = user["content"]
        assert question == {"type": "text", "text": water}
        assert upload["type"] == "image_url"
        prefix, data = upload["image_url"]["url"].split(",", 1)
        assert prefix == "data:image/png;base64"
        assert base64.b64decode(data, validate=True) == png.read_bytes()
    print("Verified the four maps, the route scores and one local request per turn pair.")
finally:
    mock.stop()
