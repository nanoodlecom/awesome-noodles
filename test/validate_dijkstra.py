#!/usr/bin/env python3
"""Rebuild the four cards' three routes from their lines and test both readings offline.

Two different image fixtures check the wiring. They stand in for pictures,
so the assertions cover requests, replies and routing rather than vision.
"""
import base64
import heapq
import re
from io import BytesIO
from pathlib import Path

from PIL import Image

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, image_response, read_graph

GRAPH_PATH = graph_path("dijkstra-check")
GRAPH = read_graph(GRAPH_PATH)
NODES = {n["id"]: n for n in GRAPH["nodes"]}
assert NODES["audit"]["fields"]["mode"] == "choose"
assert not any(link["from"]["node"] == "audit" for link in GRAPH["links"])
assert {e["from"]["node"] for e in GRAPH["links"] if e["to"]["node"] == "editor"} == {"j2"}
for first, second in (("checker", "checker2"), ("surveyor", "surveyor2")):
    assert NODES[first]["fields"]["system"] == NODES[second]["fields"]["system"]
reader = NODES["surveyor"]["fields"]["system"]
for frag in ("COPPER", "HARBOR", "ORCHARD", "MIDNIGHT", "CHEAPEST", "GREEDY", "FEWEST"):
    assert frag not in reader, ("reader should see no card answers", frag)
DIRECTOR_SYS = NODES["director"]["fields"]["system"]
STATIONS = ["A", "B", "C", "D", "E", "F"]
PAIRS = [("A", "B"), ("A", "C"), ("A", "F"), ("B", "D"), ("B", "E"),
         ("C", "D"), ("C", "E"), ("D", "E"), ("D", "F"), ("E", "F")]


def adjacency(edges):
    adj = {s: [] for s in STATIONS}
    for (u, v), w in edges.items():
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj


def all_routes(edges):
    adj = adjacency(edges)
    out = []

    def dfs(u, seen, path, cost):
        if u == "F":
            out.append((cost, tuple(path)))
            return
        for v, w in adj[u]:
            if v not in seen:
                seen.add(v)
                path.append(v)
                dfs(v, seen, path, cost + w)
                path.pop()
                seen.discard(v)

    dfs("A", {"A"}, ["A"], 0)
    return sorted(out)


def cheapest(edges):
    routes = all_routes(edges)
    best = routes[0][0]
    winners = [p for c, p in routes if c == best]
    assert len(winners) == 1, "cheapest route must be unique"
    return best, list(winners[0])


def greedy(edges):
    adj = adjacency(edges)
    u, seen, path, cost = "A", {"A"}, ["A"], 0
    while u != "F":
        cand = [(w, v) for v, w in adj[u] if v not in seen]
        assert cand, "greedy route must reach F"
        low = min(w for w, _ in cand)
        assert sum(1 for w, _ in cand if w == low) == 1, "greedy step must have no tie"
        w, v = min(cand)
        cost += w
        path.append(v)
        seen.add(v)
        u = v
    return cost, path


def fewest(edges):
    routes = all_routes(edges)
    hops = min(len(p) for _, p in routes)
    winners = [(c, p) for c, p in routes if len(p) == hops]
    assert len(winners) == 1, "fewest-hops route must be unique"
    return winners[0][0], list(winners[0][1])


def parse_route(text):
    return text.split("-")


blocks = re.split(r"\n\d\. [A-Z ]+\n", DIRECTOR_SYS)[1:]
assert len(blocks) == 4, len(blocks)
CARDS = {}
for block in blocks:
    name = re.search(r"CARD: (.+)", block).group(1).strip()
    edges = {}
    for u, v, w in re.findall(r"([A-F])-([A-F]) (\d)", re.search(r"EDGES: (.+?) \(", block).group(1)):
        assert (u, v) in PAIRS and (u, v) not in edges, name
        edges[(u, v)] = int(w)
    assert len(edges) == 10, name
    ctext = re.search(r"CHEAPEST: ([A-F-]+), TOTAL (\d+)", block)
    gtext = re.search(r"GREEDY: ([A-F-]+), TOTAL (\d+)", block)
    ftext = re.search(r"FEWEST: ([A-F-]+), TOTAL (\d+)", block)
    ccost, croute = cheapest(edges)
    gcost, groute = greedy(edges)
    fcost, froute = fewest(edges)
    assert (parse_route(ctext.group(1)), int(ctext.group(2))) == (croute, ccost), (name, "cheapest")
    assert (parse_route(gtext.group(1)), int(gtext.group(2))) == (groute, gcost), (name, "greedy")
    assert (parse_route(ftext.group(1)), int(ftext.group(2))) == (froute, fcost), (name, "fewest")
    assert len({tuple(croute), tuple(groute), tuple(froute)}) == 3, name
    assert ccost < gcost and ccost < fcost, name
    CARDS[name] = (edges, croute, ccost, groute, gcost, froute, fcost)
print("card menu OK: 4 cards verified in code -", ", ".join(CARDS),
      "; every cheapest route re-derived by exhaustive search, greedy and fewest-hops routes recomputed")


def audit(card, read_edges, red, route, scene="COMPLETE"):
    edges, croute, ccost, groute, gcost, froute, fcost = card
    if scene != "COMPLETE" or read_edges is None or route is None:
        return "UNREADABLE", None, None, 0
    stations = len({s for pair in read_edges for s in pair})
    matched = sum(1 for p in PAIRS if read_edges.get(p) == edges[p])
    if stations < 6 or matched < 10:
        return "LINES WRONG", stations, matched, 0
    steps = list(zip(route, route[1:]))
    valid = (route[0] == "A" and route[-1] == "F" and len(set(route)) == len(route)
             and all(tuple(sorted(s)) in edges for s in steps)
             and {tuple(sorted(s)) for s in steps} == red)
    total = sum(edges[tuple(sorted(s))] for s in steps) if valid else 0
    if not valid:
        return "BROKEN ROUTE", stations, matched, total
    if route == croute:
        return "CHEAPEST ROUTE", stations, matched, total
    if route == groute:
        return "GREEDY ROUTE", stations, matched, total
    if route == froute:
        return "FEWEST HOPS", stations, matched, total
    return "COSTLY DETOUR", stations, matched, total


def red_of(route):
    return {tuple(sorted(s)) for s in zip(route, route[1:])}


notes = Path(GRAPH_PATH).with_name("dijkstra-check.NOTE.txt").read_text(encoding="utf-8")
for name, card in CARDS.items():
    edges, croute, ccost, groute, gcost, froute, fcost = card
    assert audit(card, edges, red_of(croute), croute) == ("CHEAPEST ROUTE", 6, 10, ccost)
    assert audit(card, edges, red_of(groute), groute) == ("GREEDY ROUTE", 6, 10, gcost)
    assert audit(card, edges, red_of(froute), froute) == ("FEWEST HOPS", 6, 10, fcost)
    detour = next(p for c, p in all_routes(edges)
                  if list(p) not in (croute, groute, froute))
    assert audit(card, edges, red_of(list(detour)), list(detour))[0] == "COSTLY DETOUR"
    # One wrong digit on any line is a lines-wrong map, route or not.
    wrong = dict(edges)
    wrong[("A", "B")] = edges[("A", "B")] % 9 + 1
    assert audit(card, wrong, red_of(croute), croute)[0] == "LINES WRONG"
    # A crimson path that stops early, repeats a station or leaves a
    # stray crimson line is broken even when its stations are lawful.
    assert audit(card, edges, red_of(croute[:-1]), croute[:-1])[0] == "BROKEN ROUTE"
    assert audit(card, edges, red_of(croute) | {("D", "F")}, croute)[0] == "BROKEN ROUTE"
    assert audit(card, edges, red_of(croute), croute, "INCOMPLETE")[0] == "UNREADABLE"
    row = (name + "  " + ", ".join(f"{u}-{v} {edges[(u, v)]}" for u, v in PAIRS)
           + f"  CHEAPEST {'-'.join(croute)} {ccost}  GREEDY {'-'.join(groute)} {gcost}"
           + f"  FEWEST {'-'.join(froute)} {fcost}")
    assert row in notes.splitlines(), row
print("auditor classification OK: cheapest CHEAPEST ROUTE; greedy read GREEDY ROUTE; direct line FEWEST HOPS; "
      "other complete route COSTLY DETOUR; wrong digit LINES WRONG; stray or short crimson BROKEN ROUTE")

EDGES, CROUTE, CCOST, GROUTE, GCOST, FROUTE, FCOST = CARDS["COPPER LINE"]
assert CROUTE == ["A", "C", "E", "F"] and CCOST == 6
assert GROUTE == ["A", "B", "D", "C", "E", "F"] and GCOST == 7
CARD = next(block.split("\n\n")[0].strip() for block in blocks if block.startswith("CARD: COPPER LINE\n"))
assert len(CARD.splitlines()) == 6
BRIEF = ("One finished route map in a framed chart on a pale cream wall, seen straight-on and filling the frame: six large round ivory "
         "stations, A at the far left in the middle, B upper middle left, C lower middle left, D upper middle right, E lower "
         "middle right and F at the far right in the middle, each bearing one bold dark letter, joined by exactly ten straight thin "
         "lines with these costs: A-B 1, A-C 3, A-F 9, B-D 2, B-E 6, C-D 1, C-E 2, D-E 3, D-F 8, E-F 1, each digit printed once "
         "beside the middle of its line. Find the route from A to F with the smallest total cost, where the total is the sum of the "
         "digits on the lines used and a station may be used at most once, and draw exactly that route's lines thick crimson; draw "
         "every other line thin grey. No extra stations, lines, words, titles or numbers.")


def read_of(route):
    red = red_of(route)
    lines = []
    for u, v in PAIRS:
        lines.append(f"{u}-{v} {EDGES[(u, v)]} {'RED' if (u, v) in red else 'GREY'}")
    return "\n".join(["SCENE: COMPLETE", "STATIONS: A B C D E F", "LINES:", *lines,
                      "ROUTE: " + "-".join(route), "COUNT: 10",
                      "DETAIL: six stations, ten lines, one crimson path."])


def check_of(route, verdict, total):
    return "\n".join([
        "STATIONS: 6 of 6", "EDGES: 10 of 10", "ROUTE: " + "-".join(route),
        f"TOTAL: {total}",
        "GREEDY: " + ("MATCH" if route == GROUTE else "NO"),
        "FEWEST: " + ("MATCH" if route == FROUTE else "NO"),
        "SCENE: COMPLETE", f"VERDICT: {verdict}",
        "DETAIL: the crimson route was scored against the card's three routes."])


READ1 = read_of(GROUTE)
CHECK1 = check_of(GROUTE, "GREEDY ROUTE", GCOST)
NOTES = ("Redraw the route map to the card exactly: stations A at the far left in the middle, B upper middle left, C lower middle "
         "left, D upper middle right, E lower middle right and F at the far right in the middle; draw the ten lines A-B 1, A-C 3, "
         "A-F 9, B-D 2, B-E 6, C-D 1, C-E 2, D-E 3, D-F 8, E-F 1 with each digit beside its line's middle; draw the route "
         "A-C-E-F, total 6, thick crimson and every other line thin grey. Keep the same six stations in the same framed map and "
         "scene, with no words, title, extra stations, extra lines or extra numbers.")
READ2 = read_of(CROUTE)
CHECK2 = check_of(CROUTE, "CHEAPEST ROUTE", CCOST)
FIRST = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGN4t8EBAARuAd91Bbt1AAAAAElFTkSuQmCC"
REVISED = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGNgSE8FAAE3AM25/ytHAAAAAElFTkSuQmCC"
COPY = next(line for line in NODES["editor"]["fields"]["system"].splitlines()
            if line.startswith("Reproduce this route map exactly"))
for first_read, first_check, instructions, verdict in (
    (READ1, CHECK1, NOTES, "greedy route"),
    (READ2, CHECK2, COPY, "cheapest route"),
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

        choices = ["cheapest route", "greedy route", "fewest hops", "costly detour",
                   "broken route", "lines wrong", "unreadable"]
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
        for frag in ("A-B 1", "A-C 3", "A-F 9", "B-D 2", "B-E 6", "C-D 1", "C-E 2", "D-E 3", "D-F 8", "E-F 1"):
            assert frag in pp, ("painter prompt must carry every line and digit", frag)
        assert "smallest total cost" in pp
        for frag in ("CHEAPEST", "GREEDY", "FEWEST", "COPPER", "TOTAL 6", "A-C-E-F"):
            assert frag not in pp, ("painter prompt leaks a computed route", frag)
        assert gens[0].json["model"] == "meta/muse-image/text-to-image"
        assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
        ep = str(gens[1].json)
        assert instructions in ep and FIRST in ep, "edit needs both instructions and the first picture"

        def prompt(index):
            return chats[index].json["messages"][-1]["content"]

        assert CARD in prompt(1) and "ROUTE CARD" in prompt(1)
        for index, reading in ((3, first_read), (4, first_read), (6, READ2)):
            assert CARD in prompt(index) and "ROUTE READ" in prompt(index) and reading in prompt(index)
        assert "ROUTE AUDIT" in prompt(4) and first_check in prompt(4)
        for index, expected, other in ((2, FIRST, REVISED), (5, REVISED, FIRST)):
            payload = str(chats[index].json)
            assert expected in payload and other not in payload
            assert all(key not in payload for key in ("COPPER LINE", "ROUTE CARD", "EDGES", "A-C-E-F"))
        assert result.nodes["editor"].out["text"] == instructions
        dec = mock.requests_to("/api/v1/decisions")
        assert len(dec) == 1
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
