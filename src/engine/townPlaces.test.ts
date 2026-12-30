import { expect, it } from 'vitest';
import { isRift, type ZoneId } from './maps';
import { mapFor } from './maps/pact';
import { pactModel, pactRoom } from './pactTowns';
import { settleOf } from './settlements';
import { seedFor, type Faction } from './sides';
import { TOWN_MORE } from './townMore';
import { sizeOf } from './town';
import { TOWN_SPOTS } from './townPlaces';
import { zone, zoneSeed, ZONES } from './world';

// Steve 2026-12-30, of the towns' buildings: "Don't guess where to place them". Each stands as near as it can to where WoW's own lists of what stands where have it.
const towns = ZONES.filter(k => !isRift(k)).flatMap(k => (['alliance', 'horde'] as Faction[]).flatMap(side => { const name = (mapFor(k, side) as { sett?: string }).sett; return name ? [{ k, side, name }] : []; }));
const FAR = 9, NEVER = 24; // (m: a building is some 8 m across, the green in the middle is kept clear, and docks, roads, the flight master and where you land have theirs)
const at = (t: { x: number; z: number; wide: number; deep: number }, [e, s]: [number, number], rr: number) => { const drawn = (v: number, half: number) => Math.max(-half, Math.min(half, v / 100 * half)); return { x: t.x + drawn(e, t.wide / 2 - rr - 1.7), z: t.z + drawn(s, t.deep / 2 - rr - 1.7) }; };
const laid = (k: ZoneId, side: Faction) => zone(zoneSeed(seedFor(7, side), k)).town!;
/** How far each building is from its place, nearest pairs first. */
function strays(k: ZoneId, side: Faction, t = laid(k, side)) {
  const out: { id: string; off: number }[] = [], kit = settleOf(k, side)?.kit;
  for (const id of new Set([...kit?.halls ?? [], ...kit?.homes ?? []])) {
    const rr = pactRoom(id), ours = t.pieces.filter(p => /^t_home/.test(p.kind) && pactModel(p.kind)?.replace('lm_pt_', '') === id);
    for (const spot of TOWN_SPOTS[`${k}/${side}`]?.[id] ?? []) {
      const w = at(t, spot, rr), near = ours.map((p, n) => [Math.hypot(p.x - w.x, p.z - w.z), n]).sort((a, b) => a[0] - b[0])[0];
      if (near) { out.push({ id, off: near[0] }); ours.splice(near[1], 1); } else out.push({ id, off: Infinity });
    }
  }
  return out;
}
it('every town building stands where WoW has it, as near as our ground lets it, and what else WoW has there by its place', () => {
  const lay = towns.map(t => ({ ...t, town: laid(t.k, t.side) })), all = lay.flatMap(t => strays(t.k, t.side, t.town).map(s => ({ name: t.name, ...s }))), far = all.filter(s => s.off > FAR), says = (s: { name: string; id: string; off: number }) => `${s.name} ${s.id} ${s.off.toFixed(1)}`;
  const more = lay.flatMap(t => (TOWN_MORE[`${t.k}/${t.side}`] ?? []).map(([kind, r, e, s]) => { const w = at(t.town, [e, s], r); return { name: t.name, id: kind, up: t.town.pieces.some(p => p.kind === kind && Math.hypot(p.x - w.x, p.z - w.z) < 7.1) }; }));
  if (import.meta.env.VITE_STRAYS) console.log(all.length, 'mean', all.reduce((a, s) => a + s.off, 0) / all.length, far.map(says).join('; '), '\nleft out', more.filter(m => !m.up).map(m => `${m.name} ${m.id}`).join('; '), 'of', more.length);
  expect(all.filter(s => s.off > NEVER).map(says)).toEqual([]);
  expect(far.length / all.length, far.map(says).join('; ')).toBeLessThan(0.13);
  expect(more.filter(m => m.up).length / more.length).toBeGreaterThan(0.65); // (the rest have no room by their place, and aren't put anywhere else)
}, 60000);
// (For scripts/wow-maps/townplaces.py: what each town of ours is made of.)
if (import.meta.env.VITE_KITS) it('kits', async () => {
  const fs = await import(/* @vite-ignore */ 'node:fs' as string) as { writeFileSync(path: string, text: string): void };
  fs.writeFileSync(import.meta.env.VITE_KITS, JSON.stringify(Object.fromEntries(towns.map(({ k, side, name }) => { const s = settleOf(k, side); return [`${k}/${side}`, { name, lie: s?.lie, kit: s?.kit, own: s?.own, size: sizeOf(name) }]; }))));
});
