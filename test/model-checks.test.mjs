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
  assert.equal(names.length, 16);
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
