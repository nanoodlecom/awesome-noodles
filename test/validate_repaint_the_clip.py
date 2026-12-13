#!/usr/bin/env python3
"""Offline mock-run validation for repaint-the-clip (closed loop). No network
beyond 127.0.0.1, no spend. The preservation classification is verified in
code: for canned card pairs, SUBJECTS / ACTION / CAMERA / LOOK map to exactly
one verdict under the auditor's precedence (UNREADABLE, SUBJECTS LOST, ACTION
DRIFTED, STYLE WEAK, FAITHFUL RESTYLE), including a subject replaced only in
material (kept — a clay gardener is the same gardener), a reordered action
(drifted even when every step is present) and a faithful restyle whose look
fully lands. Canned round 1: CLAY STORY read back faithful, so the mock
editor must demand a same-style polish that changes nothing; round 2
re-audits FAITHFUL RESTYLE. The two vedit nodes run against a tiny local mp4
served over 127.0.0.1 so the vframes nodes extract real frames, and the
uploaded source clip is a tiny local mp4 with a tone track so the
extractaudio + soundtrack nodes run for real."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, video_status

GRAPH_PATH = graph_path("repaint-the-clip")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(kept_s, total_s, kept_a, total_a, order_changed, camera_same, look, complete):
    if not complete:
        return "UNREADABLE"
    if kept_s < total_s:
        return "SUBJECTS LOST"
    if kept_a < total_a or order_changed:
        return "ACTION DRIFTED"
    if look != "APPLIED":
        return "STYLE WEAK"
    return "FAITHFUL RESTYLE"

assert classify(3, 3, 3, 3, False, True, "APPLIED", True) == "FAITHFUL RESTYLE"
assert classify(3, 3, 3, 3, False, True, "APPLIED", False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(2, 3, 3, 3, False, True, "APPLIED", True) == "SUBJECTS LOST", "one missing subject"
assert classify(3, 3, 2, 3, False, True, "APPLIED", True) == "ACTION DRIFTED", "one missing step"
assert classify(3, 3, 3, 3, True, True, "APPLIED", True) == "ACTION DRIFTED", "all steps present but reordered still drifts"
assert classify(3, 3, 3, 3, False, False, "APPLIED", True) == "FAITHFUL RESTYLE", "camera is reported, not a verdict axis on its own"
assert classify(3, 3, 3, 3, False, True, "WEAK", True) == "STYLE WEAK"
assert classify(3, 3, 3, 3, False, True, "WRONG", True) == "STYLE WEAK", "a wrong look and a weak look share the headline"
assert classify(2, 3, 1, 3, True, False, "WRONG", True) == "SUBJECTS LOST", "precedence: subjects outrank action, style and camera"
print("restyle classification OK: faithful / unreadable / subjects lost / action drifted (missing and reordered) / style weak (weak and wrong) all classified")

CARD_TXT = "\n".join([
    "CARD: CLAY STORY",
    "STYLE: stop-motion plasticine clay — every surface hand-modelled clay with soft fingerprint texture and matte colours, shapes slightly chunky, light soft and even, nothing glossy or photographic",
    "KEEP: the same subjects, the same action in the same order, the same camera and framing, the same length; only materials, light and colour change",
])
INSTR = ("Restyle this whole clip as stop-motion plasticine clay: every surface hand-modelled clay with soft "
         "fingerprint texture and matte colours, shapes slightly chunky, light soft and even, nothing glossy or "
         "photographic, in every frame from first to last. Keep the same subjects doing the same action in the "
         "same order, the same camera and framing and the same length, with no cuts. Add no new subjects, drop "
         "none, and include no text, titles or logos.")
SRC_CARD = "\n".join([
    "SUBJECTS: 1. a gardener holding a watering can; 2. three terracotta pots; 3. a tabby cat asleep on a bench",
    "ACTION: 1. the gardener lifts the watering can; 2. water pours from the can into the first pot; 3. the cat stays asleep on the bench",
    "CAMERA: still, one wide shot",
    "LOOK: photoreal daylight, natural colours",
    "SCENE: COMPLETE",
])
NEW_CARD = "\n".join([
    "SUBJECTS: 1. a clay gardener holding a clay watering can; 2. three clay pots; 3. a clay tabby cat asleep on a clay bench",
    "ACTION: 1. the gardener lifts the watering can; 2. water pours from the can into the first pot; 3. the cat stays asleep on the bench",
    "CAMERA: still, one wide shot",
    "LOOK: plasticine clay, matte colours, soft even light",
    "SCENE: COMPLETE",
])
CHECK = "\n".join([
    "SUBJECTS: 3 of 3 kept",
    "ACTION: 3 of 3 steps kept, in order",
    "CAMERA: SAME",
    "LOOK: APPLIED",
    "VERDICT: FAITHFUL RESTYLE",
    "DETAIL: every subject and step survived the repaint and every frame wears the clay look.",
])
NOTES = ("Re-apply the same stop-motion plasticine clay look — hand-modelled clay surfaces, soft fingerprint "
         "texture, matte colours, soft even light — and change nothing else: the same gardener, pots and "
         "sleeping cat, the same pour in the same order, the same still wide camera and the same length.")

# tiny real clips: the upload carries a tone track; the mock "repaint" is silent
with tempfile.TemporaryDirectory(prefix="repaint-mock-") as clipdir:
    src = os.path.join(clipdir, "src.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", src], check=True)
    out = os.path.join(clipdir, "out.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", out], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=clipdir, **kw))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    out_url = "http://127.0.0.1:%d/out.mp4" % server.server_address[1]

    try:
        with open(src, "rb") as f:
            src_bytes = f.read()
        with MockNanoGPT() as mock:
            mock.script("POST", "/api/v1/chat/completions", [
                chat_response(CARD_TXT), chat_response(INSTR),
                chat_response(SRC_CARD), chat_response(NEW_CARD),
                chat_response(CHECK), chat_response(NOTES),
                chat_response(NEW_CARD), chat_response(CHECK),
            ])
            mock.script("POST", "/api/generate-video", [
                {"status": 200, "json": {"runId": "r1"}},
                {"status": 200, "json": {"runId": "r2"}},
            ])
            mock.script("GET", "/api/video/status", [
                video_status("COMPLETED", url=out_url),
                video_status("COMPLETED", url=out_url),
            ])

            def decision(probs):
                return {"status": 200, "json": {"answers": {"answer": {
                    "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                    "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
            mock.script("POST", "/api/v1/decisions", [
                decision({"faithful restyle": 0.74, "style weak": 0.1,
                          "action drifted": 0.09, "subjects lost": 0.07}),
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
            assert len(chats) == 8, len(chats)
            models = [r.json["model"] for r in chats]
            assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "google/gemini-3.8-flash",
                              "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
            for i in (2, 3, 6):
                rd = str(chats[i].json)
                assert "CLAY STORY" not in rd and "RESTYLE CARD" not in rd, "readers must be blind to the card"
                assert "image_url" in rd, "readers must carry the sampled frames"
            cm = str(chats[4].json)
            assert "SOURCE ACTION CARD" in cm and "RESTYLED ACTION CARD" in cm, cm[:1200]
            assert "water pours from the can" in cm
            assert result.nodes["editor"].out["text"] == NOTES
            for word in ("verdict", "audit", "card"):
                assert word not in NOTES.lower(), "editor instruction must speak only about the picture"
            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 2, len(vids)
            assert all(v.json["model"] == "blackforestlabs/flux-3/edit-video" for v in vids), [v.json.get("model") for v in vids]
            assert "plasticine clay" in str(vids[0].json["prompt"]), vids[0].json
            assert vids[1].json["prompt"] == NOTES, "the repair edit must carry the editor's instruction verbatim"
            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "faithful restyle", "style weak", "action drifted", "subjects lost"], q
            assert result.nodes["audit"].out["text"] == "faithful restyle"
            assert "VERDICT: FAITHFUL RESTYLE" in result.nodes["checker"].out["text"]
            assert "VERDICT: FAITHFUL RESTYLE" in result.nodes["checker2"].out["text"]
            assert result.nodes["final"].out["video"] is not None
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: upload -> card (CLAY STORY) -> edit instruction -> FLUX repaint -> 5 frames -> blind source card + blind restyled card -> preservation audit (FAITHFUL RESTYLE) -> gated editor same-style polish -> second FLUX edit -> blind re-read -> re-audit (FAITHFUL RESTYLE) -> original sound re-attached, Decide headline kept as side output")
    finally:
        server.shutdown()
        server.server_close()
