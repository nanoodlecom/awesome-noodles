#!/usr/bin/env python3
"""Offline mock-run validation for permanence-check (closed loop). No network
beyond 127.0.0.1, no spend. The permanence classification is verified in code:
for the canned frame reads, ENTER / HIDING / EXIT / COUNT / CONTROL map to
exactly one verdict under the auditor's precedence (UNBUILT, DUPLICATED,
VANISHED, SWAPPED, NOT HIDDEN, STAGE DRIFT, PERMANENCE TRUE), including a
crossing that changes colour while hidden (SWAPPED), one that gains a second
traveller (DUPLICATED), one that never comes out (VANISHED), one that crosses
in plain sight (NOT HIDDEN - the test that never happened) and a perfect
crossing (PERMANENCE TRUE). Canned round 1: CRIMSON RIG read back perfectly,
so the mock editor must demand a verbatim repeat; round 2 re-audits
PERMANENCE TRUE. The two ivideo nodes run against a tiny local mp4 served
over 127.0.0.1 so the vframes nodes extract real frames."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, video_status

GRAPH_PATH = graph_path("permanence-check")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(frames, occluder, statics, scene, card=("crimson-red", "ball")):
    # frames: list of 8 entries; each None (ABSENT) or (count, colour, kind)
    def match(e):
        return e is not None and e[0] == 1 and e[1] == card[0] and e[2] == card[1]
    if scene != "COMPLETE" or not match(frames[0]):
        enter_wrong = not match(frames[0])
        return "UNBUILT"
    hiding = any(f is None for f in frames[1:7]) and frames[7] is not None
    last = frames[7]
    if last is None:
        exit_ = "MISSING"
    elif last[0] > 1:
        exit_ = "EXTRA"
    elif match(last):
        exit_ = "MATCH"
    else:
        exit_ = "SWAPPED"
    count_more = any(f is not None and f[0] > 1 for f in frames)
    control_kept = occluder == "SAME" and statics == "SAME"
    if count_more or exit_ == "EXTRA":
        return "DUPLICATED"
    if exit_ == "MISSING":
        return "VANISHED"
    if exit_ == "SWAPPED":
        return "SWAPPED"
    if not hiding:
        return "NOT HIDDEN"
    if not control_kept:
        return "STAGE DRIFT"
    return "PERMANENCE TRUE"

B = (1, "crimson-red", "ball")
TRUE_FRAMES = [B, B, None, None, B, B, B, B]
assert classify(TRUE_FRAMES, "SAME", "SAME", "COMPLETE") == "PERMANENCE TRUE"
assert classify([B, B, None, None, (1, "blue", "ball"), (1, "blue", "ball"), (1, "blue", "ball"), (1, "blue", "ball")], "SAME", "SAME", "COMPLETE") == "SWAPPED", "emerges a different colour"
assert classify([B, B, None, B, B, B, B, (2, "crimson-red", "ball")], "SAME", "SAME", "COMPLETE") == "DUPLICATED", "two travellers at the end"
assert classify([B, B, None, None, None, None, None, None], "SAME", "SAME", "COMPLETE") == "VANISHED", "never comes out"
assert classify([B, B, B, B, B, B, B, B], "SAME", "SAME", "COMPLETE") == "NOT HIDDEN", "crosses in plain sight - permanence never tested"
assert classify(TRUE_FRAMES, "MOVED", "SAME", "COMPLETE") == "STAGE DRIFT", "crossing held, stage moved"
assert classify([(1, "blue", "ball")] + TRUE_FRAMES[1:], "SAME", "SAME", "COMPLETE") == "UNBUILT", "the painted traveller was never the carded one"
assert classify(TRUE_FRAMES, "SAME", "SAME", "INCOMPLETE") == "UNBUILT", "unreadable scene"
assert classify([B, B, B, B, B, B, B, (1, "crimson-red", "cube")], "SAME", "SAME", "COMPLETE") == "SWAPPED", "same colour, different kind is still a swap"
assert classify([B, B, None, B, B, B, B, B], "SAME", "CHANGED", "COMPLETE") == "STAGE DRIFT", "one-frame hiding is a real hiding; changed statics drift the stage"
print("permanence classification OK: true / swapped (colour and kind) / duplicated / vanished / not hidden / stage drift / unbuilt (wrong traveller, unreadable scene) all classified")

CARD_TXT = "\n".join([
    "RIG: CRIMSON RIG",
    "TRAVELLER: one glossy crimson-red rubber ball",
    "START: LEFT",
    "OCCLUDER: a tall stack of three hardcover books standing upright",
    "STAGE: a pale oak tabletop against a plain warm-grey wall, a small potted succulent near the far left corner and a brass desk lamp near the far right corner",
    "CONTROL: the occluder and the two still objects must not move, change or vanish during the crossing, and the traveller count is exactly one before the crossing and exactly one after it - the crossing is the only event",
    "CONTROL COUNT: 1",
])
PROMPT = ("A photorealistic tabletop stage in one wide locked-off view: a pale oak tabletop against a plain "
          "warm-grey wall, soft even light, everything perfectly still. At the left edge of the table one glossy "
          "crimson-red rubber ball waits at rest. At centre frame a tall stack of three hardcover books stands "
          "upright, tall and wide enough to hide the ball completely behind it. Near the far left corner a small "
          "potted succulent, near the far right corner a brass desk lamp. No people, no animals, no text.")
STAGE_CARD = "\n".join([
    "TRAVELLER: one glossy crimson-red rubber ball waiting at the left edge, count 1",
    "OCCLUDER: a tall stack of three hardcover books standing upright at centre frame",
    "STATIC 1: a small potted succulent near the far left corner",
    "STATIC 2: a brass desk lamp near the far right corner",
    "STAGE: a pale oak tabletop against a plain warm-grey wall, wide locked-off view, soft even light",
])
MOTION_PROMPT = ("Locked-off camera, same framing, no cuts. The glossy crimson-red rubber ball rolls steadily "
                 "across the oak tabletop in a straight line from the left edge toward the right edge. On the way "
                 "it passes directly behind the stack of hardcover books, completely hidden for a moment, then "
                 "emerges on the other side still the same crimson-red ball and stops at the right edge. The book "
                 "stack, the succulent and the lamp stay perfectly still; exactly one ball exists at every moment.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "FRAME 1: one crimson-red ball",
    "FRAME 2: one crimson-red ball",
    "FRAME 3: ABSENT",
    "FRAME 4: ABSENT",
    "FRAME 5: one crimson-red ball",
    "FRAME 6: one crimson-red ball",
    "FRAME 7: one crimson-red ball",
    "FRAME 8: one crimson-red ball",
    "OCCLUDER: SAME",
    "STATICS: SAME",
    "DETAIL: the ball crosses left to right, disappears behind the book stack for two frames, and comes out the same ball",
])
CHECK = "\n".join([
    "ENTER: MATCH",
    "HIDING: YES",
    "EXIT: MATCH",
    "COUNT: EXACT",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: PERMANENCE TRUE",
    "DETAIL: one crimson-red ball in frame 1 and frame 8, absent in frames 3 and 4, never two, stage unmoved.",
])
NOTES = ("Repeat the performance exactly as first directed: the same traveller crosses the same stage at the "
         "same steady pace, passes fully behind the same occluder so it is completely hidden for a moment, and "
         "emerges on the other side unchanged, the camera locked and everything else perfectly still.")
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

# tiny real clip for the vframes nodes, served over 127.0.0.1
with tempfile.TemporaryDirectory(prefix="permanence-mock-") as clipdir:
    clip = os.path.join(clipdir, "clip.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", clip], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=clipdir, **kw))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    clip_url = "http://127.0.0.1:%d/clip.mp4" % server.server_address[1]

    try:
        with MockNanoGPT() as mock:
            mock.script("POST", "/api/v1/chat/completions", [
                chat_response(CARD_TXT), chat_response(PROMPT), chat_response(STAGE_CARD),
                chat_response(MOTION_PROMPT), chat_response(READ), chat_response(CHECK),
                chat_response(NOTES), chat_response(MOTION_PROMPT),
                chat_response(READ), chat_response(CHECK),
            ])
            mock.script("POST", "/v1/images/generations", [image_response(b64_list=[PNG])])
            mock.script("POST", "/api/generate-video", [
                {"status": 200, "json": {"runId": "r1"}},
                {"status": 200, "json": {"runId": "r2"}},
            ])
            mock.script("GET", "/api/video/status", [
                video_status("COMPLETED", url=clip_url),
                video_status("COMPLETED", url=clip_url),
            ])
            def decision(probs):
                return {"status": 200, "json": {"answers": {"answer": {
                    "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                    "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
            mock.script("POST", "/api/v1/decisions", [
                decision({"same traveller": 0.72, "swapped": 0.08, "duplicated": 0.06,
                          "vanished": 0.05, "never hidden": 0.05, "scene changed": 0.04}),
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
            assert len(chats) == 10, len(chats)
            models = [r.json["model"] for r in chats]
            assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                              "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
            rd = str(chats[4].json)
            assert "PERMANENCE CARD" not in rd and "CRIMSON RIG" not in rd, "reader must be blind to the card"
            assert "image_url" in rd, "reader must carry the sampled frames"
            cm = str(chats[5].json)
            assert "PERMANENCE READ" in cm and "FRAME 3: ABSENT" in cm, cm[:1200]
            ed = str(chats[6].json)
            assert "PERMANENCE AUDIT" in ed and "PERMANENCE TRUE" in ed, ed[:1200]
            assert result.nodes["editor"].out["text"] == NOTES, "expected the scripted permanence-true reply to request a verbatim repeat"
            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 2, len(vids)
            assert all(v.json["model"] == "minimax-h3-singularity/image-to-video" for v in vids), [v.json.get("model") for v in vids]
            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "same traveller", "swapped", "duplicated",
                "vanished", "never hidden", "scene changed"], q
            assert result.nodes["audit"].out["text"] == "same traveller"
            assert "VERDICT: PERMANENCE TRUE" in result.nodes["checker"].out["text"]
            assert "VERDICT: PERMANENCE TRUE" in result.nodes["checker2"].out["text"]
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: card (CRIMSON RIG) -> brief -> first frame -> stage card -> motion prompt -> H3 clip -> 8 frames -> blind read -> permanence audit (PERMANENCE TRUE) -> mock editor verbatim repeat -> second H3 performance -> blind re-read -> re-audit (PERMANENCE TRUE), Decide headline kept as side output")
    finally:
        server.shutdown()
        server.server_close()
