#!/usr/bin/env python3
"""Offline mock-run validation for dna-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four specimens,
each carded BOTTOM recomputed as the reverse complement of its TOP and matched
against the card (and against its PAIRS line); the parallel complement is asserted
to differ from the reverse complement on every card, so the signature NOT REVERSED
case is reachable and distinguishable. The auditor's classification (HELIX TRUE /
NOT REVERSED / PAIR BROKEN / TOP WRONG / STAR MISPLACED / UNREADABLE) and the
read-alone derivation are exercised on canned reads, including the precedence
splits: a bottom perfectly derived from a misdrawn top is TOP WRONG, a parallel
complement is NOT REVERSED even though every rung pairs, and perfect letters with
a misplaced star are STAR MISPLACED, never HELIX TRUE. Canned round 1: FERN read
back perfectly, so the gated editor must demand a verbatim copy; round 2 re-audits
HELIX TRUE. The painter brief is asserted blind to the bottom: it carries the top
letters and the law, never the bottom sequence or the specimen name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/dna-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

COMP = str.maketrans("ATGC", "TACG")
def revcomp(s): return s.translate(COMP)[::-1]
def parcomp(s): return s.translate(COMP)

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"SPECIMEN: (.+)", block).group(1).strip()
    top = re.search(r"TOP: ([ATGC ]+) \(", block).group(1).replace(" ", "")
    bot = re.search(r"BOTTOM: ([ATGC ]+) \(", block).group(1).replace(" ", "")
    assert len(top) == 8 and len(bot) == 8, name
    assert revcomp(top) == bot, (name, top, bot)
    assert parcomp(top) != bot, (name, "parallel complement must differ from reverse complement")
    for i in range(8):
        assert f"position {i+1} {top[i]}-{bot[i]}" in block, (name, i + 1)
    CARDS[name] = (top, bot)
print("card menu OK: 4 specimens verified in code -",
      ", ".join(f"{k} {v[0]}->{v[1]}" for k, v in CARDS.items()))

def audit(card_top, card_bot, read_top, read_bot, star_top="LEFT", star_bot="RIGHT", scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in read_top or "?" in read_bot or len(read_top) != 8 or len(read_bot) != 8:
        return "UNREADABLE", None, None
    derived = revcomp(read_top)
    pairs = sum(1 for i in range(8) if read_bot[i] == derived[i])
    stars = "KEPT" if (star_top == "LEFT" and star_bot == "RIGHT") else "WRONG"
    if read_top != card_top:
        return "TOP WRONG", pairs, derived
    if pairs < 8 and read_bot == parcomp(read_top):
        return "NOT REVERSED", pairs, derived
    if pairs < 8:
        return "PAIR BROKEN", pairs, derived
    if stars == "WRONG":
        return "STAR MISPLACED", pairs, derived
    return "HELIX TRUE", pairs, derived

TOP, BOT = CARDS["FERN"]
v, p, d = audit(TOP, BOT, TOP, BOT)
assert (v, p, d) == ("HELIX TRUE", 8, BOT), (v, p, d)
# parallel complement: every rung pairs at the same position, never reversed
v, p, d = audit(TOP, BOT, TOP, parcomp(TOP))
assert v == "NOT REVERSED" and p == 4, (v, p)
# a single broken pair
broken = "A" + BOT[1:]
v, p, d = audit(TOP, BOT, TOP, broken)
assert (v, p) == ("PAIR BROKEN", 7), (v, p)
# reversal without complement: the top itself, bottom row
v, p, d = audit(TOP, BOT, TOP, TOP[::-1])
assert v == "PAIR BROKEN", (v, p)
# a bottom perfectly derived from a misdrawn top is TOP WRONG, pairs still 8
wrong_top = TOP[:7] + "A"
v, p, d = audit(TOP, BOT, wrong_top, revcomp(wrong_top))
assert (v, p) == ("TOP WRONG", 8), (v, p)
# perfect letters, star at the wrong end
v, p, d = audit(TOP, BOT, TOP, BOT, star_bot="LEFT")
assert (v, p) == ("STAR MISPLACED", 8), (v, p)
# an unreadable tile is UNREADABLE before any scoring
v, _, _ = audit(TOP, BOT, TOP, "CATGGCA?")
assert v == "UNREADABLE", v
print("auditor classification OK: HELIX TRUE needs card top + derived bottom + opposite stars; parallel complement is NOT REVERSED (pairs 4 of 8 on FERN); one broken pair is PAIR BROKEN; a derived bottom under a misdrawn top is TOP WRONG; a moved star is STAR MISPLACED; ? is UNREADABLE")

CARD = "\n".join([
    "SPECIMEN: FERN",
    "TOP: A T G C C A T G (positions 1 to 8, left to right; the gold star sits just beyond position 1, the left end)",
    "BOTTOM: C A T G G C A T (positions 1 to 8, left to right; the gold star sits just beyond position 8, the right end)",
    "PAIRS: position 1 A-C, position 2 T-A, position 3 G-T, position 4 C-G, position 5 C-G, position 6 A-C, position 7 T-A, position 8 G-T (each bottom letter pairs with the top letter directly above it)",
    "KEEP: both rows, every letter and both gold stars stay exactly as carded. The bottom row is the REVERSE COMPLEMENT of the top: read the top right to left and swap every letter (A swaps with T, G swaps with C) - ATGCCATG reversed and complemented gives CATGGCAT. The stars sit at opposite ends (top star at the left end, bottom star at the right end) because the two strands run antiparallel.",
])
BRIEF = ("One flat, straight-on poster on a plain deep-teal backdrop: two horizontal rows of exactly eight large square pale tiles each, "
         "the rows parallel and aligned tile over tile, every tile bearing one large bold black capital letter, flat colours, no shading. "
         "The TOP row's letters, counting from the left, are: position 1 A, position 2 T, position 3 G, position 4 C, position 5 C, position 6 A, position 7 T, position 8 G. "
         "The BOTTOM row, read left to right, is the top row read right to left with every letter swapped for its pair - A swaps with T, G swaps with C - "
         "work the bottom letters out from that law and paint what you derive. One small gold star bead sits just beyond the LEFT end of the top row, "
         "and one just beyond the RIGHT end of the bottom row. No other letters, words, numbers or symbols, no seventeenth tile, no people or scenery.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "TOP: ATGCCATG",
    "BOTTOM: CATGGCAT",
    "STAR TOP: LEFT",
    "STAR BOTTOM: RIGHT",
    "DETAIL: two rows of eight letter tiles, top ATGCCATG, bottom CATGGCAT, stars at opposite ends",
])
CHECK = "\n".join([
    "TOP MATCH: 8 of 8",
    "TOP DIFF: NONE",
    "DERIVED: CATGGCAT",
    "PAIRS: 8 of 8",
    "PAIR DIFF: NONE",
    "STARS: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: HELIX TRUE",
    "DETAIL: the top matches the card and the bottom equals the reverse complement derived from the read top, stars opposite.",
])
NOTES = ("Reproduce this double strand exactly, unchanged - same two rows of eight letter tiles in the same order "
         "with the same letters, same gold stars in the same places, no added or removed details and no other changes.")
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
        decision({"helix true": 0.7, "not reversed": 0.1, "pair broken": 0.05,
                  "top wrong": 0.05, "star misplaced": 0.05, "unreadable": 0.05}),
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
    assert "STRAND CARD" in cm0 and "FERN" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "position 8 G" in pp, "painter prompt must carry every top letter in plain words"
    assert "CATGGCAT" not in pp and "CATG GCAT" not in pp, "painter prompt must NOT carry the bottom sequence - the painter derives it"
    assert "FERN" not in pp, "painter prompt must not name the specimen"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "STRAND CARD" not in rd and "FERN" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "STRAND READ" in cm or "BOTTOM: CATGGCAT" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "HELIX TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "helix-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this double strand exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "helix true", "not reversed", "pair broken", "top wrong", "star misplaced", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "helix true"
    assert "VERDICT: HELIX TRUE" in result.nodes["checker"].out["text"]
    assert "DERIVED: CATGGCAT" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (FERN ATGCCATG -> CATGGCAT, reverse complement re-verified in code) -> blind brief (top letters + law only, bottom withheld) -> painted strands -> blind strand read -> strand audit (HELIX TRUE, bottom re-derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (HELIX TRUE), verdict kept as side output")
finally:
    mock.stop()
