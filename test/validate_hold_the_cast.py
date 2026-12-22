#!/usr/bin/env python3
"""Offline mock-run validation for hold-the-cast (closed loop). No network
beyond 127.0.0.1, no spend. The cast classification is verified in code: for
canned identity/setting/action/cut patterns, the per-shot IDENTITY scores,
SETTING, ACTIONS and CUTS map to exactly one verdict under the auditor's
precedence (RECAST outranks CAST DRIFTED; CAST HELD requires every identity
kept, the setting kept, every action landed and both cuts present),
including the signature cases - an actor who survives the wide shot but
comes back from the close-up with an anchor changed is CAST DRIFTED, not
RECAST, and a film with no cuts at all can never be CAST HELD. Canned
round 1: the blind card shows the close-up's scarf gone and only one cut,
so the mock editor must restate the scarf and the second cut; round 2 holds
every axis and re-audits CAST HELD. Both HappyWan nodes are served a tiny
real MP4 over local HTTP, so both vframes samplers run for real against
ffmpeg. The video requests are asserted to carry reference_images of
length 2 - the tvideo ref-port wire, with image references only."""
import os
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, video_status

GRAPH_PATH = graph_path("hold-the-cast")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(ids, setting, actions, cuts):
    if any(i in ("RECAST", "ABSENT") for i in ids) or setting == "WRONG":
        return "RECAST"
    if (all(i == "KEPT" for i in ids) and setting == "KEPT"
            and all(a == "LANDED" for a in actions) and cuts == "TWO CUTS"):
        return "CAST HELD"
    return "CAST DRIFTED"

K3 = ["KEPT", "KEPT", "KEPT"]
L3 = ["LANDED", "LANDED", "LANDED"]
assert classify(K3, "KEPT", L3, "TWO CUTS") == "CAST HELD"
assert classify(["KEPT", "DRIFTED", "KEPT"], "KEPT", L3, "TWO CUTS") == "CAST DRIFTED", "an anchor changed at the close-up drifts, not recasts"
assert classify(K3, "KEPT", L3, "NO CUTS") == "CAST DRIFTED", "a single continuous take is not the three-shot film"
assert classify(K3, "KEPT", L3, "ONE CUT") == "CAST DRIFTED"
assert classify(["KEPT", "RECAST", "KEPT"], "KEPT", L3, "TWO CUTS") == "RECAST", "a different face after a cut is a recast"
assert classify(["KEPT", "KEPT", "ABSENT"], "KEPT", L3, "TWO CUTS") == "RECAST", "a missing actor is a recast"
assert classify(K3, "WRONG", L3, "TWO CUTS") == "RECAST", "a wrong setting is a recast"
assert classify(K3, "PARTIAL", L3, "TWO CUTS") == "CAST DRIFTED"
assert classify(K3, "KEPT", ["LANDED", "PARTIAL", "LANDED"], "TWO CUTS") == "CAST DRIFTED"
assert classify(K3, "KEPT", ["LANDED", "LANDED", "MISSED"], "TWO CUTS") == "CAST DRIFTED"
print("cast classification OK: cast held / cast drifted (anchor drift, partial setting, partial action, one cut, no cuts) / recast (new face, absent actor, wrong setting) all classified")

# A one-model stand-in for NanoGPT's video catalog. From nanoodle-py 0.10.0 on, a
# resolution goes out only when the catalog lists it for the model.
CATALOG = {"video": [{"id": "alibaba/happy-wan/prime", "supported_parameters": {"parameters": {
    "resolution": {"type": "string", "options": [{"value": "480p"}]},
    "aspect_ratio": {"type": "string"},
    "duration": {"type": "integer"},
    "reference_images": {"type": "array"},
}}}]}

PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

PROMPT1 = ("The woman in @image1, in the rooftop greenhouse in @image2. [0s-4s] SHOT 1 - WIDE "
           "SHOT: hard cut. The woman with voluminous curly red hair, green canvas jacket and "
           "bright yellow scarf walks slowly between the pot rows carrying a blue watering can. "
           "[4s-8s] SHOT 2 - CLOSE-UP: hard cut. Her face and shoulders fill the frame, curly red "
           "hair and yellow scarf; she smiles and tucks a loose curl behind her ear. [8s-12s] "
           "SHOT 3 - MEDIUM SHOT: hard cut. The same woman sets the blue watering can on the "
           "workbench and waves at the camera. Photorealistic, native sound off-screen is fine, "
           "no text, no captions, no subtitles.")
PROMPT2 = ("The woman in @image1, in the rooftop greenhouse in @image2. [0s-4s] SHOT 1 - WIDE "
           "SHOT: hard cut. The woman with voluminous curly red hair, green canvas jacket and "
           "bright yellow scarf walks slowly between the pot rows carrying a blue watering can. "
           "[4s-8s] SHOT 2 - CLOSE-UP: hard cut. Her face and shoulders fill the frame, curly red "
           "hair and the bright yellow scarf clearly at her neck; she smiles and tucks a loose "
           "curl behind her ear. [8s-12s] SHOT 3 - MEDIUM SHOT: hard cut - a clear change of "
           "framing from the close-up. The same woman sets the blue watering can on the workbench "
           "and waves at the camera. Photorealistic, native sound off-screen is fine, no text, "
           "no captions, no subtitles.")
assert len(PROMPT1) <= 900 and len(PROMPT2) <= 900, (len(PROMPT1), len(PROMPT2))
_g = open(GRAPH_PATH).read()
assert _g.count("at most 900 characters") == 2, "director and editor must both carry the 900-character cap"

CARD1 = "\n".join([
    "SHOT 1 (frames 1-2):",
    "FRAMING: wide shot - the whole greenhouse row and the woman's full figure are visible",
    "PERSON: a woman with voluminous curly red hair in a green jacket and yellow scarf, walking between the pot rows carrying a blue watering can",
    "SETTING: a rooftop greenhouse at golden hour, glass roof, terracotta pots on wooden benches",
    "SHOT 2 (frames 3-4):",
    "FRAMING: close-up - her face and shoulders fill the frame",
    "PERSON: the same woman, curly red hair, green jacket at her shoulders, no scarf visible, smiling with one hand at her hair",
    "SETTING: blurred greenhouse glass and pots behind her, warm light",
    "SHOT 3 (frames 5-6):",
    "FRAMING: close-up - her face and shoulders still fill the frame",
    "PERSON: the same woman, curly red hair, hand raised beside her face in a wave",
    "SETTING: blurred greenhouse glass and a wooden bench edge behind her",
])
CARD2 = "\n".join([
    "SHOT 1 (frames 1-2):",
    "FRAMING: wide shot - the whole greenhouse row and the woman's full figure are visible",
    "PERSON: a woman with voluminous curly red hair in a green jacket and yellow scarf, walking between the pot rows carrying a blue watering can",
    "SETTING: a rooftop greenhouse at golden hour, glass roof, terracotta pots on wooden benches",
    "SHOT 2 (frames 3-4):",
    "FRAMING: close-up - her face and shoulders fill the frame",
    "PERSON: the same woman, curly red hair, yellow scarf at her neck, smiling with one hand tucking hair behind her ear",
    "SETTING: blurred greenhouse glass and pots behind her, warm light",
    "SHOT 3 (frames 5-6):",
    "FRAMING: medium shot - the woman from the waist up beside a wooden workbench",
    "PERSON: the same woman, curly red hair, green jacket and yellow scarf, waving at the camera with her right hand, a blue watering can on the bench beside her",
    "SETTING: the rooftop greenhouse, glass roof, pot rows and workbench, warm light",
])
AUDIT1 = "\n".join([
    "SHOT 1 IDENTITY: KEPT",
    "SHOT 2 IDENTITY: DRIFTED",
    "SHOT 3 IDENTITY: KEPT",
    "SETTING: KEPT",
    "SHOT 1 ACTION: LANDED",
    "SHOT 2 ACTION: LANDED",
    "SHOT 3 ACTION: PARTIAL",
    "CUTS: ONE CUT",
    "VERDICT: CAST DRIFTED",
    "FIXES:",
    "1. [4s-8s] restate the bright yellow scarf at her neck in the close-up - it vanished after the first cut.",
    "2. [8s-12s] must open on a hard cut to a MEDIUM SHOT - restate the wider framing, the workbench and the can set down on it.",
])
AUDIT2 = "\n".join([
    "SHOT 1 IDENTITY: KEPT",
    "SHOT 2 IDENTITY: KEPT",
    "SHOT 3 IDENTITY: KEPT",
    "SETTING: KEPT",
    "SHOT 1 ACTION: LANDED",
    "SHOT 2 ACTION: LANDED",
    "SHOT 3 ACTION: LANDED",
    "CUTS: TWO CUTS",
    "VERDICT: CAST HELD",
    "FIXES: none",
])
assert classify(["KEPT", "DRIFTED", "KEPT"], "KEPT", ["LANDED", "LANDED", "PARTIAL"], "ONE CUT") in AUDIT1
assert classify(K3, "KEPT", L3, "TWO CUTS") in AUDIT2

with tempfile.TemporaryDirectory(prefix="cast-mock-") as clipdir:
    clip = os.path.join(clipdir, "clip.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=13:size=854x480:rate=24",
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
                decision({"cast held": 0.8, "cast drifted": 0.12, "recast": 0.08}),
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
            # the director saw both briefs under their labels plus the shot list
            d = str(chats[0].json)
            assert "REFERENCE 1 (the CHARACTER)" in d and "REFERENCE 2 (the SETTING)" in d
            assert "SHOT LIST" in d
            # the readers are blind: no brief or shot-list wording reaches them
            for i in (1, 4):
                body = str(chats[i].json)
                assert "yellow scarf" not in body, "reader must not see the character brief"
                assert "SHOT LIST" not in body and "REFERENCE 1" not in body
                assert "image_url" in body, "readers must carry the sampled frames"
            # the auditors saw spec and card under the marker
            for i in (2, 5):
                body = str(chats[i].json)
                assert "SHOT CARD" in body and "SHOT LIST" in body, body[:400]
            # the editor received the original prompt and the audit, and its
            # output is filmed verbatim in round 2
            e = str(chats[3].json)
            assert "CAST AUDIT" in e and "SHOT 2 IDENTITY: DRIFTED" in e
            assert result.nodes["editor"].out["text"] == PROMPT2
            assert result.nodes["director"].out["text"] == PROMPT1

            imgs = mock.requests_to("/v1/images/generations")
            assert len(imgs) == 2, len(imgs)
            assert all(r.json["model"] == "meta/muse-image/text-to-image" for r in imgs)

            vids = mock.requests_to("/api/generate-video")
            assert len(vids) == 2, len(vids)
            for i, want_prompt in enumerate((PROMPT1, PROMPT2)):
                b = vids[i].json
                assert b["model"] == "alibaba/happy-wan/prime", b.get("model")
                assert b["prompt"] == want_prompt, "film %d must carry the %s prompt verbatim" % (
                    i + 1, "director's" if i == 0 else "editor's")
                refs = b.get("reference_images") or []
                assert len(refs) == 2, "film %d must carry both reference images, got %d" % (i + 1, len(refs))
                assert b.get("resolution") == "480p" and str(b.get("duration")) == "12", b

            dec = mock.requests_to("/api/v1/decisions")
            assert len(dec) == 1
            q = dec[0].json["questions"]["answer"]
            assert q["type"] == "choice" and list(q["criteria"]) == [
                "cast held", "cast drifted", "recast"], q
            assert "VERDICT: CAST HELD" in str(dec[0].json["state"])
            assert result.nodes["audit"].out["text"] == "cast held"
            assert result.nodes["film2"].out["video"] is not None
            print("outputs:", list(result.outputs))
            print("MOCK RUN OK: briefs -> 2 Muse refs -> GLM director (@imageN three-shot prompt) -> HappyWan (2 reference_images, 12s) -> frames -> blind Gemini card -> GLM cast audit (CAST DRIFTED) -> editor restates anchors/cut -> HappyWan again -> blind card -> re-audit (CAST HELD), Decide headline kept as side output")
    finally:
        server.shutdown()
