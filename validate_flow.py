#!/usr/bin/env python3
"""Offline mock-run validation for flow-check (closed loop). No network, no spend.
The flow law is verified in code: for every menu board, the carded solution fill
partitions the 4x4 grid into four induced paths - each colour exactly 4 cells, its
two endpoint (dot) cells of same-colour degree 1, every other cell degree 2, each
colour connected, all 16 cells covered. The auditor's classification (FLOW TRUE /
PATH WRONG / GAP LEFT / CONTROL WRONG / UNBUILT) is exercised on canned reads,
including the signature splits: a fork (a non-dot cell of degree 1 after a
recolour), a stranded gap (GAP outranks the path break it causes), a moved dot
(CONTROL WRONG on a pixel-perfect grid), and a dead-end colour. Canned round 1:
HARBOUR BOARD read back perfectly, so the gated editor must demand a verbatim
copy; round 2 re-audits FLOW TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

NAMES = {"R": "RED", "B": "BLUE", "G": "GREEN", "O": "ORANGE"}
MENU = {
    "HARBOUR BOARD": [["R","B","B","B"],["R","R","G","B"],["O","R","G","G"],["O","O","O","G"]],
    "TOWER BOARD": [["R","R","O","O"],["B","R","R","O"],["B","G","G","O"],["B","B","G","G"]],
    "COURTYARD BOARD": [["B","B","B","R"],["B","G","R","R"],["G","G","R","O"],["G","O","O","O"]],
    "ORCHARD BOARD": [["G","O","O","O"],["G","G","R","O"],["B","G","R","R"],["B","B","B","R"]],
}

def analyse(grid):
    """grid: 4x4 colour codes (or 'W' white, '?' unknown). Returns per-colour
    (cells, endpoints by degree, lawful?) using degree within the colour."""
    out = {}
    for code in "RBGO":
        cells = [(r, c) for r in range(4) for c in range(4) if grid[r][c] == code]
        def deg(cell):
            r, c = cell
            return sum(1 for dr, dc in ((1,0),(-1,0),(0,1),(0,-1))
                       if 0 <= r+dr < 4 and 0 <= c+dc < 4 and grid[r+dr][c+dc] == code)
        degs = {cell: deg(cell) for cell in cells}
        ends = [cell for cell in cells if degs[cell] == 1]
        # connectivity
        seen = set()
        if cells:
            stack = [cells[0]]
            while stack:
                cur = stack.pop()
                if cur in seen: continue
                seen.add(cur)
                r, c = cur
                stack += [(r+dr, c+dc) for dr, dc in ((1,0),(-1,0),(0,1),(0,-1))
                          if (r+dr, c+dc) in degs and (r+dr, c+dc) not in seen]
        out[code] = (cells, ends, degs, seen == set(cells))
    return out

EPS = {}
for name, grid in MENU.items():
    a = analyse(grid)
    eps = {}
    for code in "RBGO":
        cells, ends, degs, conn = a[code]
        assert len(cells) == 4 and len(ends) == 2 and conn, (name, code)
        assert all(degs[cell] == 2 for cell in cells if cell not in ends), (name, code)
        eps[code] = sorted((r+1, c+1) for r, c in ends)
    EPS[name] = eps
    assert sum(len(a[code][0]) for code in "RBGO") == 16, name
print("flow law OK: all four boards - four induced paths, 4 cells per colour, dots are the degree-1 cells, full coverage")

def score(read_grid, read_dots, card_name, scene="COMPLETE"):
    card = MENU[card_name]
    endpoints = sum(1 for code in "RBGO" for cell in EPS[card_name][code]
                    if cell in read_dots.get(code, []))
    grid_score = sum(1 for r in range(4) for c in range(4) if read_grid[r][c] == card[r][c])
    coverage = sum(1 for r in range(4) for c in range(4) if read_grid[r][c] in "RBGO")
    a = analyse(read_grid)
    paths = 0
    for code in "RBGO":
        cells, ends, degs, conn = a[code]
        dots = [(r-1, c-1) for r, c in read_dots.get(code, [])]
        lawful = (conn and len(cells) >= 2 and len(dots) == 2
                  and all(d in cells for d in dots)
                  and all(degs[d] == 1 for d in dots)
                  and all(degs[cell] == 2 for cell in cells if cell not in dots))
        paths += 1 if lawful else 0
    control = "KEPT" if endpoints == 8 else "WRONG"
    flat = [x for row in read_grid for x in row]
    if scene != "COMPLETE" or "?" in flat:
        verdict = "UNBUILT"
    elif control == "WRONG":
        verdict = "CONTROL WRONG"
    elif coverage < 16:
        verdict = "GAP LEFT"
    elif paths < 4:
        verdict = "PATH WRONG"
    else:
        verdict = "FLOW TRUE"
    return endpoints, grid_score, paths, coverage, control, verdict

def dots_of(name):
    return {code: list(EPS[name][code]) for code in "RBGO"}

def copy_grid(name):
    return [row[:] for row in MENU[name]]

H = "HARBOUR BOARD"
assert score(copy_grid(H), dots_of(H), H) == (8, 16, 4, 16, "KEPT", "FLOW TRUE")
# fork/dead-end: recolour R2C2 from RED to BLUE - blue gains a degree-1 non-dot cell, red splits
fk = copy_grid(H); fk[1][1] = "B"
assert score(fk, dots_of(H), H)[5] == "PATH WRONG", score(fk, dots_of(H), H)
# gap: one cell left white - GAP LEFT outranks the path break it causes
gp = copy_grid(H); gp[3][0] = "W"
s = score(gp, dots_of(H), H); assert s[3] == 15 and s[5] == "GAP LEFT", s
# dead end: recolour R3C4 GREEN -> ORANGE strands green and isolates the orange cell
de = copy_grid(H); de[2][3] = "O"
assert score(de, dots_of(H), H)[5] == "PATH WRONG", score(de, dots_of(H), H)
# moved dot on a pixel-perfect grid: CONTROL WRONG
md = dots_of(H); md["R"] = [(1, 1), (3, 3)]
s = score(copy_grid(H), md, H); assert s[0] == 7 and s[5] == "CONTROL WRONG", s
# unbuilt: incomplete scene, and a ? cell
assert score(copy_grid(H), dots_of(H), H, scene="INCOMPLETE")[5] == "UNBUILT"
ub = copy_grid(H); ub[0][0] = "?"
assert score(ub, dots_of(H), H)[5] == "UNBUILT"
print("flow audit classification OK: true / fork / gap (outranks path) / dead end / moved dot / unbuilt all classified")

CARD_TXT = "\n".join([
    "BOARD: HARBOUR BOARD",
    "DOT RED: row 1 column 1 and row 3 column 2",
    "DOT BLUE: row 1 column 2 and row 2 column 4",
    "DOT GREEN: row 2 column 3 and row 4 column 4",
    "DOT ORANGE: row 3 column 1 and row 4 column 3",
    "SOLUTION (the one carded fill, row by row from the top; the auditor also derives validity from the read grid alone, so a different lawful fill still passes):",
    "ROW 1: RED BLUE BLUE BLUE",
    "ROW 2: RED RED GREEN BLUE",
    "ROW 3: ORANGE RED GREEN GREEN",
    "ROW 4: ORANGE ORANGE ORANGE GREEN",
    "CONTROL: the eight endpoint dots - every menu board's dots are the givens of the puzzle, dealt before any solving; a dot that stands in a different cell, or in a different colour, or is missing, has broken the control, whatever the paths do",
    "CONTROL STATE: DOTS AS DEALT",
    "DRESSING: a harbour-blue board with thick white grid lines, each cell a bold flat colour block with rounded corners, the endpoint dots as large white-ringed circles",
])
PROMPT = ("One flat, straight-on, diagram-style 4 by 4 puzzle board on a harbour-blue board with thick white grid lines, each cell a "
          "bold flat colour block with rounded corners and large white-ringed circular dots. The red dots stand in row 1 column 1 "
          "and row 3 column 2. The blue dots stand in row 1 column 2 and row 2 column 4. The green dots stand in row 2 column 3 "
          "and row 4 column 4. The orange dots stand in row 3 column 1 and row 4 column 3. Solve the board as you paint it: join "
          "each colour's two dots with one single path of that colour stepping only up, down, left or right; a dot cell touches "
          "exactly one cell of its own colour and every other cell of a colour touches exactly two, with no branches, no dead "
          "ends and no split pieces; the four paths together fill all sixteen cells, none left white and none shared. No "
          "letters, words or numbers anywhere, no fifth row or column, no extra dots.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "ROW 1: RED BLUE BLUE BLUE",
    "ROW 2: RED RED GREEN BLUE",
    "ROW 3: ORANGE RED GREEN GREEN",
    "ROW 4: ORANGE ORANGE ORANGE GREEN",
    "DOT RED: 1,1 and 3,2",
    "DOT BLUE: 1,2 and 2,4",
    "DOT GREEN: 2,3 and 4,4",
    "DOT ORANGE: 3,1 and 4,3",
    "DETAIL: harbour-blue board, sixteen bold cells, eight white-ringed dots",
])
CHECK = "\n".join([
    "ENDPOINTS: 8 of 8",
    "GRID: 16 of 16",
    "PATHS: 4 of 4",
    "COVERAGE: 16 of 16",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: FLOW TRUE",
    "DETAIL: every colour is one lawful path between its dots and no cell stands white.",
])
NOTES = ("Reproduce this board exactly, unchanged - same board, same grid, same cells in the same colours, same eight "
         "white-ringed dots in the same cells, no added or removed dots and no other marks.")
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
        decision({"flow true": 0.7, "path wrong": 0.08,
                  "gap left": 0.08, "control wrong": 0.08,
                  "diagram unreadable": 0.06}),
    ])
    wf = Workflow.load("aw-flow/graphs/flow-check.noodle-graph.json",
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
    assert "FLOW CARD" in cm0 and "HARBOUR BOARD" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "SOLUTION" not in pp and "ROW 1: RED BLUE" not in pp, "painter prompt must carry dots and law only, never the solution"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "FLOW CARD" not in rd and "HARBOUR BOARD" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "FLOW READ" in cm and "ROW 2: RED RED GREEN BLUE" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "FLOW AUDIT" in ed and "FLOW TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "flow-true audit must gate the editor to a verbatim copy"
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
        "flow true", "path wrong", "gap left",
        "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "flow true"
    assert "VERDICT: FLOW TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: FLOW TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (HARBOUR BOARD, dots dealt, solution code-verified) -> brief (dots + law only) -> solved board -> blind flow read -> flow audit (FLOW TRUE, PATHS 4 of 4 derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (FLOW TRUE), verdict kept as side output")
finally:
    mock.stop()
