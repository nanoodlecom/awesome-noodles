#!/usr/bin/env python3
"""Offline mock-run validation for try-it-on (closed loop). No network beyond
127.0.0.1, no spend. The fitting classification is verified in code: for
canned anchor/feature scores, the verdict follows the auditor's precedence
(UNREADABLE, IDENTITY DRIFTED, PATTERN DRIFTED, TRUE FIT) - an incomplete
card outranks a perfect score, one changed anchor outranks any pattern
drift, and a stripe count read wrong is PATTERN DRIFTED even when every
anchor survives. Canned round 1: the result card keeps all six person
anchors but reads two chest stripes against the garment card's three, so
the mock editor must demand the third stripe back; round 2 is carded
complete and re-audits TRUE FIT. Blindness is asserted: the three card
readers receive a picture and the shared ask only, never another card; the
try-on request carries both source pictures; the repair carries the
editor's instruction verbatim."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("try-it-on")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(anchors_kept, anchors_total, feats_kept, feats_total, complete):
    if not complete or anchors_total == 0 or feats_total == 0:
        return "UNREADABLE"
    if anchors_kept < anchors_total:
        return "IDENTITY DRIFTED"
    if feats_kept < feats_total:
        return "PATTERN DRIFTED"
    return "TRUE FIT"

assert classify(6, 6, 6, 6, True) == "TRUE FIT"
assert classify(6, 6, 6, 6, False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(5, 6, 6, 6, True) == "IDENTITY DRIFTED", "one changed anchor convicts the person"
assert classify(5, 6, 3, 6, True) == "IDENTITY DRIFTED", "precedence: identity outranks pattern"
assert classify(6, 6, 5, 6, True) == "PATTERN DRIFTED", "one drifted stripe, every anchor kept"
print("try-it-on classification OK: true fit / unreadable / identity drifted (over pattern drifted) / pattern drifted all classified")

PCARD = "\n".join([
    "ANCHORS:",
    "1. face - a woman in her thirties, light skin with freckles, calm expression",
    "2. hair - long dark-brown hair worn loose over both shoulders",
    "3. pose and arms - standing facing the camera, arms relaxed at her sides",
    "4. lower-body clothing - straight blue jeans",
    "5. footwear - white sneakers",
    "6. background - plain light-grey studio background",
    "WEARING NOW: a plain white crew-neck t-shirt",
    "SCENE: COMPLETE",
])
GCARD = "\n".join([
    "FEATURES:",
    "1. base colour - mustard yellow",
    "2. knit - all-over cable knit",
    "3. stripes - exactly three horizontal navy-blue stripes across the chest",
    "4. neckline - crew neck with a ribbed collar",
    "5. sleeves - long sleeves",
    "6. cuffs and hem - ribbed cuffs and a ribbed hem",
    "GARMENT: a cable-knit sweater",
    "SCENE: COMPLETE",
])
RCARD1 = "\n".join([
    "ANCHORS:",
    "1. face - a woman in her thirties, light skin with freckles, calm expression",
    "2. hair - long dark-brown hair worn loose over both shoulders",
    "3. pose and arms - standing facing the camera, arms relaxed at her sides",
    "4. lower-body clothing - straight blue jeans",
    "5. footwear - white sneakers",
    "6. background - plain light-grey studio background",
    "FEATURES:",
    "1. base colour - mustard yellow",
    "2. knit - all-over cable knit",
    "3. stripes - exactly two horizontal navy-blue stripes across the chest",
    "4. neckline - crew neck with a ribbed collar",
    "5. sleeves - long sleeves",
    "6. cuffs and hem - ribbed cuffs and a ribbed hem",
    "SCENE: COMPLETE",
])
AUDIT1 = "\n".join([
    "ANCHOR 1: KEPT", "ANCHOR 2: KEPT", "ANCHOR 3: KEPT",
    "ANCHOR 4: KEPT", "ANCHOR 5: KEPT", "ANCHOR 6: KEPT",
    "ANCHORS: 6 of 6 kept",
    "FEATURE 1: KEPT", "FEATURE 2: KEPT", "FEATURE 3: CHANGED",
    "FEATURE 4: KEPT", "FEATURE 5: KEPT", "FEATURE 6: KEPT",
    "FEATURES: 5 of 6 kept",
    "VERDICT: PATTERN DRIFTED",
    "DETAIL: the same woman in the same jeans and studio, but the worn sweater shows two chest stripes against the garment's three.",
])
NOTES = ("Restore the sweater's chest stripes to exactly three horizontal navy-blue stripes, evenly "
         "spaced across the chest, and keep everything else exactly as it is: the same woman with the "
         "same face and long dark-brown hair, the same mustard-yellow cable knit, crew neck, long "
         "sleeves and ribbed cuffs and hem, the same blue jeans, white sneakers and plain light-grey "
         "studio background.")
RCARD2 = RCARD1.replace("exactly two horizontal", "exactly three horizontal")
AUDIT2 = "\n".join([
    "ANCHOR 1: KEPT", "ANCHOR 2: KEPT", "ANCHOR 3: KEPT",
    "ANCHOR 4: KEPT", "ANCHOR 5: KEPT", "ANCHOR 6: KEPT",
    "ANCHORS: 6 of 6 kept",
    "FEATURE 1: KEPT", "FEATURE 2: KEPT", "FEATURE 3: KEPT",
    "FEATURE 4: KEPT", "FEATURE 5: KEPT", "FEATURE 6: KEPT",
    "FEATURES: 6 of 6 kept",
    "VERDICT: TRUE FIT",
    "DETAIL: the same woman, untouched, wearing the sweater with all three chest stripes in place.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(PCARD), chat_response(GCARD), chat_response(RCARD1),
        chat_response(AUDIT1), chat_response(NOTES), chat_response(RCARD2),
        chat_response(AUDIT2),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"true fit": 0.07, "identity drifted": 0.05,
                  "pattern drifted": 0.83, "unreadable": 0.05}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 7, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["google/gemini-3.8-flash", "google/gemini-3.8-flash",
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                      "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash"], models
    for i in (0, 1, 2, 5):
        rd = str(chats[i].json)
        assert "exactly three horizontal navy-blue stripes" not in rd, \
            "readers must be blind to the other cards' contents"
        assert "calm expression" not in rd, "readers must be blind to the other cards' contents"
        assert "image_url" in rd, "readers must carry their picture"
    cm = str(chats[3].json)
    assert "RESULT CARD" in cm and "exactly three horizontal navy-blue stripes" in cm, cm[:1200]
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in NOTES.lower(), "editor instruction must speak only about the picture"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 4, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image", gens[0].json
    assert gens[1].json["model"] == "meta/muse-image/text-to-image", gens[1].json
    assert gens[2].json["model"] == "bria/virtual-try-on", gens[2].json
    assert gens[3].json["model"] == "meta/muse-image/edit", gens[3].json
    assert NOTES in str(gens[3].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "true fit", "identity drifted", "pattern drifted", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "pattern drifted"
    assert "VERDICT: PATTERN DRIFTED" in result.nodes["checker"].out["text"]
    assert "VERDICT: TRUE FIT" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: briefs -> Muse person + garment -> blind person/garment cards -> Bria try-on -> blind result card -> audit (PATTERN DRIFTED, two stripes of three) -> gated editor demands the third stripe -> Muse Edit repair -> blind re-read -> re-audit (TRUE FIT), Decide headline kept as side output")
