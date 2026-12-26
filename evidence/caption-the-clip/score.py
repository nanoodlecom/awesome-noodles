#!/usr/bin/env python3
"""Check a short SRT against START END TEXT rows. Run without arguments for the recorded trials."""
import argparse
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
STAMP = r"([0-9]{2}):([0-5][0-9]):([0-5][0-9]),([0-9]{3})"
TIMES = re.compile(STAMP + r" --> " + STAMP)
QUESTIONS = {"umbrella": {3}, "parcel": {2}}


def clock(parts):
    h, m, s, ms = map(int, parts)
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def millis(seconds):
    if not re.fullmatch(r"[0-9]{1,6}(?:\.[0-9]{1,3})?", seconds):
        raise ValueError("Use seconds with up to three decimal places")
    whole, _, fraction = seconds.partition(".")
    return 1000 * int(whole) + int(fraction.ljust(3, "0"))


def transcript(raw):
    rows = []
    for line in raw.splitlines():
        if not line.strip():
            continue
        start, end, text = line.split(maxsplit=2)
        start, end = millis(start), millis(end)
        if end <= start or end >= 360000000 or rows and start < rows[-1][1]:
            raise ValueError(f"Check timing on row {len(rows) + 1}")
        rows.append((start, end, text.strip()))
    if not rows:
        raise ValueError("No caption rows")
    return rows


def words(text):
    # Ignore sentence punctuation and case but retain decimal points,
    # currency signs, numbers, accents, apostrophes and repetitions.
    text = re.sub(r"[.,:;!?]+(?=\s|$)", "", text.replace("’", "'"))
    return [w if any(c.isdigit() for c in w) else w.casefold() for w in text.split()]


def wording(source, shown, question):
    if source.startswith("[") and source.endswith("]"):
        return shown == source
    stop = ".!?" if question is None else "?" if question else ".!"
    first = next((c for c in shown if c.isalpha()), "")
    return bool(shown and (not first or first == first.upper()) and shown[-1] in stop
                and not re.search(r"\bi\b", shown) and words(source) == words(shown))


def packets(srt):
    # Check the subtitle stream using a second, independent parser.
    res = subprocess.run(["ffprobe", "-v", "error", "-f", "srt", "-show_entries",
                          "stream=codec_name,time_base:packet=pts,duration", "-of", "json", "pipe:0"],
                         input=srt.encode(), capture_output=True, check=True)
    report = json.loads(res.stdout)
    if report["streams"] != [{"codec_name": "subrip", "time_base": "1/1000"}]:
        raise ValueError("Expected a SubRip stream in milliseconds")
    return [(int(p["pts"]), int(p["duration"])) for p in report.get("packets", [])]


def grade(raw, srt, sample=None):
    rows = transcript(raw)
    srt = srt.removeprefix("\ufeff").replace("\r\n", "\n").strip("\n")
    blocks = srt.split("\n\n") if srt else []
    parsed = packets(srt)
    problems = {}
    longest = fastest = 0
    for i, (start, end, phrase) in enumerate(rows):
        reasons = []
        parts = blocks[i].split("\n") if i < len(blocks) else []
        stamp = TIMES.fullmatch(parts[1]) if len(parts) >= 3 else None
        if not stamp or parts[0] != str(i + 1):
            reasons.append("missing or malformed cue")
        elif (clock(stamp.groups()[:4]), clock(stamp.groups()[4:])) != (start, end):
            reasons.append("timestamps")
        if i >= len(parsed) or parsed[i] != (start, end - start):
            reasons.append("ffprobe")
        lines = parts[2:]
        shown = " ".join(lines)
        question = i + 1 in QUESTIONS[sample] if sample in QUESTIONS else None
        if not wording(phrase, shown, question):
            reasons.append("words, case or punctuation")
        longest = max([longest, *map(len, lines)])
        if len(lines) not in (1, 2) or any(not s.strip() or len(s) > 36 for s in lines):
            reasons.append("line length or count")
        # Count a line break as the space it replaced.
        rate = 1000 * len(shown) / (end - start)
        fastest = max(fastest, rate)
        if rate > 17:
            reasons.append("over 17 characters per second")
        if reasons:
            problems[str(i + 1)] = reasons
    count = len(rows)
    return dict(cues=count, correct=count-len(problems), final=str(count) not in problems,
                valid=not problems and len(parsed) == len(blocks) == count,
                blocks=len(blocks), packets=len(parsed), maxLine=longest,
                maxCps=round(fastest, 2), issues=problems)


def phrases(srt):
    # Secondary editing check added after seeing an awkward line break.
    rows = srt.strip().split("\n\n")
    bodies = [r.splitlines()[2:] for r in rows]
    stopwords = {"a", "an", "the", "of", "to", "in", "with", "for"}
    hanging = [i for i, lines in enumerate(bodies, 1)
               if any(line.split() and line.split()[-1].lower() in stopwords for line in lines[:-1])]
    pause = len(bodies) >= 2 and bool(re.match(r"Next stop[,.:–—-]", " ".join(bodies[1]), re.I))
    return {"pause": pause, "hanging": hanging}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transcript", type=Path, nargs="?")
    parser.add_argument("subtitles", type=Path, nargs="?")
    args = parser.parse_args()
    if bool(args.transcript) != bool(args.subtitles):
        parser.error("supply both the transcript and the SRT")
    if args.transcript:
        try:
            results = grade(args.transcript.read_text(encoding="utf-8-sig"),
                            args.subtitles.read_text(encoding="utf-8-sig"))
        except ValueError as exc:
            raise SystemExit(str(exc))
        print(json.dumps(results, indent=2))
        raise SystemExit(0 if results["valid"] else 1)
    results = json.loads((HERE / "trials.json").read_text(encoding="utf-8"))
    for run in results["runs"]:
        source = (HERE / run["input"]).read_text(encoding="utf-8")
        reply = (HERE / run["output"]).read_text(encoding="utf-8")
        stats = grade(source, reply, Path(run["input"]).stem)
        if "phrases" in run and phrases(reply) != run["phrases"]:
            raise SystemExit(f"Changed phrase breaks for {run['output']}")
        if stats != run["score"]:
            raise SystemExit(f"Changed score for {run['output']}")
        print(f"{run['output']}  {stats['correct']}/{stats['cues']}  last cue {stats['final']}"
              f"  complete file {stats['valid']}  issues {stats['issues']}")
    negative = results["overlap"]
    try:
        transcript((HERE / negative["input"]).read_text(encoding="utf-8"))
    except ValueError as exc:
        if "row 2" not in str(exc):
            raise
    else:
        raise SystemExit("Expected row two to overlap")
    reply = (HERE / negative["output"]).read_text(encoding="utf-8").strip()
    if (reply == "CHECK TIMING 2") != negative["passed"]:
        raise SystemExit("Changed overlap result")
    print(f"Five-millisecond overlap reported correctly {negative['passed']}")


if __name__ == "__main__":
    main()
