#!/usr/bin/env python3
"""Offline mock-run validation for foley-the-clip (closed loop). No network
beyond 127.0.0.1, no spend. The foley classification is verified in code: for
canned heard/missed patterns, EVENTS / EXTRAS / ORDER / LAST map to exactly
one verdict under the auditor's precedence (UNREADABLE, LAST SOUND MISSING,
SOUNDS MISSING, ORDER CHANGED, EXTRA SOUNDS, SOUND MATCHES), including the
signature case - every pictured sound heard except the last, which is LAST
SOUND MISSING outranking SOUNDS MISSING - and an all-heard track with one
added sound, which is EXTRA SOUNDS. Canned round 1: the blind listener hears
the domino clicks but not the bell, so the mock editor must rewrite the
prompt with the bell as the closing sound; round 2 is heard complete and
re-audits SOUND MATCHES. Both sound-effects nodes are served a tiny real
MP3 and the upload is a tiny real MP4, so the soundtrack and extractaudio
nodes run for real against local ffmpeg."""
import os
import subprocess
import tempfile

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path

GRAPH_PATH = graph_path("foley-the-clip")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(heard, extras=0, order_same=True):
    """heard: per-seen-event True/False in seen-card order."""
    if not heard or not any(heard):
        return "UNREADABLE"
    if not heard[-1]:
        return "LAST SOUND MISSING"
    if not all(heard):
        return "SOUNDS MISSING"
    if not order_same:
        return "ORDER CHANGED"
    if extras:
        return "EXTRA SOUNDS"
    return "SOUND MATCHES"

assert classify([True, True]) == "SOUND MATCHES"
assert classify([True, False]) == "LAST SOUND MISSING", "last event missed outranks sounds missing"
assert classify([False, True]) == "SOUNDS MISSING", "first event missed, ending intact"
assert classify([False, False]) == "UNREADABLE", "nothing heard is unreadable"
assert classify([True, True], order_same=False) == "ORDER CHANGED"
assert classify([True, True], extras=1) == "EXTRA SOUNDS"
assert classify([True, False], extras=2) == "LAST SOUND MISSING", "last missing outranks extras too"
print("foley classification OK: sound matches / last sound missing (over sounds missing and extras) / sounds missing / order changed / extra sounds / unreadable all classified")

SEEN = "\n".join([
    "EVENTS:",
    "1. dominoes - sharp wooden clicks, one after another, speeding up",
    "2. silver bell - a clear ringing chime when the last domino strikes it",
    "AMBIENCE: none",
    "LAST EVENT: silver bell",
])
PROMPT1 = ("Hard wooden dominoes clicking and clattering on a tabletop, one after another, "
           "speeding up, ending with a silver bell's clear ringing chime in the final seconds. "
           "No music, no speech, clean dry background.")
PROMPT2 = ("Hard wooden dominoes clicking and clattering on a tabletop, one after another, "
           "speeding up, and finally one loud, clear, unmistakable silver bell chime as the "
           "track's closing sound in the last second. No music, no speech, no other sounds.")
HEARD1 = "\n".join([
    "EVENTS:",
    "1. wooden blocks - sharp clicks, one after another, speeding up",
    "AMBIENCE: none",
    "LAST EVENT: wooden blocks",
])
HEARD2 = "\n".join([
    "EVENTS:",
    "1. dominoes - sharp wooden clicks, one after another, speeding up",
    "2. silver bell - a clear ringing chime",
    "AMBIENCE: none",
    "LAST EVENT: silver bell",
])
AUDIT1 = "\n".join([
    "EVENT 1: HEARD", "EVENT 2: MISSED",
    "EVENTS: 1 of 2 heard", "EXTRAS: none", "ORDER: SAME", "LAST: MISSING",
    "VERDICT: LAST SOUND MISSING",
    "DETAIL: the clicks landed in order but the bell the clip ends on was never heard.",
])
AUDIT2 = "\n".join([
    "EVENT 1: HEARD", "EVENT 2: HEARD",
    "EVENTS: 2 of 2 heard", "EXTRAS: none", "ORDER: SAME", "LAST: HEARD",
    "VERDICT: SOUND MATCHES",
    "DETAIL: clicks then bell, in the picture's order, with nothing added.",
])

# the provider rejects sound-effects prompts over 450 characters (proven by
# the 2026-12-13 live failure at the first track node): both canned prompts
# fit, and both prompt-writing systems must carry the cap
assert len(PROMPT1) <= 450 and len(PROMPT2) <= 450, (len(PROMPT1), len(PROMPT2))
_g = open(GRAPH_PATH).read()
assert _g.count("at most 400 characters") == 2, "designer and editor must both carry the 400-character cap"

with tempfile.TemporaryDirectory(prefix="foley-mock-") as clipdir:
    src = os.path.join(clipdir, "src.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", src], check=True)
    sfx_mp3 = os.path.join(clipdir, "sfx.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "sine=frequency=660:duration=3",
                    "-c:a", "libmp3lame", sfx_mp3], check=True)
    with open(sfx_mp3, "rb") as f:
        sfx_bytes = f.read()
    with open(src, "rb") as f:
        src_bytes = f.read()

    from tests.harness import binary_response

    with MockNanoGPT() as mock:
        mock.script("POST", "/api/v1/chat/completions", [
            chat_response(SEEN), chat_response(PROMPT1), chat_response(HEARD1),
            chat_response(AUDIT1), chat_response(PROMPT2), chat_response(HEARD2),
            chat_response(AUDIT2),
        ])
        mock.script("POST", "/api/v1/audio/speech", [
            binary_response(sfx_bytes), binary_response(sfx_bytes),
        ])

        def decision(probs):
            return {"status": 200, "json": {"answers": {"answer": {
                "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
        mock.script("POST", "/api/v1/decisions", [
            decision({"sound matches": 0.05, "last sound missing": 0.78,
                      "sounds missing": 0.08, "order changed": 0.03,
                      "extra sounds": 0.03, "unreadable": 0.03}),
        ])
        wf = Workflow.load(GRAPH_PATH,
                           base_url=mock.base_url, api_key="<redacted>",
                           poll_intervals={"video": 0.01}, timeouts={"video": 10})
        assert not wf.warnings, wf.warnings
        result = wf.run({"Your clip": src_bytes})
        for nid, run in result.nodes.items():
            print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
        assert not result.errors, result.errors

        chats = mock.requests_to("/api/v1/chat/completions")
        assert len(chats) == 7, len(chats)
        models = [r.json["model"] for r in chats]
        assert models == ["google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                          "qwen/qwen3.8-omni-flash", "z-ai/glm-5.3-flash",
                          "z-ai/glm-5.3-flash", "qwen/qwen3.8-omni-flash",
                          "z-ai/glm-5.3-flash"], models
        # the seer saw frames and the ask only - no card exists yet to leak
        assert "Write the seen card" in str(chats[0].json)
        # the designer received the seen card and nothing else as its prompt
        assert "LAST EVENT: silver bell" in str(chats[1].json)
        # the listeners are blind: their chat bodies carry no seen card
        for i in (2, 5):
            body = str(chats[i].json)
            assert "LAST EVENT: silver bell" not in body, "listener must not see the seen card"
            assert "SEEN CARD" not in body and "silver bell - a clear ringing chime" not in body
        # the auditor saw both cards under their markers
        assert "HEARD CARD" in str(chats[3].json) and "LAST EVENT: silver bell" in str(chats[3].json)
        # the editor output is spoken verbatim into the second track
        assert result.nodes["editor"].out["text"] == PROMPT2
        speech = mock.requests_to("/api/v1/audio/speech")
        assert len(speech) == 2, len(speech)
        assert speech[0].json["input"] == PROMPT1, speech[0].json
        assert speech[1].json["input"] == PROMPT2, "the repair track must be generated from the editor's prompt verbatim"
        assert all(s.json["model"] == "elevenlabs/sound-effects/v3" for s in speech)
        dec = mock.requests_to("/api/v1/decisions")
        assert len(dec) == 1
        q = dec[0].json["questions"]["answer"]
        assert q["type"] == "choice" and list(q["criteria"]) == [
            "sound matches", "last sound missing", "sounds missing",
            "order changed", "extra sounds", "unreadable"], q
        assert result.nodes["audit"].out["text"] == "last sound missing"
        assert "VERDICT: LAST SOUND MISSING" in result.nodes["checker"].out["text"]
        assert "VERDICT: SOUND MATCHES" in result.nodes["checker2"].out["text"]
        assert result.nodes["final"].out["video"] is not None
        assert result.nodes["mix1"].out["video"] is not None
        print("outputs:", list(result.outputs))
        print("MOCK RUN OK: upload -> frames -> Gemini seen card -> GLM foley prompt -> ElevenLabs SFX track -> soundtrack -> Qwen blind heard card -> audit (LAST SOUND MISSING) -> gated editor rewrites prompt -> second SFX track -> final soundtrack (sink) -> Qwen heard card -> re-audit (SOUND MATCHES), Decide headline kept as side output")
