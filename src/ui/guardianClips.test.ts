// Every guardian's model has the clips the game plays for him: his base mob's walk, idle and death, and his own attack (a
// missing one leaves him gliding along or swinging nothing, and nothing else notices).
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { GUARDIANS, GUARDIAN_IDS } from '../engine/guardians';
import { ENEMIES } from '../engine/tuning';
import models from './models.ts?raw';
import view from './view.ts?raw';

const clips = (key: string) => {
  const from = new RegExp(`\\b${key}: \\{ from: '(\\w+)'`).exec(models)?.[1] ?? key;
  const b = readFileSync(new URL(`../../public/models/${from}.glb`, import.meta.url));
  return (JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()).animations as { name: string }[]).map(a => a.name);
};

describe('guardians', () => {
  // (Valithria lies where she is, a piece of her room.)
  it.each(GUARDIAN_IDS.filter(g => g !== 'valithria'))('%s has every clip he plays', id => {
    const g = GUARDIANS[id], row = new RegExp(`\\n  ${g.base}: (\\{ idle: .*?\\})`).exec(view)![1];
    const base = Object.fromEntries([...row.matchAll(/(idle|run|hurt|stun|death|spawn): '(\w+)'/g)].map(m => [m[1], m[2]]));
    const need = Object.values({ ...base, idle: g.idle ?? base.idle, attack: ENEMIES[id].clipAttack }), have = clips(id);
    expect(need.filter(c => !have.includes(c))).toEqual([]);
  });
});
