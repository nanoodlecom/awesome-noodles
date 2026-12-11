#!/usr/bin/env python3
"""Offline mock-run validation for element-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt against the
full 118-symbol IUPAC set: four cards, each carded SEGMENTATION tile-checked
as a real symbol, the tiles joining into the WORD exactly, and every
ALTERNATE SEGMENTATION re-enumerated from the word and matched. The auditor's
classification (SPELLING TRUE / SYMBOL FAKE / CASE BROKEN / WORD WRONG /
UNREADABLE) is exercised on canned reads, including the signature splits: an
alternate lawful cut (CANDY as Ca Nd Y) scores SPELLING TRUE, a three-letter
tile scores SYMBOL FAKE with the spelling intact, and CO for Co scores
CASE BROKEN. Canned round 1: BANANA read back perfectly, so the gated editor
must demand a verbatim copy; round 2 re-audits SPELLING TRUE. The painter
brief is asserted blind to the answer: it carries the word and the law, never
the carded cut, the element names or any alternate cut."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/element-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

SYMBOLS = {
    "H","He","Li","Be","B","C","N","O","F","Ne","Na","Mg","Al","Si","P","S","Cl","Ar",
    "K","Ca","Sc","Ti","V","Cr","Mn","Fe","Co","Ni","Cu","Zn","Ga","Ge","As","Se","Br","Kr",
    "Rb","Sr","Y","Zr","Nb","Mo","Tc","Ru","Rh","Pd","Ag","Cd","In","Sn","Sb","Te","I","Xe",
    "Cs","Ba","La","Ce","Pr","Nd","Pm","Sm","Eu","Gd","Tb","Dy","Ho","Er","Tm","Yb","Lu",
    "Hf","Ta","W","Re","Os","Ir","Pt","Au","Hg","Tl","Pb","Bi","Po","At","Rn",
    "Fr","Ra","Ac","Th","Pa","U","Np","Pu","Am","Cm","Bk","Cf","Es","Fm","Md","No","Lr",
    "Rf","Db","Sg","Bh","Hs","Mt","Ds","Rg","Cn","Nh","Fl","Mc","Lv","Ts","Og",
}
assert len(SYMBOLS) == 118

def segmentations(word):
    out = []
    def rec(i, acc):
        if i == len(word):
            out.append(tuple(acc)); return
        for L in (1, 2):
            chunk = word[i:i+L]
            if len(chunk) < L: continue
            sym = chunk[0] + chunk[1:].lower() if L == 2 else chunk
            if sym in SYMBOLS:
                rec(i + L, acc + [sym])
    rec(0, [])
    return out

def canon(tile):
    """The symbol this tile would be with correct case, or None."""
    if not tile.isalpha() or len(tile) > 2:
        return None
    c = tile[0].upper() + tile[1:].lower() if len(tile) == 2 else tile.upper()
    return c if c in SYMBOLS else None

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    word = re.search(r"WORD: ([A-Z]+) \(", block).group(1)
    seg = re.search(r"SEGMENTATION: ((?:[A-Z][a-z]? )*[A-Z][a-z]?) \(", block).group(1).split()
    alt_txt = re.search(r"ALTERNATE SEGMENTATIONS: (.+?) \(", block).group(1)
    assert word == name, name
    assert "".join(seg).upper() == word and all(s in SYMBOLS for s in seg), name
    allsegs = segmentations(word)
    assert tuple(seg) in allsegs, name
    expected_alts = [s for s in allsegs if s != tuple(seg)]
    if alt_txt == "NONE":
        assert not expected_alts, (name, expected_alts)
        alts = []
    else:
        alts = [tuple(a.split()) for a in alt_txt.split("; ")]
        assert alts == expected_alts, (name, alts, expected_alts)
    CARDS[name] = (word, seg, alts)
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} {' '.join(v[1])} (alternates: {[' '.join(a) for a in v[2]] or 'NONE'})" for k, v in CARDS.items()))

def audit(word, tiles, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in tiles or not tiles:
        return "UNREADABLE", None, None
    joined = "".join(tiles)
    if joined.upper() != word:
        return "WORD WRONG", 0, [t for t in tiles if canon(t) is None]
    fakes = [t for t in tiles if canon(t) is None]
    exact = sum(1 for t in tiles if t in SYMBOLS)
    if fakes:
        return "SYMBOL FAKE", exact, fakes
    if exact < len(tiles):
        return "CASE BROKEN", exact, []
    return "SPELLING TRUE", exact, []

v, ex, fk = audit("BANANA", ["Ba", "Na", "Na"])
assert (v, ex, fk) == ("SPELLING TRUE", 3, []), (v, ex, fk)
# an alternate lawful cut of CANDY passes on the law, not on the card's cut
v, ex, fk = audit("CANDY", ["Ca", "Nd", "Y"])
assert v == "SPELLING TRUE" and ex == 3, (v, ex)
# a three-letter tile is a fake even with the spelling intact
v, ex, fk = audit("BANANA", ["Ban", "Ana"])
assert v == "SYMBOL FAKE" and fk == ["Ban", "Ana"], (v, fk)
# an invented two-letter tile is a fake with the spelling intact
v, ex, fk = audit("BANANA", ["Ba", "An", "Na"])
assert v == "WORD WRONG" or v == "SYMBOL FAKE", v  # joined letters drift, so WORD WRONG outranks
v, ex, fk = audit("BANANA", ["Ban", "A", "Na"])
assert v == "SYMBOL FAKE" and "Ban" in fk, (v, fk)
# CO for Co: the signature case conviction (carbon+oxygen is not cobalt)
v, ex, fk = audit("BACON", ["Ba", "CO", "N"])
assert v == "CASE BROKEN" and ex == 2 and fk == [], (v, ex, fk)
# all-caps tiles are case-broken, not fake
v, ex, fk = audit("BANANA", ["BA", "NA", "NA"])
assert v == "CASE BROKEN" and ex == 0, (v, ex)
# wrong letters outrank everything else scorable
v, ex, fk = audit("WATER", ["W", "At", "Re"])
assert v == "WORD WRONG", v
# an unreadable tile is UNREADABLE before any scoring
v, _, _ = audit("BANANA", ["Ba", "?", "Na"])
assert v == "UNREADABLE", v
print("auditor classification OK: carded and alternate cuts SPELLING TRUE; three-letter tile SYMBOL FAKE at kept spelling; CO for Co and all-caps tiles CASE BROKEN; wrong letters WORD WRONG; ? UNREADABLE")

CARD = "\n".join([
    "CARD: BANANA",
    "WORD: BANANA (6 letters)",
    "SEGMENTATION: Ba Na Na (3 tiles, left to right - the word cut into element symbols)",
    "ELEMENTS: barium, sodium, sodium (the elements the carded tiles name, in order)",
    "ALTERNATE SEGMENTATIONS: NONE (any other lawful cut of the same word into real element symbols; a row that uses one still spells the word truly - the law, not this one cut, is the contract)",
    "KEEP: the finished row spells BANANA tile by tile as Ba Na Na, every tile one real element symbol written in its exact case (first letter capital, second letter small), and no other letters anywhere.",
])
BRIEF = ("One flat, straight-on poster on a plain warm-charcoal backdrop: one horizontal row of large square cream tiles, evenly spaced, "
         "each tile bearing one single element symbol in large black letters and nothing else. The row must spell the word BANANA, letter by letter B-A-N-A-N-A. "
         "Cut the word into chemical element symbols from the periodic table yourself: every symbol is one or two letters, the first letter of a symbol is a capital "
         "and the second letter, if there is one, is small; one tile carries exactly one symbol; the tiles in order must join into the word with no letter left over "
         "and no letter added; case matters - Co is cobalt, while CO is not one symbol. Paint one tile per symbol in your cut, each symbol in its exact case. "
         "No atomic numbers, element names or extra words, no tile with three or more letters, no people or scenery.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "TILES: Ba, Na, Na",
    "COUNT: 3",
    "DETAIL: three cream tiles in one row, symbols in mixed case as written",
])
CHECK = "\n".join([
    "READ WORD: BaNaNa",
    "SPELLING: KEPT",
    "SYMBOLS: 3 of 3",
    "FAKES: NONE",
    "CASE: KEPT",
    "SEGMENT: Ba Na Na",
    "SCENE: COMPLETE",
    "VERDICT: SPELLING TRUE",
    "DETAIL: the tiles join into BANANA, each tile is a real symbol in exact case, and the read word cuts lawfully as Ba Na Na.",
])
NOTES = ("Reproduce this tile row exactly, unchanged - same tiles in the same order with the same letters in the same case on every tile, "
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
        decision({"spelling true": 0.7, "symbol fake": 0.1, "case broken": 0.08,
                  "word wrong": 0.06, "unreadable": 0.06}),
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
    assert "WORD CARD" in cm0 and "BANANA" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "BANANA" in pp and "element symbol" in pp, "painter prompt must carry the word and the law"
    assert "Ba Na Na" not in pp and "barium" not in pp and "sodium" not in pp, "painter prompt must NOT carry the carded cut or the element names"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "WORD CARD" not in rd and "SEGMENTATION" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "TILE READ" in cm or "TILES:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "SPELLING TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "spelling-true audit must gate the editor to a verbatim copy"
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
        "spelling true", "symbol fake", "case broken",
        "word wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "spelling true"
    assert "VERDICT: SPELLING TRUE" in result.nodes["checker"].out["text"]
    assert "SYMBOLS: 3 of 3" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (BANANA = Ba Na Na, menu re-verified in code against the 118 symbols) -> blind brief (word + law only, cut withheld) -> painted row -> blind tile read -> element audit (SPELLING TRUE, spelling/symbols/fakes/case scored) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (SPELLING TRUE), verdict kept as side output")
finally:
    mock.stop()
