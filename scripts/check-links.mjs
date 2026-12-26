#!/usr/bin/env node
// Check the compact index and each recipe's complete, portable graph link.
// Comparing decoded data allows different gzip encoders across Node versions.
import { readFileSync, realpathSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { gunzipSync } from "node:zlib";
import { isDeepStrictEqual } from "node:util";
import { collectRecipes, renderReadme } from "./make-recipes.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");

export function checkLinks(root = ROOT) {
  const problems = [];
  const readme = readFileSync(join(root, "README.md"), "utf8");
  const recipes = collectRecipes(root);
  // A measured sample can be reviewed before its graph is in the live
  // library. Check the graph itself even if the gzip encoder differs.
  const byFile = new Map(recipes.map(e => [e.graphRel, e]));
  const normalized = readme.split("\n").map(line => {
    const entry = byFile.get(line.match(/\[JSON\]\((graphs\/[^)]+)\)/)?.[1]);
    if (!entry?.measured) return line;
    return line.replace(/https:\/\/nanoodle\.com\/#g=([A-Za-z0-9_-]+)/, (url, payload) => {
      try {
        const graph = JSON.parse(gunzipSync(Buffer.from(payload, "base64url")));
        return isDeepStrictEqual(graph, entry.graph) ? entry.shareUrl : url;
      } catch { return url; }
    });
  }).join("\n");
  if (normalized !== renderReadme(recipes)) problems.push("README.md is stale. Run npm run recipes.");
  // Leave room for growth while keeping the rendered index well below GitHub's limit.
  if (Buffer.byteLength(readme) > 250_000) problems.push("Split the index before adding more entries.");
  const rows = normalized.split("\n").filter(line => /\(https:\/\/nanoodle\.com\/#(?:library|g)=/.test(line));
  if (!rows.length || rows.length !== recipes.length) problems.push("Expected one editor link per graph.");
  for (const { slug, graph, graphRel, measured, shareUrl } of recipes) {
    const recipe = "recipes/" + slug + ".md";
    const link = measured ? shareUrl : "https://nanoodle.com/#library=" + slug;
    const row = rows.find(line => line.includes("(" + link + ")"));
    if (!row?.includes("(" + graphRel + ")") || !row.includes("(" + recipe + ")"))
      problems.push("README.md must link to the editor, JSON and recipe for " + slug);
    try {
      if (graph.v !== 1 || !graph.nodes?.length || !Array.isArray(graph.links))
        throw new Error("expected a v1 graph with nodes and links");
      const md = readFileSync(join(root, recipe), "utf8");
      const links = [...md.matchAll(/\(https:\/\/nanoodle\.com\/#g=([A-Za-z0-9_-]+)\)/g)];
      if (!links.length) throw new Error("missing portable link");
      for (const [, payload] of links) {
        const decoded = JSON.parse(gunzipSync(Buffer.from(payload, "base64url")).toString("utf8"));
        if (!isDeepStrictEqual(decoded, graph)) throw new Error("portable link differs from " + graphRel);
      }
    } catch (err) {
      problems.push(recipe + ": " + err.message);
    }
  }
  return { entries: rows.length, problems };
}

if (process.argv[1] && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  const { entries, problems } = checkLinks();
  for (const p of problems) console.error(p);
  if (!problems.length) console.log(`Checked ${entries} entries and their portable graph links`);
  process.exitCode = problems.length ? 1 : 0;
}
