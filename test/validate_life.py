#!/usr/bin/env python3
"""Validate two real Life seeds and simulate their graph requests offline."""
import json
from pathlib import Path
import runpy

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, read_graph


path = graph_path("life-check")
example = Path(path).parents[1] / "evidence" / "life-check"
check = runpy.run_path(str(example / "check.py"))
parse, score, evolve = (check[name] for name in ("parse", "score", "evolve"))
graph = read_graph(path)
nodes = {n["id"]: n for n in graph["nodes"]}
seeds = {name: (example / (name + ".lif")).read_text().strip() for name in ("pinwheel", "acorn")}
replies = {}
for trial in json.loads((example / "trials.json").read_text()):
    # A rejected request produced no text or score. An empty reply scores zero.
    name, reply = trial["scene"], trial["reply"]
    if reply is None:
        assert trial["exactTurns"] is None
        continue
    result = score(reply, name)
    assert result["exact_turns"] == trial["exactTurns"], trial
    if trial["model"] == nodes["director"]["fields"]["model"]:
        assert result["passed"] and parse(reply) == parse(seeds[name])
        replies[name] = reply
assert replies.keys() == seeds.keys()
player = (example / "player.html").read_text()
for name, seed in seeds.items():
    assert name + ": `" + seed + "`" in player, f"Stale {name} player sample"
    result = score(seed, name)
    assert result["passed"] and result["exact_turns"] == 64, result
    print(name, result)

# Check the scorer catches a single flipped cell, even if later turns agree.
stray = seeds["pinwheel"] + "\n#P -12 -12\n*"
result = score(stray, "pinwheel")
assert result["extra"] == 1 and result["exact_turns"] == 64 and not result["passed"]
assert not score(seeds["acorn"], "pinwheel")["passed"]
for body in (
    "#P 0 0\n.\n",
    "#P 12 0\n**",
    "#P 0 0\n*\n**",
    "#P -1 -13\n*",
    "#P 0 0\n<script>",
    "#P 0 0\n* *",
    "#P 0 0\n#P 2 1\n*",
):
    assert not score("#Life 1.05\n#N\n" + body, "acorn")["valid"]
assert evolve({(-1, 0), (0, 0), (1, 0)}) == {(0, -1), (0, 0), (0, 1)}
assert evolve({(12, -1), (12, 0), (12, 1)}) == {(11, 0), (12, 0)}  # no edge wrap
assert evolve({(0, 0)}) == set()
assert score(seeds["pinwheel"], "pinwheel")["peak"] == 152

# Verify the four-turn observation from the opening card.
frames = check["replay"](parse(seeds["pinwheel"]))
for x, y in [(-6, -9), (9, -6), (6, 9), (-9, 6)]:
    glider = {(u, v) for u, v in frames[0] if abs(x - u) <= 1 and abs(y - v) <= 1}
    dx, dy = (1 if x < 0 else -1), (1 if y < 0 else -1)
    assert len(glider) == 5
    assert {(u + dx, v + dy) for u, v in glider} <= frames[4]

mock = MockNanoGPT().start()
try:
    chat = "/api/v1/chat/completions"
    mock.script("POST", chat, [chat_response(replies[name]) for name in seeds])
    wf = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
    assert not wf.warnings, wf.warnings
    # Mock the provider, then confirm each request used the appropriate scene and
    # each returned pattern arrived verbatim at the final text output.
    alternate = (example / "acorn.txt").read_text().strip()
    for name, inputs in [("pinwheel", {}), ("acorn", {"setting.text": alternate})]:
        result = wf.run(inputs)
        assert not result.errors, result.errors
        assert result.nodes["director"].out["text"] == replies[name]
    requests = mock.requests_to(chat)
    assert len(requests) == 2, requests
    for r, brief in zip(requests, [nodes["setting"]["fields"]["text"], alternate]):
        assert r.json["model"] == "mistralai/mistral-5-nano"
        messages = r.json["messages"]
        assert [m["content"] for m in messages if m["role"] == "user"] == [brief]
        system = [m["content"] for m in messages if m["role"] == "system"]
        assert len(system) == 1 and "#Life 1.05" in system[0] and "#P x y" in system[0]
        assert not any(seed in system[0] for seed in seeds.values())
    print("Default and custom scenes reach the seed writer. Replies reach the final output.")
finally:
    mock.stop()
