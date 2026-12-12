#!/usr/bin/env node
// Author-facing inputs for a noodle-graph.json — the same fields `inspect`
// advertises for text / upload / choice nodes that are not fed by a wire.
// Used to generate the run-headless recipes. Does not invent first-clicks:
// defaults stay whatever the committed graph already stored.

const AUTHOR_INPUTS = {
  text: { field: "text", kind: "text" },
  upload: { field: "image", kind: "image" },
  aupload: { field: "audio", kind: "audio" },
  vupload: { field: "video", kind: "video" },
  choice: { field: "selected", kind: "choice" },
};

function isWired(graph, nodeId, field) {
  return (graph.links || []).some((l) => l.to?.node === nodeId && l.to?.port === field);
}

export function authorInputs(graph) {
  const inputs = [];
  for (const n of graph.nodes || []) {
    const spec = AUTHOR_INPUTS[n.type];
    if (!spec) continue;
    if (isWired(graph, n.id, spec.field)) continue;
    const name = String(n.name || "").trim() || n.id;
    const hasDefault =
      spec.kind === "text"
        ? Boolean(n.fields?.text)
        : spec.kind === "choice"
          ? Boolean(n.fields?.selected)
          : false;
    inputs.push({
      key: name,
      nodeId: n.id,
      field: spec.field,
      kind: spec.kind,
      cli: `${n.id}.${spec.field}`,
      hasDefault,
      required: spec.kind === "image" || spec.kind === "audio" || spec.kind === "video",
      options:
        n.type === "choice"
          ? String(n.fields?.options || "")
              .split("\n")
              .map((s) => s.trim())
              .filter(Boolean)
          : undefined,
    });
  }
  return inputs;
}

export function slugFromGraphPath(relPath) {
  return relPath.replace(/^graphs\//, "").replace(/\.noodle-graph\.json$/, "");
}

// A rating is independent when it ends a branch. The revision must
// also use the original work, so e.g. two parallel views of one object
// don't count. Follow wires, not the names of particular models or nodes.
export function independentRevision({ nodes, links }) {
  const decisions = nodes.filter(n => n.type === "decide" || n.type === "decide-branch");
  if (decisions.length !== 1 || decisions[0].type !== "decide" || decisions[0].fields.mode !== "choose") return;
  const rating = decisions[0].id;
  if (links.some(l => l.from.node === rating)) return;
  function upstream(id) {
    const result = new Set([id]);
    for (const node of result) {
      for (const link of links) if (link.to.node === node) result.add(link.from.node);
    }
    return result;
  }
  const rated = upstream(rating);
  for (const step of nodes) {
    if (rated.has(step.id) || !["edit", "music", "tts", "ivideo"].includes(step.type)) continue;
    const first = step.type === "edit" ? "image" : step.type;
    const inputs = upstream(step.id);
    if (nodes.some(n => n.type === first && inputs.has(n.id) && rated.has(n.id))) return step.type;
  }
}
