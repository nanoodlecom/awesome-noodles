#!/usr/bin/env python3
"""Check recorded Morse riddles or one new card using only standard Python."""

import argparse
import json
from pathlib import Path
import re

# International Morse A–Z ordered by signal length, then dot before dash.
# Derive the reference independently of the letter rows shown to the model.
MORSE = {}
for width, letters in enumerate(("ET", "IANM", "SURWDKGO", "HVF L PJBXCYZQ  "), 1):
    for index, char in enumerate(letters):
        if char != " ":
            MORSE[char] = f"{index:0{width}b}".replace("0", ".").replace("1", "-")

INVALID = "Try one or two words with A to Z, up to 12 letters."
ROW = re.compile(r"([A-Z]) ([.-]{1,4}) ([█·]+) \+([037])")


def reference(answer):
    """Expected tuples of letter, dots/dashes, keyed beats and final pause."""
    words = answer.upper().split()
    rows = []
    for word in words:
        for ch in word:
            code = MORSE[ch]
            strip = "·".join("█" * (3 if x == "-" else 1) for x in code)
            rows.append([ch, code, strip, 3])
        rows[-1][3] = 7
    rows[-1][3] = 0
    return rows


def score(answer, text):
    """The clue's meaning needs a human. Check length and answer leakage here."""
    lines = [x.strip() for x in text.strip().splitlines() if x.strip()]
    # A final paragraph on how to play is appended by the free Join step.
    if lines and lines[-1].startswith("Share HINT and SEND."):
        lines.pop()
    words = answer.split()
    if not 1 <= len(words) <= 2 or not re.fullmatch("[a-zA-Z]{1,12}", "".join(words)):
        return {"asked_to_retry": lines == [INVALID]}

    target = " ".join(words).upper()
    expected = reference(target)
    code = " / ".join(" ".join(MORSE[ch] for ch in word) for word in target.split())
    hint, signal, answer_line = (lines + [""] * 3)[:3]
    clue = hint.removeprefix("HINT ")
    hint_words = re.findall("[A-Z]+", clue.upper())
    clue_ok = (hint.startswith("HINT ") and 1 <= len(clue.split()) <= 14 and bool(hint_words)
               and not set(target.split()).intersection(hint_words))
    groups = [v for v in signal.removeprefix("SEND ").split() if v != "/"]
    rows = lines[3:]
    letter_hits = row_hits = timing_hits = 0
    received = ""
    for i, (letter, marks, strip, rest) in enumerate(expected):
        if i < len(groups) and groups[i] == marks:
            letter_hits += 1
        match = ROW.fullmatch(rows[i]) if i < len(rows) else None
        if match:
            ch, pattern, bars, gap = match.groups()
            row_hits += (ch, pattern) == (letter, marks)
            timing_hits += (ch, bars, int(gap)) == (letter, strip, rest)
            received += bars + "·" * int(gap)
    needed = "".join(strip + "·" * rest for _, _, strip, rest in expected)
    timing_ok = len(rows) == len(expected) == timing_hits and received == needed
    send_ok = signal == "SEND " + code
    structure_ok = answer_line == "ANSWER " + target and len(expected) == len(rows) == row_hits
    return {
        "letters": len(expected), "send_correct": letter_hits,
        "rows_correct": row_hits, "timed_rows_correct": timing_hits,
        "expected_beats": len(needed), "expected_marks": sum(len(r[1]) for r in expected),
        "send_exact": send_ok, "timing_exact": timing_ok, "clue_format": clue_ok,
        "card_exact": structure_ok and send_ok and timing_ok and clue_ok,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("answer", nargs="?")
    p.add_argument("file", nargs="?", type=Path)
    args = p.parse_args()
    if args.answer is not None or args.file is not None:
        if not args.answer or not args.file:
            p.error('Supply both an answer and a card file, e.g. "Blue Balloon" card.txt')
        result = score(args.answer, args.file.read_text(encoding="utf-8"))
        print(json.dumps(result, indent=2))
        return 0 if result.get("card_exact") or result.get("asked_to_retry") else 1

    saved = json.loads(Path(__file__).with_name("trials.json").read_text(encoding="utf-8"))
    for trial in saved["runs"]:
        result = score(trial["answer"], trial["output"])
        if trial["metrics"] != result:
            raise ValueError(f"Changed result for {trial['id']}")
        print(trial["id"], json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
