#!/usr/bin/env python3
"""Offline mock-run validation for dub-the-clip (closed loop). No network
beyond 127.0.0.1, no spend. The dub classification is verified in code: for
canned fact-score pairs, FACTS / END map to exactly one verdict under the
auditor's precedence (UNREADABLE, END CUT OFF, FACTS LOST, MEANING KEPT),
including the signature case - every fact kept except the last, which is
END CUT OFF outranking FACTS LOST - and a changed middle fact with the end
intact, which is FACTS LOST. Canned round 1: the German dub's
back-translation drops the last fact (stall twelve), so the mock editor
must compress the script; round 2 back-translates complete and re-audits
MEANING KEPT. The two TTS nodes are served a tiny real MP3 and the upload
is a tiny real MP4 with a tone track, so the extractaudio and soundtrack
nodes run for real against local ffmpeg."""
import os
import subprocess
import tempfile

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path

GRAPH_PATH = graph_path("dub-the-clip")

# ---- classification, mirroring the auditor's definitions + precedence ----
def classify(scores, intelligible=True):
    """scores: per-fact KEPT / CHANGED / LOST in card order."""
    if not intelligible or not scores or all(s != "KEPT" for s in scores):
        return "UNREADABLE"
    if scores[-1] != "KEPT":
        return "END CUT OFF"
    if any(s != "KEPT" for s in scores):
        return "FACTS LOST"
    return "MEANING KEPT"

assert classify(["KEPT"] * 8) == "MEANING KEPT"
assert classify(["KEPT"] * 7 + ["LOST"]) == "END CUT OFF", "last fact lost outranks facts lost"
assert classify(["KEPT"] * 7 + ["CHANGED"]) == "END CUT OFF", "last fact changed is still a lost ending"
assert classify(["KEPT", "CHANGED"] + ["KEPT"] * 6) == "FACTS LOST", "middle fact changed, end intact"
assert classify(["LOST"] + ["KEPT"] * 7) == "FACTS LOST", "first fact lost, end intact"
assert classify(["LOST"] * 8) == "UNREADABLE", "nothing kept is unreadable"
assert classify(["KEPT"] * 8, intelligible=False) == "UNREADABLE", "no intelligible speech outranks a perfect score"
print("dub classification OK: meaning kept / end cut off (lost and changed) / facts lost (middle and first) / unreadable all classified")

ORIGINAL = "Fresh sourdough, still warm from the oven, two loaves for $5. Today only at Stall 12."
CARD = "\n".join([
    "TRANSCRIPT: " + ORIGINAL,
    "FACTS:",
    "1. fresh",
    "2. sourdough",
    "3. still warm from the oven",
    "4. two loaves",
    "5. five dollars",
    "6. today only",
    "7. stall twelve",
    "LAST FACT: stall twelve",
    "WORDS: 16",
])
SCRIPT1 = ("Frisches Sauerteigbrot, noch warm aus dem Ofen, zwei Laibe fuer fuenf Dollar, "
           "nur heute an Stand zwoelf!")
SCRIPT2 = "Sauerteig, noch warm, zwei Laibe fuenf Dollar, nur heute, Stand zwoelf!"
GERMAN_HEARD1 = ("Frisches Sauerteigbrot, noch warm aus dem Ofen, zwei Laibe fuer fuenf Dollar, "
                 "nur heute an Stand")
GERMAN_HEARD2 = SCRIPT2
BACK1 = "Fresh sourdough, still warm from the oven, two loaves for five dollars, today only at the stall"
BACK2 = "Sourdough, still warm, two loaves five dollars, today only, stall twelve"
AUDIT1 = "\n".join([
    "FACT 1: KEPT", "FACT 2: KEPT", "FACT 3: KEPT", "FACT 4: KEPT",
    "FACT 5: KEPT", "FACT 6: KEPT", "FACT 7: LOST",
    "FACTS: 6 of 7 kept", "END: CUT OFF", "VERDICT: END CUT OFF",
    "DETAIL: every fact but the last survived; the stall number never reached the listener.",
])
AUDIT2 = "\n".join([
    "FACT 1: KEPT", "FACT 2: KEPT", "FACT 3: KEPT", "FACT 4: KEPT",
    "FACT 5: KEPT", "FACT 6: KEPT", "FACT 7: KEPT",
    "FACTS: 7 of 7 kept", "END: KEPT", "VERDICT: MEANING KEPT",
    "DETAIL: the compressed script carried every fact and its ending landed inside the clip.",
])

with tempfile.TemporaryDirectory(prefix="dub-mock-") as clipdir:
    src = os.path.join(clipdir, "src.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=duration=6:size=854x480:rate=24",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", src], check=True)
    voice_mp3 = os.path.join(clipdir, "voice.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                    "-i", "sine=frequency=660:duration=3",
                    "-c:a", "libmp3lame", voice_mp3], check=True)
    with open(voice_mp3, "rb") as f:
        voice_bytes = f.read()
    with open(src, "rb") as f:
        src_bytes = f.read()

    from recipe_validation import MockNanoGPT as _M  # noqa: F401  (binary_response import below)
    from tests.harness import binary_response

    with MockNanoGPT() as mock:
        mock.script("POST", "/api/v1/chat/completions", [
            chat_response(CARD), chat_response(SCRIPT1), chat_response(BACK1),
            chat_response(AUDIT1), chat_response(SCRIPT2), chat_response(BACK2),
            chat_response(AUDIT2),
        ])
        mock.script("POST", "/api/v1/audio/speech", [
            binary_response(voice_bytes), binary_response(voice_bytes),
        ])
        mock.script("POST", "/api/v1/audio/transcriptions", [
            {"status": 200, "json": {"text": ORIGINAL}},
            {"status": 200, "json": {"text": GERMAN_HEARD1}},
            {"status": 200, "json": {"text": GERMAN_HEARD2}},
        ])

        def decision(probs):
            return {"status": 200, "json": {"answers": {"answer": {
                "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
        mock.script("POST", "/api/v1/decisions", [
            decision({"meaning kept": 0.08, "facts lost": 0.12,
                      "end cut off": 0.74, "unreadable": 0.06}),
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
        assert models == ["z-ai/glm-5.3-flash"] * 7, models
        # translator saw the card and the language, and the card only via the clerk
        assert "DUB LANGUAGE" in str(chats[1].json) and "German" in str(chats[1].json)
        assert "LAST FACT: stall twelve" in str(chats[1].json)
        # back-translators are blind to the card: they receive a transcript only
        for i in (2, 5):
            body = str(chats[i].json)
            assert "FACTS:" not in body and "LAST FACT" not in body, "back-translator must not see the card"
        # auditor saw card + back-translation under its marker
        assert "BACK-TRANSLATION" in str(chats[3].json) and "LAST FACT" in str(chats[3].json)
        # editor output is the compressed script, spoken verbatim by the second voice
        assert result.nodes["editor"].out["text"] == SCRIPT2
        speech = mock.requests_to("/api/v1/audio/speech")
        assert len(speech) == 2, len(speech)
        assert SCRIPT1 in str(speech[0].json), speech[0].json
        assert speech[1].json["input"] == SCRIPT2, "the repair voice must speak the editor's script verbatim"
        assert all(s.json["model"] == "Minimax-Speech-2.8-HD" for s in speech)
        dec = mock.requests_to("/api/v1/decisions")
        assert len(dec) == 1
        q = dec[0].json["questions"]["answer"]
        assert q["type"] == "choice" and list(q["criteria"]) == [
            "meaning kept", "facts lost", "end cut off", "unreadable"], q
        assert result.nodes["audit"].out["text"] == "end cut off"
        assert "VERDICT: END CUT OFF" in result.nodes["checker"].out["text"]
        assert "VERDICT: MEANING KEPT" in result.nodes["checker2"].out["text"]
        assert result.nodes["final"].out["video"] is not None
        assert result.nodes["dub1"].out["video"] is not None
        print("outputs:", list(result.outputs))
        print("MOCK RUN OK: upload -> extract audio -> Whisper transcript -> fact card -> GLM German dub script -> MiniMax voice -> soundtrack dub -> Whisper -> back-translation -> audit (END CUT OFF) -> gated editor compresses -> second voice -> final soundtrack (sink) -> Whisper -> back-translation -> re-audit (MEANING KEPT), Decide headline kept as side output")
