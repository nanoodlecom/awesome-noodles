#!/usr/bin/env python3
"""Check all four mosaic cards and two full runs of rewrite-check offline.

Run python3 test/validate_rewrite.py with the nanoodle-py checkout next to
this repo or give its location in NANOODLE_PY. The card checks use the
rules printed in the prompt. Mock replies test which instructions and
pictures reach each step when the first drawing passes or needs a repair.
"""
import re
from pathlib import Path

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, read_graph

GRAPH_PATH = graph_path("rewrite-check")
GRAPH = read_graph(GRAPH_PATH)
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["checker"]["fields"]["system"] == NODES["checker2"]["fields"]["system"]
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
assert {link["from"]["node"] for link in GRAPH["links"] if link["to"]["node"] == "editor"} == {"j2"}
DIRECTOR_SYS = NODES["director"]["fields"]["system"]

def expand(axiom, rules, n):
    s = axiom
    for _ in range(n):
        s = "".join(rules[c] for c in s)
    return s


def seq_word(axiom, rules, n):
    # The common mistake is replacing the new Bs in the same round.
    previous = expand(axiom, rules, n - 1)
    return previous.replace("A", rules["A"]).replace("B", rules["B"])


blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    axiom = re.search(r"AXIOM: ([AB]) ", block).group(1)
    rules = dict(re.findall(r"([AB]) becomes ([AB]+)", re.search(r"RULES: (.+)", block).group(1)))
    rounds = int(re.search(r"ROUNDS: (\d)", block).group(1))
    fin = re.search(r"FINALWORD: ([AB]+)", block).group(1)
    short = re.search(r"SHORTWORD: ([AB]+)", block).group(1)
    seq = re.search(r"SEQWORD: ([AB]+)", block).group(1)
    mir = re.search(r"MIRRORWORD: ([AB]+)", block).group(1)
    assert fin == expand(axiom, rules, rounds), (name, "final")
    assert short == expand(axiom, rules, rounds - 1), (name, "short")
    assert seq == seq_word(axiom, rules, rounds), (name, "seq")
    assert mir == fin[::-1], (name, "mirror")
    assert len({fin, short, seq, mir}) == 4, name
    assert rounds == 2 and set(fin) == {"A", "B"}, (name, fin)
    assert name not in CARDS, name
    CARDS[name] = (axiom, rules, rounds, fin, short, seq, mir)
# An error in this example should fail even if the prompt and its answer
# change together. Check the printed walkthrough against the same rows.
examples = {
    "SUN TERRACE": ("A", "BBA", "AA", "BBA", "AAAABBA"),
    "HARBOR STEPS": ("B", "AB", "AAB", "AAB", "ABABAAB"),
    "ORCHARD WALL": ("A", "BAA", "BA", "BAA", "BABAABAA"),
    "NIGHT MARKET": ("A", "BAB", "AB", "BAB", "ABBABAB"),
}
assert CARDS.keys() == examples.keys()
note = Path(GRAPH_PATH).with_name("rewrite-check.NOTE.txt").read_text(encoding="utf-8")
rows = [" ".join(row.split()) for row in note.splitlines()]
for name, example in examples.items():
    axiom, rules, _, fin, short, _, _ = CARDS[name]
    assert (axiom, rules["A"], rules["B"], short, fin) == example, name
    assert " ".join((name, *example)) in rows, name


def audit(fin, short, seq, mir, read, scene="COMPLETE"):
    if scene != "COMPLETE" or "?" in read:
        return "UNREADABLE", None
    tiles = sum(1 for a, b in zip(fin, read) if a == b)
    if read == fin:
        return "EXPANSION TRUE", tiles
    if read == short:
        return "ONE ROUND SHORT", tiles
    if read == seq:
        return "SEQUENTIAL", tiles
    if read == mir:
        return "MIRRORED", tiles
    return "TILES DRIFTED", tiles

def change_fourth(word):
    return word[:3] + ("B" if word[3] == "A" else "A") + word[4:]


for name, (_, _, _, fin, short, seq, mir) in CARDS.items():
    card = (fin, short, seq, mir)
    assert audit(*card, fin) == ("EXPANSION TRUE", len(fin))
    assert audit(*card, short)[0] == "ONE ROUND SHORT"
    assert audit(*card, seq)[0] == "SEQUENTIAL"
    assert audit(*card, mir)[0] == "MIRRORED"
    assert audit(*card, change_fourth(fin)) == ("TILES DRIFTED", len(fin) - 1)
    assert audit(*card, fin + "A") == ("TILES DRIFTED", len(fin))
    assert audit(*card, fin[:-1] + "?") == ("UNREADABLE", None)
    assert audit(*card, fin, scene="INCOMPLETE") == ("UNREADABLE", None)
    print(name, "passed both rounds and all six verdicts")

_, _, _, FIN, SHORT, SEQ, MIR = CARDS["SUN TERRACE"]
bad = change_fourth(FIN)

def spaced(w):
    return " ".join(w)


CARD = "\n".join([
    "CARD: SUN TERRACE",
    "AXIOM: A (the starting word is the single letter A)",
    "RULES: A becomes BBA; B becomes AA (every letter is replaced by its output, all at once, each round)",
    "ROUNDS: 2",
    f"FINALWORD: {FIN} (the word after 2 parallel rounds, computed in code by a rewriting engine; {len(FIN)} tiles)",
    f"SHORTWORD: {SHORT} (the word after only 1 round - the strip if the painter stopped one round early)",
    f"SEQWORD: {SEQ} (the word if the last round was done one rule at a time, A first then B, as the law describes - a different, longer word)",
    f"MIRRORWORD: {MIR} (the FINALWORD read backwards)",
    "KEEP: the finished strip reads exactly the FINALWORD, and it does not read the SHORTWORD, the SEQWORD or the MIRRORWORD.",
])
BRIEF = ("One finished mosaic frieze in a pale stone garden wall above a narrow flower bed, seen straight-on and filling the frame: a single horizontal row of chunky mosaic tiles "
         "in a shallow recessed panel, one tile per letter of a finished word, a round sun-gold disc tile for an A and a square deep-teal tile for a B, read from the picture's left to its right. "
         "The grammar: the starting word is the single letter A; the rules are A becomes BBA and B becomes AA; expand for exactly 2 rounds. Under the rewriting law one round rewrites the whole word at once - "
         "every letter is replaced by its rule's output in parallel, and a letter created by a replacement is not rewritten again until the next round. Expand the word round by round first, "
         "tracking the whole word after each round, and draw only the finished word's strip: no starting letter, no intermediate word, no letters, digits or text anywhere, no second row, no third tile kind.")


def read_of(w):
    return "\n".join(["SCENE: COMPLETE", f"STRIP: {spaced(w)}", f"COUNT: {len(w)}",
                      "DETAIL: one row of gold discs and teal squares"])


READ1 = read_of(bad)
CHECK1 = "\n".join([
    f"TILES: {len(FIN)-1} of {len(FIN)}", f"LENGTH: {len(FIN)}", "SHORT: NO", "SEQUENTIAL: NO",
    "MIRRORED: NO", "SCENE: COMPLETE", "VERDICT: TILES DRIFTED",
    "DETAIL: one tile differs from the card's final word at position 4."])
tilewords = ", ".join("a round sun-gold disc" if c == "A" else "a square deep-teal tile" for c in FIN)
NOTES = (f"Repaint the strip to the card exactly, tile by tile from the picture's left to its right: {tilewords} "
         f"({len(FIN)} tiles in total). Keep the same single row in the same panel and scene, with no letters, digits, text, extra tiles or second row.")
READ2 = read_of(FIN)
CHECK2 = "\n".join([
    f"TILES: {len(FIN)} of {len(FIN)}", f"LENGTH: {len(FIN)}", "SHORT: NO", "SEQUENTIAL: NO",
    "MIRRORED: NO", "SCENE: COMPLETE", "VERDICT: EXPANSION TRUE",
    "DETAIL: every tile matches the card's final word in order."])
# Use two different one-pixel images to catch a second reader accidentally
# wired to the original picture. The fixtures do not test visual accuracy.
FIRST = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGN4t8EBAARuAd91Bbt1AAAAAElFTkSuQmCC"
REVISED = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGNgSE8FAAE3AM25/ytHAAAAAElFTkSuQmCC"

COPY = next(line for line in NODES["editor"]["fields"]["system"].splitlines()
            if line.startswith("Reproduce this strip exactly"))
for first_read, first_check, instructions, verdict in (
    (READ1, CHECK1, NOTES, "tiles drifted"),
    (READ2, CHECK2, COPY, "expansion true"),
):
    mock = MockNanoGPT().start()
    try:
        mock.script("POST", "/api/v1/chat/completions", [
            chat_response(CARD), chat_response(BRIEF), chat_response(first_read),
            chat_response(first_check), chat_response(instructions),
            chat_response(READ2), chat_response(CHECK2)])
        mock.script("POST", "/v1/images/generations", [
            image_response(b64_list=[FIRST]), image_response(b64_list=[REVISED])])

        def decision(probs):
            return {"status": 200, "json": {"answers": {"answer": {
                "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
                "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}

        choices = ["expansion true", "one round short", "sequential",
                   "mirrored", "tiles drifted", "unreadable"]
        probabilities = dict.fromkeys(choices, 0.05)
        probabilities[verdict] = 0.75
        mock.script("POST", "/api/v1/decisions", [decision(probabilities)])
        wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
        assert not wf.warnings, wf.warnings
        result = wf.run({})
        assert not result.errors, result.errors
        chats = mock.requests_to("/api/v1/chat/completions")
        assert len(chats) == 7, len(chats)
        models = [r.json["model"] for r in chats]
        assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                          "google/gemini-3.8-flash", "z-ai/glm-5.3-flash",
                          "z-ai/glm-5.3-flash", "google/gemini-3.8-flash",
                          "z-ai/glm-5.3-flash"], models
        gens = mock.requests_to("/v1/images/generations")
        assert len(gens) == 2, len(gens)
        pp = str(gens[0].json)
        assert "A becomes BBA" in pp and "parallel" in pp, "painter prompt must carry the rules and the law"
        for w in (FIN, SEQ, MIR):
            assert w not in pp and spaced(w) not in pp, ("painter prompt leaks a computed word", w)
        assert spaced(SHORT) not in pp, "painter prompt leaks the short word as a strip"
        # SHORT itself is a rule output (BBA) and legitimately appears inside the rules
        assert "FINALWORD" not in pp and "7 tiles" not in pp, "painter prompt must NOT carry any computed word or count"
        assert gens[0].json["model"] == "meta/muse-image/text-to-image"
        assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
        ep = str(gens[1].json)
        assert instructions in ep and FIRST in ep, "edit needs both instructions and the first picture"

        # The first run used four headings left over from a paper folding
        # example. Assert what the models now receive, including the separators.
        def prompt(index):
            return chats[index].json["messages"][-1]["content"]

        for index in (1, 3, 4, 6):
            assert "FOLD" not in prompt(index) and CARD in prompt(index)
        assert "REWRITE CARD" in prompt(1)
        for index, reading in ((3, first_read), (4, first_read), (6, READ2)):
            assert "STRIP READ" in prompt(index) and reading in prompt(index)
        assert "REWRITE AUDIT" in prompt(4) and first_check in prompt(4)
        for index, expected, other in ((2, FIRST, REVISED), (5, REVISED, FIRST)):
            reader = str(chats[index].json)
            assert expected in reader and other not in reader
            assert all(word not in reader for word in ("FINALWORD", FIN, spaced(FIN), "REWRITE CARD"))
        assert result.nodes["editor"].out["text"] == instructions
        dec = mock.requests_to("/api/v1/decisions")
        assert len(dec) == 1
        q = dec[0].json["questions"]["answer"]
        assert q["type"] == "choice" and list(q["criteria"]) == choices, q
        assert result.nodes["audit"].out["text"] == verdict
        assert result.nodes["checker"].out["text"] == first_check
        assert result.nodes["checker2"].out["text"] == CHECK2
        print("Simulated", verdict, "and checked the edit and second reading")
    finally:
        mock.stop()
