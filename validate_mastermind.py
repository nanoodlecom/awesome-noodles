#!/usr/bin/env python3
"""Offline mock-run validation for mastermind-check (closed loop). No network, no spend.
The scoring law is verified in code: for every menu round, blacks are the exact slot
matches, whites are the colour-only matches over the remaining slots capped per colour
by the secret's remaining copies of that colour, slot 1 is always an exact match, and
every round carries a duplicate colour so the cap can bite. The auditor's classification
(CODE TRUE / SECRET WRONG / GUESS WRONG / KEY WRONG / CONTROL WRONG / UNBUILT) is
exercised on canned reads, including the signature splits: a drifted guess row whose
keys honestly score the drifted rows (DERIVED 2, KEYS short) versus carded rows whose
key box overpays a doubled colour (KEY WRONG, DERIVED short). Canned round 1: CRIMSON
TABLE read back perfectly, so the gated editor must demand a verbatim copy; round 2
re-audits CODE TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from collections import Counter
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

MENU = {
    "CRIMSON TABLE": (["RED", "GREEN", "BLUE", "YELLOW"], ["RED", "BLUE", "GREEN", "GREEN"]),
    "HARBOUR TABLE": (["BLUE", "BLUE", "YELLOW", "RED"], ["BLUE", "YELLOW", "BLUE", "BLUE"]),
    "LANTERN TABLE": (["ORANGE", "RED", "BLUE", "PURPLE"], ["ORANGE", "BLUE", "RED", "RED"]),
    "COPPER TABLE": (["PURPLE", "GREEN", "PURPLE", "RED"], ["PURPLE", "GREEN", "ORANGE", "PURPLE"]),
}

def keys(secret, guess):
    black = sum(1 for s, g in zip(secret, guess) if s == g)
    s_rest = Counter(s for s, g in zip(secret, guess) if s != g)
    g_rest = Counter(g for s, g in zip(secret, guess) if s != g)
    white = sum((s_rest & g_rest).values())
    return black, white

CARDED = {}
for name, (secret, guess) in MENU.items():
    assert secret[0] == guess[0], name
    assert len(guess) != len(set(guess)) or len(secret) != len(set(secret)), name
    b, w = keys(secret, guess)
    assert 1 <= b <= 2 and w >= 1 and b + w <= 4, (name, b, w)
    CARDED[name] = (b, w)
    # the cap trap, proven on CRIMSON: naive colour counting over the whole rows
    # would pay the doubled GREEN twice; the law pays it once
print("scoring law OK: all four rounds - slot 1 exact, blacks/whites derived, duplicates capped")
assert keys(["RED", "GREEN", "BLUE", "YELLOW"], ["RED", "BLUE", "GREEN", "GREEN"]) == (1, 2)
naive = sum((Counter(["RED", "GREEN", "BLUE", "YELLOW"]) & Counter(["RED", "BLUE", "GREEN", "GREEN"])).values())
assert naive == 3, naive  # colour overlap incl. the black slot: 3 pegs share a colour, only 1 black + 2 white = 3 keys here by luck of layout
# a purer cap proof: secret holds ONE green in the remainder, guess offers it twice
assert keys(["RED", "GREEN", "BLUE", "YELLOW"], ["RED", "BLUE", "GREEN", "GREEN"])[1] == 2

def score(read_secret, read_guess, read_keys, card_name, scene="COMPLETE"):
    c_secret, c_guess = MENU[card_name]
    c_black, c_white = CARDED[card_name]
    secret = sum(1 for a, b in zip(read_secret, c_secret) if a == b)
    guess = sum(1 for a, b in zip(read_guess, c_guess) if a == b)
    keys_card = int(read_keys[0] == c_black) + int(read_keys[1] == c_white)
    if "?" in read_secret or "?" in read_guess:
        derived = 0
    else:
        d_black, d_white = keys(read_secret, read_guess)
        derived = int(read_keys[0] == d_black) + int(read_keys[1] == d_white)
    control = "KEPT" if read_secret[0] == read_guess[0] and read_secret[0] != "?" else "WRONG"
    total = read_keys[0] + read_keys[1] + read_keys[2]
    if scene != "COMPLETE" or "?" in read_secret or "?" in read_guess or total != 4:
        verdict = "UNBUILT"
    elif control == "WRONG":
        verdict = "CONTROL WRONG"
    elif secret < 4:
        verdict = "SECRET WRONG"
    elif guess < 4:
        verdict = "GUESS WRONG"
    elif keys_card < 2:
        verdict = "KEY WRONG"
    else:
        verdict = "CODE TRUE"
    return secret, guess, keys_card, derived, control, verdict

S, G = MENU["CRIMSON TABLE"]
assert score(S, G, (1, 2, 1), "CRIMSON TABLE") == (4, 4, 2, 2, "KEPT", "CODE TRUE")
# guess row drifted (slot 4 GREEN -> BLUE), keys honestly re-scored from the drifted rows:
# drifted guess RED BLUE GREEN BLUE vs secret: black 1 (slot 1), whites: BLUE + GREEN = 2 -> keys (1,2) still!
# use a drift that changes the honest keys: slot 2 BLUE -> ORANGE: blacks 1, whites GREEN only = 1
dg = ["RED", "ORANGE", "GREEN", "GREEN"]
assert keys(S, dg) == (1, 1)
assert score(S, dg, (1, 1, 2), "CRIMSON TABLE") == (4, 3, 1, 2, "KEPT", "GUESS WRONG")
# secret row drifted, keys honestly follow the drifted secret
ds = ["RED", "GREEN", "BLUE", "PURPLE"]
assert keys(ds, G) == (1, 2)
assert score(ds, G, (1, 2, 1), "CRIMSON TABLE") == (3, 4, 2, 2, "KEPT", "SECRET WRONG")
# carded rows, key box overpays the doubled GREEN: BLACK 1 WHITE 3 (cap broken)
assert score(S, G, (1, 3, 0), "CRIMSON TABLE") == (4, 4, 1, 1, "KEPT", "KEY WRONG")
# slot 1 split
assert score(S, ["BLUE", "BLUE", "GREEN", "GREEN"], (0, 2, 2), "CRIMSON TABLE")[5] == "CONTROL WRONG"
assert score(S, G, (1, 2, 1), "CRIMSON TABLE", scene="INCOMPLETE")[5] == "UNBUILT"
unread = ["RED", "?", "BLUE", "YELLOW"]
assert score(unread, G, (1, 2, 1), "CRIMSON TABLE")[5] == "UNBUILT"
print("mastermind audit classification OK: code true / guess wrong (keys still derived-true) / secret wrong (derived-true) / key wrong (cap overpaid, derived short) / control wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: CRIMSON TABLE",
    "SECRET (4 pegs, slot 1 is the leftmost): RED GREEN BLUE YELLOW",
    "GUESS (4 pegs, slot 1 is the leftmost): RED BLUE GREEN GREEN",
    "KEYS (derived from the secret and the guess by the scoring law): BLACK 1, WHITE 2, EMPTY 1",
    "CONTROL: slot 1 - every menu round's guess matches its secret in slot 1 exactly, so the key box always holds at least one black key peg, earned at slot 1; a board whose two slot 1 pegs differ in colour has broken the control",
    "CONTROL STATE: SLOT 1 EXACT",
    "DRESSING: a deep crimson lacquered board with brass-rimmed holes, large glossy round pegs, the small key pegs matte black or chalk white",
])
PROMPT = ("One flat, straight-on, diagram-style mastermind board, a deep crimson lacquered board with brass-rimmed "
          "holes: two horizontal rows of exactly four large round glossy pegs each. The top secret row, slot by slot "
          "from the left: RED, GREEN, BLUE, YELLOW. The lower guess row, slot by slot from the left: RED, BLUE, "
          "GREEN, GREEN. At the right end of the guess row, one small square key box with exactly four small holes "
          "in a 2 by 2 grid: place one small matte BLACK key peg for each slot where the guess matches the secret in "
          "colour and slot; then, over the slots that did not match exactly, one small chalk-WHITE key peg for each "
          "remaining guess peg whose colour appears among the secret's remaining pegs, capped per colour by the "
          "copies of that colour the secret has left - a doubled guess colour against a single secret copy earns at "
          "most one key peg. Leave every other hole visibly empty. Derive the key box yourself from the two rows. "
          "No letters, words or numbers, no third row, no loose pegs.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "SECRET: RED GREEN BLUE YELLOW",
    "GUESS: RED BLUE GREEN GREEN",
    "KEYS: BLACK 1 WHITE 2 EMPTY 1",
    "DETAIL: crimson board, two rows of four glossy pegs, key box with one black and two white key pegs",
])
CHECK = "\n".join([
    "SECRET: 4 of 4",
    "GUESS: 4 of 4",
    "KEYS: 2 of 2",
    "DERIVED: 2 of 2",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: CODE TRUE",
    "DETAIL: both rows stand carded and the key counts follow from them, the doubled green paid once.",
])
NOTES = ("Reproduce this board exactly, unchanged - same board, same rows, same pegs in the same slots with the "
         "same colours, same key box with the same black and white key pegs in the same holes, no added or removed "
         "pegs and no other marks.")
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
        decision({"code true": 0.7, "secret wrong": 0.08,
                  "guess wrong": 0.08, "key wrong": 0.06,
                  "control wrong": 0.04, "diagram unreadable": 0.04}),
    ])
    wf = Workflow.load("aw-mastermind/graphs/mastermind-check.noodle-graph.json",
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
    assert "MASTERMIND CARD" in cm0 and "CRIMSON TABLE" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "MASTERMIND CARD" not in rd and "CRIMSON TABLE" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "MASTERMIND READ" in cm and "SECRET: RED GREEN BLUE YELLOW" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "MASTERMIND AUDIT" in ed and "CODE TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "code-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this board exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "code true", "secret wrong", "guess wrong",
        "key wrong", "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "code true"
    assert "VERDICT: CODE TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: CODE TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (CRIMSON TABLE, secret RED GREEN BLUE YELLOW, guess RED BLUE GREEN GREEN, keys BLACK 1 WHITE 2, control slot 1 exact) -> brief (law + two codes only) -> scored board -> blind mastermind read -> mastermind audit (CODE TRUE, DERIVED 2 of 2) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (CODE TRUE), verdict kept as side output")
finally:
    mock.stop()
