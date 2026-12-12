import test from 'node:test';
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
    assert.equal(numbers.get(entry.first.nodeId), 1, slug);
    for (const n of nodes) {
      const i = numbers.get(n.id), text = rows[i - 1][2];
      const sources = graph.links.filter(l => l.to.node === n.id);
      const actual = text === '—' ? [] : text.split(', ').map(Number);
      assert.deepEqual(new Set(actual), new Set(sources.map(l => numbers.get(l.from.node))), slug + ' ' + n.id);
      assert(actual.every(s => s < i), slug + ' forward reference');
      if (n.type === 'join' || n.type === 'combine') {
        const ports = n.type === 'join' ? ['a', 'b'] : sources.map((_, j) => 'vid' + (j + 1));
        const byPort = ports.map(port => numbers.get(sources.find(l => l.to.port === port)?.from.node));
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
    assert.equal(recipe.includes('**Connections**'), nodes.length > 2, slug);
  }
});

test('numbering follows the editor when a branch arrives out of file order', () => {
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
