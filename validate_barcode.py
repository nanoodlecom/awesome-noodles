#!/usr/bin/env python3
"""Offline mock-run validation for barcode-check (closed loop). No network, no spend.
The UPC-A codes are verified in code from the director's own prompt: four
cards, each card's CHECK digit recomputed from its PAYLOAD and each card's
95-module MODULES string decoded back through the L/R tables to its FULL
12 digits. The auditor's classification (BARCODE TRUE / DIGITS WRONG /
CHECK WRONG / PRINT MISMATCH / UNREADABLE) is exercised on canned reads,
including the signature splits: a decode whose payload is intact but whose
twelfth digit breaks the check law scores CHECK WRONG; a perfect decode
whose printed row tells a different number scores PRINT MISMATCH - a
verdict no single-channel flow can return. Canned round 1: ORCHARD JAM
read back with a broken check digit, so the gated editor must demand the
full module-by-module redraw; round 2 decodes exactly and re-audits
BARCODE TRUE. The painter brief is asserted blind to the answer: it
carries the 12 digits and the law, never the card's module string."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/barcode-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

L = {"0": "0001101", "1": "0011001", "2": "0010011", "3": "0111101",
     "4": "0100011", "5": "0110001", "6": "0101111", "7": "0111011",
     "8": "0110111", "9": "0001011"}
R = {d: "".join("1" if c == "0" else "0" for c in p) for d, p in L.items()}

def check_digit(payload):
    s = sum(int(payload[i]) * (3 if i % 2 == 0 else 1) for i in range(11))
    return str((10 - s % 10) % 10)

def modules(full):
    return "101" + "".join(L[d] for d in full[:6]) + "01010" \
        + "".join(R[d] for d in full[6:]) + "101"

def decode(mod):
    inv_l = {v: k for k, v in L.items()}
    inv_r = {v: k for k, v in R.items()}
    out = "".join(inv_l[mod[3 + 7 * i: 10 + 7 * i]] for i in range(6))
    out += "".join(inv_r[mod[50 + 7 * i: 57 + 7 * i]] for i in range(6))
    return out

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    payload = re.search(r"PAYLOAD: (\d{11})", block).group(1)
    full = re.search(r"FULL: (\d{12})", block).group(1)
    chk = re.search(r"CHECK: (\d) \(", block).group(1)
    grp = re.search(r"MODULES: ([01 ]+) \(95 modules", block).group(1)
    mod = grp.replace(" ", "")
    assert full == payload + chk, (name, full, payload, chk)
    assert check_digit(payload) == chk, (name, chk)
    assert len(mod) == 95 and mod == modules(full), (name, len(mod))
    assert decode(mod) == full, (name, decode(mod), full)
    CARDS[name] = (payload, full, chk, mod)
print("card menu OK: 4 cards verified in code -",
      ", ".join(f"{k} {v[1]}" for k, v in CARDS.items()),
      "; every check digit recomputed, every 95-module string decoded back")

def audit(full, decoded, printed, guards="OK", scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in decoded or len(decoded) != 12:
        return "UNREADABLE", None, None, None, None
    bars = sum(1 for a, b in zip(decoded, full) if a == b)
    payload_kept = decoded[:11] == full[:11]
    check_valid = len(decoded) == 12 and decoded.isdigit() \
        and check_digit(decoded[:11]) == decoded[11]
    print_match = printed == decoded
    if not payload_kept:
        return "DIGITS WRONG", bars, payload_kept, check_valid, print_match
    if not check_valid:
        return "CHECK WRONG", bars, payload_kept, check_valid, print_match
    if not print_match:
        return "PRINT MISMATCH", bars, payload_kept, check_valid, print_match
    return "BARCODE TRUE", bars, payload_kept, check_valid, print_match

FULL = CARDS["ORCHARD JAM"][1]
assert FULL == "036000291452", FULL
v, bars, kept, valid, pm = audit(FULL, FULL, FULL)
assert (v, bars, kept, valid, pm) == ("BARCODE TRUE", 12, True, True, True), (v, bars)
# payload intact, twelfth digit breaks the check law - the signature split
v, bars, kept, valid, pm = audit(FULL, "036000291453", "036000291453")
assert v == "CHECK WRONG" and kept is True and valid is False and bars == 11, (v, bars, kept, valid)
# a different product's perfectly valid code is still DIGITS WRONG against this card
v, bars, kept, valid, pm = audit(FULL, "841234567897", "841234567897")
assert v == "DIGITS WRONG" and kept is False and valid is True, (v, kept, valid)
# bars exact, print telling a different number - the two-channel verdict
v, bars, kept, valid, pm = audit(FULL, FULL, "036000291458")
assert v == "PRINT MISMATCH" and bars == 12 and pm is False, (v, bars, pm)
# MEADOW SOAP perfect (the leading-zero control card)
v, *_ = audit("012345678905", "012345678905", "012345678905")
assert v == "BARCODE TRUE", v
# an unresolvable group is UNREADABLE before any scoring
v, *_ = audit(FULL, "036000?91452", FULL)
assert v == "UNREADABLE", v
print("auditor classification OK: perfect label BARCODE TRUE; broken check digit CHECK WRONG at kept payload; foreign valid code DIGITS WRONG; print-only drift PRINT MISMATCH; ? UNREADABLE")

GRP = CARDS["ORCHARD JAM"][3]
GRP_SPACED = " ".join([GRP[:3]] + [GRP[3 + 7 * i: 10 + 7 * i] for i in range(6)]
                      + [GRP[45:50]] + [GRP[50 + 7 * i: 57 + 7 * i] for i in range(6)] + [GRP[92:]])
CARD = "\n".join([
    "CARD: ORCHARD JAM",
    "PRODUCT: Orchard Jam (the name printed at the top of the label)",
    "PAYLOAD: 03600029145 (11 digits)",
    "FULL: 036000291452 (12 digits - the payload plus its check digit)",
    "CHECK: 2 (the twelfth digit: 3 times the payload digits in odd positions 1, 3, 5, 7, 9, 11 plus the payload digits in even positions, subtracted from the next multiple of ten)",
    f"MODULES: {GRP_SPACED} (95 modules in order - guard 101, the six left digit patterns, centre 01010, the six right digit patterns, guard 101; 1 is a black bar, 0 is a white space, each digit exactly 7 modules wide)",
    "KEEP: the finished label's bars decode to 036000291452 exactly, the check digit recomputed from the first eleven decoded digits equals the twelfth, and the digits printed under the bars read 036000291452 - bars and print in agreement.",
])
BRIEF = ("One flat, straight-on rectangular white product label: ORCHARD JAM printed in large plain capitals at the top, one single large barcode filling the middle - black vertical bars on white, tall and crisp, "
         "filling most of the label's width - and the digits 0 3 6 0 0 0 2 9 1 4 5 2 printed in plain type in a single row directly under the bars. The barcode must carry the number 036000291452 under the UPC-A law: "
         "95 modules in total (a module is one unit of width); guard 101; the first six digits in the LEFT table (0 is 0001101, 1 is 0011001, 2 is 0010011, 3 is 0111101, 4 is 0100011, 5 is 0110001, 6 is 0101111, 7 is 0111011, 8 is 0110111, 9 is 0001011); "
         "centre 01010; the last six digits in the RIGHT table, the colour-reverse of LEFT (0 is 1110010, 1 is 1100110, 2 is 1101100, 3 is 1000010, 4 is 1011100, 5 is 1001110, 6 is 1010000, 7 is 1000100, 8 is 1001000, 9 is 1110100); guard 101; a white quiet zone at both ends; "
         "the twelfth digit is the check digit of the first eleven. Work each digit through the tables and lay the bars out module by module in exact proportion. No second barcode, no other digits or words, no logos, pictures, people or scenery.")
READ1 = "\n".join([
    "SCENE: COMPLETE",
    "DECODED: 036000291453",
    "PRINTED: 036000291453",
    "GUARDS: OK",
    "DETAIL: one large barcode, guards and centre plainly seen",
])
CHECK1 = "\n".join([
    "DECODED: 036000291453",
    "BARS: 11 of 12",
    "PAYLOAD: KEPT",
    "CHECKDIGIT: BROKEN",
    "PRINT: MATCH",
    "GUARDS: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: CHECK WRONG",
    "DETAIL: the payload decoded intact but the twelfth decoded digit 3 is not the check digit of the first eleven, which is 2.",
])
NOTES = (f"Redraw the whole barcode to the card exactly: modules {GRP_SPACED} - guard, each digit's 7-module group in order, centre, guard; "
         "1 a black bar, 0 a white space, every module the same width; reprint the row under the bars to read 036000291452 and keep the product name ORCHARD JAM.")
READ2 = "\n".join([
    "SCENE: COMPLETE",
    "DECODED: 036000291452",
    "PRINTED: 036000291452",
    "GUARDS: OK",
    "DETAIL: one large barcode, guards and centre plainly seen",
])
CHECK2 = "\n".join([
    "DECODED: 036000291452",
    "BARS: 12 of 12",
    "PAYLOAD: KEPT",
    "CHECKDIGIT: VALID",
    "PRINT: MATCH",
    "GUARDS: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: BARCODE TRUE",
    "DETAIL: the bars decode to the card's 12 digits, the check recomputes to the twelfth, and the print agrees.",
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
        decision({"barcode true": 0.06, "digits wrong": 0.1, "check wrong": 0.7,
                  "print mismatch": 0.08, "unreadable": 0.06}),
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
    assert "BARCODE CARD" in cm0 and "ORCHARD JAM" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "036000291452" in pp and "LEFT table" in pp, "painter prompt must carry the digits and the law"
    assert GRP not in pp and GRP_SPACED not in pp and "MODULES:" not in pp, "painter prompt must NOT carry the card's module string"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "BARCODE CARD" not in rd and GRP_SPACED not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "BARCODE READ" in cm or "DECODED:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "CHECK WRONG" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "check-wrong audit must reach the editor"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert GRP_SPACED[:30] in ep and PNG[:40] in ep, "edit must carry the module-by-module notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "barcode true", "digits wrong", "check wrong",
        "print mismatch", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "check wrong"
    assert "VERDICT: CHECK WRONG" in result.nodes["checker"].out["text"]
    assert "BARS: 12 of 12" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (ORCHARD JAM 036000291452, menu re-verified in code against the UPC-A law) -> blind brief (digits + law only, module string withheld) -> drawn label -> blind bar decode -> barcode audit (CHECK WRONG, payload kept, check broken) -> gated editor module-by-module redraw -> Muse Edit -> blind re-decode -> re-audit (BARCODE TRUE), verdict kept as side output")
finally:
    mock.stop()
