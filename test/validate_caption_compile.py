#!/usr/bin/env python3
"""Offline mock-run validation for caption-compile.
No network beyond 127.0.0.1, no spend. The field-diff classification is
verified in code: for canned field scores, FIELDS KEPT / missing / extras
map to exactly one verdict under the differ's precedence (EXACT, CLOSE,
DRIFTED, LOST) - a missing pair of objects is LOST however many fields
survived, and 17 of 17 with an extra object is not EXACT. Canned run:
round 1 decompiles with a wrong sunflower count, a drifted towel position
and an unplanned extra (13 of 17, DRIFTED); the editor fixes the JSON,
round 2 decompiles near-exact (16 of 17, CLOSE). Blindness is asserted:
each decompiler's request carries the picture and the ask only - never
either caption. The render requests are asserted to carry the JSON
captions verbatim as their prompts - no prose prompt exists in the flow.
"""
import json

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("caption-compile")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the differ's definitions + precedence ----
def verdict(kept, missing, extras):
    """kept: fields kept of 17; missing: objects missing; extras: extra objects."""
    if kept == 17 and missing == 0 and extras == 0:
        return "EXACT"
    if kept < 8 or missing >= 2:
        return "LOST"
    if kept >= 14 and missing == 0:
        return "CLOSE"
    return "DRIFTED"

assert verdict(17, 0, 0) == "EXACT"
assert verdict(17, 0, 1) == "CLOSE", "17 kept but an extra object is not EXACT"
assert verdict(16, 0, 0) == "CLOSE"
assert verdict(14, 0, 2) == "CLOSE", "extras alone do not break CLOSE"
assert verdict(13, 0, 1) == "DRIFTED"
assert verdict(15, 1, 0) == "DRIFTED", "one missing object caps the verdict at DRIFTED"
assert verdict(12, 2, 0) == "LOST", "two missing objects is LOST however many fields survived"
assert verdict(7, 0, 0) == "LOST", "fewer than 8 fields kept is LOST"
assert verdict(8, 0, 0) == "DRIFTED"
print("field-diff classification OK: exact / close / drifted / lost all classified")

CAPTION_A = json.dumps({
    "style": "warm editorial photograph, soft window light",
    "background": "a small bakery interior with pale green wall tiles",
    "objects": [
        {"name": "round sourdough loaf", "count": 1, "color": "deep golden brown",
         "position": "center foreground", "detail": "scored with a single diagonal slash"},
        {"name": "enamel kettle", "count": 1, "color": "bright red",
         "position": "left background", "detail": "thin steam rising from the spout"},
        {"name": "sunflower", "count": 3, "color": "yellow petals with green stems",
         "position": "right foreground", "detail": "standing in a clear glass jar of water"},
        {"name": "linen towel", "count": 1, "color": "blue and white stripes",
         "position": "front edge", "detail": "fringed ends"},
    ],
    "text": "FRESH TODAY",
}, indent=1)

DECOMPILE_1 = json.dumps({
    "style": "warm editorial photograph, soft window light",
    "background": "a bakery counter with pale green tiles",
    "objects": [
        {"name": "sourdough loaf", "count": 1, "color": "golden brown",
         "position": "center foreground", "detail": "a slash across the top"},
        {"name": "kettle", "count": 1, "color": "red",
         "position": "left background", "detail": "steam at the spout"},
        {"name": "sunflower", "count": 2, "color": "yellow",
         "position": "right foreground", "detail": "in a glass jar"},
        {"name": "striped towel", "count": 1, "color": "blue and white",
         "position": "center foreground", "detail": "hanging over the counter edge"},
        {"name": "bread rolls", "count": 2, "color": "pale gold",
         "position": "right background", "detail": "on a wire rack"},
    ],
    "text": "FRESH TODAY",
}, indent=1)

DIFF_1 = "\n".join([
    "OBJECT 1 (round sourdough loaf): PRESENT; COUNT EXACT; COLOR MATCH; POSITION MATCH; DETAIL MATCH",
    "OBJECT 2 (enamel kettle): PRESENT; COUNT EXACT; COLOR MATCH; POSITION MATCH; DETAIL DRIFT",
    "OBJECT 3 (sunflower): PRESENT; COUNT OFF; COLOR MATCH; POSITION MATCH; DETAIL MATCH",
    "OBJECT 4 (linen towel): PRESENT; COUNT EXACT; COLOR MATCH; POSITION DRIFT; DETAIL DRIFT",
    "EXTRAS: bread rolls",
    "TEXT: EXACT",
    "FIELDS KEPT: 13 of 17",
    "VERDICT: DRIFTED",
    "FIXES:",
    "1. sunflower count: restate as exactly three tall sunflowers, spaced apart so each head is separately visible.",
    "2. linen towel position: anchor it to the front edge of the counter directly below the loaf's board.",
    "3. enamel kettle detail: make the steam a single thin wisp curling straight up from the spout.",
])

CORRECTED = json.dumps({
    "style": "warm editorial photograph, soft window light",
    "background": "a small bakery interior with pale green wall tiles",
    "objects": [
        {"name": "round sourdough loaf", "count": 1, "color": "deep golden brown",
         "position": "center foreground", "detail": "scored with a single diagonal slash"},
        {"name": "enamel kettle", "count": 1, "color": "bright red",
         "position": "left background", "detail": "thin steam rising from the spout"},
        {"name": "sunflower", "count": 3, "color": "yellow petals with green stems",
         "position": "right foreground", "detail": "three separate heads, spaced apart, in a clear glass jar of water"},
        {"name": "linen towel", "count": 1, "color": "blue and white stripes",
         "position": "front edge, directly below the loaf's wooden board", "detail": "fringed ends"},
    ],
    "text": "FRESH TODAY",
}, indent=1)

DECOMPILE_2 = json.dumps({
    "style": "warm editorial photograph, soft window light",
    "background": "a small bakery interior with pale green wall tiles",
    "objects": [
        {"name": "sourdough loaf", "count": 1, "color": "deep golden brown",
         "position": "center foreground", "detail": "single diagonal slash"},
        {"name": "kettle", "count": 1, "color": "bright red",
         "position": "left background", "detail": "steam rising"},
        {"name": "sunflower", "count": 3, "color": "yellow with green stems",
         "position": "right foreground", "detail": "three heads in a glass jar"},
        {"name": "striped towel", "count": 1, "color": "blue and white stripes",
         "position": "front edge", "detail": "fringed ends"},
    ],
    "text": "FRESH TODAY",
}, indent=1)

DIFF_2 = "\n".join([
    "OBJECT 1 (round sourdough loaf): PRESENT; COUNT EXACT; COLOR MATCH; POSITION MATCH; DETAIL MATCH",
    "OBJECT 2 (enamel kettle): PRESENT; COUNT EXACT; COLOR MATCH; POSITION MATCH; DETAIL MATCH",
    "OBJECT 3 (sunflower): PRESENT; COUNT EXACT; COLOR MATCH; POSITION MATCH; DETAIL MATCH",
    "OBJECT 4 (linen towel): PRESENT; COUNT EXACT; COLOR MATCH; POSITION MATCH; DETAIL DRIFT",
    "EXTRAS: none",
    "TEXT: EXACT",
    "FIELDS KEPT: 16 of 17",
    "VERDICT: CLOSE",
    "FIXES:",
    "1. linen towel detail: the fringe reads as a plain hem; no fix attempted in one round.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CAPTION_A), chat_response(DECOMPILE_1), chat_response(DIFF_1),
        chat_response(CORRECTED), chat_response(DECOMPILE_2), chat_response(DIFF_2),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"compiled exactly": 0.07, "compiled closely": 0.76,
                  "drifted in compile": 0.12, "lost in compile": 0.05}),
    ])
    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 6, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
    for idx in (1, 4):
        rd = str(chats[idx].json)
        assert "data:image" in rd, "the decompiler must receive the picture"
        assert "sourdough" not in rd, "the decompiler must be blind to the caption"
        assert "FRESH TODAY" not in rd, "the decompiler must be blind to the caption's text element"
    d1 = str(chats[2].json)
    assert "CAPTION B" in d1 and "FRESH TODAY" in d1, "the differ needs both captions"
    ed = str(chats[3].json)
    assert "FIELD DIFF" in ed and "VERDICT: DRIFTED" in ed, "the editor needs the diff and its fixes"

    imgs = mock.requests_to("/v1/images/generations")
    assert len(imgs) == 2, len(imgs)
    assert all(r.json["model"] == "ideogram/v4.6" for r in imgs), imgs
    assert imgs[0].json["prompt"] == CAPTION_A, "round 1 must render caption A verbatim - JSON only, no prose"
    assert imgs[1].json["prompt"] == CORRECTED, "round 2 must render the corrected JSON verbatim"

    assert result.nodes["differ1"].out["text"] == DIFF_1
    assert "VERDICT: CLOSE" in result.nodes["differ2"].out["text"]
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "compiled exactly", "compiled closely", "drifted in compile", "lost in compile"], q
    assert result.nodes["audit"].out["text"] == "compiled closely"
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: brief -> GLM JSON caption -> Ideogram 4.6 render (JSON verbatim) -> blind Gemini decompile -> GLM field diff DRIFTED 13 of 17 -> GLM JSON editor -> Ideogram 4.6 corrected render -> blind decompile -> final diff CLOSE 16 of 17 -> Decide headline")
