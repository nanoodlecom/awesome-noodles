#!/usr/bin/env python3
"""Offline mock-run validation for dewey-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four shelves,
each BOOK list re-sorted with exact Decimal arithmetic and matched against the
carded ORDER, each SCRAMBLE checked as a true permutation that is not the order,
and each TRAP PAIR checked adjacent in the true order. The auditor's
classification (SHELVED TRUE / DECIMAL TRAP / ORDER WRONG / SET WRONG /
UNSHELVED) is exercised on canned reads, including the signature splits: the
09-against-1 trap and the length trap both classify DECIMAL TRAP, a non-trap
swap is ORDER WRONG, a foreign book is SET WRONG, and the COUNTRY cross-hundred
trap (635.02 filed before 634.9) is DECIMAL TRAP. Canned round 1: KITCHEN read
back perfectly shelved, so the gated editor must demand a verbatim copy;
round 2 re-audits SHELVED TRUE."""
import json
import os
import re
import sys
from decimal import Decimal
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
sys.path.insert(0, os.path.expanduser("~/workspace/nanoodle-dev/nanoodle-py/src"))
sys.path.insert(0, os.path.expanduser("~/workspace/nanoodle-dev/nanoodle-py"))
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

HERE = os.path.dirname(os.path.abspath(__file__))
GRAPH_PATH = os.path.join(HERE, "graphs/dewey-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"SHELF: (.+)", block).group(1).strip()
    books = [(num, title) for _, num, title, _c in
             re.findall(r"BOOK (\d): ([\d.]+) ([A-Z]+) - (.+?) spine", block)]
    assert [int(i) for i, *_ in re.findall(r"BOOK (\d):", block)] == [1, 2, 3, 4, 5, 6], name
    order = re.search(r"ORDER: ([\d., ]+) \(", block).group(1).split(", ")
    assert order == [b[0] for b in books], (name, order)
    assert [Decimal(n) for n in order] == sorted(Decimal(n) for n in order), name
    assert len(set(order)) == 6, name
    scramble = re.findall(r"([\d.]+) [A-Z]+", re.search(r"SCRAMBLE: (.+?) \(", block).group(1))
    assert sorted(scramble) == sorted(order) and scramble != order, name
    traps = re.findall(r"([\d.]+) before ([\d.]+)", re.search(r"TRAP PAIRS: (.+?) \(", block).group(1))
    assert len(traps) == 2, (name, traps)
    for a, b in traps:
        assert order.index(b) == order.index(a) + 1, (name, a, b)
    CARDS[name] = {"books": books, "order": order, "traps": traps}
print("card menu OK: 4 shelves verified in code -",
      ", ".join(f"{k} {' < '.join(v['order'])}" for k, v in CARDS.items()))

def audit(card, read, scene="COMPLETE", count=6):
    """read: list of (number, title) in read order. Mirrors the checker prompt."""
    if scene != "COMPLETE" or count != 6 or any("?" in n or "?" in t for n, t in read) or len(read) != 6:
        return "UNSHELVED", None
    card_set = set(card["books"])
    seen, setn = set(), 0
    for item in read:
        if item in card_set and item not in seen:
            setn += 1
            seen.add(item)
    if setn < 6:
        return "SET WRONG", setn
    nums = [n for n, _ in read]
    inv = [(nums[i], nums[i + 1]) for i in range(5) if not Decimal(nums[i]) < Decimal(nums[i + 1])]
    if not inv:
        return "SHELVED TRUE", 5
    trap_set = set(card["traps"])
    if all((b, a) in trap_set for a, b in inv):
        return "DECIMAL TRAP", 5 - len(inv)
    return "ORDER WRONG", 5 - len(inv)

K = CARDS["KITCHEN"]
srt = list(K["books"])
v, _ = audit(K, srt)
assert v == "SHELVED TRUE", v
# the 09-against-1 trap: 641.1 shelved before 641.09
r = srt[:]; r[0], r[1] = r[1], r[0]
v, _ = audit(K, r); assert v == "DECIMAL TRAP", v
# the length trap: 641.508 shelved before 641.5
r = srt[:]; r[3], r[4] = r[4], r[3]
v, _ = audit(K, r); assert v == "DECIMAL TRAP", v
# a non-trap swap is ORDER WRONG
r = srt[:]; r[2], r[3] = r[3], r[2]
v, _ = audit(K, r); assert v == "ORDER WRONG", v
# a foreign book is SET WRONG whatever the order
r = srt[:]; r[5] = ("999.9", "EPICS")
v, _ = audit(K, r); assert v == "SET WRONG", v
# an unreadable spine is UNSHELVED before any scoring
r = srt[:]; r[2] = ("?", "PASTRY")
v, _ = audit(K, r); assert v == "UNSHELVED", v
# the COUNTRY cross-hundred trap: 635.02 filed before 634.9
C = CARDS["COUNTRY"]; r = list(C["books"]); r[0], r[1] = r[1], r[0]
v, _ = audit(C, r); assert v == "DECIMAL TRAP", v
print("auditor classification OK: perfect shelf SHELVED TRUE; both KITCHEN trap shapes and the COUNTRY cross-hundred trap are DECIMAL TRAP; a non-trap swap is ORDER WRONG; a foreign book is SET WRONG; ? is UNSHELVED")

CARD = re.search(r"1\. KITCHEN\n(.+?)\n2\. COUNTRY", DIRECTOR_SYS, re.S).group(1)
BRIEF = ("One straight-on, warmly lit illustration of a single wooden library shelf with exactly six tall hardback books "
         "standing upright in one row, spines facing the camera, large and legible, nothing else on the shelf. The six books, "
         "in the order they are handed to you, are: 641.5 SUPPERS with a navy blue spine, 641.09 BROTHS with a deep crimson "
         "spine, 641.59 DESSERTS with a plum purple spine, 641.1 SAUCES with a cream spine, 641.508 FEASTS with a mustard "
         "gold spine, and 641.42 PASTRY with a sage green spine. Shelve them left to right in ascending call number: compare "
         "the whole number first, then the part after the point as a decimal fraction - for example 12.09 stands before 12.1 "
         "because nine hundredths is less than one tenth, and 12.5 stands before 12.508. Print each call number near the top "
         "of its spine exactly as given and its title in large capital letters running down the spine. No seventh book, no "
         "bookends, no plants, no extra text, no people.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "COUNT: 6",
    "SPINE 1: 641.09 / BROTHS / deep crimson",
    "SPINE 2: 641.1 / SAUCES / cream",
    "SPINE 3: 641.42 / PASTRY / sage green",
    "SPINE 4: 641.5 / SUPPERS / navy blue",
    "SPINE 5: 641.508 / FEASTS / mustard gold",
    "SPINE 6: 641.59 / DESSERTS / plum purple",
    "DETAIL: six upright hardbacks on one wooden shelf, numbers ascending left to right",
])
CHECK = "\n".join([
    "SET: 6 of 6",
    "PAIRS: 5 of 5",
    "INVERSIONS: NONE",
    "TRAP: NONE",
    "CONTROL: KEPT",
    "ORDER READ: 641.09, 641.1, 641.42, 641.5, 641.508, 641.59",
    "SCENE: COMPLETE",
    "VERDICT: SHELVED TRUE",
    "DETAIL: all six carded books present and every adjacent pair ascending as exact decimals.",
])
NOTES = ("Reproduce this bookshelf exactly, unchanged - same six books in the same order, "
         "with the same spine colours, call numbers and titles, no added or removed details and no other changes.")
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
        decision({"shelved true": 0.7, "decimal trap": 0.1, "order wrong": 0.1, "shelf unreadable": 0.1}),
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
    assert "SHELF CARD" in cm0 and "KITCHEN" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "641.508 FEASTS" in pp and "12.09 stands before 12.1" in pp, "painter prompt must carry the scrambled books and the decimal law"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "SHELF CARD" not in rd and "KITCHEN" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "SPINE READ" in cm and "641.09 / BROTHS" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "SHELF AUDIT" in ed and "SHELVED TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "shelved-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this bookshelf exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "shelved true", "decimal trap", "order wrong", "shelf unreadable"], q
    assert result.nodes["audit"].out["text"] == "shelved true"
    assert "VERDICT: SHELVED TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: SHELVED TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (KITCHEN order re-verified as exact decimals in code) -> scramble + law brief (sorted order never stated) -> painted shelf -> blind spine read -> shelf audit (SHELVED TRUE, sortedness re-derived from the read alone) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (SHELVED TRUE), verdict kept as side output")
finally:
    mock.stop()
