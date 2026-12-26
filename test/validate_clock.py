"""Exercise both image inputs, walking time and scoring without spending credit."""
import base64
import json
from pathlib import Path
from runpy import run_path

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path
from nanoodle.errors import NanoodleError

graph = graph_path("clock-check")
folder = Path(graph).resolve().parents[1] / "evidence" / "clock-check"
saved = json.loads((folder / "readings.json").read_text(encoding="utf-8"))
metrics = run_path(str(folder / "score.py"))
score, expected = metrics["score"], metrics["expected"]
route = "/api/v1/chat/completions"

# A wrong hand must fail even when the final arithmetic looks right.
sample = "\n".join(expected("gold"))
assert score("gold", sample)["pass"]
assert score("gold", sample.replace("11:47", "11:46"))["now"]["long_degrees"] == 6
assert score("gold", sample.replace("11:47", "12:47"))["now"]["short_degrees"] == 30
assert score("gold", sample.replace("12:05", "11:59"))["train"]["minutes"] == 6
assert not score("gold", sample.replace("Early", "Late"))["pass"]
assert not score("gold", "")["pass"]
for row in saved["runs"]:
    assert score(row["case"], row["answer"], row.get("walk")) == row["score"]

winner = saved["selected"]
settings = saved["variants"][winner]
tests = [row for row in saved["runs"] if row["variant"] == winner]
assert any(row["case"] == "gold" and "walk" not in row and row["score"]["pass"] for row in tests)
assert any(row["case"] != "gold" and row["score"]["pass"] for row in tests)
assert any("walk" in row for row in tests)
with MockNanoGPT() as mock:
    wf = Workflow.load(graph, api_key="test-key", base_url=mock.base_url)
    assert not wf.warnings, wf.warnings
    for missing, present in (("now", "train"), ("train", "now")):
        try:
            wf.run({present + ".image": (folder / f"gold-{present}.png").read_bytes()})
        except NanoodleError as exc:
            label = {"now": "Now", "train": "Departure"}[missing]
            assert "missing" in str(exc).lower() and label in str(exc), str(exc)
        else:
            raise AssertionError("Both clock images must be required")
    assert not mock.requests_to(route)

    mock.script("POST", route, [chat_response(row["answer"]) for row in tests])
    for i, row in enumerate(tests, 1):
        case = row["case"]
        images = [folder / f"{case}-{name}.png" for name in ("now", "train")]
        inputs = {"now.image": images[0].read_bytes(), "train.image": images[1].read_bytes()}
        walk = row.get("walk", metrics["CASES"][case][2])
        if "walk" in row or case != "gold":
            inputs["ask.text"] = str(walk)
        result = wf.run(inputs)
        assert not result.errors, result.errors
        assert result.outputs["Platform result"] == row["answer"]
        requests = mock.requests_to(route)
        assert len(requests) == i
        body = requests[-1].json
        assert body["model"] == settings["model"]
        assert body["max_tokens"] == int(settings["maxTokens"])
        assert body["temperature"] == float(settings["temperature"])
        assert body["reasoning_effort"] == settings["reasoningEffort"]
        system, user = body["messages"]
        assert system["content"] == settings["system"]
        text, now, train = user["content"]
        assert text == {"type": "text", "text": str(walk)}
        for part, image in zip((now, train), images):
            assert part["type"] == "image_url"
            header, data = part["image_url"]["url"].split(",", 1)
            assert header == "data:image/png;base64"
            assert base64.b64decode(data, validate=True) == image.read_bytes()
print("Checked both clock uploads, walking times, hand errors and saved replies.")
