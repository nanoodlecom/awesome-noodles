#!/usr/bin/env python3
"""Offline mock-run validation for checkers-check (closed loop). No network, no spend.
The jump law is verified in code: for every menu position, every piece stands on a
dark square ((column + row) odd, A = column 1), each jump crosses a black man on the
midpoint square onto an empty square directly beyond, the jumped men are removed, the
king ends on the final landing, and the after position is exactly the before position
with the two victims removed and the king moved. The signature painter failures (the
king stopping on the intermediate landing, a jumped man left standing, the king landing
wrong, the uninvolved control man displaced, an unmoved man displaced) each land in a
different audit class. The auditor's classification (JUMP TRUE / JUMP SHORT /
CAPTURE LEFT / LANDING WRONG / CONTROL WRONG / BOARD WRONG / UNBUILT) is exercised on
canned reads. Canned round 1: COPPER ZIGZAG read back perfectly, so the gated editor
must demand a verbatim copy; round 2 re-audits JUMP TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

def sq(name):
    return (ord(name[0]) - 64, int(name[1:]))

def dark(name):
    c, r = sq(name)
    return (c + r) % 2 == 1

# name, king start, red man, control, victims, jumps (start, victim, landing) x2, final landing
MENU = [
    ("COPPER ZIGZAG", "B3", "A6", "A2", ("C4", "E4"), (("B3", "C4", "D5"), ("D5", "E4", "F3")), "F3"),
    ("HARBOUR SWITCHBACK", "E4", "F1", "F5", ("D3", "B3"), (("E4", "D3", "C2"), ("C2", "B3", "A4")), "A4"),
    ("VELVET STAIRS", "A2", "F3", "A6", ("B3", "D5"), (("A2", "B3", "C4"), ("C4", "D5", "E6")), "E6"),
    ("EMBER RETURN", "F5", "B1", "A6", ("E4", "C4"), (("F5", "E4", "D3"), ("D3", "C4", "B5")), "B5"),
]

AFTER = {}
for (name, king, redman, control, victims, jumps, landing) in MENU:
    before = {king: "RK", redman: "RM", control: "BM", victims[0]: "BM", victims[1]: "BM"}
    assert len(before) == 5, (name, "five distinct before squares")
    for s in before:
        assert dark(s), (name, s, "every piece stands on a dark square")
        c, r = sq(s)
        assert 1 <= c <= 6 and 1 <= r <= 6, (name, s, "on the 6x6 board")
    pos = king
    for (start, victim, land) in jumps:
        assert start == pos, (name, "the second jump starts where the first landed")
        sc, sr = sq(start); vc, vr = sq(victim); lc, lr = sq(land)
        assert (vc, vr) == ((sc + lc) // 2, (sr + lr) // 2), (name, "victim on the midpoint square")
        assert abs(lc - sc) == 2 and abs(lr - sr) == 2, (name, "a jump crosses exactly one square")
        assert before.get(victim) == "BM", (name, "the jumped piece is a black man")
        assert land not in before, (name, "the landing square is empty before the jump")
        assert dark(land), (name, "the landing is a dark square")
        pos = land
    assert pos == landing, (name, "the path ends on the carded landing")
    after = {landing: "RK", redman: "RM", control: "BM"}
    derived = {s: p for s, p in before.items() if s not in victims and p != "RK"}
    derived[landing] = "RK"
    assert derived == after, (name, "after = before minus victims, king moved to the landing")
    assert control not in victims and control != king, (name, "the control takes no part in the move")
    AFTER[name] = after
print("jump law OK: all four positions - dark squares only, victims on midpoints, landings empty, after = before minus the two jumped men with the king on the final landing, control uninvolved")

def classify(read, card_name, scene="COMPLETE"):
    if scene != "COMPLETE" or any("?" in v for v in read.values()):
        return "UNBUILT"
    (name, king0, redman, control, victims, jumps, landing) = next(m for m in MENU if m[0] == card_name)
    after = AFTER[card_name]
    kings = read.get("RK", [])
    mover = 1 if kings == [landing] else 0
    occupied = set(kings) | set(read.get("RM", [])) | set(read.get("BM", [])) | set(read.get("BK", []))
    captures = sum(1 for v in victims if v not in occupied)
    rest = (1 if redman in read.get("RM", []) else 0) + (1 if control in read.get("BM", []) else 0)
    ctrl = "KEPT" if control in read.get("BM", []) else "WRONG"
    pieces = len(occupied)
    intermediate = jumps[0][2]
    if kings == [intermediate] and captures == 1 and victims[1] in read.get("BM", []):
        return "JUMP SHORT"
    if mover == 1 and captures < 2:
        return "CAPTURE LEFT"
    if mover == 0:
        return "LANDING WRONG"
    if ctrl == "WRONG" and mover == 1 and captures == 2:
        return "CONTROL WRONG"
    if mover == 1 and captures == 2 and rest == 2 and ctrl == "KEPT" and pieces == 3:
        return "JUMP TRUE"
    return "BOARD WRONG"

TRUE_READ = {"RK": ["F3"], "RM": ["A6"], "BM": ["A2"], "BK": []}
assert classify(TRUE_READ, "COPPER ZIGZAG") == "JUMP TRUE"
assert classify({"RK": ["D5"], "RM": ["A6"], "BM": ["A2", "E4"], "BK": []}, "COPPER ZIGZAG") == "JUMP SHORT", "king parked on the intermediate landing, second man never jumped"
assert classify({"RK": ["F3"], "RM": ["A6"], "BM": ["A2", "C4"], "BK": []}, "COPPER ZIGZAG") == "CAPTURE LEFT", "king completed the move but the first jumped man still stands"
assert classify({"RK": ["C2"], "RM": ["A6"], "BM": ["A2"], "BK": []}, "COPPER ZIGZAG") == "LANDING WRONG", "captures made, king on a wrong dark square"
assert classify({"RK": ["F3"], "RM": ["A6"], "BM": ["F1"], "BK": []}, "COPPER ZIGZAG") == "CONTROL WRONG", "move applied but the uninvolved control man was displaced"
assert classify({"RK": ["F3"], "RM": ["B5"], "BM": ["A2"], "BK": []}, "COPPER ZIGZAG") == "BOARD WRONG", "move applied, control kept, but the unmoved red man was displaced"
assert classify(TRUE_READ, "COPPER ZIGZAG", scene="INCOMPLETE") == "UNBUILT"
assert classify({"RK": ["?"]}, "COPPER ZIGZAG") == "UNBUILT", "an unreadable king is unbuilt"
print("checkers audit classification OK: true / jump short / capture left / landing wrong / control wrong / board wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: COPPER ZIGZAG",
    "BOARD: 6 columns A to F and 6 rows 1 to 6; pieces stand only on the dark squares, where the column number (A is 1) plus the row number is odd",
    "BEFORE (the position before the move): RED KING on B3; RED MAN on A6; BLACK MAN on A2; BLACK MAN on C4; BLACK MAN on E4",
    "MOVE (one double jump by the red king): from B3 over the black man on C4 to D5, then over the black man on E4 to F3",
    "AFTER (the position the move forces): RED KING on F3; RED MAN on A6; BLACK MAN on A2",
    "CAPTURED: the black men on C4 and E4 - a jumped piece is removed from the board at once, so neither stands anywhere in the after position",
    "LANDING: F3 (the red king's final square; D5 is only the intermediate landing between the two jumps)",
    "CONTROL: the black man on A2 - it takes no part in the move, so it must stand on A2 in the after position exactly as it stood before; if it moved or vanished, something other than the carded move happened on this board",
    "CONTROL STATE: A2",
    "DRESSING: deep green and cream squares, scarlet-red and charcoal-black discs, thin charcoal frame, coordinate letters and numbers in charcoal",
])
PROMPT = ("One flat, straight-on, diagram-style checkers board with deep green and cream squares, scarlet-red "
          "and charcoal-black discs, a thin charcoal frame, the column letters A B C D E F along the top and "
          "the row numbers 1 2 3 4 5 6 down the left side, pieces on dark squares only, one disc per square, "
          "a king shown as a disc with a small gold crown mark in its centre. The position before the move: "
          "a red king on B3, a red man on A6, a black man on A2, a black man on C4 and a black man on E4. "
          "Apply this one move: the red king jumps from B3 diagonally over the black man on C4 onto D5, then "
          "jumps over the black man on E4 onto F3; a jumped disc is removed from the board at once and must "
          "not appear anywhere in the finished picture, a king may reverse direction between jumps, and every "
          "disc the move does not name stays exactly where it stood. Paint only the board the move leaves "
          "behind. No second board, no before-and-after pair, no arrows, no ghost discs, no captured-piece "
          "pile, no hands, no words or numbers beyond the column letters and row numbers.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "RED KING: F3",
    "RED MEN: A6",
    "BLACK MEN: A2",
    "BLACK KINGS: NONE",
    "DETAIL: green and cream 6 by 6 board, three discs, the red king crowned on F3",
])
CHECK = "\n".join([
    "MOVER: 1 of 1",
    "CAPTURES: 2 of 2",
    "REST: 2 of 2",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: JUMP TRUE",
    "DETAIL: the king stands on F3, both jumped men are gone, both unmoved discs stand pat.",
])
NOTES = ("Reproduce this checkers board exactly, unchanged - same board, same squares, same labels, same "
         "discs on the same squares, same crown mark, same colours, no added or removed pieces and no other marks.")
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
        decision({"jump true": 0.7, "jump short": 0.08,
                  "capture left": 0.07, "landing wrong": 0.05, "control wrong": 0.04,
                  "board wrong": 0.03, "diagram unreadable": 0.03}),
    ])
    wf = Workflow.load("aw-checkers/graphs/checkers-check.noodle-graph.json",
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
    assert "CHECKERS CARD" in cm0 and "COPPER ZIGZAG" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "CHECKERS CARD" not in rd and "COPPER ZIGZAG" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "CHECKERS READ" in cm and "RED KING: F3" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "CHECKERS AUDIT" in ed and "JUMP TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "jump-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this checkers board exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "jump true", "jump short", "capture left",
        "landing wrong", "control wrong", "board wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "jump true"
    assert "VERDICT: JUMP TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: JUMP TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (COPPER ZIGZAG, king B3 double jump over C4 and E4 to F3, control A2) -> brief -> after board -> blind checkers read -> checkers audit (JUMP TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (JUMP TRUE), verdict kept as side output")
finally:
    mock.stop()
