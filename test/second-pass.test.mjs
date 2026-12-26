import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const read = path => readFileSync(new URL('../evidence/' + path, import.meta.url), 'utf8');
const ledger = read('2026-12-26/second-pass/trials.tsv');
const [columns, ...rows] = ledger.trimEnd().split('\n').map(line => line.split('\t'));
const trials = rows.map(row => Object.fromEntries(columns.map((k, i) => [k, row[i]])));

test('the saved trial fingerprints and prices stay attached to the second comparison', () => {
  // This pins only the historical ledger. A later graph can have its own evidence.
  assert.equal(createHash('sha256').update(ledger).digest('hex'),
    'b86413b0ea2ef83112eb789c394e80afdb103092ac63285557872786eae3d151');
  const selected = trials.filter(r => r.selected_graph === 'yes');
  assert.equal(selected.length, 38);
  assert.equal(new Set(selected.map(r => r.workflow)).size, 13);
  assert.ok(selected.every(r => r.status === 'complete'));
});

test('charged steps with no reply agree with the published clock and lens readings', () => {
  const clock = JSON.parse(read('clock-check/readings.json')).runs.filter(r => !r.answer.trim());
  const missing = trials.filter(r => r.status === 'empty');
  assert.deepEqual(missing.map(r => [r.workflow, r.trial, Number(r.reported_usd)]),
    clock.map(r => ['clock-check', r.variant + '-' + r.case, Number(r.costUsd)]));

  // Ling read the first two sets in a separate batch. Each reader saw three views.
  const lens = JSON.parse(read('lens-check/scores.json')).trials;
  const guesses = lens.flatMap(t => Object.values(t.guesses).flat());
  const batches = trials.filter(r => r.workflow === 'lens-check' && r.trial.endsWith('-reads'));
  assert.equal(batches.reduce((n, r) => n + Number(r.completed_steps), 0), guesses.length);
  assert.equal(batches.reduce((n, r) => n + Number(r.empty_outputs), 0), guesses.filter(g => !g).length);
  assert.deepEqual(trials.filter(r => r.status === 'partial').map(r => r.empty_outputs).sort(),
    lens.map(t => Object.values(t.guesses).flat().filter(g => !g).length).filter(Boolean).map(String).sort());
});
