#!/usr/bin/env python3
"""Offline mock-run validation for life-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each card's NEXT grid re-derived from its SEED by the Game of Life law
(survival on 2 or 3 of eight neighbours, birth on exactly 3, simultaneous,
no edge wrap) and matched against the card's stated NEXT; the stated CHANGES
counts (births / deaths / survivals) are tallied from that derivation and
matched; every card must exercise all three change kinds. The auditor's
classification (EVOLUTION TRUE / EVOLUTION WRONG / SEED WRONG / UNREADABLE,
precedence UNREADABLE > SEED WRONG > EVOLUTION WRONG > EVOLUTION TRUE) is
exercised on canned reads, including the derivation-independence proof: the
expected next panel is derived from the READ seed, so a next panel that
correctly evolves a WRONG seed still convicts as SEED WRONG, and a faithful
seed with one illegal birth convicts as EVOLUTION WRONG. Canned round 1:
GLIDER read back with its exact lawful next panel, so the gated editor must
demand a verbatim copy; round 2 re-audits EVOLUTION TRUE. The painter brief
is asserted blind to the answer: it carries the seed grid and the law and no
card's NEXT grid, no next-only row of the dealt card, and no card name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/life-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def evolve(g):
    out = []
    for r in range(5):
        row = ""
        for c in range(5):
            n = sum(1 for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                    if (dr, dc) != (0, 0) and 0 <= r + dr < 5 and 0 <= c + dc < 5
                    and g[r + dr][c + dc] == "X")
            alive = g[r][c] == "X"
            row += "X" if (n == 3 or (alive and n == 2)) else "."
        out.append(row)
    return out

def tally(g, nx):
    b = sum(1 for r in range(5) for c in range(5) if g[r][c] == "." and nx[r][c] == "X")
    d = sum(1 for r in range(5) for c in range(5) if g[r][c] == "X" and nx[r][c] == ".")
    s = sum(1 for r in range(5) for c in range(5) if g[r][c] == "X" and nx[r][c] == "X")
    return b, d, s

def parse_grid(txt):
    rows = [r.strip() for r in txt.split(" / ")]
    assert len(rows) == 5 and all(len(r) == 5 for r in rows), txt
    return rows

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    seed = parse_grid(re.search(r"SEED: (.+)", block).group(1).strip())
    nxt = parse_grid(re.search(r"NEXT: (.+)", block).group(1).strip())
    live = int(re.search(r"SEED LIVE: (\d+)", block).group(1))
    cb, cd, cs = (int(x) for x in re.search(r"CHANGES: BIRTHS (\d+), DEATHS (\d+), SURVIVALS (\d+)", block).groups())
    derived = evolve(seed)
    assert derived == nxt, (name, derived, nxt)
    assert tally(seed, nxt) == (cb, cd, cs), (name, tally(seed, nxt), (cb, cd, cs))
    assert live == sum(r.count("X") for r in seed), name
    assert cb >= 2 and cd >= 1 and cs >= 2, (name, cb, cd, cs)
    CARDS[name] = (seed, nxt)
print("card menu OK: 4 cards re-derived in code -",
      ", ".join(f"{k} seed {'/'.join(v[0])} -> next {'/'.join(v[1])}" for k, v in CARDS.items()))

def audit(card_seed, seed_read, next_read, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in "".join(seed_read) or "?" in "".join(next_read):
        return "UNREADABLE"
    if seed_read != card_seed:
        return "SEED WRONG"
    return "EVOLUTION TRUE" if next_read == evolve(seed_read) else "EVOLUTION WRONG"

GSEED, GNEXT = CARDS["GLIDER"]
assert audit(GSEED, GSEED, GNEXT) == "EVOLUTION TRUE"
# one illegal birth added (R5C5 filled) -> EVOLUTION WRONG
bad = list(GNEXT); bad[4] = "....X"
assert audit(GSEED, GSEED, bad) == "EVOLUTION WRONG"
# one survival dropped (R2C1 emptied) -> EVOLUTION WRONG
bad2 = list(GNEXT); bad2[1] = "..X.."
assert audit(GSEED, GSEED, bad2) == "EVOLUTION WRONG"
# a wrong seed evolved perfectly still convicts as SEED WRONG (precedence over evolution)
alt_seed = list(GSEED); alt_seed[4] = "X...."
assert audit(GSEED, alt_seed, evolve(alt_seed)) == "SEED WRONG"
# the seed copied into the next panel (no evolution) -> EVOLUTION WRONG
assert audit(GSEED, GSEED, GSEED) == "EVOLUTION WRONG"
# a ? anywhere -> UNREADABLE before any scoring
bad3 = list(GNEXT); bad3[0] = "?...."
assert audit(GSEED, GSEED, bad3) == "UNREADABLE"
assert audit(GSEED, GSEED, GNEXT, scene="INCOMPLETE") == "UNREADABLE"
print("auditor classification OK: exact lawful next is EVOLUTION TRUE; an added birth and a dropped survival are EVOLUTION WRONG; a perfectly evolved wrong seed is SEED WRONG; a copied seed is EVOLUTION WRONG; ? is UNREADABLE")

CARD = "\n".join([
    "CARD: GLIDER",
    "SEED: .X... / ..X.. / XXX.. / ..... / .....",
    "NEXT: ..... / X.X.. / .XX.. / .X... / .....",
    "SEED LIVE: 5 (filled cells in the seed)",
    "CHANGES: BIRTHS 2, DEATHS 2, SURVIVALS 3 (what one lawful step does to this seed - the reference next panel above is the unique lawful result)",
    "PICTURE: a glider, the five-cell diagonal crawler, in the top-left of the seed panel.",
    "KEEP: the board carries this seed exactly on its left panel and exactly its one lawful next generation on its right panel.",
])
BRIEF = ("One flat, straight-on, evolution board on a plain pale backdrop: exactly two square grids side by side, each exactly 5 columns by 5 rows "
         "of square cells with thin dark grid lines, filled cells solid black and empty cells plain white, the two grids the same size with a clear "
         "gap between them. The left grid is this seed, five rows top to bottom, X for a filled black cell and . for an empty white cell: "
         ".X... / ..X.. / XXX.. / ..... / ..... . The law: a filled cell with exactly two or three filled neighbours stays filled (neighbours are "
         "all eight cells around it, diagonals included); a filled cell with fewer than two or more than three filled neighbours empties; an empty "
         "cell with exactly three filled neighbours becomes filled; every other empty cell stays empty; all cells are judged at the same time, on "
         "the seed panel alone; cells outside the grid count as empty and the edges do not wrap around. Compute the seed's next generation yourself "
         "under that law and paint it as the right grid in the same flat style. No words, letters or numbers anywhere, no people or scenery, no "
         "photograph or shading.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "SEED: .X... / ..X.. / XXX.. / ..... / .....",
    "NEXT: ..... / X.X.. / .XX.. / .X... / .....",
    "DETAIL: two grids, a glider seed on the left and its crawled next step on the right",
])
CHECK = "\n".join([
    "SEED: KEPT",
    "DERIVED: ..... / X.X.. / .XX.. / .X... / .....",
    "MATCHES: 25 of 25",
    "BIRTHS: 2 of 2",
    "SURVIVALS: 3 of 3",
    "DEATHS: 2 of 2",
    "ERRORS: NONE",
    "SCENE: COMPLETE",
    "VERDICT: EVOLUTION TRUE",
    "DETAIL: every next cell matches the generation derived from the read seed, births, survivals and deaths all lawful.",
])
NOTES = ("Reproduce this evolution board exactly, unchanged - same seed panel and same next panel in the same places, "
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
        decision({"evolution true": 0.7, "evolution wrong": 0.15,
                  "seed wrong": 0.1, "unreadable": 0.05}),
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
    assert "LIFE CARD" in cm0 and "GLIDER" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    prompt_text = mock.requests_to("/v1/images/generations")[0].json.get("prompt", "")
    assert ".X..." in prompt_text and "XXX.." in prompt_text, "painter prompt must carry the seed grid"
    assert "exactly three filled neighbours" in prompt_text, "painter prompt must carry the Life law"
    assert " / ".join(GNEXT) not in prompt_text, "painter prompt must NOT carry the next grid"
    for row in GNEXT:
        if row not in GSEED:
            assert row not in prompt_text, f"painter prompt must NOT carry next-only row {row}"
    for name in CARDS:
        assert not re.search(rf"\b{name}\b", pp), f"painter prompt must NOT carry the card name {name}"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "LIFE CARD" not in rd and "GLIDER" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "LIFE READ" in cm or "NEXT:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "EVOLUTION TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "evolution-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this evolution board exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "evolution true", "evolution wrong", "seed wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "evolution true"
    assert "VERDICT: EVOLUTION TRUE" in result.nodes["checker"].out["text"]
    assert "MATCHES: 25 of 25" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (GLIDER, next re-derived in code) -> blind brief (seed grid + law only, no next grid, no next-only row, no card name) -> painted board -> blind two-panel read -> life audit (EVOLUTION TRUE, seed kept, 25 of 25, births/survivals/deaths tallied) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (EVOLUTION TRUE), verdict kept as side output")
finally:
    mock.stop()
