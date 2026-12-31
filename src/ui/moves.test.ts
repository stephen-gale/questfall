// Every move the game asks for is one there is (moves.glb), its blow inside it, and every enemy's own way of going has been measured.
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync } from 'node:fs';
import { expect, test } from 'vitest';
import { CLASS_ABILITIES, ENEMIES, type EnemyType, type Style } from '../engine/tuning';
import { CLASSES } from '../engine/loot';
import { GAITS } from './gaits';
import { BEATS, MIRRORED, TURNS } from './moves';
import { actOf, STORM } from './skillMoves';

const glb = readFileSync('public/models/moves.glb');
const doc = JSON.parse(glb.subarray(20, 20 + glb.readUInt32LE(12)).toString()) as { animations: { name: string; samplers: { input: number }[] }[]; accessors: { max: number[] }[] };
/** Every shared move, and how long it is. */
const shared = new Map(doc.animations.map(a => [a.name, Math.max(...a.samplers.map(s => doc.accessors[s.input].max[0]))]));
for (const [name, of] of Object.entries(MIRRORED)) shared.set(name, shared.get(of)!); // (made from another as they're loaded)

test('every kind of enemy has been measured (GAITS=1 node scripts/clipAudit.mjs)', () => {
  expect((Object.keys(ENEMIES) as EnemyType[]).filter(k => !GAITS[k])).toEqual([]);
});
test('every skill plays a shared move, within its length and with its blow inside it', () => {
  for (const cls of CLASSES) for (const style of ['shield', 'two', 'dual'] as Style[]) for (const id of CLASS_ABILITIES[cls]) {
    const k = actOf(cls, id, style);
    if (!k) continue;
    expect(shared.has(k.clip), `${cls} ${id}: ${k.clip}`).toBe(true);
    expect(k.from < k.impact && k.impact < k.to && k.to <= shared.get(k.clip)! + 0.01 && k.time > 0, `${cls} ${id}`).toBe(true);
  }
});
test('the ways a fighter swings turn about, and the storms, are all moves there are', () => {
  for (const name of [...Object.values(TURNS).flat(), ...Object.values(STORM.pose).map(p => p[0])]) { expect(shared.has(name), name).toBe(true); expect(BEATS[name], name).toBeTruthy(); }
});
