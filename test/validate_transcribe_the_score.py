#!/usr/bin/env python3
"""Offline mock-run validation for transcribe-the-score (closed loop). No
network beyond 127.0.0.1, no spend. Canned round 1: the recovered ABC
matches the card everywhere except bar 5, whose second note comes back B
where the card writes A, so the audit must convict PITCHES DRIFTED and
the gated editor must demand that exact bar corrected; round 2 returns
the card's notation verbatim and re-audits SCORE RECOVERED. The editor's
brief is asserted to reach the second performance verbatim, and both
transcription requests must name ace-music/score-transcription - the
model this flow exists to exercise. NOTE: the live wire for that model
is blocked at the provider (see the graph's NOTE); this test proves the
graph's logic, not the provider."""
import os
import subprocess
import tempfile

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path
from tests.harness import binary_response

GRAPH_PATH = graph_path("transcribe-the-score")

ABC_CARD = "\n".join([
    "X:1",
    "M:4/4",
    "L:1/4",
    "Q:1/4=96",
    "K:D",
    "F A d A | G B d B | A F D F | E G B G | F A d A | G B d B | A G F E | D F A d |",
])
CARD = "\n".join([
    "KEY: D major",
    "METER: 4/4",
    "TEMPO: 96 BPM",
    "BARS: 8",
    "CHORDS: | D | G | D | Em | D | G | A | D |",
    "ABC:",
    ABC_CARD,
])
BRIEF1 = ("Instrumental performance, solo fiddle lead over a plucked double bass, "
          "in D major at 96 BPM in 4/4: a bright harbour-side dance tune, cheerful "
          "and steady. Play the melody exactly once through, one clear melodic "
          "line, no vocals, no intro, no outro, no improvisation.")
ABC1 = ABC_CARD.replace("F A d A | G B d B | A G F E",
                        "F B d A | G B d B | A G F E")
assert ABC1 != ABC_CARD and "F B d A" in ABC1
AUDIT1 = "\n".join([
    "KEY: MATCH",
    "TEMPO: MATCH",
    "METER: MATCH",
    "PITCHES: 31 of 32 notes match",
    "RHYTHM: MATCH",
    "CHORDS: 8 of 8 bars match",
    "VERDICT: PITCHES DRIFTED",
    "DETAIL: bar 5's second note is heard as B where the card writes A.",
])
FIX = ("Perform the tune in D major at 96 BPM in 4/4, solo fiddle lead over "
       "plucked double bass, bright and steady, the melody exactly once through "
       "with one clear line; in bar 5 the melody must fall to A, not rise to B. "
       "No vocals, no intro, no outro, no added runs.")
ABC2 = ABC_CARD
AUDIT2 = "\n".join([
    "KEY: MATCH",
    "TEMPO: MATCH",
    "METER: MATCH",
    "PITCHES: 32 of 32 notes match",
    "RHYTHM: MATCH",
    "CHORDS: 8 of 8 bars match",
    "VERDICT: SCORE RECOVERED",
    "DETAIL: every bar of the recovered notation matches the card.",
])

_tmp = tempfile.mkdtemp()
_mp3path = os.path.join(_tmp, "tiny.mp3")
subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                "sine=frequency=440:duration=2", "-codec:a", "libmp3lame",
                _mp3path], check=True)
with open(_mp3path, "rb") as f:
    MP3 = f.read()

with MockNanoGPT() as mock:
    TUNE1_URL = mock.base_url + "/tune1.mp3"
    TUNE2_URL = mock.base_url + "/tune2.mp3"
    mock.script("GET", "/tune1.mp3", [binary_response(MP3, cost=0.0)])
    mock.script("GET", "/tune2.mp3", [binary_response(MP3, cost=0.0)])
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(BRIEF1), chat_response(AUDIT1),
        chat_response(FIX), chat_response(AUDIT2),
    ])
    mock.script("POST", "/api/v1/audio/speech", [
        {"status": 200, "json": {"url": TUNE1_URL, "cost": 0.15}},
        {"status": 200, "json": {"url": TUNE2_URL, "cost": 0.15}},
    ])
    mock.script("POST", "/api/v1/audio/transcriptions", [
        {"status": 200, "json": {"text": ABC1, "metadata": {"cost": 0.15}}},
        {"status": 200, "json": {"text": ABC2, "metadata": {"cost": 0.15}}},
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"score recovered": 0.06, "pitches drifted": 0.82,
                  "rhythm broken": 0.05, "chords wrong": 0.04, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="sk-test")
    assert not wf.warnings, wf.warnings
    # Sibling prompts share one scripted response queue. Preserve its order.
    result = wf.run({}, max_concurrency=1)
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 5, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash"] * 5, models
    # the auditor saw the card and the recovered score under its marker
    assert "TRANSCRIBED SCORE (ABC):" in str(chats[2].json)
    assert "F B d A" in str(chats[2].json)
    # the editor's brief speaks only about the performance
    assert result.nodes["editor"].out["text"] == FIX
    for word in ("verdict", "audit", "card", "score"):
        assert word not in FIX.lower(), "editor brief must speak only about the performance"

    speech = mock.requests_to("/api/v1/audio/speech")
    assert len(speech) == 2, len(speech)
    assert all(s.json["model"] == "minimax/music-3" for s in speech)
    assert (speech[0].json.get("input") or speech[0].json.get("prompt")) == BRIEF1
    assert (speech[1].json.get("input") or speech[1].json.get("prompt")) == FIX, \
        "the second performance must carry the editor's brief verbatim"

    tr = mock.requests_to("/api/v1/audio/transcriptions")
    assert len(tr) == 2, len(tr)
    for r in tr:
        assert "ace-music/score-transcription" in r.body.decode("latin-1"), r.body[:200]

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "score recovered", "pitches drifted", "rhythm broken",
        "chords wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "pitches drifted"
    assert "VERDICT: PITCHES DRIFTED" in result.nodes["auditor"].out["text"]
    assert "VERDICT: SCORE RECOVERED" in result.nodes["auditor2"].out["text"]
    assert result.nodes["tune2"].out["audio"] is not None
    assert result.nodes["score2"].out["text"] == ABC_CARD
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: brief -> GLM melody card (ABC) -> GLM performance brief -> "
          "MiniMax instrumental -> trim -> ACE score transcription (bar 5 pitch drift) -> "
          "notation audit (PITCHES DRIFTED) -> gated editor demands bar 5 corrected -> "
          "MiniMax corrected performance -> trim -> ACE transcription -> re-audit "
          "(SCORE RECOVERED), Decide headline kept as side output")
