#!/usr/bin/env python3
"""Offline mock-run validation for domino-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four chains,
each SEQUENCE recomputed into its five TILES and matched against the card, each
chain a unique path (end symbols degree 1, interior symbols degree 2), and each
SCRAMBLE asserted to be the same five tiles as unordered pairs in an order that
is neither the solved order nor its reverse. The auditor's classification
(CHAIN TRUE / ENDS REVERSED / JOINT BROKEN / TILE WRONG / UNREADABLE) is
exercised on canned reads, including the signature split: the fully reversed
chain scores SET 5 of 5 and JOINTS 4 of 4 and is convicted by ENDS alone.
Canned round 1: HARBOUR read back perfectly, so the gated editor must demand a
verbatim copy; round 2 re-audits CHAIN TRUE. The painter brief is asserted
blind to the solution: it carries the scrambled tiles and the START symbol,
never the sequence, the solved tile order or the chain name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/domino-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CHAIN: (.+)", block).group(1).strip()
    seq = re.search(r"SEQUENCE: ([A-Z \-]+) \(", block).group(1).replace(" ", "").split("-")
    tiles_line = re.search(r"TILES: (.+) \(the five", block).group(1)
    card_tiles = [tuple(t.split(" ")[-1].split("-")) for t in tiles_line.split(", ")]
    scr_line = re.search(r"SCRAMBLE: (.+) \(the five", block).group(1)
    scramble = [tuple(t.split(" ")[-1].split("-")) for t in scr_line.split(", ")]
    start = re.search(r"START: ([A-Z]+) \(", block).group(1)
    end = re.search(r"END: ([A-Z]+) \(", block).group(1)
    assert len(seq) == 6 and len(set(seq)) == 6, name
    assert card_tiles == [(seq[i], seq[i + 1]) for i in range(5)], (name, card_tiles)
    assert start == seq[0] and end == seq[-1], name
    deg = {}
    for a, b in card_tiles:
        deg[a] = deg.get(a, 0) + 1
        deg[b] = deg.get(b, 0) + 1
    assert deg[seq[0]] == 1 and deg[seq[-1]] == 1, (name, deg)
    assert all(deg[s] == 2 for s in seq[1:-1]), (name, deg)
    assert sorted(tuple(sorted(x)) for x in scramble) == sorted(tuple(sorted(x)) for x in card_tiles), name
    assert scramble != card_tiles and scramble != card_tiles[::-1], name
    assert [tuple(reversed(x)) for x in scramble] != card_tiles, name
    CARDS[name] = (seq, card_tiles, scramble)
print("card menu OK: 4 chains verified in code -",
      ", ".join(f"{k} {'-'.join(v[0])}" for k, v in CARDS.items()))

def audit(seq, card_tiles, halves, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in halves or len(halves) != 10:
        return "UNREADABLE", None, None, None
    read_tiles = [(halves[i], halves[i + 1]) for i in range(0, 10, 2)]
    pool = [tuple(sorted(t)) for t in card_tiles]
    setn = 0
    for t in read_tiles:
        k = tuple(sorted(t))
        if k in pool:
            pool.remove(k)
            setn += 1
    joints = sum(1 for j in range(4) if halves[2 * j + 1] == halves[2 * j + 2])
    if halves[0] == seq[0] and halves[-1] == seq[-1]:
        ends = "KEPT"
    elif halves[0] == seq[-1] and halves[-1] == seq[0]:
        ends = "REVERSED"
    else:
        ends = "WRONG"
    if setn < 5:
        return "TILE WRONG", setn, joints, ends
    if joints < 4:
        return "JOINT BROKEN", setn, joints, ends
    if ends == "REVERSED":
        return "ENDS REVERSED", setn, joints, ends
    return "CHAIN TRUE", setn, joints, ends

SEQ, TILES, SCR = CARDS["HARBOUR"]
flat = [s for t in TILES for s in t]
v, s_, j_, e_ = audit(SEQ, TILES, flat)
assert (v, s_, j_, e_) == ("CHAIN TRUE", 5, 4, "KEPT"), (v, s_, j_, e_)
# the signature case: the reversed chain - perfect set, perfect joints, ends swapped
rev = flat[::-1]
v, s_, j_, e_ = audit(SEQ, TILES, rev)
assert (v, s_, j_, e_) == ("ENDS REVERSED", 5, 4, "REVERSED"), (v, s_, j_, e_)
# same five tiles, wrong laying: seams break, set stays perfect
wrong_order = [TILES[0], TILES[2], TILES[1], TILES[3], TILES[4]]
flat_w = [s for t in wrong_order for s in t]
v, s_, j_, e_ = audit(SEQ, TILES, flat_w)
assert v == "JOINT BROKEN" and s_ == 5 and j_ < 4, (v, s_, j_)
# one foreign tile: TILE WRONG outranks its broken seams
foreign = flat[:]
foreign[8], foreign[9] = "STAR", "SUN"
v, s_, j_, e_ = audit(SEQ, TILES, foreign)
assert v == "TILE WRONG" and s_ == 4, (v, s_, j_)
# an unreadable half is UNREADABLE before any scoring
v, _, _, _ = audit(SEQ, TILES, flat[:9] + ["?"])
assert v == "UNREADABLE", v
print("auditor classification OK: CHAIN TRUE needs set 5 + joints 4 + ends kept; the reversed chain is ENDS REVERSED at set 5 / joints 4; a re-laid set is JOINT BROKEN; one foreign tile is TILE WRONG; ? is UNREADABLE")

CARD = "\n".join([
    "CHAIN: HARBOUR",
    "SEQUENCE: STAR - MOON - FISH - KEY - LEAF - SUN (six symbols in chain order, left to right)",
    "TILES: tile 1 STAR-MOON, tile 2 MOON-FISH, tile 3 FISH-KEY, tile 4 KEY-LEAF, tile 5 LEAF-SUN (the five dominoes in chain order, each written left half first)",
    "START: STAR (the leftmost half of the finished row)",
    "END: SUN (the rightmost half of the finished row)",
    "SCRAMBLE: tile A KEY-FISH, tile B LEAF-SUN, tile C MOON-STAR, tile D KEY-LEAF, tile E MOON-FISH (the five tiles as handed over, in this order, some flipped end for end)",
    "KEEP: all five tiles, every symbol and the START and END stay exactly as carded. The finished row runs STAR, MOON, FISH, KEY, LEAF, SUN from the left: each tile's right half equals the next tile's left half, the row begins with STAR and ends with SUN.",
])
BRIEF = ("One flat, straight-on poster on a plain deep-navy backdrop: one horizontal row of exactly five large cream domino tiles, "
         "each tile a rectangle split across its middle by a thin divider line, each half bearing one large simple symbol icon and nothing else. "
         "The five tiles as handed over are: tile A KEY on its left half and FISH on its right half; tile B LEAF and SUN; tile C MOON and STAR; tile D KEY and LEAF; tile E MOON and FISH. "
         "Symbol pictures: STAR is a gold five-pointed star, MOON is a silver crescent moon, FISH is a teal fish, KEY is a brass key, LEAF is a green leaf, SUN is an orange sun disc with rays, BELL is a bronze bell, ACORN is a brown acorn. "
         "Arrange the five tiles in one row so neighbouring tiles touch with equal symbols: the right half of each tile must show the same symbol as the left half of the next tile; "
         "you may flip any tile end for end; use each of the five tiles exactly once; the finished row must begin with a STAR on the far-left half. "
         "Work the order and orientations out from that law and paint what you derive. No words, letters, numbers or extra symbols, no sixth tile, no people or scenery.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "HALVES: STAR, MOON, MOON, FISH, FISH, KEY, KEY, LEAF, LEAF, SUN",
    "DETAIL: five dominoes in one row, star to sun, every seam matching",
])
CHECK = "\n".join([
    "SET: 5 of 5",
    "SET DIFF: NONE",
    "JOINTS: 4 of 4",
    "JOINT DIFF: NONE",
    "ENDS: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: CHAIN TRUE",
    "DETAIL: the read tiles are the card's five, all four seams match and the row runs from STAR to SUN.",
])
NOTES = ("Reproduce this domino row exactly, unchanged - same five domino tiles in the same order and the same orientation "
         "with the same symbols on every half, no added or removed details and no other changes.")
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
        decision({"chain true": 0.7, "ends reversed": 0.1, "joint broken": 0.08,
                  "tile wrong": 0.07, "unreadable": 0.05}),
    ])
    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="sk-mock")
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
    assert "CHAIN CARD" in cm0 and "HARBOUR" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "tile A" in pp and "KEY" in pp and "STAR" in pp, "painter prompt must carry the scrambled tiles and the start symbol"
    assert "STAR-MOON, MOON-FISH" not in pp and "SEQUENCE" not in pp, "painter prompt must NOT carry the solved tile order"
    assert "HARBOUR" not in pp, "painter prompt must not name the chain"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "CHAIN CARD" not in rd and "HARBOUR" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "CHAIN READ" in cm or "HALVES:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "CHAIN TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "chain-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this domino row exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "chain true", "ends reversed", "joint broken", "tile wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "chain true"
    assert "VERDICT: CHAIN TRUE" in result.nodes["checker"].out["text"]
    assert "JOINTS: 4 of 4" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (HARBOUR STAR-MOON-FISH-KEY-LEAF-SUN, unique path re-verified in code) -> blind brief (scrambled tiles + law + START only, solution withheld) -> painted row -> blind halves read -> chain audit (CHAIN TRUE, set/joints/ends scored) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (CHAIN TRUE), verdict kept as side output")
finally:
    mock.stop()
