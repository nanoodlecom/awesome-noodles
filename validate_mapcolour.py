#!/usr/bin/env python3
"""Offline mock-run validation for map-colouring-check (closed loop). No network, no spend.
The colouring law is verified in code: for every menu map, the carded solution paints
each of the six regions one solid colour, all nine shared-edge border pairs differ,
region A (the anchor) is RED, and only the four palette colours are used. The auditor's
classification (COLOURING TRUE / CLASH / REGION SPLIT / ANCHOR WRONG / UNBUILT) is
exercised on canned reads, including the signature splits: a split region outranking
the clash it causes, an anchor repaint that also clashes (ANCHOR WRONG outranks CLASH),
and a lawful-but-uncarded colouring passing on REGIONS+BORDERS alone. Canned round 1:
COAST MAP read back perfectly, so the gated editor must demand a verbatim copy;
round 2 re-audits COLOURING TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

BASE = [["A","A","B","B"],["A","C","C","B"],["D","C","E","E"],["D","D","E","F"]]
SOL  = [["RED","RED","GREEN","GREEN"],["RED","BLUE","BLUE","GREEN"],
        ["YELLOW","BLUE","RED","RED"],["YELLOW","YELLOW","RED","GREEN"]]
def rot(g):
    return [[g[3-c][r] for c in range(4)] for r in range(4)]
MENU = {}
p, s = BASE, SOL
for name in ["COAST MAP", "MARKET MAP", "GARDEN MAP", "CLIFF MAP"]:
    MENU[name] = (p, s); p, s = rot(p), rot(s)

def regions(part):
    out = {}
    for r in range(4):
        for c in range(4):
            out.setdefault(part[r][c], []).append((r, c))
    return out

def borders(part):
    pairs = set()
    for r in range(4):
        for c in range(4):
            for dr, dc in ((1,0),(0,1)):
                rr, cc = r+dr, c+dc
                if rr < 4 and cc < 4 and part[rr][cc] != part[r][c]:
                    pairs.add(tuple(sorted((part[r][c], part[rr][cc]))))
    return sorted(pairs)

PALETTE = {"RED", "BLUE", "GREEN", "YELLOW"}
for name, (part, sol) in MENU.items():
    reg, bor = regions(part), borders(part)
    assert len(reg) == 6 and len(bor) == 9, name
    col = {}
    for r in range(4):
        for c in range(4):
            assert col.setdefault(part[r][c], sol[r][c]) == sol[r][c], name
    assert col["A"] == "RED" and set(col.values()) == PALETTE, name
    assert all(col[a] != col[b] for a, b in bor), name
print("colouring law OK: all four maps - six solid regions, nine differing borders, anchor RED, four colours")

def score(read, card_name, scene="COMPLETE"):
    part, sol = MENU[card_name]
    reg, bor = regions(part), borders(part)
    col, split = {}, 0
    for letter, cells in reg.items():
        vals = {read[r][c] for r, c in cells}
        if len(vals) == 1 and vals <= PALETTE:
            col[letter] = next(iter(vals))
        else:
            split += 1
    regions_ok = 6 - split
    borders_ok = sum(1 for a, b in bor if a in col and b in col and col[a] != col[b])
    colours = len({read[r][c] for r in range(4) for c in range(4)} & PALETTE)
    grid = sum(1 for r in range(4) for c in range(4) if read[r][c] == sol[r][c])
    anchor = "KEPT" if col.get("A") == "RED" else "WRONG"
    flat = [x for row in read for x in row]
    if scene != "COMPLETE" or "?" in flat:
        verdict = "UNBUILT"
    elif anchor == "WRONG":
        verdict = "ANCHOR WRONG"
    elif regions_ok < 6:
        verdict = "REGION SPLIT"
    elif borders_ok < 9:
        verdict = "CLASH"
    else:
        verdict = "COLOURING TRUE"
    return regions_ok, borders_ok, colours, grid, anchor, verdict

def copy_grid(name):
    return [row[:] for row in MENU[name][1]]

C = "COAST MAP"
assert score(copy_grid(C), C) == (6, 9, 4, 16, "KEPT", "COLOURING TRUE")
# lawful but uncarded: swap B GREEN->BLUE is unlawful (C is BLUE, B-C border); use a different lawful assignment:
alt = copy_grid(C)
# recolour E RED->YELLOW? E borders B,C,D,F: D is YELLOW -> clash. Recolour F GREEN->BLUE (F borders D,E only): lawful, uncarded
alt[3][3] = "BLUE"
s = score(alt, C); assert s[5] == "COLOURING TRUE" and s[3] == 15, s
# clash: F GREEN->RED clashes with E (RED) across the E-F border
cl = copy_grid(C); cl[3][3] = "RED"
s = score(cl, C); assert s[1] == 8 and s[5] == "CLASH", s
# region split outranks the clash it causes: one C cell -> GREEN (splits C, and that cell now matches B)
sp = copy_grid(C); sp[1][1] = "GREEN"
s = score(sp, C); assert s[0] == 5 and s[5] == "REGION SPLIT", s
# anchor wrong outranks clash: A all GREEN (uniform) also clashes with B (GREEN)
aw = copy_grid(C)
for r, c in regions(MENU[C][0])["A"]:
    aw[r][c] = "GREEN"
s = score(aw, C); assert s[4] == "WRONG" and s[5] == "ANCHOR WRONG", s
# unbuilt: incomplete scene, and a ? cell
assert score(copy_grid(C), C, scene="INCOMPLETE")[5] == "UNBUILT"
ub = copy_grid(C); ub[0][0] = "?"
assert score(ub, C)[5] == "UNBUILT"
print("map audit classification OK: true / lawful-uncarded / clash / split (outranks clash) / anchor (outranks clash) / unbuilt all classified")

CARD_TXT = "\n".join([
    "MAP: COAST MAP",
    "REGIONS (the partition of the sixteen cells into six regions; rows numbered 1 to 4 from the top, columns 1 to 4 from the left):",
    "REGION A: row 1 column 1, row 1 column 2, row 2 column 1",
    "REGION B: row 1 column 3, row 1 column 4, row 2 column 4",
    "REGION C: row 2 column 2, row 2 column 3, row 3 column 2",
    "REGION D: row 3 column 1, row 4 column 1, row 4 column 2",
    "REGION E: row 3 column 3, row 3 column 4, row 4 column 3",
    "REGION F: row 4 column 4",
    "BORDERS (the nine region pairs that share an edge; diagonal touches do not count): A-B, A-C, A-D, B-C, B-E, C-D, C-E, D-E, E-F",
    "ANCHOR: REGION A is dealt RED before any colouring begins - every cell of region A is RED in every lawful colouring of this map; a colouring that paints region A any other colour, or splits it, has broken the anchor, whatever the borders do",
    "ANCHOR STATE: REGION A RED",
    "SOLUTION (one carded colouring, row by row from the top; the auditor also derives validity from the read grid alone, so a different lawful colouring still passes):",
    "ROW 1: RED RED GREEN GREEN",
    "ROW 2: RED BLUE BLUE GREEN",
    "ROW 3: YELLOW BLUE RED RED",
    "ROW 4: YELLOW YELLOW RED GREEN",
    "DRESSING: a harbour-blue frame with thick white grid lines, each cell a bold flat colour block with rounded corners",
])
PROMPT = ("One flat, straight-on, diagram-style 4 by 4 map on a harbour-blue frame with thick white grid lines, each cell a "
          "bold flat colour block with rounded corners. The sixteen cells form six connected regions: one region covers "
          "row 1 column 1, row 1 column 2 and row 2 column 1; one covers row 1 column 3, row 1 column 4 and row 2 column 4; "
          "one covers row 2 column 2, row 2 column 3 and row 3 column 2; one covers row 3 column 1, row 4 column 1 and "
          "row 4 column 2; one covers row 3 column 3, row 3 column 4 and row 4 column 3; one covers only row 4 column 4. "
          "The first region named is dealt red - all three of its cells are red. Colour the map lawfully as you paint it: "
          "every region one solid colour; two regions sharing an edge never share a colour (corner touches may match); "
          "only red, blue, green and yellow may be used for the six regions, so colours must repeat across regions that "
          "share no edge; no cell left white. No letters, words or numbers anywhere, no fifth row or column.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "ROW 1: RED RED GREEN GREEN",
    "ROW 2: RED BLUE BLUE GREEN",
    "ROW 3: YELLOW BLUE RED RED",
    "ROW 4: YELLOW YELLOW RED GREEN",
    "DETAIL: harbour-blue frame, sixteen bold cells in six solid regions",
])
CHECK = "\n".join([
    "REGIONS: 6 of 6",
    "BORDERS: 9 of 9",
    "COLOURS: 4 used",
    "GRID: 16 of 16",
    "ANCHOR: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: COLOURING TRUE",
    "DETAIL: every region is one solid colour, all nine edge-neighbours differ and the anchor region stands red.",
])
NOTES = ("Reproduce this map exactly, unchanged - same map, same grid, same cells in the same colours, no added or "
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
        decision({"colouring true": 0.7, "clash": 0.08,
                  "region split": 0.08, "anchor wrong": 0.08,
                  "diagram unreadable": 0.06}),
    ])
    wf = Workflow.load("aw-mapcolour/graphs/map-colouring-check.noodle-graph.json",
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
    assert "MAP CARD" in cm0 and "COAST MAP" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "SOLUTION" not in pp and "ROW 1: RED RED GREEN" not in pp, "painter prompt must carry partition and law only, never the solution"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "MAP CARD" not in rd and "COAST MAP" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "MAP READ" in cm and "ROW 2: RED BLUE BLUE GREEN" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "MAP AUDIT" in ed and "COLOURING TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "colouring-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this map exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "colouring true", "clash", "region split",
        "anchor wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "colouring true"
    assert "VERDICT: COLOURING TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: COLOURING TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (COAST MAP, partition dealt, solution code-verified) -> brief (partition + law only) -> coloured map -> blind map read -> map audit (COLOURING TRUE, BORDERS 9 of 9 derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (COLOURING TRUE), verdict kept as side output")
finally:
    mock.stop()
