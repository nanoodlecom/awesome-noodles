#!/usr/bin/env python3
"""Offline mock-run validation for luhn-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each CHECK DIGIT, DOUBLED SUM, PARITY-FLIPPED CHECK and PLAIN-SUM CHECK
recomputed from its PAYLOAD under the law and matched against the card, with
both traps asserted different from the true check on every card. The auditor's
classification (NUMBER TRUE / PARITY FLIPPED / CHECK WRONG / PAYLOAD WRONG /
TILE MISPLACED / UNREADABLE) is exercised on canned reads, including the
signature split: a row whose last digit is exactly the wrong-parity derivation
scores PAYLOAD 7 of 7 and is convicted as PARITY FLIPPED, not CHECK WRONG.
Canned round 1: VOYAGER read back perfectly, so the gated editor must demand a
verbatim copy; round 2 re-audits NUMBER TRUE. The painter brief is asserted
blind to the answer: it carries the payload and the law, never the check
digit as the eighth digit, the full number or the card name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/luhn-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def dsum(d):
    v = d * 2
    return v - 9 if v > 9 else v

def derive(payload, flip=False, plain=False):
    s = 0
    for i, d in enumerate(payload):
        dbl = False if plain else ((i % 2 == 1) if flip else (i % 2 == 0))
        s += dsum(d) if dbl else d
    return (10 - s % 10) % 10, s

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    payload = [int(ch) for ch in re.search(r"PAYLOAD: (\d{7}) \(", block).group(1)]
    check = int(re.search(r"CHECK DIGIT: (\d) \(", block).group(1))
    full = re.search(r"FULL NUMBER: (\d{8}) \(", block).group(1)
    dsum_card = int(re.search(r"DOUBLED SUM: (\d+) \(", block).group(1))
    flipped = int(re.search(r"PARITY-FLIPPED CHECK: (\d) \(", block).group(1))
    plain = int(re.search(r"PLAIN-SUM CHECK: (\d) \(", block).group(1))
    c, s = derive(payload)
    f, _ = derive(payload, flip=True)
    pl, _ = derive(payload, plain=True)
    assert (c, s, f, pl) == (check, dsum_card, flipped, plain), (name, (c, s, f, pl), (check, dsum_card, flipped, plain))
    assert full == "".join(map(str, payload)) + str(check), name
    assert check != flipped and check != plain, name
    CARDS[name] = (payload, check, flipped, plain)
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} {''.join(map(str,v[0]))}->{v[1]} (flip {v[2]}, plain {v[3]})" for k, v in CARDS.items()))

def audit(payload, digits, gold=8, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in digits or len(digits) != 8:
        return "UNREADABLE", None, None, None
    pay = sum(1 for a, b in zip(payload, digits[:7]) if a == b)
    derived, _ = derive(digits[:7])
    flipped, _ = derive(digits[:7], flip=True)
    if digits[7] == derived:
        chk = "MATCH"
    elif digits[7] == flipped and flipped != derived:
        chk = "FLIPPED"
    else:
        chk = "WRONG"
    tile = "KEPT" if gold == 8 else "MISPLACED"
    if pay < 7:
        return "PAYLOAD WRONG", pay, derived, chk
    if chk == "FLIPPED":
        return "PARITY FLIPPED", pay, derived, chk
    if chk == "WRONG":
        return "CHECK WRONG", pay, derived, chk
    if tile == "MISPLACED":
        return "TILE MISPLACED", pay, derived, chk
    return "NUMBER TRUE", pay, derived, chk

P, C, F, PL = CARDS["VOYAGER"]
full = P + [C]
v, pay, der, chk = audit(P, full)
assert (v, pay, der, chk) == ("NUMBER TRUE", 7, C, "MATCH"), (v, pay, der, chk)
# the signature case: exact payload, last digit = wrong-parity derivation
v, pay, der, chk = audit(P, P + [F])
assert (v, pay, chk) == ("PARITY FLIPPED", 7, "FLIPPED"), (v, pay, chk)
# plain-sum digit is CHECK WRONG, not flipped (unless it coincides with flipped)
v, pay, der, chk = audit(P, P + [PL])
assert v == "CHECK WRONG" and chk == "WRONG", (v, chk)
# a wrong payload digit outranks a check that derives perfectly from the misdrawn payload
bad = P[:]; bad[2] = (bad[2] + 1) % 10
der_bad, _ = derive(bad)
v, pay, der, chk = audit(P, bad + [der_bad])
assert v == "PAYLOAD WRONG" and pay == 6 and chk == "MATCH", (v, pay, chk)
# correct digits, gold tile in the wrong place
v, pay, der, chk = audit(P, full, gold=3)
assert v == "TILE MISPLACED", v
# an unreadable digit is UNREADABLE before any scoring
v, _, _, _ = audit(P, full[:7] + ["?"])
assert v == "UNREADABLE", v
print("auditor classification OK: NUMBER TRUE needs payload 7 + check match + gold kept; the wrong-parity digit is PARITY FLIPPED at payload 7; the plain-sum digit is CHECK WRONG; a misdrawn payload is PAYLOAD WRONG even with a self-derived check; gold at 3 is TILE MISPLACED; ? is UNREADABLE")

CARD = "\n".join([
    "CARD: VOYAGER",
    "PAYLOAD: 3141592 (seven digits, left to right, positions 1 to 7)",
    "CHECK DIGIT: 0 (the eighth digit, position 8, computed by the law below)",
    "FULL NUMBER: 31415920 (the eight digits in order)",
    "DOUBLED SUM: 30 (the law applied to the payload: positions 1, 3, 5 and 7 doubled, a doubled value over 9 reduced by 9, all seven results added)",
    "PARITY-FLIPPED CHECK: 3 (the check digit the wrong-parity doubling - positions 2, 4 and 6 instead - would give; a trap, never the answer)",
    "PLAIN-SUM CHECK: 5 (the check digit no doubling at all would give; a second trap, never the answer)",
    "KEEP: all seven payload digits, the check digit and the gold eighth tile stay exactly as carded. The finished row runs 31415920 from the left: the first seven tiles are cream, the eighth tile is gold and carries the check digit 0.",
])
BRIEF = ("One flat, straight-on poster on a plain deep-indigo backdrop: one horizontal row of exactly eight large square tiles, "
         "the first seven tiles cream, the eighth tile gold, each tile bearing one single large black digit and nothing else. "
         "The first seven tiles carry, in order, the digits 3, 1, 4, 1, 5, 9, 2 in positions 1 to 7. "
         "Work out the digit for the eighth, gold tile yourself: double the payload digits in the odd positions (1, 3, 5 and 7, counting from the left); "
         "whenever a doubled value is over 9, subtract 9 from it; add all seven results together; the check digit is the single digit that, added to that sum, makes a multiple of 10. "
         "Paint the digit you derive on the gold tile. No words, letters or extra numbers, no ninth tile, no people or scenery.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "DIGITS: 3, 1, 4, 1, 5, 9, 2, 0",
    "GOLD: 8",
    "DETAIL: eight tiles in one row, gold tile last",
])
CHECK = "\n".join([
    "PAYLOAD: 7 of 7",
    "PAYLOAD DIFF: NONE",
    "DERIVED: 0",
    "FLIPPED: 3",
    "CHECK: MATCH",
    "TILE: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: NUMBER TRUE",
    "DETAIL: doubled values 6, 8, 1 and 4 with 1, 9 and 2 undoubled sum to 30, and 0 brings it to a multiple of 10.",
])
NOTES = ("Reproduce this digit row exactly, unchanged - same eight tiles in the same order with the same digit on every tile, "
         "the eighth tile still gold, no added or removed details and no other changes.")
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
        decision({"number true": 0.7, "parity flipped": 0.1, "check wrong": 0.08,
                  "payload wrong": 0.06, "tile misplaced": 0.03, "unreadable": 0.03}),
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
    assert "NUMBER CARD" in cm0 and "VOYAGER" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "3, 1, 4, 1, 5, 9, 2" in pp and "double" in pp, "painter prompt must carry the payload and the law"
    assert "31415920" not in pp and "FULL NUMBER" not in pp, "painter prompt must NOT carry the full number"
    assert "VOYAGER" not in pp, "painter prompt must not name the card"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "NUMBER CARD" not in rd and "VOYAGER" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "NUMBER READ" in cm or "DIGITS:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "NUMBER TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "number-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this digit row exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "number true", "parity flipped", "check wrong",
        "payload wrong", "tile misplaced", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "number true"
    assert "VERDICT: NUMBER TRUE" in result.nodes["checker"].out["text"]
    assert "PAYLOAD: 7 of 7" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (VOYAGER 3141592->0, traps re-verified in code) -> blind brief (payload + law only, check digit withheld) -> painted row -> blind digits read -> number audit (NUMBER TRUE, payload/derived/gold scored) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (NUMBER TRUE), verdict kept as side output")
finally:
    mock.stop()
