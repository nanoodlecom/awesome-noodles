#!/usr/bin/env python3
"""Offline mock-run validation for blazon-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four shields, each
division's field pairing lawful for its treatment (a counterchanged field pairs one
metal with one colour, and every counterchanged charge part takes the other field
tincture, so each part sits in the opposite class to the field beneath it; the single
charge is one metal lawful on both colour fields). The auditor's classification
(BLAZON TRUE / SWAP BROKEN / CHARGE WRONG / FIELD WRONG / DIVISION WRONG / UNSHIELDED)
and the read-alone tincture law are exercised on canned reads, including the signature
splits: a solid-black tower is SWAP BROKEN and LAW BROKEN (colour on colour on the
sable half), gold stars on Fesshold are SWAP BROKEN yet LAW LEGAL (wrong metal, lawful
class), and a division error outranks everything below it. Canned round 1: ASHFORD
TOWER read back perfectly, so the gated editor must demand a verbatim copy; round 2
re-audits BLAZON TRUE."""
import json
import re
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

GRAPH = json.load(open("aw-blazon/graphs/blazon-check.noodle-graph.json"))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

TOKEN = {"ARGENT": "SILVER-WHITE", "OR": "GOLD", "AZURE": "BLUE",
         "GULES": "RED", "VERT": "GREEN", "SABLE": "BLACK"}
CLASS = {"SILVER-WHITE": "metal", "GOLD": "metal", "BLUE": "colour", "RED": "colour",
         "GREEN": "colour", "BLACK": "colour", "PURPLE": "colour"}

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"SHIELD: (.+)", block).group(1).strip()
    div = re.search(r"DIVISION: (.+)", block).group(1).strip()
    fields = [(r, t) for r, t in re.findall(r"FIELD ([A-Z ]+): ([A-Z]+) - ", block)]
    treat = re.search(r"TREATMENT: (.+)", block).group(1).strip()
    con = [(r, t) for r, t in re.findall(r"CHARGE ON ([A-Z ]+): ([A-Z]+) - ", block)]
    CARDS[name] = (div, fields, treat, con)
    fmap = dict(fields)
    assert [r for r, _ in con] == [r for r, _ in fields], name
    if treat == "COUNTERCHANGED":
        assert {CLASS[TOKEN[t]] for _, t in fields} == {"metal", "colour"}, name
        for region, ct in con:
            assert ct != fmap[region] and ct in fmap.values(), (name, region)
            assert CLASS[TOKEN[ct]] != CLASS[TOKEN[fmap[region]]], (name, region)
    else:
        assert treat == "SINGLE" and len({ct for _, ct in con}) == 1, name
        for region, ct in con:
            assert CLASS[TOKEN[ct]] != CLASS[TOKEN[fmap[region]]], (name, region)
print("card menu OK: 4 shields verified lawful in code -", ", ".join(CARDS))

def score(card_name, division, field, charge_ok, place_ok, charge_on, scene="COMPLETE"):
    div, fields, treat, con = CARDS[card_name]
    fmap = dict(fields)
    n = len(fields)
    field_hits = sum(1 for r, t in fields if field.get(r) == TOKEN[t])
    treat_kept = all(charge_on.get(r) == TOKEN[t] for r, t in con)
    law = "LEGAL"
    for r, tok in charge_on.items():
        if tok in (None, "NONE"):
            continue
        if tok == "?" or CLASS.get(tok) == CLASS.get(field.get(r)):
            law = "BROKEN"
    if scene != "COMPLETE" or division == "?" or "?" in field.values():
        verdict = "UNSHIELDED"
    elif division != div:
        verdict = "DIVISION WRONG"
    elif field_hits < n:
        verdict = "FIELD WRONG"
    elif not charge_ok or not place_ok:
        verdict = "CHARGE WRONG"
    elif not treat_kept:
        verdict = "SWAP BROKEN"
    else:
        verdict = "BLAZON TRUE"
    return verdict, law, treat_kept

# perfect Ashford: counterchange kept, law legal
v, law, _ = score("ASHFORD TOWER", "PER PALE",
                  {"LEFT": "SILVER-WHITE", "RIGHT": "BLACK"}, True, True,
                  {"LEFT": "BLACK", "RIGHT": "SILVER-WHITE"})
assert (v, law) == ("BLAZON TRUE", "LEGAL"), (v, law)
# solid-black tower: swap broken AND law broken (black colour on the black half)
v, law, _ = score("ASHFORD TOWER", "PER PALE",
                  {"LEFT": "SILVER-WHITE", "RIGHT": "BLACK"}, True, True,
                  {"LEFT": "BLACK", "RIGHT": "BLACK"})
assert (v, law) == ("SWAP BROKEN", "BROKEN"), (v, law)
# Fesshold stars in gold instead of silver-white: wrong metal, lawful class on both fields
v, law, _ = score("FESSHOLD STARS", "PER FESS",
                  {"TOP": "BLUE", "BOTTOM": "RED"}, True, True,
                  {"TOP": "GOLD", "BOTTOM": "GOLD"})
assert (v, law) == ("SWAP BROKEN", "LEGAL"), (v, law)
# Crossgate cross in solid silver-white: metal on metal in the argent quarters
v, law, _ = score("CROSSGATE CROSS", "QUARTERLY",
                  {"TOP LEFT": "BLUE", "TOP RIGHT": "SILVER-WHITE",
                   "BOTTOM LEFT": "SILVER-WHITE", "BOTTOM RIGHT": "BLUE"}, True, True,
                  {"TOP LEFT": "SILVER-WHITE", "TOP RIGHT": "SILVER-WHITE",
                   "BOTTOM LEFT": "SILVER-WHITE", "BOTTOM RIGHT": "SILVER-WHITE"})
assert (v, law) == ("SWAP BROKEN", "BROKEN"), (v, law)
# division error outranks a broken treatment
v, law, _ = score("ASHFORD TOWER", "PER FESS",
                  {"TOP": "SILVER-WHITE", "BOTTOM": "BLACK"}, True, True,
                  {"TOP": "BLACK", "BOTTOM": "BLACK"})
assert v == "DIVISION WRONG", v
# a wrong field colour outranks the treatment too
v, law, _ = score("BENDIGO CRESCENT", "PER BEND",
                  {"UPPER": "GOLD", "LOWER": "BLUE"}, True, True,
                  {"UPPER": "GREEN", "LOWER": "GOLD"})
assert v == "FIELD WRONG", v
print("auditor classification OK: BLAZON TRUE needs the swap kept; SWAP BROKEN splits from LAW (gold stars legal-but-wrong, solid tower both broken); DIVISION and FIELD outrank the swap")

CARD = "\n".join([
    "SHIELD: ASHFORD TOWER",
    "BLAZON: Per pale argent and sable, a tower counterchanged",
    "DIVISION: PER PALE",
    "FIELD LEFT: ARGENT - silvery white, a metal",
    "FIELD RIGHT: SABLE - black, a colour",
    "CHARGE: one tower, standing upright in the centre of the shield, straddling the division",
    "CHARGE PLACE: CENTRE",
    "TREATMENT: COUNTERCHANGED",
    "CHARGE ON LEFT: SABLE - black",
    "CHARGE ON RIGHT: ARGENT - silvery white",
    "KEEP: the division, every field colour and the charge stay exactly as carded. A counterchanged charge takes the opposite region's colour on each side, and no part of any charge may share its class with the field beneath it - a metal never sits on a metal, a colour never on a colour.",
])
BRIEF = ("One flat, straight-on heraldic shield filling the frame on a plain warm-grey backdrop, a classic "
         "heater shield with a thin dark outline and flat colours. The field is split vertically into two "
         "equal halves: the left half is silvery white, the right half is black. One tower stands upright in "
         "the centre, straddling the split - and the tower is NOT one solid colour: the part of the tower on "
         "the left, white half is black, and the part on the right, black half is silvery white, its colour "
         "flipping exactly at the border. No letters, words or numbers, no second charge, no crown or animals.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "DIVISION: PER PALE",
    "FIELD LEFT: SILVER-WHITE",
    "FIELD RIGHT: BLACK",
    "CHARGE: a tower",
    "CHARGE PLACE: CENTRE",
    "CHARGE ON LEFT: BLACK",
    "CHARGE ON RIGHT: SILVER-WHITE",
    "DETAIL: heater shield, white left and black right, tower swapping at the split",
])
CHECK = "\n".join([
    "DIVISION: MATCH",
    "FIELD: 2 of 2",
    "CHARGE: KEPT",
    "PLACE: KEPT",
    "TREATMENT: KEPT",
    "LAW: LEGAL",
    "SCENE: COMPLETE",
    "VERDICT: BLAZON TRUE",
    "DETAIL: the tower stands centre on a per pale field and swaps black-for-white exactly at the border.",
])
NOTES = ("Reproduce this shield exactly, unchanged - same shield, same division, same field colours, same "
         "charge in the same colours, no added or removed details and no other changes.")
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
        decision({"blazon true": 0.7, "swap broken": 0.06, "charge wrong": 0.06,
                  "field wrong": 0.06, "division wrong": 0.06, "shield unreadable": 0.06}),
    ])
    wf = Workflow.load("aw-blazon/graphs/blazon-check.noodle-graph.json",
                       base_url=mock.base_url, api_key="<redacted>")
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
    assert "SHIELD CARD" in cm0 and "ASHFORD TOWER" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "NOT one solid colour" in pp, "painter prompt must carry the swap in plain words"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "SHIELD CARD" not in rd and "ASHFORD" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "SHIELD READ" in cm and "CHARGE ON RIGHT: SILVER-WHITE" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "SHIELD AUDIT" in ed and "BLAZON TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "blazon-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this shield exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "blazon true", "swap broken", "charge wrong",
        "field wrong", "division wrong", "shield unreadable"], q
    assert result.nodes["audit"].out["text"] == "blazon true"
    assert "VERDICT: BLAZON TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: BLAZON TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (ASHFORD TOWER, counterchange code-verified) -> plain-words brief (swap spelled out) -> painted shield -> blind shield read -> shield audit (BLAZON TRUE, LAW LEGAL derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (BLAZON TRUE), verdict kept as side output")
finally:
    mock.stop()
