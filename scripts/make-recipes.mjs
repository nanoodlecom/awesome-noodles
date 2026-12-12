#!/usr/bin/env node
// catalog.json is the editor-written copy. Derive names, filenames, inputs,
// example commands and portable share links from the actual graphs.
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync, realpathSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { authorInputs } from "./graph-io.mjs";
import { makeLink } from "./make-link.mjs";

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
  if (inputs.length !== Object.keys(practice.files).length) throw new Error("Missing files for " + slug);
  for (const input of inputs) {
    const url = practice.files[input.nodeId];
    if (!/^https:\/\/media\.nanoodle\.com\/subnano\/[a-z0-9-]+\/[a-zA-Z0-9_-]+\.(mp4|mp3)$/.test(url) ||
        !url.endsWith(input.kind === "video" ? ".mp4" : ".mp3")) throw new Error("Wrong practice file for " + input.cli);
    input.sample = url;
  }
}

export function collectRecipes(root = ROOT) {
  const entries = [];
  const groups = readJson(join(root, "catalog.json"));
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
      const inputs = authorInputs(graph);
      if (copy.practice) practiceFiles(copy.practice, graph, inputs, slug);
      const first = inputs.find(i => i.nodeId === copy.first);
      if (!first) throw new Error(slug + " needs an editable first input");
      const missing = inputs.find(i => !i.required && !i.hasDefault);
      if (missing) throw new Error(slug + " needs a default for " + missing.cli);
      const noteRel = "graphs/" + slug + ".NOTE.txt";
      const note = existsSync(join(root, noteRel)) ? noteRel : null;
      entries.push({ ...copy, group, slug, graphRel, graph, inputs, first, note, shareUrl: makeLink(graph) });
    }
  }
  if (remaining.size) throw new Error("Missing from catalog.json: " + [...remaining].join(", "));
  return entries;
}

// Sort by dependencies, not file order. A solver can be appended to an
// existing graph even though it is needed by the first drawing stage.
export function orderedSteps(graph) {
  const pending = new Map(graph.nodes.map(n => [n.id, n]));
  if (pending.size !== graph.nodes.length) throw new Error("Duplicate node ID");
  const needs = new Map(graph.nodes.map(n => [n.id, new Set()]));
  for (const { from, to } of graph.links) {
    if (!pending.has(from.node) || !pending.has(to.node) || !from.port || !to.port)
      throw new Error("Missing connection endpoint");
    needs.get(to.node).add(from.node);
  }
  const steps = [];
  while (pending.size) {
    const ready = [...pending.values()].filter(n => !needs.get(n.id).size);
    if (!ready.length) throw new Error("Cycle in workflow");
    for (const node of ready) {
      pending.delete(node.id);
      for (const deps of needs.values()) deps.delete(node.id);
      if (node.type !== "comment") steps.push(node);
    }
  }
  return steps;
}

function filename(input) {
  if (input.sample) return input.sample.split("/").at(-1);
  const name = input.key.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  return (name || input.nodeId) + ({ image: ".jpg", audio: ".mp3", video: ".mp4" })[input.kind];
}

function needs(e) {
  const required = e.inputs.filter(i => i.required);
  if (!required.length) return "Sample text";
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
    `| [${e.title}](https://nanoodle.com/#library=${e.slug}) | ${e.task} | ${needs(e)} | [Recipe](recipes/${e.slug}.md) · [JSON](${e.graphRel}) |`,
    "| Open in Nanoodle | What you’ll do | Start with | Files |\n| --- | --- | --- | --- |");
  const contents = [...new Set(entries.map(e => e.group))].map(g =>
    `[${g}](#${g.toLowerCase().replace(/[^\w -]/g, "").replaceAll(" ", "-")})`).join(" · ");
  return `# Awesome Noodles

Pick one of ${entries.length} editable [Nanoodle](https://nanoodle.com/) workflows. Each box does one job. Follow the wires to see where its result goes.

- **First visit?** [Join two train shots](recipes/join-two-shots.md) or [animate a pixel fox](https://nanoodle.com/guide/examples/slice-3d) in your browser without a key. You can also [compare saved storyboard frames](evidence/README.md#storyboard-relay) or [try rewriting a short reply](recipes/humanize-comment.md).
- **Try a workflow.** Open a title below and select the first step. The recipe tells you what to change and how to judge the result. “Sample text” means you can leave the supplied inputs in place.
- **Run with care.** Opening a workflow doesn’t run it. Generating new results sends the relevant inputs to the provider and can spend NanoGPT balance. Review the models and estimate first. A model’s own review can miss mistakes.

[Search all workflows](https://nanoodle.com/examples/library/) · [Run from a terminal](recipes/) · [Contribute](CONTRIBUTING.md) · [Curation notes](CURATION.md)

${contents}

${table}

## Using a saved copy

Select **JSON** and download the raw file. Use **Load** in the editor to open it in the current workspace. Save your work first or switch to a blank workspace. For a self-contained link to this revision, use the portable link in its recipe. For scripts, use the JSON file with [JavaScript](https://github.com/nanoodlecom/nanoodle-js) or [Python](https://github.com/nanoodlecom/nanoodle-py).

[Example guides](https://nanoodle.com/guide/examples/) · [Field notes](https://nanoodle.com/guide/field-notes/) · [Evidence and limitations](evidence/README.md)
`;
}

export function renderIndex(entries) {
  const table = sections(entries, e =>
    `| [${e.title}](${e.slug}.md) | ${cell(e.first.key)} | ${needs(e)} |`,
    "| Recipe | First node to edit | What you need |\n| --- | --- | --- |");
  return `# Run a workflow from a terminal

Each [workflow](../README.md) has a recipe with its inputs, a result check and two ways to run it. Choose **one** command per step. The examples assume your terminal is at the root of a local copy of this repository.

1. Install the [JavaScript CLI](https://github.com/nanoodlecom/nanoodle-js) with ${code("npm install nanoodle")} or the [Python CLI](https://github.com/nanoodlecom/nanoodle-py) with ${code("python -m pip install nanoodle")}.
2. Open a recipe and try ${code("inspect")}. Once installed, the CLI reads the file offline without a key. Review the default prompts, models and file inputs.
3. The [local video edits](#local-video-editing) run without a key. Install FFmpeg, including ffprobe. For model steps, set ${code("NANOGPT_API_KEY")} in your environment. Each ${code("run")} can spend balance. Use media you have permission to send to the provider. Keep keys out of graphs, shell history and version control.

### Current runners

For video work, look for ${code("--video-models")} in ${code("npx nanoodle --help")} or ${code("nanoodle-py inspect --help")}. Older versions can cut a soundtrack short or save just the first still. If the flag is missing, use Git to install the current source for your language.

- For JavaScript, run ${code("npm install github:nanoodlecom/nanoodle-js")} in your project folder.
- For Python, activate your project’s virtual environment and run ${code("python -m pip install --force-reinstall git+https://github.com/nanoodlecom/nanoodle-py.git")}. This replaces Nanoodle and its dependencies in that environment.

Check the help again. The version number can stay the same even when you get the new commands.

[Command guide](https://nanoodle.com/guide/run-headless) · [MCP](https://github.com/nanoodlecom/nanoodle-mcp) · [GitHub Action](https://github.com/nanoodlecom/run-noodle-action)

${table}
`;
}

export function renderRecipe(e) {
  const files = e.inputs.filter(i => i.required);
  const hasVideo = e.graph.nodes.some(node => ["tvideo", "ivideo", "vedit", "lipsync"].includes(node.type));
  const separator = files.length > 1 || (hasVideo && files.length) ? " \\\n  " : " ";
  const flags = files.map(i => separator + "--input " + i.cli + "=@" + filename(i)).join("") +
    (hasVideo ? separator + "--video-models video-models.json" : "");
  const settings = hasVideo ? "Save the [public video settings](https://nano-gpt.com/api/v1/video-models) as " +
    code("video-models.json") + " in the repository root. This lets both commands use the selected model’s settings, including resolution. " +
    "If your CLI lacks " + code("--video-models") + ", [install the current source](README.md#current-runners). " +
    "Check the price in the editor first. The provider can charge more for a higher resolution.\n\n" : "";
  const inputRows = e.inputs.map(i => {
    const how = i.sample ? "[" + filename(i) + "](" + i.sample + ")" : i.required ? "Your " + i.kind + ", e.g. " + code(filename(i)) : i.kind === "choice"
      ? "Pick " + i.options.map(code).join(" or ") : "Sample text included";
    return `| ${cell(i.key)} | ${cell(how)} | ${code(i.cli)} |`;
  }).join("\n");
  const steps = orderedSteps(e.graph);
  const models = steps.filter(n => n.fields?.model && n.type !== "mupload");
  const review = models.length ? "This workflow has " + models.length + " model " + (models.length === 1 ? "step" : "steps") + ". " : "";
  const first = e.practice ? "Choose **Use sample** to fill empty inputs, or add your own files. " : "";
  const run = e.practice
    ? "Choose **Run** and keep the tab visible. These steps run on this device without a model or API key."
    : review + "Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.";
  const cost = e.practice ? "Install FFmpeg with ffprobe. You can run this edit offline without a key." :
    "Generating results sends the relevant inputs to the provider and **spends balance**. Set " + code("NANOGPT_API_KEY") + " in your environment.";
  const practice = e.practice ? "\nUse your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#" + e.practice.story + "). Save each file under its linked name in the repository root for the commands below.\n" : "";
  const path = steps.filter(n => !["join", "text", "upload", "aupload", "vupload", "choice"].includes(n.type))
    .map(n => "| " + cell(n.name || n.id) + " | " + code(n.fields?.model || n.type) + " |").join("\n");
  const details = path ? `<details>
<summary>Steps and models</summary>

Steps are listed after their inputs. Independent branches can run together.${e.practice ? "" : " Any review in the graph is a model’s opinion and can miss mistakes."}

| Step | Model or local operation |
| --- | --- |
${path}

</details>

` : "";
  const example = files.length
    ? "Use the paths to your files after " + code("@") + "."
    : "To change just the first input, put your text in " + code("input.txt") +
      " and add " + code("--input " + e.first.cli + "=@input.txt") + " to one run command.";
  const more = (e.guide ? " · [Saved result](https://nanoodle.com/guide/examples/" + e.slug + ")" : "") +
    (e.note ? " · [Original notes and limitations](../" + e.note + ")" : "");
  return `# ${e.title}

${e.task}

[Open in Nanoodle](https://nanoodle.com/#library=${e.slug}) · [Graph JSON](../${e.graphRel}) · [Portable link](${e.shareUrl})${more}

## Try it in the editor

1. ${first}Start with **${e.first.key}**. ${e.edit}
2. ${run}
3. ${e.check}
${e.caution ? "\n" + e.caution + "\n" : ""}
## Inputs
${practice}
| Node | ${e.practice ? "Saved file" : "Starting value"} | Command-line key |
| --- | --- | --- |
${inputRows}

${details}## Use the terminal

[Install one CLI](README.md${e.practice ? "#current-runners" : ""}) and work from the repository root. Inspect the graph offline without a key using either command.

${block("npx nanoodle inspect " + e.graphRel)}

${block("nanoodle-py inspect " + e.graphRel)}

${settings}${cost} ${example} Run **one** command and look in ${code("./out")} for the results.

${block("npx nanoodle run " + e.graphRel + flags + separator + "--out ./out")}

${block("nanoodle-py run " + e.graphRel + flags + separator + "--out ./out")}

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
`;
}

export function generatedFiles(root = ROOT) {
  const entries = collectRecipes(root);
  const files = { "recipes/README.md": renderIndex(entries) };
  for (const e of entries) files["recipes/" + e.slug + ".md"] = renderRecipe(e);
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
  mkdirSync(join(root, "recipes"), { recursive: true });
  writeFileSync(join(root, "README.md"), renderReadme(entries));
  for (const [rel, body] of Object.entries(files)) writeFileSync(join(root, rel), body);
  return { entries, files };
}

if (process.argv[1] && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  const { entries } = writeRecipes();
  console.log(`Generated README and ${entries.length} recipes with their index`);
}
