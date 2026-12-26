// Frozen second edition. Retain both sets of ratings so readers can compare runs.
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync } from 'node:fs';

const url = name => new URL(name, import.meta.url);
const json = name => JSON.parse(readFileSync(url(name), 'utf8'));
const compare = (a, b) => a.score - b.score || a.works - b.works || a.idea - b.idea ||
  a.best - b.best || (a.slug < b.slug ? -1 : a.slug > b.slug ? 1 : 0);

function grade({slug, title, category, ratings, reason}) {
  assert.match(slug, /^[a-z0-9-]+$/);
  assert(title && category && reason.length > 40 && !/[|\n]/.test(title + reason), slug);
  assert.equal(ratings.length, 2);
  for (const r of ratings) {
    assert.equal(r.length, 4);
    for (const n of r) assert(Number.isInteger(n) && n >= 0 && n <= 4);
  }
  const [fun, use, idea, works] = ratings[0].map((v,i) => (v + ratings[1][i]) / 2);
  const best = Math.max(fun, use);
  const score = 4 * best + Math.min(fun, use) + 2 * idea + 3 * works;
  return {slug, title, category, reason, fun, use, idea, works, best, score};
}

const original = json('../ranking/ratings.json').map(grade).sort(compare);
const old = new Map(original.map((r, i) => [r.slug, {...r, rank: i+1}]));
const retired = new Set(json('retired.json'));
const revised = json('ratings.json').map(grade);
assert.equal(old.size, 161);
assert.equal(retired.size, 20);
for (const s of retired) assert(old.has(s), s);
assert.equal(revised.length, 13);
const changes = new Map(revised.map(r => [r.slug, r]));
assert.equal(changes.size, revised.length);
for (const s of changes.keys()) assert(old.has(s) && !retired.has(s), s);

const current = original.filter(r => !retired.has(r.slug)).map(r => changes.get(r.slug) ?? r)
  .sort(compare).map((r, i) => ({...r, rank: i+1}));
assert.equal(current.length, 141);
const recipe = r => '['+r.title+'](../../../recipes/'+r.slug+'.md)';
const scoreFields = ['score','fun','use','idea','works'];
const tableRow = values => '| '+values.join(' | ')+' |';
const page = [
  '# All 141 active Awesome Noodles, weakest first',
  '',
  'On 26 December 2026 we [ranked all 161 recipes](../ranking/README.md), [retired 20](../../../experiments/model-checks/README.md) and [rebuilt 13](README.md). The other 128 keep their original ratings and comments. Rank 1 is the weakest. Start at the [high end](#121-141) for the most rewarding examples.',
  '',
  '[Sortable CSV with both ranks](ranking.csv) · [New scores from both reviewers](ratings.json) · [Retired IDs](retired.json) · [Measured trials and costs](README.md)',
  '',
  '## How the 13 changed',
  '',
  'Two model-assisted reviewers who did not build each revision scored its new version before seeing its previous scores. Each column shows the earlier and later values. The ranks are among 161 and 141 recipes respectively. Compare the scores to see how the judgment changed. Some recipes now do a different job.',
  '',
  'Each rating averages two 0–4 judgments. Fun rewards replay, Use rewards practical value, Idea rewards originality and Works rewards a visible result you can check. The [original formula](../ranking/README.md#reading-the-scores) counts the stronger of Fun and Use four times, the other once, Idea twice and Works three times. Ties use Works, Idea, the higher of Fun and Use, then the ID. These are editorial judgments. For performance on specific inputs, see the [tests](README.md).',
  '',
  '| Recipe | Rank | /40 | Fun | Use | Idea | Works |',
  '| --- | ---: | ---: | ---: | ---: | ---: | ---: |',
];
for (const r of current.filter(r => changes.has(r.slug)).sort((a,b) => old.get(a.slug).rank - old.get(b.slug).rank)) {
  page.push(tableRow([recipe(r), ...['rank', ...scoreFields].map(k => old.get(r.slug)[k]+' → '+r[k])]));
}
page.push('', '[1–40](#1-40) · [41–80](#41-80) · [81–120](#81-120) · [121–141](#121-141)', '');
const csv = [['Rank','Recipe','Category','Score out of 40','Fun','Use','Idea','Works','Why','Current recipe','ID','Original rank','Original score']];
for (const r of current) {
  if ((r.rank-1) % 40 === 0) {
    page.push('## '+r.rank+'-'+Math.min(current.length,r.rank+39), '',
      '| Rank | Recipe | /40 | Fun | Use | Idea | Works | Why |',
      '| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |');
  }
  const values = scoreFields.map(k => r[k]);
  const previous = old.get(r.slug);
  page.push(tableRow([r.rank,recipe(r),...values,r.reason]));
  csv.push([r.rank,r.title,r.category,...values,r.reason,
    'https://github.com/nanoodlecom/awesome-noodles/blob/main/recipes/'+r.slug+'.md',r.slug,previous.rank,previous.score]);
  if (r.rank % 40 === 0 || r.rank === current.length) page.push('');
}
function put(name, body) {
  if (process.argv.includes('--check')) assert.equal(readFileSync(url(name),'utf8'),body,name+' is stale');
  else writeFileSync(url(name),body);
}
put('current.md',page.join('\n'));
put('ranking.csv',csv.map(r => r.map(s => typeof s === 'number' ? s : '"'+s.replaceAll('"','""')+'"').join(',')).join('\n')+'\n');
