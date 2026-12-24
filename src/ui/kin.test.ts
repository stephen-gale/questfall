// @ts-expect-error (the game has no Node types; only this test reads files)
import { createHash } from 'node:crypto';
// @ts-expect-error (as above)
import { existsSync, readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { GUARDIAN_IDS } from '../engine/guardians';
import { KIN, OWN, RIDES, WEARS } from './kin';
import sealed from './kin.json';

const file = (id: string) => readFileSync(`public/models/${id}.glb`);
/** A model's bones at rest: where each sits on the one before it. */
const bones = (id: string) => {
  const b = file(id), n = b.readUInt32LE(12), g = JSON.parse(b.subarray(20, 20 + n).toString()) as { nodes: { name?: string; translation?: number[] }[]; skins: { joints: number[] }[] };
  return new Map(g.skins[0].joints.map(j => [g.nodes[j].name ?? '', g.nodes[j].translation ?? [0, 0, 0]]));
};

it("stands everyone of a kind on that kind's own body", () => {
  for (const [body, ids] of Object.entries(WEARS)) {
    const want = bones(body);
    for (const id of ids) {
      const has = bones(id);
      for (const [n, at] of want) { const p = has.get(n); expect(p, `${id}: ${n}`).toBeDefined(); at.forEach((v, i) => expect(Math.abs(p![i] - v), `${id} isn't on ${body}'s body (${n})`).toBeLessThan(0.004)); }
    }
  }
});

it("stands every other kind's bosses on that kind's own body", () => {
  for (const [body, ids] of Object.entries(KIN)) {
    const want = bones(body);
    for (const id of ids) {
      const has = bones(id);
      // (his wings and tail may be his own, and shoulders a few centimetres wider under his armour)
      for (const [n, at] of want) if (!/IK|control|wing|tail/.test(n)) { const p = has.get(n); expect(p, `${id}: ${n}`).toBeDefined(); at.forEach((v, i) => expect(Math.abs(p![i] - v), `${id} isn't on ${body}'s body (${n})`).toBeLessThan(0.041)); }
    }
  }
});

it('says whose body every boss with a model of his own stands on', () => {
  const said = new Set([...Object.values(WEARS).flat(), ...Object.values(KIN).flat(), ...Object.keys(KIN), ...Object.keys(RIDES), ...OWN]);
  for (const id of GUARDIAN_IDS) if (existsSync(`public/models/${id}.glb`)) expect(said.has(id), `${id}: which kind's body is he on? (kin.ts)`).toBe(true);
});

it('rebuilds everyone on a body when that body changes', () => {
  for (const body of new Set([...Object.keys(WEARS), ...Object.keys(KIN), ...Object.values(RIDES)]))
    expect((sealed as Record<string, string>)[body], `${body} has changed: build everyone on it again (node scripts/kin.mjs)`).toBe(createHash('sha256').update(file(body)).digest('hex').slice(0, 16));
});
