import test from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { authorInputs } from '../scripts/graph-io.mjs';
import { orderedSteps } from '../scripts/make-recipes.mjs';

const folder = new URL('../experiments/model-checks/', import.meta.url);
const read = name => readFileSync(new URL(name, folder), 'utf8');

test('archived checks retain their graph and notes outside the editor catalog', () => {
  const index = read('README.md');
  const names = readdirSync(folder).filter(f => f.endsWith('.noodle-graph.json'));
  assert.equal(names.length, 66);
  for (const name of names) {
    const slug = name.split('.')[0];
    const notes = slug + '.NOTE.txt';
    const graph = JSON.parse(read(name));
    assert.ok(index.includes('](' + name + ')') && index.includes('](' + notes + ')'), name);
    assert.ok(read(notes).trim() && authorInputs(graph).length && orderedSteps(graph).length, name);
    for (const path of ['graphs/' + name, 'graphs/' + notes, 'recipes/' + slug + '.md', 'recipes/maps/' + slug + '.svg']) {
      assert.equal(existsSync(new URL('../' + path, import.meta.url)), false, path);
    }
  }
});

test('the archive and contributor guides still link to real files after curation', () => {
  const root = new URL('../', import.meta.url);
  for (const file of ['CONTRIBUTING.md', 'CURATION.md', 'brand/README.md', 'docs/check-a-revision.md',
    'experiments/model-checks/README.md', 'evidence/README.md', 'evidence/2026-12-26/cleanup/README.md']) {
    const page = new URL(file, root);
    for (const [, link] of readFileSync(page, 'utf8').matchAll(/\]\(([^()\s]+)\)/g)) {
      const target = new URL(link, page);
      if (target.protocol === 'file:') assert.ok(existsSync(target), file + ' points to ' + link);
    }
  }
});
