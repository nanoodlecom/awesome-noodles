"""Verify saved routes and replay the map-to-trip wires without a provider."""
from base64 import b64decode
import json
import runpy

from recipe_validation import ROOT, MockNanoGPT, Workflow, chat_response, graph_path

evidence = ROOT / "evidence" / "metro-map-audit"
checks = runpy.run_path(str(evidence / "score.py"))
score, index_matches = checks["score"], checks["index_matches"]
runs = {r["trial"]: r for r in json.loads((evidence / "trips.json").read_text(encoding="utf-8"))}


# Bad train directions, invented interchanges, skipping a stop, bad totals
# and a valid route requiring an extra change must all lose full credit.
def complete(card):
    return score("ternhaven", "Bell to Reef", card)["complete"]


bell = runs["bell-inventory"]["card"]
index = runs["bell-inventory"]["index"]
assert not index_matches("ternhaven", index.replace("Gull", "Ghost"))
assert not index_matches("ternhaven", index + "\nClock: A, C")
assert complete(bell)
assert not complete(bell.replace("toward Beach", "toward Market"))
assert not complete(bell.replace(" → Gull", "").replace("6 stops", "5 stops"))
assert not complete(bell.replace("2 transfers", "1 transfer"))
assert not complete("Line A toward Beach | Bell → Gull → Clock\n"
                    "Line C toward Reef | Clock → Hill → Reef\n4 stops · 1 transfer")

extra_change = ("Line 1 toward Pine | Mill → Forum\n"
                "Line 3 toward Zoo | Forum → Port → Pond\n"
                "Line 2 toward Gate | Pond → Gate\n4 stops · 2 transfers")
detour = score("night-orchard", "Mill to Gate", extra_change)
assert detour["legs"] == "3/3" and detour["counts"] and not detour["complete"]
assert detour["best"] == [1, 6]
assert not score("ternhaven", "Cove to Elm", bell)["withheld"]

# A fresh trip uses the uploaded map and the text override. The reader
# gets no itinerary. The next step only gets the index and the trip.
network = "tencent/hy4.1-flash"
mock = MockNanoGPT().start()
try:
    graph = Workflow.load(graph_path("metro-map-audit"), base_url=mock.base_url, api_key="test-key")
    assert not graph.warnings, graph.warnings
    for name in ("bell-inventory", "mill-inventory", "elm-inventory"):
        run = runs[name]
        assert index_matches(run["map"], run["index"])
        metric = "withheld" if name == "elm-inventory" else "complete"
        assert score(run["map"], run["trip"], run["card"])[metric]
        source = evidence / (run["map"] + ".png")
        inputs = {"map.image": source}
        if name != "bell-inventory":
            inputs["brief.text"] = run["trip"]
        path = "/api/v1/chat/completions"
        before = len(mock.requests_to(path))
        mock.script("POST", path, [chat_response(run["index"]), chat_response(run["card"])])
        result = graph.run(inputs)
        assert not result.errors, result.errors
        reader, planner = [r.json for r in mock.requests_to(path)[before:]]
        assert reader["model"] == planner["model"] == network
        assert run["trip"] not in str(reader)
        picture = next(part for part in reader["messages"][-1]["content"] if part["type"] == "image_url")
        assert b64decode(picture["image_url"]["url"].split(",")[1]) == source.read_bytes()
        request = planner["messages"][-1]["content"]
        assert request == run["index"] + "\n\nRequested trip\n" + run["trip"]
        assert result.nodes["checker"].out["text"] == run["card"]
finally:
    mock.stop()
print("Metro route checks passed for both maps and the missing destination")
