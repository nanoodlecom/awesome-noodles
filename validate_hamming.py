#!/usr/bin/env python3
"""Offline mock-run validation for hamming-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four messages, each
codeword recomputed from its data bits (Hamming(7,4), even parity, parity bits at
positions 1, 2, 4) and matched against the carded codeword and TILE lines. The
auditor's classification (CODE TRUE / ONE FLIP AT <position> / SCRAMBLED / UNCODED)
and the read-alone syndrome are exercised on canned reads, including the signature
splits: a single flip at every one of the seven positions is located by the syndrome
alone, a double flip is SCRAMBLED even though its syndrome accuses an innocent tile,
and a different valid codeword (syndrome 0, wrong message) is SCRAMBLED, not TRUE.
Canned round 1: LANTERN read back perfectly, so the gated editor must demand a
verbatim copy; round 2 re-audits CODE TRUE."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/hamming-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

SETS = [(1, 3, 5, 7), (2, 3, 6, 7), (4, 5, 6, 7)]

def encode(data):
    cw = [0] * 8
    cw[3], cw[5], cw[6], cw[7] = data
    for p, s in ((1, SETS[0]), (2, SETS[1]), (4, SETS[2])):
        cw[p] = sum(cw[i] for i in s if i != p) % 2
    return "".join(str(cw[i]) for i in range(1, 8))

def syndrome(bits):
    b = [0] + [int(c) for c in bits]
    s = [sum(b[i] for i in st) % 2 for st in SETS]
    return s[0] + 2 * s[1] + 4 * s[2], s

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"MESSAGE: (.+)", block).group(1).strip()
    data = re.search(r"DATA: ([01 ]+) \(", block).group(1).split()
    cw = re.search(r"CODEWORD: ([01 ]+) \(", block).group(1).split()
    tiles = [(int(n), col, int(bit)) for n, col, bit in
             re.findall(r"TILE (\d): (BLACK|IVORY) \((\d)\)", block)]
    assert [t[0] for t in tiles] == [1, 2, 3, 4, 5, 6, 7], name
    cw_s = "".join(cw)
    assert encode([int(d) for d in data]) == cw_s, (name, cw_s)
    for n, col, bit in tiles:
        assert bit == int(cw_s[n - 1]) and (col == "BLACK") == (bit == 1), (name, n)
    syn, _ = syndrome(cw_s)
    assert syn == 0, (name, syn)
    CARDS[name] = cw_s
print("card menu OK: 4 messages verified in code -",
      ", ".join(f"{k} {v}" for k, v in CARDS.items()))

def audit(card_bits, read_bits, scene="COMPLETE", row=7):
    if scene != "COMPLETE" or row != 7 or "?" in read_bits or len(read_bits) != 7:
        return "UNCODED", None
    diff = [i + 1 for i in range(7) if read_bits[i] != card_bits[i]]
    syn, _ = syndrome(read_bits)
    if not diff and syn == 0:
        return "CODE TRUE", syn
    if len(diff) == 1 and syn == diff[0]:
        return f"ONE FLIP AT {diff[0]}", syn
    return "SCRAMBLED", syn

LAN = CARDS["LANTERN"]
v, s = audit(LAN, LAN)
assert (v, s) == ("CODE TRUE", 0), (v, s)
# a single flip at every position is located by the syndrome alone
for pos in range(1, 8):
    flipped = LAN[:pos - 1] + ("0" if LAN[pos - 1] == "1" else "1") + LAN[pos:]
    v, s = audit(LAN, flipped)
    assert (v, s) == (f"ONE FLIP AT {pos}", pos), (pos, v, s)
# a double flip is SCRAMBLED even though its syndrome accuses an innocent tile
dbl = list(LAN)
for pos in (3, 5):
    dbl[pos - 1] = "0" if dbl[pos - 1] == "1" else "1"
v, s = audit(LAN, "".join(dbl))
assert v == "SCRAMBLED" and s == 6, (v, s)  # syndrome 6 accuses tile 6, which is innocent
# a different valid codeword: syndrome 0, wrong message -> SCRAMBLED, never CODE TRUE
v, s = audit(LAN, CARDS["HARBOUR"])
assert (v, s) == ("SCRAMBLED", 0), (v, s)
# an unreadable row is UNCODED before any scoring
v, _ = audit(LAN, "0110?11")
assert v == "UNCODED", v
print("auditor classification OK: CODE TRUE needs card match AND syndrome 0; every single flip is located by its syndrome; double flips and foreign codewords are SCRAMBLED; ? is UNCODED")

CARD = "\n".join([
    "MESSAGE: LANTERN",
    "DATA: 1 0 1 1 (the four data bits, at positions 3, 5, 6, 7)",
    "CODEWORD: 0 1 1 0 0 1 1 (positions 1 to 7, left to right)",
    "TILE 1: IVORY (0) - parity bit P1, covering positions 1, 3, 5, 7",
    "TILE 2: BLACK (1) - parity bit P2, covering positions 2, 3, 6, 7",
    "TILE 3: BLACK (1) - data bit D1",
    "TILE 4: IVORY (0) - parity bit P3, covering positions 4, 5, 6, 7",
    "TILE 5: IVORY (0) - data bit D2",
    "TILE 6: BLACK (1) - data bit D3",
    "TILE 7: BLACK (1) - data bit D4",
    "KEEP: the row, every tile colour and every tile's position stay exactly as carded. BLACK tiles are 1 and IVORY tiles are 0; the three parity tiles make each parity set (positions 1,3,5,7 / 2,3,6,7 / 4,5,6,7) contain an even number of BLACK tiles, so the whole row is a valid Hamming(7,4) codeword.",
])
BRIEF = ("One flat, straight-on poster on a plain warm-grey backdrop: a single horizontal row of exactly seven large round flat discs, "
         "evenly spaced in a straight line and all the same size, flat colours, no shading, no texture. The discs' colours, counting from the left, are: "
         "position 1 ivory white, position 2 jet black, position 3 jet black, position 4 ivory white, position 5 ivory white, position 6 jet black, "
         "position 7 jet black. No letters, words, numbers or symbols, no eighth disc, no people or scenery.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "ROW: 7",
    "TILE 1: IVORY",
    "TILE 2: BLACK",
    "TILE 3: BLACK",
    "TILE 4: IVORY",
    "TILE 5: IVORY",
    "TILE 6: BLACK",
    "TILE 7: BLACK",
    "BITS: 0110011",
    "DETAIL: seven discs in a row, ivory black black ivory ivory black black",
])
CHECK = "\n".join([
    "MATCH: 7 of 7",
    "DIFF: NONE",
    "CHECKS: 0 0 0",
    "SYNDROME: 0",
    "DATA READ: 1011",
    "SCENE: COMPLETE",
    "VERDICT: CODE TRUE",
    "DETAIL: all seven tiles match the card and the read alone passes all three parity checks.",
])
NOTES = ("Reproduce this tile row exactly, unchanged - same seven discs in the same order, sizes and colours, "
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
        decision({"code true": 0.7, "one flip": 0.1, "scrambled": 0.1, "code unreadable": 0.1}),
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
    assert "CODE CARD" in cm0 and "LANTERN" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "position 7 jet black" in pp, "painter prompt must carry every tile colour in plain words"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "CODE CARD" not in rd and "LANTERN" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "TILE READ" in cm and "BITS: 0110011" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "TILE AUDIT" in ed and "CODE TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "code-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this tile row exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "code true", "one flip", "scrambled", "code unreadable"], q
    assert result.nodes["audit"].out["text"] == "code true"
    assert "VERDICT: CODE TRUE" in result.nodes["checker"].out["text"]
    assert "SYNDROME: 0" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (LANTERN 1011 -> 0110011, codeword re-verified in code) -> plain-words brief (all seven tile colours spelled out) -> painted row -> blind row read -> row audit (CODE TRUE, syndrome 0 derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (CODE TRUE), verdict kept as side output")
finally:
    mock.stop()
