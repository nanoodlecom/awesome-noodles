"""Run the saved voice cleanup graph locally with two known clips. No paid calls."""
import io
import wave

from recipe_validation import MockNanoGPT, Workflow, graph_path
from nanoodle import NanoodleError
from tests.harness import binary_response

path = graph_path("clean-voice-rescue")


def clip(value, hz=16000):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as f:
        f.setparams((1, 2, hz, 0, "NONE", "NONE"))
        f.writeframes(value.to_bytes(2, "little", signed=True) * hz)
    return buf.getvalue()


with MockNanoGPT() as server:
    wf = Workflow.load(path, base_url=server.base_url, api_key="test-key")
    assert not wf.warnings, wf.warnings
    original, cleaned = clip(4096), clip(-4096, hz=8000)
    try:
        wf.run({})
    except NanoodleError:
        pass
    else:
        raise AssertionError("expected a missing recording")
    assert not server.requests

    speech, asr = "/api/v1/audio/speech", "/api/v1/audio/transcriptions"
    link = server.base_url + "/voice.wav"
    # Some runners fetch the clip again to estimate duration.
    server.script("GET", "/voice.wav", [binary_response(original, mime="audio/wav")] * 2)
    server.script("POST", speech, binary_response(cleaned, mime="audio/wav"))
    server.script("POST", asr, [
        {"json": {"transcription": "Gate eleven"}},
        {"json": {"transcription": "Gate seven"}},
    ])
    result = wf.run({"raw.audio": link})
    assert not result.errors and not result.gated
    jobs = server.requests_to(speech)
    assert len(jobs) == 1 and jobs[0].json["audio"] == link
    assert jobs[0].json["model"] == "veed/clean-audio"
    fetches = len(server.requests_to("/voice.wav", "GET"))
    assert fetches in (1, 2)
    reads = server.requests_to(asr)
    assert len(reads) == 2
    # The two branches can run concurrently. Match each reply to its request.
    replies = {}
    for req, reply in zip(reads, ["Gate eleven", "Gate seven"]):
        # Recent runners preserve the 8 kHz WAV. Older versions resample it
        # to 16 kHz. In both cases check the full duration and the signal.
        before = original in req.body
        assert not (before and cleaned in req.body)
        rate = 8000 if cleaned in req.body else 16000
        with wave.open(io.BytesIO(req.body[req.body.index(b"RIFF"):]), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, rate, 2)
            assert f.getnframes() == rate
            f.setpos(rate // 2)
            level = int.from_bytes(f.readframes(1), "little", signed=True)
        assert abs(level - (4096 if before else -4096)) <= 1
        assert b"audio/wav" in req.body
        assert b"elevenlabs/scribe-v3" in req.body
        assert b"Gate " not in req.body
        replies["before" if before else "after"] = reply
    assert set(replies) == {"before", "after"}
    for key, text in replies.items():
        assert result.nodes[key].out["text"] == text
    assert len(server.requests) == 3 + fetches, server.requests
print("Voice note cleanup passed. One isolation pass and the same recognizer on two distinct sources.")
