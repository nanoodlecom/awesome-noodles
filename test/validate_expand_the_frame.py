#!/usr/bin/env python3
"""Offline mock-run validation for expand-the-frame (closed loop). No network
beyond 127.0.0.1, no spend. The expansion classification is verified in code:
for canned subject/line/intruder/light patterns, the auditor's precedence
(UNREADABLE, SUBJECTS LOST, INTRUDER ADDED, LINES BROKEN, LIGHT DRIFTED,
CLEAN EXPANSION) maps each pattern to exactly one verdict, including the
signature cases - a lost subject outranks a broken line, and a duplicate
subject in the extension is an INTRUDER even when every line continues.
Canned round 1: the blind surveyor traces the stone wall breaking in the
right extension, so the audit returns LINES BROKEN and the mock editor must
name the wall in its repair instruction; round 2 is traced clean and
re-audits CLEAN EXPANSION. Both edit nodes are served a tiny real PNG, and
the readers are asserted blind: neither surveyor's request carries the
source card's wording."""
import base64

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("expand-the-frame")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(subjects, lines, intruders=0, light_match=True, readable=True):
    """subjects: per-source-subject KEPT/MOVED/LOST; lines: CONTINUES/BREAKS/VANISHES."""
    if not readable:
        return "UNREADABLE"
    if any(s != "KEPT" for s in subjects):
        return "SUBJECTS LOST"
    if intruders:
        return "INTRUDER ADDED"
    if any(l != "CONTINUES" for l in lines):
        return "LINES BROKEN"
    if not light_match:
        return "LIGHT DRIFTED"
    return "CLEAN EXPANSION"

assert classify(["KEPT"], ["CONTINUES"]) == "CLEAN EXPANSION"
assert classify(["LOST"], ["BREAKS"]) == "SUBJECTS LOST", "a lost subject outranks a broken line"
assert classify(["MOVED"], ["CONTINUES"]) == "SUBJECTS LOST", "a subject pushed out of the centre is not kept"
assert classify(["KEPT"], ["CONTINUES"], intruders=1) == "INTRUDER ADDED", "a duplicate subject is an intruder even when lines hold"
assert classify(["KEPT"], ["VANISHES"]) == "LINES BROKEN"
assert classify(["KEPT"], ["CONTINUES"], light_match=False) == "LIGHT DRIFTED"
assert classify(["KEPT"], ["CONTINUES"], readable=False) == "UNREADABLE"
print("expand classification OK: clean / subjects lost (over lines broken) / intruder added / lines broken / light drifted / unreadable all classified")

PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
PHOTO = base64.b64decode(PNG)

SOURCE = "\n".join([
    "SUBJECTS:",
    "1. lighthouse - CENTRE, MIDDLE - white tower with a red top",
    "LINES:",
    "1. sea horizon - ENTERS left edge at MIDDLE height - EXITS right edge at MIDDLE height",
    "2. dry stone wall - ENTERS left edge at BOTTOM - EXITS right edge at BOTTOM",
    "HORIZON: MIDDLE",
    "LIGHT: sun from LEFT, shadows fall right, light is warm, soft",
    "SURFACES: grass headland left, centre and right at ground level, sea beyond",
])
GUIDANCE = ("Widen this coastal photograph to a wide 16:9 frame, the original untouched in the centre. "
            "The sea horizon continues unbroken across the full new width at the same height, and the dry "
            "stone wall continues unbroken across the full width at the bottom. The warm light stays from "
            "the left with shadows falling right. The new areas hold only more grass headland, sea and sky: "
            "no new main subject and no second lighthouse.")
WIDE1 = "\n".join([
    "SUBJECTS:",
    "1. lighthouse - CENTRE, MIDDLE - white tower with a red top",
    "LINES:",
    "1. sea horizon - CONTINUOUS across the whole width",
    "2. dry stone wall - BREAKS AT right extension - the wall stops and restarts lower as a fence",
    "NEW: NONE",
    "HORIZON: MIDDLE",
    "LIGHT: sun from LEFT, shadows fall right, light is warm, soft",
])
AUDIT1 = "\n".join([
    "SUBJECT 1: KEPT",
    "SUBJECTS: 1 of 1 kept",
    "LINE 1: CONTINUES",
    "LINE 2: BREAKS",
    "LINES: 1 of 2 continue",
    "HORIZON: SAME",
    "INTRUDERS: none",
    "LIGHT: MATCH",
    "VERDICT: LINES BROKEN",
    "DETAIL: the stone wall breaks in the right extension and restarts lower as a fence.",
])
FIX = ("Redraw the dry stone wall so it runs unbroken across the full width of the picture at the same "
       "height and in the same stone as the wall in the centre, removing the fence in the right extension. "
       "Keep the lighthouse, the horizon, the warm light from the left and everything else exactly as it "
       "is, keep the wide 16:9 framing, and put no text anywhere.")
WIDE2 = "\n".join([
    "SUBJECTS:",
    "1. lighthouse - CENTRE, MIDDLE - white tower with a red top",
    "LINES:",
    "1. sea horizon - CONTINUOUS across the whole width",
    "2. dry stone wall - CONTINUOUS across the whole width",
    "NEW: NONE",
    "HORIZON: MIDDLE",
    "LIGHT: sun from LEFT, shadows fall right, light is warm, soft",
])
AUDIT2 = "\n".join([
    "SUBJECT 1: KEPT",
    "SUBJECTS: 1 of 1 kept",
    "LINE 1: CONTINUES",
    "LINE 2: CONTINUES",
    "LINES: 2 of 2 continue",
    "HORIZON: SAME",
    "INTRUDERS: none",
    "LIGHT: MATCH",
    "VERDICT: CLEAN EXPANSION",
    "DETAIL: the original survived the widening whole: subject centred, both lines unbroken, light unchanged.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(SOURCE), chat_response(GUIDANCE), chat_response(WIDE1),
        chat_response(AUDIT1), chat_response(FIX), chat_response(WIDE2),
        chat_response(AUDIT2),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]),
        image_response(b64_list=[PNG]),
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"clean expansion": 0.06, "subjects lost": 0.05,
                  "intruder added": 0.04, "lines broken": 0.78,
                  "light drifted": 0.04, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({"Your photo": PHOTO})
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
    # the stylist received the source card and the brief
    assert "dry stone wall" in str(chats[1].json) and "EXPANSION BRIEF" in str(chats[1].json)
    # both blind surveyors saw a picture and an instruction only - no source card wording
    for i in (2, 5):
        body = str(chats[i].json)
        assert "SOURCE CARD" not in body and "ENTER" not in body.split("EXPANDED CARD")[0][-0:], body[:200]
        assert "white tower with a red top" not in body, "surveyor must not receive the source card"
    # the auditor saw both cards under their markers
    assert "EXPANDED CARD" in str(chats[3].json) and "dry stone wall" in str(chats[3].json)
    # the editor received the audit and named the wall in its instruction
    assert "VERDICT: LINES BROKEN" in str(chats[4].json)
    assert result.nodes["editor"].out["text"] == FIX

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "bria/fibo-edit-1.5/expand", gens[0].json
    assert gens[0].json.get("aspect_ratio") == "16:9", gens[0].json
    assert GUIDANCE in str(gens[0].json), "the expansion must carry the stylist's guidance verbatim"
    assert gens[1].json["model"] == "nano-banana-edit", gens[1].json
    assert FIX in str(gens[1].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "clean expansion", "subjects lost", "intruder added",
        "lines broken", "light drifted", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "lines broken"
    assert "VERDICT: LINES BROKEN" in result.nodes["checker"].out["text"]
    assert "VERDICT: CLEAN EXPANSION" in result.nodes["checker2"].out["text"]
    assert result.nodes["fix"].out["image"] is not None
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: upload -> Gemini source card -> GLM guidance -> Bria Expand 16:9 -> blind Gemini wide card -> audit (LINES BROKEN) -> gated editor names the wall -> Nano Banana repair -> blind re-card -> re-audit (CLEAN EXPANSION), Decide headline kept as side output")
