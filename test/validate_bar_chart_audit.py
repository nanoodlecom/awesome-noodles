"""Replay the saved corrections and check the request against each input file."""

from base64 import b64decode
import json
import sys

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path, read_graph
from nanoodle import NanoodleError

SAMPLES = ROOT / "evidence/bar-chart-audit"
sys.path.insert(0, str(SAMPLES))
from score import CASES, score


def check_scores(trials):
    selected = {}
    for run in trials["runs"]:
        case = run["case"]
        result = score(case, run["result"])
        if run["variant"] == "blind":
            # Preserve the partial last row of the two-step attempt.
            assert result["correct"] == 5 and result["unexpected"] == 1
            assert result["missed_alerts"] == 2 and result["false_alerts"] == 1
            continue
        assert result["correct"] == result["expected"] and not result["unexpected"]
        assert result["true_alerts"] == {"coffee": 5, "seats": 0, "depot": 2}[case]
        if run["variant"] == trials["selected"]:
            selected[case] = run
    assert selected.keys() == CASES.keys()
    sample = selected["coffee"]["result"]
    duplicate = sample + "\nOK | Mocha | 19 | 19"
    assert score("coffee", duplicate)["unexpected"] == 1
    guessed = sample.replace("CHECK | Flat white | ? | 31", "OK | Flat white | 31 | 31")
    assert score("coffee", guessed)["missed_alerts"] == 1
    return selected


def main():
    path = graph_path("bar-chart-audit")
    nodes = {n["id"]: n for n in read_graph(path)["nodes"]}
    trials = json.loads((SAMPLES / "trials.json").read_text(encoding="utf-8"))
    selected = check_scores(trials)
    assert not nodes["chart"]["fields"].get("image")
    expected_system = trials["prompts"][trials["selected"]]["checker"]["system"]
    endpoint = "/api/v1/chat/completions"
    with MockNanoGPT() as mock:
        workflow = Workflow.load(path, api_key="test-key", base_url=mock.base_url)
        assert not workflow.warnings, workflow.warnings
        try:
            workflow.run({})
        except NanoodleError as error:
            assert error.code == "missing-input" and error.node_id == "chart"
        else:
            raise AssertionError("The chart is required")
        assert not mock.requests_to(endpoint)

        for case, run in selected.items():
            source = (SAMPLES / f"{case}.txt").read_text(encoding="utf-8").strip()
            image = (SAMPLES / f"{case}.png").read_bytes()
            inputs = {"chart.image": image}
            if case != "coffee":
                inputs["brief.text"] = source
            mock.script("POST", endpoint, [chat_response(run["result"])])
            before = len(mock.requests_to(endpoint))
            result = workflow.run(inputs)
            assert not result.errors and result.nodes["checker"].out["text"] == run["result"]
            request, = mock.requests_to(endpoint)[before:]
            body = request.json
            assert body["model"] == trials["model"] and body["temperature"] == trials["temperature"]
            assert body["max_tokens"] == run["max_tokens"]
            assert body["messages"][0]["content"] == expected_system
            parts = body["messages"][-1]["content"]
            url, = (part["image_url"]["url"] for part in parts if part["type"] == "image_url")
            text, = (part["text"] for part in parts if part["type"] == "text")
            assert text == source and b64decode(url.split(",", 1)[1]) == image
    print("Verified chart and source pairs, required upload, saved answers and scores.")


if __name__ == "__main__":
    main()
