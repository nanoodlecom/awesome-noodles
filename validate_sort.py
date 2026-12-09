#!/usr/bin/env python3
"""Offline mock-run validation for sort-check (closed loop). No network, no spend.
The card menu is verified in code from the director's own prompt: four cards,
each card's TRACE re-derived from its INPUT by the sorting-network law
(step 1 compares tracks 1-2 and 3-4, step 2 tracks 1-3 and 2-4, step 3 tracks
2-3, a pair swapping only when the upper digit is larger) and matched against
the card's stated TRACE; the stated SWAPS counts are tallied from that
derivation and matched; every card must swap in all three steps and end
sorted. The auditor's classification (SORT TRUE / NETWORK WRONG / INPUT WRONG
/ UNREADABLE, precedence UNREADABLE > INPUT WRONG > NETWORK WRONG > SORT TRUE)
is exercised on canned reads, including the derivation-independence proofs:
the expected columns are derived step by step from the READ columns, so a
perfectly sorted trace of a WRONG input still convicts as INPUT WRONG, a
chart that ends sorted through one unlawful middle step convicts as NETWORK
WRONG (the trajectory, not the endpoint, is scored), a duplicated digit
convicts as NETWORK WRONG on the permutation axis, and the input copied
through every column convicts as NETWORK WRONG. Canned round 1: KESTREL read
back with its exact lawful trace, so the gated editor must demand a verbatim
copy; round 2 re-audits SORT TRUE. The painter brief is asserted blind to the
answer: it carries the input column and the law and no card's trace column,
no final order, and no card name."""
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
GRAPH_PATH = os.path.join(HERE, "graphs/sort-check.noodle-graph.json")
GRAPH = json.load(open(GRAPH_PATH))
NODES = {n["id"]: n for n in GRAPH["nodes"]}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

STEPS = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(1, 2)]]

def run_network(col):
    cols = [list(col)]
    swaps = []
    for pairs in STEPS:
        c = list(cols[-1]); sw = 0
        for a, b in pairs:
            if c[a] > c[b]:
                c[a], c[b] = c[b], c[a]; sw += 1
        cols.append(c); swaps.append(sw)
    return cols, swaps

def parse_seq(txt):
    vals = [int(x) for x in txt.strip().split(" ")]
    assert len(vals) == 4, txt
    return vals

blocks = re.split(r"\n\d\. [A-Z]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    inp = parse_seq(re.search(r"INPUT: ([0-9 ]+) \(", block).group(1))
    trace_txt = re.search(r"TRACE: (.+?) \(", block).group(1)
    trace = [parse_seq(s) for s in trace_txt.split(" -> ")]
    sw = [int(x) for x in re.search(r"SWAPS: STEP 1: (\d+), STEP 2: (\d+), STEP 3: (\d+), TOTAL (\d+)", block).groups()]
    fin = parse_seq(re.search(r"FINAL: ([0-9 ]+) \(", block).group(1))
    cols, swaps = run_network(inp)
    assert trace == cols, (name, trace, cols)
    assert swaps == sw[:3] and sum(swaps) == sw[3], (name, swaps, sw)
    assert fin == cols[-1] == sorted(inp), name
    assert all(s >= 1 for s in swaps), (name, swaps)
    assert len(set(inp)) == 4, name
    CARDS[name] = (inp, cols)
print("card menu OK: 4 cards re-derived in code -",
      ", ".join(f"{k} {' '.join(map(str, v[0]))} -> {' -> '.join(' '.join(map(str, c)) for c in v[1][1:])}" for k, v in CARDS.items()))

def audit(card_inp, cols_read, scene="COMPLETE"):
    flat = [str(d) for c in cols_read for d in c]
    if scene != "COMPLETE" or "?" in flat:
        return "UNREADABLE"
    if cols_read[0] != card_inp:
        return "INPUT WRONG"
    derived, _ = run_network(cols_read[0])
    # step-by-step derivation from the READ previous column, as the auditor does
    step_cols = [cols_read[0]]
    for pairs in STEPS:
        c = list(step_cols[-1])
        for a, b in pairs:
            if c[a] > c[b]:
                c[a], c[b] = c[b], c[a]
        step_cols.append(c)
    perm_ok = all(sorted(c) == sorted(cols_read[0]) for c in cols_read)
    if cols_read != step_cols or not perm_ok:
        return "NETWORK WRONG"
    return "SORT TRUE"

KIN, KTRACE = CARDS["KESTREL"]
assert audit(KIN, KTRACE) == "SORT TRUE"
# one unlawful swap in step 2 (middle tracks exchanged without a comparison) -> NETWORK WRONG, even though the chart still ends sorted
bad = [list(c) for c in KTRACE]; bad[2] = [3, 5, 6, 8]; bad[3] = [3, 5, 6, 8]
assert bad[3] == sorted(KIN) and audit(KIN, bad) == "NETWORK WRONG"
# one skipped swap in step 1 -> NETWORK WRONG
bad2 = [list(c) for c in KTRACE]; bad2[1] = list(KIN)
assert audit(KIN, bad2) == "NETWORK WRONG"
# a duplicated digit (8 twice, 3 lost) in the final column -> NETWORK WRONG on the permutation axis
bad3 = [list(c) for c in KTRACE]; bad3[3] = [5, 6, 8, 8]
assert audit(KIN, bad3) == "NETWORK WRONG"
# a wrong input traced perfectly (its own lawful trace, ending sorted) still convicts as INPUT WRONG
alt_in = [7, 1, 9, 4]; alt_trace, _ = run_network(alt_in)
assert audit(KIN, alt_trace) == "INPUT WRONG"
# the input copied through every column (no execution at all) -> NETWORK WRONG
assert audit(KIN, [list(KIN)] * 4) == "NETWORK WRONG"
# a ? anywhere -> UNREADABLE before any scoring
bad4 = [list(c) for c in KTRACE]; bad4[1] = ["?", 8, 3, 6]
assert audit(KIN, bad4) == "UNREADABLE"
assert audit(KIN, KTRACE, scene="INCOMPLETE") == "UNREADABLE"
print("auditor classification OK: exact lawful trace is SORT TRUE; an unlawful middle step that still ends sorted, a skipped swap, a duplicated digit and a copied-through input are NETWORK WRONG; a perfectly traced wrong input is INPUT WRONG; ? is UNREADABLE")

CARD = "\n".join([
    "CARD: KESTREL",
    "INPUT: 8 5 6 3 (the four digits on tracks 1 to 4, top track first)",
    "TRACE: 8 5 6 3 -> 5 8 3 6 -> 3 6 5 8 -> 3 5 6 8 (the input column, then the column after step 1, after step 2 and the final column - the unique lawful trace of this input through the network)",
    "SWAPS: STEP 1: 2, STEP 2: 2, STEP 3: 1, TOTAL 5 (the exchanges the network performs on this input)",
    "FINAL: 3 5 6 8 (the input's digits sorted smallest to largest, top track to bottom track)",
    "PICTURE: the 8 starts on the top track and sinks two tracks by the final column, while the 3 climbs from the bottom track to the top.",
    "KEEP: the chart carries this input exactly in its first column and exactly its lawful trace in the three later columns.",
])
BRIEF = ("One flat, straight-on sorting chart on a plain pale backdrop: exactly one square grid of tiles, exactly 4 columns by 4 rows, thin dark lines "
         "between the tiles, each tile carrying exactly one large digit, each distinct digit keeping one consistent tile colour in every column. The "
         "first (leftmost) column, top track first, is: 8 5 6 3. The network law: step 1 compares track 1 with track 2 and track 3 with track 4 at the "
         "same time: in each compared pair, if the upper digit is larger than the lower digit the two swap places, otherwise both stay; step 2 compares "
         "track 1 with track 3 and track 2 with track 4 in exactly the same way, working on the column step 1 produced; step 3 compares track 2 with "
         "track 3 in exactly the same way, working on the column step 2 produced; a digit is never created, lost, duplicated or changed - digits only "
         "swap places within a compared pair or stay where they are. Compute each later column yourself by applying that step to the previous column "
         "and paint it in the same flat tile style. No words or letters anywhere, no digits except the sixteen tile digits, no people or scenery, no "
         "photograph or shading.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "INPUT: 8 5 6 3",
    "STEP 1: 5 8 3 6",
    "STEP 2: 3 6 5 8",
    "FINAL: 3 5 6 8",
    "DETAIL: four columns of digit tiles, the digits travelling downward-sorted column by column",
])
CHECK = "\n".join([
    "INPUT: KEPT",
    "DERIVED 1: 5 8 3 6",
    "DERIVED 2: 3 6 5 8",
    "DERIVED 3: 3 5 6 8",
    "STEP 1: 4 of 4",
    "STEP 2: 4 of 4",
    "STEP 3: 4 of 4",
    "MATCHES: 12 of 12",
    "PERMUTATION: KEPT",
    "SORTED: YES",
    "ERRORS: NONE",
    "SCENE: COMPLETE",
    "VERDICT: SORT TRUE",
    "DETAIL: every later column matches the column derived from the read previous column, digits conserved, final column rising.",
])
NOTES = ("Reproduce this sorting chart exactly, unchanged - same four columns in the same places, "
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
        decision({"sort true": 0.7, "network wrong": 0.15,
                  "input wrong": 0.1, "unreadable": 0.05}),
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
    assert "SORT CARD" in cm0 and "KESTREL" in cm0, cm0[:600]
    pp = str(mock.requests_to("/v1/images/generations")[0].json)
    prompt_text = mock.requests_to("/v1/images/generations")[0].json.get("prompt", "")
    assert "8 5 6 3" in prompt_text, "painter prompt must carry the input column"
    assert "step 1 compares track 1 with track 2" in prompt_text, "painter prompt must carry the network law"
    for col in KTRACE[1:]:
        assert " ".join(map(str, col)) not in prompt_text, f"painter prompt must NOT carry trace column {col}"
    for name in CARDS:
        assert not re.search(rf"\b{name}\b", pp), f"painter prompt must NOT carry the card name {name}"
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "SORT CARD" not in rd and "KESTREL" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "SORT READ" in cm or "STEP 1:" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "SORT TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "sort-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this sorting chart exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "sort true", "network wrong", "input wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "sort true"
    assert "VERDICT: SORT TRUE" in result.nodes["checker"].out["text"]
    assert "MATCHES: 12 of 12" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (KESTREL, trace re-derived in code) -> blind brief (input column + network law only, no trace column, no final order, no card name) -> painted chart -> blind four-column read -> sort audit (SORT TRUE, input kept, 12 of 12, permutation kept, sorted) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (SORT TRUE), verdict kept as side output")
finally:
    mock.stop()
