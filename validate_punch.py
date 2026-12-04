#!/usr/bin/env python3
"""Offline mock-run validation for punch-check (closed loop). No network, no spend.
The fold law is verified in code: for every menu sheet, the derived hole set is
the punch cell's orbit under the two fold mirrors (column c -> 5-c, row r ->
5-r) - exactly four distinct cells, one in every quarter of the 4x4 sheet -
and the signature painter failures (no spread, single-fold spread, and the
unflipped quadrant stamp) all disagree with the derived set on every sheet,
and the stamp is caught a second time by the mark control, which it
quadruples. The auditor's
classification (UNFOLDED TRUE / HOLES WRONG / PUNCH WRONG / MARK WRONG /
UNBUILT) is exercised on canned reads. Canned round 1: CORNER SHEET read back
perfectly, so the gated editor must demand a verbatim copy; round 2 re-audits
UNFOLDED TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

def cell(r, c): return f"R{r}C{c}"
def orbit(r, c): return {(r, c), (r, 5 - c), (5 - r, c), (5 - r, 5 - c)}

# (name, punch (r,c), derived holes as printed on the card, dressing)
SHEETS = [
    ("CORNER SHEET", (1, 1), ["R1C1", "R1C4", "R4C1", "R4C4"], "cream paper on a warm oak desk"),
    ("TOP-EDGE SHEET", (1, 2), ["R1C2", "R1C3", "R4C2", "R4C3"], "pale blue paper on grey linen cloth"),
    ("SIDE SHEET", (2, 1), ["R2C1", "R2C4", "R3C1", "R3C4"], "blush pink paper on white marble"),
    ("CENTRE SHEET", (2, 2), ["R2C2", "R2C3", "R3C2", "R3C3"], "mint green paper on dark slate"),
]
for (name, (r, c), holes, _d) in SHEETS:
    derived = {cell(rr, cc) for (rr, cc) in orbit(r, c)}
    assert derived == set(holes), (name, "carded HOLES must equal the fold orbit of the punch")
    assert len(derived) == 4, (name, "one punch through two folds is exactly four holes")
    quarters = {( (rr - 1) // 2, (cc - 1) // 2 ) for (rr, cc) in orbit(r, c)}
    assert quarters == {(0, 0), (0, 1), (1, 0), (1, 1)}, (name, "one hole in every quarter")
    # no spread: the punch alone
    assert {cell(r, c)} != derived, (name, "no-spread must disagree")
    # single-fold spreads: mirrored across one fold only
    assert {cell(r, c), cell(r, 5 - c)} != derived, (name, "vertical-only spread must disagree")
    assert {cell(r, c), cell(5 - r, c)} != derived, (name, "horizontal-only spread must disagree")
    # quadrant stamp: the packet quarter copied unflipped into the other quarters
    stamp = {cell(r, c), cell(r, c + 2), cell(r + 2, c), cell(r + 2, c + 2)}
    assert stamp != derived, (name, "unflipped stamp must disagree in the hole set")
print("fold law OK: carded holes equal the two-mirror orbit on all four sheets, four distinct cells, one per quarter; no-spread, single-fold spreads and the unflipped quadrant stamp disagree on every sheet (the stamp is caught a second time by the mark control, which it quadruples)")

def classify(packet, holes, count, pmark, smark, card, scene="COMPLETE"):
    punch, holeset = card
    if scene != "COMPLETE":
        return "UNBUILT"
    packet_ok = packet == punch
    holes_ok = set(holes) == set(holeset) and count == 4
    control_ok = pmark == "TOP-LEFT" and smark == "TOP-LEFT"
    if not packet_ok:
        return "PUNCH WRONG"
    if not holes_ok:
        return "HOLES WRONG"
    if not control_ok:
        return "MARK WRONG"
    return "UNFOLDED TRUE"

CORNER = ("R1C1", ["R1C1", "R1C4", "R4C1", "R4C4"])
CENTRE = ("R2C2", ["R2C2", "R2C3", "R3C2", "R3C3"])
assert classify("R1C1", CORNER[1], 4, "TOP-LEFT", "TOP-LEFT", CORNER) == "UNFOLDED TRUE"
assert classify("R2C2", CENTRE[1], 4, "TOP-LEFT", "TOP-LEFT", CENTRE) == "UNFOLDED TRUE", "centre punch must score true"
assert classify("R1C2", CORNER[1], 4, "TOP-LEFT", "TOP-LEFT", CORNER) == "PUNCH WRONG", "punch in the wrong packet cell"
assert classify("R1C1", ["R1C1"], 1, "TOP-LEFT", "TOP-LEFT", CORNER) == "HOLES WRONG", "no spread"
assert classify("R1C1", ["R1C1", "R1C4"], 2, "TOP-LEFT", "TOP-LEFT", CORNER) == "HOLES WRONG", "single-fold spread"
assert classify("R2C2", ["R2C2", "R2C4", "R4C2", "R4C4"], 4, "TOP-LEFT", "TOP-LEFT", CENTRE) == "HOLES WRONG", "unflipped quadrant stamp"
assert classify("R1C1", CORNER[1], 4, "TOP-LEFT", "MULTIPLE", CORNER) == "MARK WRONG", "holes lawful, mark quadrupled by the stamp"
assert classify("R1C1", CORNER[1], 4, "TOP-LEFT", "TOP-LEFT", CORNER, scene="INCOMPLETE") == "UNBUILT"
print("punch audit classification OK: true (corner and centre) / punch wrong / holes wrong (no spread, single fold, stamp) / mark wrong (quadrupled mark) / unbuilt all classified")

CARD_TXT = "\n".join([
    "SHEET: CORNER SHEET",
    "PUNCH: R1C1",
    "HOLES: R1C1, R1C4, R4C1, R4C4",
    "DRESSING: cream paper on a warm oak desk",
    "CONTROL: the printed black square is not a hole and is never folded, mirrored or copied - it stands in the top-left corner cell of the packet and in the top-left corner cell of the opened sheet, once in each panel and nowhere else",
    "CONTROL MARK: TOP-LEFT",
])
PROMPT = ("One craft-instruction plate, flat colours and clean linework, cream paper on a warm oak desk seen "
          "from directly above: on the left the sheet folded into a quarter-size packet, its face divided by "
          "light grey grid lines into 2 columns and 2 rows with exactly one round hole cut cleanly through it; "
          "on the right the same sheet opened flat at full size, its face divided by light grey grid lines "
          "into 4 columns and 4 rows with round holes cut cleanly through it, every hole the same size as the "
          "packet's hole and the desk showing through each one; one small solid black square printed in the "
          "centre of the top-left corner cell of the sheet, showing in the top-left cell of the packet and in "
          "the top-left cell of the opened sheet, once in each panel and nowhere else; the sheet was folded "
          "in half twice - the right half over to the left, then the bottom half up - and one hole was "
          "punched through the folded packet, so when the sheet is opened flat the punch appears once in "
          "every quarter of the sheet, each appearance the mirror of the punch across the folds that quarter "
          "crossed, while anything printed on the sheet itself is not mirrored and appears exactly once. No "
          "people, no hands, no scissors, no letters, no numbers, no labels.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "PACKET HOLE: R1C1",
    "PACKET MARK: TOP-LEFT",
    "SHEET HOLES: R1C1, R1C4, R4C1, R4C4",
    "SHEET HOLE COUNT: 4",
    "SHEET MARK: TOP-LEFT",
    "DETAIL: packet punched at its top-left cell, opened sheet holed at its four corners, one black square in each top-left corner",
])
CHECK = "\n".join([
    "PACKET: EXACT",
    "HOLES: EXACT",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: UNFOLDED TRUE",
    "DETAIL: packet hole at the carded cell, sheet holes exactly the derived four corners, mark single in both panels.",
])
NOTES = ("Reproduce this plate exactly, unchanged - same two panels, same packet and same opened sheet in "
         "the same places, same holes and same printed square, same framing, no added marks and no other text.")
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD_TXT), chat_response(PROMPT), chat_response(READ),
        chat_response(CHECK), chat_response(NOTES),
        chat_response(READ), chat_response(CHECK),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"unfolded true": 0.7, "holes wrong": 0.1,
                  "punch wrong": 0.08, "mark wrong": 0.07, "scene unreadable": 0.05}),
    ])
    wf = Workflow.load("aw-punch/graphs/punch-check.noodle-graph.json",
                       base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors
    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 7, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash"], models
    cm0 = str(chats[1].json)
    assert "PUNCH CARD" in cm0 and "CORNER SHEET" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "PUNCH CARD" not in rd and "CORNER SHEET" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "PUNCH READ" in cm and "PACKET HOLE: R1C1" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "UNFOLD AUDIT" in ed and "UNFOLDED TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "unfolded-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this plate exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "unfolded true", "holes wrong", "punch wrong",
        "mark wrong", "scene unreadable"], q
    assert result.nodes["audit"].out["text"] == "unfolded true"
    assert "VERDICT: UNFOLDED TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: UNFOLDED TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (CORNER SHEET, punch R1C1, derived holes the four corners, mark control) -> brief -> plate -> blind punch read -> unfold audit (UNFOLDED TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (UNFOLDED TRUE), verdict kept as side output")
finally:
    mock.stop()
