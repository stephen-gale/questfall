// A kind drawn on another model in some place (drawnAs.ts) moves as that model does: a clip it hasn't got leaves it gliding, and no moves at all stops the game.
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync } from 'node:fs';
import { expect, it, vi } from 'vitest';
import { ENEMIES } from '../engine/tuning';
import { LOOKS } from './drawnAs';

it('every body lent to a kind has its moves', async () => {
  const any: unknown = new Proxy(function () {}, { get: (_, k) => (k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? function* () {} : k === 'length' ? 0 : any), apply: () => any, construct: () => any as object, set: () => true }); // (the view paints as it's loaded; there's no page here)
  for (const n of ['document', 'window', 'localStorage', 'matchMedia', 'Image', 'OffscreenCanvas']) vi.stubGlobal(n, any);
  const { CLIPS, movesOf } = await import('./view'), { shapeUnder } = await import('./models');
  const wrong = new Set<string>();
  for (const { model, shape } of LOOKS) if (model) {
    const as = shape ?? movesOf(model);
    if (!as) { wrong.add(`${model}: whose moves?`); continue; }
    let b; try { b = readFileSync(new URL(`../../public/models/${shapeUnder(model)}.glb`, import.meta.url)); } catch { wrong.add(`${model}: no file`); continue; }
    const have = (JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()).animations as { name: string }[]).map(a => a.name), c = CLIPS[as];
    for (const n of [c.idle, c.run, c.hurt, c.stun, c.death, ENEMIES[as].clipAttack].flat()) if (n && !have.includes(n)) wrong.add(`${model} as ${as}: ${n}`);
  }
  expect([...wrong]).toEqual([]);
});
