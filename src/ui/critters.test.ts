// WoW's critters (Steve, 2026-12-28): every zone, dungeon and city has its own or a reason why not, and every one named has a shape and a coat.
// @ts-expect-error (node's own, only for the tests)
import { existsSync, readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import CENSUS from '../../scripts/critters/critters.txt?raw';
import { MAPS } from '../engine/maps';
import { CITIES } from '../engine/sides';
import { CRITTERS, SHAPES } from './critterKinds';
import { CRITTER_SPOTS } from './critterSpots';

it('every zone, dungeon and city has its critters, or says why WoW has none there', () => {
  const none = new Set([...CENSUS.matchAll(/^@(\w+).*\nnone: .+/gm)].map(m => m[1]));
  expect([...Object.keys(MAPS), ...Object.values(CITIES).flat()].filter(k => !Object.keys(CRITTER_SPOTS[k] ?? {}).length && !none.has(k)), 'python3 scripts/critters/census.py').toEqual([]);
  expect(Object.keys(CRITTER_SPOTS).filter(k => !(k in MAPS) && !(Object.values(CITIES).flat() as string[]).includes(k))).toEqual([]);
});

it('every critter has a row, and stands on its place\'s map', () => {
  const lost: string[] = [];
  for (const [place, kinds] of Object.entries(CRITTER_SPOTS)) for (const [name, spots] of Object.entries(kinds)) {
    if (!CRITTERS[name]) lost.push(name);
    const [n, at] = spots.split('@'), map = (MAPS as Record<string, { w: number; h: number }>)[place];
    if (!(Number(n) > 0) && !at) lost.push(`${place}: ${name} has none`);
    for (const c of at ? at.split(' ') : []) { const [x, z] = c.split(',').map(Number); if (!(x >= 0 && z >= 0 && x < map.w && z < map.h)) lost.push(`${place}: ${name} at ${c}`); }
  }
  expect(lost).toEqual([]);
});

it('every shape is in the file they are fetched from', () => {
  const file = 'public/models/critters.glb'; expect(existsSync(file)).toBe(true);
  const b = readFileSync(file), names = (JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()) as { meshes: { name: string }[] }).meshes.map(m => m.name);
  expect(Object.keys(SHAPES).filter(s => s !== 'wisp' && !names.includes(s))).toEqual([]); // (a wisp is light, made in the code)
  for (const [name, c] of Object.entries(CRITTERS)) { expect(c.coat.length, name).toBe(6); for (const o of c.also ?? []) expect(CRITTERS[o]?.shape, `${name}'s other coat, ${o}`).toBe(c.shape); }
});
