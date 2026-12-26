import test from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { collectRecipes, orderedSteps } from "../scripts/make-recipes.mjs";
import { diagram, routing, soundtrack } from "../scripts/wiring.mjs";

const file = path => readFileSync(new URL("../" + path, import.meta.url), "utf8");
const entries = collectRecipes();
const stepsFor = e => orderedSteps(e.graph, e.first.nodeId, e.also.map(i => i.nodeId));
const brand = "brand/nanoodle-v1.2.0/";

test("the drawing sources are byte-identical to the 1.2.0 release", () => {
  const expected = {
    "connector.svg": "215b93eeb48cdb821838518b04a5fc696bbe41c0d690e690d5a26dbfdbc5bcf5",
    "tokens.json": "9f86d381a6425cfac7b39cc83688d5adad08f1c89b891229f61e78652738d602",
    "icons.json": "24dba841034357e127082ee72104852dd7a6f1d039dd3944597262fa6b1ac357",
  };
  for (const [name, hash] of Object.entries(expected))
    assert.equal(createHash("sha256").update(file(brand + name)).digest("hex"), hash, name);
});

test("the front page connects the real inputs of the local soundtrack recipe", () => {
  const e = entries.find(e => e.slug === "loop-a-soundtrack");
  assert(e.practice);
  const steps = stepsFor(e);
  const hero = soundtrack();
  assert(hero.includes(">" + e.title + "</title>"));
  assert.deepEqual(steps.map(n => n.type), ["vupload", "aupload", "soundtrack"]);
  assert.deepEqual([...hero.matchAll(/<text [^>]+>([^<]+)<\/text>/g)].map(m => m[1]), steps.map(n => n.name));
  const wires = e.graph.links.map(l => [l.from.node, l.from.port, l.to.node, l.to.port]);
  assert.deepEqual(wires, [[steps[0].id, "video", steps[2].id, "video"], [steps[1].id, "audio", steps[2].id, "audio"]]);
  assert(file("README.md").includes("](brand/soundtrack.svg)](recipes/loop-a-soundtrack.md)"));
});

test("every recipe has the exact source numbers, output kinds and non-overlapping lanes", () => {
  const { color } = JSON.parse(file(brand + "tokens.json"));
  const { nodes } = JSON.parse(file(brand + "icons.json"));
  nodes.composite = { path: "M4 3H15V8M11 16H4V3M11 9H21V21H11ZM11 18L14.5 14.5L18 18M18 12H18.1" };
  for (const e of entries) {
    const steps = stepsFor(e);
    const index = id => steps.findIndex(n => n.id === id);
    const { rows, wires } = routing(steps, e.graph.links);
    const art = file("recipes/maps/" + e.slug + ".svg");
    const recipe = file("recipes/" + e.slug + ".md");
    assert(recipe.includes("<summary>Wiring diagram</summary>"), e.slug);
    assert(recipe.includes("](maps/" + e.slug + ".svg)"), e.slug);
    assert.match(art, /role="img" aria-labelledby="title desc"/);
    assert.doesNotMatch(art, /<script|<image|<foreignObject|\son\w+=|href=|\bundefined\b/i);
    const expected = new Set(e.graph.links.map(({ from, to }) => {
      const kind = from.port === "model" ? "model3d" : (from.port === "sheet" || /^frame\d+$/.test(from.port)) ? "image" : from.port;
      return [index(from.node), index(to.node), kind].join("/");
    }));
    const drawn = wires.flatMap(w => w.targets.map(to => [w.source, to, w.kind].join("/")));
    assert.deepEqual(drawn.sort(), [...expected].sort(), e.slug);
    const ends = new Map();
    for (const w of wires) {
      assert((ends.get(w.lane) ?? -1) <= w.source, e.slug + " shared lane");
      ends.set(w.lane, w.targets.at(-1));
      assert(art.includes('stroke="' + color[w.kind + "-port"] + '"'), e.slug);
    }
    const cards = art.split("<g><rect ").slice(1);
    assert.equal(cards.length, steps.length, e.slug);
    for (const [i, card] of cards.entries()) {
      const {type, id} = steps[i];
      assert(card.includes('d="' + nodes[type].path + '"'), e.slug);
      const printed = [...card.matchAll(/<text [^>]+>([^<]+)<\/text>/g)].map(m => m[1]);
      assert.equal(printed[0], String(i + 1), e.slug);
      const input = e.graph.links.filter(l => l.to.node === id);
      const ordered = ["combine", "composite", "join"].includes(type);
      if (ordered) input.sort((a, b) => a.to.port.localeCompare(b.to.port, "en", { numeric: true }));
      const ids = input.map(l => index(l.from.node));
      const source = ordered ? ids : [...new Set(ids)];
      assert.deepEqual(rows[i].from, source, e.slug);
      const label = source.length ? "From " + source.map(n => n + 1).join(", ") : "Input";
      assert(printed.slice(0, -1).join(" ").endsWith(" " + label), e.slug + " " + label);
      assert.match(printed.at(-1), /^→ (Text|Image|Video|Audio|3D)$/);
    }
  }
});

test("the diagram respects join order and carries names as plain text only", () => {
  const steps = ["a", "b", "out"].map(id => ({
    id, name: id + " <b> &", type: id === "out" ? "join" : "text",
    fields: { text: "never export a prompt or an input" },
  }));
  const links = ["a", "b"].map((node, i) => ({
    from: {node, port: "text"}, to: {node: "out", port: i ? "a" : "b"},
  }));
  const art = diagram("A & B <script>", steps, links);
  assert.match(art, /From 2, 1/);
  assert.match(art, /A &amp; B &lt;script&gt;/);
  assert.doesNotMatch(art, /<script>|<b>|never export/);
  assert.throws(() => diagram("Wrong order", [...steps].reverse(), links), /above/);
  links[0].from.port = "unknown";
  assert.throws(() => diagram("Unknown", steps, links), /wire type/);
});
