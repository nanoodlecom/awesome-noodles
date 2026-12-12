#!/usr/bin/env python3
"""Check each fold card and two full runs of the fold-check workflow offline.

Run python3 validate_fold.py with the nanoodle-py checkout next to this repo
or give its location in NANOODLE_PY. Simulate each paper cell using the dots
and directions in the actual prompt. Mock model replies test the wiring.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SDK = Path(os.environ.get("NANOODLE_PY", HERE.parent / "nanoodle-py")).expanduser()
sys.path[:0] = [str(SDK), str(SDK / "src")]

from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

GRAPH_PATH = str(HERE / "graphs/fold-check.noodle-graph.json")
GRAPH = json.loads(Path(GRAPH_PATH).read_text())
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
assert {link["from"]["node"] for link in GRAPH["links"] if link["to"]["node"] == "editor"} == {"j2"}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def _init():
    return {(r, c): [(r, c, 1)] for r in range(4) for c in range(4)}

def _fold(stacks, axis, side, over):
    rows = sorted({r for r, c in stacks})
    cols = sorted({c for r, c in stacks})
    r0, r1, c0, c1 = rows[0], rows[-1], cols[0], cols[-1]
    out, moving = {}, {}
    for (r, c), st in stacks.items():
        if axis == "v":
            mv = (c <= (c0 + c1) // 2) if side == "left" else (c > (c0 + c1) // 2)
            nr, nc = r, (c0 + c1 - c if mv else c)
        else:
            mv = (r <= (r0 + r1) // 2) if side == "top" else (r > (r0 + r1) // 2)
            nr, nc = (r0 + r1 - r if mv else r), c
        if mv:
            moving[(nr, nc)] = [(a, b, -u) for (a, b, u) in reversed(st)]
        else:
            out[(nr, nc)] = list(st)
    for pos, st in moving.items():
        if pos in out:
            out[pos] = out[pos] + st if over else st + out[pos]
        else:
            out[pos] = st
    return out

def _run(dots, folds):
    st = _init()
    for axis, side, over in folds:
        st = _fold(st, axis, side, over)
    rows = sorted({r for r, c in st})
    cols = sorted({c for r, c in st})
    grid = []
    for r in rows:
        row = []
        for c in cols:
            a, b, u = st[(r, c)][-1]
            row.append(("front", dots.get((a, b))) if u == 1 else ("back", None))
        grid.append(row)
    return grid

def _flat(g):
    return [x for row in g for x in row]

def _mirrored(folds):
    m = {"left": "right", "right": "left", "top": "bottom", "bottom": "top"}
    return [(a, m[s], o) for a, s, o in folds]

def _wrongway(folds):
    a, s, o = folds[1]
    return [folds[0], (a, s, not o)]

FOLDS = {
    "FIRST EDITION": [("v", "left", False), ("h", "bottom", True)],
    "WEST WING": [("v", "right", False), ("h", "bottom", True)],
    "NORTH LIGHT": [("v", "left", False), ("h", "bottom", False)],
    "LAST POST": [("v", "right", False), ("h", "bottom", False)],
}
BACKMAP = [[("back", None), ("back", None)], [("back", None), ("back", None)]]

def parse_map(text):
    rows = []
    for part in text.split(" / "):
        cells = []
        for tok in part.split(", "):
            side, dot = tok.strip().split("-")
            cells.append((side, None if dot == "none" else dot))
        rows.append(cells)
    assert len(rows) == 2 and all(len(r) == 2 for r in rows), rows
    return rows

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    dots = {}
    for m in re.finditer(r"row (\d) from the top, column (\d) from the left: a ([a-z]+) dot",
                         re.search(r"DOTS: (.+?) \(six dots", block).group(1)):
        dots[(int(m.group(1)) - 1, int(m.group(2)) - 1)] = m.group(3)
    assert len(dots) == 6, (name, dots)
    fin = parse_map(re.search(r"FINALMAP: (.+?) \(the finished packet", block).group(1))
    mir = parse_map(re.search(r"MIRRORMAP: (.+?) \(the packet if both folds", block).group(1))
    wrg = parse_map(re.search(r"WRONGWAYMAP: (.+?) \(the packet if", block).group(1))
    wv = re.search(r"WRONGWAYVERDICT: (.+)", block).group(1).strip()
    # A map can still match a hardcoded fold even after the prompt changes.
    line = re.search(r"^FOLDS: (.+)$", block, re.MULTILINE).group(1)
    turns = re.findall(r"\d\. (tuck|fold) the (LEFT|RIGHT|TOP|BOTTOM) half .*? (UNDER|OVER) "
                       r"the (right|left|top|bottom) half along the (vertical|horizontal) midline", line)
    folds = []
    for action, side, placement, target, axis in turns:
        assert action == ("tuck" if placement == "UNDER" else "fold")
        assert target == {"LEFT": "right", "RIGHT": "left", "BOTTOM": "top", "TOP": "bottom"}[side]
        folds.append((axis[0], side.lower(), placement == "OVER"))
    assert folds == FOLDS[name], (name, line)
    assert parse_map(re.search(r"BACKMAP: (.+?) \(", block).group(1)) == BACKMAP
    assert fin == _run(dots, folds), (name, "finalmap")
    assert mir == _run(dots, _mirrored(folds)), (name, "mirrormap")
    assert wrg == _run(dots, _wrongway(folds)), (name, "wrongwaymap")
    assert len({str(fin), str(mir), str(wrg), str(BACKMAP)}) == 4, name
    flat = _flat(fin)
    assert len([d for _, d in flat if d]) >= 2 and len(flat) == 4, name
    swapped = _run(dots, list(reversed(folds)))
    if folds[1][2]:
        assert swapped == BACKMAP, (name, "swap must land back-up")
        assert wv == "FOLDED UNDER", (name, wv)
    else:
        assert swapped == fin, (name, "tucks must commute")
        assert wv == "FOLDED OVER", (name, wv)
    CARDS[name] = (dots, folds, fin, mir, wrg, wv)
print("card menu OK: 4 cards verified in code -",
      ", ".join(CARDS), "; every final, mirror and wrong-way map re-simulated from its parsed dots; order facts proved")

def audit(fin, mir, wrg, wv, read, scene="COMPLETE"):
    flat_r = _flat(read)
    if scene != "COMPLETE" or any(x == "?" for x in flat_r):
        return "UNREADABLE", None
    cells = sum(1 for a, b in zip(_flat(fin), flat_r) if a == b)
    if cells == 4:
        return "FOLD TRUE", cells
    if all(x == ("back", None) for x in flat_r):
        return "BACK UP", cells
    if read == mir:
        return "MIRRORED", cells
    if read == wrg:
        return wv, cells
    return "DOTS DRIFTED", cells

assert set(CARDS) == set(FOLDS)
for name, (_, _, fin, mir, wrg, wv) in CARDS.items():
    assert audit(fin, mir, wrg, wv, fin) == ("FOLD TRUE", 4)
    assert audit(fin, mir, wrg, wv, mir)[0] == "MIRRORED"
    assert audit(fin, mir, wrg, wv, wrg)[0] == wv

DOTS, FOLDS1, FIN, MIR, WRG, WV = CARDS["FIRST EDITION"]
# Recount the original first drawing, including the impossible black dot on grey.
seen = [row[:] for row in BACKMAP]
seen[1][1] = ("back", "black")
assert audit(FIN, MIR, WRG, WV, seen) == ("DOTS DRIFTED", 0)
v, cells = audit(FIN, MIR, WRG, WV, FIN)
assert (v, cells) == ("FOLD TRUE", 4), (v, cells)
v, _ = audit(FIN, MIR, WRG, WV, BACKMAP)
assert v == "BACK UP", v
v, _ = audit(FIN, MIR, WRG, WV, MIR)
assert v == "MIRRORED", v
v, _ = audit(FIN, MIR, WRG, WV, WRG)
assert v == "FOLDED UNDER", v
bad = [row[:] for row in FIN]
bad[1][0] = ("front", "blue")
v, cells = audit(FIN, MIR, WRG, WV, bad)
assert v == "DOTS DRIFTED" and cells == 3, (v, cells)
bad = [row[:] for row in FIN]
bad[0][0] = "?"
v, _ = audit(FIN, MIR, WRG, WV, bad)
assert v == "UNREADABLE", v
print("auditor classification OK: perfect packet FOLD TRUE; all-back BACK UP; mirror packet MIRRORED; wrong-way packet FOLDED UNDER; one drifted dot DOTS DRIFTED (3 of 4); ? UNREADABLE")

def map_lines(gr):
    return " / ".join(", ".join(s + "-" + (d if d else "none") for s, d in row) for row in gr)

FIN_S, MIR_S, WRG_S = map_lines(FIN), map_lines(MIR), map_lines(WRG)
CARD = "\n".join([
    "CARD: FIRST EDITION",
    "DOTS: row 1 from the top, column 1 from the left: a gold dot; row 1 from the top, column 4 from the left: a red dot; row 2 from the top, column 2 from the left: a blue dot; row 3 from the top, column 1 from the left: a purple dot; row 3 from the top, column 2 from the left: a green dot; row 4 from the top, column 4 from the left: a black dot (six dots printed on the front of the flat 4 by 4 sheet, rows counted from the top, columns from the left; every other cell of the front is blank).",
    "FOLDS: 1. tuck the LEFT half of the sheet UNDER the right half along the vertical midline, sliding it behind the right half so the left half ends up underneath; then 2. fold the BOTTOM half of the folded sheet OVER the top half along the horizontal midline, so the bottom half lands on top of the top half.",
    f"FINALMAP: {FIN_S} (the finished packet seen from directly above, as two rows of two cells, the top row first and each row from the packet's left to its right; each cell names the side of the sheet facing up there - front or back - and the dot visible on it, or none; computed in code by a layer-stack simulator)",
    f"BACKMAP: {map_lines(BACKMAP)} (the packet if it ends up back-up - every cell showing the blank grey back; on this card that is also what making the two folds in the wrong order or the wrong way produces when the simulator says so)",
    f"MIRRORMAP: {MIR_S} (the packet if both folds are made toward the mirror-image sides - a different packet)",
    f"WRONGWAYMAP: {WRG_S} (the packet if the second fold tucked under instead of folded over - a different packet again)",
    "WRONGWAYVERDICT: FOLDED UNDER",
    "KEEP: the finished packet reads exactly the FINALMAP, its two folds were made in the card's order and each its carded way, and it does not read the BACKMAP, the MIRRORMAP or the WRONGWAYMAP.",
])
BRIEF = ("One finished folded paper packet on a plain light wooden desk against a soft grey studio backdrop, seen from directly above and filling the frame: a flat square divided by thin dark fold lines into a 2 by 2 grid of four equal cells, "
         "each cell plainly either the white printed front of the sheet or its plain warm grey back, with a coloured dot only where one survives. The starting sheet is a square ruled 4 by 4 with a white printed front and a plain warm grey back; its six dots are: row 1 from the top, column 1 from the left: gold; "
         "row 1, column 4: red; row 2, column 2: blue; row 3, column 1: purple; row 3, column 2: green; row 4, column 4: black; every other front cell is blank. Apply two folds in order: first tuck the LEFT half of the sheet UNDER the right half along the vertical midline, sliding it behind so it ends up underneath; "
         "then fold the BOTTOM half of the folded sheet OVER the top half along the horizontal midline so it lands on top. Under the fold law a fold moves one half onto the other half's footprint, over it or under it; the moving half is mirrored, every layer in it turns over so a side that faced up faces down, and its stack of layers reverses its order; "
         "layers already stacked move together; the paper is opaque, so a dot shows only where the topmost layer has its printed front facing up and that cell of the sheet carries the dot; after two folds the packet is 2 by 2 and four layers thick, and only the top layer of each cell can be seen, so most dots end up buried. "
         "Work the two folds out layer by layer, tracking every cell, and draw only the finished packet. No second sheet, no hands, no text, no origami figure.")
def read_of(gr):
    rows = [" / ".join(", ".join(s + "-" + (d if d else "none") for s, d in row) for row in gr)]
    top, bottom = rows[0].split(" / ")
    return "\n".join([
        "SCENE: COMPLETE",
        f"TOP: {top}",
        f"BOTTOM: {bottom}",
        "DETAIL: one flat packet, four cells, sides plainly told",
    ])
READ_BAD = [row[:] for row in FIN]
READ_BAD[1][0] = ("front", "blue")
READ1 = read_of(READ_BAD)
CHECK1 = "\n".join([
    "CELLS: 3 of 4",
    "SIDES: 4 of 4",
    "BACK: NOT",
    "MIRRORED: NO",
    "WRONGWAY: NO",
    "SCENE: COMPLETE",
    "VERDICT: DOTS DRIFTED",
    "DETAIL: three cells match the card's final map; the bottom-left cell shows a blue dot where the map leaves a green one.",
])
NOTES = (f"Repaint the packet to the card exactly, cell by cell: top row from the packet's left to its right: {FIN_S.split(' / ')[0]}; "
         f"bottom row from the packet's left to its right: {FIN_S.split(' / ')[1]}. "
         "Keep the same single flat packet seen from directly above in the same scene, show no dot on any back cell and add no buried dot.")
READ2 = read_of(FIN)
CHECK2 = "\n".join([
    "CELLS: 4 of 4",
    "SIDES: 4 of 4",
    "BACK: NOT",
    "MIRRORED: NO",
    "WRONGWAY: NO",
    "SCENE: COMPLETE",
    "VERDICT: FOLD TRUE",
    "DETAIL: all four cells match the card's final map, sides and dots.",
])
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

COPY = next(line for line in NODES["editor"]["fields"]["system"].splitlines()
            if line.startswith("Reproduce this packet exactly"))

for first_read, first_check, instructions, verdict in [
    (READ1, CHECK1, NOTES, "dots drifted"),
    (READ2, CHECK2, COPY, "fold true"),
]:
    mock = MockNanoGPT().start()
    try:
        mock.script("POST", "/api/v1/chat/completions", [
            chat_response(CARD), chat_response(BRIEF), chat_response(first_read),
            chat_response(first_check), chat_response(instructions),
            chat_response(READ2), chat_response(CHECK2),
        ])
        mock.script("POST", "/v1/images/generations", [
            image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
        def decision(probs):
            return {"status": 200, "json": {"answers": {"answer": {
                "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
        mock.script("POST", "/api/v1/decisions", [
            decision({"fold true": 0.7 if verdict == "fold true" else 0.05,
                      "dots drifted": 0.7 if verdict == "dots drifted" else 0.05, "back up": 0.05,
                      "mirrored": 0.05, "folded under": 0.05, "folded over": 0.05,
                      "unreadable": 0.05}),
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
        assert "FOLD CARD" in cm0 and "FIRST EDITION" in cm0, cm0[:600]
        pp = str(mock.requests_to("/v1/images/generations")[0].json)
        assert "tuck the LEFT half" in pp and "opaque" in pp, "painter prompt must carry the folds and the law"
        assert FIN_S not in pp and "FINALMAP" not in pp and "MIRRORMAP" not in pp, "painter prompt must NOT carry any of the card's maps"
        rd = str(chats[2].json)
        assert PNG[:40] in rd, "blind reader must carry the picture"
        assert "FOLD CARD" not in rd and FIN_S not in rd, "reader must be blind to the card"
        ed = str(chats[4].json)
        assert first_check in chats[4].json["messages"][-1]["content"], ed[:1200]
        assert result.nodes["editor"].out["text"] == instructions, "first comparison must reach the editor"
        gens = mock.requests_to("/v1/images/generations")
        assert len(gens) == 2, len(gens)
        assert gens[0].json["model"] == "meta/muse-image/text-to-image"
        assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
        ep = str(gens[1].json)
        assert instructions in ep and PNG[:40] in ep, "edit must carry the instructions and the first picture"
        dec = mock.requests_to("/api/v1/decisions")
        assert len(dec) == 1
        q = dec[0].json["questions"]["answer"]
        assert q["type"] == "choice" and list(q["criteria"]) == [
            "fold true", "dots drifted", "back up", "mirrored",
            "folded under", "folded over", "unreadable"], q
        assert result.nodes["audit"].out["text"] == verdict
        assert first_check in result.nodes["checker"].out["text"]
        assert "VERDICT: FOLD TRUE" in result.nodes["checker2"].out["text"]
        print(f"Mock run passed. First verdict {verdict}. The edit and second check both ran.")
    finally:
        mock.stop()
