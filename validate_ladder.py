#!/usr/bin/env python3
"""Offline mock-run validation for ladder-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each reference ladder checked end to end - endpoints match the card's START/END,
STEPS equals rungs-1, RUNGS equals the ladder length, every adjacent pair
differs in exactly one letter position, and every rung sits in an embedded
common-word set. The auditor's classification (LADDER TRUE / STEP JUMP /
STEP STALL / NONWORD / ENDPOINT WRONG / UNREADABLE, precedence UNREADABLE >
ENDPOINT WRONG > NONWORD > STEP JUMP > STEP STALL > LADDER TRUE) is exercised
on canned reads, including the no-answer-key proof: an ALTERNATIVE lawful
FROST ladder (through WORD, not the reference's CARD) also scores LADDER TRUE.
Canned round 1: FROST read back exactly as the reference, so the gated editor
must demand a verbatim copy; round 2 re-audits LADDER TRUE. The painter brief
is asserted blind to the answer on a whole-word basis: it carries the START
word, the END word, the rung count and the law, never any intermediate word
from any card and never a card name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/ladder-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

WORDS = {
    "COLD", "CORD", "CARD", "WARD", "WARM", "WORD",
    "HEAD", "HEAL", "TEAL", "TELL", "TALL", "TAIL",
    "LEAD", "LOAD", "GOAD", "GOLD",
    "WAVE", "WANE", "WAND", "SAND",
}

def diffs(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    start = re.search(r"START: ([A-Z]{4}) ", block).group(1)
    end = re.search(r"END: ([A-Z]{4}) ", block).group(1)
    steps = int(re.search(r"STEPS: (\d+)", block).group(1))
    rungs = int(re.search(r"RUNGS: (\d+)", block).group(1))
    ladder = re.search(r"LADDER: ([A-Z, ]+?) \(", block).group(1).split(", ")
    assert ladder[0] == start and ladder[-1] == end, (name, ladder, start, end)
    assert steps == len(ladder) - 1, (name, steps, ladder)
    assert rungs == len(ladder), (name, rungs, ladder)
    assert all(diffs(a, b) == 1 for a, b in zip(ladder, ladder[1:])), (name, ladder)
    assert all(w in WORDS for w in ladder), (name, ladder)
    CARDS[name] = ladder
assert [len(v) for v in CARDS.values()] == [5, 6, 4, 4], CARDS
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} {v[0]}->{v[-1]} in {len(v)-1} steps {v}" for k, v in CARDS.items()))

def audit(card, rungs_read, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in rungs_read or any(len(w) != 4 for w in rungs_read):
        return "UNREADABLE"
    if not rungs_read or rungs_read[0] != card[0] or rungs_read[-1] != card[-1]:
        return "ENDPOINT WRONG"
    if any(w not in WORDS for w in rungs_read):
        return "NONWORD"
    ds = [diffs(a, b) for a, b in zip(rungs_read, rungs_read[1:])]
    if any(d >= 2 for d in ds) or len(rungs_read) < len(card):
        return "STEP JUMP"
    if any(d == 0 for d in ds) or len(rungs_read) > len(card):
        return "STEP STALL"
    return "LADDER TRUE"

FROST = CARDS["FROST"]
assert audit(FROST, list(FROST)) == "LADDER TRUE"
# no answer key: an alternative lawful ladder for FROST also passes
ALT = ["COLD", "CORD", "WORD", "WARD", "WARM"]
assert all(diffs(a, b) == 1 for a, b in zip(ALT, ALT[1:])) and all(w in WORDS for w in ALT)
assert audit(FROST, ALT) == "LADDER TRUE", audit(FROST, ALT)
# a jump pair (CORD->WARM differs in 3 positions), all words, endpoints and count right
assert audit(FROST, ["COLD", "CORD", "WARM", "WARD", "WARM"]) == "STEP JUMP"
# identical adjacent rungs (extra rung duplicating TALL on MEADOW) -> STEP STALL
MEADOW = CARDS["MEADOW"]
assert audit(MEADOW, ["HEAD", "HEAL", "TEAL", "TELL", "TALL", "TALL", "TAIL"]) == "STEP STALL"
# a nonword rung with every step exactly one letter (LOLD between LOAD and GOLD) -> NONWORD
_nw = ["LEAD", "LOAD", "LOLD", "GOLD"]
assert [diffs(a, b) for a, b in zip(_nw, _nw[1:])] == [1, 1, 1]
assert audit(CARDS["LANTERN"], ["LEAD", "LOAD", "LOLD", "GOLD"]) == "NONWORD"
# the brief's example shape: CQRD is a nonword, and NONWORD outranks the jump it also makes
assert audit(FROST, ["COLD", "CQRD", "CARD", "WARD", "WARM"]) == "NONWORD"
# wrong end word -> ENDPOINT WRONG, outranking the stall the read also contains
assert audit(FROST, ["COLD", "CORD", "CARD", "WARD", "WARD"]) == "ENDPOINT WRONG"
# a ? rung -> UNREADABLE before any scoring
assert audit(FROST, ["COLD", "CORD", "?", "WARD", "WARM"]) == "UNREADABLE"
assert audit(FROST, list(FROST), scene="INCOMPLETE") == "UNREADABLE"
print("auditor classification OK: reference and alternative ladders both LADDER TRUE (no answer key); a 3-position pair is STEP JUMP; identical neighbours are STEP STALL; a one-step nonword (LOLD, and CQRD by precedence) is NONWORD; a wrong end word is ENDPOINT WRONG; ? is UNREADABLE")

CARD = "\n".join([
    "CARD: FROST",
    "START: COLD (the top rung)",
    "END: WARM (the bottom rung)",
    "STEPS: 4",
    "RUNGS: 5",
    "LADDER: COLD, CORD, CARD, WARD, WARM (the reference ladder, top to bottom - one lawful ladder from COLD to WARM, not the only one)",
    "KEEP: the poster starts on COLD, ends on WARM and carries exactly 5 rungs, every rung a real word and every step exactly one letter.",
])
BRIEF = ("One flat, straight-on, vertical ladder poster on a plain pale backdrop: one vertical column of large four-letter words, one word per rung, "
         "evenly spaced from top to bottom, each word in large bold dark capital letters with one thin horizontal rung line beneath it. "
         "The top rung carries the word COLD and the bottom rung carries the word WARM. The poster carries exactly 5 rungs, top and bottom included. "
         "The law: consecutive rungs differ in exactly one letter position - each rung is a real common English word of exactly four letters, and "
         "each rung differs from the rung directly above it in exactly one of its four letter positions, no rung repeated, no rung two or more "
         "letters away from its neighbour. Invent every intermediate rung yourself under that law and paint the ladder you invent. "
         "No words beyond the rung words, no extra rung, no people or scenery, no photograph or 3D shading.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "RUNGS: COLD, CORD, CARD, WARD, WARM",
    "DETAIL: five rungs, COLD at the top, WARM at the bottom",
])
CHECK = "\n".join([
    "START: KEPT",
    "END: KEPT",
    "RUNGS: 5 of 5",
    "STEPS: 1, 1, 1, 1",
    "JUMPS: NONE",
    "STALLS: NONE",
    "NONWORDS: NONE",
    "SCENE: COMPLETE",
    "VERDICT: LADDER TRUE",
    "DETAIL: every step changes exactly one letter and every rung is a common English word.",
])
NOTES = ("Reproduce this ladder poster exactly, unchanged - same words on the same rungs in the same order, top to bottom, "
         "no added or removed details and no other changes.")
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
        decision({"ladder true": 0.7, "step jump": 0.1, "step stall": 0.08,
                  "nonword": 0.05, "endpoint wrong": 0.04, "unreadable": 0.03}),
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
    assert "LADDER CARD" in cm0 and "FROST" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    for token in ("COLD", "WARM"):
        assert re.search(rf"\b{token}\b", pp), f"painter prompt must carry {token}"
    assert re.search(r"\b5\b|five", pp, re.I), "painter prompt must carry the rung count"
    assert "exactly one letter" in pp, "painter prompt must carry the one-letter law"
    intermediates = sorted({w for lad in CARDS.values() for w in lad[1:-1]})
    for w in intermediates:
        assert not re.search(rf"\b{w}\b", pp), f"painter prompt must NOT carry the intermediate word {w}"
    for name in CARDS:
        assert not re.search(rf"\b{name}\b", pp), f"painter prompt must NOT carry the card name {name}"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "LADDER CARD" not in rd and "FROST" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "LADDER READ" in cm or "RUNGS:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "LADDER TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "ladder-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this ladder poster exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "ladder true", "step jump", "step stall",
        "nonword", "endpoint wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "ladder true"
    assert "VERDICT: LADDER TRUE" in result.nodes["checker"].out["text"]
    assert "RUNGS: 5 of 5" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (FROST COLD->WARM in 4 steps, menu re-verified in code) -> blind brief (start + end + rung count + law only, every intermediate word withheld) -> painted poster -> blind rungs read -> ladder audit (LADDER TRUE, endpoints/count/steps/words scored, no answer key) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (LADDER TRUE), verdict kept as side output")
finally:
    mock.stop()
