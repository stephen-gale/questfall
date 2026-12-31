// Patrols (Steve 2026-12-27: "Have mobs patrol like in wow"; patrols.ts).
import { describe, expect, it } from 'vitest';
import { patrolOf, placeOn, roundOf } from './patrols';
import { campsOf } from './sim';
import { byBoard, newGame, run, secs } from './testkit';
import { inTown } from './town';
import { ENEMIES, PATROL, TICK } from './tuning';
import type { State } from './types';
import { nearRoad, obstaclesNear, standable, zone, zoneSeed, type ZoneKind } from './world';

const beatsIn = (k: ZoneKind) => { const seed = zoneSeed(7, k), z = zone(seed); return { seed, z, on: z.camps.flatMap(def => { const p = patrolOf(z, seed, def); return p ? [{ def, p }] : []; }) }; };
/** Standing just out of a patrol's sight, that camp alone awake. */
function watching(k: ZoneKind): { s: State; id: number } {
  const s = byBoard(3, k), z = zone(s.worldSeed), def = z.camps.find(c => patrolOf(z, s.worldSeed, c) && !c.enemies.some(t => ENEMIES[t].ranged))!;
  for (const c of s.camps) if (c.id !== def.id) { c.status = 'cleared'; c.timer = 9999; }
  s.enemies = []; s.givers = []; s.wake = 90;
  const p = patrolOf(z, s.worldSeed, def)!;
  s.player.pos = Array.from({ length: 24 }, (_, i) => ({ x: p.pts[0].x + 39 * Math.cos(0.69 + i * 0.262), z: p.pts[0].z + 39 * Math.sin(0.69 + i * 0.262) })).find(q => standable(z, q) && !inTown(z.town!, q, 5) && p.pts.every(o => Math.hypot(o.x - q.x, o.z - q.z) > 26))!; s.player.hp = s.player.maxHp = 1e6;
  return { s, id: def.id };
}

describe('patrols', () => {
  it('some of each zone\'s and dungeon\'s mobs walk a beat, over open ground, off the roads, clear of town, other mobs and bosses', () => {
    for (const k of ['forest', 'plains', 'desert', 'westfall', 'crypt', 'deadmines'] as ZoneKind[]) {
      const { seed, z, on } = beatsIn(k), fights = z.camps.filter(c => !c.boss).length;
      expect(on.length, k).toBeGreaterThan(fights * 0.04); expect(on.length, k).toBeLessThan(fights * 0.4);
      for (const { def, p } of on) {
        expect(p.long).toBeGreaterThanOrEqual(PATROL.least * 0.8);
        for (let w = 0; w < roundOf(p) / 2; w += 1) for (const [i, n] of [[0, 1], [0, 2], [1, 2]]) {
          const at = placeOn(p, w, i, n);
          expect(standable(z, at), `${k} ${def.id}`).toBe(true);
          expect(obstaclesNear(seed, at.x, at.z).every(o => Math.hypot(o.x - at.x, o.z - at.z) > o.r), `${k} ${def.id} walks into something`).toBe(true);
          if (z.town) expect(inTown(z.town, at, 5)).toBe(false);
          if (!z.dungeons[0].dungeon && !i && n < 2) expect(nearRoad(z.dungeons[0].road, at)).toBe(false);
          expect(z.camps.every(c => c === def || Math.hypot(c.x - at.x, c.z - at.z) > (c.boss ? 12 : 4))).toBe(true);
        }
      }
    }
  }, 120000); // (lays six places out: slow on a busy machine)

  it('a patrol walks its whole beat together and back, and is the same for the same seed', () => {
    const { s, id } = watching('westfall'), z = zone(s.worldSeed), p = patrolOf(z, s.worldSeed, campsOf(z).get(id)!)!;
    let r = run(s, 5).s, most = 0, moved = 0;
    const ends = [p.pts[0], p.pts[p.pts.length - 1]].map(() => Infinity);
    for (let t = 0; t < roundOf(p) / p.speed + 5; t++) {
      r.player.pos = { ...s.player.pos }; r = run(r, secs(1)).s;
      const mine = r.enemies.filter(e => e.camp === id);
      expect(mine.every(e => e.state === 'idle' && e.march)).toBe(true);
      for (const e of mine) { most = Math.max(most, Math.hypot(e.pos.x - e.home.x, e.pos.z - e.home.z)); moved++; }
      [p.pts[0], p.pts[p.pts.length - 1]].forEach((q, k) => { ends[k] = Math.min(ends[k], ...mine.map(e => Math.hypot(e.pos.x - q.x, e.pos.z - q.z))); });
    }
    expect(moved).toBeGreaterThan(0); expect(most).toBeLessThan(PATROL.lag + 1);
    for (const d of ends) expect(d).toBeLessThan(3);
    expect(run(watching('westfall').s, 300).s.enemies).toEqual(run(watching('westfall').s, 300).s.enemies);
  });

  it('drawn off and given up on you, they go back to where they left off and carry on', () => {
    const { s, id } = watching('westfall');
    let r = run(s, 5).s;
    const c = () => r.camps.find(c => c.id === id)!, was = c().walk!, mine = () => r.enemies.filter(e => e.camp === id);
    for (const e of mine()) { e.state = 'home'; e.pos = { x: e.pos.x + 4, z: e.pos.z }; }
    r = run(r, 10).s;
    expect(c().walk).toBe(was);
    r = run(r, secs(6)).s;
    expect(mine().every(e => e.state === 'idle')).toBe(true); expect(c().walk).not.toBe(was);
  });

  it('one comes upon you standing in its way, and all of it fights', () => {
    const { s, id } = watching('westfall'), z = zone(s.worldSeed), p = patrolOf(z, s.worldSeed, campsOf(z).get(id)!)!;
    s.camps.find(c => c.id === id)!.walk = 0;
    s.player.pos = { ...p.pts[p.pts.length - 1] };
    const at = Math.ceil(p.long / p.speed / TICK);
    let r = run(s, 2).s, fought = false;
    for (let k = 0; k < at && !fought; k += 10) { r = run(r, 10).s; const mine = r.enemies.filter(e => e.camp === id); fought = mine.length > 0 && mine.every(e => e.state !== 'idle'); }
    expect(fought).toBe(true);
  });

  it('a new character\'s first pack stays put', () => {
    const s = newGame(3); expect(s.camps.filter(c => c.swarm).every(c => c.walk === undefined)).toBe(true);
  });
});
