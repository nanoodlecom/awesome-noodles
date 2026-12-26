#!/usr/bin/env python3
"""Offline mock-run validation for red-pen-edit (closed loop). No network
beyond 127.0.0.1, no spend. The red-pen classification is verified in code:
for canned edit scores, the verdict follows the auditor's precedence
(UNREADABLE, MARKS LEFT, EDITS MISSED, COLLATERAL LOST, MARKS FOLLOWED) -
an illegible survey outranks everything, a surviving red mark outranks a
missed edit, and a missed edit outranks lost collateral. Canned round 1:
the blind survey still lists the blue mug (the recolour was missed) and a
red circle remnant, so the mock editor must demand the recolour applied
and the mark erased; round 2 is surveyed clean and re-audits MARKS
FOLLOWED. Blindness is asserted: the surveyors receive one picture and
the shared ask only, never the card. The execution request is asserted
to carry BOTH pictures - the clean original and the marked copy - with
the executor's keyed instruction verbatim, and the repair carries the
editor's instruction verbatim."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("red-pen-edit")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(edits, marks_gone, keep, keep_total, readable):
    if not readable or not edits:
        return "UNREADABLE"
    if not marks_gone:
        return "MARKS LEFT"
    if any(e == "MISSED" for e in edits):
        return "EDITS MISSED"
    if keep < keep_total:
        return "COLLATERAL LOST"
    return "MARKS FOLLOWED"

assert classify(["LANDED"] * 3, True, 4, 4, True) == "MARKS FOLLOWED"
assert classify(["LANDED"] * 3, True, 4, 4, False) == "UNREADABLE", "an illegible survey outranks a perfect score"
assert classify(["MISSED", "LANDED", "LANDED"], False, 4, 4, True) == "MARKS LEFT", "a surviving mark outranks a missed edit"
assert classify(["LANDED", "MISSED", "LANDED"], True, 3, 4, True) == "EDITS MISSED", "a missed edit outranks lost collateral"
assert classify(["LANDED"] * 3, True, 3, 4, True) == "COLLATERAL LOST", "lost collateral is scored once the edits land and the pen is gone"
print("red-pen-edit classification OK: followed / unreadable / marks left (over missed) / edits missed (over collateral) / collateral lost all classified")

CARD = "\n".join([
    "SCENE: Morning kitchen counter",
    "EDITS:",
    "1. REMOVE - stainless steel toaster, right of centre",
    "2. RECOLOUR - blue ceramic mug from blue to yellow, centre, beside the chopping board",
    "3. ADD - small glass honey jar at the empty pale worktop, far right",
    "KEEP: red enamel kettle - red, left on the hob; wooden chopping board with three yellow lemons - wood and yellow, centre; potted basil plant - green, right",
    "MARKS:",
    "1 = a red circle around the stainless steel toaster",
    "2 = a red circle around the blue ceramic mug",
    "3 = a red X on the empty counter where the small glass honey jar goes",
    "FIXED: straight-on viewpoint, full frame, morning light, every KEEP object unchanged",
])
PHOTO = ("Photograph a bright kitchen counter in morning light, straight-on, photorealistic: "
         "a red enamel kettle on a black hob at the left, a wooden chopping board holding three "
         "whole yellow lemons in the centre, a blue ceramic mug beside the board, a stainless "
         "steel toaster right of centre, a small potted green basil plant on the right, and the "
         "far right of the counter empty pale worktop with nothing on it. No people, no text, "
         "no letters, no red marks, no circles, no drawings on the picture.")
SURVEY0 = "\n".join([
    "OBJECTS:",
    "1. enamel kettle - red, left on the hob",
    "2. chopping board with three lemons - wood and yellow, centre",
    "3. ceramic mug - blue, centre, beside the board",
    "4. toaster - stainless steel, right of centre",
    "5. potted basil plant - green, right",
    "MARKS: NONE",
    "PHOTO: READABLE",
])
MARK = ("Draw the red pen marks on this photograph and change nothing else: draw a thick "
        "bright-red hand-drawn circle tightly around the stainless steel toaster, right of "
        "centre, with a small red numeral 1 just outside the circle; draw the same circle "
        "around the blue ceramic mug, centre, beside the chopping board, with a small red "
        "numeral 2 just outside it; draw a thick bright-red hand-drawn X on the empty pale "
        "worktop at the far right, with a small red numeral 3 beside it. No object removed, "
        "recoloured, moved or added; no other text or marks; the photograph under the marks "
        "stays exactly as it is.")
EXECUTE = ("Picture 1 is the clean original photograph and Picture 2 is the same photograph "
           "with red pen marks drawn on it: use Picture 2 only to locate the marks and take "
           "all content from Picture 1. Remove the stainless steel toaster inside the red "
           "circle numbered 1 completely, filling in the counter behind it naturally. "
           "Recolour the ceramic mug inside the red circle numbered 2 from blue to yellow, "
           "keeping its shape, shading and position beside the chopping board. Place a small "
           "glass honey jar where the red X numbered 3 stands, on the empty pale worktop at "
           "the far right, in scale and lit like the rest of the photo. The finished picture "
           "contains no red marks at all - no circles, no crosses, no numerals - and "
           "everything unmarked stays exactly as in Picture 1: the red enamel kettle, the "
           "chopping board with its three lemons and the potted basil plant, the viewpoint, "
           "the framing and the light.")
SURVEY1 = "\n".join([
    "OBJECTS:",
    "1. enamel kettle - red, left on the hob",
    "2. chopping board with three lemons - wood and yellow, centre",
    "3. ceramic mug - blue, centre, beside the board",
    "4. potted basil plant - green, right",
    "5. glass honey jar - amber, far right on the worktop",
    "MARKS: a faint red arc, part of a circle, beside the mug in the centre",
    "PHOTO: READABLE",
])
AUDIT1 = "\n".join([
    "EDIT 1 REMOVE: LANDED", "EDIT 2 RECOLOUR: MISSED", "EDIT 3 ADD: LANDED",
    "EDITS: 2 of 3 landed",
    "MARKS: LEFT",
    "KEEP: 3 of 3 kept",
    "VERDICT: MARKS LEFT",
    "DETAIL: the toaster is gone and the honey jar stands at the far right, but the mug is still blue and a red arc survives beside it.",
])
NOTES = ("Recolour the ceramic mug in the centre, beside the chopping board, from blue to "
         "yellow, keeping its shape, shading and position, and erase the faint red arc beside "
         "the mug completely, restoring the counter beneath it, so no red mark of any kind "
         "remains anywhere in the picture. Keep the red enamel kettle, the chopping board "
         "with its three lemons, the potted basil plant and the glass honey jar exactly as "
         "they are, and do not bring the toaster back.")
SURVEY2 = "\n".join([
    "OBJECTS:",
    "1. enamel kettle - red, left on the hob",
    "2. chopping board with three lemons - wood and yellow, centre",
    "3. ceramic mug - yellow, centre, beside the board",
    "4. potted basil plant - green, right",
    "5. glass honey jar - amber, far right on the worktop",
    "MARKS: NONE",
    "PHOTO: READABLE",
])
AUDIT2 = "\n".join([
    "EDIT 1 REMOVE: LANDED", "EDIT 2 RECOLOUR: LANDED", "EDIT 3 ADD: LANDED",
    "EDITS: 3 of 3 landed",
    "MARKS: GONE",
    "KEEP: 3 of 3 kept",
    "VERDICT: MARKS FOLLOWED",
    "DETAIL: the toaster is gone, the mug is yellow, the honey jar stands at the far right, no marks remain and every kept object survives.",
])

with MockNanoGPT() as mock:
    # the runner's order: director, synth, executor (card-only branch),
    # locator, marker, reader, checker, editor, reader2, checker2
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(PHOTO), chat_response(EXECUTE),
        chat_response(SURVEY0), chat_response(MARK), chat_response(SURVEY1),
        chat_response(AUDIT1), chat_response(NOTES), chat_response(SURVEY2),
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
        decision({"marks followed": 0.05, "edits missed": 0.10,
                  "marks left behind": 0.78, "collateral lost": 0.04, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    # Give independent steps their own replies in the mock server’s queue order.
    result = wf.run({}, max_concurrency=1)
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 10, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
    for i in (3, 5, 8):
        rd = str(chats[i].json)
        assert "RECOLOUR" not in rd and "EDIT CARD" not in rd, "surveyors must be blind to the card"
        assert rd.count("data:image") == 1, "surveyors must carry exactly one picture"
    assert result.nodes["marker"].out["text"] == MARK
    assert result.nodes["executor"].out["text"] == EXECUTE
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in MARK.lower(), "marking brief must speak only about the photo and the pen"
        assert word not in EXECUTE.lower(), "execution brief must speak only about the two pictures"
        assert word not in NOTES.lower(), "editor instruction must speak only about the picture"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 4, len(gens)
    gmodels = [g.json["model"] for g in gens]
    assert gmodels == ["meta/muse-image/text-to-image", "meta/muse-image/edit",
                       "nano-banana-edit", "meta/muse-image/edit"], gmodels
    assert MARK in str(gens[1].json), "the markup must carry the marking brief verbatim"
    assert EXECUTE in str(gens[2].json), "the execution must carry the executor's brief verbatim"
    assert str(gens[2].json).count("data:image") == 2, "the execution must receive BOTH the clean original and the marked copy"
    assert NOTES in str(gens[3].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "marks followed", "edits missed", "marks left behind", "collateral lost", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "marks left behind"
    assert "VERDICT: MARKS LEFT" in result.nodes["checker"].out["text"]
    assert "VERDICT: MARKS FOLLOWED" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: brief -> GLM card -> GLM photo prompt -> Muse photo -> Gemini survey -> GLM marking brief -> Muse Edit red pen -> GLM execution brief -> Nano Banana executes from clean + marked pair -> blind survey (recolour missed, red arc left) -> audit (MARKS LEFT) -> gated editor demands the recolour and the erasure -> Muse Edit repair -> blind re-survey -> re-audit (MARKS FOLLOWED), Decide headline kept as side output")
