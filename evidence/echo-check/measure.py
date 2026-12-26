#!/usr/bin/env python3
"""Count isolated attacks in a short echo cue using Python 3 and FFmpeg."""

from array import array
import argparse
import json
from math import log10
from pathlib import Path
import subprocess
import sys

RATE = 16000
FRAME_MS = 5
BLOCK = RATE * FRAME_MS // 1000


def pcm(path):
    """Decode local audio as mono PCM at the analysis rate."""
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file",
        "-i", str(Path(path).resolve()), "-t", "30", "-ac", "1", "-ar", str(RATE),
        "-f", "s16le", "-",
    ])
    samples = array("h", raw)
    if sys.byteorder == "big":
        samples.byteswap()
    return samples


def envelope(samples):
    power = [sum(x*x for x in samples[i:i+BLOCK]) / BLOCK
             for i in range(0, len(samples), BLOCK)]
    ref = max(power, default=0)
    if ref == 0:
        return [-120.0] * len(power)
    return [10 * log10(max(p / ref, 1e-12)) for p in power]


def score(samples):
    db = envelope(samples)
    peaks = []
    # An attack must clear the relative floor, be distinct from the previous
    # attack and rise by 12 dB over a 20 ms trough in the preceding 50 ms.
    # A single quiet 5 ms frame is common within reverberation.
    width = 20 // FRAME_MS
    for i, level in enumerate(db):
        if level < -32:
            continue
        if peaks:
            if i - peaks[-1] < 100 // FRAME_MS:
                continue
            trough = min(max(db[j:j+width]) for j in range(i-50//FRAME_MS, i-width+1))
            if level - trough < 12:
                continue
        peaks.append(max(range(i, min(i+80//FRAME_MS, len(db))), key=db.__getitem__))
    times = [i * FRAME_MS for i in peaks]
    levels = [db[i] for i in peaks]
    gaps = [b - a for a, b in zip(times, times[1:])]
    tail = db[-120//FRAME_MS:]
    checks = {
        "four_attacks": len(times) == 4,
        "even_gaps": len(gaps) == 3 and all(400 <= gap <= 600 for gap in gaps),
        "falling_levels": len(levels) == 4 and all(a - b >= 1 for a, b in zip(levels, levels[1:])),
        "quiet_tail": bool(peaks) and len(tail) == 120//FRAME_MS and max(tail) < -30,
    }
    return {
        "attacks_ms": times,
        "gaps_ms": gaps,
        "relative_db": [round(x, 1) for x in levels],
        "tail_db": round(max(tail, default=-120), 1),
        "checks": checks,
        "passed": sum(checks.values()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    for path in args.files:
        print(path.name, json.dumps(score(pcm(path))))
