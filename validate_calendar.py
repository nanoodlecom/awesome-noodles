#!/usr/bin/env python3
"""Offline mock-run validation for calendar-check (closed loop). No network, no spend.
The calendar law is verified in code: for every menu month, date d sits at flat
index start+d-1 (column (start+d-1) mod 7, Monday = column 1), blanks stand only
before the 1st and after the last date, and the date-1 anchor is the control. The
signature painter failures (a whole-month one-column shift, the anchor alone
misplaced, two dates swapped) each land in a different audit class. The auditor's
classification (CALENDAR TRUE / SHIFTED / DATE WRONG / CONTROL WRONG / UNBUILT)
is exercised on canned reads. Canned round 1: EMBER MONTH read back perfectly, so
the gated editor must demand a verbatim copy; round 2 re-audits CALENDAR TRUE."""
import sys
sys.path.insert(0, "nanoodle-py/src")
sys.path.insert(0, "nanoodle-py")
from tests.harness import MockNanoGPT, chat_response, image_response
from nanoodle import Workflow

WEEKDAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]
MENU = [("EMBER MONTH", 30, 2), ("HARBOUR MONTH", 31, 5),
        ("VELVET MONTH", 28, 0), ("COPPER MONTH", 29, 4)]

def grid_for(days, start):
    cells = ["-"] * start + [str(d) for d in range(1, days + 1)]
    while len(cells) % 7: cells.append("-")
    return [cells[i:i+7] for i in range(0, len(cells), 7)]

GRIDS = {}
for (poster, days, start) in MENU:
    g = grid_for(days, start)
    GRIDS[poster] = (g, days, start)
    flat = [c for row in g for c in row]
    for d in range(1, days + 1):
        assert flat[start + d - 1] == str(d), (poster, d, "calendar law: date d at flat index start+d-1")
    assert flat[start] == "1" and all(c == "-" for c in flat[:start]), (poster, "anchor + leading blanks")
    assert all(c == "-" for c in flat[start + days:]), (poster, "trailing blanks only")
    assert sum(1 for c in flat if c != "-") == days
print("calendar law OK: all four months follow (start + d - 1) placement, anchor date 1 carded, blanks only at the edges")

def positions(grid):
    pos = {}
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            if v != "-": pos.setdefault(v, []).append((r, c))
    return pos

def classify(read, card, days, start, scene="COMPLETE", header_ok=True):
    if scene != "COMPLETE" or not header_ok: return "UNBUILT"
    flat_r = [c for row in read for c in row]
    if any(v == "?" for v in flat_r): return "UNBUILT"
    rp, cp = positions(read), positions(card)
    present = sum(1 for d in range(1, days + 1) if len(rp.get(str(d), [])) == 1)
    if present == days:
        offsets = {(rp[str(d)][0][1] - cp[str(d)][0][1]) % 7 for d in range(1, days + 1)}
        # a pure shift: every date's flat index differs by the same constant, and its column offset is that same constant mod 7
        flat_idx_r = {d: rp[str(d)][0][0] * 7 + rp[str(d)][0][1] for d in range(1, days + 1)}
        diffs = {flat_idx_r[d] - (start + d - 1) for d in range(1, days + 1)}
        if len(offsets) == 1 and offsets != {0} and len(diffs) == 1:
            return "SHIFTED"
    one = rp.get("1", [])
    if len(one) != 1 or one[0] != (0, start): return "CONTROL WRONG"
    if read == card: return "CALENDAR TRUE"
    return "DATE WRONG"

E, edays, estart = GRIDS["EMBER MONTH"]
assert classify(E, E, edays, estart) == "CALENDAR TRUE"
assert classify(grid_for(30, 3), E, edays, estart) == "SHIFTED", "the whole month re-anchored one weekday late: every date one column right, sequence perfect"
assert classify(grid_for(30, 1), E, edays, estart) == "SHIFTED", "the whole month re-anchored one weekday early"
# Minimal CONTROL WRONG: swap dates 1 and 7 (1 lands in week 2's Wednesday cell's pair) - not a uniform shift, anchor wrong.
sw = [row[:] for row in E]
p1 = (0, 2); p7 = (1, 1)
sw[p1[0]][p1[1]], sw[p7[0]][p7[1]] = "7", "1"
assert classify(sw, E, edays, estart) == "CONTROL WRONG", classify(sw, E, edays, estart)
dw = [row[:] for row in E]
dw[1][2], dw[1][3] = dw[1][3], dw[1][2]  # swap dates 10 and 11 mid-month, anchor untouched
assert classify(dw, E, edays, estart) == "DATE WRONG", classify(dw, E, edays, estart)
assert classify(E, E, edays, estart, scene="INCOMPLETE") == "UNBUILT"
bad = [row[:] for row in E]; bad[2][3] = "?"
assert classify(bad, E, edays, estart) == "UNBUILT", "an unreadable cell is unbuilt"
print("calendar audit classification OK: true / shifted both ways / control wrong / date wrong / unbuilt all classified")

CARD_TXT = "\n".join([
    "POSTER: EMBER MONTH",
    "DAYS: 30",
    "START: WEDNESDAY (column 3, counting Monday as column 1)",
    "WEEKS: 5",
    "GRID (week 1 at the top; columns are Monday to Sunday, left to right; - is a blank cell):",
    "WEEK 1: - - 1 2 3 4 5",
    "WEEK 2: 6 7 8 9 10 11 12",
    "WEEK 3: 13 14 15 16 17 18 19",
    "WEEK 4: 20 21 22 23 24 25 26",
    "WEEK 5: 27 28 29 30 - - -",
    "LAST: date 30 falls on THURSDAY (column 4)",
    "CONTROL: date 1 - it must sit in week 1 under the carded START weekday; every menu month is anchored on that one cell, so a date 1 under any other weekday means the anchor was never set and every later date inherits the error",
    "CONTROL STATE: WEDNESDAY",
    "DRESSING: deep rust-red numerals on warm cream cells, thin charcoal grid lines and frame, weekday header in charcoal capitals",
])
PROMPT = ("One flat, straight-on, diagram-style calendar page with deep rust-red numerals on warm cream cells, "
          "thin charcoal grid lines and one thin frame, weekday header in charcoal capitals: one header row "
          "naming the seven weekdays MONDAY TUESDAY WEDNESDAY THURSDAY FRIDAY SATURDAY SUNDAY in that order, "
          "then exactly five week rows of seven equal rectangular cells. Date 1 goes in week 1 under "
          "WEDNESDAY; every later date goes one column further right, wrapping from Sunday back to Monday "
          "onto the next week row; dates run consecutively with no gaps, repeats or skips; the cells before "
          "date 1 and after date 30 stay completely blank; each date is one plain numeral, alone in its cell. "
          "The month has 30 dates and date 1 falls on WEDNESDAY - work out every other date's cell yourself "
          "by counting columns from that anchor. No month title, no year, no words beyond the seven weekday "
          "header names, no numbers other than the date numerals 1 to 30, no extra columns, rows or cells, "
          "no second calendar, no two dates in one cell, no decorated or circled dates.")
READ = "\n".join([
    "SCENE: COMPLETE",
    "HEADER: MON TUE WED THU FRI SAT SUN",
    "WEEK 1: - - 1 2 3 4 5",
    "WEEK 2: 6 7 8 9 10 11 12",
    "WEEK 3: 13 14 15 16 17 18 19",
    "WEEK 4: 20 21 22 23 24 25 26",
    "WEEK 5: 27 28 29 30 - - -",
    "WEEK 6: ABSENT",
    "DETAIL: rust-red numerals on cream, five week rows under a full weekday header",
])
CHECK = "\n".join([
    "PLACED: 30 of 30",
    "ALIGNED: 30 of 30",
    "PRESENT: 30 of 30",
    "CONTROL: KEPT",
    "SCENE: COMPLETE",
    "VERDICT: CALENDAR TRUE",
    "DETAIL: every date in its carded cell, date 1 under Wednesday, sequence unbroken.",
])
NOTES = ("Reproduce this calendar page exactly, unchanged - same frame, same header, same grid lines, same "
         "numerals in the same cells, same blanks, same colours, no added cells and no other marks.")
PNG = ("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
       "+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")

mock = MockNanoGPT().start()
try:
    mock.script("POST", "/api/v1/chat/completions", [
        chat_response(CARD_TXT), chat_response(PROMPT), chat_response(READ),
        chat_response(CHECK), chat_response(NOTES),
        chat_response(READ), chat_response(CHECK),
    ])
    mock.script("POST", "/v1/images/generations", [
        image_response(b64_list=[PNG]), image_response(b64_list=[PNG])])
    def decision(probs):
        return {"status": 200, "json": {"answers": {"answer": {
            "type": "choice", "choice": max(probs, key=probs.get), "probabilities": probs}},
            "usage": {"input_tokens": 40, "output_tokens": 0, "cost": 0.00001}}}
    mock.script("POST", "/api/v1/decisions", [
        decision({"calendar true": 0.7, "shifted": 0.1,
                  "date wrong": 0.08, "control wrong": 0.07, "diagram unreadable": 0.05}),
    ])
    wf = Workflow.load("aw-calendar/graphs/calendar-check.noodle-graph.json",
                       base_url=mock.base_url, api_key="<redacted>")
    assert not wf.warnings, wf.warnings
    result = wf.run({})
    for nid, run in result.nodes.items():
        print(f"  node {nid:12s} status={run.status} cost={run.cost_usd}")
    assert not result.errors, result.errors
    chats = mock.requests_to("/api/v1/chat/completions")
    assert len(chats) == 7, len(chats)
    models = [r.json["model"] for r in chats]
    assert models == ["z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash", "z-ai/glm-5.3-flash",
                      "google/gemini-3.8-flash",
                      "z-ai/glm-5.3-flash"], models
    cm0 = str(chats[1].json)
    assert "CALENDAR CARD" in cm0 and "EMBER MONTH" in cm0, cm0[:600]
    rd = str(chats[2].json)
    assert PNG[:40] in rd, "blind reader must carry the picture"
    assert "CALENDAR CARD" not in rd and "EMBER MONTH" not in rd, "reader must be blind to the card"
    cm = str(chats[3].json)
    assert "CALENDAR READ" in cm and "WEEK 1: - - 1 2 3 4 5" in cm, cm[:1500]
    ed = str(chats[4].json)
    assert "CALENDAR AUDIT" in ed and "CALENDAR TRUE" in ed, ed[:1200]
    assert result.nodes["editor"].out["text"] == NOTES, "calendar-true audit must gate the editor to a verbatim copy"
    gens = mock.requests_to("/v1/images/generations")
    assert len(gens) == 2, len(gens)
    assert gens[0].json["model"] == "meta/muse-image/text-to-image"
    assert gens[1].json.get("model") == "meta/muse-image/edit", gens[1].json.get("model")
    ep = str(gens[1].json)
    assert "Reproduce this calendar page exactly" in ep and PNG[:40] in ep, "edit must carry the notes and the round-1 picture"
    dec = mock.requests_to("/api/v1/decisions")
    assert len(dec) == 1
    q = dec[0].json["questions"]["answer"]
    assert q["type"] == "choice" and list(q["criteria"]) == [
        "calendar true", "shifted", "date wrong",
        "control wrong", "diagram unreadable"], q
    assert result.nodes["audit"].out["text"] == "calendar true"
    assert "VERDICT: CALENDAR TRUE" in result.nodes["checker"].out["text"]
    assert "VERDICT: CALENDAR TRUE" in result.nodes["checker2"].out["text"]
    print("outputs:", list(result.outputs))
    print("MOCK RUN OK: card (EMBER MONTH, 30 days from Wednesday, 5 weeks, anchor control) -> brief -> page -> blind calendar read -> calendar audit (CALENDAR TRUE) -> gated editor verbatim copy -> Muse Edit -> blind re-read -> re-audit (CALENDAR TRUE), verdict kept as side output")
finally:
    mock.stop()
