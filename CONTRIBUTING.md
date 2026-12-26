# Contributing a workflow

## 1. Save a working example

Build it in [Nanoodle](https://nanoodle.com/). Use **Save** and put the downloaded graph in `graphs/<slug>.noodle-graph.json`. Use lowercase letters, numbers and hyphens in the slug. Give every text input a useful starting value. Check the blank state for each upload. Keep node IDs stable so existing scripts can still supply inputs by ID.

Give each step a short, distinct name like **Read the stickers**. The editor accepts up to 60 characters. Put directions in the prompt or a comment. Leave enough room for the editor’s controls on a narrow screen. Add a comment named **Start here** beside the first input. The recipe generator fills it from the catalog. Put any custom instructions in a separate comment. Keep longer observations, model settings, dates and measured costs in `graphs/<slug>.NOTE.txt`. The recipe will link to it.

Check the full prompt under **Read text**, including any instructions between
the two inputs in a Join. Keep the speaker, subject and goal consistent with
the example. Try different inputs to catch an instruction that assumes a
particular person or project.

## 2. Add the task to the catalog

Add the slug under the most relevant heading in [catalog.json](catalog.json). Use the ID of an editable, unwired input for `first`. Give the reader a specific change to try in `edit` and an observable test in `check`. Add `caution` for any extra constraint. Only add `"guide": true` if there’s a saved result under the same slug on the site. Keep the title, task, instructions and check in sync with the matching editor card.

Follow the suggested edit through the graph. If a planner must choose one of four scenes, pick one it can actually use. Give readers a check they can perform even when the model says everything worked.

For a damaged scan, show which features to compare with the original.

```json
{
  "restore-the-photo": {
    "title": "Restore a damaged photo",
    "task": "Repair a scan, then compare the repaired face with the original.",
    "first": "photo",
    "edit": "Choose a scan with one face, visible scratches and no private information.",
    "check": "Look closely at the eyes, ears and jewelry. The repair may invent details that the review misses.",
    "guide": true
  }
}
```

When one edit needs several inputs, put their remaining IDs in `also`, in the order someone should visit them. Each must be editable without a wire. Name the text inputs in `edit` so readers can find them. For example, the [folding recipe](recipes/fold-check.md) uses `"first": "ask"` and `"also": ["ask2"]` to give both pictures the same reading instructions. Keep the answer out of both prompts. The [ad recipe](recipes/one-photo-whole-campaign.md) starts with a product photo. Its three layouts share the same **Set design**, **Props** and **Ad copy**.

If you include a measured comparison, save the examples, scoring method and limitations in `evidence/SLUG/README.md`. Set `"measured": true` in the recipe’s `recipe-checks.json` record. For each upload, map its node ID to the PNG or MP4 filename in the same directory under `samples`. The voice cleanup sample uses a pinned public WAV link. Check that the input is safe to share. The title will open this exact graph and both commands will use the sample files.

If a rating ends a branch and another branch revises the same work, add
`revision` with the type of the extra step (`edit`, `tts`, `music` or
`ivideo`). The recipe tells readers what a full run will request. The
generator checks both paths. [Trace a real revision](docs/check-a-revision.md)
before describing a decision as a gate.

For an edit that runs entirely on the device, see [Join two shots](recipes/join-two-shots.md). In `practice.files`, pair each upload ID with a public example file. In `practice.result`, describe something you can see or hear in the actual output. Try the saved files before writing this check. Keep `edit` and `check` useful to someone bringing their own files. Use the slug of the [field note](https://nanoodle.com/guide/field-notes/) in `story`. Add the corresponding files and their source hashes to the site so **Use sample** works there too.

### Give readers a result they can check

For a model workflow, record what happened in `graphs/<slug>.NOTE.txt`. State which inputs you tried, what you verified by hand and where the result fell short. Keep the original record when a later change improves a prompt. Distinguish measured prices from estimates and simulated replies from runs with a provider.

Add an entry under the same slug in [recipe-checks.json](recipe-checks.json).

- `source` is an exact phrase that appears once in the note, on a single line. It locates the relevant passage even if the line number changes.
- `observation` describes the earlier result. Include a concrete detail. A high score alone can hide a missing line or a change in wording.
- `try` gives the reader a short task they can do without a key. For example, [check the centers of a puzzle cube](recipes/twist-check.md#check-the-result).

Use one line of plain text for each field. Use at most 270 characters each for the observation and the task. Both appear in the editor and library as well as the recipe. A local practice edit uses its saved sample and `practice.result` instead.

## 3. Generate and verify the links

```sh
npm run recipes
npm test
```

Open the **Wiring diagram** in the generated recipe. Follow one wire down
to the next box. Check its number against **Receives from** in the table
and the names in **Outline**. The arrow on each card names its output.
For a Join, input a comes before b, even when b has a lower step number.
Several stills going to the same box share a wire. A shortened input preview
still has its full text in the graph.

The generator draws the diagrams in `recipes/maps/` from names and connections.
Keep names short enough to recognize on a phone. Check that a new name makes
sense to someone reading the diagram without the prompt. See the
[artwork sources](brand/README.md) to update the symbols and colors.

Read **Find your results** as someone trying to check the work. Can you find
the assignment, the pictures or recordings being compared and the verdict?
The generator adds `--save-step` for intermediate media and selected text
results. Final media is saved automatically. Check that the step numbers,
file names and printed results match the commands. For an example, follow
[the two drawings of a folded sheet](docs/check-a-revision.md#keep-both-drawings).
The offline tests below let you check the requests before spending credit.

Commit the generated README, recipe and recipes index with the graph and catalog. Tests check every row, decode the portable links, compare each graph and check the instructions for stale commands.

The portable link works immediately. To publish the short editor link, sync the reviewed revision in the [site repository](https://github.com/nanoodlecom/nanoodle) with `node scripts/sync-examples.mjs --graphs ../awesome-noodles/graphs` and run its browser checks. Open the public link after deployment.

## Offline checks

### Check the recipe logic

You can test a recipe’s logic before paying for a run. For example, the [puzzle cube test](test/validate_twist.py) simulates the turns, then feeds the workflow a set of prepared answers. A passing test tells you the steps handled those answers correctly. You still need to look at a real drawing to check the stickers.

Use Python 3.11 or newer and a checkout of [nanoodle-py](https://github.com/nanoodlecom/nanoodle-py) beside this repository. The test server lives in the checkout. If you keep it elsewhere, set `NANOODLE_PY` to its path. Install FFmpeg with ffprobe for the media tests. From the root of awesome-noodles, run the following in a Python virtual environment.

```sh
python3 -m pip install "Pillow>=11.3"
python3 test/validate_twist.py
python3 scripts/check-simulations.py
```

The last command runs all the simulations in temporary directories without keys. The Python requests go to a local server. The video test also makes a small MP4, extracts real frames and removes the temporary files.

To add a simulation, use `test/validate_<name>.py`. Drop a final `-check` from the recipe slug and replace hyphens with underscores. Load the actual graph with `graph_path("twist-check")` using your recipe’s slug. Check the requests as well as the answers. Run `npm run recipes` to link the simulation from the recipe and `npm test` to verify the links.

### Try the terminal commands

With Node.js 24 and the same Python setup, put the [site](https://github.com/nanoodlecom/nanoodle),
[JavaScript runner](https://github.com/nanoodlecom/nanoodle-js) and Python runner beside this checkout.
Use the two runner revisions in the [terminal guide](recipes/README.md#current-runners).
Install FFmpeg and ffprobe for the local video edits.

From this repository, replace `rewrite-check` with your recipe name.
Leave out the name to check every recipe.

```sh
node ../nanoodle/scripts/smoke-workflow-runs.mjs --recipes rewrite-check
```

The test uses local copies of the graphs and temporary folders. It checks
the inputs and outputs printed by `inspect`, the models requested by `run`
and the files listed under **Find your results**. If the recipe suggests
changing text, both runners try all the listed inputs together. They
keep any required uploads, send distinct markers for the different text
files to a simulated provider and save the new files under `./second`.
The first results must stay intact. You can run these checks
without a key or credit.

## Rules

- **It must load and run.** Open your own link in the editor and run it
  end-to-end before submitting.
- **Describe the cost.** Give a dated estimate or a measured example for paid steps. State any local software requirements for no-key examples.
- **Keep it safe-for-work.** Prompts, node names, outputs — all of it.
- **One PR per noodle.** Small PRs get merged fast.
- **No secrets.** Graph files must not contain API keys, tokens, or personal
  data — remember the whole graph is public in the URL.

## Curation bar

Choose a distinct task someone can finish and verify.

- For a model workflow, explain what one step contributes to the next or how the comparison changes a decision. Remove any prompt-writing or review step that adds no useful information.
- For a local exercise, supply files the reader can try without an account. Include a specific check such as the duration, number of frames or sound at a cut. Test different inputs, including the effect of switching their order when relevant.
- Name the user, repeatable task, required inputs and usable output. A new setting or model name alone does not justify a duplicate workflow.
- Changing each advertised input must change the result meaningfully. Keep sample-specific subjects in editable inputs, never in reusable system instructions.
- When using a model, check the ID, input types, reference counts, supported sizes and settings in the provider catalog. Record the date and price basis. Judge quality from the actual results.
- Run the default and at least one materially different input. Inspect actual outputs against explicit acceptance criteria, including text/fact preservation, identity, geometry, motion or audio as appropriate. Record which checks passed and any failures. Structural tests alone are insufficient.
- Share a real output or finished application where possible, with its graph/skill and reproducible invocation. Distinguish generated assets from local processing and agent-written code.
- Remove or archive examples that duplicate a stronger workflow, offer decorative controls, make unsupported quality claims, or cannot meet their stated output bar.

Record the decision, model rationale, output checks and verification evidence in [CURATION.md](CURATION.md).

## Examples that finish a goal

For a skill example, lead with a result someone can try, then show the capability they can give their own agent. [Iron Verdict](https://nanoodle.com/examples/iron-verdict/) is the first model: a character brief becomes reusable animation assets, which a coding agent turns into a playable fighter.

Include the user goal, the exact skill and workflow, the finished artifact, a reproducible invocation, observed cost and validation, and known limits. Distinguish model output, local processing and agent-written application code. Publish the linked skill and graph before or alongside the example. Prefer a useful completed task over an impressive intermediate image. Explain what the skill enables without claiming the goal was previously impossible.
