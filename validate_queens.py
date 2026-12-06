#!/usr/bin/env python3
"""Offline mock-run validation for queens-check (closed loop). No network, no spend.
The five-queens law is verified in code: all ten lawful 5x5 placements are enumerated;
every menu board's carded solution is lawful, its anchor is its row-1 queen, and each
anchor admits exactly one further lawful placement (the exoneration case). The auditor's
classification (QUEENS TRUE / DIAGONAL ATTACK / LINE CLASH / COUNT WRONG / ANCHOR WRONG /
UNBUILT) is exercised on canned reads, including the signature splits: a diagonal attack
on a perfect line board, a line clash outranking the diagonal attack it causes, and an
anchor loss outranking a count error. Canned round 1: IVORY BOARD read back perfectly,
so the gated editor must demand a verbatim copy; round 2 re-audits QUEENS TRUE."""
import itertools
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

BOARDS = {
    "IVORY BOARD": (1, [1, 3, 5, 2, 4]),
    "WALNUT BOARD": (2, [2, 4, 1, 3, 5]),
    "SLATE BOARD": (4, [4, 1, 3, 5, 2]),
    "VELVET BOARD": (5, [5, 2, 4, 1, 3]),
}

def attacks(cols_pos):
    return sum(1 for i in range(len(cols_pos)) for j in range(i + 1, len(cols_pos))
               if abs(cols_pos[i][0] - cols_pos[j][0]) == abs(cols_pos[i][1] - cols_pos[j][1]))

ALL = []
for cols in itertools.permutations(range(1, 6)):
    pos = [(r + 1, cols[r]) for r in range(5)]
    if attacks(pos) == 0:
        ALL.append(list(cols))
assert len(ALL) == 10, ALL
for name, (anchor, sol) in BOARDS.items():
    assert sol in ALL and sol[0] == anchor, name
    alts = [s for s in ALL if s[0] == anchor and s != sol]
    assert len(alts) == 1, (name, alts)
print("queens law OK: 10 lawful placements enumerated; all four carded solutions lawful, each anchor admits exactly one alternative lawful placement")

def score(read, card_name, scene="COMPLETE"):
    anchor, sol = BOARDS[card_name]
    pos = [(r + 1, c + 1) for r in range(5) for c in range(5) if read[r][c] == "QUEEN"]
    queens = len(pos)
    rows = len({r for r, _ in pos})
    cols_n = len({c for _, c in pos})
    atk = attacks(pos)
    match = sum(1 for r in range(5) if read[r][sol[r] - 1] == "QUEEN")
    anch = "KEPT" if read[0][anchor - 1] == "QUEEN" else "WRONG"
    flat = [x for row in read for x in row]
    if scene != "COMPLETE" or "?" in flat:
        verdict = "UNBUILT"
    elif anch == "WRONG":
        verdict = "ANCHOR WRONG"
    elif queens != 5:
        verdict = "COUNT WRONG"
    elif rows < 5 or cols_n < 5:
        verdict = "LINE CLASH"
    elif atk > 0:
        verdict = "DIAGONAL ATTACK"
    else:
        verdict = "QUEENS TRUE"
    return queens, rows, cols_n, atk, match, anch, verdict

def grid(cols):
    return [["QUEEN" if cols[r] == c else "EMPTY" for c in range(1, 6)] for r in range(5)]

I = "IVORY BOARD"
sol = BOARDS[I][1]
assert score(grid(sol), I) == (5, 5, 5, 0, 5, "KEPT", "QUEENS TRUE")
# lawful but uncarded: the anchor's other solution shares only the anchor cell
alt = [s for s in ALL if s[0] == 1 and s != sol][0]
s = score(grid(alt), I); assert s == (5, 5, 5, 0, 1, "KEPT", "QUEENS TRUE"), s
# diagonal attack: a permutation (rows/cols all distinct, anchor kept) with a shared diagonal
da = grid([1, 5, 3, 2, 4])
s = score(da, I); assert s[1] == 5 and s[2] == 5 and s[3] > 0 and s[6] == "DIAGONAL ATTACK", s
# line clash outranks the diagonal attack it may cause: row 5 queen moved into row 4's column
lc = grid(sol); lc[4][3] = "EMPTY"; lc[4][1] = "QUEEN"
s = score(lc, I); assert s[2] == 4 and s[6] == "LINE CLASH", s
# count wrong: one queen removed, anchor kept
cw = grid(sol); cw[2][4] = "EMPTY"
s = score(cw, I); assert s[0] == 4 and s[6] == "COUNT WRONG", s
# anchor wrong outranks count: anchor removed and a sixth-row... anchor queen moved to row 1 column 2, four queens total elsewhere kept -> anchor wrong first
aw = grid(sol); aw[0][0] = "EMPTY"; aw[0][1] = "QUEEN"; aw[4][3] = "EMPTY"
s = score(aw, I); assert s[5] == "WRONG" and s[6] == "ANCHOR WRONG", s
# unbuilt
assert score(grid(sol), I, scene="INCOMPLETE")[6] == "UNBUILT"
ub = grid(sol); ub[0][0] = "?"
assert score(ub, I)[6] == "UNBUILT"
print("queens audit classification OK: true / lawful-uncarded (MATCH 1) / diagonal attack / line clash (outranks attack) / count / anchor (outranks count) / unbuilt all classified")

CARD_TXT = "\n".join([
    "BOARD: IVORY BOARD",
    "ANCHOR: one queen is dealt at row 1 column 1 before any placement begins - that cell holds a queen in every lawful placement of this board; a placement with no queen there has broken the anchor, whatever the other queens do",
    "ANCHOR STATE: ROW 1 COLUMN 1 QUEEN",
    "SOLUTION (one carded placement, row by row from the top; the auditor also derives validity from the read board alone, so a different lawful placement still passes):",
    "ROW 1: QUEEN EMPTY EMPTY EMPTY EMPTY",
    "ROW 2: EMPTY EMPTY QUEEN EMPTY EMPTY",
    "ROW 3: EMPTY EMPTY EMPTY EMPTY QUEEN",
    "ROW 4: EMPTY QUEEN EMPTY EMPTY EMPTY",
    "ROW 5: EMPTY EMPTY EMPTY QUEEN EMPTY",
    "DRESSING: a pale ivory frame with thin brass grid lines, alternating cream and soft sage squares, each queen one identical small gold crown token centred in its square",
])
PROMPT = ("One flat, straight-on, diagram-style 5 by 5 board with a pale ivory frame and thin brass grid lines, alternating "
          "cream and soft sage squares. One queen - a small gold crown token - already stands at row 1 column 1 and must "
          "stay there. Solve the five queens as you paint: exactly five identical gold crown tokens in total including "
          "that one, exactly one crown in each row and exactly one in each column, no two crowns on a shared diagonal, "
          "every crown centred in its square. No letters, words or numbers anywhere, no other chess pieces.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "ROW 1: QUEEN EMPTY EMPTY EMPTY EMPTY",
    "ROW 2: EMPTY EMPTY QUEEN EMPTY EMPTY",
    "ROW 3: EMPTY EMPTY EMPTY EMPTY QUEEN",
    "ROW 4: EMPTY QUEEN EMPTY EMPTY EMPTY",
    "ROW 5: EMPTY EMPTY EMPTY QUEEN EMPTY",
    "DETAIL: ivory board, five gold crowns, one per row",
])
CHECK = "\n".join([
    "QUEENS: 5 of 5",
    "ROWS: 5 of 5",
    "COLUMNS: 5 of 5",
    "ATTACKS: 0",
    "MATCH: 5 of 5",
    "ANCHOR: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: QUEENS TRUE",
    "DETAIL: five queens, one in every row and column, the anchor stands and no two share a diagonal.",
])
NOTES = ("Reproduce this board exactly, unchanged - same board, same grid, same crowns in the same cells, no added or "
         "removed marks and no other changes.")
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
        decision({"queens true": 0.7, "diagonal attack": 0.06,
                  "line clash": 0.06, "count wrong": 0.06,
                  "anchor wrong": 0.06, "diagram unreadable": 0.06}),
    ])
    wf = Workflow.load("aw-queens/graphs/queens-check.noodle-graph.json",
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
    assert "BOARD CARD" in cm0 and "IVORY BOARD" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "SOLUTION" not in pp and "ROW 3: EMPTY EMPTY EMPTY EMPTY QUEEN" not in pp, "painter prompt must carry anchor and law only, never the solution"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "BOARD CARD" not in rd and "IVORY BOARD" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "BOARD READ" in cm and "ROW 2: EMPTY EMPTY QUEEN EMPTY EMPTY" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "BOARD AUDIT" in ed and "QUEENS TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "queens-true audit must gate the editor to a verbatim copy"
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
        "queens true", "diagonal attack", "line clash",
        "count wrong", "anchor wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "queens true"
    assert "VERDICT: QUEENS TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: QUEENS TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (IVORY BOARD, anchor dealt, solution code-verified) -> brief (anchor + law only) -> placed board -> blind board read -> board audit (QUEENS TRUE, ATTACKS 0 derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (QUEENS TRUE), verdict kept as side output")
finally:
    mock.stop()
