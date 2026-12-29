// What stands by the roads (wayside.ts): a graveyard outside every town of every open zone, and signposts where roads part.
import { describe, expect, it } from 'vitest';
import { hasQuests, isRift } from './maps';
import { bossRoom, HEALER, healersIn, riftSpot } from './packs';
import { seedFor, type Faction } from './sides';
import { canRevive, graveyardFor, step } from './sim';
import { idle, newGame } from './testkit';
import { inTown } from './town';
import { GHOST } from './tuning';
import { CELL, collide, standable, townsIn, zone, ZONES, zoneSeed, type Zone } from './world';

const SIDES: Faction[] = ['alliance', 'horde'], open = ZONES.filter(hasQuests);
const walks = (z: Zone, from: { x: number; z: number }) => {
  const d = z.dungeons[0], at = (p: { x: number; z: number }) => `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`, seen = new Set([at(from)]), todo = [...seen];
  for (const k of todo) { const [x, y] = k.split(',').map(Number); for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const n = `${x + i},${y + j}`; if (!seen.has(n) && d.open.has(n) && !d.lava.has(n)) { seen.add(n); todo.push(n); } } }
  return (p: { x: number; z: number }) => seen.has(at(p));
};

describe('by the roads', () => {
  for (const side of SIDES) it(`${side}: a graveyard outside each town, clear, dry and in reach`, () => {
    for (const k of open) {
      const seed = zoneSeed(seedFor(1234, side), k), z = zone(seed), yards = z.graveyards ?? [], reach = walks(z, z.flight.land);
      expect(yards.length, k).toBe(townsIn(z).length);
      for (const g of yards) {
        expect(standable(z, g.at), k).toBe(true); expect(reach(g.at), k).toBe(true); expect(z.dungeons[0].water.has(`${Math.floor(g.x / CELL)},${Math.floor(g.z / CELL)}`), k).toBe(false);
        expect(townsIn(z).some(t => inTown(t, g, 2)), k).toBe(false);
        const p = { ...g.at }; collide(seed, p, 0.45); expect(Math.hypot(p.x - g.at.x, p.z - g.at.z), `${k}: something stands where you rise`).toBeLessThan(0.05);
        expect((z.marks ?? []).every(m => Math.hypot(m.x - g.x, m.z - g.z) > m.r + 4), k).toBe(true);
      }
    }
  }, 120000);
  it('signposts stand off the road where three ways or more meet, well apart', () => {
    let all = 0;
    for (const side of SIDES) for (const k of open) {
      const z = zone(zoneSeed(seedFor(1234, side), k)), signs = z.signs ?? [], road = z.dungeons[0].road!; all += signs.length;
      for (const s of signs) {
        expect(s.arms.length, k).toBeGreaterThan(2); expect(s.arms.length, k).toBeLessThan(5); expect(road.has(`${Math.floor(s.x / CELL)},${Math.floor(s.z / CELL)}`), k).toBe(false); expect(standable(z, s), k).toBe(true);
        for (const a of s.arms) expect([14, 16, 18, 20, 22, 24].some(d => [-3, 0, 3].some(e => road.has(`${Math.floor((s.x + Math.sin(a) * d + Math.cos(a) * e) / CELL)},${Math.floor((s.z + Math.cos(a) * d - Math.sin(a) * e) / CELL)}`))), `${k}: an arm that points down no road`).toBe(true);
      }
    }
    expect(all).toBeGreaterThan(60);
  }, 120000);
  it('a Spirit Healer hovers by where a ghost rises in every dungeon and raid, clear of the walls', () => {
    const places = ZONES.filter(isRift); expect(places.length).toBeGreaterThan(80);
    for (const k of places) {
      const seed = zoneSeed(seedFor(1234, 'alliance'), k), z = zone(seed), { at } = riftSpot(z), all = healersIn(z, seed, at), { healer } = all[0];
      expect(healersIn(z, seed, { ...at }), k).toBe(all); expect(all.length, k).toBe(1 + (z.graveyards ?? []).length);
      expect(Math.hypot(healer.x - at.x, healer.z - at.z), k).toBeLessThan(HEALER.far + 0.1); expect(standable(z, healer), k).toBe(true);
      const p = { ...healer }; collide(seed, p, HEALER.body); expect(Math.hypot(p.x - healer.x, p.z - healer.z), `${k}: something stands in her`).toBeLessThan(0.05);
    }
  }, 120000);
  it('in a dungeon the Spirit Healer at its way in brings you back to life; a graveyard out in a zone does not', () => {
    const k = 'shadowfang' as const, s = newGame(1, zoneSeed(seedFor(1234, 'alliance'), k)), z = zone(s.worldSeed), sp = riftSpot(z), room = bossRoom(z);
    s.rift = { id: k, zone: k, at: sp.at, face: sp.face, on: true }; s.enemies = []; s.player.pos = { ...room }; s.phase = 'dead'; s.corpse = { ...room };
    expect(Math.hypot(room.x - sp.at.x, room.z - sp.at.z)).toBeGreaterThan(40);
    const ghost = step(s, { ...idle, release: true }).state; expect(ghost.phase).toBe('ghost'); expect(canRevive(ghost)).toBe(true);
    const off = structuredClone(ghost); off.player.pos = z.camps.map(c => ({ x: c.x, z: c.z })).find(c => Math.hypot(c.x - sp.at.x, c.z - sp.at.z) > 15 && Math.hypot(c.x - room.x, c.z - room.z) > 20)!; expect(canRevive(off)).toBe(false);
    const { state } = step(ghost, { ...idle, revive: true });
    expect(state.phase).toBe('fight'); expect(state.corpse).toBeNull(); expect(state.rift?.on).toBe(true); expect(state.player.hp).toBe(Math.max(1, Math.round(state.player.maxHp * GHOST.hp)));
    const out = newGame(1, zoneSeed(seedFor(1234, 'alliance'), 'hillsbrad')), g = zone(out.worldSeed).graveyards![0]; out.phase = 'ghost'; out.player.pos = { ...g.at }; out.corpse = { x: g.at.x + 40, z: g.at.z }; expect(canRevive(out)).toBe(false);
  });
  it('Release Spirit puts you at the nearest graveyard', () => {
    const s = newGame(1, zoneSeed(seedFor(1234, 'alliance'), 'hillsbrad')), z = zone(s.worldSeed), last = z.graveyards![z.graveyards!.length - 1];
    s.enemies = []; s.player.pos = { x: last.x + 12, z: last.z }; s.phase = 'dead';
    const { state } = step(s, { ...idle, release: true });
    expect(state.phase).toBe('ghost'); expect(Math.hypot(state.player.pos.x - last.at.x, state.player.pos.z - last.at.z)).toBeLessThan(0.5); expect(graveyardFor(z, last)).toEqual(last.at);
  });
});
