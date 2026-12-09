#!/usr/bin/env python3
"""Offline mock-run validation for alphametic-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each enumerated exhaustively - every lawful assignment of its equation is
counted by brute force (same letter same digit, different letters different
digits, no leading zero, sum true) and matched against the card's stated
SOLUTIONS count; the card's reference SOLUTION is checked to satisfy the law
and to produce exactly the card's DIGITS line. The auditor's classification
(SUM TRUE / SUM FALSE / MAPPING BROKEN / LEADING ZERO / EQUATION WRONG /
UNREADABLE, precedence UNREADABLE > EQUATION WRONG > MAPPING BROKEN >
LEADING ZERO > SUM FALSE > SUM TRUE) is exercised on canned reads, including
the no-answer-key proof: an ALTERNATIVE lawful COUNTER assignment
(271 + 271 = 542) also scores SUM TRUE. Canned round 1: COUNTER read back
with the reference assignment, so the gated editor must demand a verbatim
copy; round 2 re-audits SUM TRUE. The painter brief is asserted blind to the
answer in the strongest form: it carries the letter equation and the law and
no digit character anywhere, no assignment and no card name."""
import itertools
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
GRAPH_PATH = os.path.join(HERE, "graphs/alphametic-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def words_of(eq):
    left, right = eq.split(" = ")
    return left.split(" + ") + [right]

def value(word, m):
    v = 0
    for ch in word:
        v = v * 10 + m[ch]
    return v

def all_solutions(eq):
    ws = words_of(eq)
    letters = sorted(set("".join(ws)))
    leading = {w[0] for w in ws}
    out = []
    for p in itertools.permutations(range(10), len(letters)):
        m = dict(zip(letters, p))
        if any(m[l] == 0 for l in leading):
            continue
        if value(ws[0], m) + value(ws[1], m) == value(ws[2], m):
            out.append(m)
    return out

def apply(eq, m):
    return "".join(str(m[ch]) if ch.isalpha() else ch for ch in eq)

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    eq = re.search(r"EQUATION: (.+)", block).group(1).strip()
    sol_txt = re.search(r"SOLUTION: ([A-Z]=\d+(?:, [A-Z]=\d+)*)", block).group(1)
    m = dict((kv[0], int(kv[2])) for kv in sol_txt.split(", "))
    digits = re.search(r"DIGITS: ([\d + =]+?) \(", block).group(1)
    count = int(re.search(r"SOLUTIONS: (\d+)", block).group(1))
    sols = all_solutions(eq)
    assert len(sols) == count, (name, len(sols), count)
    assert m in sols, (name, m)
    assert apply(eq, m) == digits, (name, apply(eq, m), digits)
    ws = words_of(eq)
    assert ws[0] == ws[1], (name, ws)  # every card is a doubling equation
    CARDS[name] = (eq, m, digits, count)
print("card menu OK: 4 cards enumerated in code -",
      ", ".join(f"{k} {v[0]} has {v[3]} solution(s), reference {v[2]}" for k, v in CARDS.items()))

def audit(eq, letters_line, digits_line, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in letters_line or "?" in digits_line:
        return "UNREADABLE"
    if letters_line != eq:
        return "EQUATION WRONG"
    lw = words_of(letters_line)
    try:
        dw = words_of(digits_line)
    except Exception:
        return "MAPPING BROKEN"
    if [len(w) for w in lw] != [len(w) for w in dw] or not all(w.isdigit() for w in dw):
        return "MAPPING BROKEN"
    m, rev, clash = {}, {}, False
    for lword, dword in zip(lw, dw):
        for l, d in zip(lword, dword):
            d = int(d)
            if m.get(l, d) != d or rev.get(d, l) != l:
                clash = True
            m[l] = d
            rev[d] = l
    if clash:
        return "MAPPING BROKEN"
    if any(m[w[0]] == 0 for w in lw):
        return "LEADING ZERO"
    nums = [int(w) for w in dw]
    return "SUM TRUE" if nums[0] + nums[1] == nums[2] else "SUM FALSE"

EQ = CARDS["COUNTER"][0]
assert audit(EQ, EQ, "231 + 231 = 462") == "SUM TRUE"
# no answer key: an alternative lawful COUNTER assignment also passes
assert audit(EQ, EQ, "271 + 271 = 542") == "SUM TRUE", audit(EQ, EQ, "271 + 271 = 542")
# SPARK's unique solution passes, and its O=0 is lawful mid-word
assert audit(CARDS["SPARK"][0], CARDS["SPARK"][0], "50 + 50 = 100") == "SUM TRUE"
# lawful mapping, wrong arithmetic -> SUM FALSE (231 + 231 is 462, not 452)
assert audit(EQ, EQ, "231 + 231 = 452") == "SUM FALSE"
# T takes O's digit 2 in the result -> MAPPING BROKEN
assert audit(EQ, EQ, "231 + 231 = 262") == "MAPPING BROKEN"
# N takes two digits across the two addends -> MAPPING BROKEN
assert audit(EQ, EQ, "231 + 241 = 472") == "MAPPING BROKEN"
# COLONY with A=0 leading, mapping otherwise lawful and distinct -> LEADING ZERO (outranks the false sum)
assert audit(CARDS["COLONY"][0], CARDS["COLONY"][0], "012 + 012 = 3455") == "LEADING ZERO"
# wrong letter line -> EQUATION WRONG, outranking everything below it
assert audit(EQ, "ONE + ONE = TOW", "231 + 231 = 462") == "EQUATION WRONG"
# a ? anywhere -> UNREADABLE before any scoring
assert audit(EQ, EQ, "231 + 231 = 46?") == "UNREADABLE"
assert audit(EQ, EQ, "231 + 231 = 462", scene="INCOMPLETE") == "UNREADABLE"
print("auditor classification OK: reference and alternative assignments both SUM TRUE (no answer key); a lawful mapping with wrong arithmetic is SUM FALSE; a shared digit and a two-digit letter are MAPPING BROKEN; a leading zero is LEADING ZERO; a wrong letter line is EQUATION WRONG; ? is UNREADABLE")

CARD = "\n".join([
    "CARD: COUNTER",
    "EQUATION: ONE + ONE = TWO",
    "LETTERS: E, N, O, T, W (5 distinct letters)",
    "SOLUTION: E=1, N=3, O=2, T=4, W=6 (one lawful assignment - a proof this card can be solved, not the only one unless the count below is 1)",
    "DIGITS: 231 + 231 = 462 (the reference digit equation under that assignment)",
    "SOLUTIONS: 16 (sixteen lawful assignments)",
    "KEEP: the poster carries the equation ONE + ONE = TWO in letters on its top line and one lawful digit assignment of it, adding up exactly, on its bottom line.",
])
BRIEF = ("One flat, straight-on, arithmetic poster on a plain pale backdrop: exactly two horizontal lines of large bold dark characters and nothing "
         "else. The top line reads, in large capital letters, ONE + ONE = TWO, with its plus and equals signs. Directly beneath it, aligned in the "
         "same columns, paint the same equation shape in digits: the same word lengths in the same order, the plus and equals signs in the same "
         "places, each digit in the column of the letter it stands for. The law: every letter stands for exactly one digit and the same letter "
         "always means the same digit wherever it appears; two different letters never share the same digit; no word in the equation may begin "
         "with the digit zero; and the digit equation must be arithmetically true - the first number plus the second number equals the third "
         "number. Solve the equation yourself under that law and paint the digit line of the assignment you find. No words, letters or numbers "
         "beyond the two equation lines, no people or scenery, no photograph or shading.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "LETTERS: ONE + ONE = TWO",
    "DIGITS: 231 + 231 = 462",
    "DETAIL: two lines, the letter equation above its digit equation",
])
CHECK = "\n".join([
    "EQUATION: KEPT",
    "SHAPE: MATCH",
    "MAPPING: O=2, N=3, E=1, T=4, W=6",
    "CLASHES: NONE",
    "LEADING: KEPT",
    "SUM: 231 + 231 = 462",
    "ARITHMETIC: TRUE",
    "SCENE: COMPLETE",
    "VERDICT: SUM TRUE",
    "DETAIL: every letter holds one digit, no digit is shared, no word starts with zero and the sum adds up.",
])
NOTES = ("Reproduce this arithmetic poster exactly, unchanged - same letter line and same digit line in the same places, "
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
        decision({"sum true": 0.7, "sum false": 0.1, "mapping broken": 0.08,
                  "leading zero": 0.05, "equation wrong": 0.04, "unreadable": 0.03}),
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
    assert "ALPHAMETIC CARD" in cm0 and "COUNTER" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "ONE + ONE = TWO" in pp, "painter prompt must carry the letter equation"
    assert "same digit" in pp, "painter prompt must carry the assignment law"
    prompt_text = mock.requests_to("/v1/images/generations")[0].json.get("prompt", "")
    assert prompt_text and not re.search(r"\d", prompt_text), "painter prompt text must NOT carry any digit at all"
    for name in CARDS:
        assert not re.search(rf"\b{name}\b", pp), f"painter prompt must NOT carry the card name {name}"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "ALPHAMETIC CARD" not in rd and "COUNTER" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "ALPHAMETIC READ" in cm or "DIGITS:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "SUM TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "sum-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this arithmetic poster exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "sum true", "sum false", "mapping broken",
        "leading zero", "equation wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "sum true"
    assert "VERDICT: SUM TRUE" in result.nodes["checker"].out["text"]
    assert "SUM: 231 + 231 = 462" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (COUNTER ONE + ONE = TWO, 16 solutions enumerated in code) -> blind brief (letter equation + law only, no digit anywhere) -> painted poster -> blind two-line read -> alphametic audit (SUM TRUE, equation/mapping/clashes/leading/arithmetic scored, no answer key) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (SUM TRUE), verdict kept as side output")
finally:
    mock.stop()
