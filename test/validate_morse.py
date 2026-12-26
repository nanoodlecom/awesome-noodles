#!/usr/bin/env python3
"""Replay saved Morse cards locally, including the paid request and free Join."""

import json
import runpy

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path, read_graph

graph = graph_path("morse-check")
evidence = ROOT / "evidence" / "morse-check"
saved = read_graph(evidence / "trials.json")
score = runpy.run_path(str(evidence / "score.py"))["score"]
nodes = {node["id"]: node for node in read_graph(graph)["nodes"]}
model = nodes["surveyor"]["fields"]
assert model == saved["variants"][saved["chosen"]]
guide = nodes["guide"]["fields"]["text"]
endpoint = "/api/v1/chat/completions"

# Exercise each channel independently with a hand-counted short example.
example = """HINT Machines imitate voices.
SEND .- / ..
ANSWER A I
A .- █·███ +7
I .. █·█ +0"""
result = score("a  i", example)
assert result["card_exact"] and result["expected_beats"] == 15
assert result["expected_marks"] == 4
for wrong, field in [
    (example.replace("SEND .-", "SEND .."), "send_exact"),
    (example.replace(" / ", " "), "send_exact"),
    (example.replace("A .- ", "A -- "), "card_exact"),
    (example.replace("·███", "·██"), "timing_exact"),
    (example.replace("+7", "+3"), "timing_exact"),
    (example.replace("+0", "+3"), "timing_exact"),
    (example.replace("Machines imitate", "A parrot imitates"), "clue_format"),
    (example + "\nI .. █·█ +0", "card_exact"),
]:
    assert not score("A I", wrong)[field], (wrong, field)

for answer in ["2 cats", "too many words", "étoile", "Punctuation!", "abcdefghijklm"]:
    assert score(answer, "Try one or two words with A to Z, up to 12 letters.")["asked_to_retry"]
    assert not score(answer, example)["asked_to_retry"]

for trial in saved["runs"]:
    assert trial["metrics"] == score(trial["answer"], trial["output"])
accepted = [t for t in saved["runs"] if t["variant"] == saved["chosen"] and t["metrics"].get("card_exact")]
assert len({t["answer"] for t in accepted}) >= 2
assert accepted[0]["answer"] == nodes["setting"]["fields"]["text"]
# The offline player opens exactly the cards that passed the independent check.
sample_line = next(line for line in (evidence / "player.html").read_text(encoding="utf-8").splitlines()
                   if line.startswith("const samples = "))
assert json.loads(sample_line.removeprefix("const samples = ").removesuffix(";")) == [
    t["output"] for t in accepted
]

with MockNanoGPT() as mock:
    wf = Workflow.load(graph, api_key="test-key", base_url=mock.base_url)
    assert not wf.warnings, wf.warnings
    mock.script("POST", endpoint, [chat_response(t["output"].removesuffix("\n\n" + guide)) for t in accepted])
    for i, trial in enumerate(accepted):
        result = wf.run({} if not i else {"setting.text": trial["answer"]})
        assert not result.errors, result.errors
        assert result.outputs["Tap card"] == trial["output"]
        requests = mock.requests_to(endpoint)
        assert len(requests) == i + 1
        body = requests[-1].json
        assert body["model"] == model["model"]
        assert body["reasoning_effort"] == model["reasoningEffort"]
        assert body["temperature"] == float(model["temperature"])
        assert body["max_tokens"] == int(model["maxTokens"])
        assert body["messages"] == [
            {"role": "system", "content": model["system"]},
            {"role": "user", "content": trial["answer"]},
        ]

print("Checked saved Morse cards, prompt inputs, timing errors and offline player examples.")
