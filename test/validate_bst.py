#!/usr/bin/env python3
"""Offline mock-run validation for bst-check (closed loop). No network, no spend.
The tree states are verified in code from the director's own prompt: four
cards, each card's TREE re-built by simulating the insertions from its parsed
SEQUENCE, its BALANCED tree by the median construction and its MIRRORED tree
by swapping left and right; the three are pairwise distinct, the first two
satisfy the search-tree invariant and the mirrored tree breaks it. The
auditor's classification (TREE TRUE / MIRRORED / BALANCED / ORDER BROKEN /
SHAPE DRIFTED / KEYS WRONG / UNREADABLE) is exercised on canned reads. Canned
round 1: COPPER BEECH read back with one key hung on the wrong side, so the
invariant breaks and the gated editor must demand the disc-by-disc redraw;
round 2 reads exactly and re-audits TREE TRUE. The painter brief is asserted
blind to the answer: it carries the sequence and the law, never any computed
tree."""
import re

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, read_graph

GRAPH_PATH = graph_path("bst-check")
GRAPH = read_graph(GRAPH_PATH)
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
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
    def rec(n, lo, hi):
        if n is None:
            return True
        if n not in tree or not (lo < n < hi):
            return False
        l, r = tree[n]
        return rec(l, lo, n) and rec(r, n, hi)
    seen = set()
    def walk(n):
        if n is None or n in seen:
            return
        seen.add(n)
        if n in tree:
            walk(tree[n][0]); walk(tree[n][1])
    walk(root)
    return seen == set(tree) and rec(root, -10**9, 10**9)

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
    for num, l, r in re.findall(r"(\d+) LEFT (\d+|NONE) RIGHT (\d+|NONE)", text):
        tree[int(num)] = [None if l == "NONE" else int(l), None if r == "NONE" else int(r)]
    return root, tree

blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    seq = [int(v) for v in re.search(r"SEQUENCE: ([\d, ]+?) \(", block).group(1).split(",")]
    assert len(seq) == 7 and len(set(seq)) == 7, name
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
    if scene != "COMPLETE" or rroot is None:
        return "UNREADABLE", None, None, None
    keys = sum(1 for v in seq if list(rtree).count(v) == 1)
    slots = sum(1 for n in tree for s in (0, 1) if rtree.get(n, [None, None])[s] == tree[n][s]) \
        if set(rtree) == set(tree) else \
        sum(1 for n in tree if n in rtree for s in (0, 1) if rtree[n][s] == tree[n][s])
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

SEQ, ROOT, TREE, BROOT, BTREE, MTREE = CARDS["COPPER BEECH"]
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, ROOT, TREE)[:2] == ("TREE TRUE", 7)
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, ROOT, MTREE)[0] == "MIRRORED"
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, BROOT, BTREE)[0] == "BALANCED"
bad = {k: list(v) for k, v in TREE.items()}
bad[41] = [None, 35]; bad[35] = [None, None]  # 35 hung on the wrong side of 41
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, ROOT, bad)[0] == "ORDER BROKEN"
chain = {}
vals = sorted(SEQ)
for i, v in enumerate(vals):
    chain[v] = [None, vals[i + 1] if i + 1 < len(vals) else None]
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, vals[0], chain)[0] == "SHAPE DRIFTED"
missing = {k: list(v) for k, v in TREE.items() if k != 35}
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, ROOT, missing)[0] == "KEYS WRONG"
assert audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, None, TREE)[0] == "UNREADABLE"
print("auditor classification OK: exact tree TREE TRUE; mirrored read MIRRORED; balanced read BALANCED; "
      "wrong-side key ORDER BROKEN; sorted chain SHAPE DRIFTED; missing key KEYS WRONG; ? UNREADABLE")

CARD = "\n".join([
    "CARD: COPPER BEECH",
    "SEQUENCE: 52, 28, 76, 19, 41, 63, 35 (the seven keys in insertion order, first key first)",
    f"TREE: {fmt(ROOT, TREE)} (the tree the insertions build, computed in code by simulating the law; 7 discs, 14 child slots)",
    f"BALANCED: {fmt(BROOT, BTREE)} (the same keys rebuilt around their median - obeys the invariant, but not the insertion tree)",
    f"MIRRORED: {fmt(ROOT, MTREE)} (the insertion tree with left and right swapped at every disc)",
    "KEEP: the finished diagram reads exactly the TREE, and it does not read the BALANCED tree or the MIRRORED tree.",
])
BRIEF = ("One finished tree diagram in a framed wall chart on a pale cream background, seen straight-on and filling the frame: exactly seven large round ivory discs "
         "in horizontal rows, each disc bearing one two-digit number in bold dark ink, joined by straight dark lines from each parent disc down to its children, a left child "
         "down-left and a right child down-right. Insert these keys in this order: 52, 28, 76, 19, 41, 63, 35. Under the insertion law the first key becomes the root; each next "
         "key walks down from the root, going left at a disc whose key is larger and right at a disc whose key is smaller, and takes the first empty slot it reaches; a placed "
         "key never moves and the tree is never rebalanced. Insert the keys one by one first, tracking the whole growing tree after each insertion, and draw only the finished "
         "tree: no intermediate tree, no balanced tree, no words, letters or title, no number except the seven keys each exactly once inside its own disc, no extra discs, "
         "no curved or crossing lines, no second diagram.")
def read_of(root, tree):
    order, q = [], [root]
    while q:
        n = q.pop(0)
        order.append(n)
        for c in tree[n]:
            if c is not None:
                q.append(c)
    lines = [f"{n} LEFT {tree[n][0] if tree[n][0] is not None else 'NONE'} RIGHT {tree[n][1] if tree[n][1] is not None else 'NONE'}" for n in order]
    return "\n".join(["SCENE: COMPLETE", f"ROOT: {root}", "TREE:"] + lines + ["COUNT: 7", "DETAIL: root at the top, deepest disc four rows down"])
READ1 = read_of(ROOT, bad)
slots1 = audit(SEQ, ROOT, TREE, BROOT, BTREE, MTREE, ROOT, bad)[2]
CHECK1 = "\n".join([
    "KEYS: 7 of 7", f"SLOTS: {slots1} of 14", "ROOT: MATCH", "INVARIANT: BROKEN",
    "MIRRORED: NO", "BALANCED: NO", "SCENE: COMPLETE", "VERDICT: ORDER BROKEN",
    "DETAIL: 35 hangs as the right child of 41, but a right subtree must hold only larger keys."])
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
READ2 = read_of(ROOT, TREE)
CHECK2 = "\n".join([
    "KEYS: 7 of 7", "SLOTS: 14 of 14", "ROOT: MATCH", "INVARIANT: HOLDS",
    "MIRRORED: NO", "BALANCED: NO", "SCENE: COMPLETE", "VERDICT: TREE TRUE",
    "DETAIL: every disc's two slots match the card's insertion tree."])
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD), chat_response(BRIEF), chat_response(READ1),
        chat_response(CHECK1), chat_response(NOTES),
        chat_response(READ2), chat_response(CHECK2)])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"tree true": 0.05, "mirrored": 0.05, "balanced": 0.05,
                  "order broken": 0.70, "shape drifted": 0.05,
                  "keys wrong": 0.05, "unreadable": 0.05})])
    wf = Workflow.load(GRAPH_PATH, base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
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
    assert "left child 28" in ep and PNG[:40] in ep, "edit must carry the disc-by-disc notes and the round-1 picture"
    rd = str(chats[2].json)
    assert PNG[:40] in rd and "SEQUENCE" not in rd, "reader must be blind to the card"
    ed = str(chats[4].json)
    assert "ORDER BROKEN" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "tree true", "mirrored", "balanced", "order broken",
        "shape drifted", "keys wrong", "unreadable"], q
    assert result.nodes["audit"].out["text"] == "order broken"
    assert "VERDICT: ORDER BROKEN" in result.nodes["checker"].out["text"]
    assert "VERDICT: TREE TRUE" in result.nodes["checker2"].out["text"]
    print("blindness OK: painter brief carries sequence + law, no computed tree in any form")
    print("MOCK RUN OK: card -> blind brief -> drawn tree -> blind disc read -> tree audit (ORDER BROKEN) -> gated editor disc-by-disc redraw -> Muse Edit -> blind re-read -> re-audit (TREE TRUE)")
finally:
    mock.stop()
