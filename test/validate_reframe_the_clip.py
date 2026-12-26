"""Replay the crop plans with the two original videos and a local model stub."""

from base64 import b64decode
from io import BytesIO
import json
import sys

from PIL import Image, ImageChops, ImageStat

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path, read_graph
from nanoodle import NanoodleError

SAMPLES = ROOT / "evidence/reframe-the-clip"
sys.path.insert(0, str(SAMPLES))
from measure import bounds, fixed_center, parse, score


def check_frames(result, parts, case):
    """Check actual frame order by locating the painted body in each JPEG."""
    assert len(parts) == 5
    for i, part in enumerate(parts):
        src = b64decode(part["image_url"]["url"].split(",", 1)[1])
        assert src == result.nodes["frames1"].out[f"frame{i+1}"].bytes()
        wide = Image.open(BytesIO(src)).convert("RGB")
        assert wide.size == (640, 360)
        band = wide
        if case == "ferry":
            band = wide.crop((0, 212, 640, 284))
        if case == "red":
            band = wide.crop((0, 0, 640, 150))
        pixels = getattr(band, "get_flattened_data", band.getdata)()
        xs = []
        for k, (r, g, b) in enumerate(pixels):
            if ((case == "orange" and r > 225 and 87 < g < 149 and b < 80)
                    or (case == "blue" and r < 80 and 125 < g < 201 and b > 214)
                    or (case == "ferry" and r > 230 and g > 140 and b < 80)
                    or (case == "red" and r > 205 and g < 95 and b < 127)):
                xs.append(k % 640)
        left, right = bounds(case, i)[0]
        assert abs(min(xs) - left) <= 6 and abs(max(xs) - right) <= 6, (case, i)

        jpeg = result.nodes[f"crop{i}"].out["image"].bytes()
        crop = Image.open(BytesIO(jpeg)).convert("RGB")
        assert crop.size == (180, 320)
        # FFmpeg rounds to whole pixels when scaling and cropping.
        reference = wide.resize((180, 320), box=(218.75, 0, 421.25, 360))
        delta = ImageStat.Stat(ImageChops.difference(crop, reference))
        assert max(delta.mean) < 12, (case, i, delta.mean)


def main():
    path = graph_path("reframe-the-clip")
    nodes = {n["id"]: n for n in read_graph(path)["nodes"]}
    assert not nodes["clip"]["fields"].get("video")
    trials = json.loads((SAMPLES / "trials.json").read_text(encoding="utf-8"))
    runs = {r["name"]: r for r in trials["runs"]}
    for name, run in runs.items():
        assert score(run["case"], run["reply"]) == run["score"], name
        assert fixed_center(run["case"]) == trials["fixed_center"][run["case"]]
    assert runs["direct"]["score"]["false_both"] == 1
    assert runs["direct"]["score"]["main_frames_inside"] == 74
    assert runs["swap"]["score"]["main_frames_inside"] == 0
    assert fixed_center("orange")["main_frames_inside"] == 29
    selected = [r for r in runs.values() if r["variant"] == trials["selected"]]
    assert {r["case"] for r in selected} == {"orange", "ferry", "blue", "red"}
    best, = (r for r in selected if r["case"] == "orange")
    assert best["score"]["accepted"] and best["score"]["main_frames_inside"] == 97
    center = parse(best["reply"])[0][0]
    assert not score("orange", best["reply"].replace(f"{center}%", "5%", 1))["accepted"]
    assert not score("orange", best["reply"] + "\n" + best["reply"])["accepted"]
    assert not score("orange", best["reply"].replace("WIDE", "BOTH", 1))["accepted"]
    endpoint = "/api/v1/chat/completions"
    with MockNanoGPT() as mock:
        workflow = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
        assert not workflow.warnings, workflow.warnings
        try:
            workflow.run({})
        except NanoodleError as error:
            assert "missing required input" in str(error) and "Wide clip" in str(error)
        else:
            raise AssertionError("The graph must require a video")
        assert not mock.requests_to(endpoint)

        for run in selected:
            sample = "blue" if run["case"] == "blue" else run["clip"].split(".")[0]
            assert (SAMPLES / f"{sample}-plan.txt").read_text(encoding="utf-8").strip() == run["reply"]
            inputs = {"clip.video": (SAMPLES / run["clip"]).read_bytes()}
            if run["case"] != "orange":
                inputs["ask.text"] = run["priority"]
            mock.script("POST", endpoint, [chat_response(run["reply"])])
            before = len(mock.requests_to(endpoint))
            result = workflow.run(inputs)
            assert not result.errors and result.nodes["reader1"].out["text"] == run["reply"]
            request, = mock.requests_to(endpoint)[before:]
            body = request.json
            assert body["model"] == run["model"]
            for option in ("max_tokens", "temperature", "reasoning_effort"):
                assert body[option] == trials[option]
            system, user = body["messages"]
            assert system["content"] == trials["prompts"][run["variant"]]
            text, *pictures = user["content"]
            assert text == {"type": "text", "text": run["priority"]}
            check_frames(result, pictures, run["case"])
    print("Verified the video input, subject swap, frame order, center crops and recorded coverage.")


if __name__ == "__main__":
    main()
