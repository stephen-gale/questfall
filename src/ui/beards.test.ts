// @ts-expect-error (vitest runs in Node; the project has no Node types)
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { BEARDS, STYLES } from './beards';

describe('beards', () => {
  it('are each worn by somebody in the game, in a style there is', () => {
    for (const [k, b] of Object.entries(BEARDS)) { expect(existsSync(`public/models/${k}.glb`), k).toBe(true); expect(STYLES[Array.isArray(b) ? b[0] : b], k).toBeDefined(); }
  });
});

// Whoever is modelled with a beard or moustache of tufts has a row in BEARDS, so it grows out of his face (Steve 2026-12-28: twice they were found hanging before it).
/** Theirs hangs from the chin as it was modelled and was looked at close up: orcs', trolls', a tauren's, or hidden behind a mask. */
const HANGS = /^(orc|troll|tauren|draenei|broken|naaru)$/;
it('every beard modelled on a man with a face is grown out of it', () => {
  const dir = 'scripts/blender', missing: string[] = []; let seen = 0;
  for (const f of readdirSync(dir).filter((f: string) => f.endsWith('.py'))) {
    let tufts = false;
    for (const line of readFileSync(`${dir}/${f}`, 'utf8').split('\n')) {
      if (/^def /.test(line)) tufts = false;
      if (!/^def (chin|tache|beard)\b/.test(line) && /\b(chin|tache|beard)\(m\b/.test(line)) tufts = true;
      const man = /^man\('(\w+)', '(\w+)'/.exec(line); if (!man) continue;
      const [, id, race] = man; if (tufts && !HANGS.test(race)) { seen++; if (!(id in BEARDS) && !(`folk_${id}_${race}` in BEARDS)) missing.push(`${f}: ${id} (${race})`); }
      tufts = false;
    }
  }
  expect(seen).toBeGreaterThan(25); expect(missing).toEqual([]);
});
