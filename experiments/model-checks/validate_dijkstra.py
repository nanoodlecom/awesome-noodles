#!/usr/bin/env python3
"""Rebuild the four cards' three routes from their lines and test both readings offline.

Two different image fixtures check the wiring. They stand in for pictures,
so the assertions cover requests, replies and routing rather than vision.
"""
import base64
import re
from io import BytesIO
from pathlib import Path

from PIL import Image

from recipe_validation import MockNanoGPT, Workflow, chat_response, image_response, read_graph

GRAPH_PATH = str(Path(__file__).with_name("dijkstra-check.noodle-graph.json"))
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
# The old report template gave the reader all ten expected connections.
pair_hint = re.compile(r"\b[A-F]\s*[-–→]\s*[A-F]\b")
for step, field in (("surveyor", "system"), ("surveyor2", "system"), ("ask", "text"), ("ask2", "text")):
    assert not pair_hint.search(NODES[step]["fields"][field]), f"{step} reveals a connection before reading the map"
DIRECTOR_SYS = NODES["director"]["fields"]["system"]
assert "costs the most" not in DIRECTOR_SYS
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
    assert name not in CARDS and len(block.strip().splitlines()) == 6, name
    raw = re.search(r"^EDGES: (.+)$", block, re.M).group(1)
    edges = {}
    for line in raw.split(", "):
        u, v, w = re.fullmatch(r"([A-F])-([A-F]) ([1-9])", line).groups()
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
    """Independent check for the structured cases below. No vision model runs here."""
    edges, croute, _, groute, _, froute, _ = card
    stations = {s for pair in read_edges for s in pair}
    seen = len(stations.intersection(STATIONS))
    matched = sum(read_edges.get(p) == edges[p] for p in PAIRS)
    if (scene != "COMPLETE" or len(stations) != 6 or len(read_edges) != 10
            or "?" in stations or "?" in read_edges.values() or route is None):
        return "UNREADABLE", seen, matched, 0
    steps = [tuple(sorted(s)) for s in zip(route, route[1:])]
    valid = (bool(route) and route[0] == "A" and route[-1] == "F"
             and len(set(route)) == len(route) and set(steps) == red
             and all(step in edges for step in steps))
    total = sum(edges[step] for step in steps) if valid else 0
    if seen != 6 or matched != 10:
        return "LINES WRONG", seen, matched, total
    if not valid:
        return "BROKEN ROUTE", seen, matched, 0
    if route == croute:
        return "CHEAPEST ROUTE", seen, matched, total
    if route == groute:
        return "GREEDY ROUTE", seen, matched, total
    if route == froute:
        return "FEWEST HOPS", seen, matched, total
    return "COSTLY DETOUR", seen, matched, total


def red_of(route):
    return {tuple(sorted(s)) for s in zip(route, route[1:])}


notes = Path(GRAPH_PATH).with_name("dijkstra-check.NOTE.txt").read_text(encoding="utf-8")
assert "most expensive" not in notes
assert {name for name, card in CARDS.items() if card[6] < card[4]} == {"HARBOR LINE", "ORCHARD LINE"}
for name, card in CARDS.items():
    edges, croute, ccost, groute, gcost, froute, fcost = card
    # Equal totals do not imply equal routes. Check every simple path.
    labels = {tuple(croute): "CHEAPEST ROUTE", tuple(groute): "GREEDY ROUTE", tuple(froute): "FEWEST HOPS"}
    paths = all_routes(edges)
    assert len(paths) == len(set(paths)) == 13, name
    for price, path in paths:
        expected = labels.get(path, "COSTLY DETOUR")
        assert audit(card, edges, red_of(path), list(path)) == (expected, 6, 10, price), (name, path)

    red = red_of(croute)
    for pair, price in edges.items():
        # A clear wrong price and a missing line lead to different verdicts.
        changed = {**edges, pair: price % 9 + 1}
        assert audit(card, changed, red, croute) == ("LINES WRONG", 6, 9, ccost)
        missing = edges.copy()
        del missing[pair]
        assert audit(card, missing, red, croute) == ("UNREADABLE", 6, 9, 0)
        assert audit(card, {**edges, pair: "?"}, red, croute)[0] == "UNREADABLE"
        assert audit(card, edges, red ^ {pair}, croute)[0] == "BROKEN ROUTE"

    for broken in ([], croute[:-1], ["A", "B", "A", "F"], ["A", "E", "F"]):
        assert audit(card, edges, red_of(broken), broken)[0] == "BROKEN ROUTE"
    assert audit(card, edges, red, croute, "INCOMPLETE")[0] == "UNREADABLE"

    # The table is deliberately short enough to read on a phone.
    rows = notes.split("\n" + name + "\n")[1].split("\n\n")[0].splitlines()
    assert len(rows) == 5, rows
    prices = ", ".join(line.strip() for line in rows[:2])
    assert prices == ", ".join(f"{u}-{v} {edges[(u, v)]}" for u, v in PAIRS)
    for row, (label, route, cost) in zip(rows[2:], (
        ("Cheapest", croute, ccost), ("Greedy", groute, gcost), ("Direct", froute, fcost),
    )):
        assert row.split() == [label, "-".join(route), str(cost)], row
print("All 52 trips and 4 tables checked, including a changed price, missing line and wrong color for every pair.")

EDGES, CROUTE, CCOST, GROUTE, GCOST, FROUTE, FCOST = CARDS["COPPER LINE"]
assert CROUTE == ["A", "C", "E", "F"] and CCOST == 6
assert GROUTE == ["A", "B", "D", "C", "E", "F"] and GCOST == 7
CARD = next(block.split("\n\n")[0].strip() for block in blocks if block.startswith("CARD: COPPER LINE\n"))
assert len(CARD.splitlines()) == 6
BRIEF = ("One finished route map in a framed chart on a pale cream wall, seen straight-on and filling the frame: six large round ivory "
         "stations, A at the far left in the middle, B upper middle left, C lower middle left, D upper middle right, E lower "
         "middle right and F at the far right in the middle, each bearing one bold dark letter, joined by exactly ten straight thin "
         "lines with these costs: A-B 1, A-C 3, A-F 9, B-D 2, B-E 6, C-D 1, C-E 2, D-E 3, D-F 8, E-F 1, each digit printed once "
         "away from crossings. Find the route from A to F with the smallest total cost, where the total is the sum of the "
         "digits on the lines used and a station may be used at most once, and draw exactly that route's lines thick crimson; draw "
         "every other line thin grey. No extra stations, lines, words, titles or numbers.")


def read_of(route, *, missing=(), scene="COMPLETE"):
    red = red_of(route)
    lines = [f"{u}-{v} {EDGES[(u, v)]} {'RED' if (u, v) in red else 'GREY'}"
             for u, v in PAIRS if (u, v) not in missing]
    detail = "No line from D to E." if missing else "Six stations, ten lines, one crimson path."
    return "\n".join([f"SCENE: {scene}", "STATIONS: A B C D E F", "LINES:", *lines,
                      "ROUTE: " + "-".join(route), f"COUNT: {len(lines)}", f"DETAIL: {detail}"])


def check_of(route, verdict, total, *, matched=10):
    incomplete = verdict == "UNREADABLE"
    detail = "Check the missing line." if incomplete else "The red route matches the card's " + verdict.lower() + "."
    return "\n".join([
        "STATIONS: 6 of 6", f"EDGES: {matched} of 10", "ROUTE: " + "-".join(route),
        f"TOTAL: {total}",
        "GREEDY: " + ("MATCH" if route == GROUTE else "NO"),
        "FEWEST: " + ("MATCH" if route == FROUTE else "NO"),
        "SCENE: " + ("INCOMPLETE" if incomplete else "COMPLETE"),
        f"VERDICT: {verdict}", f"DETAIL: {detail}"])


READ1 = read_of(GROUTE)
CHECK1 = check_of(GROUTE, "GREEDY ROUTE", GCOST)
NOTES = ("Redraw the route map to the card exactly: stations A at the far left in the middle, B upper middle left, C lower middle "
         "left, D upper middle right, E lower middle right and F at the far right in the middle; draw the ten lines A-B 1, A-C 3, "
         "A-F 9, B-D 2, B-E 6, C-D 1, C-E 2, D-E 3, D-F 8, E-F 1 with each digit away from crossings, draw the route "
         "A-C-E-F in thick crimson and every other line thin grey. Keep the same six stations in the same framed map and "
         "scene, with no words, title, extra stations, extra lines or extra numbers.")
READ2 = read_of(CROUTE)
CHECK2 = check_of(CROUTE, "CHEAPEST ROUTE", CCOST)
FIRST = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGN4t8EBAARuAd91Bbt1AAAAAElFTkSuQmCC"
REVISED = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGNgSE8FAAE3AM25/ytHAAAAAElFTkSuQmCC"
COPY = next(line for line in NODES["editor"]["fields"]["system"].splitlines()
            if line.startswith("Reproduce this route map exactly"))
# A correct red path can coexist with an unreadable map. Approximate the
# contributor's two reports, including a rating that disagreed with the check.
for first_read, first_check, instructions, verdict, second_read, second_check in (
    (READ1, CHECK1, NOTES, "greedy route", READ2, CHECK2),
    (READ2, CHECK2, COPY, "cheapest route", READ2, CHECK2),
    (read_of(CROUTE, missing={("A", "F"), ("D", "E")}), check_of(CROUTE, "UNREADABLE", 0, matched=8),
     NOTES, "cheapest route", read_of(CROUTE, missing={("D", "E")}, scene="INCOMPLETE"),
     check_of(CROUTE, "UNREADABLE", 0, matched=9)),
):
    mock = MockNanoGPT().start()
    try:
        mock.script("POST", "/api/v1/chat/completions", [
            chat_response(CARD), chat_response(BRIEF), chat_response(first_read),
            chat_response(first_check), chat_response(instructions),
            chat_response(second_read), chat_response(second_check)])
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
        for index, reading in ((3, first_read), (4, first_read), (6, second_read)):
            assert CARD in prompt(index) and "ROUTE READ" in prompt(index) and reading in prompt(index)
        assert "ROUTE AUDIT" in prompt(4) and first_check in prompt(4)
        assert prompt(4) == result.nodes["j2"].out["text"]
        for index, expected, other in ((2, FIRST, REVISED), (5, REVISED, FIRST)):
            payload = str(chats[index].json)
            assert expected in payload and other not in payload
            assert not pair_hint.search(payload)
            assert NODES["ask" if index == 2 else "ask2"]["fields"]["text"] in payload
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
        assert result.nodes["checker2"].out["text"] == second_check
        print("Simulated", verdict, "and verified both pictures, the edit and", second_check.splitlines()[7])
    finally:
        mock.stop()
