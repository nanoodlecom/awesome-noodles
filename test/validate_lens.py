"""Exercise the real crops and two prompts on a local image fixture."""
import base64
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image, ImageDraw

from recipe_validation import MockNanoGPT, Workflow, graph_path, image_response, read_graph

GRAPH = graph_path("lens-check")
EVIDENCE = Path(GRAPH).parents[1] / "evidence" / "lens-check"
sys.path.insert(0, str(EVIDENCE))
from measure import guess_counts, load, measure


def test_cards():
    # Different colors on each side of the center catch horizontal flips.
    picture = Image.new("RGB", (1536, 1536), "midnightblue")
    draw = ImageDraw.Draw(picture)
    draw.rectangle((350, 450, 1210, 1170), fill="darkorange")
    draw.rectangle((672, 672, 767, 863), fill="crimson")
    draw.rectangle((768, 672, 863, 863), fill="teal")
    for y in range(678, 863, 23):
        draw.rectangle((673, y, 861, y + 6), fill="ivory")
    raw = BytesIO()
    picture.save(raw, "PNG")
    fixture = base64.b64encode(raw.getvalue()).decode("ascii")
    nodes = {n["id"]: n for n in read_graph(GRAPH)["nodes"]}
    endpoint = "/v1/images/generations"
    cases = [{}, {"setting": "A canvas satchel", "style": "Sew a red sailboat patch onto its flap."}]
    with MockNanoGPT() as mock:
        mock.script("POST", endpoint, [image_response(b64_list=[fixture]) for _ in cases])
        workflow = Workflow.load(GRAPH, base_url=mock.base_url, api_key="test-key")
        assert not workflow.warnings, workflow.warnings
        for index, changes in enumerate(cases):
            result = workflow.run({key + ".text": value for key, value in changes.items()})
            assert not result.errors, result.errors
            requests = mock.requests_to(endpoint)
            assert len(requests) == index + 1
            body = requests[-1].json
            assert body["model"] == "meta/muse-image-2" and body["size"] == "1:1" and body["n"] == 1
            fields = [changes.get(key, nodes[key]["fields"]["text"]) for key in ("setting", "style")]
            assert body["prompt"] == nodes["j0"]["fields"]["sep"].join(fields)
            cards = []
            for name, size in (("clue", 512), ("hint", 768), ("reveal", 1024)):
                assert nodes[name]["name"] in result.outputs
                card = Image.open(BytesIO(result.nodes[name].out["image"].bytes())).convert("RGB")
                assert card.size == (size, size), (name, card.size)
                cards.append(card)
            stats = measure(*cards)
            assert stats["both_match"] and stats["texture_target"], stats
            assert not measure(cards[1], cards[0], cards[2])["both_match"]
            assert not measure(Image.new("RGB", (512, 512)), *cards[1:])["texture_target"]


def test_saved_cards():
    for label in ("plain", "side", "round-1", "round-2", "round-3"):
        cards = [load(EVIDENCE / f"{label}-{n}.jpg") for n in (1, 2, 3)]
        result = measure(*cards)
        assert result["both_match"] and result["texture_target"], (label, result)
    other_detail = load(EVIDENCE / "round-1-1.jpg")
    assert not measure(other_detail, cards[1], cards[2])["both_match"]

    # A blank response is an incomplete test, even on the hardest clue.
    trial = {"accepted_nouns": ["shoe", "sneaker"],
             "guesses": {"Mistral": ["glove", "sneaker", "shoe"],
                         "Ling": ["jacket", "bottle", "red sneaker"]}}
    assert guess_counts(trial)["progression_target"]
    trial["guesses"]["Ling"][0] = ""
    assert not guess_counts(trial)["progression_target"]


if __name__ == "__main__":
    test_cards()
    test_saved_cards()
    print("Two camera requests each produced one close-up, one hint and one matching reveal.")
