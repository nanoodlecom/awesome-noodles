"""Check the two requests, image handoff and sample measurements offline."""

import base64
from pathlib import Path
import runpy

from PIL import Image

from recipe_validation import ROOT, MockNanoGPT, Workflow, graph_path, image_response


def image(color):
    path = Path(__file__).parent / "fixtures" / f"composition-{color}.png"
    return base64.b64encode(path.read_bytes()).decode()


art, cover = image("blue"), image("red")
route = "/v1/images/generations"

with MockNanoGPT() as mock:
    workflow = Workflow.load(graph_path("chladni-check"), base_url=mock.base_url, api_key="test-key")
    assert not workflow.warnings, workflow.warnings
    custom = {
        "Sand motif": "Five lavender curls",
        "Sand texture": "Use fine white grains.",
        "Cover title": "CITY SAND",
        "Cover layout": "Set the name in the center.",
    }
    for overrides in ({}, custom):
        mock.reset()
        mock.script("POST", route, [image_response(b64_list=[art]), image_response(b64_list=[cover])])
        result = workflow.run(overrides)
        assert not result.errors, result.errors
        assert len(mock.requests) == 2
        paint, edit = (r.json for r in mock.requests_to(route))
        assert paint["model"] == edit["model"] == "meta/muse-image-2"
        assert paint["size"] == edit["size"] == "1:1"
        assert paint["n"] == edit["n"] == 1
        assert "imageDataUrl" not in paint
        assert edit["imageDataUrl"] == "data:image/png;base64," + art
        assert result["Album cover"].url == "data:image/png;base64," + cover
        motif = overrides.get("Sand motif", "eight pointed outer petals")
        title = overrides.get("Cover title", "DUST BLOOM")
        assert motif in paint["prompt"] and motif not in edit["prompt"]
        assert title not in paint["prompt"] and edit["prompt"].endswith(title)
        if overrides:
            assert paint["prompt"] == custom["Sand motif"] + "\n\n" + custom["Sand texture"]
            assert edit["prompt"] == custom["Cover layout"] + "\n\n" + custom["Cover title"]
            assert "DUST BLOOM" not in edit["prompt"] and "eight pointed" not in paint["prompt"]

evidence = ROOT / "evidence" / "chladni-check"
checks = runpy.run_path(str(evidence / "measure.py"))
measure = checks["measure"]
assert measure(Image.new("L", (256, 256)), 8) == (0, 0)
for name, petals, expected in (
    ("plain", 8, 2),
    ("ripples", 8, 5),
    ("dust-bloom", 8, 4),
    ("repeat", 8, 5),
    ("soft-signal", 6, 4),
):
    with Image.open(evidence / f"{name}.webp") as print_image:
        ridges, score = measure(print_image, petals)
        assert ridges == expected and score >= 0.60, (name, ridges, score)
        wrong_count = 6 if petals == 8 else 8
        assert measure(print_image, wrong_count)[1] < 0.60, name
        if petals == 8:
            share = checks["turquoise_share"](print_image)
            assert share is not None and (share < 0.10 if name == "ripples" else share > 0.25), name

print("All four inputs can change. The cover received the first image. Five print checks passed.")
