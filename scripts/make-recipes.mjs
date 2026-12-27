#!/usr/bin/env node
// catalog.json is the editor-written copy. Derive names, filenames, inputs,
// example commands and portable share links from the actual graphs.
import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync, realpathSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { authorInputs, independentRevision } from "./graph-io.mjs";
import { makeLink } from "./make-link.mjs";
import { diagram, soundtrack, sourceIds } from "./wiring.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const cell = text => text.replaceAll("|", "\\|");
const code = text => "`" + text + "`";
const block = text => "```sh\n" + text + "\n```";
const readJson = file => JSON.parse(readFileSync(file, "utf8"));

// A practice edit is allowed to promise no model calls only while all of
// its steps are local. Keep the saved inputs next to their command-line keys.
function practiceFiles(practice, graph, inputs, slug) {
  const local = new Set(["comment", "vupload", "aupload", "vframes", "combine", "soundtrack", "extractaudio", "trim"]);
  if (!graph.nodes.every(n => local.has(n.type)) || !/^[a-z0-9-]+$/.test(practice.story))
    throw new Error("Expected a local edit with a related field note for " + slug);
  if (typeof practice.result !== "string" || !practice.result.trim() || practice.result.includes("\n"))
    throw new Error("Describe the result of the saved inputs for " + slug);
  if (inputs.length !== Object.keys(practice.files).length) throw new Error("Missing files for " + slug);
  for (const input of inputs) {
    const url = practice.files[input.nodeId];
    if (!/^https:\/\/media\.nanoodle\.com\/subnano\/[a-z0-9-]+\/[a-zA-Z0-9_-]+\.(mp4|mp3)$/.test(url) ||
        !url.endsWith(input.kind === "video" ? ".mp4" : ".mp3")) throw new Error("Wrong practice file for " + input.cli);
    input.sample = url;
  }
}

// Anchor the summary to a passage, so a moved line is harmless and a
// replaced or ambiguous source makes the author review the example.
export function workedCheck(slug, note, record) {
  const { source, observation, try: exercise } = record ?? {};
  if (![source, observation, exercise].every(text =>
    typeof text === "string" && text.trim() && !/[\r\n]/.test(text))) {
    throw new Error(slug + " needs a source, an observation and a check");
  }
  if ([observation, exercise].some(text => text.length > 270 || /[<>]/.test(text)))
    throw new Error(slug + " needs a brief, plain-text observation and check");
  const start = note.indexOf(source);
  if (start < 0 || start !== note.lastIndexOf(source))
    throw new Error(slug + " needs a unique source passage in its notes");
  return { line: note.slice(0, start).split("\n").length, observation, exercise };
}

// A measured recipe pairs the exact graph with the material it was tested on.
// Only voice isolation needs a hosted input. Pin its copy to a public commit.
function measuredFiles(root, slug, inputs, record) {
  if (!record?.measured && !record?.samples) return;
  const dir = "evidence/" + slug + "/";
  const page = dir + "README.md";
  if (record.measured !== true || !existsSync(join(root, page)))
    throw new Error("Missing measurements for " + slug);
  const files = inputs.filter(i => i.required);
  const samples = record.samples ?? {};
  if (Object.keys(samples).length !== files.length) throw new Error("Unexpected sample count for " + slug);
  for (const input of files) {
    const sample = samples[input.nodeId];
    if (typeof sample !== "string") throw new Error("Missing sample for " + input.cli);
    let name = sample;
    if (input.kind === "audio") {
      const match = /^https:\/\/raw\.githubusercontent\.com\/nanoodlecom\/awesome-noodles\/[0-9a-f]{40}\/evidence\/clean-voice-rescue\/([\w-]+\.wav)$/.exec(sample);
      if (slug !== "clean-voice-rescue" || !match) throw new Error("Expected a pinned voice sample");
      input.hosted = sample;
      name = match[1];
    }
    const ext = { image: "png", video: "mp4", audio: "wav" }[input.kind];
    const path = join(realpathSync(root), dir, name);
    if (!/^[\w-]+\.\w+$/.test(name) || !name.endsWith("." + ext) || !existsSync(path) ||
        realpathSync(path) !== path || !statSync(path).isFile() || !statSync(path).size)
      throw new Error("Invalid " + slug + " sample for " + input.cli);
    input.example = dir + name;
  }
  return page;
}

export function collectRecipes(root = ROOT) {
  const entries = [];
  const groups = readJson(join(root, "catalog.json"));
  const path = join(root, "recipe-checks.json");
  const checks = new Map(Object.entries(readJson(path)));
  const remaining = new Set(readdirSync(join(root, "graphs")).filter(f => f.endsWith(".json")));
  for (const [group, items] of Object.entries(groups)) {
    for (const [slug, copy] of Object.entries(items)) {
      const file = slug + ".noodle-graph.json";
      if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug) || !remaining.delete(file))
        throw new Error("Unknown or duplicate catalog slug " + slug);
      for (const k of ["title", "task", "first", "edit", "check"]) {
        if (!copy[k]?.trim() || /[\r\n|]/.test(copy[k])) throw new Error(slug + " needs one line for " + k);
      }
      const graphRel = "graphs/" + file;
      const graph = readJson(join(root, graphRel));
      const revision = independentRevision(graph);
      if (revision !== copy.revision)
        throw new Error(slug + (revision ? " needs revision set to " + revision : " has no separate revision. Remove revision."));
      const inputs = authorInputs(graph);
      if (copy.practice) practiceFiles(copy.practice, graph, inputs, slug);
      const measured = measuredFiles(root, slug, inputs, checks.get(slug));
      const first = inputs.find(i => i.nodeId === copy.first);
      if (!first) throw new Error(slug + " needs an editable first input");
      const otherIds = copy.also ?? [];
      if (!Array.isArray(otherIds) || new Set([copy.first, ...otherIds]).size !== 1 + otherIds.length)
        throw new Error(slug + " needs distinct inputs in first and also");
      const also = otherIds.map(id => inputs.find(i => i.nodeId === id));
      // An edit can start with an upload, then visit the other photos and
      // their instructions in order. Use the short label before a subtitle.
      for (const input of also) {
        if (first.required && input?.required) continue;
        if (input?.kind !== "text" || !copy.edit.includes(input.key.split(/ · | — /)[0]))
          throw new Error(slug + " needs editable inputs named in its instructions");
      }
      const missing = inputs.find(i => !i.required && !i.hasDefault);
      if (missing) throw new Error(slug + " needs a default for " + missing.cli);
      const noteRel = "graphs/" + slug + ".NOTE.txt";
      const note = existsSync(join(root, noteRel)) ? noteRel : null;
      let worked = null;
      if (!copy.practice) {
        if (!note) throw new Error(slug + " needs run notes at " + noteRel);
        worked = workedCheck(slug, readFileSync(join(root, note), "utf8"), checks.get(slug));
        checks.delete(slug);
      }
      const testFile = "test/validate_" + slug.replace(/-check$/, "").replaceAll("-", "_") + ".py";
      const simulation = existsSync(join(root, testFile)) ? testFile : null;
      entries.push({ ...copy, group, slug, graphRel, graph, inputs, first, also, note, worked, simulation, measured, shareUrl: makeLink(graph) });
    }
  }
  if (checks.size) throw new Error("Unknown recipes in recipe-checks.json: " + [...checks].join(", "));
  if (remaining.size) throw new Error("Missing from catalog.json: " + [...remaining].join(", "));
  return entries;
}

// Keep the same numbers in the connection, model and result tables.
// Put independent inputs first, beginning with the suggested edits.
// When a step finishes, its outgoing wires decide which steps are ready
// next. A single source can supply several ports, such as four stills.
export function orderedSteps(graph, firstId, also = []) {
  const nodes = new Map(graph.nodes.map(n => [n.id, n]));
  if (nodes.size !== graph.nodes.length) throw new Error("Duplicate node ID");
  const needs = new Map(graph.nodes.map(n => [n.id, 0]));
  const sends = new Map(graph.nodes.map(n => [n.id, []]));
  for (const { from, to } of graph.links) {
    if (!nodes.has(from.node) || !nodes.has(to.node) || !from.port || !to.port)
      throw new Error("Missing connection endpoint");
    sends.get(from.node).push(to.node);
    needs.set(to.node, needs.get(to.node) + 1);
  }
  const queue = graph.nodes.filter(n => !needs.get(n.id));
  const start = new Set(firstId ? [firstId, ...also] : []);
  for (const id of start) {
    if (!queue.some(n => n.id === id && n.type !== "comment"))
      throw new Error("Each suggested edit must begin at an independent input");
  }
  for (const node of queue) {
    for (const id of sends.get(node.id)) {
      needs.set(id, needs.get(id) - 1);
      if (needs.get(id) === 0) queue.push(nodes.get(id));
    }
  }
  if (queue.length !== nodes.size) throw new Error("Cycle in workflow");
  const rest = queue.filter(n => n.type !== "comment" && !start.has(n.id));
  return [...Array.from(start, id => nodes.get(id)), ...rest];
}

function sampleText(value) {
  const text = value.trim().replace(/\s+/g, " ");
  const chars = Array.from(text);
  const preview = chars.length <= 110 ? text
    : chars.slice(0, 109).join("").replace(/\s+\S*$/, "") + "…";
  // A prompt can include markup. Display it as text inside the input table.
  return preview.replace(/[&<>\\`*_~\[\]]/g, c => "&#" + c.codePointAt(0) + ";");
}

const actions = {
  text: "Supply text", choice: "Pick an option", upload: "Supply a picture",
  aupload: "Supply audio", vupload: "Supply a video", join: "Join text",
  llm: "Write a response", vision: "Read a picture", image: "Make a picture",
  edit: "Edit a picture", inpaint: "Replace a region", resize: "Resize a picture", composite: "Arrange pictures",
  combine: "Join clips", soundtrack: "Add a soundtrack", vframes: "Take stills",
  extractaudio: "Extract audio", trim: "Trim audio", music: "Make music",
  tts: "Read aloud", transcribe: "Transcribe audio", cleanvoice: "Isolate a voice",
  remix: "Remix audio", lipsync: "Sync speech to a face", tvideo: "Make a video",
  ivideo: "Animate a picture", vedit: "Edit a video", model3d: "Build a 3D model",
};
function action(n) {
  if (n.type === "music" && /sound-effects|sfx/.test(n.fields.model)) return "Make a sound effect";
  if (n.type === "model3d" && n.fields.model === "hyper3d/lowpoly") return "Reduce mesh detail";
  if (n.type === "model3d" && n.fields.model === "hyper3d/rigging") return "Rig a character";
  if (n.type === "decide") {
    if (n.fields.branch || n.fields.mode === "yesno") return "Answer yes or no";
    if (n.fields.mode === "choose") return "Choose a label";
    if (n.fields.mode === "score") return "Give a score";
    return "Choose a picture";
  }
  if (!Object.hasOwn(actions, n.type)) throw new Error("Describe this step in the recipe: " + n.type);
  return actions[n.type];
}

function connections(graph, steps) {
  const names = new Map(steps.map(n => [n.id, n.name]));
  return steps.map((n, i) => {
    const from = sourceIds(n, graph.links);
    const labels = from.map(id => {
      if (!names.get(id)) throw new Error("Missing step for input of " + n.id);
      return cell(names.get(id));
    });
    return "| " + (i + 1) + ". " + cell(n.name) + " | " +
      action(n) + " | " + (labels.join("<br>") || "—") + " |";
  }).join("\n");
}

function filename(input) {
  if (input.sample) return input.sample.split("/").at(-1);
  const name = input.key.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  return (name || input.nodeId) + ({ image: ".jpg", audio: ".mp3", video: ".mp4" })[input.kind];
}

function needs(e) {
  const required = e.inputs.filter(i => i.required);
  if (!required.length) return "Sample text";
  if (required[0].hosted) return "Public audio link";
  if (required[0].example) return required[0].kind === "video" ? "Sample clip" : "Sample image";
  if (required.length === 1) return { image: "Your photo", video: "Your clip", audio: "Your audio" }[required[0].kind];
  const files = Object.groupBy(required, i => i.kind);
  return Object.entries(files).map(([kind, list]) => kind === "audio" ? "audio" :
    list.length + " " + kind + (list.length > 1 ? "s" : "")).join(" + ");
}

function sections(entries, row, heading) {
  return Object.entries(Object.groupBy(entries, e => e.group))
    .map(([name, group]) => "## " + name + "\n\n" + heading + "\n" + group.map(row).join("\n"))
    .join("\n\n");
}

export function renderReadme(entries) {
  const table = sections(entries, e =>
    `| [${e.title}](${e.measured ? e.shareUrl : "https://nanoodle.com/#library=" + e.slug}) | ${e.task} | ${needs(e)} | [Recipe](recipes/${e.slug}.md) · [JSON](${e.graphRel})${e.measured ? " · [Samples](" + e.measured + ")" : ""} |`,
    "| Open in Nanoodle | What you’ll do | Start with | Files |\n| --- | --- | --- | --- |");
  const contents = [...new Set(entries.map(e => e.group))].map(g =>
    `[${g}](#${g.toLowerCase().replace(/[^\w -]/g, "").replaceAll(" ", "-")})`).join(" · ");
  return `# Awesome Noodles

Explore ${entries.length} editable [Nanoodle](https://nanoodle.com/) workflows. Each box does one job. A wire carries its result to another box.

[![Video and New sound both feed Video with sound.](brand/soundtrack.svg)](recipes/loop-a-soundtrack.md)

In [Repeat a sound under a video](recipes/loop-a-soundtrack.md), the cyan wire carries the video and the green wire carries the new audio. [See all five wire types](https://branding.nanoodle.com/noodles/).

- **First visit?** [Join two train shots](recipes/join-two-shots.md) or [animate a pixel fox](https://nanoodle.com/guide/examples/slice-3d) in your browser without a key. You can also [compare saved storyboard frames](evidence/README.md#storyboard-relay) or [try rewriting a short reply](recipes/humanize-comment.md).
- **[Play before you run](https://nanoodle.com/examples/library/play/).** [Try a silent password](evidence/read-my-lips/README.md), [flip one cell in Life](evidence/life-check/README.md) or [find five chart errors](evidence/bar-chart-audit/README.md). [See the first 12 comparisons](evidence/2026-12-26/README.md) with their samples, scores and costs.
- **Second round.** [Catch a shelf label mix-up](evidence/barcode-check/README.md), [deliver the night mail](evidence/knight-check/README.md) or [follow a moving car](evidence/reframe-the-clip/README.md). [Compare all 13 changes](evidence/2026-12-26/second-pass/README.md).
- **Explore a workflow.** Open a title to see the canvas or a recipe to see its **Wiring diagram**. In **Outline**, expand a name to trace its wires or choose **Read text** to copy a prompt. “Sample text” means you can keep the supplied inputs.
- **Read a result before spending.** In the [spot-the-difference game](recipes/spot-the-difference.md#check-the-result), a feather and a wax seal went missing on top of the five planned changes. [Browse the ${entries.length} current scores](evidence/2026-12-26/cleanup/README.md) or [see all 161 original rankings](evidence/2026-12-26/ranking/README.md).
- **Run with care.** Check **Details** for what a run involves and how to judge the result. Generating new results sends the relevant inputs to the provider and can spend NanoGPT balance. Review the models and estimate first. A model’s own review can miss mistakes.

[Five free edits with previews](https://nanoodle.com/guide/local-edits) · [Live library](https://nanoodle.com/examples/library/) · [Run from a terminal](recipes/) · [Contribute](CONTRIBUTING.md) · [Curation notes](CURATION.md)

${contents}

${table}

## Using a saved copy

Select **JSON** and download the raw file. Use **Load** in the editor to open it in the current workspace. Save your work first or switch to a blank workspace. For a self-contained link to this revision, use the portable link in its recipe. For scripts, use the JSON file with [JavaScript](https://github.com/nanoodlecom/nanoodle-js) or [Python](https://github.com/nanoodlecom/nanoodle-py).

[Example guides](https://nanoodle.com/guide/examples/) · [Field notes](https://nanoodle.com/guide/field-notes/) · [Evidence and limitations](evidence/README.md) · [Offline checks](CONTRIBUTING.md#offline-checks)
`;
}

export function renderIndex(entries) {
  const table = sections(entries, e =>
    `| [${e.title}](${e.slug}.md) | ${cell(e.first.key)} | ${needs(e)} |`,
    "| Recipe | First input to edit | What you need |\n| --- | --- | --- |");
  return `# Run a workflow from a terminal

Each [workflow](../README.md) has a recipe with its inputs, a result check and two ways to run it. Choose **one** command per step. The examples assume your terminal is at the root of a local copy of this repository.

The **Wiring diagram** in each recipe uses the same numbers as the step and result tables. The arrows name the output types. See [the soundtrack recipe](loop-a-soundtrack.md) for a three-step example.

For examples with model steps, read **Check the result** first. The observations come from earlier runs. The linked notes give the context. Prompts, prices and results can change.

1. [Set up one runner](#current-runners). Skip this if your runner already offers the options in your recipe.
2. Open a recipe and try ${code("inspect")}. Once installed, the runner reads the file offline without a key. Review the prompts, models and file inputs.
3. Install FFmpeg with ffprobe for local media steps, including the [five video edits](#local-video-editing) that run without a key. For model steps, set ${code("NANOGPT_API_KEY")} in your environment. Each model run can spend balance. Use media you have permission to send to the provider. Keep keys out of graphs, shell history and version control.

[Compare the five sample edits](https://nanoodle.com/guide/local-edits). Try one change in each recipe and save the second version in a new folder.

### Change a prompt

Open **Try the edit from step 1 in the terminal** in a recipe that uses text. Copy each full prompt into the file named above it and edit the file. Add the listed options together before ${code("--out")}. Keep any photo, audio or video inputs in the command.

- In the [paper folding example](fold-check.md#use-the-terminal), the same reading instructions go to both pictures. Edit ${code("input.txt")} once and pass it to both readers.
- For [three ads from one photo](one-photo-whole-campaign.md#use-the-terminal), choose your product photo. Edit **Set design**, **Props** and **Ad copy** once each. All three layouts use the same brief.

To keep the first results, change ${code("--out ./out")} to ${code("--out ./second")}. Running a model again can incur another charge.

### Current runners

Choose **one** of the versions tested with these recipes. The first download needs internet access. Older packages can miss a picture under review, save just the first still or cut a soundtrack short.

**[JavaScript](https://github.com/nanoodlecom/nanoodle-js)** — Use a current Node.js 24 release. Run this in your copy of awesome-noodles.

${block("npm install --no-save https://github.com/nanoodlecom/nanoodle-js/archive/d65586bbef8198926de465e3218fa541420e6607.tar.gz")}

**[Python](https://github.com/nanoodlecom/nanoodle-py)** — Use Python 3.11 or newer. Activate a fresh virtual environment first.

${block("python -m pip install https://github.com/nanoodlecom/nanoodle-py/archive/92dbba95924991fae06a1a07733c9ccd0cdb6401.tar.gz")}

Try ${code("npx nanoodle --help")} or ${code("nanoodle-py run --help")}. Look for ${code("--save-step")} to keep drafts, pictures and recordings that another step reviews. For video work, also look for ${code("--video-models")}. The version number alone may be the same as an older package.

[Command guide](https://nanoodle.com/guide/run-headless) · [MCP](https://github.com/nanoodlecom/nanoodle-mcp) · [GitHub Action](https://github.com/nanoodlecom/run-noodle-action)

${table}
`;
}

// The examples and settings match the five exercises in the guide.
const exercises = {
  "join-two-shots": {
    link: "Watch the cut at five seconds",
    settings: "--set combine.dedup=true",
    check: "The second shot loses its first frame. At 24 frames per second, the video is about 0.04 seconds shorter. Keep this option off for different camera angles.",
  },
  "inspect-four-frames": {
    link: "Compare all four pictures",
    settings: "--set frames.dir=end --set frames.stride=60 --set frames.startSec=2.5 --set frames.endSec=7.5",
    check: "At 24 frames per second, a stride of 60 gives you a picture every 2.5 seconds. Reading backward in this range gives you three pictures. Look for the beam, the paw and the wave.",
  },
  "save-a-sound-bite": {
    link: "Listen to both cuts",
    settings: "--set short.start=1.6 --set short.length=4.4",
    check: "The second cut keeps the last words, “kitchen table”, and a short pause. Both files are named " + code("Three-second_clip.wav") + " after the step.",
  },
  "loop-a-soundtrack": {
    link: "Hear the two endings",
    settings: "--set mix.loop=false",
    check: "The rain stops at five seconds. Listen for a brief silence before the picture ends.",
  },
  "score-three-scenes": {
    link: "Watch the three trips",
    settings: "--set combine.dedup=false",
    check: "Keeping the first frame after each cut gives you 363 frames instead of 361. Listen for the same piano melody through all three scenes.",
  },
};

// Runners print final text and save final media. If a later step reviews
// a picture, leaving it out of the command can cost readers a second run.
const resultKinds = {
  image: "Picture", edit: "Picture", resize: "Picture", composite: "Picture", vframes: "Stills",
  ivideo: "Video", tvideo: "Video", lipsync: "Video", combine: "Video", soundtrack: "Video",
  extractaudio: "Audio", trim: "Audio", music: "Audio", remix: "Audio", tts: "Audio",
  cleanvoice: "Audio", model3d: "3D file",
};

function planResults(e, steps) {
  const used = new Set(e.graph.links.map(l => l.from.node));
  const keep = [], rows = [];
  function save(id, media) {
    if (!/^[A-Za-z0-9][A-Za-z0-9_-]*$/.test(id)) throw new Error("Unsafe step ID for CLI: " + id);
    keep.push(id);
    return " · " + code("step-" + id + (media ? "" : ".txt"));
  }
  let printed = false;
  for (const [i, n] of steps.entries()) {
    const kind = resultKinds[n.type];
    let where;
    if (!used.has(n.id)) {
      if (kind) {
        const prefix = n.name.replace(/[^\w.-]+/g, "_");
        if (/^_|_$/.test(prefix)) throw new Error("Choose a result name that works in both runners: " + n.name);
        where = kind + " · " + code(prefix);
      } else {
        printed = true;
        where = "Read in the terminal" + (e.measured ? save(n.id, false) : "");
      }
    } else {
      // Keep the assignment and first review for independent comparison,
      // plus the transcripts, replies and selection behind a verdict.
      const writing = ["director", "checker", "guard"].includes(n.id) ||
        n.type === "transcribe" || n.type === "decide" || ((e.measured || e.slug === "humanize-comment") && n.type === "llm");
      if (e.practice || (!kind && !writing)) continue;
      where = (kind || "Text") + save(n.id, kind);
    }
    const row = "| " + (i + 1) + ". " + cell(n.name) + " | ";
    rows.push(row + where + " |");
    // A saved image selection includes the decision record and the chosen
    // picture. Its extension depends on which of the inputs won.
    if (keep.includes(n.id) && n.type === "decide" && n.fields.mode === "pick" &&
        e.graph.links.some(l => l.from.node === n.id && l.from.port === "image")) {
      rows.push(row + "Decision details · " + code("step-" + n.id + "_decision.json") + " |");
      rows.push(row + "Chosen picture · " + code("step-" + n.id + "_image") + " |");
    }
  }
  return { keep, rows, printed };
}

// When a recipe compares two readings, changing just one prompt can
// change the test itself. Use the same file for matching prompts.
function textEdit({ first, also, graph, edit }) {
  const value = input => graph.nodes.find(n => n.id === input.nodeId).fields.text;
  const prompts = [first, ...also].filter(input => input.kind === "text");
  if (!prompts.length) return "";
  const flags = [], sections = [];
  let files = 0;
  for (const [index, input] of prompts.entries()) {
    const text = value(input);
    const shared = index && value(prompts[0]) === text;
    const file = index && !shared ? "input" + (index + 1) + ".txt" : "input.txt";
    flags.push("--input " + input.cli + "=@" + file);
    const label = "**" + input.key + "**";
    if (shared) {
      sections.push("Use the same file for " + label + ".");
    } else {
      files++;
      // Prompts may contain Markdown. Keep even an example fence inside
      // the copyable text, and never replace a long input with its preview.
      const fence = "~".repeat(Math.max(3, ...(text.match(/~+/g) || []).map(s => s.length + 1)));
      sections.push(label + " → " + code(file) + "\n\n" + fence + "text\n" + text + "\n" + fence);
    }
  }
  return [
    "<details>\n<summary>Try the edit from step 1 in the terminal</summary>",
    "Copy the full text below into the named " + (files > 1 ? "files." : "file.") + " " + edit,
    ...sections,
    "Add " + (flags.length === 1 ? "this option" : "these options together") +
      " before " + code("--out") + " in one command below." + (first.required ? " Keep the file inputs." : ""),
    code(flags.join(" ")),
    "</details>",
  ].join("\n\n");
}

function recipeSteps(e) {
  return orderedSteps(e.graph, e.first.nodeId, e.also.map(i => i.nodeId));
}

export function renderRecipe(e, steps = recipeSteps(e)) {
  const exercise = exercises[e.slug];
  if (!!exercise !== !!e.practice) throw new Error("Missing practice edit or exercise for " + e.slug);
  const files = e.inputs.filter(i => i.required);
  const hasVideo = e.graph.nodes.some(node => ["tvideo", "ivideo", "vedit", "lipsync"].includes(node.type));
  const { keep, rows, printed } = planResults(e, steps);
  const separator = keep.length || files.length > 1 || (hasVideo && files.length) ? " \\\n  " : " ";
  const flags = files.map(i => separator + "--input " + i.cli + "=" + (i.hosted || "@" + (i.example || filename(i)))).join("") +
    (hasVideo ? separator + "--video-models video-models.json" : "") +
    keep.map((id, i) => (i % 2 ? " " : separator) + "--save-step " + id).join("");
  const settings = hasVideo ? "Save the [public video settings](https://nano-gpt.com/api/v1/video-models) as " +
    code("video-models.json") + " in the repository root. This lets both commands use the selected model’s settings, including resolution. " +
    "If your CLI lacks " + code("--video-models") + ", [install the current source](README.md#current-runners). " +
    "Check the price in the editor first. The provider can charge more for a higher resolution.\n\n" : "";
  const samples = new Map(e.graph.nodes.filter(n => n.type === "text" && n.fields?.text)
    .map(n => [n.id, sampleText(n.fields.text)]));
  const previews = e.inputs.some(i => samples.get(i.nodeId)?.endsWith("…"));
  const order = new Map(steps.map((node, i) => [node.id, i]));
  const inputRows = [...e.inputs].sort((a, b) => order.get(a.nodeId) - order.get(b.nodeId)).map(i => {
    const how = i.example ? "[" + i.example.split("/").at(-1) + "](" + (i.hosted || "../" + i.example) + ")" :
      i.sample ? "[" + filename(i) + "](" + i.sample + ")" : i.required ? "Your " + i.kind + ", e.g. " + code(filename(i)) : i.kind === "choice"
      ? "Pick " + i.options.map(code).join(" or ") : samples.get(i.nodeId);
    return `| ${cell(i.key)} | ${cell(how)} | ${code(i.cli)} |`;
  }).join("\n");
  const models = steps.filter(n => n.fields?.model && n.type !== "mupload");
  const review = models.length ? "This workflow has " + models.length + " model " + (models.length === 1 ? "step" : "steps") + ". " : "";
  const extra = { edit: "an image edit", music: "a second music track", tts: "a second reading", ivideo: "a second video" };
  const costNote = e.revision
    ? "**Before running** A full run requests " + extra[e.revision] + " even if the first attempt passes. " +
      "[The rating is a separate result](../docs/check-a-revision.md).\n\n"
    : "";
  const own = "Find **" + e.first.key + "** on the canvas or use the magnifier beside its name in **Outline**. " + e.edit;
  const examples = files.filter(i => i.example);
  const sample = examples[0];
  const sampleLinks = examples.map(i => "[" + i.key + "](" + (i.hosted || "../" + i.example) + ")");
  const first = e.practice ? "Choose **Use sample** to fill the empty inputs." :
    examples.length > 1 ? own + " To reproduce the original run, load the samples for " +
      sampleLinks.slice(0, -1).join(", ") + " and " + sampleLinks.at(-1) + " and keep the supplied text." :
    own + (sample ?
    (sample.hosted ? " Copy the [sample URL](" + sample.hosted + ") to try the saved recording." :
      " To follow the worked example, download the [sample " + sample.kind + "](../" + sample.example + ") and keep the supplied text.") : "");
  const run = e.practice
    ? "Choose **Run** and keep the tab visible. These steps run on this device without a model or API key."
    : review + "Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.";
  const ffmpeg = e.measured && steps.some(n => ["trim", "vframes"].includes(n.type));
  const images = e.measured && steps.some(n => ["resize", "composite"].includes(n.type));
  const cost = e.practice ? "Install FFmpeg with ffprobe. You can run this edit offline without a key." :
    (ffmpeg ? "Install FFmpeg with ffprobe for the local media steps. " :
      images ? "The JavaScript runner can need FFmpeg and ffprobe for local image steps. Python uses Pillow. " : "") +
    "Generating results sends the relevant inputs to the provider and **spends balance**. Set " + code("NANOGPT_API_KEY") + " in your environment.";
  const practice = e.practice ? "\nUse your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#" + e.practice.story + "). Save each file under its linked name in the repository root for the commands below.\n" : "";
  const joinTip = steps.some(n => n.type === "join")
    ? " **Join text** takes the inputs in the order shown. Its separator can include instructions." : "";
  const diagramHint = steps.some(n => n.type === "vframes")
    ? " Stills from one step to another share a wire." : "";
  const details = `<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.${diagramHint}

![Diagram of ${steps.length} ${steps.length === 1 ? "step" : "steps"}. The next table lists the same connections.](maps/${e.slug}.svg)

</details>

<details>
<summary>${steps.length === 1 ? "The only step" : "How the " + steps.length + " steps connect"}</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.${joinTip}

| Step | Action | Receives from |
| --- | --- | --- |
${connections(e.graph, steps)}

</details>

` + (models.length ? `<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
${models.map(n => "| " + (steps.indexOf(n) + 1) + ". " + cell(n.name) + " | " + code(n.fields.model) + " |").join("\n")}

</details>

` : "");
  const simulation = e.simulation ? `<details>
<summary>Test the steps without a model</summary>

This [Python test](../${e.simulation}) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

${block("python3 " + e.simulation)}

</details>

` : "";
  const comparison = exercise ? " [" + exercise.link + "](https://nanoodle.com/guide/local-edits#" + e.slug + ")." : "";
  const again = exercise ? "## Try one change\n\nUse the sample files. Replace " + code("--out ./out") +
    " in the same command with " + code(exercise.settings + " --out ./second") + ".\n\n" + exercise.check + "\n\n" : "";
  const runner = e.slug === "inspect-four-frames" ? "Look for " + code("frames.stride") +
    " in Settings. If it is missing, [update the runner](README.md#current-runners) before continuing. Older versions save only the first picture.\n\n" : "";
  const save = keep.length ? "Check that " + code("npx nanoodle --help") + " or " + code("nanoodle-py run --help") +
    " lists " + code("--save-step") + ". If it’s missing, [install the current runner](README.md#current-runners). " +
    "This option saves " + (e.measured ? "the selected" : "earlier") + " results without repeating the model calls.\n\n" : "";
  const results = e.practice ? "" : "### Find your results\n\n" +
    "Open " + code("./out") + " and match the start of each filename to the step below. " +
    "The terminal shows the file paths" + (printed ? " and final text" : "") +
    ". To keep these files next time, change " + code("--out ./out") + " to " + code("--out ./second") + ".\n\n| Step | Where to look |\n| --- | --- |\n" + rows.join("\n") + "\n\n";
  const example = [
    sample?.hosted ? "The commands use the public sample URL. Replace it with a direct HTTPS link to audio you have permission to share. Leave off the " + code("@") + "." :
      examples.length > 1 ? "The commands use the samples from this repository. To try your own files, replace the paths after " + code("@") + "." :
      sample ? "The commands use the sample from this repository. To try your own file, replace the path after " + code("@") + "." :
      files.length ? "Use the paths to your files after " + code("@") + "." : "",
    textEdit(e),
  ].filter(Boolean).join("\n\n");
  const more = (e.guide ? " · [Saved result](https://nanoodle.com/guide/examples/" + e.slug + ")" : "") +
    (e.worked ? " · [Worked check](#check-the-result)" :
      e.note ? " · [Original notes and limitations](../" + e.note + ")" : "");
  const worked = e.worked ? [
    "## Check the result",
    e.worked.observation + " [Run notes](../" + e.note + "#L" + e.worked.line + ")",
    e.worked.exercise,
    "",
  ].join("\n\n") : "";
  const playable = [
    "caption-the-clip", "clock-check", "contour-check", "float-check", "kanizsa-check",
    "knight-check", "lens-check", "life-check", "morse-check", "read-my-lips", "reframe-the-clip"
  ];
  const player = playable.includes(e.slug)
    ? "[Try without a key](https://nanoodle.com/examples/library/play/" + e.slug + "/) · " : "";
  const links = e.measured
    ? "[Open this version in Nanoodle](" + e.shareUrl + ") · [Graph JSON](../" + e.graphRel + ") · [Samples and scores](../" + e.measured + ")"
    : "[Open in Nanoodle](https://nanoodle.com/#library=" + e.slug + ") · [Graph JSON](../" + e.graphRel + ") · [Portable link](" + e.shareUrl + ")";
  return `# ${e.title}

${e.task}

${player}${links}${more}${e.slug === "float-check" ? "\n\n**Avoid spoilers.** The player reveals your crossing alone. The graph produces all ten endings so you can play another round from the same log." : ""}

## Try it in the editor

${costNote}1. ${first}
2. ${run}
3. ${e.check}
${e.practice ? "\n**With the sample** " + e.practice.result + comparison + "\n\n**With your own files** " + own + "\n" : ""}${e.caution ? "\n" + e.caution + "\n" : ""}
${worked}## Inputs
${practice}
${previews ? "An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.\n\n" : ""}| Input | ${e.practice ? "Saved file" : "Sample or file"} | Command-line key |
| --- | --- | --- |
${inputRows}

${details}${simulation}## Use the terminal

[Install one CLI](README.md${e.practice || keep.length ? "#current-runners" : ""}) and work from the repository root. Inspect the graph offline without a key using either command.

${block("npx nanoodle inspect " + e.graphRel)}

${block("nanoodle-py inspect " + e.graphRel)}

${runner}${settings}${save}${cost}

${example}

Run **one** command${e.practice ? " and look in " + code("./out") + " for the results" : ""}.

**JavaScript**

${block("npx nanoodle run " + e.graphRel + flags + separator + "--out ./out")}

**Python**

${block("nanoodle-py run " + e.graphRel + flags + separator + "--out ./out")}

${results}${again}[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
`;
}

export function generatedFiles(root = ROOT) {
  const entries = collectRecipes(root);
  const files = { "recipes/README.md": renderIndex(entries) };
  for (const e of entries) {
    const steps = recipeSteps(e);
    files["recipes/" + e.slug + ".md"] = renderRecipe(e, steps);
    files["recipes/maps/" + e.slug + ".svg"] = diagram(e.title, steps, e.graph.links);
    if (e.slug === "loop-a-soundtrack") files["brand/soundtrack.svg"] = soundtrack();
  }
  return { entries, files };
}

export function startNote(e) {
  return [e.title, e.task, "Start with " + e.first.key + ". " + e.check].join("\n\n");
}

function refreshNotes(root) {
  for (const e of collectRecipes(root)) {
    const note = e.graph.nodes.find(n => n.type === "comment" && n.name === "Start here");
    if (!note || note.fields.text === startNote(e)) continue;
    note.fields.text = startNote(e);
    const file = join(root, e.graphRel);
    const indent = readFileSync(file, "utf8").match(/\n([ \t]+)"/)?.[1] || "  ";
    writeFileSync(file, JSON.stringify(e.graph, null, indent) + "\n");
  }
}

export function writeRecipes(root = ROOT) {
  refreshNotes(root);
  const { entries, files } = generatedFiles(root);
  mkdirSync(join(root, "recipes", "maps"), { recursive: true });
  mkdirSync(join(root, "brand"), { recursive: true });
  writeFileSync(join(root, "README.md"), renderReadme(entries));
  for (const [rel, body] of Object.entries(files)) writeFileSync(join(root, rel), body);
  return { entries, files };
}

if (process.argv[1] && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  const { entries } = writeRecipes();
  console.log(`Generated README and ${entries.length} recipes with wiring diagrams and index`);
}
