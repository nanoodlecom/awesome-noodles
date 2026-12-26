#!/usr/bin/env python3
"""Rebuild the four trees from their sequences and test both readings offline.

Two different image fixtures check the wiring. They stand in for pictures,
so the assertions cover requests, replies and routing rather than vision.
"""
import base64
import re
from io import BytesIO
from pathlib import Path

from PIL import Image

from recipe_validation import MockNanoGPT, Workflow, chat_response, image_response, read_graph

GRAPH_PATH = str(Path(__file__).with_name("bst-check.noodle-graph.json"))
GRAPH = read_graph(GRAPH_PATH)
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
assert {e["from"]["node"] for e in GRAPH["links"] if e["to"]["node"] == "editor"} == {"j2"}
for first, second in (("checker", "checker2"), ("surveyor", "surveyor2")):
    assert NODES[first]["fields"]["system"] == NODES[second]["fields"]["system"]
# An example row of real keys used to give both readers the first answer.
reader = NODES["surveyor"]["fields"]["system"]
assert not re.search(r"\b\d{2}\b", reader), "the reader should see no card numbers"
DIRECTOR_SYS = NODES["director"]["fields"]["system"]


def insert_tree(seq):
    tree = {seq[0]: [None, None]}
    root = seq[0]
    for v in seq[1:]:
        cur = root
        while True:
            side = 0 if v < cur else 1
            if tree[cur][side] is None:
                tree[cur][side] = v
                tree[v] = [None, None]
                break
            cur = tree[cur][side]
    return root, tree


def balanced_tree(seq):
    tree = {}

    def build(vs):
        if not vs:
            return None
        m = len(vs) // 2
        r = vs[m]
        tree[r] = [build(vs[:m]), build(vs[m + 1:])]
        return r

    return build(sorted(seq)), tree


def mirror_tree(tree):
    return {k: [v[1], v[0]] for k, v in tree.items()}


def invariant_ok(root, tree):
    # Carry the ancestors' bounds down the entire path. A correct local
    # comparison alone cannot catch a disconnected branch or an old limit.
    seen = set()

    def visit(n, lo, hi):
        if n is None:
            return True
        if n in seen or n not in tree or not lo < n < hi:
            return False
        seen.add(n)
        left, right = tree[n]
        return visit(left, lo, n) and visit(right, n, hi)

    return visit(root, 9, 100) and seen == set(tree)


def fmt(root, tree):
    order, q = [], [root]
    while q:
        n = q.pop(0)
        order.append(n)
        for c in tree[n]:
            if c is not None:
                q.append(c)
    parts = [f"ROOT {root}"]
    for n in order:
        l, r = tree[n]
        parts.append(f"{n} LEFT {l if l is not None else 'NONE'} RIGHT {r if r is not None else 'NONE'}")
    return "; ".join(parts)


def parse_tree(text):
    root = int(re.search(r"ROOT (\d+)", text).group(1))
    tree = {}
    rows = re.findall(r"(\d+) LEFT (\d+|NONE) RIGHT (\d+|NONE)", text)
    assert len(rows) == 7
    for num, l, r in rows:
        assert int(num) not in tree
        tree[int(num)] = [None if l == "NONE" else int(l), None if r == "NONE" else int(r)]
    return root, tree


blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    seq = [int(v) for v in re.search(r"SEQUENCE: ([\d, ]+?) \(", block).group(1).split(",")]
    assert len(seq) == len(set(seq)) == 7 and all(10 <= x <= 99 for x in seq), name
    assert name not in CARDS, name
    root, tree = parse_tree(re.search(r"TREE: (.+?) \(", block).group(1))
    broot, btree = parse_tree(re.search(r"BALANCED: (.+?) \(", block).group(1))
    mroot, mtree = parse_tree(re.search(r"MIRRORED: (.+?) \(", block).group(1))
    eroot, etree = insert_tree(seq)
    assert (root, tree) == (eroot, etree), (name, "insertion tree")
    assert (broot, btree) == balanced_tree(seq), (name, "balanced tree")
    assert (mroot, mtree) == (eroot, mirror_tree(etree)), (name, "mirrored tree")
    assert tree != btree and tree != mtree and btree != mtree, name
    assert invariant_ok(root, tree) and invariant_ok(broot, btree), name
    assert not invariant_ok(mroot, mtree), name
    CARDS[name] = (seq, root, tree, broot, btree, mtree)
print("card menu OK: 4 cards verified in code -", ", ".join(CARDS),
      "; every insertion tree re-simulated from its parsed sequence, balanced and mirrored trees recomputed")


def audit(seq, root, tree, broot, btree, mtree, rroot, rtree, scene="COMPLETE"):
    if scene != "COMPLETE" or rroot is None or len(rtree) != 7:
        return "UNREADABLE", None, None, None
    keys = len(set(seq) & set(rtree))
    slots = sum(rtree[n][side] == tree[n][side] for n in tree if n in rtree for side in (0, 1))
    inv = invariant_ok(rroot, rtree)
    if keys != 7:
        return "KEYS WRONG", keys, slots, inv
    if rtree == mtree and rroot == root:
        return "MIRRORED", keys, slots, inv
    if rtree == tree and rroot == root:
        return "TREE TRUE", keys, slots, inv
    if rtree == btree and rroot == broot:
        return "BALANCED", keys, slots, inv
    if not inv:
        return "ORDER BROKEN", keys, slots, inv
    return "SHAPE DRIFTED", keys, slots, inv


notes = Path(GRAPH_PATH).with_name("bst-check.NOTE.txt").read_text(encoding="utf-8")
for name, card in CARDS.items():
    seq, root, tree, broot, btree, mtree = card
    # Every line is necessary. Removing just one leaves the right numbers
    # and 13 good positions, but makes part of the tree unreachable.
    assert audit(*card, root, tree) == ("TREE TRUE", 7, 14, True)
    assert audit(*card, root, mtree)[0] == "MIRRORED"
    assert audit(*card, broot, btree)[0] == "BALANCED"
    assert audit(*card, seq[1], tree) == ("ORDER BROKEN", 7, 14, False)
    edges = []
    for parent in seq:
        for side, child in enumerate(tree[parent]):
            if child is not None:
                broken = {k: v.copy() for k, v in tree.items()}
                broken[parent][side] = None
                assert audit(*card, root, broken) == ("ORDER BROKEN", 7, 13, False)
                edges.append(f"{parent}{'LR'[side]}{child}")
    assert len(edges) == 6
    row = name + "  " + " ".join(map(str, seq)) + "  " + " ".join(edges)
    assert row in notes.splitlines(), row

SEQ, ROOT, TREE, BROOT, BTREE, MTREE = CARDS["COPPER BEECH"]
assert SEQ == [52, 28, 76, 19, 41, 63, 35]
assert ROOT == 52 and TREE[28] == [19, 41] and TREE[41] == [35, None]
# The contributor's first read showed seven numbers, but no 28 to 41 line.
detached = {k: v.copy() for k, v in TREE.items()}
detached[28][1] = None
assert audit(*CARDS["COPPER BEECH"], ROOT, detached) == ("ORDER BROKEN", 7, 13, False)
assert audit(*CARDS["COPPER BEECH"], ROOT, detached, "INCOMPLETE")[0] == "UNREADABLE"
bad = {k: list(v) for k, v in TREE.items()}
bad[41] = [None, 35]  # 35 hung on the wrong side of 41
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, ROOT, bad)[0] == "ORDER BROKEN"
# 35 is smaller than 76 but cannot be under the right branch of 52.
drift = {k: v.copy() for k, v in TREE.items()}
drift[41][0] = None
drift[63][0] = 35
assert audit(*CARDS["COPPER BEECH"], ROOT, drift)[0] == "ORDER BROKEN"
chain = {}
vals = sorted(SEQ)
for i, v in enumerate(vals):
    chain[v] = [None, vals[i + 1] if i + 1 < len(vals) else None]
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, vals[0], chain)[0] == "SHAPE DRIFTED"
missing = {k: list(v) for k, v in TREE.items() if k != 35}
assert audit(*CARDS["COPPER BEECH"], ROOT, missing)[0] == "UNREADABLE"
# All seven discs are legible, but the last number changed from 35 to 34.
wrong = {k: v.copy() for k, v in missing.items()}
wrong[41][0] = 34
wrong[34] = [None, None]
assert audit(*CARDS["COPPER BEECH"], ROOT, wrong) == ("KEYS WRONG", 6, 11, True)
# Extra lines can introduce a second parent, a cycle or a missing endpoint.
for target in (35, ROOT, 99):
    extra = {k: v.copy() for k, v in TREE.items()}
    extra[19][1] = target
    assert audit(*CARDS["COPPER BEECH"], ROOT, extra) == ("ORDER BROKEN", 7, 13, False)
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, None, TREE)[0] == "UNREADABLE"
print("auditor classification OK: exact tree TREE TRUE; mirrored read MIRRORED; balanced read BALANCED; "
      "wrong-side key ORDER BROKEN; sorted chain SHAPE DRIFTED; wrong number KEYS WRONG; missing disc UNREADABLE")

CARD = next(block.split("\n\n")[0].strip() for block in blocks if block.startswith("CARD: COPPER BEECH\n"))
assert len(CARD.splitlines()) == 6
BRIEF = ("One finished tree diagram in a framed wall chart on a pale cream background, seen straight-on and filling the frame: exactly seven large round ivory discs "
         "in horizontal rows, each disc bearing one two-digit number in bold dark ink, joined by straight dark lines from each parent disc down to its children, a left child "
         "down-left and a right child down-right. Insert these keys in this order: 52, 28, 76, 19, 41, 63, 35. Under the insertion law the first key becomes the root; each next "
         "key walks down from the root, going left at a disc whose key is larger and right at a disc whose key is smaller, and takes the first empty slot it reaches; a placed "
         "key never moves and the tree is never rebalanced. Insert the keys one by one first, tracking the whole growing tree after each insertion, and draw only the finished "
         "tree: no intermediate tree, no balanced tree, no words, letters or title, no number except the seven keys each exactly once inside its own disc, no extra discs, "
         "no curved or crossing lines, no second diagram.")


def read_of(tree):
    # Use the discs as seen on the page. A breadth-first walk from the
    # root alone would hide the orphan 41 and 35 in the first reading.
    rows = [f"{n} LEFT {tree[n][0] or 'NONE'} RIGHT {tree[n][1] or 'NONE'}" for n in SEQ]
    return "\n".join(["SCENE: COMPLETE", f"ROOT: {ROOT}", "TREE:", *rows, "COUNT: 7",
                      "DETAIL: 52 at the top, 35 in the fourth row."])


READ1 = read_of(detached)
CHECK1 = "\n".join([
    "KEYS: 7 of 7", "SLOTS: 13 of 14", "ROOT: MATCH", "INVARIANT: BROKEN",
    "MIRRORED: NO", "BALANCED: NO", "SCENE: COMPLETE", "VERDICT: ORDER BROKEN",
    "DETAIL: The right line from 28 to 41 is missing, so 41 and 35 are disconnected."])


def childwords(n, tree):
    l, r = tree[n]
    return (f"{n} has left child {l}" if l is not None else f"{n} has no left child") + " and " + \
           (f"right child {r}" if r is not None else "no right child")


order, q = [], [ROOT]
while q:
    n = q.pop(0)
    order.append(n)
    for c in TREE[n]:
        if c is not None:
            q.append(c)
NOTES = ("Redraw the tree diagram to the card exactly, disc by disc: root " + str(ROOT) + "; " +
         "; ".join(childwords(n, TREE) for n in order) +
         ". Keep the same seven discs in the same framed chart and scene, with no words, letters, title, extra discs or extra numbers.")
READ2 = read_of(TREE)
CHECK2 = "\n".join([
    "KEYS: 7 of 7", "SLOTS: 14 of 14", "ROOT: MATCH", "INVARIANT: HOLDS",
    "MIRRORED: NO", "BALANCED: NO", "SCENE: COMPLETE", "VERDICT: TREE TRUE",
    "DETAIL: every disc's two slots match the card's insertion tree."])
# Use two different one-pixel images to catch a second reader accidentally
# wired to the original picture. The fixtures do not test visual accuracy.
FIRST = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGN4t8EBAARuAd91Bbt1AAAAAElFTkSuQmCC"
REVISED = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGNgSE8FAAE3AM25/ytHAAAAAElFTkSuQmCC"

COPY = next(line for line in NODES["editor"]["fields"]["system"].splitlines()
            if line.startswith("Reproduce this tree diagram exactly"))
for first_read, first_check, instructions, verdict in (
    (READ1, CHECK1, NOTES, "order broken"),
    (READ2, CHECK2, COPY, "tree true"),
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

        choices = ["tree true", "mirrored", "balanced", "order broken",
                   "shape drifted", "keys wrong", "unreadable"]
        probabilities = dict.fromkeys(choices, 0.05)
        probabilities[verdict] = 0.70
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
        assert "52, 28, 76, 19, 41, 63, 35" in pp and "never rebalanced" in pp, "painter prompt must carry the sequence and the law"
        for frag in ("LEFT 28 RIGHT 76", "ROOT 41", "BALANCED", "MIRRORED", "TREE:"):
            assert frag not in pp, ("painter prompt leaks a computed tree", frag)
        assert gens[0].json["model"] == "meta/muse-image/text-to-image"
        assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
        ep = str(gens[1].json)
        assert instructions in ep and FIRST in ep, "edit needs both instructions and the first picture"

        def prompt(index):
            return chats[index].json["messages"][-1]["content"]

        assert CARD in prompt(1) and "TREE CARD" in prompt(1)
        for index, reading in ((3, first_read), (4, first_read), (6, READ2)):
            assert CARD in prompt(index) and "TREE READ" in prompt(index) and reading in prompt(index)
        assert "TREE AUDIT" in prompt(4) and first_check in prompt(4)
        for index, expected, other in ((2, FIRST, REVISED), (5, REVISED, FIRST)):
            payload = str(chats[index].json)
            assert expected in payload and other not in payload
            assert all(key not in payload for key in ("COPPER BEECH", "TREE CARD", "SEQUENCE", "52 LEFT 28"))
        assert result.nodes["editor"].out["text"] == instructions
        dec = mock.requests_to("/api/v1/decisions")
        assert len(dec) == 1
        # The decision step converts its input to JPEG. Check that the
        # orange original reached it before the teal revision.
        state = dec[0].json["state"]
        assert len(state) == 2 and first_check in state[0]
        with Image.open(BytesIO(base64.b64decode(state[1]["image_url"]["url"].split(",")[1]))) as im:
            red, green, blue = im.convert("RGB").getpixel((0, 0))
            assert red > green > blue and red > 200
        q = dec[0].json["questions"]["answer"]
        assert q["type"] == "choice" and list(q["criteria"]) == choices
        assert result.nodes["audit"].out["text"] == verdict
        assert result.nodes["checker"].out["text"] == first_check
        assert result.nodes["checker2"].out["text"] == CHECK2
        print("Simulated", verdict, "and verified both pictures, the edit and the second reading")
    finally:
        mock.stop()
