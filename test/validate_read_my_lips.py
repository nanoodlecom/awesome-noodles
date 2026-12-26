#!/usr/bin/env python3
"""Exercise the silent game through an offline provider with real MP4s.

Check the four JPEGs arriving at the mock by inspecting the animated light
and mouth shape. Only the labels and stills should be part of the question.
Scores in the archive are rechecked against the programmed key separately.
"""
import base64
import io
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile

from PIL import Image
from recipe_validation import MockNanoGPT, ROOT, Workflow, chat_response, graph_path, read_graph
from nanoodle import NanoodleError

GRAPH = graph_path("read-my-lips")
SAMPLES = ROOT / "evidence" / "read-my-lips"
CHAT = "/api/v1/chat/completions"
nodes = {n["id"]: n for n in read_graph(GRAPH)["nodes"]}
default = nodes["ask"]["fields"]["text"]
alternate = (SAMPLES / "reef.txt").read_text()
records = json.loads((SAMPLES / "trials.json").read_text())
chosen = [r for r in records["runs"] if r["model"] == nodes["reader"]["fields"]["model"]]
assert {r["clip"] for r in chosen} == {"orbit", "reef", "eclipse"}
assert nodes["frames"]["fields"] == {"frames": "4", "gap": "1", "dir": "start", "startSec": "0.5"}


def rendered_cue(part, position):
    # Only for these 480 px cartoon fixtures. The four lights show the
    # beat, and dark pixels around the mouth separate the drawn poses.
    url = part["image_url"]["url"]
    assert url.startswith("data:image/jpeg;base64,")
    picture = Image.open(io.BytesIO(base64.b64decode(url.partition(",")[2]))).convert("RGB")
    assert picture.size == (480, 480)
    pixel = picture.getpixel
    assert max(range(4), key=lambda i: pixel((171 + 46*i, 441))[0]) == position
    dark = [(x, y) for x in range(188, 292, 2) for y in range(253, 321, 2)
            if max(pixel((x, y))) < 120]
    assert dark, "empty mouth"
    x, y = zip(*dark)
    if len(dark) > 1100:
        return "X"
    if max(x) - min(x) < 48:
        return "OO"
    if max(y) - min(y) < 21:
        return "M"
    return "AH" if len(dark) > 600 else "EE"


# The offline game must use the same movie stills, real opponent replies
# and independent answer keys as the public evidence.
scorer = run_path(str(SAMPLES / "score.py"))
assert scorer["hits"]("orbit", ["AH", "M", "OO", "EE"]) == 2
assert scorer["hits"]("orbit", ["OO", "M"]) == 0
assert scorer["hits"]("reef", ["?"] * 4) == 0
game = (SAMPLES / "play.html").read_text()
rounds, _ = json.JSONDecoder().raw_decode(game.split("const rounds = ", 1)[1])
assert [r["host"] for r in rounds] == ["Orbit", "Reef"]
for game_round in rounds:
    name = game_round["host"].lower()
    trial = next(r for r in chosen if r["clip"] == name)
    assert game_round["bot"] == trial["reply"].splitlines()[0].split()
    assert game_round["key"] == scorer["key"](name)
    assert base64.b64decode(game_round["image"]) == (SAMPLES / f"{name}.webp").read_bytes()

with tempfile.TemporaryDirectory() as tmp, MockNanoGPT() as mock:
    # Even if the sender forgets to mute a recording, audio stays local.
    tone = Path(tmp) / "tone.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(SAMPLES / "orbit.mp4"),
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=4",
                    "-c:v", "copy", "-c:a", "aac", str(tone)], check=True)
    workflow = Workflow.load(GRAPH, api_key="test-key", base_url=mock.base_url)
    assert not workflow.warnings
    try:
        workflow.run({})
    except NanoodleError as err:
        assert err.code == "missing-input"
    else:
        raise AssertionError("empty video must stop before inference")
    assert not mock.requests_to(CHAT)

    expected = {"orbit": "OO M AH EE", "reef": "EE AH EE OO", "eclipse": "X X X X"}
    for example in chosen:
        name = example["clip"]
        args = {"Silent clip": tone if name == "orbit" else SAMPLES / f"{name}.mp4"}
        if name == "reef":
            args["Code words"] = alternate
        mock.script("POST", CHAT, [chat_response(example["reply"])])
        result = workflow.run(args)
        assert not result.errors
        assert result.nodes["reader"].out["text"] == example["reply"]
        body = mock.requests_to(CHAT)[-1].json
        assert body["model"] == example["model"]
        system, user = body["messages"]
        assert system["role"] == "system"
        assert user["role"] == "user"
        prompt, *photos = user["content"]
        assert prompt == {"type": "text", "text": alternate if name == "reef" else default}
        assert [p["type"] for p in photos] == ["image_url"] * 4
        assert " ".join(scorer["key"](name)) not in system["content"] + prompt["text"]
        assert " ".join(rendered_cue(p, i) for i, p in enumerate(photos)) == expected[name]
    assert len(mock.requests_to(CHAT)) == len(chosen)

subprocess.run([sys.executable, str(SAMPLES / "score.py")], check=True)
print("Verified four ordered stills, local-only audio, editable legend and recorded scores")
