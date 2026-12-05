#!/usr/bin/env python3
"""Offline mock-run validation for minesweeper-check (closed loop). No network, no spend.
The derivation law is verified in code: for every menu board, every number equals the
count of mines in its (up to) eight neighbouring cells, blanks touch no mine, the centre
cell is always a mine, and there are exactly five mines. The auditor's classification
(BOARD TRUE / MINE WRONG / NUMBER WRONG / CONTROL WRONG / UNBUILT) is exercised on canned
reads, including the signature split: a board whose mines drifted but whose numbers
honestly follow its own mines (DERIVED 20, MINES short) versus a board with carded mines
whose numbers betray them (MINES 5, DERIVED short). Canned round 1: HARBOUR BOARD read
back perfectly, so the gated editor must demand a verbatim copy; round 2 re-audits
BOARD TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

MENU = {
    "HARBOUR BOARD": [(1, 1), (1, 3), (3, 3), (4, 1), (5, 5)],
    "ORCHARD BOARD": [(2, 2), (2, 4), (3, 3), (4, 1), (5, 5)],
    "LANTERN BOARD": [(1, 3), (2, 5), (3, 3), (4, 1), (5, 3)],
    "COPPER BOARD": [(1, 2), (3, 1), (3, 3), (3, 5), (5, 4)],
}

def board(mines):
    ms = set(mines)
    g = []
    for r in range(1, 6):
        row = []
        for c in range(1, 6):
            if (r, c) in ms:
                row.append("M")
            else:
                n = sum((r + dr, c + dc) in ms for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0))
                row.append(str(n) if n else ".")
        g.append(row)
    return g

BOARDS = {}
for name, mines in MENU.items():
    assert len(set(mines)) == 5 and (3, 3) in mines, name
    g = board(mines)
    BOARDS[name] = g
    # re-verify every cell from scratch
    for r in range(5):
        for c in range(5):
            if g[r][c] == "M":
                assert (r + 1, c + 1) in mines
            else:
                n = sum((r + 1 + dr, c + 1 + dc) in mines for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0))
                assert g[r][c] == (str(n) if n else "."), (name, r, c)
print("derivation law OK: all four boards - five mines, centre mined, every number equals its neighbour-mine count, blanks touch no mine")

def score(read, card_name, scene="COMPLETE"):
    card = BOARDS[card_name]
    mines = sum(1 for r in range(5) for c in range(5) if card[r][c] == "M" and read[r][c] == "M")
    spurious = sum(1 for r in range(5) for c in range(5) if card[r][c] != "M" and read[r][c] == "M")
    numbers = sum(1 for r in range(5) for c in range(5) if card[r][c] != "M" and read[r][c] == card[r][c])
    derived = 0
    read_mines = {(r + 1, c + 1) for r in range(5) for c in range(5) if read[r][c] == "M"}
    for r in range(5):
        for c in range(5):
            if read[r][c] == "M" or read[r][c] == "?":
                continue
            n = sum((r + 1 + dr, c + 1 + dc) in read_mines for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0))
            if read[r][c] == (str(n) if n else "."):
                derived += 1
    control = "KEPT" if read[2][2] == "M" else "WRONG"
    if scene != "COMPLETE" or any(v == "?" for row in read for v in row):
        verdict = "UNBUILT"
    elif control == "WRONG":
        verdict = "CONTROL WRONG"
    elif mines < 5 or spurious:
        verdict = "MINE WRONG"
    elif numbers < 20:
        verdict = "NUMBER WRONG"
    else:
        verdict = "BOARD TRUE"
    return mines, numbers, derived, control, verdict

TRUE = BOARDS["HARBOUR BOARD"]
assert score(TRUE, "HARBOUR BOARD") == (5, 20, 20, "KEPT", "BOARD TRUE")
# mines drifted (corner mine moved), numbers honestly re-derived from the wrong mines
drift = board([(1, 2), (1, 3), (3, 3), (4, 1), (5, 5)])
m, n, d, ctl, v = score(drift, "HARBOUR BOARD")
assert v == "MINE WRONG" and d == 20, (m, n, d, v)
# carded mines, one digit miscounted: (2,2) should be 3, paint 2
bad = [row[:] for row in TRUE]; bad[1][1] = "2"
m, n, d, ctl, v = score(bad, "HARBOUR BOARD")
assert v == "NUMBER WRONG" and m == 5 and d == 19, (m, n, d, v)
# centre mine missing
noc = [row[:] for row in TRUE]; noc[2][2] = "2"
assert score(noc, "HARBOUR BOARD")[4] == "CONTROL WRONG"
assert score(TRUE, "HARBOUR BOARD", scene="INCOMPLETE")[4] == "UNBUILT"
unread = [row[:] for row in TRUE]; unread[0][0] = "?"
assert score(unread, "HARBOUR BOARD")[4] == "UNBUILT"
print("minesweeper audit classification OK: board true / mine wrong (numbers still derived-true) / number wrong / control wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: HARBOUR BOARD",
    "MINES (5, row then column, 1 is the top row and the leftmost column): row 1, column 1; row 1, column 3; row 3, column 3; row 4, column 1; row 5, column 5",
    "SOLUTION (row 1 at the top; M is a mine, a digit is that cell's neighbour-mine count, . is a cell touching no mine, left blank):",
    "ROW 1: M 2 M 1 .",
    "ROW 2: 1 3 2 2 .",
    "ROW 3: 1 2 M 1 .",
    "ROW 4: M 2 1 2 1",
    "ROW 5: 1 1 . 1 M",
    "NUMBERED: 16 cells; BLANK: 4 cells",
    "CONTROL: the centre cell (row 3, column 3) - every menu board plants a mine there, so a derived board must show a mine in the centre; a number or a blank in the centre means the mine set was never planted as carded",
    "CONTROL STATE: MINE",
    "DRESSING: pale sand-coloured cells with thin teal grid lines and frame, mines as round black sea-mines with short spikes, numbers in bold dark teal",
])
PROMPT = ("One flat, straight-on, diagram-style 5 by 5 minesweeper board with pale sand-coloured cells, thin teal "
          "grid lines and frame, numbers in bold dark teal: exactly five rows and five columns of equal square "
          "cells. Exactly five cells hold a round black spiky sea-mine: row 1 column 1, row 1 column 3, row 3 "
          "column 3, row 4 column 1 and row 5 column 5. Every other cell shows the count of mines in the (up to) "
          "eight cells touching it - horizontally, vertically and diagonally - as one single bold digit; a cell "
          "touching no mine stays completely blank, with no zero. Derive every number cell by cell from the five "
          "mine positions. No zero digits, no flags, no timer, no smiley face, no letters or words, no second board.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "ROW 1: M 2 M 1 .",
    "ROW 2: 1 3 2 2 .",
    "ROW 3: 1 2 M 1 .",
    "ROW 4: M 2 1 2 1",
    "ROW 5: 1 1 . 1 M",
    "DETAIL: teal-framed 5 by 5 board, five spiky black mines, bold teal numbers",
])
CHECK = "\n".join([
    "MINES: 5 of 5",
    "NUMBERS: 20 of 20",
    "DERIVED: 20 of 20",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: BOARD TRUE",
    "DETAIL: all five mines stand carded and every number equals its neighbour-mine count.",
])
NOTES = ("Reproduce this board exactly, unchanged - same frame, same grid lines, same mines, same numbers and "
         "same blank cells in the same positions, same colours, no added or removed cells and no other marks.")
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
        decision({"board true": 0.7, "mine wrong": 0.1,
                  "number wrong": 0.08, "control wrong": 0.06,
                  "diagram unreadable": 0.06}),
    ])
    wf = Workflow.load("aw-minesweeper/graphs/minesweeper-check.noodle-graph.json",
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
    assert "MINESWEEPER CARD" in cm0 and "HARBOUR BOARD" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "MINESWEEPER CARD" not in rd and "HARBOUR BOARD" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "MINESWEEPER READ" in cm and "ROW 1: M 2 M 1 ." in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "MINESWEEPER AUDIT" in ed and "BOARD TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "board-true audit must gate the editor to a verbatim copy"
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
        "board true", "mine wrong", "number wrong",
        "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "board true"
    assert "VERDICT: BOARD TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: BOARD TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (HARBOUR BOARD, mines (1,1) (1,3) (3,3) (4,1) (5,5), control centre mine) -> brief (law + mines only) -> derived board -> blind minesweeper read -> minesweeper audit (BOARD TRUE, DERIVED 20 of 20) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (BOARD TRUE), verdict kept as side output")
finally:
    mock.stop()
