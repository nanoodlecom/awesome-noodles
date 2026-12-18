#!/usr/bin/env python3
"""Offline mock-run validation for caption-the-clip (closed loop). No network
beyond 127.0.0.1, no spend. The caption classification is verified in code:
for canned per-line TEXT / TIMING scores, the verdict follows the auditor's
precedence (UNREADABLE, SPEECH DRIFTED, CAPTIONS WRONG, CAPTIONS MISSING,
CAPTIONS MISTIMED, CAPTIONS TRUE) - an illegible read outranks everything,
drifted speech outranks any caption score, extra caption words outrank a
missing line, and a complete but mistimed caption set is MISTIMED, not TRUE.
Canned round 1: the take's speech is word-perfect but the captioner drops the
last word of line 2 inside its window, so the mock editor must aim the second
take's delivery at that line (longer pauses around it, slower delivery) while
keeping all three lines verbatim; round 2 captions every line completely and
on time and re-audits CAPTIONS TRUE. Blindness is asserted: the caption
readers receive five frames and the shared ask only, never the card or the
transcript. The captioning requests are asserted to carry the take's hosted
URL and the simple preset, and the second take's request carries the
editor's direction verbatim. All four video nodes run against a tiny local
mp4 with a tone track served over 127.0.0.1, so the vframes and
extractaudio nodes run for real."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, video_status

GRAPH_PATH = graph_path("caption-the-clip")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(readable, speech_exact, extra, texts, timings):
    if not readable:
        return "UNREADABLE"
    if not speech_exact:
        return "SPEECH DRIFTED"
    if extra or any(t == "PARTIAL" for t in texts):
        return "CAPTIONS WRONG"
    if any(t == "MISSING" for t in texts):
        return "CAPTIONS MISSING"
    if any(t != "ON TIME" for t in timings):
        return "CAPTIONS MISTIMED"
    return "CAPTIONS TRUE"

T, P, M = "TRUE", "PARTIAL", "MISSING"
ON, LATE = "ON TIME", "LATE"
assert classify(True, True, False, [T, T, T], [ON, ON, ON]) == "CAPTIONS TRUE"
assert classify(False, True, False, [T, T, T], [ON, ON, ON]) == "UNREADABLE", "an illegible read outranks a perfect score"
assert classify(True, False, False, [T, T, T], [ON, ON, ON]) == "SPEECH DRIFTED", "drifted speech outranks perfect captions"
assert classify(True, False, True, [M, M, M], [ON, ON, ON]) == "SPEECH DRIFTED", "speech drift outranks even extra words and missing lines"
assert classify(True, True, True, [T, T, T], [ON, ON, ON]) == "CAPTIONS WRONG", "extra caption words convict a complete set"
assert classify(True, True, False, [T, P, T], [ON, ON, ON]) == "CAPTIONS WRONG", "a partial line is wrong, not missing"
assert classify(True, True, False, [T, M, T], [ON, ON, ON]) == "CAPTIONS MISSING", "a missing line with nothing wrong is missing"
assert classify(True, True, False, [T, T, T], [ON, LATE, ON]) == "CAPTIONS MISTIMED", "complete but late is mistimed"
print("caption classification OK: true / unreadable / speech drifted (over captions) / captions wrong (extra and partial) / captions missing / captions mistimed all classified")

CARD = "\n".join([
    "SPEAKER: a cheerful harbour tour guide in a yellow rain jacket, on a sunny quay with boats behind her",
    "LINES:",
    "1. Welcome aboard the harbour boat",
    "2. Please keep your hands inside",
    "3. We leave the quay at noon",
    "PACE: Speak slowly, one line at a time, with a clear silent pause between lines, and say nothing else.",
])
BRIEF = ("A cheerful harbour tour guide in a yellow rain jacket stands on a sunny quay, boats moored "
         "behind her, in a steady medium shot facing the camera in bright light. She speaks exactly "
         "these three lines, verbatim and in this order, and nothing else: 'Welcome aboard the "
         "harbour boat.' 'Please keep your hands inside.' 'We leave the quay at noon.' She speaks "
         "slowly, one line at a time, with a clear silent pause between lines. Locked camera, no "
         "cuts, no music, no other voices, and no text, titles or logos anywhere in the picture.")
HEARD = "Welcome aboard the harbour boat. Please keep your hands inside. We leave the quay at noon."
READ1 = "\n".join([
    "FRAME 1: Welcome aboard the",
    "FRAME 2: harbour boat",
    "FRAME 3: Please keep your hands",
    "FRAME 4: NONE",
    "FRAME 5: We leave the quay at noon",
    "CAPTIONS: PRESENT",
    "READ: OK",
])
AUDIT1 = "\n".join([
    "SPEECH: EXACT",
    "LINE 1 TEXT: TRUE", "LINE 1 TIMING: ON TIME",
    "LINE 2 TEXT: PARTIAL", "LINE 2 TIMING: ON TIME",
    "LINE 3 TEXT: TRUE", "LINE 3 TIMING: ON TIME",
    "EXTRA: NONE",
    "VERDICT: CAPTIONS WRONG",
    "DETAIL: the speech was word-perfect, but line 2 lost its last word inside its window.",
])
NOTES = ("Film the same cheerful harbour tour guide in her yellow rain jacket on the same sunny quay, "
         "boats behind her, in a steady medium shot facing the camera. She speaks exactly these three "
         "lines, verbatim and in this order, and nothing else: 'Welcome aboard the harbour boat.' "
         "'Please keep your hands inside.' 'We leave the quay at noon.' She delivers the second line "
         "much more slowly and clearly than the others, with a long silent pause before it and a long "
         "silent pause after it, so the line stands alone. The other two lines stay slow, with clear "
         "pauses between them. Absolute silence outside the three lines: no greeting, no filler words. "
         "Locked camera, no cuts, no music, and no text, titles or logos anywhere in the picture.")
READ2 = "\n".join([
    "FRAME 1: Welcome aboard the",
    "FRAME 2: harbour boat",
    "FRAME 3: Please keep your hands inside",
    "FRAME 4: We leave the quay",
    "FRAME 5: at noon",
    "CAPTIONS: PRESENT",
    "READ: OK",
])
AUDIT2 = "\n".join([
    "SPEECH: EXACT",
    "LINE 1 TEXT: TRUE", "LINE 1 TIMING: ON TIME",
    "LINE 2 TEXT: TRUE", "LINE 2 TIMING: ON TIME",
    "LINE 3 TEXT: TRUE", "LINE 3 TIMING: ON TIME",
    "EXTRA: NONE",
    "VERDICT: CAPTIONS TRUE",
    "DETAIL: every line was captioned completely inside its window and no extra words appeared.",
])

with tempfile.TemporaryDirectory(prefix="caption-mock-") as clipdir:
    clip = os.path.join(clipdir, "clip.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=5:size=854x480:rate=24",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=5",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", clip], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=clipdir, **kw))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    clip_url = "http://127.0.0.1:%d/clip.mp4" % server.server_address[1]

    try:
        with MockNanoGPT() as mock:
            mock.script("POST", "/api/v1/chat/completions", [
                chat_response(CARD), chat_response(BRIEF), chat_response(READ1),
                chat_response(AUDIT1), chat_response(NOTES), chat_response(READ2),
                chat_response(AUDIT2),
            ])
            mock.script("POST", "/api/generate-video", [
                {"status": 200, "json": {"runId": "r1"}},
                {"status": 200, "json": {"runId": "r2"}},
                {"status": 200, "json": {"runId": "r3"}},
                {"status": 200, "json": {"runId": "r4"}},
            ])
            mock.script("GET", "/api/video/status", [
                video_status("COMPLETED", url=clip_url),
                video_status("COMPLETED", url=clip_url),
                video_status("COMPLETED", url=clip_url),
                video_status("COMPLETED", url=clip_url),
            ])
            mock.script("POST", "/api/v1/audio/transcriptions", [
                {"status": 200, "json": {"text": HEARD}},
                {"status": 200, "json": {"text": HEARD}},
            ])

            def decision(probs):
                return {"status": 200, "json": {"answers": {"answer": {
                    "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                    "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
            mock.script("POST", "/api/v1/decisions", [
                decision({"captions true": 0.07, "speech drifted": 0.1,
                          "captions wrong": 0.68, "captions missing": 0.06,
                          "captions mistimed": 0.05, "unreadable": 0.04}),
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
            assert len(chats) == 7, len(chats)
            models = [r.json["model"] for r in chats]
            assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                              "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                              "z-ai/glm-5.3-flash"], models
            # caption readers are blind: frames + the ask only, never the card or transcript
            for i in (2, 5):
                body = str(chats[i].json)
                assert "image_url" in body, "readers must carry the sampled frames"
                assert "SCRIPT CARD" not in body and "Welcome aboard" not in body, "reader must not see the card"
                assert "HEARD" not in body, "reader must not see the transcript"
            # auditor saw the card, the transcript and the frame read under their markers
            cm = str(chats[3].json)
            assert "FRAME CAPTIONS" in cm and "HEARD" in cm and "harbour boat" in cm, cm[:1200]
            assert result.nodes["editor"].out["text"] == NOTES
            for word in ("verdict", "audit", "card"):
                assert word not in NOTES.lower(), "editor direction must speak only about the performance"
            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 4, len(vids)
            assert vids[0].json["model"] == "bytedance/seedance-2.5", vids[0].json.get("model")
            assert vids[0].json["prompt"] == BRIEF, "the first take must carry the filmmaker's brief verbatim"
            assert vids[1].json["model"] == "veed/subtitles", vids[1].json.get("model")
            assert vids[1].json.get("preset") == "simple", vids[1].json
            assert vids[1].json.get("videoUrl", "").startswith("http"), "the captioner must receive a hosted URL, not a data URL"
            assert vids[2].json["model"] == "bytedance/seedance-2.5", vids[2].json.get("model")
            assert vids[2].json["prompt"] == NOTES, "the second take must carry the editor's direction verbatim"
            assert vids[3].json["model"] == "veed/subtitles", vids[3].json.get("model")
            assert vids[3].json.get("videoUrl", "").startswith("http")
            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "captions true", "speech drifted", "captions wrong",
                "captions missing", "captions mistimed", "unreadable"], q
            assert result.nodes["audit"].out["text"] == "captions wrong"
            assert "VERDICT: CAPTIONS WRONG" in result.nodes["checker"].out["text"]
            assert "VERDICT: CAPTIONS TRUE" in result.nodes["checker2"].out["text"]
            assert result.nodes["caps2"].out["video"] is not None
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: brief -> script card -> film brief -> Seedance take -> Whisper transcript + VEED captions -> five frames -> blind caption read -> audit (CAPTIONS WRONG, line 2 partial) -> gated editor aims the second take at line 2 -> Seedance re-take -> Whisper + VEED again -> blind re-read -> re-audit (CAPTIONS TRUE), Decide headline kept as side output")
    finally:
        server.shutdown()
