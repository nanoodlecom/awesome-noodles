"""Check the ticket boundary, the actual recorded logs and the independent answer key."""

import json
from pathlib import Path
import re
import runpy

from recipe_validation import MockNanoGPT, Workflow, chat_response, graph_path, read_graph


path = graph_path("float-check")
graph = read_graph(path)
nodes = {n["id"]: n["fields"] for n in graph["nodes"]}
evidence = Path(path).parents[1] / "evidence" / "float-check"
checks = runpy.run_path(str(evidence / "score.py"))
split_log, measure = checks["split_log"], checks["measure"]
trials = json.loads((evidence / "trials.json").read_text())
expected_system = trials["baseSystem"]
for variant, instruction in trials["extraRule"].items():
    expected_system += "\n" + instruction
    if variant == trials["selected"]:
        break
assert nodes["director"]["system"] == expected_system
for field in ("model", "maxTokens", "reasoningEffort", "temperature"):
    assert nodes["director"][field] == trials[field]

examples = []
for trial in trials["runs"]:
    log = (evidence / trial["file"]).read_text().strip()
    cargo, ticket, reply = split_log(log)
    result = measure(cargo, reply)
    assert result == trial["metrics"], trial["file"]
    if trial["variant"] == trials["selected"]:
        examples.append((cargo, ticket, reply, log))

# All ten triples must be checked. A correct winning line alone is insufficient.
cargo, ticket, reply, _ = examples[0]
assert (nodes["setting"]["text"], nodes["ask"]["text"]) == (cargo, ticket)
assert checks["answer_key"](cargo)["ACE"] == (18, "REEF")
assert checks["answer_key"](cargo)["ACD"] == (15, "PASS")
assert measure(cargo, reply.replace("ACE 18 REEF", "ACE 18 PASS"))["correct"] == 9
assert measure(cargo, "ACD 15 PASS The cake got through.")["correct"] == 1
assert measure(cargo, "BDE 20 REEF The veil caught the reef.")["cargo"] == 0
assert measure(cargo.replace("Gate 15", "Gate 16"), reply)["winning_loads"] == ["ABE", "BCD"]
rows = reply.splitlines()
for i, row in enumerate(rows):
    code, mark, rest = row.split(" ", 2)
    others = rows[:i] + rows[i + 1:]
    wrong = f"{code} {int(mark) + 1} {rest}"
    for damaged in (others, rows + [row], others + [wrong]):
        result = measure(cargo, "\n".join(damaged))
        assert result["wrong_or_missing"] == [code] and result["correct"] == 9

# A player opened without a network should offer the same crossings as the log files.
player = (evidence / "ferry.html").read_text()
embedded = json.loads(re.search(r"^const examples = (.+);$", player, re.MULTILINE)[1])
assert [text.strip() for text in embedded] == [log for *_, log in examples]

with MockNanoGPT() as mock:
    chat = "/api/v1/chat/completions"
    workflow = Workflow.load(path, base_url=mock.base_url, api_key="test-key")
    assert not workflow.warnings, workflow.warnings
    for i, (cargo, ticket, reply, log) in enumerate(examples):
        mock.reset()
        mock.script("POST", chat, [chat_response(reply)])
        data = {"setting.text": cargo, "ask.text": ticket} if i else {}
        result = workflow.run(data)
        assert not result.errors, result.errors
        assert result.nodes["j1"].out["text"] == log
        assert len(mock.requests) == 1
        body = mock.requests_to(chat)[0].json
        assert body["model"] == trials["model"]
        assert body["messages"] == [
            {"role": "system", "content": expected_system},
            {"role": "user", "content": cargo},
        ]
print("Replayed every saved ferry score. Only the cargo list reaches the model.")
