#!/usr/bin/env python3
"""Offline mock-run validation for describe-the-song (closed loop). No
network beyond 127.0.0.1, no spend. Canned round 1: the description
drops the carded cello and returns the sections in the wrong order, so
the audit must convict SECTIONS LOST (which outranks the instrument
miss) and the gated editor must demand both the cello and the exact
section order; round 2 describes every field as carded and re-audits
SONG AS CARDED. The editor's prompt is asserted to reach the second
recording verbatim, the lyrics wire is asserted on both recordings, and
both description requests must name ace-music/song-description - the
model this flow exists to exercise. NOTE: the live wire for that model
is blocked at the provider (see the graph's NOTE); this test proves the
graph's logic, not the provider."""
import os
import subprocess
import tempfile

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path
from tests.harness import binary_response

GRAPH_PATH = graph_path("describe-the-song")

CARD = "\n".join([
    "GENRE: Indie folk ballad",
    "INSTRUMENTS: fingerpicked acoustic guitar, cello, brushed drums, piano",
    "TEMPO: 76 BPM",
    "MOOD: warm, wistful",
    "VOCAL: low female alto, solo",
    "SECTIONS: Verse, Chorus, Verse, Chorus",
])
LYRICS = "\n".join([
    "[Verse]",
    "Ines rows out as the harbour lights go thin",
    "Four lanterns burn, each a different colour",
    "The far bank hides where the mist rolls in",
    "She counts the strokes and steadies the rudder",
    "[Chorus]",
    "One more crossing, one more crossing",
    "Through the mist she rows them home",
    "One more crossing, one more crossing",
    "No one crosses the dark alone",
    "[Verse]",
    "An old man hums with his hat in his hands",
    "A girl sleeps curled on a sack of grain",
    "The river keeps what the night demands",
    "And gives it back with the morning rain",
    "[Chorus]",
    "One more crossing, one more crossing",
    "Through the mist she rows them home",
    "One more crossing, one more crossing",
    "No one crosses the dark alone",
])
PROMPT1 = ("Indie folk ballad, low female alto solo vocal, fingerpicked acoustic "
           "guitar, cello, brushed drums and piano, 76 BPM, warm and wistful, "
           "a night-ferry song in Verse, Chorus, Verse, Chorus.")
DESC1 = ("An indie folk ballad at a slow 76 BPM, warm and wistful. A low female "
         "alto sings solo over fingerpicked acoustic guitar, brushed drums and "
         "piano. Sections: Verse, Chorus, Chorus, Verse. The lyrics tell of a "
         "night ferryman and repeat the hook 'one more crossing'.")
AUDIT1 = "\n".join([
    "GENRE: MATCH",
    "INSTRUMENTS: 3 of 4 heard (the cello is never mentioned)",
    "TEMPO: MATCH",
    "MOOD: MATCH",
    "VOCAL: MATCH",
    "SECTIONS: LOST (heard Verse, Chorus, Chorus, Verse against the card's Verse, Chorus, Verse, Chorus)",
    "VERDICT: SECTIONS LOST",
    "DETAIL: the recording's second half swaps the card's verse and chorus order.",
])
FIX = ("Record an indie folk ballad at 76 BPM, warm and wistful, with a low "
       "female alto singing solo over fingerpicked acoustic guitar, brushed "
       "drums and piano, and the cello clearly audible under the second verse. "
       "Keep the sections exactly Verse, Chorus, Verse, Chorus, in that order.")
DESC2 = ("An indie folk ballad at 76 BPM, warm and wistful. A low female alto "
         "sings solo over fingerpicked acoustic guitar, a clearly audible "
         "cello, brushed drums and piano. Sections: Verse, Chorus, Verse, "
         "Chorus. The lyrics tell of a night ferryman and repeat the hook "
         "'one more crossing'.")
AUDIT2 = "\n".join([
    "GENRE: MATCH",
    "INSTRUMENTS: 4 of 4 heard",
    "TEMPO: MATCH",
    "MOOD: MATCH",
    "VOCAL: MATCH",
    "SECTIONS: MATCH",
    "VERDICT: SONG AS CARDED",
    "DETAIL: every field of the description matches the card.",
])

_tmp = tempfile.mkdtemp()
_mp3path = os.path.join(_tmp, "tiny.mp3")
subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                "sine=frequency=440:duration=2", "-codec:a", "libmp3lame",
                _mp3path], check=True)
with open(_mp3path, "rb") as f:
    MP3 = f.read()

with MockNanoGPT() as mock:
    SONG1_URL = mock.base_url + "/song1.mp3"
    SONG2_URL = mock.base_url + "/song2.mp3"
    mock.script("GET", "/song1.mp3", [binary_response(MP3, cost=0.0)])
    mock.script("GET", "/song2.mp3", [binary_response(MP3, cost=0.0)])
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(LYRICS), chat_response(PROMPT1),
        chat_response(AUDIT1), chat_response(FIX), chat_response(AUDIT2),
    ])
    mock.script("POST", "/api/v1/audio/speech", [
        {"status": 200, "json": {"url": SONG1_URL, "cost": 0.15}},
        {"status": 200, "json": {"url": SONG2_URL, "cost": 0.15}},
    ])
    mock.script("POST", "/api/v1/audio/transcriptions", [
        {"status": 200, "json": {"text": DESC1, "metadata": {"cost": 0.60}}},
        {"status": 200, "json": {"text": DESC2, "metadata": {"cost": 0.60}}},
    ])

    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"song as carded": 0.05, "sound drifted": 0.08,
                  "vocal wrong": 0.04, "sections lost": 0.80, "unreadable": 0.03}),
    ])

    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="sk-test")
    assert not wf.warnings, wf.warnings
    # Sibling prompts share one scripted response queue. Preserve its order.
    result = wf.run({}, max_concurrency=1)
    for nid, run in result.nodes.items():
        print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors

    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 6, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash"] * 6, models
    # the lyricist saw the brief and the card under its marker
    assert "SONG CARD:" in str(chats[1].json) and "SECTIONS: Verse" in str(chats[1].json)
    # the auditor saw the card and the description under its marker
    assert "SONG DESCRIPTION (FROM THE RECORDING):" in str(chats[3].json)
    # the editor's prompt speaks only about the song to record
    assert result.nodes["editor"].out["text"] == FIX
    for word in ("verdict", "audit", "card", "description"):
        assert word not in FIX.lower(), "editor prompt must speak only about the song"

    speech = mock.requests_to("/api/v1/audio/speech")
    assert len(speech) == 2, len(speech)
    assert all(s.json["model"] == "minimax/music-3" for s in speech)
    assert (speech[0].json.get("input") or speech[0].json.get("prompt")) == PROMPT1
    assert (speech[1].json.get("input") or speech[1].json.get("prompt")) == FIX, \
        "the second recording must carry the editor's prompt verbatim"
    for s in speech:
        assert "one more crossing" in str(s.json.get("lyrics", "")).lower(), \
            "both recordings must sing the written lyrics"

    tr = mock.requests_to("/api/v1/audio/transcriptions")
    assert len(tr) == 2, len(tr)
    for r in tr:
        assert "ace-music/song-description" in r.body.decode("latin-1"), r.body[:200]

    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "song as carded", "sound drifted", "vocal wrong",
        "sections lost", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "sections lost"
    assert "VERDICT: SECTIONS LOST" in result.nodes["auditor"].out["text"]
    assert "VERDICT: SONG AS CARDED" in result.nodes["auditor2"].out["text"]
    assert result.nodes["song2"].out["audio"] is not None
    assert result.nodes["desc2"].out["text"] == DESC2
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: brief -> GLM song card -> GLM lyrics in carded sections -> "
          "GLM sound plan -> MiniMax recording -> trim -> ACE song description "
          "(cello missing, sections swapped) -> field audit (SECTIONS LOST) -> "
          "gated editor demands the cello and the exact section order -> MiniMax "
          "corrected recording -> trim -> ACE description -> re-audit "
          "(SONG AS CARDED), Decide headline kept as side output")
