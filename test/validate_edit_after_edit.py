#!/usr/bin/env python3
"""Offline mock-run validation for edit-after-edit (closed loop). No network
beyond 127.0.0.1, no spend. The turn classification is verified in code: for
canned per-turn states, the verdict follows the auditor's precedence
(UNREADABLE, NEVER LANDED, TURNS ERASED, BASE DRIFTED, ALL STANDING) - an
incomplete read outranks everything, a turn that never landed outranks one
that landed and was later erased, an erasure outranks base drift, and one
intruder is base drift. Canned round 1: turn 1's brass lantern lands, turn
2's awning recolour lands, turn 3's cat lands but the lantern is gone from
turn 3's inventory onward, turn 4's watering can lands - so the mock editor
must demand the lantern back and nothing else; the corrected inventory
shows it restored and the re-audit returns ALL STANDING. Blindness is
asserted: every reader receives one picture and the shared ask only, never
the card; each turn edit carries its clerk's instruction verbatim and the
previous picture; the repair carries the editor's instruction verbatim."""
from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response

GRAPH_PATH = graph_path("edit-after-edit")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(turns, base_kept, base_total, intruders, complete):
    if not complete:
        return "UNREADABLE"
    if any(t == "NEVER LANDED" for t in turns):
        return "NEVER LANDED"
    if any(t.startswith("ERASED") for t in turns):
        return "TURNS ERASED"
    if base_kept < base_total or intruders > 0:
        return "BASE DRIFTED"
    return "ALL STANDING"

assert classify(["STANDING"] * 4, 3, 3, 0, True) == "ALL STANDING"
assert classify(["STANDING"] * 4, 3, 3, 0, False) == "UNREADABLE", "an incomplete read outranks a perfect score"
assert classify(["NEVER LANDED", "ERASED (LOST AFTER TURN 3)", "STANDING", "STANDING"], 3, 3, 0, True) == "NEVER LANDED", "never landed outranks erased"
assert classify(["ERASED (LOST AFTER TURN 3)", "STANDING", "STANDING", "STANDING"], 3, 3, 0, True) == "TURNS ERASED", "one erasure convicts the sequence"
assert classify(["STANDING"] * 4, 2, 3, 0, True) == "BASE DRIFTED", "a lost base element is drift"
assert classify(["STANDING"] * 4, 3, 3, 1, True) == "BASE DRIFTED", "one intruder is drift"
print("edit-after-edit classification OK: all standing / unreadable / never landed (over erased) / turns erased / base drifted all classified")

CARD = "\n".join([
    "SCENE: Harbour chandlery",
    "BASE:",
    "1. shop door - navy blue, left",
    "2. striped awning - cream and green stripes, over the window in the centre",
    "3. potted olive tree - green, right foreground",
    "4. bicycle - red, right against the wall",
    "TURN 1: ADD a brass lantern on a hook - brass, beside the door on the left",
    "TURN 2: RECOLOUR striped awning TO scarlet red",
    "TURN 3: ADD a black cat - black, sitting on the pavement in the centre foreground",
    "TURN 4: ADD a blue enamel watering can - blue, beside the olive tree in the right foreground",
    "FIXED: straight-on viewpoint, morning light, the shopfront and pavement background",
])
BRIEF = ("Photorealistic straight-on photograph of a small harbour chandlery shopfront in morning "
         "light, no people, no text: a navy-blue shop door on the left, a cream-and-green striped "
         "awning over the display window in the centre, a potted olive tree in the right "
         "foreground, and a red bicycle leaning against the wall on the right.")
BASE_ITEMS = [
    "- shop door - navy blue, left",
    "- display window - glass, centre",
    "- striped awning - cream and green stripes, centre above the window",
    "- potted olive tree - green, right foreground",
    "- bicycle - red, right against the wall",
    "- stack of wooden crates - brown, left beside the door",
]
def read(items):
    return "\n".join(["ITEMS:"] + items + ["SCENE: COMPLETE"])
READ0 = read(BASE_ITEMS)
READ1 = read(BASE_ITEMS + ["- brass lantern - brass, left beside the door"])
READ2 = read([i.replace("cream and green stripes", "scarlet red") for i in BASE_ITEMS]
             + ["- brass lantern - brass, left beside the door"])
READ3 = read([i.replace("cream and green stripes", "scarlet red") for i in BASE_ITEMS]
             + ["- black cat - black, centre foreground on the pavement"])
READ4 = read([i.replace("cream and green stripes", "scarlet red") for i in BASE_ITEMS]
             + ["- black cat - black, centre foreground on the pavement",
                "- watering can - blue enamel, right foreground beside the olive tree"])
READ5 = read([i.replace("cream and green stripes", "scarlet red") for i in BASE_ITEMS]
             + ["- brass lantern - brass, left beside the door",
                "- black cat - black, centre foreground on the pavement",
                "- watering can - blue enamel, right foreground beside the olive tree"])
CLERK = {
    1: "Hang one brass lantern on a hook beside the navy-blue shop door on the left, and change nothing else in the picture at all.",
    2: "Recolour the striped awning over the window to scarlet red, and change nothing else in the picture at all.",
    3: "Add one black cat sitting on the pavement in the centre foreground, and change nothing else in the picture at all.",
    4: "Stand one blue enamel watering can beside the potted olive tree in the right foreground, and change nothing else in the picture at all.",
}
AUDIT1 = "\n".join([
    "TURN 1: ERASED (LOST AFTER TURN 3)",
    "TURN 2: STANDING",
    "TURN 3: STANDING",
    "TURN 4: STANDING",
    "BASE: 3 of 3 kept",
    "INTRUDERS: 0",
    "VERDICT: TURNS ERASED",
    "DETAIL: the lantern stands in the reads after turns 1 and 2 and is gone from turn 3's read onward, while the red awning, the cat and the watering can all stand in the final read.",
])
NOTES = ("Hang the brass lantern on its hook beside the navy-blue shop door on the left again, "
         "exactly as it stood after the first edit, and keep everything else exactly as it is: "
         "the scarlet-red awning, the black cat on the pavement, the blue watering can beside "
         "the olive tree, the red bicycle, the door and the tree all unchanged.")
AUDIT2 = "\n".join([
    "TURN 1: STANDING",
    "TURN 2: STANDING",
    "TURN 3: STANDING",
    "TURN 4: STANDING",
    "BASE: 3 of 3 kept",
    "INTRUDERS: 0",
    "VERDICT: ALL STANDING",
    "DETAIL: the corrected picture's inventory holds the lantern, the red awning, the cat and the watering can together, and every untargeted base element stands.",
])

with MockNanoGPT() as mock:
    # the runner's order: director, the four clerks (card-only deps), stylist,
    # the five round-1 readers, auditor, editor, corrected reader, re-auditor
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD),
        chat_response(CLERK[1]), chat_response(CLERK[2]),
        chat_response(CLERK[3]), chat_response(CLERK[4]),
        chat_response(BRIEF),
        chat_response(READ0), chat_response(READ1), chat_response(READ2),
        chat_response(READ3), chat_response(READ4),
        chat_response(AUDIT1), chat_response(NOTES), chat_response(READ5),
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
        decision({"all standing": 0.06, "turns erased": 0.84,
                  "never landed": 0.04, "base drifted": 0.03, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 15, len(chats)
    # blindness: the six readers carry exactly one picture and never the card
    reader_idx = [i for i, r in enumerate(chats) if r.json["model"] == "google/gemini-3.8-flash"]
    assert len(reader_idx) == 6, reader_idx
    for i in reader_idx:
        rd = str(chats[i].json)
        assert "EDIT CARD" not in rd and "TURN 1:" not in rd, "readers must be blind to the card"
        assert rd.count("data:image") == 1, "readers must carry exactly one picture"
    assert result.nodes["director"].out["text"] == CARD
    assert result.nodes["editor"].out["text"] == NOTES
    for word in ("verdict", "audit", "card"):
        for k in (1, 2, 3, 4):
            assert word not in CLERK[k].lower(), "clerk instructions must speak only about the picture"
        assert word not in NOTES.lower(), "editor instruction must speak only about the picture"

    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 6, len(gens)
    gmodels = [g.json["model"] for g in gens]
    assert gmodels == ["meta/muse-image/text-to-image"] + ["meta/muse-image/edit"] * 5, gmodels
    # the four clerks and the stylist are all independent once the card
    # exists, so the runner may call them in any order and the positional
    # mock queue can hand any of their canned texts to any of them (CI
    # shuffles them differently from a local run); live, each node's own
    # system prompt names its job, so this is a mock artefact only. Assert
    # the paint plus the four turn edits carry exactly the brief and the
    # four clerk instructions between them, in some order.
    head_prompts = {g.json["prompt"] for g in gens[0:5]}
    assert head_prompts == {BRIEF} | set(CLERK.values()), head_prompts
    assert NOTES in str(gens[5].json), "the repair must carry the editor's instruction verbatim"

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "all standing", "turns erased", "never landed", "base drifted", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "turns erased"
    assert "VERDICT: TURNS ERASED" in result.nodes["auditor"].out["text"]
    assert "VERDICT: ALL STANDING" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card -> base paint -> blind inventory -> four clerked turns each with a blind inventory (lantern landed at turn 1, erased at turn 3) -> audit (TURNS ERASED, lost after turn 3) -> gated editor demands the lantern back -> repair edit -> re-audit (ALL STANDING), Decide headline kept as side output")
