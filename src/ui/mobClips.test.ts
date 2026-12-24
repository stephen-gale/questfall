// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { ENEMIES } from '../engine/tuning';
import { GUARDIAN_IDS } from '../engine/guardians';
import models from './models.ts?raw';
import view from './view.ts?raw';

/** A clip a mob's model hasn't got leaves him standing still as he fights: guardianClips.test.ts looks at the guardians. */
describe('mobs', () => {
  it('have every clip they play', () => {
    const missing: string[] = [], guardians = new Set<string>(GUARDIAN_IDS);
    for (const [id, def] of Object.entries(ENEMIES)) {
      const row = new RegExp(`\\n  ${id}: (\\{ idle: .*?\\})`).exec(view)?.[1];
      if (guardians.has(id) || !row) continue;
      const from = new RegExp(`\\b${id}: \\{ from: '(\\w+)'`).exec(models)?.[1] ?? id;
      let b;
      try { b = readFileSync(new URL(`../../public/models/${from}.glb`, import.meta.url)); } catch { continue; } // (one of the first bosses, drawn on another's model)
      const have = (JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()).animations as { name: string }[]).map(a => a.name);
      const need = [...row.matchAll(/(?:idle|run|hurt|stun|death|spawn): '(\w+)'/g)].map(m => m[1]).concat(def.clipAttack);
      for (const c of new Set(need)) if (!have.includes(c)) missing.push(`${id}: ${c}`);
    }
    expect(missing).toEqual([]);
  });
});
