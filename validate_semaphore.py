#!/usr/bin/env python3
"""Offline mock-run validation for semaphore-check (closed loop). No network, no spend.
The semaphore law is verified in code: for every menu panel, the four figures' ordered
arm pairs (viewer's-left arm first) decode through the published chart to exactly the
panel's word, and the fifth figure is REST (both arms DOWN). The auditor's classification
(SEMAPHORE TRUE / LETTER WRONG / ARM WRONG / CONTROL WRONG / UNBUILT) is exercised on
canned reads, including the signature splits: a swapped pair (arms right as a set, letter
NONE), a one-step arm (letter becomes NONE), the D alternate form (word survives, arms
short - ARM WRONG), a reader letter slip on a true pose (ARM WRONG), and a rest figure
that decodes (CONTROL WRONG). Canned round 1: PIER PANEL read back perfectly, so the
gated editor must demand a verbatim copy; round 2 re-audits SEMAPHORE TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

PAIRS = {
    "S": ("LEFT", "LOW-RIGHT"), "A": ("LOW-LEFT", "DOWN"),
    "I": ("HIGH-LEFT", "LOW-LEFT"), "L": ("LOW-LEFT", "HIGH-RIGHT"),
    "W": ("HIGH-RIGHT", "RIGHT"), "V": ("UP", "LOW-RIGHT"),
    "E": ("DOWN", "HIGH-RIGHT"), "D": ("UP", "DOWN"),
    "O": ("LEFT", "HIGH-LEFT"), "C": ("HIGH-LEFT", "DOWN"),
    "K": ("LOW-LEFT", "UP"), "R": ("LEFT", "RIGHT"), "F": ("DOWN", "RIGHT"),
}
DECODE = {v: k for k, v in PAIRS.items()}
DECODE[("DOWN", "UP")] = "D"  # D's one accepted alternate form

MENU = {
    "PIER PANEL": "SAIL", "CLIFF PANEL": "WAVE",
    "DUNE PANEL": "DOCK", "SHORE PANEL": "REEF",
}
for panel, word in MENU.items():
    assert [DECODE[PAIRS[ch]] for ch in word] == list(word), panel
    assert len(set(PAIRS[ch] for ch in word)) >= 3 or panel == "SHORE PANEL", panel
print("semaphore law OK: all four panels - ordered pairs decode to the carded word, rest is DOWN/DOWN")

def score(read, card_name, scene="COMPLETE"):
    word = MENU[card_name]
    arms = sum(1 for i, ch in enumerate(word)
               for side in range(2) if read[i][side] == PAIRS[ch][side])
    letters = sum(1 for i, ch in enumerate(word) if read[i][2] == ch)
    decode = sum(1 for i, ch in enumerate(word)
                 if DECODE.get((read[i][0], read[i][1])) == ch)
    control = "KEPT" if read[4] == ("DOWN", "DOWN", "REST") else "WRONG"
    flat = [x for f in read for x in f]
    if scene != "COMPLETE" or "?" in flat:
        verdict = "UNBUILT"
    elif control == "WRONG":
        verdict = "CONTROL WRONG"
    elif decode < 4:
        verdict = "LETTER WRONG"
    elif arms < 8 or letters < 4:
        verdict = "ARM WRONG"
    else:
        verdict = "SEMAPHORE TRUE"
    return arms, letters, decode, control, verdict

def figs(word, letters=None):
    out = [(PAIRS[ch][0], PAIRS[ch][1], (letters or word)[i]) for i, ch in enumerate(word)]
    out.append(("DOWN", "DOWN", "REST"))
    return out

P = figs("SAIL")
assert score(P, "PIER PANEL") == (8, 4, 4, "KEPT", "SEMAPHORE TRUE")
# swapped pair on figure 2 (A's arms exchanged): both slots differ as ordered, decodes NONE
sw = figs("SAIL"); sw[1] = ("DOWN", "LOW-LEFT", "NONE")
assert score(sw, "PIER PANEL") == (6, 3, 3, "KEPT", "LETTER WRONG")
# one-step arm on figure 1 (LEFT rotated to HIGH-LEFT): pair decodes NONE
os_ = figs("SAIL"); os_[0] = ("HIGH-LEFT", "LOW-RIGHT", "NONE")
assert score(os_, "PIER PANEL") == (7, 3, 3, "KEPT", "LETTER WRONG")
# D in its accepted alternate form: word survives, both arm slots differ - ARM WRONG
da = figs("DOCK"); da[0] = ("DOWN", "UP", "D")
assert score(da, "DUNE PANEL") == (6, 4, 4, "KEPT", "ARM WRONG")
# reader misnames a letter on a true pose: arms and decode true, letters short - ARM WRONG
rl = figs("SAIL"); rl[0] = ("LEFT", "LOW-RIGHT", "R")
assert score(rl, "PIER PANEL") == (8, 3, 4, "KEPT", "ARM WRONG")
# the rest figure given a pose that decodes: CONTROL WRONG outranks everything below UNBUILT
cw = figs("SAIL"); cw[4] = ("DOWN", "RIGHT", "F")
assert score(cw, "PIER PANEL")[4] == "CONTROL WRONG"
assert score(P, "PIER PANEL", scene="INCOMPLETE")[4] == "UNBUILT"
un = figs("SAIL"); un[2] = ("?", "LOW-LEFT", "?")
assert score(un, "PIER PANEL")[4] == "UNBUILT"
print("semaphore audit classification OK: true / swapped pair / one-step arm / D alternate (arm wrong) / reader slip (arm wrong) / control decoded / unbuilt all classified")

CARD_TXT = "\n".join([
    "PANEL: PIER PANEL",
    "WORD (the four figures spell this word, figure 1 first): SAIL",
    "FIGURE 1: LEFT ARM LEFT, RIGHT ARM LOW-RIGHT - LETTER S",
    "FIGURE 2: LEFT ARM LOW-LEFT, RIGHT ARM DOWN - LETTER A",
    "FIGURE 3: LEFT ARM HIGH-LEFT, RIGHT ARM LOW-LEFT - LETTER I",
    "FIGURE 4: LEFT ARM LOW-LEFT, RIGHT ARM HIGH-RIGHT - LETTER L",
    "FIGURE 5 (CONTROL): LEFT ARM DOWN, RIGHT ARM DOWN - REST",
    "CONTROL: figure 5 - every menu panel's fifth figure stands at REST, both arms pointing straight down with its flags crossed low in front, a pose that decodes to no letter; a fifth figure holding any other pose, or decoding to any letter, has broken the control",
    "CONTROL STATE: REST HELD",
    "DRESSING: five signallers in navy-blue uniforms with white belts on a pale harbour-blue panel, each flag square and divided red over yellow",
])
PROMPT = ("One flat, straight-on, diagram-style panel: exactly five standing flag signallers in a single row on a pale "
          "harbour-blue background, in navy-blue uniforms with white belts, each holding one small square flag divided "
          "red over yellow in each hand with both arms straight. The first figure from the viewer's left: the arm on the "
          "viewer's left points straight out to the viewer's left, the arm on the viewer's right points diagonally down "
          "to the viewer's right. The second figure: the arm on the viewer's left points diagonally down to the viewer's "
          "left, the arm on the viewer's right points straight down. The third figure: the arm on the viewer's left points "
          "diagonally up to the viewer's left, the arm on the viewer's right points diagonally down to the viewer's left. "
          "The fourth figure: the arm on the viewer's left points diagonally down to the viewer's left, the arm on the "
          "viewer's right points diagonally up to the viewer's right. The fifth figure: both arms point straight down with "
          "its two flags crossed low in front of its body. No letters, words, numbers or captions anywhere, no extra "
          "figures or flags, no bent arms.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "F1: LEFT / LOW-RIGHT / S",
    "F2: LOW-LEFT / DOWN / A",
    "F3: HIGH-LEFT / LOW-LEFT / I",
    "F4: LOW-LEFT / HIGH-RIGHT / L",
    "F5: DOWN / DOWN / REST",
    "DETAIL: five navy signallers in a row on harbour blue, flags red over yellow",
])
CHECK = "\n".join([
    "ARMS: 8 of 8",
    "LETTERS: 4 of 4",
    "DECODE: 4 of 4",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: SEMAPHORE TRUE",
    "DETAIL: all eight arms stand carded, both decodings spell the word and the fifth figure rests.",
    "WORD READ: SAIL",
])
NOTES = ("Reproduce this panel exactly, unchanged - same panel, same five figures in the same places with the "
         "same poses, the same arms pointing the same ways, the same flags, no added or removed figures and "
         "no other marks.")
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
        decision({"semaphore true": 0.7, "letter wrong": 0.08,
                  "arm wrong": 0.08, "control wrong": 0.08,
                  "diagram unreadable": 0.06}),
    ])
    wf = Workflow.load("aw-semaphore/graphs/semaphore-check.noodle-graph.json",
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
    assert "SEMAPHORE CARD" in cm0 and "PIER PANEL" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    assert "SAIL" not in pp and "LETTER" not in pp, "painter prompt must carry poses only, never the word"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "SEMAPHORE CARD" not in rd and "PIER PANEL" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "SEMAPHORE READ" in cm and "F1: LEFT / LOW-RIGHT / S" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "SEMAPHORE AUDIT" in ed and "SEMAPHORE TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "semaphore-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this panel exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "semaphore true", "letter wrong", "arm wrong",
        "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "semaphore true"
    assert "VERDICT: SEMAPHORE TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: SEMAPHORE TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (PIER PANEL, word SAIL, pairs chart-derived, control rest held) -> brief (poses only) -> posed panel -> blind semaphore read -> semaphore audit (SEMAPHORE TRUE, DECODE 4 of 4) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (SEMAPHORE TRUE), verdict kept as side output")
finally:
    mock.stop()
