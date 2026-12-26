import test from 'node:test';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

test('the December ranking covers 161 distinct original recipes and both exports match the scores', () => {
  const program = fileURLToPath(new URL('../evidence/2026-12-26/ranking/render.mjs',import.meta.url));
  execFileSync(process.execPath,[program,'--check']);
});

test('the 141 reviewed recipes and the current 111 use the same scores and match both exports', () => {
  const program = fileURLToPath(new URL('../evidence/2026-12-26/second-pass/render.mjs',import.meta.url));
  execFileSync(process.execPath,[program,'--check']);
});
