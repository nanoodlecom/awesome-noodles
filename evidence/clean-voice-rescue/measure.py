"""Score the stored WAVs and unedited recognizer output, offline. Needs NumPy and SciPy."""
import json
from pathlib import Path
import re
import wave

import numpy as np
from scipy.signal import correlate, correlation_lags

HERE = Path(__file__).parent
HZ = 16_000
DIGITS = {"7": "seven", "9": "nine", "12": "twelve", "15": "fifteen"}


def words(s):
    s = s.lower().replace("½", " half ").replace("1/2", " half ")
    return [DIGITS.get(w, w) for w in re.findall(r"[a-z]+|[0-9]+", s)]


def word_errors(script, text, details):
    expected, heard = words(script), words(text)
    d = list(range(len(heard) + 1))
    for a in expected:
        row = [d[0] + 1]
        for i, b in enumerate(heard):
            row.append(min(row[-1] + 1, d[i + 1] + 1, d[i] + (a != b)))
        d = row
    hits = sum(f" {key} " in f" {' '.join(heard)} " for key in details)
    return d[-1], len(expected), hits


def load(case, variant):
    with wave.open(str(HERE / f"{case}-{variant}.wav"), "rb") as f:
        assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, HZ, 2)
        return np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(float)


def si_sdr(ref, out):
    """One constant delay and one gain. Keep missing or extra audio in the error."""
    ref, out = ref - ref.mean(), out - out.mean()
    lags = correlation_lags(len(out), len(ref))
    inside = abs(lags) <= HZ // 4
    corr = correlate(out, ref, method="fft")[inside]
    lag = int(lags[inside][np.argmax(abs(corr))])
    ref = np.pad(ref, (max(0, lag), 0))
    out = np.pad(out, (max(0, -lag), 0))
    n = max(len(ref), len(out))
    ref = np.pad(ref, (0, n - len(ref)))
    out = np.pad(out, (0, n - len(out)))
    target = ref * ((ref @ out) / (ref @ ref))
    energy, error = np.sum(target**2), np.sum((out - target)**2)
    score = 10 * np.log10(energy / error) if energy > 0 else -np.inf
    return score, lag


def main():
    cases = json.loads((HERE / "transcripts.json").read_text())
    for case, data in cases.items():
        ref = load(case, "reference")
        for run in data["runs"]:
            print(f"\n{run['recognizer']}")
            print("Clip / cleaner          SI-SDR   Gain    Lag     Word errors    Details")
            scores = []
            for side, clip in (("before", "noisy"), ("after", run["cleaner"])):
                db, lag = si_sdr(ref, load(case, clip))
                n, total, hits = word_errors(data["script"], run[side], data["details"])
                scores.append((db, n, hits))
                gain = db - scores[0][0]
                print(f"{case + ' / ' + clip:<23} {db:5.2f}  {gain:+6.2f}  {lag:+4}  "
                      f"{n:3}/{total} ({100*n/total:4.1f}%)    {hits}/{len(data['details'])}")
            ok = gain >= 3 and n <= scores[0][1] and hits == len(data["details"])
            print("Passed" if ok else "Missed target")


if __name__ == "__main__":
    main()
