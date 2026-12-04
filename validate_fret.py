#!/usr/bin/env python3
"""Offline mock-run validation for fret-check (closed loop). No network, no spend.
The tuning law is verified in code: for every menu chart, the pitch set derived
from the carded string states through standard tuning (E A D G B e, fourths
except the G->B major third) equals the named chord and the lowest sounded
string is its root; the signature painter failures (a dot one fret off, a dot
one string sideways across the kink, a muted string sounded, a same-set
re-fingering, an in-set bass move) each land in a different audit class. The
auditor's classification (FRET TRUE / SET WRONG / CONTROL WRONG / INVERSION /
FINGERING DRIFTED / UNBUILT) is exercised on canned reads. Canned round 1:
HARBOR C read back perfectly, so the gated editor must demand a verbatim
copy; round 2 re-audits FRET TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
OPEN = [4, 9, 2, 7, 11, 4]  # E A D G B E pitch classes, low string first

def pitch(si, st):
    return None if st == "X" else NAMES[(OPEN[si] + st) % 12]

# (poster, chord name, states low->high, expected set, expected bass/root)
CHARTS = [
    ("HARBOR C", "C MAJOR", ["X", 3, 2, 0, 1, 0], {"C", "E", "G"}, "C"),
    ("VELVET A", "A MINOR", ["X", 0, 2, 2, 1, 0], {"A", "C", "E"}, "A"),
    ("COPPER D", "D MAJOR", ["X", "X", 0, 2, 3, 2], {"D", "F#", "A"}, "D"),
    ("MIDNIGHT B", "B SEVENTH", ["X", 2, 1, 2, 0, 2], {"B", "D#", "F#", "A"}, "B"),
]
for (poster, chord, states, want_set, want_bass) in CHARTS:
    got = {pitch(i, st) for i, st in enumerate(states)} - {None}
    assert got == want_set, (poster, "derived set must equal the named chord", got)
    bass = next(pitch(i, st) for i, st in enumerate(states) if st != "X")
    assert bass == want_bass, (poster, "lowest sounded string must be the root")
    # the kink is real: the same fret step crosses pitch classes unevenly
    assert pitch(3, 1) == "G#" and pitch(4, 1) == "C", "G->B must be a major third, not a fourth"
print("tuning law OK: derived pitch sets equal the named chords on all four charts, bass is the root on all four, and the G->B major-third kink is in the table")

def classify(read, card, scene="COMPLETE"):
    states = card[2]
    want_set = card[3]
    root = card[4]
    if scene != "COMPLETE":
        return "UNBUILT"
    norm = [0 if s == "OPEN" else s for s in read]  # "OPEN" -> 0; "X"/"NONE" stay silent markers
    sounded = [(i, pitch(i, st)) for i, st in enumerate(norm) if st not in ("X", "NONE")]
    got_set = {p for _i, p in sounded if p is not None}
    strings_ok = sum(1 for a, b in zip(norm, states) if a == b)
    control_ok = all(read[i] == "X" for i, st in enumerate(states) if st == "X")
    bass = sounded[0][1] if sounded else None
    if got_set != want_set or bass is None:
        return "SET WRONG"
    if not control_ok:
        return "CONTROL WRONG"
    if bass != root:
        return "INVERSION"
    if strings_ok < 6:
        return "FINGERING DRIFTED"
    return "FRET TRUE"

def R(states):
    return ["X" if s == "X" else ("OPEN" if s == 0 else s) for s in states]

C = CHARTS[0]
assert classify(R(C[2]), C) == "FRET TRUE"
# one fret off on the B string: C major's B-string dot 1 -> 2 sounds C# - a pitch nobody fingered
bad = list(C[2]); bad[4] = 2
assert classify(R(bad), C) == "SET WRONG", "one fret off must break the set"
# dot one string sideways across the kink: B7's G-string dot (fret 2 = A, the seventh)
# lands on the B string at the same fret (fret 2 = C#) and the G string goes bare
AM = CHARTS[1]
B7K = CHARTS[3]
bad = ["X", 2, 1, "NONE", 2, 2]
assert classify(bad, B7K) == "SET WRONG", "a sideways dot across the kink must break the set"
# muted string sounded with an in-set pitch: C chart, low E left open (E is in the C set)
bad = list(C[2]); bad[0] = 0
assert classify(R(bad), C) == "CONTROL WRONG", "the silent string spoke but the set survived"
# muted string sounded with an out-of-set pitch: D chart, A string left open is in-set; low E open is not
D = CHARTS[2]
bad = list(D[2]); bad[0] = 0
assert classify(R(bad), D) == "SET WRONG", "an out-of-set control pitch breaks the set first"
# inversion: Am with the bass string stopped at fret 3 (C - in the set, not the root)
bad = list(AM[2]); bad[1] = 3
assert classify(R(bad), AM) == "INVERSION", "right notes, wrong bass"
# fingering drifted: Am re-fingered - the high E string stopped at fret 5 (A) instead of
# left open (E); E still sounds on the D string, so the set and the A bass hold exactly,
# but one string no longer stands as carded
bad = list(AM[2]); bad[5] = 5
assert classify(R(bad), AM) == "FINGERING DRIFTED", "same chord and bass, different fingering"
assert classify(R(C[2]), C, scene="INCOMPLETE") == "UNBUILT"
print("fret audit classification OK: true / set wrong (fret slip, kink slip, out-of-set control) / control wrong (in-set muted string sounded) / inversion / fingering drifted / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: HARBOR C",
    "CHORD: C MAJOR",
    "LOW E: X",
    "A: 3",
    "D: 2",
    "G: 0",
    "B: 1",
    "HIGH E: 0",
    "PITCHES: -, C, E, G, C, E",
    "SET: C, E, G",
    "BASS: C",
    "ROOT: C",
    "CONTROL: the muted string(s) - LOW E - stay silent: an X above the nut over each of them and no dot anywhere on them",
    "CONTROL STATE: SILENT",
    "DRESSING: deep green ink on cream paper",
])
PROMPT = ("One straight-on guitar chord chart printed in deep green ink on cream paper, filling the frame: "
          "one rectangular box with a thick nut bar across the top, six vertical strings running down from "
          "the nut, the thickest string at the left and the thinnest at the right, five horizontal fret "
          "wires dividing the box into exactly five fret spaces, and one row of marks above the nut, "
          "exactly one mark over each string; the chart shows the standard open-position fingering every "
          "guitar method book prints for C major - a stopped string carries one solid filled dot centred "
          "on its string inside one fret space, an open string carries a small open circle O above the "
          "nut over its string, a muted string carries an X above the nut over its string, and every "
          "string carries exactly one of a dot, an O or an X. No letters, numbers, words or title anywhere "
          "except the X and O marks; no hands, fingers, people or photographed guitar; no second box.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "LOW E: X",
    "A: 3",
    "D: 2",
    "G: OPEN",
    "B: 1",
    "HIGH E: OPEN",
    "DOTS: 3",
    "DETAIL: green-ink chart, X over the low string, three dots in the box, open circles over two strings",
])
CHECK = "\n".join([
    "STRINGS: 6 of 6",
    "SET: EXACT",
    "BASS: ROOT",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: FRET TRUE",
    "DETAIL: every string as carded, sounded set C, E, G on a C bass, muted low string silent.",
])
NOTES = ("Reproduce this chart exactly, unchanged - same box, same nut, same strings, same dots in the "
         "same fret spaces, same X and O marks above the same strings, same ink and paper, no added marks "
         "and no other text.")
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
        decision({"fret true": 0.7, "set wrong": 0.1,
                  "control wrong": 0.08, "inversion": 0.05,
                  "fingering drifted": 0.04, "diagram unreadable": 0.03}),
    ])
    wf = Workflow.load("aw-fret/graphs/fret-check.noodle-graph.json",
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
    assert "FRET CARD" in cm0 and "HARBOR C" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "FRET CARD" not in rd and "HARBOR C" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "FRET READ" in cm and "LOW E: X" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "FRET AUDIT" in ed and "FRET TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "fret-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this chart exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "fret true", "set wrong", "control wrong",
        "inversion", "fingering drifted", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "fret true"
    assert "VERDICT: FRET TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: FRET TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (HARBOR C, states X 3 2 0 1 0, derived set C E G, bass C, muted control) -> brief -> chart -> blind fret read -> fret audit (FRET TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (FRET TRUE), verdict kept as side output")
finally:
    mock.stop()
