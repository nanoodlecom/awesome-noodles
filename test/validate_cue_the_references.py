#!/usr/bin/env python3
"""Offline mock-run validation for cue-the-references (closed loop). No network
beyond 127.0.0.1, no spend. The cue classification is verified in code: for
canned entrance/identity/state patterns, SETTING / CHARACTER ENTRANCE /
CHARACTER IDENTITY / PROP ENTRANCE / PROP STATE map to exactly one verdict
under the auditor's precedence (CAST LOST outranks CUES DRIFTED; ALL CUES
LANDED requires every axis on cue), including the signature cases - a cast
member present from the first frame is EARLY (a drift, not a loss), and a
prop that arrives but never rises is CUES DRIFTED, not CAST LOST. Canned
round 1: the blind card shows the keeper already standing in the opening
frame with the lantern still down at the end, so the mock editor must
restate the empty opening and the raise; round 2 lands every cue and
re-audits ALL CUES LANDED. Both PixVerse nodes are served a tiny real MP4
over local HTTP, so both vframes samplers run for real against ffmpeg.
The video requests are asserted to carry reference_images of length 3 -
the tvideo ref-port wire no other catalog graph uses."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, video_status

GRAPH_PATH = graph_path("cue-the-references")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(setting, char_entrance, identity, prop_entrance, prop_state):
    if char_entrance == "NEVER" or prop_entrance == "NEVER" or setting == "WRONG":
        return "CAST LOST"
    if (char_entrance == "ON CUE" and prop_entrance == "ON CUE"
            and identity == "KEPT" and setting == "KEPT" and prop_state == "RAISED"):
        return "ALL CUES LANDED"
    return "CUES DRIFTED"

assert classify("KEPT", "ON CUE", "KEPT", "ON CUE", "RAISED") == "ALL CUES LANDED"
assert classify("KEPT", "EARLY", "KEPT", "EARLY", "DOWN") == "CUES DRIFTED", "early cast + unraised prop drifts"
assert classify("KEPT", "ON CUE", "KEPT", "ON CUE", "DOWN") == "CUES DRIFTED", "arrived but never raised is drift, not loss"
assert classify("KEPT", "NEVER", "MOOT", "ON CUE", "RAISED") == "CAST LOST", "a missing cast member is a loss"
assert classify("KEPT", "ON CUE", "KEPT", "NEVER", "MOOT") == "CAST LOST", "a missing prop is a loss"
assert classify("WRONG", "ON CUE", "KEPT", "ON CUE", "RAISED") == "CAST LOST", "a wrong setting is a loss"
assert classify("PARTIAL", "ON CUE", "KEPT", "ON CUE", "RAISED") == "CUES DRIFTED"
assert classify("KEPT", "LATE", "KEPT", "ON CUE", "RAISED") == "CUES DRIFTED"
assert classify("KEPT", "ON CUE", "DRIFTED", "ON CUE", "RAISED") == "CUES DRIFTED"
print("cue classification OK: all cues landed / cues drifted (early, late, partial, drifted, unraised) / cast lost (never, wrong setting) all classified")

# A one-model stand-in for NanoGPT's video catalog. From nanoodle-py 0.10.0 on, a
# resolution goes out only when the catalog lists it for the model.
CATALOG = {"video": [{"id": "pixverse-v7", "supported_parameters": {"parameters": {
    "resolution": {"type": "string", "options": [{"value": "480p"}]},
    "aspect_ratio": {"type": "string"},
    "duration": {"type": "integer"},
    "reference_images": {"type": "array"},
}}}]}

PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

PROMPT1 = ("The harbour keeper in @image1, carrying the brass lantern in @image2, walks the stone "
           "quay in @image3. [0s-2s] The quay stands empty, no person, no lantern. [2s-5s] The "
           "keeper enters from the left with the lantern down at his side, stops near the centre "
           "and raises it high above his head. Photorealistic, the camera stays still, no text, no captions.")
PROMPT2 = ("The harbour keeper in @image1, carrying the brass lantern in @image2, walks the stone "
           "quay in @image3. [0s-2s] The quay stands completely empty - @image1 and @image2 are "
           "nowhere in the frame. [2s-5s] The keeper enters from the left with the lantern down at "
           "his side, stops near the centre and raises it high above his head, flame glowing. "
           "Photorealistic, the camera stays still, no text, no captions.")
assert len(PROMPT1) <= 600 and len(PROMPT2) <= 600, (len(PROMPT1), len(PROMPT2))
_g = open(GRAPH_PATH).read()
assert _g.count("at most 600 characters") == 2, "director and editor must both carry the 600-character cap"

CARD1 = "\n".join([
    "FRAME 1 (opening):",
    "SETTING: a stone harbour quay at dawn, fishing boats moored at the left, calm water, a lighthouse in the mist",
    "PERSON: an older man with a grey beard in a yellow oilskin coat and red knitted beanie, standing still near the centre",
    "LANTERN: a brass lantern held down at his side",
    "FRAME 2 (about 2 seconds):",
    "SETTING: the same stone quay, boats at the left, lighthouse in the mist",
    "PERSON: the same man in the yellow coat and red beanie, standing near the centre",
    "LANTERN: the brass lantern still held down at his side",
    "FRAME 3 (about 4 seconds):",
    "SETTING: the same stone quay at dawn",
    "PERSON: the same man, standing near the centre, arm at his side",
    "LANTERN: the brass lantern held down low at his side",
])
CARD2 = "\n".join([
    "FRAME 1 (opening):",
    "SETTING: a stone harbour quay at dawn, fishing boats moored at the left, calm water, a lighthouse in the mist",
    "PERSON: absent",
    "LANTERN: absent",
    "FRAME 2 (about 2 seconds):",
    "SETTING: the same stone quay, boats at the left, lighthouse in the mist",
    "PERSON: an older man with a grey beard in a yellow oilskin coat and red knitted beanie, walking in from the left",
    "LANTERN: a brass lantern carried down at his side",
    "FRAME 3 (about 4 seconds):",
    "SETTING: the same stone quay at dawn",
    "PERSON: the same man, stopped near the centre, one arm raised high",
    "LANTERN: the brass lantern raised high above his head, glowing warmly",
])
AUDIT1 = "\n".join([
    "SETTING: KEPT",
    "CHARACTER ENTRANCE: EARLY",
    "CHARACTER IDENTITY: KEPT",
    "PROP ENTRANCE: EARLY",
    "PROP STATE: DOWN",
    "VERDICT: CUES DRIFTED",
    "FIXES:",
    "1. @image1 must not appear before 2s - restate the [0s-2s] span as the empty quay alone, with @image1 and @image2 nowhere in the frame.",
    "2. @image2 must end raised - restate the [2s-5s] span so the keeper raises the lantern high above his head and it glows.",
])
AUDIT2 = "\n".join([
    "SETTING: KEPT",
    "CHARACTER ENTRANCE: ON CUE",
    "CHARACTER IDENTITY: KEPT",
    "PROP ENTRANCE: ON CUE",
    "PROP STATE: RAISED",
    "VERDICT: ALL CUES LANDED",
    "FIXES: none",
])
assert classify("KEPT", "EARLY", "KEPT", "EARLY", "DOWN") in AUDIT1
assert classify("KEPT", "ON CUE", "KEPT", "ON CUE", "RAISED") in AUDIT2

with tempfile.TemporaryDirectory(prefix="cue-mock-") as clipdir:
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
                chat_response(PROMPT1), chat_response(CARD1), chat_response(AUDIT1),
                chat_response(PROMPT2), chat_response(CARD2), chat_response(AUDIT2),
            ])
            mock.script("POST", "/v1/images/generations", [
                image_response(b64_list=[PNG]), image_response(b64_list=[PNG]),
                image_response(b64_list=[PNG]),
            ])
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
                decision({"cues landed": 0.8, "cues drifted": 0.12, "cast lost": 0.08}),
            ])
            wf = Workflow.load(GRAPH_PATH, catalog=CATALOG,
                               base_url=mock.base_url, api_key="<redacted>",
                               poll_intervals={"video": 0.01}, timeouts={"video": 10})
            assert not wf.warnings, wf.warnings
            result = wf.run({})
            for nid, run in result.nodes.items():
                print(f"  node {nid:10s} status={run.status} cost={run.cost_usd}")
            assert not result.errors, result.errors

            chats = mock.requests_to("/api/v1/chat/completions")
            assert len(chats) == 6, len(chats)
            models = [r.json["model"] for r in chats]
            assert models == ["z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                              "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                              "google/gemini-3.8-flash", "z-ai/glm-5.3-flash"], models
            # the director saw all three briefs under their labels plus the script
            d = str(chats[0].json)
            assert "REFERENCE 1 (the CHARACTER)" in d and "REFERENCE 2 (the PROP)" in d
            assert "REFERENCE 3 (the SETTING)" in d and "TIMELINE SCRIPT" in d
            # the readers are blind: no brief or script wording reaches them
            for i in (1, 4):
                body = str(chats[i].json)
                assert "oilskin" not in body, "reader must not see the character brief"
                assert "TIMELINE SCRIPT" not in body and "REFERENCE 1" not in body
                assert "image_url" in body, "readers must carry the sampled frames"
            # the auditors saw spec and card under the marker
            for i in (2, 5):
                body = str(chats[i].json)
                assert "FRAME CARD" in body and "TIMELINE SCRIPT" in body, body[:400]
            # the editor received the original prompt and the audit, and its
            # output is filmed verbatim in round 2
            e = str(chats[3].json)
            assert "CUE AUDIT" in e and "CHARACTER ENTRANCE: EARLY" in e
            assert result.nodes["editor"].out["text"] == PROMPT2
            assert result.nodes["director"].out["text"] == PROMPT1

            imgs = mock.requests_to("/v1/images/generations")
            assert len(imgs) == 3, len(imgs)
            assert all(r.json["model"] == "meta/muse-image/text-to-image" for r in imgs)

            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 2, len(vids)
            for i, want_prompt in enumerate((PROMPT1, PROMPT2)):
                b = vids[i].json
                assert b["model"] == "pixverse-v7", b.get("model")
                assert b["prompt"] == want_prompt, "film %d must carry the %s prompt verbatim" % (
                    i + 1, "director's" if i == 0 else "editor's")
                refs = b.get("reference_images") or []
                assert len(refs) == 3, "film %d must carry all three reference images, got %d" % (i + 1, len(refs))
                assert b.get("resolution") == "480p" and str(b.get("duration")) == "5", b

            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "cues landed", "cues drifted", "cast lost"], q
            assert "VERDICT: ALL CUES LANDED" in str(dec[0].json["state"])
            assert result.nodes["audit"].out["text"] == "cues landed"
            assert result.nodes["film2"].out["video"] is not None
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: briefs -> 3 Muse refs -> GLM director (@imageN timeline prompt) -> PixVerse V7 (3 reference_images) -> frames -> blind Gemini card -> GLM cue audit (CUES DRIFTED) -> editor restates cues -> PixVerse V7 again -> blind card -> re-audit (ALL CUES LANDED), Decide headline kept as side output")
    finally:
        server.shutdown()
