// Running past a dungeon's mobs instead of clearing them (HUNT, DAZE in tuning.ts).
import { describe, expect, it } from 'vitest';
import { bossRoom, ROAD } from './rifts';
import { dazeChance, step, stoneAt } from './sim';
import { idle, newGame, run } from './testkit';
import { DAZE, HUNT, PLAYER, TICK } from './tuning';
import type { Enemy, State, Vec } from './types';
import { zone, zoneSeed } from './world';
import { route } from './nav';

const secs = (n: number) => Math.round(n / TICK);
function inside(id = 'crypt', level = 60): State {
  const s = newGame(5, zoneSeed(7, 'town'), { level }); s.player.pos = { ...stoneAt(s)! }; s.recent.road = ROAD[ROAD.length - 1].id;
  const r = run(step(s, { ...idle, rift: { id }, riftAny: true }).state, 1).s; r.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; }); return r;
}
/** Only this one, after you, `back` m behind where you're heading from. */
function after(s: State, type: Enemy['type'], back: number, to: Vec): Enemy {
  const d = Math.hypot(to.x - s.player.pos.x, to.z - s.player.pos.z), p = s.player.pos, one = s.enemies[0];
  const e = { ...structuredClone(one), id: 9000, type, state: 'chase' as const, camp: 0, cd: 0, t: 0, level: s.level, hp: 1e9, maxHp: 1e9, home: { ...p }, pos: { x: p.x - (to.x - p.x) / d * back, z: p.z - (to.z - p.z) / d * back } };
  delete e.lead; delete e.cds; delete e.called;
  s.enemies = [e]; return e;
}
/** Run along the way to the boss for `n` s, never falling. */
function runWay(s: State, way: Vec[], n: number, each: (s: State) => void = () => {}) {
  let k = 1, dazed = 0, hurt = 0;
  for (let t = 0; t < secs(n) && k < way.length; t++) {
    s.player.hp = s.player.maxHp = 1e6; const p = s.player.pos; while (k < way.length - 1 && Math.hypot(way[k].x - p.x, way[k].z - p.z) < 1.5) k++;
    const d = Math.hypot(way[k].x - p.x, way[k].z - p.z) || 1;
    const r = step(s, { ...idle, move: { x: (way[k].x - p.x) / d, z: (way[k].z - p.z) / d } }); s = r.state; each(s);
    for (const e of r.events) { if (e.type === 'dazed') dazed++; if (e.type === 'hurt') hurt++; }
  }
  return { s, dazed, hurt };
}
const wayOf = (s: State) => { const z = zone(s.worldSeed); return route(z, s.player.pos, [bossRoom(z)])!.way; };

describe('running past a dungeon\'s mobs', () => {
  it('dazes as in WoW: never at first, seldom at 10, a fifth of blows from your own level at 30 and on, two fifths at most', () => {
    expect(dazeChance(DAZE.from - 1, 60)).toBe(0); expect(dazeChance(10, 10)).toBeGreaterThan(0.02); expect(dazeChance(10, 10)).toBeLessThan(0.1);
    expect(dazeChance(30, 30)).toBeCloseTo(0.2); expect(dazeChance(60, 60)).toBeCloseTo(0.2); expect(dazeChance(60, 63)).toBeGreaterThan(0.3); expect(dazeChance(60, 80)).toBeCloseTo(DAZE.most); expect(dazeChance(60, 50)).toBe(0);
  });
  it('one after you runs you down, however far you go, hits you from behind and dazes you', () => {
    const s = inside(), way = wayOf(s); after(s, 'goblin', 8, way[Math.min(5, way.length - 1)]); s.enemies[0].pos = { ...way[0] }; s.player.pos = { ...way[4] };
    let slowest = 9; const r = runWay(s, way.slice(5), 60, s => { if ((s.player.dazeT ?? 0) > 0 && (s.player.dazeT ?? 0) < DAZE.time - 0.5) slowest = Math.min(slowest, Math.hypot(s.player.vel.x, s.player.vel.z)); });
    expect(r.hurt).toBeGreaterThan(5); expect(r.dazed).toBeGreaterThan(0); expect(slowest).toBeLessThan(PLAYER.speed * (DAZE.slow + 0.1));
    expect(r.s.enemies.find(e => e.id === 9000)!.state).not.toBe('home');
  });
  it('stood and fought, or out in the zones, it\'s no faster than ever', () => {
    let s = inside(); const p = { ...s.player.pos }; after(s, 'brute', 6, wayOf(s)[5]); const from = { ...s.enemies[0].pos };
    s.player.hp = s.player.maxHp = 1e6; s = run(s, 30).s; expect(Math.hypot(s.enemies[0].pos.x - from.x, s.enemies[0].pos.z - from.z) / (30 * TICK)).toBeLessThan(PLAYER.speed * 0.9); expect(s.player.pos).toEqual(p);
    expect(HUNT.speed).toBeGreaterThan(1);
  });
});
