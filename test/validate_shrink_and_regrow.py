#!/usr/bin/env python3
"""Offline mock-run validation for shrink-and-regrow (closed loop). No
network beyond 127.0.0.1, no spend. The detail classification is verified
in code: for canned detail scores, the verdict follows the auditor's
precedence (UNREADABLE, DETAIL INVENTED, DETAIL LOST, DETAIL HELD) - an
incomplete card outranks a perfect score, one changed detail or one extra
outranks any loss, and one lost detail convicts when nothing was
invented. Canned round 1: the regrown card keeps four of five details but
drops the apostrophe from the sign's text, so the mock editor must demand
the sign repainted letter for letter; round 2 is carded identical to the
source and re-audits DETAIL HELD. Blindness is asserted: the three
readers receive one picture and the shared ask only, never another card;
the regrow request carries the shrunk thumbnail; the repair carries the
editor's instruction verbatim and the original painting as ground truth."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("shrink-and-regrow")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(scores, extra, complete):
    if not complete or not scores:
        return "UNREADABLE"
    if any(s == "CHANGED" for s in scores) or extra >= 1:
        return "DETAIL INVENTED"
    if any(s == "LOST" for s in scores):
        return "DETAIL LOST"
    return "DETAIL HELD"

assert classify(["KEPT"] * 5, 0, True) == "DETAIL HELD"
assert classify(["KEPT"] * 5, 0, False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(["KEPT", "CHANGED", "LOST", "KEPT", "KEPT"], 0, True) == "DETAIL INVENTED", "an invention outranks a loss"
assert classify(["KEPT"] * 5, 1, True) == "DETAIL INVENTED", "one extra detail is an invention"
assert classify(["KEPT", "KEPT", "LOST", "KEPT", "KEPT"], 0, True) == "DETAIL LOST", "a loss convicts when nothing was invented"
print("shrink-and-regrow classification OK: held / unreadable / invented (over lost) / lost all classified")

CARD1 = "\n".join([
    "DETAILS:",
    "1. TEXT: \"MABEL'S BOOKS\" on the wooden sign",
    "2. TEXT: \"NOVELS 2 COINS\" on the chalkboard",
    "3. OBJECT: brass candlesticks, exactly 5 in a row",
    "4. OBJECT: green apples in the basket, exactly 6",
    "5. PATTERN: awning stripes alternating red and cream",
    "BIG PICTURE: a street-corner bookstall in morning light",
    "SCENE: COMPLETE",
])
CARD2 = CARD1.replace('"MABEL\'S BOOKS"', '"MABELS BOOKS"')
AUDIT1 = "\n".join([
    "DETAIL 1: CHANGED", "DETAIL 2: KEPT", "DETAIL 3: KEPT",
    "DETAIL 4: KEPT", "DETAIL 5: KEPT",
    "DETAILS: 4 of 5 kept",
    "EXTRA: 0",
    "VERDICT: DETAIL INVENTED",
    "NOTE: the regrown sign lost its apostrophe; every other carded detail survived the shrink.",
])
NOTES = ("Repaint the wooden sign above the stall so it reads MABEL'S BOOKS letter for letter, "
         "exactly as it reads in the original photograph, and keep everything else in the "
         "regrown picture exactly as it is: the chalkboard and its prices, the five brass "
         "candlesticks, the six green apples, the red and cream striped awning, the stall, "
         "the brick wall and the clock unchanged. Add nothing and remove nothing.")
CARD3 = CARD1
AUDIT2 = "\n".join([
    "DETAIL 1: KEPT", "DETAIL 2: KEPT", "DETAIL 3: KEPT",
    "DETAIL 4: KEPT", "DETAIL 5: KEPT",
    "DETAILS: 5 of 5 kept",
    "EXTRA: 0",
    "VERDICT: DETAIL HELD",
    "NOTE: every carded detail in the corrected picture matches the source card in substance.",
])

with MockNanoGPT() as mock:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD1), chat_response(CARD2), chat_response(AUDIT1),
        chat_response(NOTES), chat_response(CARD3), chat_response(AUDIT2),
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
        decision({"detail held": 0.07, "detail invented": 0.83,
                  "detail lost": 0.05, "unreadable": 0.05}),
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
        assert rd.count("image_url") == 2, "readers must carry exactly one picture (type + url key)"
    assert "MABEL" not in str(chats[0].json) and "MABEL" not in str(chats[1].json), "readers must be blind - no card text in their requests"
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        assert word not in NOTES.lower(), "editor instruction must speak only about the pictures"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 3, len(gens)
    gmodels = [g.json["model"] for g in gens]
    assert gmodels == ["meta/muse-image/text-to-image", "pruna-ai/p-image/upscale",
                       "meta/muse-image/edit"], gmodels
    assert NOTES in str(gens[2].json), "the repair must carry the editor's instruction verbatim"
    assert str(gens[2].json).count("image") >= 2, "the repair must carry the regrowth and the original"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "detail held", "detail invented", "detail lost", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "detail invented"
    assert "VERDICT: DETAIL INVENTED" in result.nodes["checker"].out["text"]
    assert "VERDICT: DETAIL HELD" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: scene -> Muse paint -> blind detail card -> Resize shrink to 192px -> Pruna regrow -> blind regrown card -> audit (DETAIL INVENTED, sign text changed) -> gated editor demands the true lettering -> Muse Edit repair with the original attached -> re-audit (DETAIL HELD), Decide headline kept as side output")
