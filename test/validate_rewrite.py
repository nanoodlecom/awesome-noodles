#!/usr/bin/env python3
"""Offline mock-run validation for rewrite-check (closed loop). No network, no spend.
The grammar states are verified in code from the director's own prompt: four
cards, each card's FINALWORD, SHORTWORD, SEQWORD and MIRRORWORD re-expanded
from its parsed AXIOM + RULES + ROUNDS by a parallel rewriting engine (the
sequential word = last round done A-rule first, then B-rule over the result,
created B's included, created A's not). The auditor's classification
(EXPANSION TRUE / ONE ROUND SHORT / SEQUENTIAL / MIRRORED / TILES DRIFTED /
UNREADABLE) is exercised on canned reads. Canned round 1: SUN TERRACE read
back with one drifted tile, so the gated editor must demand the tile-by-tile
repaint; round 2 reads exactly and re-audits EXPANSION TRUE. The painter
brief is asserted blind to the answer: it carries the axiom, rules and law,
never any computed word or tile count."""
import re

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, read_graph

GRAPH_PATH = graph_path("rewrite-check")
GRAPH = read_graph(GRAPH_PATH)
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def expand(axiom, rules, n):
    s = axiom
    for _ in range(n):
        s = "".join(rules[c] for c in s)
    return s

def seq_word(axiom, rules, n):
    s = expand(axiom, rules, n - 1)
    out = "".join(rules["A"].replace("B", "b") if c == "A" else c for c in s)
    return "".join(rules["B"] if c in "Bb" else c for c in out)

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    axiom = re.search(r"AXIOM: ([AB]) ", block).group(1)
    rules = dict(re.findall(r"([AB]) becomes ([AB]+)", re.search(r"RULES: (.+)", block).group(1)))
    rounds = int(re.search(r"ROUNDS: (\d)", block).group(1))
    fin = re.search(r"FINALWORD: ([AB]+)", block).group(1)
    short = re.search(r"SHORTWORD: ([AB]+)", block).group(1)
    seq = re.search(r"SEQWORD: ([AB]+)", block).group(1)
    mir = re.search(r"MIRRORWORD: ([AB]+)", block).group(1)
    assert fin == expand(axiom, rules, rounds), (name, "final")
    assert short == expand(axiom, rules, rounds - 1), (name, "short")
    assert seq == seq_word(axiom, rules, rounds), (name, "seq")
    assert mir == fin[::-1], (name, "mirror")
    assert len({fin, short, seq, mir}) == 4, name
    assert 6 <= len(fin) <= 9 and set(fin) == {"A", "B"}, (name, fin)
    CARDS[name] = (axiom, rules, rounds, fin, short, seq, mir)
print("card menu OK: 4 cards verified in code -", ", ".join(CARDS),
      "; every final, short, sequential and mirror word re-expanded from its parsed axiom + rules")

def audit(fin, short, seq, mir, read, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in read:
        return "UNREADABLE", None
    tiles = sum(1 for a, b in zip(fin, read) if a == b)
    if read == fin:
        return "EXPANSION TRUE", tiles
    if read == short:
        return "ONE ROUND SHORT", tiles
    if read == seq:
        return "SEQUENTIAL", tiles
    if read == mir:
        return "MIRRORED", tiles
    return "TILES DRIFTED", tiles

AX, RU, RO, FIN, SHORT, SEQ, MIR = CARDS["SUN TERRACE"]
assert audit(FIN, SHORT, SEQ, MIR, FIN) == ("EXPANSION TRUE", len(FIN))
assert audit(FIN, SHORT, SEQ, MIR, SHORT)[0] == "ONE ROUND SHORT"
assert audit(FIN, SHORT, SEQ, MIR, SEQ)[0] == "SEQUENTIAL"
assert audit(FIN, SHORT, SEQ, MIR, MIR)[0] == "MIRRORED"
bad = FIN[:3] + ("B" if FIN[3] == "A" else "A") + FIN[4:]
v, tiles = audit(FIN, SHORT, SEQ, MIR, bad)
assert v == "TILES DRIFTED" and tiles == len(FIN) - 1, (v, tiles)
assert audit(FIN, SHORT, SEQ, MIR, "A?AB")[0] == "UNREADABLE"
print("auditor classification OK: exact word EXPANSION TRUE; short word ONE ROUND SHORT; "
      "sequential word SEQUENTIAL; mirror word MIRRORED; one drifted tile TILES DRIFTED; ? UNREADABLE")

def spaced(w):
    return " ".join(w)
CARD = "\n".join([
    "CARD: SUN TERRACE",
    "AXIOM: A (the starting word is the single letter A)",
    "RULES: A becomes BBA; B becomes AA (every letter is replaced by its output, all at once, each round)",
    "ROUNDS: 2",
    f"FINALWORD: {FIN} (the word after 2 parallel rounds, computed in code by a rewriting engine; {len(FIN)} tiles)",
    f"SHORTWORD: {SHORT} (the word after only 1 round - the strip if the painter stopped one round early)",
    f"SEQWORD: {SEQ} (the word if the last round was done one rule at a time, A first then B, as the law describes - a different, longer word)",
    f"MIRRORWORD: {MIR} (the FINALWORD read backwards)",
    "KEEP: the finished strip reads exactly the FINALWORD, and it does not read the SHORTWORD, the SEQWORD or the MIRRORWORD.",
])
BRIEF = ("One finished mosaic frieze in a pale stone garden wall above a narrow flower bed, seen straight-on and filling the frame: a single horizontal row of chunky mosaic tiles "
         "in a shallow recessed panel, one tile per letter of a finished word, a round sun-gold disc tile for an A and a square deep-teal tile for a B, read from the picture's left to its right. "
         "The grammar: the starting word is the single letter A; the rules are A becomes BBA and B becomes AA; expand for exactly 2 rounds. Under the rewriting law one round rewrites the whole word at once - "
         "every letter is replaced by its rule's output in parallel, and a letter created by a replacement is not rewritten again until the next round. Expand the word round by round first, "
         "tracking the whole word after each round, and draw only the finished word's strip: no starting letter, no intermediate word, no letters, digits or text anywhere, no second row, no third tile kind.")
def read_of(w):
    return "\n".join(["SCENE: COMPLETE", f"STRIP: {spaced(w)}", f"COUNT: {len(w)}",
                      "DETAIL: one row of gold discs and teal squares"])
READ1 = read_of(bad)
CHECK1 = "\n".join([
    f"TILES: {len(FIN)-1} of {len(FIN)}", f"LENGTH: {len(FIN)}", "SHORT: NO", "SEQUENTIAL: NO",
    "MIRRORED: NO", "SCENE: COMPLETE", "VERDICT: TILES DRIFTED",
    "DETAIL: one tile differs from the card's final word at position 4."])
tilewords = ", ".join("a round sun-gold disc" if c == "A" else "a square deep-teal tile" for c in FIN)
NOTES = (f"Repaint the strip to the card exactly, tile by tile from the picture's left to its right: {tilewords} "
         f"({len(FIN)} tiles in total). Keep the same single row in the same panel and scene, with no letters, digits, text, extra tiles or second row.")
READ2 = read_of(FIN)
CHECK2 = "\n".join([
    f"TILES: {len(FIN)} of {len(FIN)}", f"LENGTH: {len(FIN)}", "SHORT: NO", "SEQUENTIAL: NO",
    "MIRRORED: NO", "SCENE: COMPLETE", "VERDICT: EXPANSION TRUE",
    "DETAIL: every tile matches the card's final word in order."])
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(BRIEF), chat_response(READ1),
        chat_response(CHECK1), chat_response(NOTES),
        chat_response(READ2), chat_response(CHECK2)])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"expansion true": 0.05, "one round short": 0.05, "sequential": 0.05,
                  "mirrored": 0.05, "tiles drifted": 0.75, "unreadable": 0.05})])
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
                      "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                      "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash"], models
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    pp = str(gens[0].json)
    assert "A becomes BBA" in pp and "parallel" in pp, "painter prompt must carry the rules and the law"
    for w in (FIN, SEQ, MIR):
        assert w not in pp and spaced(w) not in pp, ("painter prompt leaks a computed word", w)
    assert spaced(SHORT) not in pp, "painter prompt leaks the short word as a strip"
    # SHORT itself is a rule output (BBA) and legitimately appears inside the rules
    assert "FINALWORD" not in pp and "7 tiles" not in pp, "painter prompt must NOT carry any computed word or count"
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "round sun-gold disc" in ep and PNG[:40] in ep, "edit must carry the tile-by-tile notes and the round-1 picture"
    rd = str(chats[2].json)
    assert PNG[:40] in rd and "FINALWORD" not in rd, "reader must be blind to the card"
    ed = str(chats[4].json)
    assert "TILES DRIFTED" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "expansion true", "one round short", "sequential",
        "mirrored", "tiles drifted", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "tiles drifted"
    assert "VERDICT: TILES DRIFTED" in result.nodes["checker"].out["text"]
    assert "VERDICT: EXPANSION TRUE" in result.nodes["checker2"].out["text"]
    print("blindness OK: painter brief carries axiom + rules + law, no computed word in raw or spaced form, no tile count")
    print("MOCK RUN OK: card -> blind brief -> drawn strip -> blind tile read -> rewrite audit (TILES DRIFTED) -> gated editor tile-by-tile repaint -> Muse Edit -> blind re-read -> re-audit (EXPANSION TRUE)")
finally:
    mock.stop()
