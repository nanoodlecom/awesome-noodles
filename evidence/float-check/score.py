"""Check a Crossing log using only Python 3 and the five printed crate weights."""

import argparse
from itertools import combinations
import json
from pathlib import Path
import re


def manifest(text):
    lines = text.strip().splitlines()
    if len(lines) != 8 or not lines[0].strip():
        raise ValueError("Use a scene, Empty, Gate and five crates on separate lines.")
    for key, line in zip(("Empty", "Gate"), lines[1:3]):
        if not re.fullmatch(key + r" [0-9]{1,3}", line):
            raise ValueError("Expected a whole number after " + key)
    empty, gate = (int(line.split()[1]) for line in lines[1:3])
    crates = {}
    for key, line in zip("ABCDE", lines[3:]):
        if not re.fullmatch(key + r" [1-9][0-9]? [A-Za-z]{1,16}", line):
            raise ValueError("Use a weight from 1 to 99 and a single short name after " + key)
        _, weight, name = line.split()
        crates[key] = int(weight), name.lower()
    if len({name for _, name in crates.values()}) != 5:
        raise ValueError("Give each crate a different name.")
    return empty, gate, crates


def answer_key(text):
    empty, gate, crates = manifest(text)
    answers = {}
    for load in combinations(crates, 3):
        mark = empty + sum(crates[k][0] for k in load)
        result = "ARCH" if mark < gate else "REEF" if mark > gate else "PASS"
        answers["".join(load)] = (mark, result)
    return answers


def measure(cargo, endings):
    answers = answer_key(cargo)
    crates = manifest(cargo)[2]
    seen, correct, cargo_ok, cues, stories = [], [], [], [], []
    extra = 0
    for row in endings.strip().splitlines():
        match = re.fullmatch(r"([A-E]{3}) +([0-9]{1,4}) +(ARCH|PASS|REEF) +(.+)", row.strip())
        if not match or match[1] not in answers:
            extra += 1
            continue
        load, mark, state, story = match.groups()
        seen.append(load)
        stories.append(story.casefold())
        if (int(mark), state) == answers[load]:
            correct.append(load)
        words = set(re.findall("[a-z]+", story.casefold()))
        named = {k for k, (_, name) in crates.items() if name in words}
        if named and named <= set(load):
            cargo_ok.append(load)
            cue = {"ARCH": r"arch", "REEF": r"reef",
                   "PASS": r"(through|clear|reach|arriv|dock|ashore|across|land|slip|glid|sail)"}[answers[load][1]]
            if any(re.match(cue, word) for word in words):
                cues.append(load)
    once = {k for k in answers if seen.count(k) == 1}
    return {
        "correct": len(once.intersection(correct)),
        "cargo": len(once.intersection(cargo_ok)),
        "cargo_and_cue": len(once.intersection(cues)),
        "distinct_endings": len(set(stories)),
        "different_starts": len({tuple(re.findall("[a-z]+", story)[:3]) for story in stories}),
        "clean_order": seen == list(answers) and not extra,
        "winning_loads": [k for k, (_, state) in answers.items() if state == "PASS"],
        "wrong_or_missing": sorted(set(answers) - once.intersection(correct)),
    }


def split_log(log):
    cargo, rest = log.strip().replace("\r\n", "\n").split("\n\nTicket ", 1)
    # An empty reply still leaves a ticket. It scores zero for every load.
    ticket, _, endings = rest.partition("\n\n")
    return cargo, ticket, endings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="Plain text from Crossing log")
    args = parser.parse_args()
    cargo, ticket, endings = split_log(args.log.read_text(encoding="utf-8"))
    print("Ticket", ticket)
    for key, (mark, state) in answer_key(cargo).items():
        print(key, mark, state)
    print(json.dumps(measure(cargo, endings), indent=2))
