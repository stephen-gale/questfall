// @ts-expect-error (vitest runs in Node; the project has no Node types)
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { BEARDS, STYLES } from './beards';
import { FACIAL } from './facialStyles';
import { HAIRSTYLES } from './hairStyles';
import { BARBERED } from './mobHair';

describe('beards', () => {
  it('are each worn by somebody in the game, in a style there is', () => {
    for (const [k, b] of Object.entries(BEARDS)) { expect(existsSync(`public/models/${k}.glb`), k).toBe(true); expect(STYLES[Array.isArray(b) ? b[0] : b], k).toBeDefined(); }
  });
  it("are WoW's own where he has one of the players' styles, and nobody wears two (mobHair.ts)", () => {
    for (const [k, b] of Object.entries(BARBERED)) {
      expect(existsSync(`public/models/${k}.glb`), k).toBe(true); expect(k in BEARDS, `${k} has a row in both`).toBe(false);
      if (b.hair !== undefined) expect(b.hair in HAIRSTYLES[b.who], `${k}: ${b.hair}`).toBe(true);
      if (b.face !== undefined) expect(b.face in FACIAL[b.who], `${k}: ${b.face}`).toBe(true);
    }
  });
});

it("no Orc's or Troll's has a moustache: laid by a man's lip it covered an Orc's nose (Steve 2026-12-28: \"Have orcs lost their noses?\")", () => {
  for (const k of 'kolurg mokra jergosh kelris vorpil servantdrakuru wushoolay dustwraith sezzziz jammalan'.split(' ').filter(k => k in BEARDS).concat(Object.keys(BEARDS).filter(k => /_(orc|troll)$/.test(k)))) { const b = BEARDS[k]; expect('lip' in STYLES[Array.isArray(b) ? b[0] : b], k).toBe(false); }
});

// Whoever is modelled with a beard or moustache of tufts has a row in BEARDS or BARBERED, so it grows out of his face (Steve 2026-12-28: twice they were found hanging before it).
/** Theirs hangs from the chin as it was modelled and was looked at close up: a Tauren's, a Draenei's, or hidden behind a mask. */
const HANGS = /^(tauren|draenei|broken|naaru)$/;
it('every beard modelled on a man with a face is grown out of it', () => {
  const dir = 'scripts/blender', missing: string[] = []; let seen = 0;
  for (const f of readdirSync(dir).filter((f: string) => f.endsWith('.py'))) {
    let tufts = false;
    for (const line of readFileSync(`${dir}/${f}`, 'utf8').split('\n')) {
      if (/^def /.test(line)) tufts = false;
      if (!/^def (chin|tache|beard)\b/.test(line) && /\b(chin|tache|beard)\(m\b/.test(line)) tufts = true;
      const man = /^man\('(\w+)', '(\w+)'/.exec(line); if (!man) continue;
      const [, id, race] = man; if (tufts && !HANGS.test(race)) { seen++; if (!(id in BEARDS) && !(`folk_${id}_${race}` in BEARDS) && !(id in BARBERED) && !(`folk_${id}_${race}` in BARBERED)) missing.push(`${f}: ${id} (${race})`); }
      tufts = false;
    }
  }
  expect(seen).toBeGreaterThan(25); expect(missing).toEqual([]);
});
