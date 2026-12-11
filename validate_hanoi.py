#!/usr/bin/env python3
"""Offline mock-run validation for hanoi-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each card's MOVES re-derived as the unique optimal seven-move Tower of Hanoi
solution for its transfer (recursive solver in this file) and its TRACE
re-derived panel by panel from the start panel by those moves and matched
against the card's stated TRACE; every move must lift the top disk of its
source peg and land it on a larger disk or an empty peg, every state must
change on every move, and the GOAL tower must appear only in the final panel.
The auditor's classification (HANOI TRUE / MOVE WRONG / START WRONG /
UNREADABLE, precedence UNREADABLE > START WRONG > MOVE WRONG > HANOI TRUE) is
exercised on canned reads: a buried disk moved out from under its stack, a
larger disk landed on a smaller one, two disks moved in one step and a lawful
but non-optimal detour all convict as MOVE WRONG (expected panels are derived
step by step from the READ panels, so the trajectory, not the endpoint, is
scored), a lawful trace from a wrong start convicts as START WRONG, and ? is
UNREADABLE. Canned round 1: TEMPLE read back with its exact optimal trace, so
the gated editor must demand a verbatim copy; round 2 re-audits HANOI TRUE.
The painter brief is asserted blind to the answer: it carries the start tower,
the target peg and the two laws and no card's move, no trace panel beyond the
start, no spare peg name and no card name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/hanoi-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]
PEGS = ["A", "B", "C"]

def solve(src, dst, spare):
    moves = []
    def rec(n, s, d, p):
        if n == 0: return
        rec(n - 1, s, p, d); moves.append((n, s, d)); rec(n - 1, p, d, s)
    rec(3, src, dst, spare)
    return moves

def apply(state, move):
    disk, s, d = move
    st = {p: list(state[p]) for p in PEGS}
    assert st[s] and st[s][-1] == disk, (state, move, "not the top disk")
    assert not st[d] or st[d][-1] > disk, (state, move, "lands on a smaller disk")
    st[s].pop(); st[d].append(disk)
    return st

def trace(src, moves):
    state = {p: ([3, 2, 1] if p == src else []) for p in PEGS}
    states = [state]
    for m in moves:
        state = apply(state, m); states.append(state)
    return states

def stack_str(stack):
    return "".join(str(x) for x in stack) if stack else "-"

def panel_str(state):
    return " ".join(f"{p} {stack_str(state[p])}" for p in PEGS)

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
CARD_TEXT = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    pm = re.search(r"PEGS: pegs A, B and C stand left to right in every panel; the tower of three disks starts whole on peg ([ABC]) and must end whole on peg ([ABC]); peg ([ABC]) is the spare", block)
    src, dst, spare = pm.groups()
    mv_txt = re.search(r"MOVES: (.+)", block).group(1)
    moves = [(int(d), s, t) for d, s, t in re.findall(r"MOVE \d+: disk (\d) from ([ABC]) to ([ABC])", mv_txt)]
    assert len(moves) == 7, moves
    assert moves == solve(src, dst, spare), (name, moves, solve(src, dst, spare))
    trace_txt = re.search(r"TRACE: (.+?) \(", block).group(1)
    panels_txt = trace_txt.split(" -> ")
    assert len(panels_txt) == 8, len(panels_txt)
    states = trace(src, moves)
    assert panels_txt == [panel_str(s) for s in states], (name, panels_txt, states)
    assert all(states[i] != states[i - 1] for i in range(1, 8)), (name, "no-op move")
    assert states[-1][dst] == [3, 2, 1] and all(s[dst] != [3, 2, 1] for s in states[:-1]), name
    gm = re.search(r"GOAL: the full tower 321 standing on peg ([ABC])", block)
    assert gm.group(1) == dst, name
    CARDS[name] = (src, dst, spare, moves, states)
    CARD_TEXT[name] = block.strip()
print("card menu OK: 4 cards re-derived in code -",
      ", ".join(f"{k} {v[0]}->{v[1]} {' / '.join(panel_str(s) for s in v[4])}" for k, v in CARDS.items()))

def peg_of(state, disk):
    for p in PEGS:
        if disk in state[p]: return p
    return None

def parse_panel(txt):
    st = {}
    for p, s in re.findall(r"([ABC]) (\S+)", txt):
        st[p] = [] if s == "-" else [int(c) for c in s]
    return st

def audit(name, panels, scene="COMPLETE"):
    src, dst, spare, moves, _states = CARDS[name]
    flat = [stack_str(panels[i][p]) for i in range(8) for p in PEGS]
    if scene != "COMPLETE" or any("?" in f for f in flat):
        return "UNREADABLE"
    start = {p: ([3, 2, 1] if p == src else []) for p in PEGS}
    if panels[0] != start:
        return "START WRONG"
    matches = 0
    for i, mv in enumerate(moves):
        try:
            derived = apply(panels[i], mv)
        except AssertionError:
            continue  # the card's move cannot even be derived from this read panel: step scores 0
        matches += sum(1 for disk in (1, 2, 3) if peg_of(panels[i + 1], disk) == peg_of(derived, disk))
    single = all(sum(1 for disk in (1, 2, 3) if peg_of(panels[i + 1], disk) != peg_of(panels[i], disk)) == 1 for i in range(7))
    def stack_ok(stack):
        return all(stack[j] > stack[j + 1] for j in range(len(stack) - 1))
    stacking = True
    for i in range(8):
        if sorted(d for p in PEGS for d in panels[i][p]) != [1, 2, 3]:
            stacking = False
        for p in PEGS:
            if not stack_ok(panels[i][p]):
                stacking = False
    goal = panels[-1][dst] == [3, 2, 1] and all(panels[-1][p] == [] for p in PEGS if p != dst)
    if matches < 21 or not single or not stacking or not goal:
        return "MOVE WRONG"
    return "HANOI TRUE"

TC = CARDS["TEMPLE"]; TTRACE = TC[4]
assert audit("TEMPLE", TTRACE) == "HANOI TRUE"
# a buried disk teleported out (disk 3 jumps from under the tower in step 1) -> MOVE WRONG
bad = [dict(s) for s in TTRACE]; bad[1] = {"A": [2, 1], "B": [], "C": [3]}
assert audit("TEMPLE", bad) == "MOVE WRONG"
# a larger disk landed on a smaller one (stacking broken in panel 2) -> MOVE WRONG
bad2 = [dict(s) for s in TTRACE]; bad2[1] = {"A": [3, 2], "B": [1], "C": []}; bad2[2] = {"A": [3], "B": [1, 2], "C": []}
assert audit("TEMPLE", bad2) == "MOVE WRONG"
# two disks moved in one step -> MOVE WRONG on the SINGLE axis
bad3 = [dict(s) for s in TTRACE]; bad3[1] = {"A": [3], "B": [2], "C": [1]}
assert audit("TEMPLE", bad3) == "MOVE WRONG"
# a lawful but non-optimal detour (disk 1 shuttles C->B at step 2 instead of the plan) -> MOVE WRONG, goal unreachable in the panels left
bad4 = [dict(s) for s in TTRACE]; bad4[2] = apply(bad4[1], (1, "C", "B"))
assert audit("TEMPLE", bad4) == "MOVE WRONG"
# a wrong start traced optimally from itself -> START WRONG
wrong = trace("B", solve("B", "C", "A"))
assert audit("TEMPLE", wrong) == "START WRONG"
# a ? anywhere -> UNREADABLE before any scoring
bad5 = [{p: list(s[p]) for p in PEGS} for s in TTRACE]
bad5txt = [panel_str(s) for s in TTRACE]; bad5txt[1] = "A 32 B ? C 1"
bad5[1] = {"A": [3, 2], "B": ["?"], "C": [1]}
assert audit("TEMPLE", bad5) == "UNREADABLE"
assert audit("TEMPLE", TTRACE, scene="INCOMPLETE") == "UNREADABLE"
print("auditor classification OK: exact optimal trace is HANOI TRUE; a teleported buried disk, a larger-on-smaller landing, a two-disk step and a lawful non-optimal detour are MOVE WRONG; an optimally traced wrong start is START WRONG; ? is UNREADABLE")

CARD = CARD_TEXT["TEMPLE"]
BRIEF = ("One flat, straight-on tower chart on a plain pale backdrop: exactly two rows of exactly 4 equal panels separated by thin dark "
         "lines, in every panel exactly three tall vertical pegs on one shared baseline labelled A, B and C left to right in small letters under "
         "the baseline, every panel always showing all three pegs with empty pegs drawn bare, and exactly three flat horizontal disk bars - the widest deep blue with a white digit 3 at its centre, the middle gold "
         "with a white digit 2, the narrowest red with a white digit 1 - every bar centred on its peg, bars on one peg stacked flat with wider "
         "bars below narrower ones. The first panel (top row, far left) shows all three disks on peg A, widest (3) at the bottom, then 2, then 1 on top, "
         "and pegs B and C empty. In the last panel the whole tower must stand on peg C in the same 3-2-1 order. The tower law: one move lifts "
         "exactly one disk - the top disk of its peg - and sets it down on top of another peg; a disk may never rest on a smaller disk; the whole "
         "tower must move from its start peg to the target peg in the fewest moves possible, which for three disks is exactly seven moves. Panel 2 "
         "shows the tower after move 1, panel 3 after move 2, and so on to panel 8 after move 7, each worked out by you from the previous panel. "
         "No words, no letters except the peg labels A, B and C in each panel, no digits except the three disk digits in each panel, no people "
         "or scenery, no photograph or shading.")
def panel_line(i, s): return f"PANEL {i}: {panel_str(s)}"
READ = "\n".join(["SCENE: COMPLETE"] + [panel_line(i + 1, s) for i, s in enumerate(TTRACE)] +
                 ["DETAIL: eight panels of three pegs, the tower walking from the left peg to the right peg panel by panel"])
CHECK_LINES = ["START: KEPT"] + [f"DERIVED {i}: {panel_str(TTRACE[i + 1])}" for i in range(7)] + \
    [f"STEP {i + 1}: 3 of 3" for i in range(7)] + [
    "MATCHES: 21 of 21", "SINGLE: KEPT", "STACKING: KEPT", "GOAL: YES", "ERRORS: NONE",
    "SCENE: COMPLETE", "VERDICT: HANOI TRUE",
    "DETAIL: every later panel matches the panel derived from the read previous panel, one disk per step, stacking lawful, goal reached in the final panel."]
CHECK = "\n".join(CHECK_LINES)
assert len(CHECK_LINES) == 23, len(CHECK_LINES)
NOTES = ("Reproduce this tower strip exactly, unchanged - same eight panels in the same places, "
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
        decision({"hanoi true": 0.7, "move wrong": 0.15,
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
    assert "HANOI CARD" in cm0 and "TEMPLE" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    prompt_text = mock.requests_to("/v1/images/generations")[0].json.get("prompt", "")
    assert "all three disks on peg A" in prompt_text, "painter prompt must carry the start tower"
    assert "whole tower must stand on peg C" in prompt_text, "painter prompt must carry the target peg"
    assert "top disk of its peg" in prompt_text, "painter prompt must carry the tower law"
    for s in TTRACE[1:]:
        assert panel_str(s) not in prompt_text, f"painter prompt must NOT carry trace panel {s}"
    for d, s, t in TC[3]:
        assert f"disk {d} from {s} to {t}" not in prompt_text, "painter prompt must NOT carry a move"
    assert "spare" not in prompt_text, "painter prompt must NOT name the spare peg"
    for name in CARDS:
        assert not re.search(rf"\b{name}\b", pp), f"painter prompt must NOT carry the card name {name}"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "HANOI CARD" not in rd and "TEMPLE" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "HANOI READ" in cm or "PANEL 1:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "HANOI TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "hanoi-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this tower strip exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "hanoi true", "move wrong", "start wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "hanoi true"
    assert "VERDICT: HANOI TRUE" in result.nodes["checker"].out["text"]
    assert "MATCHES: 21 of 21" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (TEMPLE, solution re-derived in code) -> blind brief (start tower + target peg + laws only, no move, no trace panel, no spare, no card name) -> painted strip -> blind eight-panel read -> hanoi audit (HANOI TRUE, start kept, 21 of 21, single kept, stacking kept, goal yes) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (HANOI TRUE), verdict kept as side output")
finally:
    mock.stop()
