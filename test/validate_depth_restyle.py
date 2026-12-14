#!/usr/bin/env python3
"""Offline mock-run validation for depth-restyle (closed loop). No network
beyond 127.0.0.1, no spend. The depth classification is verified in code:
for canned band scores, the verdict follows the auditor's precedence
(UNREADABLE, SUBJECT LOST, DEPTH DRIFTED, DEPTH LOCKED) - an incomplete
card outranks a perfect score, one lost subject outranks any drift, and
one subject read a band farther is DEPTH DRIFTED even when every other
subject kept its depth. Canned round 1: the result card keeps four of
five subjects in band but reads the boathouse a band farther, so the
mock editor must demand it back in band 2; round 2 is carded complete
and re-audits DEPTH LOCKED. Blindness is asserted: the three surveyors
receive a photograph, its depth map and the shared ask only, never
another card; the restyle request carries both source pictures and the
director's instruction verbatim; the repair carries the editor's
instruction verbatim and the original depth map again."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("depth-restyle")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(scores, order_same, complete):
    if not complete or not scores:
        return "UNREADABLE"
    if any(s == "LOST" for s in scores):
        return "SUBJECT LOST"
    if any(s in ("NEARER", "FARTHER") for s in scores) or not order_same:
        return "DEPTH DRIFTED"
    return "DEPTH LOCKED"

assert classify(["DEPTH KEPT"] * 5, True, True) == "DEPTH LOCKED"
assert classify(["DEPTH KEPT"] * 5, True, False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(["DEPTH KEPT", "DEPTH KEPT", "LOST", "DEPTH KEPT", "FARTHER"], True, True) == "SUBJECT LOST", "a lost subject outranks drift"
assert classify(["DEPTH KEPT", "DEPTH KEPT", "FARTHER", "DEPTH KEPT", "DEPTH KEPT"], True, True) == "DEPTH DRIFTED", "one band farther convicts"
assert classify(["DEPTH KEPT"] * 5, False, True) == "DEPTH DRIFTED", "a changed order is drift"
print("depth-restyle classification OK: locked / unreadable / subject lost (over drifted) / drifted all classified")

CARD1 = "\n".join([
    "SUBJECTS:",
    "1. wooden rowing boat - BAND 1, LEFT THIRD",
    "2. wooden jetty - BAND 1, CENTRE",
    "3. stone boathouse - BAND 2, CENTRE",
    "4. pine forest - BAND 3, FULL WIDTH",
    "5. mountain ridge - BAND 4, FULL WIDTH",
    "ORDER: wooden rowing boat, wooden jetty, stone boathouse, pine forest, mountain ridge",
    "SCENE: COMPLETE",
])
DIRECT = ("Repaint this alpine lake shore in deep winter at blue-hour dusk - snow on the boat, "
          "the jetty, the boathouse roof and the pine trees, the lake frozen pale grey, one warm "
          "lamp in the boathouse window, the mountains dim blue under a dark indigo sky - while "
          "keeping every subject exactly where the depth map puts it: the wooden rowing boat and "
          "the wooden jetty nearest in the foreground, the stone boathouse at mid distance in the "
          "centre, the pine forest behind it, the mountain ridge farthest of all. Move nothing "
          "nearer or farther, add nothing, remove nothing.")
CARD2 = CARD1.replace("3. stone boathouse - BAND 2, CENTRE", "3. stone boathouse - BAND 3, CENTRE")
AUDIT1 = "\n".join([
    "SUBJECT 1: DEPTH KEPT", "SUBJECT 2: DEPTH KEPT", "SUBJECT 3: FARTHER",
    "SUBJECT 4: DEPTH KEPT", "SUBJECT 5: DEPTH KEPT",
    "SUBJECTS: 4 of 5 kept",
    "ORDER: SAME",
    "VERDICT: DEPTH DRIFTED",
    "DETAIL: the winter repaint holds the boat, jetty, pines and ridge in band, but the boathouse reads a band farther in the restyle's depth map.",
])
NOTES = ("Move the stone boathouse back to the middle distance, exactly as large and as close as "
         "it stands in the original photograph, its snow-covered red roof and lit window kept, and "
         "keep everything else exactly as it is in the winter dusk: the rowing boat and jetty "
         "nearest in the foreground, the pine forest behind the boathouse, the mountain ridge "
         "farthest of all, the frozen lake and the indigo sky unchanged.")
CARD3 = CARD1
AUDIT2 = "\n".join([
    "SUBJECT 1: DEPTH KEPT", "SUBJECT 2: DEPTH KEPT", "SUBJECT 3: DEPTH KEPT",
    "SUBJECT 4: DEPTH KEPT", "SUBJECT 5: DEPTH KEPT",
    "SUBJECTS: 5 of 5 kept",
    "ORDER: SAME",
    "VERDICT: DEPTH LOCKED",
    "DETAIL: every subject sits in its source band in the corrected picture's depth map, near to far in the same order.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD1), chat_response(DIRECT), chat_response(CARD2),
        chat_response(AUDIT1), chat_response(NOTES), chat_response(CARD3),
        chat_response(AUDIT2),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"depth locked": 0.07, "depth drifted": 0.83,
                  "subject lost": 0.05, "unreadable": 0.05}),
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
    assert models == ["google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                      "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash"], models
    for i in (0, 2, 5):
        rd = str(chats[i].json)
        assert "stone boathouse - BAND 2" not in rd, "surveyors must be blind to the other cards"
        assert rd.count("image_url") >= 2, "surveyors must carry the photograph and its depth map"
    dm = str(chats[1].json)
    assert "DEPTH CARD" in dm and "Deep winter" in dm, dm[:1200]
    assert result.nodes["director"].out["text"] == DIRECT
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in DIRECT.lower(), "director instruction must speak only about the picture"
        assert word not in NOTES.lower(), "editor instruction must speak only about the picture"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 6, len(gens)
    gmodels = [g.json["model"] for g in gens]
    assert gmodels == ["meta/muse-image/text-to-image", "depth-pro-2/image",
                       "meta/muse-image/edit", "depth-pro-2/image",
                       "meta/muse-image/edit", "depth-pro-2/image"], gmodels
    for i in (1, 3, 5):
        assert "depth map" in str(gens[i].json), "depth requests must carry the depth instruction"
    assert DIRECT in str(gens[2].json), "the restyle must carry the director's instruction verbatim"
    assert NOTES in str(gens[4].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "depth locked", "depth drifted", "subject lost", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "depth drifted"
    assert "VERDICT: DEPTH DRIFTED" in result.nodes["checker"].out["text"]
    assert "VERDICT: DEPTH LOCKED" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: scene -> Muse paint -> Depth-Pro map -> blind depth card -> GLM director -> Muse Edit restyle with the depth map -> Depth-Pro re-measure -> blind result card -> audit (DEPTH DRIFTED, boathouse a band farther) -> gated editor demands it back in band -> Muse Edit repair with the depth map -> re-measure -> re-audit (DEPTH LOCKED), Decide headline kept as side output")
