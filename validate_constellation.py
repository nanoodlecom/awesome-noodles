#!/usr/bin/env python3
"""Offline mock-run validation for constellation-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four invented
constellations, each with six distinct grid cells, a chain that is a true
visiting order of the six magnitude ranks, five distinct edges, and a scramble
that is neither rank order nor chain order. The auditor's classification
(CHARTED TRUE / POSITION DRIFTED / LINES WRONG / UNCHARTED) is exercised on
canned reads, including the signature split: two stars standing in each other's
SIZE order (positions untouched, identities swapped) classify POSITION DRIFTED,
a reversed-direction segment still counts as its edge, and a chart-perfect
star field with a wrong line set is LINES WRONG. Canned round 1: ORISON read
back perfectly charted, so the gated editor must demand a verbatim copy;
round 2 re-audits CHARTED TRUE."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/constellation-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CONSTELLATION: (.+)", block).group(1).strip()
    stars = {int(r): c for r, c in re.findall(r"STAR (\d): ([A-F][1-5]) - magnitude rank \d", block)}
    assert sorted(stars) == [1, 2, 3, 4, 5, 6], name
    assert len(set(stars.values())) == 6, name
    chain = [int(x) for x in re.search(r"CHAIN: ([\d >-]+) \(", block).group(1).split(" -> ")]
    assert sorted(chain) == [1, 2, 3, 4, 5, 6], name
    edges = [tuple(p.split("-")) for p in re.search(r"EDGES: (.+?) \(", block).group(1).split(", ")]
    expect = [(stars[chain[i]], stars[chain[i + 1]]) for i in range(5)]
    assert edges == expect, (name, edges, expect)
    assert len({frozenset(e) for e in edges}) == 5, name
    scramble = [int(x) for x in re.findall(r"rank (\d) at [A-F][1-5]", re.search(r"SCRAMBLE: (.+?) \(", block).group(1))]
    assert sorted(scramble) == [1, 2, 3, 4, 5, 6] and scramble != [1, 2, 3, 4, 5, 6] and scramble != chain, name
    CARDS[name] = {"stars": stars, "chain": chain, "edges": edges}
print("card menu OK: 4 constellations verified in code -",
      ", ".join(f"{k} chain {' -> '.join(map(str, v['chain']))}" for k, v in CARDS.items()))

def audit(card, read, lines, scene="COMPLETE", count=6):
    """read: cells in size order (index 0 = largest = rank 1). Mirrors the checker prompt."""
    if scene != "COMPLETE" or count != 6 or len(read) != 6 or any("?" in c for c in read) or lines == "?":
        return "UNCHARTED", None
    cells = sum(1 for i in range(6) if read[i] == card["stars"][i + 1])
    if cells < 6:
        return "POSITION DRIFTED", cells
    card_edges = {frozenset(e) for e in card["edges"]}
    read_edges = [frozenset(p) for p in lines]
    matched = sum(1 for e in card_edges if e in read_edges)
    extra = sum(1 for e in read_edges if e not in card_edges)
    if matched < 5 or extra > 0:
        return "LINES WRONG", matched
    return "CHARTED TRUE", 5

O = CARDS["ORISON"]
srt = [O["stars"][r] for r in range(1, 7)]          # [C2, E1, F3, D4, B5, A3]
good_lines = [tuple(e) for e in O["edges"]]          # A3-C2, C2-F3, F3-E1, E1-D4, D4-B5
v, _ = audit(O, srt, good_lines); assert v == "CHARTED TRUE", v
# a segment traced in the reverse direction is still its edge
rev = [(b, a) if i == 0 else (a, b) for i, (a, b) in enumerate(good_lines)]
v, _ = audit(O, srt, rev); assert v == "CHARTED TRUE", v
# THE SIGNATURE: ranks 2 and 3 painted in each other's size order - no dot moved,
# but the size-ordered read attaches each cell to the wrong rank
r = srt[:]; r[1], r[2] = r[2], r[1]
v, n = audit(O, r, good_lines); assert v == "POSITION DRIFTED" and n == 4, (v, n)
# one star one cell off is POSITION DRIFTED
r = srt[:]; r[4] = "B4"
v, n = audit(O, r, good_lines); assert v == "POSITION DRIFTED" and n == 5, (v, n)
# stars perfect, one edge missing and one foreign line is LINES WRONG
bad = good_lines[:4] + [("A3", "B5")]
v, n = audit(O, srt, bad); assert v == "LINES WRONG" and n == 4, (v, n)
# an unreadable star is UNCHARTED before any scoring
r = srt[:]; r[0] = "?"
v, _ = audit(O, r, good_lines); assert v == "UNCHARTED", v
v, _ = audit(O, srt[:5], good_lines, count=5); assert v == "UNCHARTED", v
print("auditor classification OK: perfect chart CHARTED TRUE (reverse-traced edge still counts); "
      "the size-swap signature and a one-cell slip are POSITION DRIFTED; perfect stars with a wrong line set are LINES WRONG; ? / short count is UNCHARTED")

CARD = re.search(r"1\. ORISON\n(.+?)\n2\. UMBEL", DIRECTOR_SYS, re.S).group(1)
BRIEF = ("One straight-on deep-navy star-chart poster with a faint grid of six columns by five rows, the column letters "
         "A, B, C, D, E, F printed small across the top and the row numbers 1, 2, 3, 4, 5 printed small down the left "
         "side, exactly six glowing white stars and thin pale connecting lines, nothing else in the sky. The six stars, "
         "in the order they are handed to you, are: the rank 4 star in cell D4, the rank 1 star in cell C2, the rank 6 "
         "star in cell A3, the rank 3 star in cell F3, the rank 5 star in cell B5, and the rank 2 star in cell E1. Size "
         "law: the rank 1 star is by far the largest glowing dot, each rank after it is one clear, visible step smaller, "
         "and the rank 6 star is the smallest dot of the six - no two stars the same size, and no star carries a label, "
         "so size is its only name. The thin pale line visits the ranks in this order: 6, then 1, then 3, then 2, then "
         "4, then 5, making exactly five straight segments and no other lines. Each star stands in the centre of its "
         "cell, one star per cell. No seventh star, no background starfield, no moon, no clouds, no landscape, and no "
         "text beyond the grid's own column letters and row numbers.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "COUNT: 6",
    "STAR 1 (largest): C2",
    "STAR 2: E1",
    "STAR 3: F3",
    "STAR 4: D4",
    "STAR 5: B5",
    "STAR 6 (smallest): A3",
    "LINES: A3-C2, C2-F3, F3-E1, E1-D4, D4-B5",
    "DETAIL: six graded stars on a faint grid, joined in a zigzag chain",
])
CHECK = "\n".join([
    "CELLS: 6 of 6",
    "CONTROL: KEPT",
    "EDGES: 5 of 5",
    "EXTRA LINES: 0",
    "READ: C2, E1, F3, D4, B5, A3",
    "SCENE: COMPLETE",
    "VERDICT: CHARTED TRUE",
    "DETAIL: all six ranks in their carded cells at the carded size order and exactly the five carded segments drawn.",
])
NOTES = ("Reproduce this star chart exactly, unchanged - same six stars in the same cells at the same sizes, "
         "the same five lines, the same grid, no added or removed details and no other changes.")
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
        decision({"charted true": 0.7, "position drifted": 0.1, "lines wrong": 0.1, "chart unreadable": 0.1}),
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
    assert "CHART CARD" in cm0 and "ORISON" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "rank 4 star in cell D4" in pp and "rank 1 star is by far the largest" in pp, "painter prompt must carry the scrambled stars and the size law"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "CHART CARD" not in rd and "ORISON" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "STAR READ" in cm and "STAR 1 (largest): C2" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "CHART AUDIT" in ed and "CHARTED TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "charted-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this star chart exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "charted true", "position drifted", "lines wrong", "chart unreadable"], q
    assert result.nodes["audit"].out["text"] == "charted true"
    assert "VERDICT: CHARTED TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: CHARTED TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (ORISON cells/chain/edges re-verified in code) -> scramble + size-law brief (no drawn map) -> painted chart -> blind size-ordered read -> chart audit (CHARTED TRUE, cells by size rank + edge set) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (CHARTED TRUE), verdict kept as side output")
finally:
    mock.stop()
