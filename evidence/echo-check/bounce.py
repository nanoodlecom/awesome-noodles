#!/usr/bin/env python3
"""Take one attack from a local effect and write it with three distinct echoes."""

from array import array
import argparse
from math import cos, pi
from pathlib import Path
import subprocess
import sys
import wave

RATE = 44100


def render(samples, delay_ms=500, decay=0.6):
    """Isolate up to 100 ms of sound. A short fade prevents a click at the cut."""
    if not 200 <= delay_ms <= 1500 or not 0.35 <= decay <= 0.85:
        raise ValueError("Use 200–1500 ms and a gain of 0.35–0.85 per echo.")
    peak = max(map(abs, samples), default=0)
    if not peak:
        raise ValueError("The source contains no sound.")
    onset = next(i for i, v in enumerate(samples) if abs(v) >= peak / 8)
    start = max(0, onset - RATE // 200)
    shot = samples[start:start+round(0.10*RATE)]
    if len(shot) < RATE // 100:
        raise ValueError("No complete hit. Try a longer clip.")
    fade = min(RATE // 200, len(shot)//2)
    for i in range(fade):
        shot[-1-i] = round(shot[-1-i] * (1 - cos(pi*i / fade)) / 2)
    step = round(delay_ms * RATE / 1000)
    lead = round(0.05 * RATE)
    out = array("h", [0]) * (lead + 3*step + len(shot) + round(0.20*RATE))
    for k in range(4):
        pos = lead + k*step
        out[pos:pos+len(shot)] = array("h", (round(s * decay**k) for s in shot))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--delay-ms", type=int, default=500)
    p.add_argument("--decay", type=float, default=0.6)
    args = p.parse_args()
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file",
        "-i", str(args.source.resolve()), "-t", "30", "-ac", "1", "-ar", str(RATE),
        "-f", "s16le", "-",
    ])
    samples = array("h", raw)
    if sys.byteorder == "big":
        samples.byteswap()
    result = render(samples, args.delay_ms, args.decay)
    if sys.byteorder == "big":
        result.byteswap()
    if args.output.suffix.lower() != ".wav":
        p.error("Choose a .wav destination.")
    with args.output.open("xb") as out, wave.open(out, "wb") as w:
        w.setparams((1, 2, RATE, 0, "NONE", ""))
        w.writeframes(result.tobytes())


if __name__ == "__main__":
    main()
