// @ts-expect-error (the game has no Node types; only this test reads files)
import { createHash } from 'node:crypto';
// @ts-expect-error (as above)
import { readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { RIDES, WEARS } from './kin';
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

it('rebuilds everyone on a body when that body changes', () => {
  for (const body of new Set([...Object.keys(WEARS), ...Object.values(RIDES)]))
    expect((sealed as Record<string, string>)[body], `${body} has changed: build everyone on it again (node scripts/kin.mjs)`).toBe(createHash('sha256').update(file(body)).digest('hex').slice(0, 16));
});
