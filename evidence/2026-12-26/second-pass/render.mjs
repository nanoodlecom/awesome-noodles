// The second edition preserves the reviewed recipes. The current list filters it without rescoring.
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

const second = original.filter(r => !retired.has(r.slug)).map(r => changes.get(r.slug) ?? r)
  .sort(compare).map((r, i) => ({...r, rank: i+1}));
assert.equal(second.length, 141);
const repo = 'https://github.com/nanoodlecom/awesome-noodles/blob/';
const release = repo + 'a9790d48561a7922c69b4f11bf7fb5e46ec9a238/recipes/';
const recipe = (r, base = release) => '['+r.title+']('+base+r.slug+'.md)';
const scoreFields = ['score','fun','use','idea','works'];
const tableRow = values => '| '+values.join(' | ')+' |';
const page = [
  '# Second review of Awesome Noodles · 141 recipes, weakest first',
  '',
  'This snapshot links to the versions we reviewed. [Browse the current ranking](../cleanup/README.md).',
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
for (const r of second.filter(r => changes.has(r.slug)).sort((a,b) => old.get(a.slug).rank - old.get(b.slug).rank)) {
  page.push(tableRow([recipe(r), ...['rank', ...scoreFields].map(k => old.get(r.slug)[k]+' → '+r[k])]));
}
publish(second, page, 'current.md', 'ranking.csv', release, release);

const cut = json('../cleanup/retired.json');
assert.equal(cut.length, 30);
const exclude = new Set(cut);
assert.deepEqual(second.filter(r => exclude.has(r.slug)).map(r => r.slug), cut, 'List retired IDs once in review order');
const current = second.filter(r => !exclude.has(r.slug)).map((r, i) => ({...r, rank: i+1}));
const catalog = Object.values(json('../../../catalog.json')).flatMap(section => Object.keys(section));
// This ranking is the 26 December 2026 review and stays frozen: catalog
// entries added after the review are unranked until the next one, so the
// invariant is one-way - every ranked slug must still be in the catalog.
assert.deepEqual(current.map(r => r.slug).filter(s => !catalog.includes(s)), [],
  'Ranked slug missing from the catalog');
publish(current, [
  '# All 111 Awesome Noodles, weakest first',
  '',
  'Start with the [highest scores](#81-111) to find a game or a useful tool. [Download the CSV](ranking.csv) to sort by fun, usefulness, originality or how well each example works.',
  '',
  'We [retired 30 exercises](../../../experiments/model-checks/README.md#third-review) after looking at the [previous 141](../second-pass/current.md). We kept the scores and comments from that review and closed the gaps in the ranks. The CSV compares each entry with its place in the [original 161](../ranking/README.md).',
  '',
  'Two reviewers scored each example on four dimensions from 0 to 4. The [formula](../ranking/README.md#reading-the-scores) rewards examples that are especially fun or useful. These are editorial judgments. For measurements on specific inputs, see the [first 12 comparisons](../README.md) and [next 13](../second-pass/README.md).',
], '../cleanup/README.md', '../cleanup/ranking.csv', '../../../recipes/', repo + 'main/recipes/');

function publish(rows, page, markdown, spreadsheet, relative, absolute) {
  const jumps = [];
  for (let start = 1; start <= rows.length; start += 40) {
    const end = Math.min(rows.length, start + 39);
    jumps.push('['+start+'–'+end+'](#'+start+'-'+end+')');
  }
  page.push('', jumps.join(' · '), '');
  const csv = [['Rank','Recipe','Category','Score out of 40','Fun','Use','Idea','Works','Why',
    absolute === release ? 'Reviewed recipe' : 'Current recipe','ID','Original rank','Original score']];
  for (const r of rows) {
    if ((r.rank-1) % 40 === 0) {
      page.push('## '+r.rank+'-'+Math.min(rows.length,r.rank+39), '',
        '| Rank | Recipe | /40 | Fun | Use | Idea | Works | Why |',
        '| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |');
    }
    const values = scoreFields.map(k => r[k]);
    const previous = old.get(r.slug);
    page.push(tableRow([r.rank,recipe(r,relative),...values,r.reason]));
    csv.push([r.rank,r.title,r.category,...values,r.reason, absolute+r.slug+'.md',r.slug,previous.rank,previous.score]);
    if (r.rank % 40 === 0 || r.rank === rows.length) page.push('');
  }
  put(markdown, page.join('\n'));
  put(spreadsheet, csv.map(r => r.map(s => typeof s === 'number' ? s : '"'+s.replaceAll('"','""')+'"').join(',')).join('\n')+'\n');
}

function put(name, body) {
  if (process.argv.includes('--check')) assert.equal(readFileSync(url(name),'utf8'),body,name+' is stale');
  else writeFileSync(url(name),body);
}
