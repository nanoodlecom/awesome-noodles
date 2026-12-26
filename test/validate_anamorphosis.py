"""Offline check of the two inputs and the real stretch and reveal."""
import base64
from io import BytesIO

from PIL import Image, ImageDraw

from recipe_validation import MockNanoGPT, Workflow, graph_path, image_response, read_graph


path = graph_path("anamorphosis-check")
graph = read_graph(path)
assert [(link["from"]["node"], link["to"]["node"]) for link in graph["links"]
        if link["from"]["port"] == "image"] == [("paint", "stretch"), ("stretch", "squeeze")]


def run(inputs, word, scene, side):
    """Use an off-center disc to catch a crop, reflection or identity pass."""
    card = Image.new("RGB", (256, 256), "white")
    ImageDraw.Draw(card).ellipse((side, 32, side + 63, 95), fill="red")
    raw = BytesIO()
    card.save(raw, "PNG")
    png = base64.b64encode(raw.getvalue()).decode("ascii")
    endpoint = "/v1/images/generations"
    with MockNanoGPT() as mock:
        mock.script("POST", endpoint, [image_response(b64_list=[png])])
        wf = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
        assert not wf.warnings, wf.warnings
        result = wf.run(inputs)
        assert not result.errors, result.errors
        request, = mock.requests_to(endpoint)
        body = request.json
        assert body["model"] == "meta/muse-image-2" and body["size"] == "1:1"
        assert body["n"] == 1
        assert body["prompt"].splitlines()[0] == word
        assert body["prompt"].endswith(scene)
        for name, size, sx, sy in [
            ("stretch", (3072, 256), 12, 1),
            ("squeeze", (768, 768), 3, 3),
        ]:
            image = Image.open(BytesIO(result.nodes[name].out["image"].bytes()))
            assert image.size == size
            box = image.getchannel("G").point(lambda g: 255 if g < 128 else 0).getbbox()
            expected = (side * sx, 32 * sy, (side + 64) * sx, 96 * sy)
            assert box and all(abs(a - b) <= 1 for a, b in zip(box, expected)), (name, box)


run({}, "COMET", "turquoise peaks.", 64)
run({"word.text": "DUSK", "setting.text": "A blue fishing boat."},
    "DUSK", "A blue fishing boat.", 144)
print("Postcard passed two local runs with a 12:1 stretch and square recovery.")
