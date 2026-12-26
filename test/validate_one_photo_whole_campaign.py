"""Trace all three ad formats and verify the recorded hand checks offline."""

from base64 import b64decode, b64encode
import json
import runpy

from recipe_validation import (
    ROOT, MockNanoGPT, Workflow, graph_path, image_response, read_graph,
)


SLUG = "one-photo-whole-campaign"
EVIDENCE = ROOT / "evidence" / SLUG
GRAPH = graph_path("one-photo-whole-campaign")
NODES = {n["id"]: n for n in read_graph(GRAPH)["nodes"]}
INPUTS = ["step1", "step2", "step3"]
DEFAULTS = [NODES[node]["fields"]["text"] for node in INPUTS]
CUSTOM = [
    "Rich burgundy fabric in morning light.",
    "Rose petals with pearl drops.",
    "FRESH BLOOMS!\n2 FOR $8",
]
SIZES = {"1:1": "edit1", "16:9": "edit2", "2:3": "edit3"}
ROUTE = "/v1/images/generations"
mock_file = ROOT / "test" / "fixtures" / "composition-blue.png"
mock_png = b64encode(mock_file.read_bytes()).decode("ascii")

assert NODES["src"]["name"] == "Product photo"
assert NODES["src"]["type"] == "upload" and not NODES["src"]["fields"].get("image")
assert not any("YUZU" in n["fields"].get("sep", "") for n in NODES.values())
with MockNanoGPT() as server:
    graph = Workflow.load(GRAPH, base_url=server.base_url, api_key="test-key")
    assert not graph.warnings, graph.warnings
    for photo, words in (("yuzu-tea.png", DEFAULTS), ("rose-soap.png", CUSTOM)):
        source = EVIDENCE / photo
        inputs = {"src.image": source.read_bytes()}
        if words is CUSTOM:
            inputs.update({node + ".text": text for node, text in zip(INPUTS, words)})
        server.reset()
        server.script("POST", ROUTE, [image_response(b64_list=[mock_png]) for _ in SIZES])
        result = graph.run(inputs)
        assert not result.errors, result.errors
        assert len(server.requests) == len(SIZES)
        requests = {r.json["size"]: r.json for r in server.requests_to(ROUTE)}
        assert requests.keys() == SIZES.keys()
        prompts = set()
        for size, output in SIZES.items():
            sent = requests[size]
            assert sent["model"] == "meta/muse-image-2" and sent["n"] == 1
            assert b64decode(sent["imageDataUrl"].split(",")[1]) == source.read_bytes()
            prompt = sent["prompt"]
            assert prompt.startswith(words[0] + "\n" + words[1]) and prompt.endswith(words[2])
            if words is CUSTOM:
                assert all(old not in prompt for old in DEFAULTS)
            prompts.add(prompt)
            assert result.nodes[output].out["image"]
        assert len(prompts) == 3

print("Both photos and all three text inputs reached three distinct layouts.")

# Score the public files from their independent visual readings. A leading
# quote or dropped punctuation must lower the result even if every word matches.
scorer = runpy.run_path(str(EVIDENCE / "score.py"))
record = json.loads((EVIDENCE / "scores.json").read_text(encoding="utf-8"))
assert set(record["keys"]) == {"yuzu-tea", "rose-soap"}
assert DEFAULTS[2].splitlines() == ["STEEP THE SUN.", "20% OFF"]
for run in record["runs"]:
    key = record["keys"][run["product"]]
    assert run["cost_usd"] == 0.03
    assert {i["format"] for i in run["images"]} == {"post", "banner", "poster"}
    for row in run["images"]:
        observed, contrast = scorer["verify"](row, key)
        assert len(observed) == 10
        assert row["score"] == sum(observed.values())
        assert contrast is None or contrast >= 1

key = record["keys"]["yuzu-tea"]
sample = record["runs"][0]["images"][0]
assert sample["format"] == "post"
for field, miss, metric in (
    ("headline", "“STEEP THE SUN.", "headline"),
    ("headline", "STEEP THE SUN", "headline"),
    ("offer", "20 OFF", "offer"),
    ("extra", "SALE", "no_extra_text"),
    ("label", "YUZU TEE", "label"),
    ("logo", "orange half sun over two cream waves", "logo"),
):
    result = scorer["checks"]({**sample, field: miss}, key, (1024, 1024))
    assert not result[metric]
assert not scorer["checks"](sample, key, (1024, 512))["ratio"]
print("The saved readings match their files and catch punctuation, price, packaging and size changes.")
