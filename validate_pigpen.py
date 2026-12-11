#!/usr/bin/env python3
"""Offline mock-run validation for pigpen-check (closed loop). No network, no spend.
The pigpen key is verified in code from the director's own prompt: four cards,
each card's glyph sequence decoded back through the position tables into its
word. The auditor's classification (CIPHER TRUE / DOT BROKEN / GLYPH WRONG /
NOT A GLYPH / UNREADABLE) is exercised on canned reads, including the signature
splits: FROST read with O's dot dropped scores DOT BROKEN (the lines still
spell FROST), a mirrored corner (A read with C's lines) scores GLYPH WRONG,
and a T+B fragment (no such cell) scores NOT A GLYPH. Canned round 1: MAGIC
read back perfectly, so the gated editor must demand a verbatim copy; round 2
re-audits CIPHER TRUE. The painter brief is asserted blind to the answer: it
carries the word and the key, never the card's glyph sequence."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/pigpen-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

SIDES = [
    ("R", "B"), ("L", "R", "B"), ("L", "B"),
    ("T", "R", "B"), ("T", "L", "R", "B"), ("T", "L", "B"),
    ("T", "R"), ("T", "L", "R"), ("T", "L"),
]
ORDER = ("T", "L", "R", "B")
def sides_token(pos, dot):
    s = "+".join(x for x in ORDER if x in SIDES[pos])
    return s + ("+DOT" if dot else "")
WEDGES = ["WEDGE-TOP", "WEDGE-RIGHT", "WEDGE-BOTTOM", "WEDGE-LEFT"]
ENCODE, DECODE = {}, {}
for i, ch in enumerate("ABCDEFGHI"):
    ENCODE[ch] = sides_token(i, False)
for i, ch in enumerate("JKLMNOPQR"):
    ENCODE[ch] = sides_token(i, True)
for i, ch in enumerate("STUV"):
    ENCODE[ch] = WEDGES[i]
for i, ch in enumerate("WXYZ"):
    ENCODE[ch] = WEDGES[i] + "+DOT"
for ch, tok in ENCODE.items():
    DECODE[tok] = ch
assert len(DECODE) == 26

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    word = re.search(r"WORD: ([A-Z]+) \(", block).group(1)
    glyphs = re.search(r"GLYPHS: (.+?) \(", block).group(1).split(", ")
    assert word == name and len(glyphs) == 5, name
    assert "".join(DECODE[t] for t in glyphs) == word, (name, glyphs)
    assert glyphs == [ENCODE[c] for c in word], name
    CARDS[name] = glyphs
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} {' '.join(v)}" for k, v in CARDS.items()))

def audit(word, tokens, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in tokens or not tokens:
        return "UNREADABLE", None, None, None
    invalid = [t for t in tokens if t not in DECODE]
    if invalid:
        return "NOT A GLYPH", None, None, invalid
    card = [ENCODE[c] for c in word]
    glyphs = sum(1 for a, b in zip(tokens, card) if a == b)
    dots_ok = all(("+DOT" in a) == ("+DOT" in b) for a, b in zip(tokens, card))
    shapes_ok = all(a.replace("+DOT", "") == b.replace("+DOT", "") for a, b in zip(tokens, card))
    if not shapes_ok:
        return "GLYPH WRONG", glyphs, dots_ok, []
    if not dots_ok:
        return "DOT BROKEN", glyphs, dots_ok, []
    return "CIPHER TRUE", glyphs, dots_ok, []

v, g, d, inv = audit("MAGIC", CARDS["MAGIC"])
assert (v, g) == ("CIPHER TRUE", 5), (v, g)
# FROST with O's dot dropped: the lines still spell FROST, only the dot broke
toks = list(CARDS["FROST"]); toks[2] = toks[2].replace("+DOT", "")
v, g, d, inv = audit("FROST", toks)
assert v == "DOT BROKEN" and g == 4 and d is False, (v, g, d)
# a mirrored corner: A read with C's lines (L+B) decodes MCGIC
toks = list(CARDS["MAGIC"]); toks[1] = "L+B"
v, g, d, inv = audit("MAGIC", toks)
assert v == "GLYPH WRONG", v
# a wedge one step round: QUEST's S read as WEDGE-BOTTOM (U)
toks = list(CARDS["QUEST"]); toks[3] = "WEDGE-BOTTOM"
v, g, d, inv = audit("QUEST", toks)
assert v == "GLYPH WRONG", v
# T+B is no cell in any grid: NOT A GLYPH outranks spelling
toks = list(CARDS["MAGIC"]); toks[1] = "T+B"
v, g, d, inv = audit("MAGIC", toks)
assert v == "NOT A GLYPH" and inv == ["T+B"], (v, inv)
# an unreadable fragment is UNREADABLE before any scoring
v, *_ = audit("MAGIC", ["T+R+B+DOT", "?", "T+R", "T+L", "L+B"])
assert v == "UNREADABLE", v
print("auditor classification OK: perfect row CIPHER TRUE; dropped dot DOT BROKEN at kept spelling; mirrored corner and rotated wedge GLYPH WRONG; T+B NOT A GLYPH; ? UNREADABLE")

CARD = "\n".join([
    "CARD: MAGIC",
    "WORD: MAGIC (5 letters)",
    "GLYPHS: T+R+B+DOT, R+B, T+R, T+L, L+B (5 glyphs, left to right - the word written in the pigpen key, each glyph named by the lines it carries: T, L, R and B for a square-grid fragment's top, left, right and bottom lines, WEDGE-TOP, WEDGE-RIGHT, WEDGE-BOTTOM and WEDGE-LEFT for a diagonal-cross wedge, +DOT when the glyph carries a dot)",
    "LETTERS: M = T+R+B+DOT; A = R+B; G = T+R; I = T+L; C = L+B (each letter of the word with its glyph, in order)",
    "KEEP: the finished row spells MAGIC glyph by glyph as T+R+B+DOT, R+B, T+R, T+L, L+B, every glyph carrying exactly its carded lines and its carded dot or no dot, and no letters or complete grids anywhere.",
])
BRIEF = ("One flat, straight-on plaque on a plain warm-charcoal backdrop: one horizontal row of exactly five large pigpen glyphs in thick cream lines, evenly spaced, "
         "and nothing else. The row must spell the word MAGIC, letter by letter M-A-G-I-C. Encode it with the pigpen key: a tic-tac-toe square grid holds A B C across its top row, "
         "D E F across its middle, G H I across its bottom, and a letter's glyph is exactly the grid lines around its cell (corner cells two lines, edge cells three, the centre cell four); "
         "the same grid in the same positions holds J to R, every glyph with one dot inside; a diagonal cross holds S in its top wedge, T in its right wedge, U in its bottom wedge and V in its left wedge, "
         "the glyph being the two diagonal lines of its wedge; the same cross holds W at the top, X at the right, Y at the bottom and Z at the left, every glyph with one dot. "
         "Look each letter up in that key and draw its glyph. Mirror flips are different letters. No printed letters, words or numbers, no complete grid or cross, no people or scenery.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "GLYPHS: T+R+B+DOT, R+B, T+R, T+L, L+B",
    "COUNT: 5",
    "DETAIL: five cream line fragments in one row, the first carrying a dot",
])
CHECK = "\n".join([
    "DECODED: MAGIC",
    "SPELLING: KEPT",
    "GLYPHS: 5 of 5",
    "DOTS: KEPT",
    "INVALID: NONE",
    "SCENE: COMPLETE",
    "VERDICT: CIPHER TRUE",
    "DETAIL: every fragment's lines and dot match the card and the row decodes to MAGIC.",
])
NOTES = ("Reproduce this glyph row exactly, unchanged - same glyphs in the same order with the same lines and the same dots, "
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
        decision({"cipher true": 0.7, "dot broken": 0.1, "glyph wrong": 0.08,
                  "not a glyph": 0.06, "unreadable": 0.06}),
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
    assert "CIPHER CARD" in cm0 and "MAGIC" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "MAGIC" in pp and "tic-tac-toe" in pp, "painter prompt must carry the word and the key"
    assert "T+R+B" not in pp and "GLYPHS:" not in pp, "painter prompt must NOT carry the card's glyph sequence"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "CIPHER CARD" not in rd and "GLYPHS: T+R+B" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "GLYPH READ" in cm or "GLYPHS:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "CIPHER TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "cipher-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this glyph row exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "cipher true", "dot broken", "glyph wrong",
        "not a glyph", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "cipher true"
    assert "VERDICT: CIPHER TRUE" in result.nodes["checker"].out["text"]
    assert "GLYPHS: 5 of 5" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (MAGIC, menu re-verified in code against the pigpen key) -> blind brief (word + key only, glyph sequence withheld) -> painted row -> blind glyph read -> cipher audit (CIPHER TRUE, decoded/spelling/glyphs/dots scored) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (CIPHER TRUE), verdict kept as side output")
finally:
    mock.stop()
