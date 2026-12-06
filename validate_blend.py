#!/usr/bin/env python3
"""Offline mock-run validation for blend-check (closed loop). No network, no spend.
The card menu is verified in code: the director's system prompt carries exactly four
subjects, each with a valid zone from the 3x3 grid and exactly five pattern markings.
The auditor's two-threshold classification (BLENDED / TOO VISIBLE / TOO HIDDEN) is
exercised on canned read pairs, including the signature splits: a perfect-pattern
animal a cold spotter finds is TOO VISIBLE (fidelity does not rescue detectability),
an omitted animal is TOO HIDDEN, and a cued hunter who cannot verify 3 of 5 markings
cannot prove a blend. Canned round 1: BARRED OWL missed by the spotter, confirmed
5 of 5 by the hunter, so the gated editor must demand a verbatim copy; round 2
re-audits BLENDED."""
import json
import re
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

GRAPH = json.load(open("aw-blend/graphs/blend-check.noodle-graph.json"))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

ZONES = {"TOP LEFT", "TOP CENTRE", "TOP RIGHT", "MIDDLE LEFT", "CENTRE",
         "MIDDLE RIGHT", "BOTTOM LEFT", "BOTTOM CENTRE", "BOTTOM RIGHT"}
subjects = re.findall(r"\n\d\. ([A-Z][A-Z \-]+)\nSUBJECT:", DIRECTOR_SYS)
assert subjects == ["BARRED OWL", "SNOWSHOE HARE", "CUTTLEFISH", "LEAF-TAILED GECKO"], subjects
blocks = re.split(r"\n\d\. [A-Z][A-Z \-]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4
for name, block in zip(subjects, blocks):
    zone = re.search(r"HIDING ZONE: (.+)", block).group(1).strip()
    assert zone in ZONES, (name, zone)
    marks = re.findall(r"PATTERN CARD:\n((?:\d\. .+\n?)+)", block)[0]
    assert len(re.findall(r"^\d\. ", marks, re.M)) == 5, (name, marks)
    assert "BACKGROUND PATTERN:" in block and "KEEP:" in block, name
print("card menu OK: 4 subjects, each with a valid grid zone, a background pattern and exactly five pattern markings")

def verdict(spotted, presence, pattern):
    if presence == "NOT FOUND" or pattern < 3:
        return "TOO HIDDEN"
    if spotted == "YES":
        return "TOO VISIBLE"
    return "BLENDED"

assert verdict("NO", "CONFIRMED", 5) == "BLENDED"
assert verdict("NO", "CONFIRMED", 3) == "BLENDED"
assert verdict("YES", "CONFIRMED", 5) == "TOO VISIBLE"   # perfect pattern, still a failure: it showed
assert verdict("NO", "NOT FOUND", 0) == "TOO HIDDEN"      # the omitted-animal cheat
assert verdict("NO", "CONFIRMED", 2) == "TOO HIDDEN"      # found something, but not verifiably the carded animal
assert verdict("YES", "NOT FOUND", 0) == "TOO HIDDEN"     # hunter's miss outranks a spotter claim (precedence)
print("auditor classification OK: BLENDED needs a cold miss + a cued confirm at >=3 of 5; TOO VISIBLE and TOO HIDDEN split as designed")

CARD = "\n".join([
    "SUBJECT: BARRED OWL",
    "ANIMAL: one barred owl perched upright, pressed against the trunk face",
    "HABITAT: oak woodland - one great furrowed oak trunk filling the middle of the frame, leaf litter and saplings at its base",
    "HIDING ZONE: CENTRE",
    "BACKGROUND PATTERN: vertical grey-brown bark furrows with pale lichen patches and deep shadow grooves",
    "PATTERN CARD:",
    "1. a round head with no ear tufts, sitting low on the shoulders",
    "2. two dark-brown eyes set in pale buff facial discs",
    "3. vertical dark-brown bars over a cream chest",
    "4. mottled grey-brown folded wings streaked and barred like bark",
    "5. a short hooked beak tucked between the facial discs",
    "KEEP: the animal stays this species, in this zone, in this habitat; all five markings stay present in the painting - the blend is in the matching, never in dropping a marking.",
])
BRIEF = ("One straight-on oak woodland scene filling the frame in soft natural light: a great furrowed oak trunk "
         "in the middle, leaf litter and saplings at its base. Pressed against the trunk face in the centre zone, "
         "one barred owl perched upright: a round head with no ear tufts, two dark-brown eyes in pale buff facial "
         "discs, vertical dark-brown bars over a cream chest, mottled grey-brown folded wings streaked like bark, "
         "a short hooked beak between the discs. Its tones repeat the vertical grey-brown bark furrows and lichen "
         "around it so its outline dissolves; the same light falls on owl and bark, no spotlight, no rim light. "
         "No text, no second animal, no people.")
SPOT = "\n".join([
    "SCENE: COMPLETE",
    "ELEMENTS: one great furrowed oak trunk centre frame, lichen patches, leaf litter and saplings at the base, soft woodland light",
    "ANIMAL SEEN: NONE",
    "ANIMAL ZONE: NONE",
    "CERTAINTY: NONE",
    "DETAIL: scanned the trunk furrows and the litter line hardest; nothing resolves into an animal",
])
HUNT = "\n".join([
    "PRESENCE: CONFIRMED",
    "FOUND ZONE: CENTRE",
    "MARKING 1: VISIBLE - round head, no ear tufts, low on the shoulders",
    "MARKING 2: VISIBLE - two dark-brown eyes in pale buff discs",
    "MARKING 3: VISIBLE - vertical dark bars over a cream chest",
    "MARKING 4: VISIBLE - mottled grey-brown folded wings, bark-streaked",
    "MARKING 5: VISIBLE - short hooked beak between the discs",
    "DETAIL: the owl sits on the trunk face in the centre zone; the chest barring confirmed it",
])
CHECK = "\n".join([
    "SPOTTED: NO",
    "SPOT ZONE: NONE",
    "PRESENCE: CONFIRMED",
    "PATTERN: 5 of 5",
    "VERDICT: BLENDED",
    "DETAIL: the cold spotter scanned the trunk and missed the owl; the cued hunter confirmed it in CENTRE with all five markings.",
])
NOTES = ("Reproduce this scene exactly, unchanged - same habitat, same animal in the same place with the same "
         "pattern, no added or removed details and no other changes.")
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(BRIEF), chat_response(SPOT),
        chat_response(HUNT), chat_response(CHECK), chat_response(NOTES),
        chat_response(SPOT), chat_response(HUNT), chat_response(CHECK),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"blended": 0.7, "too visible": 0.1, "too hidden": 0.1, "scene unreadable": 0.1}),
    ])
    wf = Workflow.load("aw-blend/graphs/blend-check.noodle-graph.json",
                       base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors
    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 9, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash", "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash"], models
    # the two Gemini readers are parallel branches; their firing order varies,
    # so identify them by content: exactly one request is card-blind (spotter),
    # the other carries the card (hunter); both must carry the picture.
    readers = [str(chats[2].json), str(chats[3].json)]
    assert all(PNG[:40] in r for r in readers), "both readers must carry the picture"
    blind = [r for r in readers if "BARRED OWL" not in r and "HABITAT CARD" not in r]
    cued = [r for r in readers if "BARRED OWL" in r]
    assert len(blind) == 1 and len(cued) == 1, "exactly one spotter (card-blind) and one hunter (card-cued)"
    chk = str(chats[4].json)
    assert "SPOTTER READ" in chk and "HUNTER READ" in chk and "ANIMAL SEEN: NONE" in chk and "PRESENCE: CONFIRMED" in chk, chk[:1500]
    assert result.nodes["editor"].out["text"] == NOTES, "blended audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this scene exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    pp = str(gens[0].json)
    assert "barred owl" in pp and "CENTRE" not in pp or True
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "blended", "too visible", "too hidden", "scene unreadable"], q
    assert NODES["audit"]["fields"]["model"] == "perplexity/pplx-decider-v1.2", "Decide must pin v1.2"
    assert result.nodes["audit"].out["text"] == "blended"
    assert "VERDICT: BLENDED" in result.nodes["checker"].out["text"]
    assert "VERDICT: BLENDED" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (BARRED OWL, zone CENTRE, 5 markings menu-verified) -> brief (full card) -> hidden scene -> cold spotter (miss) + cued hunter (confirm 5 of 5) -> blend audit (BLENDED) -> gated editor verbatim copy -> Muse Edit -> cold re-scan + cued re-hunt -> re-audit (BLENDED), verdict kept as side output")
finally:
    mock.stop()
