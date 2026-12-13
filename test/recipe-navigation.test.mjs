import test from 'node:test';
import { readdirSync, readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import { collectRecipes, orderedSteps, renderRecipe } from '../scripts/make-recipes.mjs';

const entries = collectRecipes();

test('every map identifies its inputs, including ordered joins and clips', () => {
  for (const entry of entries) {
    const { slug, graph } = entry;
    const recipe = renderRecipe(entry);
    const rows = recipe.split('| Step | Action | Receives from |\n')[1]
      .split('\n\n')[0].split('\n').slice(1).map(r => r.slice(2, -2).split(' | '));
    const nodes = graph.nodes.filter(n => n.type !== 'comment');
    assert.equal(rows.length, nodes.length, slug);
    const numbers = new Map();
    for (const [i, [title, action]] of rows.entries()) {
      const n = nodes.find(n => title === (i + 1) + '. ' + n.name);
      assert(n && action && action !== 'undefined', slug + ' ' + title);
      numbers.set(n.id, i + 1);
    }
    assert.equal(numbers.size, nodes.length, slug);
    for (const [i, input] of [entry.first, ...entry.also].entries()) {
      assert.equal(numbers.get(input.nodeId), i + 1, slug + ' first edits');
    }
    for (const n of nodes) {
      const i = numbers.get(n.id), text = rows[i - 1][2];
      const sources = graph.links.filter(l => l.to.node === n.id);
      const actual = text === '—' ? [] : text.split('<br>');
      const name = link => nodes.find(node => node.id === link?.from.node)?.name;
      assert.deepEqual(new Set(actual), new Set(sources.map(name)), slug + ' ' + n.id);
      assert(sources.every(l => numbers.get(l.from.node) < i), slug + ' forward reference');
      if (n.type === 'join' || n.type === 'combine') {
        const ports = n.type === 'join' ? ['a', 'b'] : sources.map((_, j) => 'vid' + (j + 1));
        const byPort = ports.map(port => name(sources.find(l => l.to.port === port)));
        assert.deepEqual(actual, byPort, slug + ' input order');
      }
    }
    for (const input of entry.inputs.filter(i => i.kind === 'text')) {
      const line = recipe.split('\n').find(row => row.endsWith(' | `' + input.cli + '` |'));
      const shown = line.split(' | ')[1].replaceAll('\\|', '|').replace(/&#(\d+);/g, (_, c) => String.fromCodePoint(+c));
      const saved = nodes.find(n => n.id === input.nodeId).fields.text.trim().replace(/\s+/g, ' ');
      const preview = shown.endsWith('…') ? shown.slice(0, -1) : shown;
      assert(preview && saved.startsWith(preview), slug + ' input preview ' + input.nodeId);
      if (shown !== saved) assert(shown.endsWith('…') && recipe.includes('**Read text**'), slug);
    }
    assert(recipe.includes('**Outline**') && recipe.includes('**Receives from**'), slug);
    assert.doesNotMatch(recipe, /step menu|\*\*(?:Connections|Overview|Next|Previous|Start with [^*]+)\*\*/, slug);
    assert.equal(entry.first.key, nodes.find(n => n.id === entry.first.nodeId).name, slug + ' input name');
  }
});

test('recipe numbers follow dependencies when a branch arrives out of file order', () => {
  const nodes = ['last', 'left', 'right', 'a', 'b'].map(id => ({ id, type: 'text' }));
  const links = [['a', 'right'], ['a', 'left'], ['right', 'last'], ['left', 'last']]
    .map(([from, to]) => ({ from: { node: from, port: 'text' }, to: { node: to, port: 'a' } }));
  assert.deepEqual(orderedSteps({ nodes, links }, 'b').map(n => n.id), ['b', 'a', 'right', 'left', 'last']);
  assert.throws(() => orderedSteps({ nodes, links }, 'left'), /independent input/);
});

test('sample previews keep Markdown and HTML in one cell and abbreviate long text', () => {
  const entry = structuredClone(entries.find(e => e.slug === 'humanize-comment'));
  const original = '<b>bold</b>\n[a](b) | ' + 'two words '.repeat(30);
  const draft = entry.graph.nodes.find(n => n.id === 'draft');
  draft.fields.text = original;
  const line = renderRecipe(entry).split('\n').find(row => row.startsWith('| Draft |'));
  assert(line.includes('&#60;b&#62;bold&#60;/b&#62; &#91;a&#93;(b) \\| two words'));
  assert(line.includes('… | `draft.text`'));
  assert.equal(draft.fields.text, original);
});

test('the reply comparison keeps the caller’s speaker and labels the five drafts', () => {
  const entry = entries.find(e => e.slug === 'humanize-comment');
  const byId = id => entry.graph.nodes.find(n => n.id === id);
  for (const [i, letter] of [...'ABCDE'].entries()) {
    const writer = byId('w-' + letter.toLowerCase());
    assert.match(writer.fields.system, /original speaker/);
    assert.doesNotMatch(writer.fields.system, /Nano Maxi|Subnano|bookshop|bike rack/i);
    assert.equal(byId('k' + (i + 2)).fields.sep.trim(), '[' + letter + ']');
  }
  const judge = byId('judge').fields.system;
  assert.doesNotMatch(judge, /Nano Maxi|Subnano|bookshop|bike rack/i);
  for (const key of ['winner', 'text', 'why', 'ranked']) assert(judge.includes('"' + key + '"'), key);
  assert.match(renderRecipe(entry), /covered bike rack by the side door on Saturday/);
});

test('each offline test appears in one recipe and loads that recipe’s graph', () => {
  const root = new URL('../', import.meta.url);
  const simulations = new Set(readdirSync(new URL('test/', root))
    .filter(name => /^validate_.*\.py$/.test(name)).map(name => 'test/' + name));
  assert.ok(simulations.size);
  assert.deepEqual(readdirSync(root).filter(name => /^validate_.*\.py$/.test(name)), [],
    'put workflow simulations under test/ so CI runs them');
  for (const e of entries) {
    const recipe = renderRecipe(e);
    assert.equal(recipe.includes('Test the steps without a model'), Boolean(e.simulation), e.slug);
    if (!e.simulation) continue;
    assert.ok(simulations.delete(e.simulation), e.simulation);
    const script = readFileSync(new URL(e.simulation, root), 'utf8');
    assert.ok(script.includes('graph_path("' + e.slug + '")'), e.slug);
    assert.ok(recipe.includes('](../' + e.simulation + ')') &&
      recipe.includes('python3 ' + e.simulation + '\n') &&
      recipe.includes('../CONTRIBUTING.md#offline-checks'), e.slug);
  }
  assert.deepEqual([...simulations], []);
});

test('the command check uses the runner versions in the terminal guide', () => {
  const guide = readFileSync(new URL('../recipes/README.md', import.meta.url), 'utf8');
  const ci = readFileSync(new URL('../.github/workflows/test.yml', import.meta.url), 'utf8');
  const pins = [...guide.matchAll(/github\.com\/nanoodlecom\/(nanoodle-js|nanoodle-py)\/archive\/([0-9a-f]{40})\.tar\.gz/g)];
  assert.deepEqual(pins.map(([, repo]) => repo).sort(), ['nanoodle-js', 'nanoodle-py']);
  for (const [, repo, ref] of pins) {
    const steps = ci.split(/^\s*-\s+uses:/m);
    assert(steps.some(step => step.includes('repository: nanoodlecom/' + repo) && step.includes('ref: ' + ref)),
      'Update the ' + repo + ' checkout in test.yml to ' + ref);
  }
});
