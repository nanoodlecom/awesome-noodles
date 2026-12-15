#!/usr/bin/env python3
"""Offline mock-run validation for extend-the-clip (closed loop). No network
beyond 127.0.0.1, no spend. The continuity classification is verified in
code: for canned card pairs, SUBJECTS / SETTING / ACTION map to exactly one
verdict under the auditor's precedence (UNREADABLE, SEAM BROKEN, ACTION
MISSING, TRUE CONTINUATION), including the signature cases - a subject lost
across the seam is SEAM BROKEN even when the briefed action completed, a
moved subject with the seam otherwise held is ACTION MISSING, and an
incomplete card outranks a perfect score. Canned round 1: the tail card
keeps the woman, the pots and the sunflowers and the action half-completes
(the can is set down), but the cat is gone from the bench, so the mock
editor must demand the cat back and awake; round 2 is carded complete and
re-audits TRUE CONTINUATION. All three video nodes run against tiny local
mp4s served over 127.0.0.1 so the vframes nodes extract real frames, and
the extend request is asserted to carry a hosted video URL (the born-in-
graph path the live probe proved) plus the next-action brief verbatim."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, video_status

GRAPH_PATH = graph_path("extend-the-clip")

PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(kept, total, moved, lost_or_replaced, setting_changed, action, complete):
    if not complete or total == 0:
        return "UNREADABLE"
    if lost_or_replaced or setting_changed:
        return "SEAM BROKEN"
    if action != "COMPLETED" or moved > 0:
        return "ACTION MISSING"
    return "TRUE CONTINUATION"

assert classify(4, 4, 0, 0, False, "COMPLETED", True) == "TRUE CONTINUATION"
assert classify(4, 4, 0, 0, False, "COMPLETED", False) == "UNREADABLE", "incomplete card outranks a perfect score"
assert classify(3, 4, 0, 1, False, "COMPLETED", True) == "SEAM BROKEN", "a lost subject breaks the seam even when the action completed"
assert classify(3, 4, 0, 1, False, "PARTIAL", True) == "SEAM BROKEN", "precedence: seam outranks action"
assert classify(4, 4, 0, 0, True, "COMPLETED", True) == "SEAM BROKEN", "a changed setting breaks the seam"
assert classify(4, 4, 1, 0, False, "COMPLETED", True) == "ACTION MISSING", "an unexplained move is an action fault, seam held"
assert classify(4, 4, 0, 0, False, "PARTIAL", True) == "ACTION MISSING", "a half-done action is missing"
assert classify(4, 4, 0, 0, False, "ABSENT", True) == "ACTION MISSING"
print("extend classification OK: true continuation / unreadable / seam broken (over action missing) / action missing (partial, absent, moved) all classified")

END_CARD = "\n".join([
    "SUBJECTS:",
    "1. a woman in a green apron holding a watering can - CENTRE, pouring water into the middle pot",
    "2. three terracotta pots in a row - CENTRE, standing on the ground, the middle one being watered",
    "3. five tall sunflowers - LEFT THIRD, standing tall behind the fence",
    "4. a tabby cat - RIGHT THIRD, asleep curled on the bench",
    "SETTING: a sunny cottage garden in the morning, soft golden light",
    "MOTION: water still pouring from the can",
    "SCENE: COMPLETE",
])
TAIL_CARD1 = "\n".join([
    "SUBJECTS:",
    "1. a woman in a green apron - CENTRE, standing back with empty hands",
    "2. three terracotta pots in a row - CENTRE, standing on the ground, a watering can on the ground beside the middle one",
    "3. five tall sunflowers - LEFT THIRD, standing tall behind the fence",
    "SETTING: a sunny cottage garden in the morning, soft golden light",
    "ACTION:",
    "1. the woman lowers the watering can and sets it down beside the middle pot",
    "2. the woman steps back from the pots",
    "SCENE: COMPLETE",
])
AUDIT1 = "\n".join([
    "SUBJECT 1: KEPT", "SUBJECT 2: KEPT", "SUBJECT 3: KEPT", "SUBJECT 4: LOST",
    "SUBJECTS: 3 of 4 kept",
    "SETTING: KEPT",
    "ACTION: PARTIAL",
    "VERDICT: SEAM BROKEN",
    "DETAIL: the can was set down as briefed, but the tabby cat that was asleep on the bench is nowhere in the tail card.",
])
NOTES = ("Keep this garden exactly as it is - the same woman in the green apron standing back from the "
         "three terracotta pots with the watering can on the ground beside the middle pot, the same five "
         "tall sunflowers at the left and the same sunny morning light - and bring back the tabby cat on "
         "the bench at the right: it wakes, stretches and sits up on the bench. Keep the same still "
         "camera and the same length, with no cuts, no new subjects and no text.")
TAIL_CARD2 = "\n".join([
    "SUBJECTS:",
    "1. a woman in a green apron - CENTRE, standing back with empty hands",
    "2. three terracotta pots in a row - CENTRE, standing on the ground, a watering can on the ground beside the middle one",
    "3. five tall sunflowers - LEFT THIRD, standing tall behind the fence",
    "4. a tabby cat - RIGHT THIRD, sitting up awake on the bench",
    "SETTING: a sunny cottage garden in the morning, soft golden light",
    "ACTION:",
    "1. the woman lowers the watering can and sets it down beside the middle pot",
    "2. the woman steps back from the pots",
    "3. the tabby cat wakes, stretches and sits up on the bench",
    "SCENE: COMPLETE",
])
AUDIT2 = "\n".join([
    "SUBJECT 1: KEPT", "SUBJECT 2: KEPT", "SUBJECT 3: KEPT", "SUBJECT 4: KEPT",
    "SUBJECTS: 4 of 4 kept",
    "SETTING: KEPT",
    "ACTION: COMPLETED",
    "VERDICT: TRUE CONTINUATION",
    "DETAIL: every subject the source left is present in the same garden, and the briefed action ran to its end state.",
])

with tempfile.TemporaryDirectory(prefix="extend-mock-") as clipdir:
    src = os.path.join(clipdir, "src.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", src], check=True)
    out = os.path.join(clipdir, "out.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=10:size=854x480:rate=24",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", out], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=clipdir, **kw))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    out_url = "http://127.0.0.1:%d/out.mp4" % server.server_address[1]
    src_url = "http://127.0.0.1:%d/src.mp4" % server.server_address[1]

    try:
        with MockNanoGPT() as mock:
            mock.script("POST", "/api/v1/chat/completions", [
                chat_response(END_CARD), chat_response(TAIL_CARD1),
                chat_response(AUDIT1), chat_response(NOTES),
                chat_response(TAIL_CARD2), chat_response(AUDIT2),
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
                decision({"true continuation": 0.06, "seam broken": 0.8,
                          "action missing": 0.09, "unreadable": 0.05}),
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
                assert "asleep curled on the bench" not in rd, "readers must be blind to the end card's contents"
                assert "standing back with empty hands" not in rd, "readers must be blind to the tail card's contents"
                assert "NEXT BRIEF" not in rd, "readers must be blind to the brief"
                assert "image_url" in rd, "readers must carry the sampled frames"
            cm = str(chats[2].json)
            assert "TAIL CARD" in cm and "NEXT BRIEF" in cm and "asleep curled on the bench" in cm, cm[:1200]
            assert result.nodes["editor"].out["text"] == NOTES
            for word in ("verdict", "audit", "card"):
                assert word not in NOTES.lower(), "editor instruction must speak only about the picture"
            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 3, len(vids)
            assert vids[0].json["model"] == "minimax-h3-singularity/image-to-video", vids[0].json.get("model")
            assert "middle terracotta pot" in str(vids[0].json), "the animation must carry the scene + first-action brief"
            assert vids[1].json["model"] == "bytedance-seedance-2-0-mini-video-extend", vids[1].json.get("model")
            assert vids[1].json.get("videoUrl", "").startswith("http"), "the extender must receive a hosted URL, not a data URL"
            assert "tabby cat wakes, stretches and sits up" in str(vids[1].json), "the extension must carry the next-action brief"
            assert vids[2].json["model"] == "blackforestlabs/flux-3/edit-video", vids[2].json.get("model")
            assert vids[2].json["prompt"] == NOTES, "the repair edit must carry the editor's instruction verbatim"
            gens = mock.requests_to("/v1/images/generations")
            assert len(gens) == 1 and gens[0].json["model"] == "meta/muse-image/text-to-image", gens
            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "true continuation", "seam broken", "action missing", "unreadable"], q
            assert result.nodes["audit"].out["text"] == "seam broken"
            assert "VERDICT: SEAM BROKEN" in result.nodes["checker"].out["text"]
            assert "VERDICT: TRUE CONTINUATION" in result.nodes["checker2"].out["text"]
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: scene + first action -> Muse still -> MiniMax H3 first clip -> Gemini end card (subjects + end states) -> Seedance 2.0 Mini extend (hosted URL, next-action brief) -> blind tail card -> audit (SEAM BROKEN, cat lost, action partial) -> gated editor demands the cat back and awake -> FLUX repair -> blind re-read -> re-audit (TRUE CONTINUATION), Decide headline kept as side output")
    finally:
        server.shutdown()
        server.server_close()
