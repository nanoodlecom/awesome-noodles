#!/usr/bin/env python3
"""Replay the recorded SRT responses with an offline provider, then test corruptions."""
import json
import runpy
import subprocess
import sys

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path, read_graph

path = graph_path("caption-the-clip")
samples = ROOT / "evidence" / "caption-the-clip"
scorer = runpy.run_path(str(samples / "score.py"))
grade = scorer["grade"]
trials = json.loads((samples / "trials.json").read_text())
steps = {n["id"]: n for n in read_graph(path)["nodes"] if n["type"] != "comment"}
assert {k: n["type"] for k, n in steps.items()} == {"brief": "text", "cues": "llm"}
model = steps["cues"]["fields"]["model"]
assert model == trials["selected"]
selected = [r for r in trials["runs"] if r["chosen"]]
assert [r["input"] for r in selected] == ["umbrella.txt", "parcel.txt"]


def load(filename):
    return (samples / filename).read_text(encoding="utf-8").strip()


assert steps["brief"]["fields"]["text"] == load("umbrella.txt")
chat = "/api/v1/chat/completions"
with MockNanoGPT() as mock:
    wf = Workflow.load(path, api_key="test-key", base_url=mock.base_url)
    assert not wf.warnings
    for row in [*selected, trials["overlap"]]:
        raw = load(row["input"])
        reply = load(row["output"])
        mock.script("POST", chat, [chat_response(reply)])
        result = wf.run({} if row["input"] == "umbrella.txt" else {"Timed lines": raw})
        assert not result.errors and result.nodes["cues"].out["text"] == reply
        body = mock.requests_to(chat)[-1].json
        assert body["model"] == row["model"] == model
        assert body["messages"] == [{"role": "system", "content": steps["cues"]["fields"]["system"]},
                                   {"role": "user", "content": raw}]
    assert len(mock.requests_to(chat)) == 3

# A parser that awards a perfect grade to a missing last cue or an edited
# amount would hide the exact failures that matter to a viewer.
raw = load("parcel.txt")
srt = load(selected[-1]["output"])
assert not grade(raw, srt.rsplit("\n\n", 1)[0])["final"]
assert not grade(raw, srt.replace("$7.50", "$75"))["valid"]
assert not grade(raw, srt.replace("00:01:03,250", "00:01:03,251"))["valid"]
assert not grade(raw, "SRT\n" + srt)["valid"]
try:
    scorer["transcript"]("0 1.5 first\n1.499 3 second")
except ValueError as err:
    assert "row 2" in str(err)
else:
    raise AssertionError("missed a one-millisecond overlap")
subprocess.run([sys.executable, str(samples / "score.py")], check=True)
print("Timed transcript, simulated replies, FFprobe checks and damaged subtitle cases passed")
