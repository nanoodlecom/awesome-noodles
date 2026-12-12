import test from 'node:test';
import assert from 'node:assert/strict';
import { collectRecipes, orderedSteps, renderRecipe, startNote } from '../scripts/make-recipes.mjs';

const entries = collectRecipes();

test('every guide leads to an editable input, the next step and a result check', () => {
  for (const e of entries) {
    const notes = e.graph.nodes.filter(n => n.type === 'comment' && n.name === 'Start here');
    assert.equal(notes.length, 1, e.slug);
    assert.equal(notes[0].fields.text, startNote(e), e.slug + ' has a stale opening note');
    const steps = orderedSteps(e.graph);
    const ids = steps.map(n => n.id);
    assert.equal(new Set(steps.map(n => n.name)).size, steps.length, e.slug + ' has ambiguous step names');
    for (const n of steps) {
      assert(n.name?.trim() && Number.isFinite(n.x) && Number.isFinite(n.y), e.slug + ' unnamed or unplaced ' + n.id);
      assert(n.name.length <= 60, e.slug + ' step exceeds the editor’s 60-character name limit: ' + n.id);
      assert(e.graph.links.some(l => l.from.node === n.id || l.to.node === n.id), e.slug + ' isolated ' + n.id);
    }
    assert(e.graph.links.some(l => l.from.node === e.first.nodeId), e.slug + ' first edit is unused');
    for (const l of e.graph.links) {
      assert(ids.includes(l.from.node) && ids.indexOf(l.from.node) < ids.indexOf(l.to.node), e.slug + ' bad dependency order');
    }
    const recipe = renderRecipe(e);
    assert(recipe.includes(e.edit) && recipe.includes(e.check), e.slug);
    const video = steps.some(n => ['tvideo', 'ivideo', 'vedit', 'lipsync'].includes(n.type));
    assert.equal(recipe.split('--video-models video-models.json').length - 1, video ? 2 : 0,
      e.slug + ' video settings must reach both CLIs');
    assert.equal(recipe.includes('https://nano-gpt.com/api/v1/video-models'), video);
    assert(!/ +$/m.test(recipe), e.slug + ' trailing whitespace');
    for (const i of e.inputs.filter(i => i.required)) {
      assert.equal(recipe.split('--input ' + i.cli + '=@').length, 3, e.slug + ' missing JS or Python input');
    }
  }
});

test('step lists respect branches and reject missing, duplicate or cyclic nodes', () => {
  const nodes = ['output', 'a', 'b'].map(id => ({ id, type: 'text' }));
  const wire = (from, to) => ({ from: { node: from, port: 'text' }, to: { node: to, port: 'prompt' } });
  const links = [wire('a', 'output'), wire('b', 'output')];
  assert.deepEqual(orderedSteps({nodes, links}).map(n => n.id), ['a', 'b', 'output']);
  assert.throws(() => orderedSteps({nodes: nodes.slice(0, -1), links}), /endpoint/);
  assert.throws(() => orderedSteps({nodes: [...nodes, nodes[0]], links}), /Duplicate/);
  assert.throws(() => orderedSteps({nodes, links: [...links, wire('output', 'a')]}), /Cycle/);
});

test('local edits pair each saved file with the correct input and require no paid setup', () => {
  const edits = entries.filter(e => e.practice);
  assert.equal(edits.length, 5);
  for (const e of edits) {
    const body = renderRecipe(e);
    assert.doesNotMatch(body, /NANOGPT_API_KEY|spends balance/);
    assert.match(body, /offline without a key/);
    assert(e.practice.result?.trim() && e.practice.result !== e.check, e.slug + ' needs a check specific to the saved files');
    assert(body.includes('**With the sample** ' + e.practice.result), e.slug + ' sample check missing');
    assert(body.indexOf('**With the sample**') < body.indexOf('## Inputs'), e.slug + ' sample check buried');
    for (const i of e.inputs) {
      const sample = e.practice.files[i.nodeId];
      assert.ok(body.includes("](" + sample + ")"), e.slug);
      assert.equal(body.split("--input " + i.cli + "=@" + sample.split("/").at(-1)).length, 3);
    }
  }
});
