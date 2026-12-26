// Draw the named steps and their dependencies. Keep prompts, media, model
// settings and editor coordinates out of the generated artwork.
import { readFileSync } from "node:fs";

const kit = file => readFileSync(new URL("../brand/nanoodle-v1.2.0/" + file, import.meta.url), "utf8");
const { color } = JSON.parse(kit("tokens.json"));
const { nodes } = JSON.parse(kit("icons.json"));
// The editor added composite after brand kit v1.2.0. Match its step-drawing-composite.
nodes.composite = { kind: "image", path: "M4 3H15V8M11 16H4V3M11 9H21V21H11ZM11 18L14.5 14.5L18 18M18 12H18.1" };
const connector = kit("connector.svg").replace(/^<svg[^>]*>|<\/svg>\s*$/g, "");
const labels = { text: "Text", image: "Image", video: "Video", audio: "Audio", model3d: "3D" };
const ink = kind => color[kind + "-port"];
const escape = str => str.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");

function portKind(port) {
  if (port === "model") return "model3d";
  if (port === "sheet" || /^frame\d+$/.test(port)) return "image";
  if (!Object.hasOwn(labels, port)) throw new Error("Unknown wire type: " + port);
  return port;
}

// Joins, combined videos and composite pictures respect port order, even if a later step supplies the
// first part. The text table and numbered diagram share this ordering.
export function sourceIds(n, links) {
  const incoming = links.filter(l => l.to.node === n.id);
  if (n.type === "join") {
    if (!["a", "b"].every(port => incoming.some(l => l.to.port === port)))
      throw new Error("Join needs both texts: " + n.id);
    incoming.sort((x, y) => x.to.port.localeCompare(y.to.port, "en"));
  }
  if (["combine", "composite"].includes(n.type)) incoming.sort((x, y) =>
    x.to.port.localeCompare(y.to.port, "en", { numeric: true }));
  const sources = incoming.map(l => l.from.node);
  return ["join", "combine", "composite"].includes(n.type) ? sources : [...new Set(sources)];
}

// A source keeps its lane through its last consumer. Multiple frame ports
// between the same two steps form one dependency, as in the text table.
export function routing(steps, links) {
  const byId = new Map(steps.map((n, i) => [n.id, i]));
  const rows = steps.map(({ name, type }, i) => {
    if (!Object.hasOwn(nodes, type) || type === "comment") throw new Error("Missing step icon: " + type);
    return { i, name, type, inputs: [], outputs: [] };
  });
  const wires = [];
  for (const { from, to } of links) {
    const a = byId.get(from.node), b = byId.get(to.node);
    if (!(a < b)) throw new Error("Expected a source above each destination");
    const kind = portKind(from.port);
    let wire = rows[a].outputs.find(w => w.kind === kind);
    if (!wire) {
      wire = { source: a, kind, targets: [] };
      wires.push(wire);
      rows[a].outputs.push(wire);
    }
    if (!wire.targets.includes(b)) {
      wire.targets.push(b);
      rows[b].inputs.push(wire);
    }
  }
  for (const wire of wires) wire.targets.sort((a, b) => a - b);
  wires.sort((a, b) => a.source - b.source || b.targets.at(-1) - a.targets.at(-1));
  const ends = [];
  for (const wire of wires) {
    let lane = ends.findIndex(end => end <= wire.source);
    if (lane < 0) lane = ends.length;
    wire.lane = lane;
    ends[lane] = wire.targets.at(-1);
  }
  for (const row of rows) {
    row.from = sourceIds(steps[row.i], links).map(id => byId.get(id));
    row.inputs.sort((a, b) => row.from.indexOf(a.source) - row.from.indexOf(b.source));
    row.outputs.sort((a, b) => a.lane - b.lane);
  }
  return { rows, wires, lanes: ends.length };
}

// Leave room for SVG font substitution in GitHub, local file viewers and
// image proxies. Keep whole words when possible, including long step names.
function lines(label, space, size) {
  const out = [];
  const measure = value => [...value].reduce((total, c) =>
    total + (/[ ilI1.,'’]/.test(c) ? 0.34 : /[mwWM—]/.test(c) ? 0.97 : /[a-z0-9]/.test(c) ? 0.62 : 0.81), 0) * size;
  let line = "";
  for (const word of label.trim().split(/\s+/)) {
    const together = line ? line + " " + word : word;
    if (measure(together) <= space) { line = together; continue; }
    if (line) out.push(line);
    line = "";
    for (const c of word) {
      if (measure(line + c) > space) { out.push(line); line = ""; }
      line += c;
    }
  }
  if (line) out.push(line);
  return out;
}

function icon(path, x, y, kind) {
  return `<path transform="translate(${x} ${y})" d="${path}" fill="none" stroke="${ink(kind)}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`;
}

function text(str, x, y, size, fill = color.ink, align = "start") {
  return `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${align}">${escape(str)}</text>`;
}

export function diagram(title, steps, links) {
  const { rows, wires, lanes } = routing(steps, links);
  const cardX = lanes ? 31 + lanes * 14 : 16, labelX = cardX + 79;
  const width = Math.max(428, labelX + 202);
  const out = [], names = lines(title, width - 84, 21);
  const headerH = 40 + names.length * 25;
  out.push(`<g transform="translate(16 ${headerH / 2 - 16})">${connector}</g>`);
  names.forEach((s, i) => out.push(text(s, 60, 40 + 25 * i, 21)));
  let y = headerH;
  // Number and name match the text table. Source numbers also explain
  // a connection without relying on its hue or on tracing a long curve.
  for (const row of rows) {
    const node = nodes[row.type];
    const kind = row.outputs[0]?.kind ?? node.kind;
    const title = lines(row.name, width - labelX - 26, 18);
    const from = row.from.map(i => i + 1);
    const sockets = row.inputs.length + row.outputs.length;
    const desc = from.length ? "From " + from.join(", ") : "Input";
    const info = lines(desc, width - labelX - 104, 16);
    const h = Math.max(42 + 22 * title.length + 19 * (info.length - 1), 26 + 16 * (sockets - 1));
    const mid = y + h / 2;
    row.socket = wire => mid + 16 * ([...row.inputs, ...row.outputs].indexOf(wire) - (sockets - 1) / 2);
    const top = mid - 11 * title.length - 9.5 * (info.length - 1) + 6;
    const bottom = top + 22 * title.length;
    out.push(`<g><rect x="${cardX}" y="${y}" width="${width - cardX - 14}" height="${h}" rx="12" fill="${color.raised}" stroke="${color.line}"/>`,
      text(String(row.i + 1), cardX + 25, mid + 6, 17, color.muted, "middle"),
      icon(node.path, cardX + 43, mid - 12, kind),
      ...title.map((s, i) => text(s, labelX, top + 22 * i, 18)),
      '<g font-weight="400">', ...info.map((s, i) => text(s, labelX, bottom + 19 * i, 16, color.muted)),
      text("→ " + labels[kind], width - 30, bottom, 16, ink(kind), "end"), "</g></g>");
    y += h + 10;
  }
  // Paint the outermost lane first. A small dark border separates the wires
  // at crossings. Each ring sits on its card, never in the middle of a line.
  for (const wire of wires.sort((a, b) => a.lane - b.lane)) {
    const x = 19 + wire.lane * 14;
    const start = rows[wire.source].socket(wire);
    const targets = wire.targets.map(i => rows[i].socket(wire));
    const end = targets.at(-1), stroke = ink(wire.kind);
    const d = `M${cardX} ${start}H${x + 10}Q${x} ${start} ${x} ${start + 10}V${end - 10}` +
      targets.map(t => `M${x} ${t - 10}Q${x} ${t} ${x + 10} ${t}H${cardX}`).join("");
    out.push(`<g fill="none" stroke="${stroke}" stroke-width="2.6">`,
      `<path d="${d}" stroke="${color.canvas}" stroke-width="7"/><path d="${d}"/>`,
      ...[start, ...targets].map(t => `<circle cx="${cardX}" cy="${t}" r="4.6" fill="${color.raised}"/>`), "</g>");
  }
  const h = y + 10;
  const summary = rows.map(row => {
    const inputs = row.inputs.map(w => (w.source + 1) + " (" + labels[w.kind] + ")");
    return (row.i + 1) + ". " + row.name + (inputs.length ? " receives from " + inputs.join(", ") : "") + ".";
  });
  return [
    `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${h}" viewBox="0 0 ${width} ${h}" role="img" aria-labelledby="title desc">`,
    `<title id="title">${escape(title)}</title>`,
    `<desc id="desc">${escape(summary.join(" "))}</desc>`,
    `<rect width="${width}" height="${h}" fill="${color.canvas}" rx="16"/>`,
    `<g font-family="Manrope, Arial, sans-serif" font-weight="600">`,
    ...out, "</g>", "</svg>", "",
  ].join("\n");
}

// The front page illustrates the local soundtrack recipe. The same three
// labels, SVG paths and socket colors work on GitHub without external files.
export function soundtrack() {
  const art = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="564" height="172" viewBox="0 0 564 172" role="img" aria-labelledby="title desc">',
    '<title id="title">Repeat a sound under a video</title>',
    '<desc id="desc">The cyan video wire and green audio wire meet at Video with sound.</desc>',
    `<defs><pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="1" fill="${color.line}"/></pattern></defs>`,
    `<rect width="564" height="172" rx="16" fill="${color.canvas}"/>`,
    '<rect width="564" height="172" rx="16" fill="url(#dots)"/>',
    '<g font-family="Manrope, Arial, sans-serif" font-weight="600">',
  ];
  for (const [x, y, w, h, name, type] of [
    [20, 20, 166, 54, "Video", "vupload"],
    [20, 98, 166, 54, "New sound", "aupload"],
    [313, 45, 231, 82, "Video with sound", "soundtrack"],
  ]) {
    const {path, kind} = nodes[type];
    art.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${color.raised}" stroke="${color.line}"/>`,
      icon(path, x + 16, y + h / 2 - 12, kind),
      text(name, x + 51, y + h / 2 + 7, 19));
  }
  for (const [kind, start, end] of [["video", 47, 70], ["audio", 125, 102]]) {
    art.push(`<g stroke="${ink(kind)}" stroke-width="3" fill="${color.raised}">`,
      `<path d="M186 ${start}C250 ${start} 249 ${end} 313 ${end}" fill="none"/>`,
      `<circle cx="186" cy="${start}" r="6"/><circle cx="313" cy="${end}" r="6"/></g>`);
  }
  return [...art, "</g>", "</svg>", ""].join("\n");
}
