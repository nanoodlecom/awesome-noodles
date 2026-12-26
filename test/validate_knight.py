#!/usr/bin/env python3
"""Validate Night Mail's recorded routes and graph wiring without a paid call."""

import json
from pathlib import Path
import runpy

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, read_graph


path = graph_path("knight-check")
graph = read_graph(path)
nodes = {n["id"]: n for n in graph["nodes"]}
example = Path(path).parents[1] / "evidence" / "knight-check"
data = json.loads((example / "trials.json").read_text(encoding="utf-8"))
checks = runpy.run_path(str(example / "check.py"))
evaluate = checks["evaluate"]
oracle = checks["oracle"]
pine = data["courses"]["pine"]
island = data["courses"]["island"]
lantern = data["courses"]["lantern"]
assert oracle(pine) == {"open": ["C1", "C3"], "you": 5, "best": 3, "extra": "2"}
assert oracle(island) == {"open": ["D4", "D6", "E3"], "you": 4, "best": 4, "extra": "0"}

assert oracle(lantern) == {"open": ["A4", "C4", "D1"], "you": 4, "best": 2, "extra": "2"}

player = (example / "play.html").read_text(encoding="utf-8")
saved = json.loads(player.split("const samples = ", 1)[1].split(";\n", 1)[0])
assert set(saved) == set(data["courses"])
for trial in data["trials"]:
    course = data["courses"][trial["course"]]
    measurement = evaluate(course, trial["reply"])
    assert measurement == trial["measurement"], trial
    print(trial["course"], trial["model"], measurement["score"], "of 6")
for name, sample in saved.items():
    assert sample["course"] == data["courses"][name]
    assert evaluate(sample["course"], sample["reply"])["score"] == 6
    assert any(
        t["course"] == name and t["reply"] == sample["reply"]
        and t["model"] == nodes["director"]["fields"]["model"]
        for t in data["trials"]
    )

# Independent answers. Ties and legal returns to the start are valid.
best = "BEST 3 A2 C3 D5 F6"
via = "YOU 5 A2 C1 A2 C3 D5 F6"
answer = f"OPEN C3 C1\n{via}\n{best}\nEXTRA 2"
assert evaluate(pine, answer)["score"] == 6
assert evaluate(pine, answer.replace("YOU 5", "YOU 4"))["score"] == 5
assert evaluate(pine, answer.replace("EXTRA 2", "EXTRA 0"))["score"] == 5
assert evaluate(pine, answer.replace("OPEN C3 C1", "OPEN C3 C3"))["score"] == 5
for wrong in (
    "BEST 3 A2 B4 D5 F6",  # Lands on a blocked square.
    "BEST 3 A2 C3 E4 F6",  # A different block.
    "BEST 3 A2 C2 D5 F6",  # Straight jump.
    "BEST 3 A2 C3 D5 F7",  # Outside.
    "BEST 3 A2 C3 D5 F4",  # Wrong postbox.
):
    assert evaluate(pine, answer.replace(best, wrong))["score"] == 4
# This one is legal and too long, so the length check alone should fail.
longer = answer.replace(best, "BEST 5 A2 C1 E2 C3 D5 F6")
assert evaluate(pine, longer)["score"] == 5
assert evaluate(pine, answer.replace(via, "YOU 3 A2 C3 D5 F6"))["score"] == 4
assert evaluate(pine, "")["score"] == 0
assert evaluate(pine, answer + "\nmore")["score"] == 0
illegal = dict(pine, first="B4")
assert evaluate(illegal, f"OPEN C1 C3\nYOU ILLEGAL\n{best}\nEXTRA -")["score"] == 6
isolated = dict(pine, blocked=["D5", "E4"])
assert evaluate(isolated, "OPEN B4 C1 C3\nYOU NONE\nBEST NONE\nEXTRA -")["score"] == 6
remix = dict(pine, blocked=["B4", "D5"], first="C3")
assert oracle(remix) == {"open": ["C1", "C3"], "you": 3, "best": 3, "extra": "0"}


def spec(course):
    return f"Start {course['start']}\nFinish {course['finish']}\nBlocked {' '.join(course['blocked'])}"


assert nodes["setting"]["fields"]["text"] == spec(pine)
assert nodes["ask"]["fields"]["text"] == pine["first"]
assert (example / "island.txt").read_text().strip() == spec(island)
assert (example / "jump.txt").read_text().strip() == island["first"]
assert (example / "lantern.txt").read_text().strip() == spec(lantern)
assert (example / "lantern-jump.txt").read_text().strip() == lantern["first"]
assert nodes["director"]["fields"]["model"] == data["selected"]
assert all(nodes["director"]["fields"][k] == v for k, v in data["settings"].items())
mock = MockNanoGPT().start()
try:
    chat = "/api/v1/chat/completions"
    mock.script("POST", chat, [chat_response(saved[name]["reply"]) for name in ("pine", "island", "lantern")])
    wf = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
    assert not wf.warnings, wf.warnings
    for name in ("pine", "island", "lantern"):
        course = data["courses"][name]
        inputs = {} if name == "pine" else {"setting.text": spec(course), "ask.text": course["first"]}
        result = wf.run(inputs)
        assert not result.errors, result.errors
        assert result.nodes["director"].out["text"] == saved[name]["reply"]
    requests = mock.requests_to(chat)
    assert len(requests) == 3
    for req, course in zip(requests, (pine, island, lantern)):
        assert req.json["model"] == data["selected"]
        messages = req.json["messages"]
        user = [m["content"] for m in messages if m["role"] == "user"]
        assert user == [spec(course) + "\nFirst " + course["first"]], user
        system = [m["content"] for m in messages if m["role"] == "system"]
        assert len(system) == 1 and "OPEN" in system[0] and "EXTRA" in system[0]
        assert all(sq not in system[0] for sq in checks["SQUARES"])
    print("All three boards and committed jumps reached the route finder. Replies were saved intact.")
finally:
    mock.stop()
