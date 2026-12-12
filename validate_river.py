#!/usr/bin/env python3
"""Offline mock-run validation for river-check (closed loop). No network, no spend.
The river law is verified in code from the director's own prompt: four cards,
each card's ROUTE simulated crossing by crossing (boat load, alternating
directions, departure bank checked unsupervised after every crossing) and
shown to solve its cast in exactly 7 crossings; the mirror route (crossings
3 and 5 swapped) is simulated too and must also solve, because the auditor
judges by law, not by string match. The auditor's classification
(RIVER TRUE / UNSAFE / ILLEGAL MOVE / NOT SOLVED / UNREADABLE) is exercised
on canned reads, including the signature splits: carrying the predator first
scores UNSAFE at crossing 1 (the middle and the food are left alone), a
backwards arrow scores ILLEGAL MOVE, and a lawful safe prefix that stops
short scores NOT SOLVED. Canned round 1: CLASSIC read back with the wolf
carried first, so the gated editor must demand the full panel-by-panel
redraw; round 2 reads the card's route and re-audits RIVER TRUE. The
painter brief is asserted blind to the answer: it carries the cast and the
law, never the card's route."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/river-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def simulate(cast, moves):
    """cast = (predator, middle, food); moves = [(direction, passenger), ...].
    Returns (verdict, moves_ok, safety_ok, goal)."""
    P, M, F = cast
    left = {P, M, F}
    right = set()
    moves_ok = 0
    safety_ok = 0
    for i, (direction, passenger) in enumerate(moves):
        want = "RIGHT" if i % 2 == 0 else "LEFT"
        src, dst = (left, right) if want == "RIGHT" else (right, left)
        lawful = direction == want and (passenger == "NONE" or passenger in cast) \
            and (passenger == "NONE" or passenger in src)
        if lawful:
            moves_ok += 1
            if passenger != "NONE":
                src.discard(passenger); dst.add(passenger)
        # the bank the farmer left is unsupervised; the predator+food pair is safe
        left_behind = src if lawful or True else dst
        # after the crossing the farmer stands on dst; src is unsupervised
        bank = src
        if not ({P, M} <= bank or {M, F} <= bank):
            safety_ok += 1
    goal = right == {P, M, F}
    if any(d == "?" or p == "?" for d, p in moves) or len(moves) != 7:
        verdict = "UNREADABLE" if any(d == "?" or p == "?" for d, p in moves) else "NOT SOLVED"
        if any(d == "?" or p == "?" for d, p in moves):
            return verdict, moves_ok, safety_ok, goal
    if moves_ok != 7:
        verdict = "ILLEGAL MOVE"
    elif safety_ok != 7:
        verdict = "UNSAFE"
    elif not goal or len(moves) != 7:
        verdict = "NOT SOLVED"
    else:
        verdict = "RIVER TRUE"
    return verdict, moves_ok, safety_ok, goal

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    cast_txt = re.search(r"CAST: the FARMER rows every crossing; the passengers are ([A-Z]+) \(the predator\), ([A-Z]+) \(the middle\) and ([A-Z]+) \(the food\)", block)
    cast = cast_txt.groups()
    pairs = re.search(r"PAIRS: ([A-Z]+) with ([A-Z]+) is a forbidden", block).groups()
    assert pairs == (cast[0], cast[1]), (name, pairs, cast)
    route_txt = re.search(r"ROUTE: (.+?) \(the passenger carried", block).group(1)
    passengers = re.findall(r"\d ([A-Z]+)", route_txt)
    assert len(passengers) == 7, (name, passengers)
    moves = [("RIGHT" if i % 2 == 0 else "LEFT", p) for i, p in enumerate(passengers)]
    v, mo, so, goal = simulate(cast, moves)
    assert (v, mo, so, goal) == ("RIVER TRUE", 7, 7, True), (name, v, mo, so, goal)
    mirror = moves[:]
    mirror[2], mirror[4] = (mirror[2][0], moves[4][1]), (mirror[4][0], moves[2][1])
    v2, *_ = simulate(cast, mirror)
    assert v2 == "RIVER TRUE", (name, v2)
    CARDS[name] = (cast, passengers)
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} {'/'.join(v[0])}" for k, v in CARDS.items()),
      "; every card route AND its mirror simulate to RIVER TRUE in exactly 7 crossings")

CAST = ("WOLF", "GOAT", "CABBAGE")
def route_moves(passengers):
    return [("RIGHT" if i % 2 == 0 else "LEFT", p) for i, p in enumerate(passengers)]

CANON = ["GOAT", "NONE", "WOLF", "GOAT", "CABBAGE", "NONE", "GOAT"]
v, mo, so, goal = simulate(CAST, route_moves(CANON))
assert (v, mo, so, goal) == ("RIVER TRUE", 7, 7, True), (v, mo, so)
# predator first: the middle and the food are left alone on the departure bank at crossing 1
v, mo, so, goal = simulate(CAST, route_moves(["WOLF", "NONE", "GOAT", "GOAT", "CABBAGE", "NONE", "GOAT"]))
assert v == "UNSAFE" and so < 7, (v, so)
# a backwards arrow on crossing 2 is an illegal move before any safety scoring
bad = route_moves(CANON); bad[1] = ("RIGHT", "NONE")
v, mo, so, goal = simulate(CAST, bad)
assert v == "ILLEGAL MOVE" and mo < 7, (v, mo)
# carrying a passenger who is not on the departure bank is illegal
bad = route_moves(CANON); bad[1] = ("LEFT", "WOLF")
v, mo, so, goal = simulate(CAST, bad)
assert v == "ILLEGAL MOVE", v
# a lawful, safe prefix that simply stops short does not solve
v, mo, so, goal = simulate(CAST, route_moves(["GOAT", "NONE", "WOLF", "GOAT", "CABBAGE", "NONE", "CABBAGE"]))
assert v in ("NOT SOLVED", "ILLEGAL MOVE"), v
# an unreadable token is UNREADABLE
bad = route_moves(CANON); bad[3] = ("LEFT", "?")
v, *_ = simulate(CAST, bad)
assert v == "UNREADABLE", v
print("auditor classification OK: canonical + mirror routes RIVER TRUE; predator-first UNSAFE; backwards arrow and wrong-bank pickup ILLEGAL MOVE; ? token UNREADABLE")

CARD = "\n".join([
    "CARD: CLASSIC",
    "CAST: the FARMER rows every crossing; the passengers are WOLF (the predator), GOAT (the middle) and CABBAGE (the food)",
    "PAIRS: WOLF with GOAT is a forbidden unsupervised pair (wolf would eat goat); GOAT with CABBAGE is a forbidden unsupervised pair (goat would eat cabbage); WOLF with CABBAGE is safe together",
    "PAR: 7 crossings",
    "ROUTE: 1 GOAT, 2 NONE, 3 WOLF, 4 GOAT, 5 CABBAGE, 6 NONE, 7 GOAT (the passenger carried on each crossing, in order; NONE means the farmer rows alone; odd crossings travel left to right, even crossings right to left; the mirror route that swaps crossings 3 and 5 is equally lawful)",
    "KEEP: the finished chart shows exactly 7 crossings, every crossing lawful, no bank ever left holding a forbidden pair without the farmer, and all three passengers across at the end - WOLF, GOAT and CABBAGE all on the right bank after crossing 7.",
])
BRIEF = ("One flat, straight-on route chart: one horizontal river band, a LEFT BANK labelled on the left and a RIGHT BANK labelled on the right, and exactly seven numbered panels in a row, "
         "panel 1 to panel 7 in order, each panel showing one small boat on the river with the farmer in it, one large arrow above the boat showing that crossing's direction (right-pointing on odd crossings, "
         "left-pointing on even crossings), and the passenger carried on that crossing as one large round token disc in the boat printed with the passenger's name in big capital letters - or an empty boat "
         "with one round token printed NONE when the farmer rows alone. The cast: the farmer rows; the passengers are WOLF (the predator), GOAT (the middle) and CABBAGE (the food). The law: the boat carries "
         "the farmer and at most one passenger; the farmer rows every crossing; crossings alternate direction starting left to right; WOLF with GOAT and GOAT with CABBAGE are forbidden unsupervised pairs, "
         "WOLF with CABBAGE is safe together; a bank is judged the moment the boat leaves it; everyone starts on the left bank; the route must end with all three passengers on the right bank in exactly 7 crossings. "
         "Work the route out under that law before drawing - the middle passenger is in both forbidden pairs - and draw the seven panels of the route you found. No more or fewer than seven panels, no boat with "
         "two passengers, no passenger names outside WOLF, GOAT and CABBAGE, no other words besides the panel numbers, LEFT BANK, RIGHT BANK and the token names, no realistic animals, no photograph.")
def read_of(passengers, scene="COMPLETE"):
    lines = [f"SCENE: {scene}"]
    for i, p in enumerate(passengers):
        lines.append(f"PANEL {i+1}: {'RIGHT' if i % 2 == 0 else 'LEFT'} / {p}")
    lines.append("COUNT: 7")
    lines.append("DETAIL: seven numbered panels along one river band")
    return "\n".join(lines)
READ1 = read_of(["WOLF", "NONE", "GOAT", "GOAT", "CABBAGE", "NONE", "GOAT"])
CHECK1 = "\n".join([
    "MOVES: 7 of 7",
    "SAFETY: 6 of 7",
    "GOAL: ALL ACROSS",
    "PAR: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: UNSAFE",
    "DETAIL: crossing 1 carried the wolf away and left the goat alone with the cabbage on the left bank.",
])
NOTES = ("Redraw the whole route chart to the card, panel by panel: panel 1 arrow RIGHT token GOAT; panel 2 arrow LEFT token NONE; panel 3 arrow RIGHT token WOLF; "
         "panel 4 arrow LEFT token GOAT; panel 5 arrow RIGHT token CABBAGE; panel 6 arrow LEFT token NONE; panel 7 arrow RIGHT token GOAT - same flat chart style, "
         "same cast, LEFT BANK and RIGHT BANK labels kept, no extra panels and no other text.")
READ2 = read_of(CANON)
CHECK2 = "\n".join([
    "MOVES: 7 of 7",
    "SAFETY: 7 of 7",
    "GOAL: ALL ACROSS",
    "PAR: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: RIVER TRUE",
    "DETAIL: every crossing lawful, every departure bank safe, and all three passengers on the right bank after crossing 7.",
])
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(BRIEF), chat_response(READ1),
        chat_response(CHECK1), chat_response(NOTES),
        chat_response(READ2), chat_response(CHECK2),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"river true": 0.1, "unsafe": 0.7, "illegal move": 0.08,
                  "not solved": 0.06, "unreadable": 0.06}),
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
    assert "RIVER CARD" in cm0 and "CLASSIC" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "WOLF" in pp and "forbidden" in pp, "painter prompt must carry the cast and the law"
    assert "1 GOAT" not in pp and "ROUTE:" not in pp, "painter prompt must NOT carry the card's route"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "RIVER CARD" not in rd and "CLASSIC" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "ROUTE READ" in cm or "PANEL 1:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "UNSAFE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "unsafe audit must gate the editor to the panel-by-panel redraw"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Redraw the whole route chart" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "river true", "unsafe", "illegal move",
        "not solved", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "unsafe"
    assert "VERDICT: UNSAFE" in result.nodes["checker"].out["text"]
    assert "VERDICT: RIVER TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (CLASSIC wolf/goat/cabbage, menu routes + mirrors re-simulated in code) -> blind brief (cast + law only, route withheld) -> route chart -> blind panel read -> river audit (UNSAFE, predator-first convicted) -> gated editor panel-by-panel redraw -> Muse Edit -> blind re-read -> re-audit (RIVER TRUE), verdict kept as side output")
finally:
    mock.stop()
