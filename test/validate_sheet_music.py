"""Check the staff images, the beat scorer, and the real graph with local replies."""

import base64
import json
import runpy

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path


SAMPLES = ROOT / "evidence" / "sheet-music-check"
KEYS = json.loads((SAMPLES / "key.json").read_text())
MODEL = "google/gemini-4-helium"


def check_scores():
    scoring = runpy.run_path(str(SAMPLES / "score.py"))
    score = scoring["score"]
    scoring["main"]()
    readings = json.loads((SAMPLES / "readings.json").read_text())
    selected = [trial for trial in readings if trial["model"] == MODEL]
    assert {trial["sample"] for trial in selected} == set(KEYS)
    for trial in selected:
        bars = KEYS[trial["sample"]]["bars"]
        assert trial["reply"].splitlines() == [
            f"Bar {i} | {row}" for i, row in enumerate(bars, 1)
        ]
    bars = KEYS["lower"]["bars"]
    chart = "\n".join(f"Bar {i} | {row}" for i, row in enumerate(bars, 1))
    assert score(bars, chart) == {
        "pitch": "6/6", "duration": "6/6", "both": "6/6", "beat": "8/8", "bar": "2/2"
    }
    wrong_pitch = score(bars, chart.replace("A4", "?", 1))
    assert wrong_pitch["pitch"] == "5/6" and wrong_pitch["duration"] == "6/6"
    moved_hold = score(bars, chart.replace("G4 E4 -", "G4 - E4"))
    assert moved_hold["pitch"] == "6/6" and moved_hold["duration"] == "4/6"
    assert moved_hold["bar"] == "1/2" and moved_hold["beat"] == "6/8"
    assert score(bars, chart + " C5")["both"] == "6/7"
    assert score(bars, chart + " extra words")["beat"] == "0/8"
    assert score(bars, chart.replace("Bar 2", "Bar 3"))["bar"] == "0/2"
    assert score(bars, "RETAKE")["beat"] == "0/8"
    assert score(bars, chart.splitlines()[0])["both"] == "3/6"


def check_graph():
    path = graph_path("sheet-music-check")
    mock = MockNanoGPT()
    mock.start()
    try:
        reader = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
        assert not reader.warnings, reader.warnings
        route = "/api/v1/chat/completions"
        replies = ["Bar 1 | ? ? ? ?", "RETAKE"]
        mock.script("POST", route, [chat_response(text) for text in replies])
        for name, reply in zip(("lower", "upper"), replies):
            image = (SAMPLES / f"{name}.png").read_bytes()
            inputs = {"Staff image": image}
            if name == "upper":
                inputs["Bars to read"] = "Read bar 2 only."
            result = reader.run(inputs)
            assert not result.errors, result.errors
            assert result.nodes["surveyor"].out["text"] == reply
            request = mock.requests_to(route)[-1].json
            assert request["model"] == MODEL
            system, user = request["messages"]
            assert system["role"] == "system" and user["role"] == "user"
            text, picture = user["content"]
            assert text == {
                "type": "text",
                "text": inputs.get("Bars to read", "Read all the bars in order."),
            }
            assert picture["type"] == "image_url"
            prefix, encoded = picture["image_url"]["url"].split(",", 1)
            assert prefix == "data:image/png;base64"
            assert base64.b64decode(encoded) == image
            for line in KEYS[name]["bars"]:
                assert line not in system["content"], "answer leaked into the prompt"
        assert len(mock.requests) == len(replies), "unexpected extra requests"
    finally:
        mock.stop()


if __name__ == "__main__":
    check_scores()
    check_graph()
    print("Checked scores, both image uploads, bar selection, and local replies.")
