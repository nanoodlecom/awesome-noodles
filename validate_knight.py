#!/usr/bin/env python3
"""Offline mock-run validation for knight-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each REACH list re-enumerated from its KNIGHT square under the knight-move law
((1,2)/(2,1) offsets on a 6x6 board, columns A-F, rows 1-6) and matched against
the card, with reach counts 8/6/4/3 asserted. The auditor's classification
(REACH TRUE / ILLEGAL TOKEN / REACH INCOMPLETE / ANCHOR WRONG / UNREADABLE) is
exercised on canned reads, including the signature splits: a star on an adjacent
square is ILLEGAL (ADJACENT), two-away straight is STRAIGHT-TWO, two-away
diagonal is DIAGONAL-TWO, a legal-but-incomplete set is REACH INCOMPLETE, and a
knight on the wrong square is ANCHOR WRONG even when its own neighbourhood is
perfectly starred. Canned round 1: COPPER read back perfectly, so the gated
editor must demand a verbatim copy; round 2 re-audits REACH TRUE. The painter
brief is asserted blind to the answer: it carries the knight square and the
law, never the reach list, the reach count or the card name."""
import json
import os
import re
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
sys.path.insert(0, os.path.expanduser("~/workspace/nanoodle-dev/nanoodle-py/src"))
sys.path.insert(0, os.path.expanduser("~/workspace/nanoodle-dev/nanoodle-py"))
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

HERE = os.path.dirname(os.path.abspath(__file__))
GRAPH_PATH = os.path.join(HERE, "graphs/knight-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def reach_of(sq):
    c, r = ord(sq[0]) - 64, int(sq[1:])
    out = []
    for dc, dr in [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]:
        nc, nr = c + dc, r + dr
        if 1 <= nc <= 6 and 1 <= nr <= 6:
            out.append(chr(64 + nc) + str(nr))
    return sorted(out)

def classify_offset(anchor, sq):
    dc = abs((ord(sq[0]) - 64) - (ord(anchor[0]) - 64))
    dr = abs(int(sq[1:]) - int(anchor[1:]))
    if max(dc, dr) <= 1:
        return "ADJACENT"
    if (dc, dr) in [(2, 0), (0, 2)]:
        return "STRAIGHT-TWO"
    if (dc, dr) == (2, 2):
        return "DIAGONAL-TWO"
    return "FAR"

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    knight = re.search(r"KNIGHT: ([A-F][1-6]) ", block).group(1)
    count = int(re.search(r"REACH COUNT: (\d+)", block).group(1))
    reach = re.search(r"REACH: ([A-F0-9, ]+?) \(", block).group(1).split(", ")
    derived = reach_of(knight)
    assert reach == derived, (name, reach, derived)
    assert count == len(reach), name
    CARDS[name] = (knight, reach)
assert [len(v[1]) for v in CARDS.values()] == [8, 6, 4, 3], CARDS
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} knight {v[0]} -> {len(v[1])} squares {v[1]}" for k, v in CARDS.items()))

def audit(knight_card, reach_card, knight_read, stars, scene="COMPLETE"):
    if scene != "COMPLETE" or knight_read in (None, "NONE") or "?" in stars:
        return "UNREADABLE", None
    if knight_read != knight_card:
        return "ANCHOR WRONG", None
    illegal = [(s, classify_offset(knight_card, s)) for s in stars if s not in reach_card]
    missing = [s for s in reach_card if s not in stars]
    if illegal:
        return "ILLEGAL TOKEN", illegal
    if missing:
        return "REACH INCOMPLETE", missing
    return "REACH TRUE", None

K, R = CARDS["COPPER"]
v, _ = audit(K, R, K, list(R))
assert v == "REACH TRUE", v
# signature cases: one illegal star of each offset class, rest of the set perfect
for sq, cls in [("C4", "ADJACENT"), ("C1", "STRAIGHT-TWO"), ("E5", "DIAGONAL-TWO"), ("F6", "FAR")]:
    v, ill = audit(K, R, K, list(R) + [sq])
    assert v == "ILLEGAL TOKEN" and ill == [(sq, cls)], (sq, v, ill)
# a legal but incomplete set: every star lawful, one reachable square bare
v, miss = audit(K, R, K, [s for s in R if s != "E4"])
assert v == "REACH INCOMPLETE" and miss == ["E4"], (v, miss)
# a knight on the wrong square outranks its own perfectly starred neighbourhood
K2, R2 = CARDS["VELVET"]
v, _ = audit(K, R, K2, list(R2))
assert v == "ANCHOR WRONG", v
# an unreadable star is UNREADABLE before any scoring
v, _ = audit(K, R, K, list(R)[:-1] + ["?"])
assert v == "UNREADABLE", v
print("auditor classification OK: REACH TRUE needs knight kept + set equality; ADJACENT / STRAIGHT-TWO / DIAGONAL-TWO / FAR stars are ILLEGAL TOKEN; a missing lawful square is REACH INCOMPLETE; a wrong knight is ANCHOR WRONG even with its own perfect neighbourhood; ? is UNREADABLE")

CARD = "\n".join([
    "CARD: COPPER",
    "KNIGHT: C3 (one black knight token stands on this square)",
    "REACH COUNT: 8",
    "REACH: A2, A4, B1, B5, D1, D5, E2, E4 (every square one knight move from C3, and no other square)",
    "KEEP: the knight stays on C3 and gold stars stand exactly on A2, A4, B1, B5, D1, D5, E2, E4 - 8 stars, no more, no fewer.",
])
BRIEF = ("One flat, straight-on, diagram-style board: exactly thirty-six squares in a 6 by 6 grid, thin grid lines, alternating pale cream and "
         "sage-green squares inside one thin dark frame, the column letters A to F printed small and dark along the top edge above their columns, "
         "the row numbers 1 to 6 printed small and dark along the left edge beside their rows, row 1 at the top, row 6 at the bottom. "
         "One black knight token - a simple flat horse-head medallion - stands on square C3, and no other piece stands anywhere. "
         "A knight moves in an L: exactly two squares in one straight direction and then exactly one square to the side, at a right angle - "
         "from its square it can land on any square whose column differs by 1 and whose row differs by 2, or whose column differs by 2 and whose "
         "row differs by 1, provided that square is on the board. Work out every square the knight can reach from C3 yourself and place one large "
         "gold star, centred, on each reachable square - and on no other square. No other piece or token, no words beyond the edge labels, "
         "no people or scenery, no photograph or 3D shading.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "KNIGHT: C3",
    "STARS: B1, D1, A2, E2, A4, E4, B5, D5",
    "DETAIL: one knight at C3, eight gold stars around it",
])
CHECK = "\n".join([
    "KNIGHT: KEPT",
    "DERIVED COUNT: 8",
    "REACH: 8 of 8",
    "MISSING: NONE",
    "ILLEGAL: NONE",
    "SCENE: COMPLETE",
    "VERDICT: REACH TRUE",
    "DETAIL: every star stands on a square one knight move from C3 and every such square carries one.",
    "COUNT NOTE: the read knight C3 derives eight reachable squares",
])
NOTES = ("Reproduce this board exactly, unchanged - same thirty-six squares with the same labels, the knight token on the same square and "
         "every gold star on the same square, no added or removed details and no other changes.")
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(BRIEF), chat_response(READ),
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
        decision({"reach true": 0.7, "illegal token": 0.1, "reach incomplete": 0.08,
                  "anchor wrong": 0.06, "unreadable": 0.06}),
    ])
    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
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
    assert "BOARD CARD" in cm0 and "COPPER" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "C3" in pp and "knight moves in an L" in pp, "painter prompt must carry the knight square and the law"
    for sq in R:
        assert sq not in pp or sq == "C3", f"painter prompt must NOT carry the reach square {sq}"
    assert "REACH" not in pp and "COPPER" not in pp, "painter prompt must not carry the reach list or the card name"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "BOARD CARD" not in rd and "COPPER" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "BOARD READ" in cm or "STARS:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "REACH TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "reach-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this board exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "reach true", "illegal token", "reach incomplete",
        "anchor wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "reach true"
    assert "VERDICT: REACH TRUE" in result.nodes["checker"].out["text"]
    assert "REACH: 8 of 8" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (COPPER knight C3 -> 8 squares, menu re-verified in code) -> blind brief (knight square + law only, reach list withheld) -> painted board -> blind squares read -> knight audit (REACH TRUE, knight/derived/missing/illegal scored) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (REACH TRUE), verdict kept as side output")
finally:
    mock.stop()
