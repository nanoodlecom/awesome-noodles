#!/usr/bin/env python3
"""Offline mock-run validation for read-my-lips (pure measurement flow).
No network beyond 127.0.0.1, no spend. The lip classification is verified
in code: for canned per-word scores, WORDS READ / SHAPES map to exactly one
verdict under the auditor's precedence (UNREADABLE, SHAPES ONLY, PARTLY
READ, READ CLEARLY) - all-[?] is UNREADABLE even though shapes could be
guessed, shapes with no kept word is SHAPES ONLY, and one kept word
outranks any number of NEAR shapes. Canned run: the blind reader recovers
four of the five designed words and misses the open-jaw word, so the audit
must return PARTLY READ with WORDS READ 4 of 5. Blindness is asserted: the
lip reader's request carries eight sampled frames and the ask only - never
the card, the script or any audio; the sound is discarded by construction
because only frames leave the lipsync node. The lipsync request is
asserted to carry the portrait and the trimmed voice with its own audio
generation off, and the TTS request to carry the cue's script verbatim."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, video_status
from tests.harness import binary_response

GRAPH_PATH = graph_path("read-my-lips")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(scores):
    """scores: per-word KEPT / NEAR / LOST in script order (None = no transcript)."""
    if not scores or all(s == "LOST" for s in scores):
        return "UNREADABLE"
    kept = sum(1 for s in scores if s == "KEPT")
    if kept == len(scores):
        return "READ CLEARLY"
    if kept >= 1:
        return "PARTLY READ"
    return "SHAPES ONLY"

assert classify(["KEPT"] * 5) == "READ CLEARLY"
assert classify(["KEPT", "KEPT", "LOST", "KEPT", "KEPT"]) == "PARTLY READ", "one lost word, four kept"
assert classify(["NEAR"] * 5) == "SHAPES ONLY", "every shape right, no word right"
assert classify(["NEAR", "LOST", "NEAR", "LOST", "NEAR"]) == "SHAPES ONLY"
assert classify(["LOST"] * 5) == "UNREADABLE", "nothing arrived is unreadable"
assert classify(None) == "UNREADABLE", "a missing transcript outranks everything"
assert classify(["KEPT", "NEAR", "NEAR", "NEAR", "NEAR"]) == "PARTLY READ", "one kept word outranks four shapes"
print("lip classification OK: read clearly / partly read / shapes only / unreadable all classified")

CARD = "\n".join([
    "SPEAKER: a weathered marble bust of an elderly Roman harbour keeper, front-facing on a plain dark museum background",
    "SCRIPT: Bold waves calm keep faith.",
    "VISEMES:",
    "1. Bold - lips pressed shut on the B, then opening",
    "2. waves - lips rounded into a small circle on the W",
    "3. calm - jaw dropped wide open on the broad AH vowel",
    "4. keep - lips stretched wide and flat on the EE vowel",
    "5. faith - top teeth resting on the lower lip on the F",
    "VOICE: an old man's voice, low, gravelly and stone-dry",
])
PORTRAIT_PROMPT = ("Photorealistic head-and-shoulders portrait of a weathered marble bust of an elderly "
                   "Roman harbour keeper, front-facing, face large in the frame and level with the camera, "
                   "mouth fully visible and unobstructed, lips closed in a calm neutral expression, plain "
                   "dark background, soft museum light, locked symmetrical straight-on composition.")
CUE = ("Direction: an old man's voice, low, gravelly and stone-dry; speak very slowly and clearly, one word "
       "at a time, with a short pause between every word, exaggerating every mouth movement, and put hard "
       "emphasis on the final word\nScript: Bold waves calm keep faith.")
READ = "\n".join([
    "TRANSCRIPT: Bold waves [?] keep faith",
    "CONFIDENCE: medium",
    "MOUTH NOTES: lips slam shut, then round, then a wide flat stretch and teeth on the lower lip; the open-jaw word fell between frames.",
])
AUDIT = "\n".join([
    "WORD 1 (Bold): KEPT",
    "WORD 2 (waves): KEPT",
    "WORD 3 (calm): LOST",
    "WORD 4 (keep): KEPT",
    "WORD 5 (faith): KEPT",
    "WORDS READ: 4 of 5",
    "SHAPES: 4 of 5",
    "VERDICT: PARTLY READ",
    "DETAIL: four of the five designed shapes were read as their words; the open-jaw word was lost between frames.",
])

with tempfile.TemporaryDirectory(prefix="lipread-mock-") as clipdir:
    voice_wav = os.path.join(clipdir, "voice.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "sine=frequency=220:duration=5",
                    "-c:a", "pcm_s16le", voice_wav], check=True)
    with open(voice_wav, "rb") as f:
        voice_bytes = f.read()
    clip = os.path.join(clipdir, "talk.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=640x480:rate=24",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", clip], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=clipdir, **kw))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    clip_url = "http://127.0.0.1:%d/talk.mp4" % server.server_address[1]

    try:
        with MockNanoGPT() as mock:
            mock.script("POST", "/api/v1/chat/completions", [
                chat_response(CARD), chat_response(PORTRAIT_PROMPT),
                chat_response(CUE), chat_response(READ), chat_response(AUDIT),
            ])
            mock.script("POST", "/v1/images/generations", [
                image_response(b64_list=[PNG]),
            ])
            mock.script("POST", "/api/v1/audio/speech", [
                binary_response(voice_bytes, mime="audio/wav"),
            ])
            mock.script("POST", "/api/generate-video", [
                {"status": 200, "json": {"runId": "r1"}},
            ])
            mock.script("GET", "/api/video/status", [
                video_status("COMPLETED", url=clip_url),
            ])

            def decision(probs):
                return {"status": 200, "json": {"answers": {"answer": {
                    "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                    "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
            mock.script("POST", "/api/v1/decisions", [
                decision({"read clearly": 0.05, "partly read": 0.78,
                          "shapes only": 0.11, "unreadable": 0.06}),
            ])
            wf = Workflow.load(GRAPH_PATH,
                               base_url=mock.base_url, api_key="<redacted>",
                               poll_intervals={"video": 0.01}, timeouts={"video": 10})
            assert not wf.warnings, wf.warnings
            result = wf.run({})
            for nid, run in result.nodes.items():
                print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
            assert not result.errors, result.errors

            chats = mock.requests_to("/api/v1/chat/completions")
            assert len(chats) == 5, len(chats)
            models = [r.json["model"] for r in chats]
            assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                              "z-ai/glm-5.3-flash"], models
            rd = str(chats[3].json)
            assert "Bold waves calm keep faith" not in rd, "the lip reader must be blind to the script"
            assert "LIP CARD" not in rd and "VISEMES" not in rd, "the lip reader must be blind to the card"
            assert rd.count("data:image") == 8, "the lip reader must receive exactly the eight sampled frames"
            assert "audio" not in rd.lower().replace("no audio", ""), "no audio may reach the lip reader"
            cm = str(chats[4].json)
            assert "LIP READ" in cm and "Bold waves" in cm and "[?]" in cm, "the auditor needs the card and the transcript"

            speech = mock.requests_to("/api/v1/audio/speech")
            assert len(speech) == 1 and speech[0].json["model"] == "gemini-3.1-flash-tts-preview", speech
            assert "Bold waves calm keep faith." in str(speech[0].json), "the TTS must perform the cue's script verbatim"

            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 1 and vids[0].json["model"] == "lightricks/ltx-2.5/fast", vids
            vj = str(vids[0].json)
            assert "generateAudio" in vj and "false" in vj.lower(), "the lipsync must not generate its own audio"
            assert result.nodes["cue"].out["text"] == CUE
            assert result.nodes["checker"].out["text"] == AUDIT
            assert "VERDICT: PARTLY READ" in result.nodes["checker"].out["text"]
            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "read clearly", "partly read", "shapes only", "unreadable"], q
            assert result.nodes["audit"].out["text"] == "partly read"
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: brief -> GLM lip card (5 words, 5 visemes) -> GLM portrait prompt -> Muse still -> GLM cue -> Gemini TTS -> trim -> LTX-2.5 lipsync (portrait + voice, generateAudio off) -> 8 silent frames -> blind Gemini lip read (4 of 5 words) -> GLM audit PARTLY READ -> Decide headline")
    finally:
        server.shutdown()
        server.server_close()
