#!/usr/bin/env python3
"""Offline mock-run validation for material-maps (closed loop). No network
beyond 127.0.0.1, no spend. The map classification is verified in code:
for canned per-feature scores, the verdict follows the auditor's precedence
(UNREADABLE, FEATURES LOST, HEIGHT DISAGREES, ROUGHNESS OFF, CHANNEL
IMPURE, MAPS AGREE) - an illegible sheet outranks everything, a lost
feature outranks a height disagreement, a height disagreement outranks a
roughness miss, and a roughness miss outranks an impure channel.
Canned round 1: all five features are kept in every channel and the
channels are pure, but the height map draws the recessed crack bright, so
the mock editor must demand it darkened to match its recessed depth;
round 2 is surveyed consistent and re-audits MAPS AGREE. Blindness is
asserted: the two surveyors receive the sheet picture and the shared ask
only, never the card or the brief; the sheet request carries the sheet
director's instruction verbatim; the repair carries the editor's
instruction verbatim."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("material-maps")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(kept, height_agree, surface_agree, pure, legible, layout_ok):
    if not legible or not layout_ok or not kept:
        return "UNREADABLE"
    if any(k == "LOST" for k in kept):
        return "FEATURES LOST"
    if any(not h for h in height_agree):
        return "HEIGHT DISAGREES"
    if any(not s for s in surface_agree):
        return "ROUGHNESS OFF"
    if not pure:
        return "CHANNEL IMPURE"
    return "MAPS AGREE"

K = ["KEPT"] * 5
assert classify(K, [True] * 5, [True] * 5, True, True, True) == "MAPS AGREE"
assert classify(K, [True] * 5, [True] * 5, True, False, True) == "UNREADABLE", "an illegible sheet outranks a perfect score"
assert classify(K, [True] * 5, [True] * 5, True, True, False) == "UNREADABLE", "a wrong layout outranks a perfect score"
assert classify(["KEPT", "LOST", "KEPT", "KEPT", "KEPT"], [False] * 5, [False] * 5, False, True, True) == "FEATURES LOST", "a lost feature outranks height, roughness and purity failures"
assert classify(K, [True, False, True, True, True], [False] * 5, False, True, True) == "HEIGHT DISAGREES", "a height disagreement outranks roughness and purity failures"
assert classify(K, [True] * 5, [True, True, True, False, True], False, True, True) == "ROUGHNESS OFF", "a roughness miss outranks an impure channel"
assert classify(K, [True] * 5, [True] * 5, False, True, True) == "CHANNEL IMPURE"
print("material-maps classification OK: agree / unreadable / features lost / height disagrees / roughness off / channel impure all classified")

CARD = "\n".join([
    "MATERIAL: Weathered oak planks",
    "FEATURES:",
    "1. raised knot - upper right, HEIGHT: RAISED, SURFACE: ROUGH",
    "2. deep open crack - lower left, HEIGHT: RECESSED, SURFACE: ROUGH",
    "3. pale worn patch - centre, HEIGHT: LEVEL, SURFACE: SMOOTH",
    "4. splintered grain - top edge, HEIGHT: RAISED, SURFACE: ROUGH",
    "5. moss-filled groove - bottom edge, HEIGHT: RECESSED, SURFACE: ROUGH",
    "LAYOUT: 2x2 sheet - top left basecolor, top right normal map, bottom left height map, bottom right roughness map",
])
PAINT = ("Paint the flat basecolor texture of a weathered oak plank surface seen from directly "
         "above, filling the whole square frame: warm mid-brown wood with long horizontal grain, "
         "a knot near the upper right, a deep dark crack along the lower left, a pale worn patch "
         "in the centre, splintered grain along the top edge and a dark green mossy groove along "
         "the bottom edge, in perfectly even shadowless light - colour and pattern only, no "
         "shadows, no shading, no highlights. No text, no letters, no border, no frame inside "
         "the picture.")
SHEET = ("Turn this basecolor texture into one square 2x2 material sheet with a thin dark dividing "
         "cross: top left the texture itself unchanged; top right a tangent-space normal map of "
         "the same surface - flat areas standard normal blue, the knot and the splintered grain "
         "as bumps, the crack and the mossy groove as dents, the worn patch left flat, blue-family "
         "tints only; bottom left a grayscale height map - knot and splinters bright, crack and "
         "groove dark, worn patch mid gray; bottom right a grayscale roughness map - knot, crack, "
         "splinters and groove bright, the worn patch dark. Every feature at exactly its "
         "basecolor position in every quadrant, same scale and alignment. No text, no labels.")
SURVEY1 = "\n".join([
    "LAYOUT: CORRECT",
    "BASE:",
    "1. knot - upper right",
    "2. crack - lower left",
    "3. worn patch - centre",
    "4. splintered grain - top edge",
    "5. mossy groove - bottom edge",
    "NORMAL:",
    "1. knot - BUMP, upper right",
    "2. crack - DENT, lower left",
    "3. worn patch - FLAT, centre",
    "4. splintered grain - BUMP, top edge",
    "5. mossy groove - DENT, bottom edge",
    "NORMAL COLOUR: BLUE FAMILY",
    "HEIGHT:",
    "1. knot - BRIGHT, upper right",
    "2. crack - BRIGHT, lower left",
    "3. worn patch - MID, centre",
    "4. splintered grain - BRIGHT, top edge",
    "5. mossy groove - DARK, bottom edge",
    "HEIGHT COLOUR: GRAYSCALE",
    "ROUGH:",
    "1. knot - LIGHT, upper right",
    "2. crack - LIGHT, lower left",
    "3. worn patch - DARK, centre",
    "4. splintered grain - LIGHT, top edge",
    "5. mossy groove - LIGHT, bottom edge",
    "ROUGH COLOUR: GRAYSCALE",
    "BASE SHADING: NONE",
    "SHEET: LEGIBLE",
])
AUDIT1 = "\n".join([
    "FEATURE 1: KEPT", "FEATURE 2: KEPT", "FEATURE 3: KEPT",
    "FEATURE 4: KEPT", "FEATURE 5: KEPT",
    "FEATURES: 5 of 5 kept",
    "HEIGHT: 4 of 5 agree",
    "SURFACE: 5 of 5 agree",
    "PURITY: PURE",
    "VERDICT: HEIGHT DISAGREES",
    "DETAIL: every feature sits in every channel and the finishes match, but the height map draws the recessed crack bright like a raised ridge.",
])
NOTES = ("Repair the bottom-left height quadrant of this material sheet: the crack along the "
         "lower left is a deep recessed split, so draw it dark, near black at its deepest, "
         "exactly where it already sits - and leave its dent in the normal quadrant, its bright "
         "roughness and every other feature, quadrant, position and shade exactly as they are. "
         "Keep the 2x2 layout, the thin dark dividing cross and the pure grayscale of the "
         "height quadrant. No text, no labels.")
SURVEY2 = SURVEY1.replace("2. crack - BRIGHT, lower left", "2. crack - DARK, lower left")
AUDIT2 = "\n".join([
    "FEATURE 1: KEPT", "FEATURE 2: KEPT", "FEATURE 3: KEPT",
    "FEATURE 4: KEPT", "FEATURE 5: KEPT",
    "FEATURES: 5 of 5 kept",
    "HEIGHT: 5 of 5 agree",
    "SURFACE: 5 of 5 agree",
    "PURITY: PURE",
    "VERDICT: MAPS AGREE",
    "DETAIL: every feature sits at the same position in all four quadrants, both height channels match every depth, the roughness matches every finish, and every channel is pure.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(PAINT), chat_response(SHEET),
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
        decision({"maps agree": 0.05, "features lost": 0.05,
                  "height disagrees": 0.8, "roughness off": 0.04,
                  "channel impure": 0.03, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    # Sibling prompts share one scripted response queue. Preserve its order.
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
        assert "Weathered oak planks" not in rd, "surveyors must be blind to the card"
        assert "weathered oak plank surface seen flat" not in rd, "surveyors must be blind to the brief"
        assert rd.count("image_url") >= 1, "surveyors must carry the sheet picture"
        assert rd.count("data:image") == 1, "surveyors must carry exactly the one sheet picture"
    assert result.nodes["carver"].out["text"] == SHEET
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in SHEET.lower(), "sheet instruction must speak only about the maps"
        assert word not in NOTES.lower(), "editor instruction must speak only about the maps"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 3, len(gens)
    gmodels = [g.json["model"] for g in gens]
    assert gmodels == ["meta/muse-image/text-to-image",
                       "meta/muse-image/edit",
                       "meta/muse-image/edit"], gmodels
    assert SHEET in str(gens[1].json), "the sheet build must carry the sheet director's instruction verbatim"
    assert NOTES in str(gens[2].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "maps agree", "features lost", "height disagrees", "roughness off",
        "channel impure", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "height disagrees"
    assert "VERDICT: HEIGHT DISAGREES" in result.nodes["checker"].out["text"]
    assert "VERDICT: MAPS AGREE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: brief -> GLM material card -> GLM texture prompt -> Muse basecolor -> GLM sheet instruction -> Muse Edit 2x2 material sheet -> blind survey (crack bright in height) -> audit (HEIGHT DISAGREES) -> gated editor demands the crack darkened in height only -> Muse Edit repair -> blind re-survey -> re-audit (MAPS AGREE), Decide headline kept as side output")
