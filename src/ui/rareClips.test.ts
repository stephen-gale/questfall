// A rare elite with a body of its own has all the clips of its kind (a missing one leaves it gliding along).
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { ZONE_RARES, rareType } from '../engine/rares';

const BODIES = new Map(Object.values(ZONE_RARES).flat().flatMap(r => (r.model ? [[r.model, rareType(r)] as const] : [])));

const TINTED: Record<string, string> = { eagle: 'rareeagle' }; // (a kind that's a tint of another's file: models.ts)
const clips = (kind: string) => {
  const key = TINTED[kind] ?? kind;
  const b = readFileSync(new URL(`../../public/models/${key}.glb`, import.meta.url));
  return (JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()).animations as { name: string }[]).map(a => a.name);
};
it.each([...BODIES])('%s has the clips of its kind, %s', (id, kind) => {
  const have = clips(id);
  expect(clips(kind).filter(c => !have.includes(c))).toEqual([]);
});
