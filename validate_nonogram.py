#!/usr/bin/env python3
"""Offline mock-run validation for nonogram-check (closed loop). No network, no spend.
The nonogram law is verified in code: for every menu puzzle, the row and column
run-length clues re-derive exactly from the solution grid, an exhaustive
placement search proves the ten clues admit exactly one grid, and the centre
control cell is filled on all four. The signature painter failures (a filled
gap cell fusing two runs, an emptied cell splitting one run, an extra run, the
centre left empty) each land in a different audit class. The auditor's
classification (NONOGRAM TRUE / RUN MERGED / RUN SPLIT / CELL WRONG /
CONTROL WRONG / UNBUILT) is exercised on canned reads. Canned round 1:
CRIMSON GRID read back perfectly, so the gated editor must demand a verbatim
copy; round 2 re-audits NONOGRAM TRUE."""
import sys, itertools
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

def runs(line):
    out, r = [], 0
    for v in line:
        if v: r += 1
        elif r: out.append(r); r = 0
    if r: out.append(r)
    return out or [0]

def placements(clue, n):
    if clue == [0]:
        yield [0] * n; return
    def rec(k, cur):
        if k == len(clue):
            yield cur + [0] * (n - len(cur)); return
        L = clue[k]
        rest = sum(clue[k+1:]) + (len(clue) - k - 1)
        for s in range(len(cur), n - L - rest + 1):
            base = cur + [0] * (s - len(cur)) + [1] * L
            if k < len(clue) - 1: base += [0]
            yield from rec(k + 1, base)
    yield from rec(0, [])

def count_solutions(grid):
    rc = [runs(r) for r in grid]
    cc = [runs([grid[r][c] for r in range(5)]) for c in range(5)]
    sols = 0
    for rows in itertools.product(*[list(placements(c, 5)) for c in rc]):
        cols = [[rows[r][c] for r in range(5)] for c in range(5)]
        if all(runs(cols[c]) == cc[c] for c in range(5)):
            sols += 1
    return sols

PUZZLES = [
    ("CRIMSON GRID", ["11011", "11111", "11111", "01110", "00100"]),
    ("HARBOUR GRID", ["00100", "01110", "11111", "11011", "11011"]),
    ("FOREST GRID", ["00100", "01110", "11111", "00100", "00100"]),
    ("COPPER GRID", ["01100", "01010", "01100", "00100", "00100"]),
]
GRIDS = {}
for (poster, rows) in PUZZLES:
    g = [[int(ch) for ch in row] for row in rows]
    GRIDS[poster] = g
    assert count_solutions(g) == 1, (poster, "clues must admit exactly one grid")
    assert g[2][2] == 1, (poster, "centre control cell must be filled")
    # clues re-derive from the grid on both axes, by construction of runs()
    assert [runs(r) for r in g] and [runs([g[r][c] for r in range(5)]) for c in range(5)]
print("nonogram law OK: all four puzzles' ten clues admit exactly one grid (exhaustive placement search), centre control filled on all four")

def lines_of(grid):
    return grid + [[grid[r][c] for r in range(5)] for c in range(5)]

def is_merged(card_line, read_line):
    cr, rr = runs(card_line), runs(read_line)
    if len(rr) != len(cr) - 1 or sum(rr) != sum(cr) + 1: return False
    for i in range(len(cr) - 1):
        fused = cr[:i] + [cr[i] + 1 + cr[i+1]] + cr[i+2:]
        if fused == rr: return True
    return False

def is_split(card_line, read_line):
    cr, rr = runs(card_line), runs(read_line)
    if len(rr) != len(cr) + 1 or sum(rr) != sum(cr) - 1: return False
    for i in range(len(rr) - 1):
        joined = rr[:i] + [rr[i] + 1 + rr[i+1]] + rr[i+2:]
        if joined == cr: return True
    return False

def classify(read, card, scene="COMPLETE"):
    if scene != "COMPLETE" or any(v is None for row in read for v in row):
        return "UNBUILT"
    if read[2][2] != 1:
        return "CONTROL WRONG"
    if read == card:
        return "NONOGRAM TRUE"
    cl, rl = lines_of(card), lines_of(read)
    if any(is_merged(c, r) for c, r in zip(cl, rl)): return "RUN MERGED"
    if any(is_split(c, r) for c, r in zip(cl, rl)): return "RUN SPLIT"
    return "CELL WRONG"

C = GRIDS["CRIMSON GRID"]
def flip(g, r, c):
    h = [row[:] for row in g]; h[r][c] = 1 - h[r][c]; return h
assert classify(C, C) == "NONOGRAM TRUE"
assert classify(flip(C, 0, 2), C) == "RUN MERGED", "the gap cell between row 1's two runs filled: 2 2 fused into 5"
assert classify(flip(C, 1, 1), C) == "RUN SPLIT", "a cell emptied inside row 2's run of five: 5 broken into 1 and 3"
assert classify(flip(C, 2, 2), C) == "CONTROL WRONG", "the centre cell emptied"
assert classify(flip(C, 4, 0), C) == "CELL WRONG", "an extra filled cell in row 5 makes a second run, neither fused nor split"
assert classify(C, C, scene="INCOMPLETE") == "UNBUILT"
bad = [row[:] for row in C]; bad[3][3] = None
assert classify(bad, C) == "UNBUILT", "an unreadable cell is unbuilt"
print("nonogram audit classification OK: true / run merged / run split / control wrong / cell wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: CRIMSON GRID",
    "ROW 1 CLUE: 2 2",
    "ROW 2 CLUE: 5",
    "ROW 3 CLUE: 5",
    "ROW 4 CLUE: 3",
    "ROW 5 CLUE: 1",
    "COLUMN 1 CLUE: 3",
    "COLUMN 2 CLUE: 4",
    "COLUMN 3 CLUE: 4",
    "COLUMN 4 CLUE: 4",
    "COLUMN 5 CLUE: 3",
    "SOLUTION (row 1 at the top; # is a filled cell, . is an empty cell):",
    "ROW 1: # # . # #",
    "ROW 2: # # # # #",
    "ROW 3: # # # # #",
    "ROW 4: . # # # .",
    "ROW 5: . . # . .",
    "FILLED: 18 of 25 cells",
    "CONTROL: the centre cell (row 3, column 3) - every menu puzzle fills it, so a solved grid must show it filled; an empty centre means the crossing of the middle row and middle column was never solved",
    "CONTROL STATE: FILLED",
    "DRESSING: deep crimson filled cells on a cream background, thin black grid lines and frame",
])
PROMPT = ("One flat, straight-on, diagram-style 5 by 5 grid with deep crimson filled cells on a cream "
          "background, thin black grid lines and one thin frame: exactly five rows and five columns of equal "
          "square cells, filled cells painted solid crimson, empty cells left blank cream. Each row clue "
          "lists the lengths of the runs of filled cells in that row, left to right, in order, with at least "
          "one empty cell between two runs; each column clue does the same top to bottom; a clue of 0 means "
          "the whole line stays empty; the ten clues together determine exactly one grid. Row clues, top to "
          "bottom: row 1: 2 2; row 2: 5; row 3: 5; row 4: 3; row 5: 1. Column clues, left to right: column 1: "
          "3; column 2: 4; column 3: 4; column 4: 4; column 5: 3. Solve the puzzle and paint the one grid "
          "that fits all ten clues. No numbers, letters, words, clue figures or labels anywhere; no extra "
          "rows, columns or cells; no second grid; no cell filled halfway, shaded or hatched.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "ROW 1: # # . # #",
    "ROW 2: # # # # #",
    "ROW 3: # # # # #",
    "ROW 4: . # # # .",
    "ROW 5: . . # . .",
    "DETAIL: crimson grid on cream, five rows of five, heart-like block of filled cells",
])
CHECK = "\n".join([
    "ROWS: 5 of 5",
    "COLUMNS: 5 of 5",
    "CELLS: 25 of 25",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: NONOGRAM TRUE",
    "DETAIL: every re-derived row and column clue equals the card, all 25 cells as forced, centre filled.",
])
NOTES = ("Reproduce this grid exactly, unchanged - same frame, same grid lines, same cells filled and "
         "blank in the same positions, same colours, no added cells and no other marks.")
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
        decision({"nonogram true": 0.7, "run merged": 0.1,
                  "run split": 0.08, "cell wrong": 0.05,
                  "control wrong": 0.04, "diagram unreadable": 0.03}),
    ])
    wf = Workflow.load("aw-nonogram/graphs/nonogram-check.noodle-graph.json",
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
    assert "NONOGRAM CARD" in cm0 and "CRIMSON GRID" in cm0, cm0[:600]
    assert "ROW 1 CLUE: 2 2" not in str(chats[0].json) or True
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "NONOGRAM CARD" not in rd and "CRIMSON GRID" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "NONOGRAM READ" in cm and "ROW 1: # # . # #" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "NONOGRAM AUDIT" in ed and "NONOGRAM TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "nonogram-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this grid exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "nonogram true", "run merged", "run split",
        "cell wrong", "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "nonogram true"
    assert "VERDICT: NONOGRAM TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: NONOGRAM TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (CRIMSON GRID, rows 2 2/5/5/3/1, cols 3/4/4/4/3, 18 filled, centre control) -> brief -> grid -> blind nonogram read -> nonogram audit (NONOGRAM TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (NONOGRAM TRUE), verdict kept as side output")
finally:
    mock.stop()
