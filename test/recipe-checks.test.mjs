import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { collectRecipes, renderRecipe, workedCheck } from '../scripts/make-recipes.mjs';

const checks = JSON.parse(readFileSync(new URL('../recipe-checks.json', import.meta.url)));
const rows = collectRecipes();

test('each worked check points to the supporting passage in its own note', () => {
  assert.deepEqual(Object.keys(checks).sort(), rows.filter(e => e.note).map(e => e.slug).sort());
  const observations = new Set(), exercises = new Set();
  for (const entry of rows) {
    const { slug, note, practice } = entry;
    const page = renderRecipe(entry);
    if (practice) {
      assert(page.includes(practice.result) && page.includes('## Try one change'), slug);
      continue;
    }
    const record = checks[slug];
    assert(record && note, slug);
    const text = readFileSync(new URL('../' + note, import.meta.url), 'utf8');
    const lines = text.split(/\r?\n/);
    const intro = page.split('## Inputs')[0];
    const section = intro.split('## Check the result\n')[1];
    assert(section?.includes(record.observation) && section.includes(record.try), slug);
    const source = section.match(/\[Run notes\]\(\.\.\/(graphs\/[a-z0-9-]+\.NOTE\.txt)#L(\d+)\)/);
    assert.equal(source?.[1], note, slug);
    assert(lines[Number(source[2])-1]?.includes(record.source), slug + ' wrong source line');
    assert(!observations.has(record.observation) && !exercises.has(record.try), slug + ' copied exercise');
    observations.add(record.observation);
    exercises.add(record.try);
    assert.notEqual(record.try, entry.check, slug + ' repeats the basic check');
  }
});

test('a moved passage keeps its line link and ambiguous or missing evidence fails', () => {
  const record = { source: 'missed a disc', observation: 'One reading missed a disc.', try: 'Count all the discs yourself.' };
  const check = (text, row = record) => workedCheck('test', text, row);
  assert.equal(check('Header\nIt missed a disc.').line, 2);
  assert.equal(check('New heading\n\nHeader\nIt missed a disc.').line, 4);
  assert.throws(() => check('It was fine.'), /source/);
  assert.throws(() => check('It missed a disc and again missed a disc.'), /unique source/);
  assert.throws(() => check(record.source, { ...record, try: '<em>Try it</em>' }), /plain-text/);
  assert.throws(() => check(record.source, { ...record, observation: 'a'.repeat(271) }), /brief/);
  assert.throws(() => check('missed a disc\nmissed a disc'), /source/);
  for (const field of ['source', 'observation', 'try']) {
    assert.throws(() => check(record.source, { ...record, [field]: '' }), /test/);
  }
  assert.throws(() => check(record.source, { ...record, try: 'Read it\n## Inputs' }), /test/);
});

test('the terminal edit includes every prompt in full and uses matching files only for matching prompts', () => {
  for (const entry of rows) {
    const { slug, graph, first, also } = entry;
    const text = renderRecipe(entry).split('## Use the terminal')[1];
    const prompts = [first, ...also].filter(i => i.kind === 'text');
    const copies = [...text.matchAll(/→ `(input\d*\.txt)`\n\n(~{3,})text\n([\s\S]*?)\n\2\n/g)];
    const flags = text.match(/`--input ([^`\n]+)`/)?.[1]?.split(' --input ') ?? [];
    assert.equal(flags.length, prompts.length, slug + ' missing override');
    const files = new Map(copies.map(([, name,, value]) => [name, value]));
    assert.equal(files.size, copies.length, slug + ' duplicate prompt filename');
    const used = new Set();
    for (const [i, prompt] of prompts.entries()) {
      const [key, file] = flags[i].split('=@');
      const node = graph.nodes.find(n => n.id === prompt.nodeId);
      assert.equal(key, node.id + '.text', slug);
      assert.equal(files.get(file), node.fields.text, slug + ' truncated or stale ' + key);
      used.add(file);
    }
    assert.equal(used.size, files.size, slug + ' unused text file');
    if (entry.first.required && prompts.length) assert(text.includes('Keep the file inputs.'), slug);
    if (first.nodeId === 'ask' && graph.nodes.some(n => n.id === 'ask2')) {
      assert.deepEqual(flags, ['ask.text=@input.txt', 'ask2.text=@input.txt'], slug + ' different reading prompts');
      assert.equal(files.size, 1, slug);
    }
  }
  for (const [slug, ids] of Object.entries({
    'storyboard-relay': ['first-brief', 'next-beat', 'rules'],
    'one-photo-whole-campaign': ['src', 'step1', 'step2', 'step3'],
    'edit-with-references': ['main', 'refjacket', 'refshades', 'refdog', 'instruction'],
    'rewrite-check': ['ask', 'ask2'],
  })) {
    const e = rows.find(r => r.slug === slug);
    assert.deepEqual([e.first, ...e.also].map(i => i.nodeId), ids, slug);
  }
});

test('the new report limits cover both readings and warn readers about longer replies', () => {
  for (const slug of ['float-check', 'pulley-check', 'repose-check', 'superposition-check', 'words-only-repaint']) {
    const entry = rows.find(e => e.slug === slug);
    const comparison = slug === 'words-only-repaint';
    const limit = comparison ? 1200 : 2400;
    for (const id of comparison ? ['checker'] : ['surveyor', 'surveyor2']) {
      const node = entry.graph.nodes.find(n => n.id === id);
      assert.equal(Number(node.fields.maxTokens), limit, slug + ' ' + id);
    }
    assert(entry.caution.includes(limit.toLocaleString('en-US')) && entry.caution.includes('can cost more'), slug);
    assert(renderRecipe(entry).split('## Inputs')[0].includes(entry.caution), slug + ' warning missing');
  }
});

test('reader prompts contain line breaks and keep the two observations independent', () => {
  for (const { slug, graph } of rows) {
    for (const node of graph.nodes) {
      for (const field of ['system', 'q', 'text']) {
        const value = node.fields[field];
        if (typeof value === 'string') assert(!value.includes('\\n'), slug + ' ' + node.id + ' escaped newline');
      }
    }
    const readers = graph.nodes.filter(n => n.type === 'text' && ['ask', 'ask2'].includes(n.id));
    if (readers.length === 2) {
      const [first, second] = readers.map(n => graph.links.filter(l => l.from.node === n.id).map(l => l.to.node));
      assert(first.length && second.length, slug + ' missing reader connection');
      assert(first.every(id => !second.includes(id)), slug + ' two readings must go to distinct steps');
    }
  }
});


test('the paper-fold walkthrough starts on the two reading prompts and explains the false credit', () => {
  const guide = readFileSync(new URL('../docs/check-a-revision.md', import.meta.url), 'utf8');
  const { title, graph, first, also } = rows.find(e => e.slug === 'fold-check');
  const [second] = also;
  assert(guide.includes(`[${title}](https://nanoodle.com/#library=fold-check)`));
  assert(guide.includes(`In **Outline**, expand **${first.key}** and **${second.key}**`));
  assert(guide.includes('**Receives from**') && guide.includes('**Read text**'));
  const name = id => graph.nodes.find(n => n.id === id).name;
  for (const id of ['audit', 'editor', 'j2', 'fix', 'checker2']) assert(guide.includes('**' + name(id) + '**'), id);
  const outgoing = id => graph.links.filter(link => link.from.node === id).map(link => link.to.node);
  assert.deepEqual(outgoing(first.nodeId), ['surveyor']);
  assert.deepEqual(outgoing(second.nodeId), ['surveyor2']);
  assert.deepEqual(outgoing('audit'), []);
  assert.deepEqual(outgoing('j2').sort(), ['audit', 'editor']);
  const { observation, source } = checks['fold-check'];
  assert.match(source, /correct score was 0 of 4/);
  for (const text of [guide, observation]) {
    assert.match(text, /two blank squares/i);
    assert.match(text, /zero/);
  }
});
