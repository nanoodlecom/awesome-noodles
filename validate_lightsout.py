#!/usr/bin/env python3
"""Offline mock-run validation for lights-out-check (closed loop). No network, no spend.
The toggle law is verified in code: for every menu round, END is START with each lamp
flipped once per press whose cross (self + orthogonal neighbours, never diagonals) covers
it, counted with parity - a lamp toggled twice ends as it started; every round carries at
least one twice-toggled lamp (the overlap trap) and one control cell no press can toggle.
The auditor's classification (LIGHTS TRUE / START WRONG / PRESS WRONG / END WRONG /
CONTROL WRONG / UNBUILT) is exercised on canned reads, including the signature splits:
a drifted start whose end honestly follows the drifted panels (DERIVED 9, START short)
versus carded panels whose end flipped a twice-toggled lamp once (END WRONG, DERIVED
short). Canned round 1: COPPER PANEL read back perfectly, so the gated editor must demand
a verbatim copy; round 2 re-audits LIGHTS TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

CELLS = [(r, c) for r in range(3) for c in range(3)]
NAME = {(r, c): "ABC"[c] + str(r + 1) for (r, c) in CELLS}
IDX = {NAME[cell]: i for i, cell in enumerate(CELLS)}

MENU = {
    "COPPER PANEL": ([1, 0, 1, 0, 1, 0, 1, 0, 0], {"A1", "B2"}, (2, 2)),
    "HARBOUR PANEL": ([0, 1, 0, 1, 1, 1, 0, 0, 1], {"C1", "A3", "B2"}, (0, 0)),
    "VELVET PANEL": ([1, 1, 0, 0, 0, 1, 1, 0, 1], {"B1", "B2"}, (2, 2)),
    "LANTERN PANEL": ([1, 0, 1, 0, 1, 0, 1, 0, 0], {"A2", "B3"}, (0, 2)),
}

def derive(start, presses):
    out = list(start)
    for p in presses:
        r, c = CELLS[IDX[p]]
        for dr, dc in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
            rr, cc = r + dr, c + dc
            if 0 <= rr < 3 and 0 <= cc < 3:
                out[rr * 3 + cc] ^= 1
    return out

def toggle_counts(presses):
    t = [0] * 9
    for p in presses:
        r, c = CELLS[IDX[p]]
        for dr, dc in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
            rr, cc = r + dr, c + dc
            if 0 <= rr < 3 and 0 <= cc < 3:
                t[rr * 3 + cc] += 1
    return t

CARDED = {}
for name, (start, presses, ctrl) in MENU.items():
    end = derive(start, presses)
    t = toggle_counts(presses)
    ci = ctrl[0] * 3 + ctrl[1]
    assert any(v >= 2 for v in t), name            # overlap trap: some lamp toggled twice
    assert t[ci] == 0 and end[ci] == start[ci], name  # control cell untouchable
    assert 0 < sum(start) < 9 and 0 < sum(end) < 9 and end != start, name
    CARDED[name] = end
print("toggle law OK: all four rounds - crosses derived with parity, overlap trap and untouched control in each")
# the trap, proven on COPPER: B1 and A2 are each toggled by both presses and must end as they started
assert derive([1, 0, 1, 0, 1, 0, 1, 0, 0], {"A1", "B2"}) == [0, 0, 1, 0, 0, 1, 1, 1, 0]

def score(read_start, read_presses, read_end, card_name, scene="COMPLETE"):
    c_start, c_presses, ctrl = MENU[card_name]
    c_end = CARDED[card_name]
    ci = ctrl[0] * 3 + ctrl[1]
    words = lambda grid: ["LIT" if v else "DARK" for v in grid]
    start = sum(1 for a, b in zip(read_start, words(c_start)) if a == b)
    press = sum(1 for cell in CELLS if (NAME[cell] in read_presses) == (NAME[cell] in c_presses))
    end = sum(1 for a, b in zip(read_end, words(c_end)) if a == b)
    if "?" in read_start or "?" in read_end:
        derived = 0
    else:
        d = derive([1 if s == "LIT" else 0 for s in read_start], read_presses)
        derived = sum(1 for a, b in zip(read_end, ["LIT" if v else "DARK" for v in d]) if a == b)
    control = "KEPT" if read_start[ci] == read_end[ci] and read_start[ci] != "?" else "WRONG"
    if scene != "COMPLETE" or "?" in read_start or "?" in read_end:
        verdict = "UNBUILT"
    elif control == "WRONG":
        verdict = "CONTROL WRONG"
    elif start < 9:
        verdict = "START WRONG"
    elif press < 9:
        verdict = "PRESS WRONG"
    elif end < 9:
        verdict = "END WRONG"
    else:
        verdict = "LIGHTS TRUE"
    return start, press, end, derived, control, verdict

S = ["LIT", "DARK", "LIT", "DARK", "LIT", "DARK", "LIT", "DARK", "DARK"]
E = ["DARK", "DARK", "LIT", "DARK", "DARK", "LIT", "LIT", "LIT", "DARK"]
P = {"A1", "B2"}
assert score(S, P, E, "COPPER PANEL") == (9, 9, 9, 9, "KEPT", "LIGHTS TRUE")
# start drifted (A1 flipped), end honestly re-derived from the drifted start: DERIVED stays 9
ds = ["DARK"] + S[1:]
de = ["LIT" if v else "DARK" for v in derive([0, 0, 1, 0, 1, 0, 1, 0, 0], P)]
assert score(ds, P, de, "COPPER PANEL") == (8, 9, 8, 9, "KEPT", "START WRONG")
# a press dropped (B2), end honestly follows the single press: DERIVED 9, PRESS short
pe = ["LIT" if v else "DARK" for v in derive([1, 0, 1, 0, 1, 0, 1, 0, 0], {"A1"})]
assert score(S, {"A1"}, pe, "COPPER PANEL") == (9, 8, 4, 9, "KEPT", "PRESS WRONG")
# carded panels, end flipped B1 once - the twice-toggled lamp paid out once: END and DERIVED both short
ee = list(E); ee[1] = "LIT"
assert score(S, P, ee, "COPPER PANEL") == (9, 9, 8, 8, "KEPT", "END WRONG")
# control cell C3 changed in the end panel only
ce = list(E); ce[8] = "LIT"
assert score(S, P, ce, "COPPER PANEL")[5] == "CONTROL WRONG"
assert score(S, P, E, "COPPER PANEL", scene="INCOMPLETE")[5] == "UNBUILT"
unread = list(S); unread[4] = "?"
assert score(unread, P, E, "COPPER PANEL")[5] == "UNBUILT"
print("lights-out audit classification OK: lights true / start wrong (derived-true) / press wrong (derived-true) / end wrong (overlap paid once, derived short) / control wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: COPPER PANEL",
    "START (9 lamps, rows top to bottom, each row left to right): row1 LIT DARK LIT, row2 DARK LIT DARK, row3 LIT DARK DARK",
    "PRESSES (each of these cells is pressed exactly once): A1 B2",
    "END (derived from START and PRESSES by the toggle law): row1 DARK DARK LIT, row2 DARK DARK LIT, row3 LIT LIT DARK",
    "CONTROL: cell C3 - C3 is not pressed and none of its neighbours (C2 B3) is pressed, so no press toggles C3 and its END state must equal its START state",
    "CONTROL STATE: C3 UNTOUCHED (DARK IN BOTH)",
    "DRESSING: a burnished copper panel with black screws at the corners, round lamps under clear glass domes, flat brass press buttons",
])
PROMPT = ("One flat, straight-on, diagram-style picture, a burnished copper panel: exactly three square panels in one "
          "horizontal row. The left BEFORE panel is a 3 by 3 grid of round lamps: row 1 LIT, DARK, LIT; row 2 DARK, "
          "LIT, DARK; row 3 LIT, DARK, DARK - lit lamps glowing warm amber, dark lamps matte charcoal. The middle PRESS "
          "panel is a 3 by 3 grid of flat round tiles with one raised brass button on the top-left tile and on the "
          "centre tile, every other tile plain and empty. The right AFTER panel is a 3 by 3 grid of round lamps showing "
          "the BEFORE grid after both presses: pressing a cell toggles that lamp and the lamps directly above, below, "
          "left and right of it, never a diagonal; each press happens once; a lamp toggled by two presses ends exactly "
          "as it started. Derive the AFTER panel yourself from the BEFORE grid and the two presses. No letters, words "
          "or numbers, no fourth panel, no loose lamps or buttons.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "START: LIT DARK LIT DARK LIT DARK LIT DARK DARK",
    "PRESSES: A1 B2",
    "END: DARK DARK LIT DARK DARK LIT LIT LIT DARK",
    "DETAIL: copper picture, three panels, lamps and two brass buttons plainly readable",
])
CHECK = "\n".join([
    "START: 9 of 9",
    "PRESS: 9 of 9",
    "END: 9 of 9",
    "DERIVED: 9 of 9",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: LIGHTS TRUE",
    "DETAIL: all three panels stand carded and the end follows from them, the twice-toggled lamps unflipped.",
])
NOTES = ("Reproduce this picture exactly, unchanged - same three panels, same lamps in the same cells with the "
         "same lit or dark states, same brass buttons on the same tiles, no added or removed lamps, buttons or "
         "other marks.")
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
        decision({"lights true": 0.7, "start wrong": 0.08,
                  "press wrong": 0.08, "end wrong": 0.06,
                  "control wrong": 0.04, "diagram unreadable": 0.04}),
    ])
    wf = Workflow.load("aw-lightsout/graphs/lights-out-check.noodle-graph.json",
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
    assert "LIGHTS-OUT CARD" in cm0 and "COPPER PANEL" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "LIGHTS-OUT CARD" not in rd and "COPPER PANEL" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "LIGHTS-OUT READ" in cm and "START: LIT DARK LIT" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "LIGHTS-OUT AUDIT" in ed and "LIGHTS TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "lights-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this picture exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "lights true", "start wrong", "press wrong",
        "end wrong", "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "lights true"
    assert "VERDICT: LIGHTS TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: LIGHTS TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (COPPER PANEL, start LIT DARK LIT / DARK LIT DARK / LIT DARK DARK, presses A1 B2, end derived, control C3 untouched) -> brief (law + start + presses only) -> propagated picture -> blind lights-out read -> lights-out audit (LIGHTS TRUE, DERIVED 9 of 9) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (LIGHTS TRUE), verdict kept as side output")
finally:
    mock.stop()
