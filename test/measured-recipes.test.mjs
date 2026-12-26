import assert from 'node:assert/strict';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { gzipSync } from 'node:zlib';
import { checkLinks } from '../scripts/check-links.mjs';
import { collectRecipes, renderRecipe, writeRecipes } from '../scripts/make-recipes.mjs';

test('measured recipes open the tested version and keep the sample and score links together', () => {
  const entries = collectRecipes().filter(e => e.measured);
  assert(entries.length);
  const root = new URL('../', import.meta.url);
  for (const e of entries) {
    const body = renderRecipe(e);
    assert(body.includes('](' + e.shareUrl + ')') && !body.includes('#library=' + e.slug), e.slug);
    assert(body.includes('](../' + e.measured + ')'), e.slug);
    const samplePage = readFileSync(new URL(e.measured, root), 'utf8');
    for (const [, path] of samplePage.matchAll(/(?:\]\(|src=")([^)"\s]+)/g)) {
      if (/^(?:https:|#)/.test(path)) continue;
      assert(existsSync(new URL(path.split('#')[0], new URL(e.measured, root))), e.slug + ' missing ' + path);
    }
    const required = e.inputs.filter(i => i.required);
    for (const input of required) {
      if (required.length > 1) {
        assert(body.split("## Inputs")[0].includes("[" + input.key + "](" + (input.hosted || '../' + input.example) + ")"),
          e.slug + " missing sample in the first edit for " + input.key);
      }
      assert(input.example.startsWith('evidence/' + e.slug + '/'), e.slug);
      assert(body.includes('](' + (input.hosted || '../' + input.example) + ')'), e.slug);
      if (input.hosted) assert.match(input.hosted, /^https:\/\/raw\.githubusercontent\.com\/nanoodlecom\/awesome-noodles\/[a-f0-9]{40}\//);
    }
  }
});

test('bundled examples stay inside the recipe and portable index links tolerate only equivalent data', () => {
  const root = mkdtempSync(join(tmpdir(), 'measured-recipe-'));
  const put = (path, value) => writeFileSync(join(root, path), typeof value === 'string' ? value : JSON.stringify(value));
  try {
    mkdirSync(join(root, 'graphs'));
    mkdirSync(join(root, 'evidence/demo'), { recursive: true });
    const graph = {
      v: 1,
      nodes: [{ id: 'a', type: 'upload', name: 'Image', fields: {} },
        { id: 'b', type: 'llm', name: 'Answer', fields: { model: 'test' } }],
      links: [{ from: { node: 'a', port: 'image' }, to: { node: 'b', port: 'image' } }],
    };
    put('graphs/demo.noodle-graph.json', graph);
    put('graphs/demo.NOTE.txt', 'Saved answer');
    put('catalog.json', { Test: { demo: { title: 'Test', task: 'Read.', first: 'a', edit: 'Upload.', check: 'Count.' } } });
    const setSample = a => put('recipe-checks.json', { demo: { source: 'Saved', observation: 'One.', try: 'Count.',
      measured: true, samples: { a } } });
    setSample('test.png');
    assert.throws(() => collectRecipes(root), /Missing measurements/);
    put('evidence/demo/README.md', 'Trial');
    put('evidence/demo/test.png', 'fixture');
    put('evidence/demo/empty.png', '');
    put('evidence/demo/mismatch.mp4', 'fixture');
    put('evidence/test.png', 'outside');
    for (const path of ['../test.png', 'missing.png', 'empty.png', 'mismatch.mp4', 'https://example.com/test.png']) {
      setSample(path);
      assert.throws(() => collectRecipes(root), /Invalid demo sample/);
    }
    setSample('test.png');
    writeRecipes(root);
    const body = readFileSync(join(root, 'README.md'), 'utf8');
    const alternate = data => 'https://nanoodle.com/#g=' + gzipSync(JSON.stringify(data), { level: 1 }).toString('base64url');
    const change = data => put('README.md', body.replace(/https:\/\/nanoodle\.com\/#g=[\w-]+/, alternate(data)));
    change(graph);
    assert.deepEqual(checkLinks(root).problems, []);
    change({ ...graph, links: [] });
    assert(checkLinks(root).problems.some(issue => issue.includes('stale')));
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

test('the subtitle recipe suggests a new cue after all seven sample cues', () => {
  const e = collectRecipes().find(e => e.slug === 'caption-the-clip');
  const cues = e.graph.nodes.find(n => n.id === 'brief').fields.text.split('\n');
  const match = e.edit.match(/“([\d.]+) ([\d.]+) .+?”/);
  assert(match);
  const [, start, end] = match.map(Number);
  assert(cues.length === 7 && start >= Math.max(...cues.map(cue => Number(cue.split(' ')[1]))) && start < end);
});
