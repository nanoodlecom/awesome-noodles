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
      const source = i.hosted || '@' + (i.example ?? '');
      assert.equal(recipe.split('--input ' + i.cli + '=' + source).length, 3, e.slug + ' missing JS or Python input');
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

test('a practice recipe opens the matching preview and gives a repeatable edit in a separate folder', () => {
  const expected = {
    'join-two-shots': {'combine.dedup':'true'},
    'score-three-scenes': {'combine.dedup':'false'},
    'loop-a-soundtrack': {'mix.loop':'false'},
    'inspect-four-frames': {'frames.dir':'end','frames.stride':'60','frames.startSec':'2.5','frames.endSec':'7.5'},
    'save-a-sound-bite': {'short.start':'1.6','short.length':'4.4'},
  };
  for (const entry of entries) {
    const recipe = renderRecipe(entry);
    const url = 'https://nanoodle.com/guide/local-edits#';
    assert.equal(recipe.includes(url), !!entry.practice, entry.slug);
    if (!entry.practice) continue;
    const target = recipe.indexOf(url + entry.slug + ')');
    assert(target > recipe.indexOf('**With the sample**') && target < recipe.indexOf('**With your own files**'), entry.slug);
    const [setup, exercise] = recipe.split('## Try one change\n\n');
    assert.equal(setup.split('--out ./out').length, 3);
    const parts = exercise.match(/Replace `--out \.\/out` in the same command with `(.*?) --out \.\/second`\./);
    assert(parts, entry.slug);
    const flags = expected[entry.slug];
    assert.equal(parts[1], Object.entries(flags).map(([k, v]) => '--set ' + k + '=' + v).join(' '));
    for (const [setting, value] of Object.entries(flags)) {
      const [id, key] = setting.split('.');
      const node = entry.graph.nodes.find(n => n.id === id);
      assert(node && String(node.fields[key] ?? '') !== value, entry.slug + ' should change ' + setting);
    }
    if (entry.slug === 'inspect-four-frames') assert(setup.includes('Look for `frames.stride` in Settings'));
  }
});

test('the price reminder identifies a second request even when the first attempt passes', () => {
  const types = { edit:'an image edit', music:'a second music track', tts:'a second reading', ivideo:'a second video' };
  const seen = new Set();
  for (const e of entries) {
    const recipe = renderRecipe(e);
    assert.equal(recipe.includes('check-a-revision.md'), !!e.revision, e.slug);
    if (e.revision) {
      seen.add(e.revision);
      const note = 'A full run requests ' + types[e.revision] + ' even if the first attempt passes.';
      assert(recipe.includes(note) && recipe.indexOf(note) < recipe.indexOf('**Run**'), e.slug);
    }
  }
  assert.deepEqual(seen, new Set(Object.keys(types)));
});

test('the wiring distinguishes an independent edit from a gated or parallel picture', async () => {
  const { independentRevision } = await import('../scripts/graph-io.mjs');
  const graph = slug => structuredClone(entries.find(e => e.slug === slug).graph);
  const fold = graph('fold-check');
  const rate = fold.nodes.find(n => n.type === 'decide');
  assert.equal(independentRevision(fold), 'edit');
  rate.fields.mode = 'yesno';
  assert.equal(independentRevision(fold), undefined);
  rate.fields.mode = 'choose';
  fold.links.push({ from:{node:rate.id}, to:{node:'editor'} });
  assert.equal(independentRevision(fold), undefined);
  const twoViews = graph('turnaround-check');
  assert.equal(independentRevision(twoViews), undefined);
  twoViews.nodes.find(n => n.id === 'paintf').type = 'edit';
  assert.equal(independentRevision(twoViews), undefined, 'the other view has no input from the rated picture');
});

test('run commands and result tables keep the work that was reviewed', () => {
  // Check the published commands as text. No shell or provider is needed.
  const media = new Set(['image','edit','resize','composite','vframes','ivideo','tvideo','lipsync',
    'combine','soundtrack','extractaudio','trim','music','remix','tts','cleanvoice','model3d']);
  for (const e of entries) {
    const body = renderRecipe(e).split('## Use the terminal')[1];
    const commands = [...body.matchAll(/\x60\x60\x60sh\n((?:npx nanoodle|nanoodle-py) run [^\x60]+)\n\x60\x60\x60/g)]
      .map(m => m[1].replaceAll('\\\n',' ').trim().split(/\s+/));
    assert.equal(commands.length, 2, e.slug);
    const [js, py] = commands;
    assert.deepEqual(js.slice(2), py.slice(1), e.slug);
    assert.equal(js[3], e.graphRel);
    assert.deepEqual(js.slice(-2), ['--out','./out']);
    const flags = js.flatMap((arg, i) => arg === '--save-step' ? [js[i + 1]] : []);
    const selected = new Set(flags);
    assert.equal(selected.size, flags.length, e.slug + ' duplicate selection');
    if (e.practice) {
      assert.equal(flags.length, 0, e.slug + ' keep the practice command simple');
      continue;
    }
    const steps = orderedSteps(e.graph, e.first.nodeId, e.also.map(i => i.nodeId));
    const table = body.split('### Find your results')[1];
    assert(table, e.slug);
    if (flags.length) {
      assert(body.indexOf('lists `--save-step`') >= 0 && body.indexOf('lists `--save-step`') < body.indexOf('npx nanoodle run '));
      assert(body.includes('README.md#current-runners'));
    }
    const rows = table.split('\n').filter(line => /^\| \d+\./.test(line));
    const expected = [];
    let cursor = 0;
    for (const [i, n] of steps.entries()) {
      const final = !e.graph.links.some(l => l.from.node === n.id);
      const label = e.slug + ' ' + n.id;
      const needsFile = media.has(n.type) || n.type === 'transcribe' ||
        ((e.measured || e.slug === 'humanize-comment') && n.type === 'llm') || (e.revision && ['director', 'checker'].includes(n.id));
      const saveText = Boolean(e.measured && !media.has(n.type));
      if (final) assert.equal(selected.has(n.id), saveText, label + ' final text file');
      else if (needsFile) assert(selected.has(n.id), label + ' omitted from the command');
      if (!final && !selected.has(n.id)) continue;
      const row = rows[cursor++];
      assert(row?.startsWith('| ' + (i + 1) + '. ' + n.name.replaceAll('|','\\|') + ' | '), label);
      if (final) {
        const prefix = n.name.split(/[^a-zA-Z0-9._-]+/).join('_');
        const text = 'Read in the terminal' + (saveText ? ' · `step-' + n.id + '.txt`' : '') + ' |';
        assert(row.endsWith(media.has(n.type) ? '· `' + prefix + '` |' : text), label);
      }
      else assert(row.endsWith('`step-' + n.id + (media.has(n.type) ? '' : '.txt') + '` |'), label);
      if (n.type === 'decide' && n.fields.mode === 'pick' &&
          e.graph.links.some(l => l.from.node === n.id && l.from.port === 'image')) {
        const title = '| ' + (i + 1) + '. ' + n.name + ' | ';
        assert.equal(rows[cursor++], title + 'Decision details · `step-' + n.id + '_decision.json` |');
        assert.equal(rows[cursor++], title + 'Chosen picture · `step-' + n.id + '_image` |');
      }
      expected.push(n.id);
    }
    assert.equal(rows.length, cursor, e.slug + ' stale row');
    assert.deepEqual(flags, expected.filter(id => selected.has(id)), e.slug + ' unknown or unordered flag');
  }
});
