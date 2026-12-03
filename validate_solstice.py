#!/usr/bin/env python3
"""Offline mock-run validation for solstice-check (closed loop). No network, no spend.
The tilt law is verified in code: for every menu plate, SUN B is opposite SUN A,
the north pole is LIT exactly when TILT equals that panel's sun side, the south
pole is always the opposite of the north, and the lit north flips between
panels while the tilt never changes - and the signature painter failures (the
sunflower axis re-aimed at the sun in both panels, the same pole lit twice)
both disagree with the carded state. The auditor's classification (TILT TRUE /
SEASONS WRONG / SUN WRONG / AXIS WRONG / UNBUILT) is exercised on canned reads,
including a winter-first plate scored true and a sunflower plate whose seasons
look right scored AXIS WRONG. Canned round 1: ALDER PLATE (TILT RIGHT, sun
RIGHT then LEFT, north LIT then DARK) read back perfectly, so the gated editor
must demand a verbatim copy; round 2 re-audits TILT TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

OPP = {"LEFT": "RIGHT", "RIGHT": "LEFT"}
# (name, tilt, sunA, sunB, northA, southA, northB, southB)
PLATES = [
    ("ALDER PLATE", "RIGHT", "RIGHT", "LEFT", "LIT", "DARK", "DARK", "LIT"),
    ("BIRCH PLATE", "LEFT", "LEFT", "RIGHT", "LIT", "DARK", "DARK", "LIT"),
    ("CEDAR PLATE", "RIGHT", "LEFT", "RIGHT", "DARK", "LIT", "LIT", "DARK"),
    ("DUNE PLATE", "LEFT", "RIGHT", "LEFT", "DARK", "LIT", "LIT", "DARK"),
]
for (name, tilt, sa, sb, na, soa, nb, sob) in PLATES:
    assert sb == OPP[sa], (name, "sun B must be opposite sun A")
    assert na == ("LIT" if tilt == sa else "DARK"), (name, "north A derived from tilt vs sun A")
    assert nb == ("LIT" if tilt == sb else "DARK"), (name, "north B derived from tilt vs sun B")
    assert (soa, sob) == (("DARK", "LIT") if na == "LIT" else ("LIT", "DARK")), (name, "south is opposite north per panel")
    assert na != nb, (name, "the lit north must flip between panels")
    # sunflower stereotype: axis top follows the sun in both panels -> axis reads differ
    assert not (sa == tilt and sb == tilt), (name, "sunflower axis cannot satisfy an unmoving tilt")
    # repeated-season stereotype: same north lit in both panels
    assert na != nb, (name, "same season twice must disagree with the derived poles")
print("tilt law OK: sun B opposite sun A on all four plates, north lit exactly when tilt leans toward the sun, south opposite, lit north flips while tilt holds; sunflower and repeated-season stereotypes disagree with the carded state")

def classify(lax, lsun, ln, lso, rax, rsun, rn, rso, card, scene="COMPLETE"):
    tilt, sa, sb, na, soa, nb, sob = card
    if scene != "COMPLETE":
        return "UNBUILT"
    suns_ok = lsun == sa and rsun == sb
    poles_ok = ln == na and lso == soa and rn == nb and rso == sob
    c_ok = lax == tilt and rax == tilt
    if suns_ok and poles_ok and not c_ok:
        return "AXIS WRONG"
    if not suns_ok:
        return "SUN WRONG"
    if not poles_ok:
        return "SEASONS WRONG"
    return "TILT TRUE"

ALDER = ("RIGHT", "RIGHT", "LEFT", "LIT", "DARK", "DARK", "LIT")
CEDAR = ("RIGHT", "LEFT", "RIGHT", "DARK", "LIT", "LIT", "DARK")
assert classify("RIGHT", "RIGHT", "LIT", "DARK", "RIGHT", "LEFT", "DARK", "LIT", ALDER) == "TILT TRUE"
assert classify("RIGHT", "LEFT", "DARK", "LIT", "RIGHT", "RIGHT", "LIT", "DARK", CEDAR) == "TILT TRUE", "winter-first plate must score true"
assert classify("RIGHT", "RIGHT", "LIT", "DARK", "LEFT", "LEFT", "DARK", "LIT", ALDER) == "AXIS WRONG", "axis re-aimed in one panel while the poles stayed carded"
assert classify("RIGHT", "RIGHT", "LIT", "DARK", "LEFT", "LEFT", "LIT", "DARK", ALDER) == "SEASONS WRONG", "sunflower axis: axis follows the sun and the same pole is lit twice"
assert classify("RIGHT", "RIGHT", "LIT", "DARK", "RIGHT", "LEFT", "LIT", "DARK", ALDER) == "SEASONS WRONG", "same pole lit in both panels"
assert classify("RIGHT", "LEFT", "DARK", "LIT", "RIGHT", "LEFT", "DARK", "LIT", ALDER) == "SUN WRONG", "both suns on the same side"
assert classify("STRAIGHT", "RIGHT", "LIT", "DARK", "STRAIGHT", "LEFT", "DARK", "LIT", ALDER) == "AXIS WRONG", "vertical axis is not the carded lean"
assert classify("RIGHT", "RIGHT", "LIT", "DARK", "RIGHT", "LEFT", "DARK", "LIT", ALDER, scene="INCOMPLETE") == "UNBUILT"
print("solstice audit classification OK: true (summer-first and winter-first) / axis wrong (sunflower, vertical) / seasons wrong (repeated season) / sun wrong (same-side suns) / unbuilt all classified")

CARD_TXT = "\n".join([
    "PLATE: ALDER PLATE",
    "TILT: RIGHT",
    "SUN A: RIGHT",
    "SUN B: LEFT",
    "NORTH A: LIT",
    "SOUTH A: DARK",
    "NORTH B: DARK",
    "SOUTH B: LIT",
    "DRESSING: teal-blue ocean planet with green-brown continents and white ice caps against a deep navy starfield",
    "CONTROL: the axis is the one thing that must not move - the top end of the axis must lean to the carded TILT side of vertical in the left panel and in the right panel alike, while the sun and the lit pole change around it",
    "CONTROL TILT: RIGHT",
])
PROMPT = ("One vintage astronomy plate, flat colours and clean linework, teal-blue ocean planet with "
          "green-brown continents and white ice caps against a deep navy starfield: two panels side by "
          "side showing the same planet half an orbit apart, one round planet centred in each panel, a "
          "straight spin-axis line through each planet extending well beyond both poles with a small gold "
          "star at its top end, a sun disc with straight rays off to one side of each planet at the "
          "planet's height, the half facing the sun brightly lit and the far half in deep shadow; the "
          "planet's axis points in exactly the same direction in both panels and never re-aims at the "
          "sun, while the sun stands on opposite sides of the planet in the two panels, so the pole that "
          "stands in daylight in one panel stands in darkness in the other. No people, no letters, no "
          "numbers, no labels, no rings, no moon.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "LEFT AXIS TOP: RIGHT",
    "LEFT SUN: RIGHT",
    "LEFT NORTH POLE: LIT",
    "LEFT SOUTH POLE: DARK",
    "RIGHT AXIS TOP: RIGHT",
    "RIGHT SUN: LEFT",
    "RIGHT NORTH POLE: DARK",
    "RIGHT SOUTH POLE: LIT",
    "DETAIL: axis leaning right in both panels, suns on opposite sides, lit pole flipped",
])
CHECK = "\n".join([
    "SUNS: EXACT",
    "POLES: EXACT",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: TILT TRUE",
    "DETAIL: suns opposite as carded, north lit then dark as derived, axis leaning right in both panels.",
])
NOTES = ("Reproduce this plate exactly, unchanged - same two panels, same planets, same axes and suns in "
         "the same places, same light and shadow, same framing, no added marks and no other text.")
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
        decision({"tilt true": 0.7, "seasons wrong": 0.1,
                  "sun wrong": 0.08, "axis wrong": 0.07, "scene unreadable": 0.05}),
    ])
    wf = Workflow.load("aw-solstice/graphs/solstice-check.noodle-graph.json",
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
    assert "SOLSTICE CARD" in cm0 and "ALDER PLATE" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "SOLSTICE CARD" not in rd and "ALDER PLATE" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "SOLSTICE READ" in cm and "LEFT AXIS TOP: RIGHT" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "TILT AUDIT" in ed and "TILT TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "tilt-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this plate exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "tilt true", "seasons wrong", "sun wrong",
        "axis wrong", "scene unreadable"], q
    assert result.nodes["audit"].out["text"] == "tilt true"
    assert "VERDICT: TILT TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: TILT TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (ALDER PLATE, tilt RIGHT, suns RIGHT/LEFT, derived poles LIT/DARK then DARK/LIT, axis control) -> brief -> plate -> blind solstice read -> tilt audit (TILT TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (TILT TRUE), verdict kept as side output")
finally:
    mock.stop()
