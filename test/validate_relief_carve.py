#!/usr/bin/env python3
"""Offline mock-run validation for relief-carve (closed loop). No network
beyond 127.0.0.1, no spend. The relief classification is verified in code:
for canned element scores, the verdict follows the auditor's precedence
(UNREADABLE, ELEMENTS LOST, COLOUR LEAKED, DEPTH FLATTENED, CARVED
LEGIBLY) - an illegible panel outranks a perfect score, one lost element
outranks a colour leak, and a colour leak outranks a flattened order.
Canned round 1: the blind survey recovers four of five elements but never
names the lighthouse, so the mock editor must demand it carved back;
round 2 is surveyed complete and re-audits CARVED LEGIBLY. Blindness is
asserted: the two surveyors receive the relief picture and the shared ask
only, never the card or the painting; the carve request carries the
carver's instruction verbatim; the repair carries the editor's
instruction verbatim."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("relief-carve")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(scores, order_same, colour_leaked, light_match, legible):
    if not legible or not scores:
        return "UNREADABLE"
    if any(s == "LOST" for s in scores):
        return "ELEMENTS LOST"
    if colour_leaked:
        return "COLOUR LEAKED"
    if not order_same or not light_match:
        return "DEPTH FLATTENED"
    return "CARVED LEGIBLY"

assert classify(["RECOVERED"] * 5, True, False, True, True) == "CARVED LEGIBLY"
assert classify(["RECOVERED"] * 5, True, False, True, False) == "UNREADABLE", "an illegible panel outranks a perfect score"
assert classify(["RECOVERED", "LOST", "RECOVERED", "RECOVERED", "RECOVERED"], False, True, False, True) == "ELEMENTS LOST", "a lost element outranks leak and flattening"
assert classify(["RECOVERED"] * 5, False, True, True, True) == "COLOUR LEAKED", "a colour leak outranks a flattened order"
assert classify(["RECOVERED"] * 5, False, False, True, True) == "DEPTH FLATTENED", "a changed order is flattening"
assert classify(["RECOVERED"] * 5, True, False, False, True) == "DEPTH FLATTENED", "a mismatched light is flattening"
print("relief-carve classification OK: legibly / unreadable / elements lost (over leaked, over flattened) / colour leaked / depth flattened all classified")

CARD = "\n".join([
    "SCENE: Fishing harbour",
    "ELEMENTS:",
    "1. fishing boat - hull with a tall thin mast, lower foreground",
    "2. lighthouse - tapered round tower with a gallery top, left",
    "3. pine trees - cluster of jagged triangular conifers, centre",
    "4. harbour houses - row of steep pitched roofs, right",
    "5. mountain ridge - long low serrated ridge, far background",
    "LIGHT: upper left",
    "FIXED: straight-on viewpoint, full frame, rectangular stone panel border",
])
PAINT = ("Paint a small fishing harbour in bright morning light, photorealistic, straight-on: "
         "a red wooden fishing boat with a tall mast tied at the stone quay across the lower "
         "foreground, a white lighthouse with a red top on a rocky point at the left, a cluster "
         "of tall dark-green pine trees in the centre, a row of small harbour houses with steep "
         "roofs on the right, and a long snow-capped mountain ridge across the far background "
         "under a pale blue sky. No text, no letters, no frame inside the picture.")
CARVE = ("Transform this painting into a photograph of a shallow bas-relief carved in pale "
         "limestone: the same harbour scene, same viewpoint, same framing - the fishing boat "
         "with its tall mast in the lower foreground raised highest from the stone, the "
         "lighthouse on the left, the pine cluster in the centre and the harbour houses on "
         "the right carved shallower, the mountain ridge across the far background barely "
         "raised - entirely monochrome pale stone, no colour anywhere, one light raking from "
         "the upper left so every raised edge throws a small shadow, inside a rectangular "
         "stone panel border. No colour, no paint, no text, no people.")
SURVEY1 = "\n".join([
    "ELEMENTS:",
    "1. fishing boat - CERTAIN",
    "2. pine trees - CERTAIN",
    "3. harbour houses - CERTAIN",
    "4. mountain ridge - CERTAIN",
    "ORDER: fishing boat, pine trees, harbour houses, mountain ridge",
    "COLOUR: NONE",
    "LIGHT: upper left",
    "PANEL: LEGIBLE",
])
AUDIT1 = "\n".join([
    "ELEMENT 1: RECOVERED", "ELEMENT 2: LOST", "ELEMENT 3: RECOVERED",
    "ELEMENT 4: RECOVERED", "ELEMENT 5: RECOVERED",
    "ELEMENTS: 4 of 5 recovered",
    "ORDER: SAME",
    "COLOUR LEAK: NONE",
    "LIGHT: MATCH",
    "VERDICT: ELEMENTS LOST",
    "DETAIL: the stone keeps the boat, pines, houses and ridge in order, but no lighthouse stands on the left.",
])
NOTES = ("Carve the lighthouse back into the panel on the left, exactly where it belongs: a "
         "tapered round tower with a gallery top on its rocky point, raised to the second "
         "depth rank - lower than the fishing boat in the foreground, higher than the pine "
         "cluster behind it - in the same pale monochrome limestone, lit from the upper left, "
         "and keep the boat, pines, houses and mountain ridge exactly as they are carved.")
SURVEY2 = "\n".join([
    "ELEMENTS:",
    "1. fishing boat - CERTAIN",
    "2. lighthouse - CERTAIN",
    "3. pine trees - CERTAIN",
    "4. harbour houses - CERTAIN",
    "5. mountain ridge - CERTAIN",
    "ORDER: fishing boat, lighthouse, pine trees, harbour houses, mountain ridge",
    "COLOUR: NONE",
    "LIGHT: upper left",
    "PANEL: LEGIBLE",
])
AUDIT2 = "\n".join([
    "ELEMENT 1: RECOVERED", "ELEMENT 2: RECOVERED", "ELEMENT 3: RECOVERED",
    "ELEMENT 4: RECOVERED", "ELEMENT 5: RECOVERED",
    "ELEMENTS: 5 of 5 recovered",
    "ORDER: SAME",
    "COLOUR LEAK: NONE",
    "LIGHT: MATCH",
    "VERDICT: CARVED LEGIBLY",
    "DETAIL: every element is recoverable by silhouette from the corrected stone, in order, monochrome, lit from the upper left.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(PAINT), chat_response(CARVE),
        chat_response(SURVEY1), chat_response(AUDIT1), chat_response(NOTES),
        chat_response(SURVEY2), chat_response(AUDIT2),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
        image_response(b64_list=[PNG]),
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"carved legibly": 0.06, "elements lost": 0.84,
                  "colour leaked": 0.04, "depth flattened": 0.03, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    # Give independent steps their own replies in the mock server’s queue order.
    result = wf.run({}, max_concurrency=1)
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 8, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
    for i in (3, 6):
        rd = str(chats[i].json)
        assert "tapered round tower" not in rd, "surveyors must be blind to the card"
        assert "fishing harbour in bright morning" not in rd, "surveyors must be blind to the painting brief"
        assert rd.count("image_url") >= 1, "surveyors must carry the relief picture"
        assert rd.count("data:image") == 1, "surveyors must carry exactly the one relief picture"
    assert result.nodes["carver"].out["text"] == CARVE
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in CARVE.lower(), "carve instruction must speak only about the carving"
        assert word not in NOTES.lower(), "editor instruction must speak only about the carving"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 3, len(gens)
    gmodels = [g.json["model"] for g in gens]
    assert gmodels == ["meta/muse-image/text-to-image",
                       "meta/muse-image/edit",
                       "meta/muse-image/edit"], gmodels
    assert CARVE in str(gens[1].json), "the carve must carry the carver's instruction verbatim"
    assert NOTES in str(gens[2].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "carved legibly", "elements lost", "colour leaked", "depth flattened", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "elements lost"
    assert "VERDICT: ELEMENTS LOST" in result.nodes["checker"].out["text"]
    assert "VERDICT: CARVED LEGIBLY" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: scene -> GLM card -> GLM painter prompt -> Muse paint -> GLM carve instruction -> Muse Edit bas-relief -> blind survey (lighthouse lost) -> audit (ELEMENTS LOST) -> gated editor demands the lighthouse back at rank 2 -> Muse Edit re-carve -> blind re-survey -> re-audit (CARVED LEGIBLY), Decide headline kept as side output")
