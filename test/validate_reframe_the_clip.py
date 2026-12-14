#!/usr/bin/env python3
"""Offline mock-run validation for reframe-the-clip (closed loop). No network
beyond 127.0.0.1, no spend. The survival classification is verified in code:
for canned card pairs, SUBJECTS / ACTION / ORDER map to exactly one verdict
under the auditor's precedence (UNREADABLE, SUBJECTS CROPPED, ACTION LOST,
TRUE REFRAME), including the signature cases - an edge-third subject missing
from the vertical card is SUBJECTS CROPPED even when every action step
survives, a lost step with every subject kept is ACTION LOST, and an
incomplete card outranks a perfect score. Canned round 1: the vertical card
keeps the gardener and the pots but loses the sunflowers (LEFT THIRD) and the
cat (RIGHT THIRD), so the mock editor must name both in its re-stage
instruction; round 2 is carded complete and re-audits TRUE REFRAME. All three
video nodes run against tiny local mp4s served over 127.0.0.1 so the
vframes nodes extract real frames, and the generated source clip is a tiny
local mp4 with a tone track so the extractaudio + soundtrack nodes run for
real. The still is a tiny local PNG served by the mock image endpoint."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, video_status

GRAPH_PATH = graph_path("reframe-the-clip")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(kept_s, total_s, kept_a, total_a, order_changed, complete):
    if not complete:
        return "UNREADABLE"
    if kept_s < total_s:
        return "SUBJECTS CROPPED"
    if kept_a < total_a or order_changed:
        return "ACTION LOST"
    return "TRUE REFRAME"

assert classify(4, 4, 3, 3, False, True) == "TRUE REFRAME"
assert classify(4, 4, 3, 3, False, False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(2, 4, 3, 3, False, True) == "SUBJECTS CROPPED", "edge subjects lost, every step kept"
assert classify(4, 4, 2, 3, False, True) == "ACTION LOST", "one step lost, every subject kept"
assert classify(4, 4, 3, 3, True, True) == "ACTION LOST", "all steps present but reordered still loses the action"
assert classify(2, 4, 1, 3, True, True) == "SUBJECTS CROPPED", "precedence: subjects outrank action"
print("reframe classification OK: true reframe / unreadable / subjects cropped (over action lost) / action lost (missing and reordered) all classified")

SRC_CARD = "\n".join([
    "SUBJECTS:",
    "1. a woman in a green apron holding a watering can - CENTRE",
    "2. three terracotta pots in a row - CENTRE",
    "3. five tall sunflowers - LEFT THIRD",
    "4. a tabby cat asleep on a bench - RIGHT THIRD",
    "ACTION:",
    "1. the woman lifts the watering can",
    "2. water pours from the can into the middle pot",
    "3. the cat stays asleep on the bench",
    "CAMERA: still, one wide shot",
    "SCENE: COMPLETE",
])
VERT_CARD = "\n".join([
    "SUBJECTS:",
    "1. a woman in a green apron holding a watering can - CENTRE",
    "2. three terracotta pots in a row - CENTRE",
    "ACTION:",
    "1. the woman lifts the watering can",
    "2. water pours from the can into the middle pot",
    "3. the cat stays asleep on the bench",
    "CAMERA: still, one fixed view",
    "SCENE: COMPLETE",
])
AUDIT1 = "\n".join([
    "SUBJECT 1: KEPT", "SUBJECT 2: KEPT", "SUBJECT 3: CROPPED", "SUBJECT 4: CROPPED",
    "SUBJECTS: 2 of 4 kept",
    "STEP 1: KEPT", "STEP 2: KEPT", "STEP 3: KEPT",
    "ACTION: 3 of 3 steps kept",
    "ORDER: SAME",
    "CAMERA: STATIC",
    "VERDICT: SUBJECTS CROPPED",
    "DETAIL: the centre held, but the sunflowers at the left edge and the cat at the right edge never appear in the vertical card.",
])
NOTES = ("Re-stage this vertical clip wider so the whole garden fits the 9:16 frame: keep the woman in the "
         "green apron pouring into the middle terracotta pot at the centre, and bring the five tall "
         "sunflowers in at the left edge and the tabby cat asleep on the bench in at the right edge, all "
         "visible in the frame. Keep the same action in the same order, the same still camera, the same "
         "length and the vertical 9:16 format, with no cuts, no new subjects and no text.")
CORR_CARD = "\n".join([
    "SUBJECTS:",
    "1. a woman in a green apron holding a watering can - CENTRE",
    "2. three terracotta pots in a row - CENTRE",
    "3. five tall sunflowers - LEFT THIRD",
    "4. a tabby cat asleep on a bench - RIGHT THIRD",
    "ACTION:",
    "1. the woman lifts the watering can",
    "2. water pours from the can into the middle pot",
    "3. the cat stays asleep on the bench",
    "CAMERA: still, one wide shot",
    "SCENE: COMPLETE",
])
AUDIT2 = "\n".join([
    "SUBJECT 1: KEPT", "SUBJECT 2: KEPT", "SUBJECT 3: KEPT", "SUBJECT 4: KEPT",
    "SUBJECTS: 4 of 4 kept",
    "STEP 1: KEPT", "STEP 2: KEPT", "STEP 3: KEPT",
    "ACTION: 3 of 3 steps kept",
    "ORDER: SAME",
    "CAMERA: STATIC",
    "VERDICT: TRUE REFRAME",
    "DETAIL: every carded subject, edge thirds included, and every step survived into the vertical frame.",
])

# tiny real clips: the upload carries a tone track; the mock edits are silent
with tempfile.TemporaryDirectory(prefix="reframe-mock-") as clipdir:
    src = os.path.join(clipdir, "src.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", src], check=True)
    out = os.path.join(clipdir, "out.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=480x854:rate=24",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", out], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=clipdir, **kw))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    out_url = "http://127.0.0.1:%d/out.mp4" % server.server_address[1]
    src_url = "http://127.0.0.1:%d/src.mp4" % server.server_address[1]

    try:
        with MockNanoGPT() as mock:
            mock.script("POST", "/api/v1/chat/completions", [
                chat_response(SRC_CARD), chat_response(VERT_CARD),
                chat_response(AUDIT1), chat_response(NOTES),
                chat_response(CORR_CARD), chat_response(AUDIT2),
            ])
            mock.script("POST", "/v1/images/generations", [
                image_response(b64_list=[PNG]),
            ])
            mock.script("POST", "/api/generate-video", [
                {"status": 200, "json": {"runId": "r1"}},
                {"status": 200, "json": {"runId": "r2"}},
                {"status": 200, "json": {"runId": "r3"}},
            ])
            mock.script("GET", "/api/video/status", [
                video_status("COMPLETED", url=src_url),
                video_status("COMPLETED", url=out_url),
                video_status("COMPLETED", url=out_url),
            ])

            def decision(probs):
                return {"status": 200, "json": {"answers": {"answer": {
                    "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                    "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
            mock.script("POST", "/api/v1/decisions", [
                decision({"true reframe": 0.06, "subjects cropped": 0.8,
                          "action lost": 0.09, "unreadable": 0.05}),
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
            assert len(chats) == 6, len(chats)
            models = [r.json["model"] for r in chats]
            assert models == ["google/gemini-3.8-flash", "google/gemini-3.8-flash",
                              "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
            for i in (0, 1, 4):
                rd = str(chats[i].json)
                assert "SOURCE CARD" not in rd and "VERTICAL CARD" not in rd, "readers must be blind to the cards"
                assert "image_url" in rd, "readers must carry the sampled frames"
            cm = str(chats[2].json)
            assert "VERTICAL CARD" in cm and "tabby cat asleep on a bench" in cm, cm[:1200]
            assert result.nodes["editor"].out["text"] == NOTES
            for word in ("verdict", "audit", "card"):
                assert word not in NOTES.lower(), "editor instruction must speak only about the picture"
            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 3, len(vids)
            assert vids[0].json["model"] == "minimax-h3-singularity/image-to-video", vids[0].json.get("model")
            assert "tabby cat sleeps on a bench" in str(vids[0].json), "the animation must carry the scene brief"
            assert "MOTION:" in str(vids[0].json), "the animation must carry the motion brief"
            assert vids[1].json["model"] == "veed/reframe", vids[1].json.get("model")
            assert vids[1].json.get("captions") == "none", vids[1].json
            assert vids[1].json.get("videoUrl", "").startswith("http"), "the reframer must receive a hosted URL, not a data URL"
            assert vids[2].json["model"] == "blackforestlabs/flux-3/edit-video", vids[2].json.get("model")
            assert vids[2].json["prompt"] == NOTES, "the repair edit must carry the editor's instruction verbatim"
            gens = mock.requests_to("/v1/images/generations")
            assert len(gens) == 1 and gens[0].json["model"] == "meta/muse-image/text-to-image", gens
            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "true reframe", "subjects cropped", "action lost", "unreadable"], q
            assert result.nodes["audit"].out["text"] == "subjects cropped"
            assert "VERDICT: SUBJECTS CROPPED" in result.nodes["checker"].out["text"]
            assert "VERDICT: TRUE REFRAME" in result.nodes["checker2"].out["text"]
            assert result.nodes["final"].out["video"] is not None
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: scene brief -> Muse still -> MiniMax H3 born-wide clip (hosted URL) -> Gemini source card (subjects + positions) -> VEED reframe -> blind vertical card -> audit (SUBJECTS CROPPED) -> gated editor names the lost edge subjects -> FLUX re-stage -> blind re-read -> re-audit (TRUE REFRAME) -> source sound re-attached, Decide headline kept as side output")
    finally:
        server.shutdown()
        server.server_close()
