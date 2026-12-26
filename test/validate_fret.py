#!/usr/bin/env python3
"""Send the actual diagram and practice question to a local mock. No live requests."""
import base64
import json
from pathlib import Path
from runpy import run_path

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path
from nanoodle.errors import NanoodleError

graph = graph_path("fret-check")
samples = Path(graph).resolve().parents[1] / "evidence" / "fret-check"
saved = json.loads((samples / "readings.json").read_text(encoding="utf-8"))
metrics = run_path(str(samples / "score.py"))
score = metrics["score"]
charts = metrics["CHARTS"]
route = "/api/v1/chat/completions"

mock = MockNanoGPT().start()
try:
    wf = Workflow.load(graph, api_key="test-key", base_url=mock.base_url)
    assert not wf.warnings, wf.warnings
    try:
        wf.run({})
    except NanoodleError as exc:
        assert exc.code == "missing-input" and "chart.image" in str(exc)
    else:
        raise AssertionError("A blank chart should fail before a request")
    assert not mock.requests_to(route)

    winner = saved["winner"]
    examples = [r for r in saved["runs"] if r["variant"] == winner]
    assert sorted(r["chart"] for r in examples) == sorted(charts)
    # Test the scorer on a fret error, a guessed finger and a wrong starting string.
    good = next(r["answer"] for r in examples if r["chart"] == "indigo")
    assert score("indigo", good.replace("fret 2", "fret 3", 1)) == (5, 1, 0, 0)
    assert score("indigo", good.replace("fret 2", "fret 2 ring", 1)) == (6, 1, 0, 1)
    assert score("indigo", good.replace("Start on string 4", "Start on string 5")) == (6, 0, 0, 0)
    config = saved["variants"][winner]
    mock.script("POST", route, [chat_response(r["answer"]) for r in examples])
    for i, reading in enumerate(examples):
        chart = reading["chart"]
        expected_labels = len(charts[chart][1].replace("-", ""))
        assert score(chart, reading["answer"]) == (6, 1, expected_labels, 0), chart
        png = samples / (chart + ".png")
        inputs = {"chart.image": png}
        if "question" in reading:
            inputs["ask.text"] = reading["question"]
        result = wf.run(inputs)
        assert not result.errors, result.errors
        assert result.outputs["Play it string by string"] == reading["answer"]
        requests = mock.requests_to(route)
        assert len(requests) == i + 1
        body = requests[-1].json
        assert body["model"] == config["model"]
        assert body["temperature"] == config["temperature"]
        assert body["max_tokens"] == config["maxTokens"]
        assert body["reasoning_effort"] == config["reasoningEffort"]
        system, user = body["messages"]
        assert system["role"] == "system"
        assert system["content"] == config["system"]
        assert user["role"] == "user"
        question, picture = user["content"]
        assert question == {"type": "text", "text": reading.get("question", saved["question"])}
        assert picture["type"] == "image_url"
        prefix, data = picture["image_url"]["url"].split(",", 1)
        assert prefix == "data:image/png;base64"
        assert base64.b64decode(data, validate=True) == png.read_bytes()
    print("Scored all five readings. Verified one request per diagram and none for a blank input.")
finally:
    mock.stop()
