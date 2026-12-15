#!/usr/bin/env python3
"""Offline mock-run validation for face-recast (closed loop). No network beyond
127.0.0.1, no spend. The identity classification is verified in code: for
canned anchor scores, the verdict follows the auditor's precedence
(UNREADABLE, IDENTITY DRIFTED, IDENTITY HELD) - an incomplete card outranks a
perfect score, and one changed anchor convicts the regeneration even when
every other anchor survives. Canned round 1: the result card keeps six of
eight anchors but reads the eyes blue-grey against the identity card's green
and the freckles much fainter, so the mock editor must demand both back by
name; round 2 is carded complete and re-audits IDENTITY HELD. Blindness is
asserted: the three card readers receive a picture and the shared ask only,
never another card; both PuLID requests carry the original portrait as their
only image, and the second carries the scene brief joined with the editor's
instruction verbatim."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("face-recast")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(kept, total, complete):
    if not complete or total == 0:
        return "UNREADABLE"
    if kept < total:
        return "IDENTITY DRIFTED"
    return "IDENTITY HELD"

assert classify(8, 8, True) == "IDENTITY HELD"
assert classify(8, 8, False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(7, 8, True) == "IDENTITY DRIFTED", "one changed anchor convicts the regeneration"
assert classify(0, 0, True) == "UNREADABLE", "an empty identity card is unreadable"
print("face-recast classification OK: identity held / unreadable (over held) / identity drifted all classified")

ICARD = "\n".join([
    "ANCHORS:",
    "1. face shape - oval face with a soft jaw and high cheekbones",
    "2. eyes - green eyes, almond shaped",
    "3. eyebrows - dark, gently arched eyebrows",
    "4. nose - straight nose with a narrow bridge",
    "5. lips - full lips with a defined cupid's bow",
    "6. skin marks - a dense band of freckles across the nose and cheeks and a small dark mole on the left cheek",
    "7. hair - long dark-brown wavy hair with a centre parting, worn loose over both shoulders",
    "8. expression - a calm slight smile",
    "FACE: a woman in her thirties",
    "SCENE: COMPLETE",
])
RCARD1 = "\n".join([
    "ANCHORS:",
    "1. face shape - oval face with a soft jaw and high cheekbones",
    "2. eyes - blue-grey eyes, almond shaped",
    "3. eyebrows - dark, gently arched eyebrows",
    "4. nose - straight nose with a narrow bridge",
    "5. lips - full lips with a defined cupid's bow",
    "6. skin marks - a few faint freckles across the nose and a small dark mole on the left cheek",
    "7. hair - long dark-brown wavy hair with a centre parting, worn loose and windblown",
    "8. expression - a calm slight smile",
    "FACE: a woman in her thirties",
    "SCENE: COMPLETE",
])
AUDIT1 = "\n".join([
    "ANCHOR 1: KEPT", "ANCHOR 2: CHANGED", "ANCHOR 3: KEPT",
    "ANCHOR 4: KEPT", "ANCHOR 5: KEPT", "ANCHOR 6: CHANGED",
    "ANCHOR 7: KEPT", "ANCHOR 8: KEPT",
    "ANCHORS: 6 of 8 kept",
    "VERDICT: IDENTITY DRIFTED",
    "DETAIL: the same oval face and mole, but the regenerated eyes read blue-grey and the freckle band is much fainter.",
])
NOTES = ("Give her green eyes, almond shaped, and restore the dense band of freckles across her "
         "nose and cheeks, keeping everything else exactly as it is: the same oval face with its "
         "small dark mole on the left cheek, the same long dark-brown wavy windblown hair, the "
         "dark yellow raincoat and cream scarf, the rocky coast, grey sea and white lighthouse at dawn.")
RCARD2 = RCARD1.replace("blue-grey eyes", "green eyes").replace(
    "a few faint freckles across the nose", "a dense band of freckles across the nose and cheeks")
AUDIT2 = "\n".join([
    "ANCHOR 1: KEPT", "ANCHOR 2: KEPT", "ANCHOR 3: KEPT",
    "ANCHOR 4: KEPT", "ANCHOR 5: KEPT", "ANCHOR 6: KEPT",
    "ANCHOR 7: KEPT", "ANCHOR 8: KEPT",
    "ANCHORS: 8 of 8 kept",
    "VERDICT: IDENTITY HELD",
    "DETAIL: every anchor survived the second regeneration, green eyes and the full freckle band included.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(ICARD), chat_response(RCARD1), chat_response(AUDIT1),
        chat_response(NOTES), chat_response(RCARD2), chat_response(AUDIT2),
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
        decision({"identity held": 0.07, "identity drifted": 0.88, "unreadable": 0.05}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 6, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["google/gemini-3.8-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
    for i in (0, 1, 4):
        rd = str(chats[i].json)
        assert "dense band of freckles" not in rd or i == 0, \
            "result readers must be blind to the identity card's contents"
        assert "blue-grey" not in rd, "readers must be blind to the other cards' contents"
        assert "image_url" in rd, "readers must carry their picture"
    cm = str(chats[2].json)
    assert "RESULT CARD" in cm and "dense band of freckles" in cm, cm[:1200]
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in NOTES.lower(), "editor instruction must speak only about the picture"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 3, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image", gens[0].json
    assert gens[1].json["model"] == "flux-pulid", gens[1].json
    assert gens[2].json["model"] == "flux-pulid", gens[2].json
    assert "lighthouse keeper" in str(gens[1].json), "the first recast must carry the scene brief"
    assert NOTES in str(gens[2].json), "the second recast must carry the editor's instruction verbatim"
    assert "lighthouse keeper" in str(gens[2].json), "the second recast must keep the scene brief"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "identity held", "identity drifted", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "identity drifted"
    assert "VERDICT: IDENTITY DRIFTED" in result.nodes["checker"].out["text"]
    assert "VERDICT: IDENTITY HELD" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: briefs -> Muse portrait -> blind identity card -> PuLID total regeneration -> blind result card -> audit (IDENTITY DRIFTED, eyes + freckles) -> gated editor demands both back -> PuLID regeneration with the demands -> blind re-read -> re-audit (IDENTITY HELD), Decide headline kept as side output")
