#!/usr/bin/env python3
"""Verify the four turn cards and both outcomes of the first comparison offline.

Run python3 validate_twist.py with nanoodle-py checked out beside this repo,
or set NANOODLE_PY to the checkout. The card simulator and verdict checks
do not use models. The two mock runs exercise the real graph, including the
separate rating and second image when the first reading already matches.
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

GRAPH_PATH = str(HERE / "graphs/twist-check.noodle-graph.json")
GRAPH = json.loads(Path(GRAPH_PATH).read_text())
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
assert {link["from"]["node"] for link in GRAPH["links"] if link["to"]["node"] == "editor"} == {"j2"}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

FACES = {(0, 1, 0): "white", (0, -1, 0): "yellow", (0, 0, 1): "green",
         (0, 0, -1): "blue", (1, 0, 0): "red", (-1, 0, 0): "orange"}

def solved():
    s = {}
    for n, c in FACES.items():
        axes = [i for i in range(3) if n[i] == 0]
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                p = [0, 0, 0]
                p[axes[0]] = a
                p[axes[1]] = b
                for i in range(3):
                    if n[i] != 0:
                        p[i] = n[i]
                s[(tuple(p), n)] = c
    return s

def _rot(v, axis, sign):
    x, y, z = v
    if axis == 1:
        return ((-z if sign == -1 else z), y, (x if sign == -1 else -x))
    return (x, (z if sign == -1 else -z), (-y if sign == -1 else y))

def _move(state, mv):
    axis = 1 if mv[0] == "U" else 0
    sign = 1 if "'" in mv else -1
    out = {}
    for (p, n), c in state.items():
        if p[axis] == 1:
            out[(_rot(p, axis, sign), _rot(n, axis, sign))] = c
        else:
            out[(p, n)] = c
    return out

def apply_seq(state, seq):
    for mv in seq.split():
        state = _move(state, mv)
    return state

def grids(state):
    def cell(pos, norm):
        return state[(pos, norm)]
    return {
        "TOP": [[cell((c - 1, 1, r - 1), (0, 1, 0)) for c in range(3)] for r in range(3)],
        "FRONT": [[cell((c - 1, 1 - r, 1), (0, 0, 1)) for c in range(3)] for r in range(3)],
        "RIGHT": [[cell((1, 1 - r, 1 - c), (1, 0, 0)) for c in range(3)] for r in range(3)],
    }

S0 = solved()
assert apply_seq(S0, "R R R R") == S0 and apply_seq(S0, "U U U U") == S0
assert apply_seq(S0, " ".join(["R U R' U'"] * 6)) == S0
assert apply_seq(S0, "R U") != apply_seq(S0, "U R")
print("cube model OK: R^4 = U^4 = (R U R' U')^6 = identity, R U != U R")

def parse_map(text):
    out = {}
    for face in ("TOP", "FRONT", "RIGHT"):
        m = re.search(face + r": ([a-z? ]+/ [a-z? ]+/ [a-z? ]+)", text)
        rows = [r.strip().split() for r in m.group(1).split(" / ")]
        assert len(rows) == 3 and all(len(r) == 3 for r in rows), (face, rows)
        out[face] = rows
    return out

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    seq = re.search(r"SEQUENCE: (.+)", block).group(1).strip()
    end = parse_map(re.search(r"ENDMAP: (.+?) \(the three visible", block).group(1))
    rev = parse_map(re.search(r"REVERSED: (.+?) \(the three visible", block).group(1))
    assert end == grids(apply_seq(S0, seq)), (name, "endmap")
    assert rev == grids(apply_seq(S0, " ".join(reversed(seq.split())))), (name, "reversed")
    assert end != grids(S0) and rev != end, name
    assert end["TOP"][1][1] == "white" and end["FRONT"][1][1] == "green" and end["RIGHT"][1][1] == "red", name
    CARDS[name] = (seq, end, rev)
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} ({v[0]})" for k, v in CARDS.items()),
      "; every end map and reversed-order map re-simulated from its sequence")

def audit(end, rev, read, scene="COMPLETE"):
    if scene != "COMPLETE" or any(x == "?" for f in read.values() for row in f for x in row):
        return "UNREADABLE", None, None
    scores = {f: sum(1 for r in range(3) for c in range(3) if read[f][r][c] == end[f][r][c])
              for f in ("TOP", "FRONT", "RIGHT")}
    centres = sum([read["TOP"][1][1] == "white", read["FRONT"][1][1] == "green",
                   read["RIGHT"][1][1] == "red"])
    if centres < 3:
        return "SCHEME WRONG", scores, centres
    if read == rev:
        return "SEQUENCE REVERSED", scores, centres
    if sum(scores.values()) < 27:
        return "STICKERS DRIFTED", scores, centres
    return "TWIST TRUE", scores, centres

SEQ, END, REV = CARDS["SEXY"]
assert SEQ == "R U R' U'", SEQ
v, sc, ce = audit(END, REV, END)
assert (v, sum(sc.values()), ce) == ("TWIST TRUE", 27, 3), (v, sc, ce)
# the signature split: the right turns in the wrong order
v, *_ = audit(END, REV, REV)
assert v == "SEQUENCE REVERSED", v
# a moved centre convicts the scheme even if the rest were perfect
bad = {f: [row[:] for row in END[f]] for f in END}
bad["TOP"][1][1] = "red"
v, *_ = audit(END, REV, bad)
assert v == "SCHEME WRONG", v
# one drifted sticker
bad = {f: [row[:] for row in END[f]] for f in END}
bad["FRONT"][0][0] = "red"
v, sc, ce = audit(END, REV, bad)
assert v == "STICKERS DRIFTED" and sc["FRONT"] == 8 and sum(sc.values()) == 26, (v, sc)
# the solved cube is not the sequence's end state
v, *_ = audit(END, REV, grids(S0))
assert v == "STICKERS DRIFTED", v
# an unplaceable sticker is UNREADABLE before any scoring
bad = {f: [row[:] for row in END[f]] for f in END}
bad["RIGHT"][2][2] = "?"
v, *_ = audit(END, REV, bad)
assert v == "UNREADABLE", v
print("auditor classification OK: perfect cube TWIST TRUE; reversed-order cube SEQUENCE REVERSED; moved centre SCHEME WRONG; one drifted sticker STICKERS DRIFTED (26 of 27); solved cube STICKERS DRIFTED; ? UNREADABLE")

def map_lines(gr):
    return {f: " / ".join(" ".join(row) for row in gr[f]) for f in gr}

EL, RL = map_lines(END), map_lines(REV)
WORD = {"R": "the RIGHT face one quarter-turn clockwise (as seen looking straight at the right face)",
        "R'": "the RIGHT face one quarter-turn anticlockwise (as seen looking straight at the right face)",
        "U": "the UP face one quarter-turn clockwise (as seen looking down at the top face)",
        "U'": "the UP face one quarter-turn anticlockwise (as seen looking down at the top face)"}
MOVES = "; ".join(f"{j + 1}. turn {WORD[m]}" for j, m in enumerate(SEQ.split())) + "."
CARD = "\n".join([
    "CARD: SEXY",
    f"SEQUENCE: {SEQ}",
    f"MOVES: {MOVES}",
    f"ENDMAP: TOP: {EL['TOP']}; FRONT: {EL['FRONT']}; RIGHT: {EL['RIGHT']} (the three visible faces of the cube after the sequence is applied to a solved cube, simulated in code; TOP rows run from the back edge to the front edge, each row from the left edge to the right edge; FRONT rows run top to bottom, each row from the cube's left to its right; RIGHT rows run top to bottom, each row from the edge shared with the FRONT face to the back edge)",
    f"REVERSED: TOP: {RL['TOP']}; FRONT: {RL['FRONT']}; RIGHT: {RL['RIGHT']} (the three visible faces if the same turns are applied in reverse order - a different cube, because face turns do not commute)",
    "KEEP: the finished cube's three visible faces read exactly the ENDMAP, its three centres stay white on top, green in front and red on the right, and it does not read the REVERSED map.",
])
BRIEF = ("One standard 3 by 3 twist cube on a plain light wooden desk against a soft grey studio backdrop, seen from a three-quarter angle above so exactly three faces show - the top, the front and the right - "
         "each face a flat 3 by 3 grid of nine square stickers with thin dark gaps, flat matte colours. Start from the solved cube (UP white, FRONT green, RIGHT red, LEFT orange, BACK blue, DOWN yellow) and apply this sequence in order: "
         "R U R' U' - turn the RIGHT face one quarter-turn clockwise as seen looking straight at the right face; turn the UP face one quarter-turn clockwise as seen looking down from above; turn the RIGHT face one quarter-turn anticlockwise; turn the UP face one quarter-turn anticlockwise. "
         "Under the turn law a quarter turn rotates that face's own nine stickers in place and carries the four adjoining strips around as one rigid ring, each strip keeping its internal order: a U clockwise turn cycles the top rows FRONT to LEFT, LEFT to BACK, BACK to RIGHT, RIGHT to FRONT; "
         "an R clockwise turn cycles the UP right column to the BACK, the BACK strip to the DOWN, the DOWN right column to the FRONT and the FRONT right column to the UP; anticlockwise turns run the cycles backwards. Turns compose in order and do not commute. "
         "Work the sequence out turn by turn, tracking every sticker, and draw only the final state. The three centres stay white on top, green in front and red on the right. No second cube, no hands, no text, no logos.")
def read_of(gr):
    L = map_lines(gr)
    return "\n".join([
        "SCENE: COMPLETE",
        f"TOP: {L['TOP']}",
        f"FRONT: {L['FRONT']}",
        f"RIGHT: {L['RIGHT']}",
        "DETAIL: one cube, three faces, every sticker plainly coloured",
    ])
READ_BAD = {f: [row[:] for row in END[f]] for f in END}
READ_BAD["FRONT"][0][0] = "red"
READ1 = read_of(READ_BAD)
CHECK1 = "\n".join([
    "TOP: 9 of 9",
    "FRONT: 8 of 9",
    "RIGHT: 9 of 9",
    "CENTRES: 3 of 3",
    "REVERSED: NO",
    "SCENE: COMPLETE",
    "VERDICT: STICKERS DRIFTED",
    "DETAIL: every sticker matches the card's end map except the front face's top-left sticker, read red against green.",
])
NOTES = (f"Repaint the cube to the card exactly, face by face: TOP, rows from the back edge to the front edge: {EL['TOP']}; "
         f"FRONT, rows top to bottom: {EL['FRONT']}; RIGHT, rows top to bottom from the front-shared edge to the back edge: {EL['RIGHT']}. "
         "Keep the same single cube at the same angle in the same scene, and keep the three centres white on top, green in front and red on the right.")
READ2 = read_of(END)
CHECK2 = "\n".join([
    "TOP: 9 of 9",
    "FRONT: 9 of 9",
    "RIGHT: 9 of 9",
    "CENTRES: 3 of 3",
    "REVERSED: NO",
    "SCENE: COMPLETE",
    "VERDICT: TWIST TRUE",
    "DETAIL: all 27 visible stickers match the card's end map and the centres kept their colours.",
])
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

COPY = next(line for line in NODES["editor"]["fields"]["system"].splitlines()
            if line.startswith("Reproduce this cube exactly"))

for first_read, first_check, instructions, verdict in [
    (READ1, CHECK1, NOTES, "stickers drifted"),
    (READ2, CHECK2, COPY, "twist true"),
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
            decision({"twist true": 0.7 if verdict == "twist true" else 0.06,
                      "stickers drifted": 0.7 if verdict == "stickers drifted" else 0.06, "scheme wrong": 0.1,
                      "sequence reversed": 0.08, "unreadable": 0.06}),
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
        assert "TWIST CARD" in cm0 and "SEXY" in cm0, cm0[:600]
        pp = str(mock.requests_to("/v1/images/generations")[0].json)
        assert "R U R' U'" in pp and "do not commute" in pp, "painter prompt must carry the sequence and the law"
        assert EL["TOP"] not in pp and "ENDMAP" not in pp and "REVERSED:" not in pp, "painter prompt must NOT carry the card's end map"
        rd = str(chats[2].json)
        assert PNG[:40] in rd, "blind reader must carry the picture"
        assert "TWIST CARD" not in rd and EL["TOP"] not in rd, "reader must be blind to the card"
        cm = str(chats[3].json)
        assert "CUBE READ" in cm or "FRONT:" in cm, cm[:1500]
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
            "twist true", "stickers drifted", "scheme wrong",
            "sequence reversed", "unreadable"], q
        assert result.nodes["audit"].out["text"] == verdict
        assert first_check in result.nodes["checker"].out["text"]
        assert "VERDICT: TWIST TRUE" in result.nodes["checker2"].out["text"]
        print(f"Mock run passed. First verdict {verdict}. The edit and second check both ran.")
    finally:
        mock.stop()
