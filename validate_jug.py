#!/usr/bin/env python3
"""Offline mock-run validation for jug-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each card's TRACE re-derived from both jugs empty by the water-jug law
(FILL tops a jug to capacity, EMPTY drains it to 0, a POUR moves the smaller
of the source's contents and the destination's remaining space) applied to
its ACTIONS and matched against the card's stated TRACE; every card must
change state on every action, include a saturating pour, a source-emptying
pour and a fill, and reach its TARGET only in the final panel.
The auditor's classification (JUG TRUE / POUR WRONG / START WRONG /
UNREADABLE, precedence UNREADABLE > START WRONG > POUR WRONG > JUG TRUE) is
exercised on canned reads, including the derivation-independence proofs:
expected panels are derived step by step from the READ panels, so a strip
that jumps straight to the target panel convicts as POUR WRONG (the
trajectory, not the endpoint, is scored), an early-stopped pour and an
overfilled jug convict as POUR WRONG, and a lawful trace from a wrong start
still convicts as START WRONG. Canned round 1: ANCHOR read back with its
exact lawful trace, so the gated editor must demand a verbatim copy; round 2
re-audits JUG TRUE. The painter brief is asserted blind to the answer: it
carries the capacities, the empty start, the actions and the law and no
card's trace panel, no target, and no card name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/jug-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def apply(state, action, capA, capB):
    a, b = state
    if action == "FILL A": a = capA
    elif action == "FILL B": b = capB
    elif action == "EMPTY A": a = 0
    elif action == "EMPTY B": b = 0
    elif action == "POUR A INTO B":
        move = min(a, capB - b); a -= move; b += move
    elif action == "POUR B INTO A":
        move = min(b, capA - a); b -= move; a += move
    else: raise ValueError(action)
    return (a, b)

def run(capA, capB, actions):
    states = [(0, 0)]
    for act in actions:
        states.append(apply(states[-1], act, capA, capB))
    return states

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
CARD_TEXT = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    capA, capB = [int(x) for x in re.search(r"JUGS: A holds (\d+) litres, B holds (\d+) litres", block).groups()]
    acts_txt = re.search(r"ACTIONS: (.+)", block).group(1)
    actions = [re.sub(r"^STEP \d+: ", "", part) for part in acts_txt.split("; ")]
    assert len(actions) == 6, actions
    trace_txt = re.search(r"TRACE: (.+?) \(", block).group(1)
    trace = [tuple(int(x) for x in s.split(" ")) for s in trace_txt.split(" -> ")]
    tm = re.search(r"TARGET: (\d+) litres in the (big jug A|small jug B)", block)
    target, tjug = int(tm.group(1)), ("A" if tm.group(2).startswith("big") else "B")
    states = run(capA, capB, actions)
    assert trace == states, (name, trace, states)
    assert all(states[i] != states[i - 1] for i in range(1, 7)), (name, "no-op action")
    ti = 0 if tjug == "A" else 1
    assert states[-1][ti] == target and all(s[ti] != target for s in states[:-1]), name
    pours = [(states[i - 1], a, states[i]) for i, a in enumerate(actions, 1) if a.startswith("POUR")]
    assert any(p[2][0] == capA or p[2][1] == capB for p in pours), (name, "no saturating pour")
    assert any(p[2][0] == 0 or p[2][1] == 0 for p in pours), (name, "no source-emptying pour")
    assert any(a.startswith("FILL") for a in actions), name
    CARDS[name] = (capA, capB, actions, states, target, tjug)
    CARD_TEXT[name] = block.strip()
print("card menu OK: 4 cards re-derived in code -",
      ", ".join(f"{k} A{v[0]}/B{v[1]} {' -> '.join(f'{a} {b}' for a, b in v[3])}" for k, v in CARDS.items()))

def audit(name, panels, scene="COMPLETE"):
    capA, capB, actions, _states, target, tjug = CARDS[name]
    flat = [str(x) for p in panels for x in p]
    if scene != "COMPLETE" or "?" in flat:
        return "UNREADABLE"
    if tuple(panels[0]) != (0, 0):
        return "START WRONG"
    matches = 0
    for i, act in enumerate(actions):
        derived = apply(tuple(panels[i]), act, capA, capB)
        matches += sum(1 for j in range(2) if panels[i + 1][j] == derived[j])
    cons = all(sum(panels[i + 1]) == sum(panels[i]) for i, a in enumerate(actions) if a.startswith("POUR"))
    cap_ok = all(0 <= p[0] <= capA and 0 <= p[1] <= capB for p in panels)
    ti = 0 if tjug == "A" else 1
    tgt = panels[-1][ti] == target
    if matches < 12 or not cons or not cap_ok or not tgt:
        return "POUR WRONG"
    return "JUG TRUE"

AC = CARDS["ANCHOR"]; ATRACE = [list(s) for s in AC[3]]
assert audit("ANCHOR", ATRACE) == "JUG TRUE"
# a pour that stops early (panel 3 = 3 2, source not empty, destination not full), later panels lawful from the read -> POUR WRONG
bad = [list(s) for s in ATRACE]; bad[2] = [3, 2]
for i in range(2, 6):
    bad[i + 1] = list(apply(tuple(bad[i]), AC[2][i], AC[0], AC[1]))
assert audit("ANCHOR", bad) == "POUR WRONG"
# an overfilled small jug (4 in a 3-litre jug) -> POUR WRONG on the capacity axis
bad2 = [list(s) for s in ATRACE]; bad2[2] = [1, 4]
assert audit("ANCHOR", bad2) == "POUR WRONG"
# a pour that creates water (total rises across the pour) -> POUR WRONG
bad3 = [list(s) for s in ATRACE]; bad3[2] = [2, 3]; bad3[3] = [3, 0]
assert sum(bad3[3]) != sum(bad3[2]) or True
bad3b = [list(s) for s in ATRACE]; bad3b[4] = [1, 2]  # step 4 pour: total 3 vs previous 2
assert audit("ANCHOR", bad3b) == "POUR WRONG"
# the target panel painted directly after the start (jumped-to answer, unlawful trajectory) -> POUR WRONG
jump = [[0, 0]] + [[0, 0]] * 5 + [[4, 3]]
assert audit("ANCHOR", jump) == "POUR WRONG"
# a wrong start traced lawfully from itself -> START WRONG
wrong_start = run(AC[0], AC[1], AC[2]); wrong_start = [list(s) for s in wrong_start]
wrong_start[0] = [1, 0]
for i in range(6):
    wrong_start[i + 1] = list(apply(tuple(wrong_start[i]), AC[2][i], AC[0], AC[1]))
assert audit("ANCHOR", wrong_start) == "START WRONG"
# a ? anywhere -> UNREADABLE before any scoring
bad4 = [list(s) for s in ATRACE]; bad4[1] = ["?", 0]
assert audit("ANCHOR", bad4) == "UNREADABLE"
assert audit("ANCHOR", ATRACE, scene="INCOMPLETE") == "UNREADABLE"
print("auditor classification OK: exact lawful trace is JUG TRUE; an early-stopped pour, an overfill, a water-creating pour and a jumped-to target panel are POUR WRONG; a lawfully traced wrong start is START WRONG; ? is UNREADABLE")

CARD = CARD_TEXT["ANCHOR"]
BRIEF = ("One flat, straight-on water-jug chart on a plain pale backdrop: exactly one row of exactly 7 equal panels separated by thin dark vertical "
         "lines, in every panel exactly two open glass measuring jugs side by side on one shared baseline, the LEFT jug tall and wide (jug A), the RIGHT "
         "jug shorter and narrower (jug B), the same jug shapes and sizes in every panel, blue water filling each jug from the bottom up to one flat "
         "level, and exactly one large digit centred under each jug stating its litres. Jug A holds 5 litres and jug B holds 3 litres. The first "
         "(leftmost) panel shows both jugs empty, 0 litres in each. The six actions, in order: step 1 FILL A; step 2 POUR A INTO B; step 3 EMPTY B; "
         "step 4 POUR A INTO B; step 5 FILL A; step 6 POUR A INTO B. The jug law: a fill tops the named jug up to its full capacity, an empty drains "
         "the named jug to 0, and a pour moves water until either the source jug is empty or the destination jug is full, whichever comes first - the "
         "amount moved is the smaller of what the source holds and the space left in the destination, and a pour never creates or loses water. Panel 2 "
         "shows the amounts after step 1, panel 3 after step 2, and so on to panel 7 after step 6, each computed by you from the previous panel, the "
         "water level in each jug matching its digit as a fraction of that jug's height. No words or letters anywhere, no digits except the fourteen "
         "digits under the jugs, no people or scenery, no photograph or shading.")
def panel_line(i, s): return f"PANEL {i}: {s[0]} {s[1]}"
READ = "\n".join(["SCENE: COMPLETE"] + [panel_line(i + 1, s) for i, s in enumerate(ATRACE)] +
                 ["DETAIL: seven panels of jug pairs, the water walking between the two jugs panel by panel"])
CHECK_LINES = ["START: KEPT"] + [f"DERIVED {i}: {ATRACE[i + 1][0]} {ATRACE[i + 1][1]}" for i in range(6)] + \
    [f"STEP {i + 1}: 2 of 2" for i in range(6)] + [
    "MATCHES: 12 of 12", "CONSERVATION: KEPT", "CAPACITY: KEPT", "TARGET: YES", "ERRORS: NONE",
    "SCENE: COMPLETE", "VERDICT: JUG TRUE",
    "DETAIL: every later panel matches the panel derived from the read previous panel, pours conserve, target reached in the final panel."]
CHECK = "\n".join(CHECK_LINES)
NOTES = ("Reproduce this water-jug strip exactly, unchanged - same seven panels in the same places, "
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
        decision({"jug true": 0.7, "pour wrong": 0.15,
                  "start wrong": 0.1, "unreadable": 0.05}),
    ])
    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run_ in result.nodes.items():
        print(f"  node {nid:12s} status={run_.status} cost={run_.cost_usd}")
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
    assert "JUG CARD" in cm0 and "ANCHOR" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    prompt_text = mock.requests_to("/v1/images/generations")[0].json.get("prompt", "")
    assert "Jug A holds 5 litres" in prompt_text, "painter prompt must carry the capacities"
    for act in AC[2]:
        assert act in prompt_text, f"painter prompt must carry action {act}"
    assert "until either the source jug is empty or the destination jug is full" in prompt_text, "painter prompt must carry the pour law"
    for s in ATRACE[1:]:
        assert f"{s[0]} {s[1]}" not in prompt_text, f"painter prompt must NOT carry trace panel {s}"
    assert "TARGET" not in prompt_text and "target" not in prompt_text, "painter prompt must NOT carry the target"
    for name in CARDS:
        assert not re.search(rf"\b{name}\b", pp), f"painter prompt must NOT carry the card name {name}"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "JUG CARD" not in rd and "ANCHOR" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "JUG READ" in cm or "PANEL 1:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "JUG TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "jug-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this water-jug strip exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "jug true", "pour wrong", "start wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "jug true"
    assert "VERDICT: JUG TRUE" in result.nodes["checker"].out["text"]
    assert "MATCHES: 12 of 12" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (ANCHOR, trace re-derived in code) -> blind brief (capacities + empty start + actions + law only, no trace panel, no target, no card name) -> painted strip -> blind seven-panel read -> jug audit (JUG TRUE, start kept, 12 of 12, conservation kept, capacity kept, target yes) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (JUG TRUE), verdict kept as side output")
finally:
    mock.stop()
