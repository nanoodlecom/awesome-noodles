// A frozen snapshot. Later editions can rename or retire any of these recipes.
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync } from 'node:fs';

const snapshot = 'e73ce98c117c35d652573e73276ebc6b01e70530';
const root = 'https://github.com/nanoodlecom/awesome-noodles/blob/' + snapshot;
const url = file => new URL(file, import.meta.url);
const rows = JSON.parse(readFileSync(url('ratings.json'), 'utf8'));
const cmp = (a,b) => a.score - b.score || a.works - b.works || a.idea - b.idea ||
  a.best - b.best || (a.slug < b.slug ? -1 : a.slug > b.slug ? 1 : 0);
assert.equal(rows.length, 161);
assert.equal(new Set(rows.map(r => r.slug)).size, rows.length);
for (const row of rows) {
  const {slug, title, category, ratings, reason} = row;
  assert.match(slug, /^[a-z0-9-]+$/);
  assert(title && category && reason.length > 40 && !/[|\n]/.test(title + reason),slug);
  assert.equal(ratings.length,2);
  for (const r of ratings) {
    assert.equal(r.length,4);
    for (const n of r) assert(Number.isInteger(n) && n >= 0 && n <= 4);
  }
  const [fun, use, idea, works] = ratings[0].map((v,i) => (v+ratings[1][i])/2);
  const best = Math.max(fun,use);
  const score = 4*best + Math.min(fun,use) + 2*idea + 3*works;
  Object.assign(row,{fun,use,idea,works,best,score,recipe:root+'/recipes/'+slug+'.md'});
}
const ranked = [...rows].sort(cmp);
assert.deepEqual(rows.map(r => r.slug),ranked.map(r => r.slug),'Keep the records in rank order');
const link = (name,slug) => '['+name+']('+root+'/recipes/'+slug+'.md)';
const header = [
  '# All 161 Awesome Noodles, weakest first',
  '',
  'We ranked every active workflow in the [26 December 2026 catalog]('+root+'/README.md) before the second round of changes. Click any title for the version we judged. The [16 earlier retirements]('+root+'/experiments/model-checks/README.md) were already outside the catalog.',
  '',
  '**The weakest examples hand you an answer you still have to verify from scratch.** A barcode reader rejected both of the labels that passed model review. At the other end, one tilt of a postcard or a single changed cell in a game gives you a result you can see for yourself.',
  '',
  '- **For a quick game** try '+link('the silent password duel','read-my-lips')+' or '+link('flip one cell in Life','life-check')+'.',
  '- **For something useful** try '+link('proofreading a chart','bar-chart-audit')+' or '+link('separating a picture into editable layers','photo-to-editable-layers')+'.',
  '- **For an idea to borrow** try '+link('a tilt-to-read postcard','anamorphosis-check')+' or '+link('the seed-driven mural','rewrite-check')+'.',
  '',
  '[Sortable data as CSV](ranking.csv) · [Both reviews’ scores](ratings.json) · [Current collection](../../../README.md)',
  '',
  '## Reading the scores',
  '',
  'Two model-assisted editorial reviews rated each recipe. One compared related recipes and one worked across categories. We replaced scores from reviewers who had worked on the same recipe in the previous round. We inspected the graphs, instructions, recorded observations and available samples. Some recipes have notes without saved media. We did not regenerate all 161 outputs. Historical runs can use earlier models.',
  '',
  'Each column is the average of two 0–4 judgments. **Fun** runs from little to do through a one-time curiosity to something worth replaying. **Use** asks how well the recipe serves a real task or teaches a skill. **Idea** rewards a distinctive approach. **Works** rewards a visible payoff, usable controls and a result you can check. A single sample gives limited evidence of repeatability.',
  '',
  'A terrific game or a quiet editing tool can both finish near the top. The total out of 40 counts the higher of fun and use four times, the lower once, idea twice and works three times. For ties we consider works, idea, the higher of fun and use, then the recipe identifier. Small differences are judgment calls. The scores are editorial, separate from the measured trials.',
  '',
  '[1–40](#1-40) · [41–80](#41-80) · [81–120](#81-120) · [121–161](#121-161)',
  '',
];
const csv = [['Rank','Recipe','Category','Score out of 40','Fun','Use','Idea','Works','Why','Original recipe','ID']];
for (const [i,r] of ranked.entries()) {
  if (i % 40 === 0 && i < 160) {
    header.push('## '+(i+1)+'-'+(i===120?161:i+40),'',
      '| Rank | Recipe | /40 | Fun | Use | Idea | Works | Why |',
      '| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |');
  }
  const values = [r.score,r.fun,r.use,r.idea,r.works];
  header.push('| '+[i+1,link(r.title,r.slug),...values,r.reason].join(' | ')+' |');
  csv.push([i+1,r.title,r.category,...values,r.reason,r.recipe,r.slug]);
  if ((i+1)%40===0 && i<159 || i===160) header.push('');
}
function put(name, body) {
  if (process.argv.includes('--check')) assert.equal(readFileSync(url(name),'utf8'),body,name+' is stale');
  else writeFileSync(url(name),body);
}
put('README.md',header.join('\n'));
put('ranking.csv',csv.map(r=>r.map(s=>typeof s==='number'?s:'"'+s.replaceAll('"','""')+'"').join(',')).join('\n')+'\n');
