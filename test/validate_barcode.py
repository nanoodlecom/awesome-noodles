"""Exercise both editable inputs and score saved reports without contacting a provider."""

from base64 import b64decode
import json
import re
import sys

from PIL import Image

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path
from nanoodle import NanoodleError

SAMPLES = ROOT / "evidence/barcode-check"
sys.path.insert(0, str(SAMPLES))
from score import LABELS, expected, score


def check_fixtures():
    """Check a horizontal strip across the exact, flat UPC-A fixtures only."""
    patterns = ("0001101", "0011001", "0010011", "0111101", "0100011",
                "0110001", "0101111", "0111011", "0110111", "0001011")
    for case, labels in LABELS.items():
        with Image.open(SAMPLES / f"{case}.png") as image:
            gray = image.convert("L")
        for name, _, payload, (x1, y1, x2, y2) in labels:
            y = (y1 + y2) // 2
            strip = "".join("1" if gray.getpixel((x, y)) < 128 else "0" for x in range(x1, x2))
            ink = strip.strip("0")
            assert len(ink) == 95 * 4, name
            bits = ink[::4]
            assert "".join(bit * 4 for bit in bits) == ink
            assert bits[:3] == bits[-3:] == "101" and bits[45:50] == "01010"
            digits = bits[3:45] + bits[50:92].translate(str.maketrans("10", "01"))
            decoded = "".join(str(patterns.index(digits[i:i + 7])) for i in range(0, 84, 7))
            assert decoded == payload, name
            assert sum(int(d) * (3 if i % 2 == 0 else 1) for i, d in enumerate(decoded)) % 10 == 0


def check_reports(trials):
    selected = {}
    for run in trials["runs"]:
        case, report = run["case"], run["output"]
        assert score(case, report) == run["score"]
        if run["version"] == trials["selected"]:
            assert run["score"]["pass"]
            selected[case] = report
    assert selected.keys() == LABELS.keys()
    assert [row[4] for row in expected("soap")] == ["MATCH", "FIX PRINT", "RESCAN", "CHECK BOTH"]
    paper = selected["paper"]
    assert "?" in paper and score("paper", paper.replace("?", "018000605798"))["rows"] == 2
    invented = re.sub(r"\|\s*-\s*\|", "| 018000605798 |", paper, count=1)
    assert score("paper", invented)["invented_scans"] == 1
    dropped_zero = selected["soap"].replace("004927318846", "04927318846", 1)
    assert score("soap", dropped_zero)["printed"] == 3
    repeat = selected["tea"] + "\n" + selected["tea"].strip().splitlines()[-1]
    assert not score("tea", repeat)["pass"]
    return selected


def main():
    check_fixtures()
    trials = json.loads((SAMPLES / "trials.json").read_text(encoding="utf-8"))
    reports = check_reports(trials)
    setup = trials["versions"][trials["selected"]]
    endpoint = "/api/v1/chat/completions"
    with MockNanoGPT() as mock:
        workflow = Workflow.load(graph_path("barcode-check"), api_key="test-key", base_url=mock.base_url)
        assert not workflow.warnings, workflow.warnings
        try:
            workflow.run({})
        except NanoodleError as error:
            if hasattr(error, "code"):
                assert error.code == "missing-input" and error.node_id == "photo"
            else:
                assert "missing required input: Label photo" in str(error)
        else:
            raise AssertionError("A label photo is required")
        assert not mock.requests_to(endpoint)

        for case, report in reports.items():
            photo = (SAMPLES / f"{case}.png").read_bytes()
            table = (SAMPLES / f"{case}.txt").read_text(encoding="utf-8").strip()
            inputs = {"photo.image": photo}
            if case != "soap":
                inputs["setting.text"] = table
            mock.script("POST", endpoint, [chat_response(report)])
            before = len(mock.requests_to(endpoint))
            result = workflow.run(inputs)
            assert not result.errors and result.nodes["checker"].out["text"] == report
            request, = mock.requests_to(endpoint)[before:]
            body = request.json
            assert body["model"] == trials["model"]
            assert body["max_tokens"] == setup["max_tokens"]
            assert body["temperature"] == trials["temperature"]
            assert body["messages"][0]["content"] == setup["prompt"]
            parts = body["messages"][-1]["content"]
            url, = (part["image_url"]["url"] for part in parts if part["type"] == "image_url")
            text, = (part["text"] for part in parts if part["type"] == "text")
            assert text == table and b64decode(url.split(",", 1)[1]) == photo
    print("Verified sample bar pixels, stock lists, saved reports and offline request handling.")


if __name__ == "__main__":
    main()
