#!/usr/bin/env python3
"""Offline mock-run validation for abacus-check (closed loop). No network, no spend.
The soroban law is verified in code: for every menu sum, the bead states derived
from the sum's digits decode back to exactly that sum, the carry columns are the
columns where column addition passes nine, and the no-carry number is the
per-column remainder sum with every carry forgotten. The signature painter
failures (a dropped carry, one heaven bead flipped, one earth bead off, the
cleared thousands rod set) each land in a different audit class. The auditor's
classification (ABACUS TRUE / CARRY DROPPED / FIVE SLIP / DIGIT WRONG /
CONTROL WRONG / UNBUILT) is exercised on canned reads. Canned round 1:
MAPLE SUM read back perfectly, so the gated editor must demand a verbatim
copy; round 2 re-audits ABACUS TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

def beads(d):
    return (d >= 5, d - 5 if d >= 5 else d)

def digit(heaven_down, earth):
    return (5 if heaven_down else 0) + earth

def no_carry(a, b):
    n, place = 0, 1
    while a or b:
        n += ((a % 10 + b % 10) % 10) * place
        a //= 10; b //= 10; place *= 10
    return n

def carry_cols(a, b):
    out, carry = [], 0
    for i in range(3):
        if (a // 10**i) % 10 + (b // 10**i) % 10 + carry >= 10:
            out.append(i); carry = 1
        else:
            carry = 0
    return out

# (poster, A, B, sum, carry columns 0=ones, no-carry number)
SUMS = [
    ("MAPLE SUM", 247, 386, 633, [0, 1], 523),
    ("HARBOUR SUM", 458, 274, 732, [0, 1], 622),
    ("VELVET SUM", 189, 452, 641, [0, 1], 531),
    ("COPPER SUM", 526, 149, 675, [0], 665),
]
for (poster, a, b, s, cc, nc) in SUMS:
    assert a + b == s, poster
    assert carry_cols(a, b) == cc, (poster, "carry columns")
    assert no_carry(a, b) == nc, (poster, "no-carry number")
    digits = [int(c) for c in f"{s:04d}"]
    back = sum(digit(*beads(d)) * 10**(3 - i) for i, d in enumerate(digits))
    assert back == s, (poster, "bead states must decode back to the sum")
    assert digits[0] == 0, (poster, "thousands control rod must be carded cleared")
print("soroban law OK: bead states decode back to the sum on all four sums, carry columns and no-carry numbers verified, thousands rod carded 0 on all four")

def classify(read_digits, card, scene="COMPLETE"):
    (_poster, _a, _b, s, _cc, nc) = card
    if scene != "COMPLETE" or any(d is None for d in read_digits):
        return "UNBUILT"
    number = sum(d * 10**(3 - i) for i, d in enumerate(read_digits))
    card_digits = [int(c) for c in f"{s:04d}"]
    if read_digits[0] != 0:
        return "CONTROL WRONG"
    if number == nc and nc != s:
        return "CARRY DROPPED"
    if number != s:
        diffs = [(r, c) for r, c in zip(read_digits[1:], card_digits[1:]) if r != c]
        if len(diffs) == 1 and abs(diffs[0][0] - diffs[0][1]) == 5:
            return "FIVE SLIP"
        return "DIGIT WRONG"
    return "ABACUS TRUE"

M = SUMS[0]
D = [int(c) for c in f"{M[3]:04d}"]
assert classify(D, M) == "ABACUS TRUE"
assert classify([0, 5, 2, 3], M) == "CARRY DROPPED", "the no-carry number must headline as a dropped carry"
C = SUMS[3]
assert classify([0, 6, 6, 5], C) == "CARRY DROPPED", "a single dropped carry still headlines as carry dropped"
bad = list(D); bad[1] = 1
assert classify(bad, M) == "FIVE SLIP", "hundreds heaven bead flipped: 6 -> 1, off by exactly five"
bad = list(D); bad[3] = 8
assert classify(bad, M) == "FIVE SLIP", "ones heaven bead wrongly set: 3 -> 8, off by exactly five"
bad = list(D); bad[2] = 4
assert classify(bad, M) == "DIGIT WRONG", "one earth bead too many on tens: 3 -> 4"
bad = list(D); bad[0] = 1
assert classify(bad, M) == "CONTROL WRONG", "the cleared thousands rod was set"
assert classify(D, M, scene="INCOMPLETE") == "UNBUILT"
bad = list(D); bad[2] = None
assert classify(bad, M) == "UNBUILT", "an undecodable rod is unbuilt"
print("abacus audit classification OK: true / carry dropped (double and single) / five slip (heaven off, heaven on) / digit wrong / control wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: MAPLE SUM",
    "ADDENDS: 247 + 386",
    "SUM: 633",
    "THOUSANDS: 0 (HEAVEN UP, EARTH 0)",
    "HUNDREDS: 6 (HEAVEN DOWN, EARTH 1)",
    "TENS: 3 (HEAVEN UP, EARTH 3)",
    "ONES: 3 (HEAVEN UP, EARTH 3)",
    "CARRY: ones and tens column(s) each carry 1 into the next rod",
    "NO-CARRY: 523 (the number the frame would show if every carry were dropped)",
    "CONTROL: the thousands rod - no menu sum reaches it, so it must stand cleared: heaven bead up away from the beam and no earth bead at the beam",
    "CONTROL STATE: CLEARED",
    "DRESSING: dark walnut frame and amber beads on a cream background",
])
PROMPT = ("One flat, straight-on, diagram-style soroban in a dark walnut frame with amber beads on a cream "
          "background, filling the frame: one rectangular frame, one thick horizontal beam across the upper "
          "third, exactly four vertical rods, and on every rod exactly one wide lozenge bead above the beam "
          "and exactly four wide lozenge beads below it; a bead counts only when it touches the beam - the "
          "heaven bead above the beam is worth 5 and counts when slid down against the beam, each earth bead "
          "below the beam is worth 1 and counts when slid up against the beam, the counting earth beads "
          "forming one unbroken stack against the beam and the rest parked together at the bottom of the "
          "rod; the rods stand thousands, hundreds, tens, ones from left to right; the frame must be set to "
          "show the total of 247 plus 386. No numbers, letters, words or labels anywhere; no hands, fingers "
          "or people; no extra rods or beads; no second frame.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "THOUSANDS: HEAVEN UP, EARTH 0",
    "HUNDREDS: HEAVEN DOWN, EARTH 1",
    "TENS: HEAVEN UP, EARTH 3",
    "ONES: HEAVEN UP, EARTH 3",
    "DETAIL: walnut soroban, four rods, hundreds heaven bead at the beam, earth stacks of one, three and three",
])
CHECK = "\n".join([
    "RODS: 4 of 4",
    "NUMBER: 633",
    "SUM: EXACT",
    "CARRY: HELD",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: ABACUS TRUE",
    "DETAIL: every rod as carded, decoded 633 is exactly 247 + 386 with both carries, thousands rod cleared.",
])
NOTES = ("Reproduce this soroban exactly, unchanged - same frame, same beam, same rods, same beads in the "
         "same positions on every rod, same colours, no added beads and no other marks.")
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD_TXT), chat_response(PROMPT), chat_response(READ),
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
        decision({"abacus true": 0.7, "carry dropped": 0.1,
                  "five slip": 0.08, "digit wrong": 0.05,
                  "control wrong": 0.04, "diagram unreadable": 0.03}),
    ])
    wf = Workflow.load("aw-abacus/graphs/abacus-check.noodle-graph.json",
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
    assert "ABACUS CARD" in cm0 and "MAPLE SUM" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "ABACUS CARD" not in rd and "MAPLE SUM" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "ABACUS READ" in cm and "HUNDREDS: HEAVEN DOWN" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "ABACUS AUDIT" in ed and "ABACUS TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "abacus-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this soroban exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "abacus true", "carry dropped", "five slip",
        "digit wrong", "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "abacus true"
    assert "VERDICT: ABACUS TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: ABACUS TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (MAPLE SUM, 247 + 386 = 633, rods 0/6/3/3, carries ones+tens, no-carry 523, cleared control) -> brief -> frame -> blind abacus read -> abacus audit (ABACUS TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (ABACUS TRUE), verdict kept as side output")
finally:
    mock.stop()
