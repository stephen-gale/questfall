import { describe, expect, it } from 'vitest';
import { newGame as fresh, carryOver, hereKind, packSize, questWay, riftAt, riftOpen, step } from './sim';
import { riftSpot, riftWorth } from './rifts';
import { idle, newGame, run } from './testkit';
import { ENEMIES, RIFT, TICK } from './tuning';
import { guardianIn } from './guardians';
import { doorOf } from './town';
import { route } from './nav';
import { ZONES, standable, zone, zoneSeed } from './world';
import type { GameEvent, State } from './types';

const flat = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
/** A character of the city beside its rift. */
const atRift = (level = 60): State => { const s = newGame(5, zoneSeed(7, 'town'), { level }); const at = riftAt(s)!; s.player.pos = { ...at }; return s; };
const enter = (s: State, how: 'in' | 'new' = 'in', riftAny = false) => step(s, { ...idle, rift: how, riftAny });
/** Kill everything after you (and never fall), standing where you are. */
function fell(s: State, ticks: number, ok = (_: State) => false) {
  const ev: GameEvent[] = [];
  for (let k = 0; k < ticks && !ok(s); k++) {
    s.player.hp = s.player.maxHp;
    for (const e of s.enemies) if (e.state !== 'dead') { e.hp = Math.min(e.hp, 1); }
    const r = step(s, { ...idle, strike: k % 20 === 0 }); s = r.state; ev.push(...r.events);
  }
  return { s, ev };
}
/** The bar full, by the rift, its guardian out and killed. */
function clearDepth(s: State) {
  s.rift!.fill = RIFT.need; s.player.pos = { x: s.rift!.gate.x + 2.8, z: s.rift!.gate.z };
  if (!standable(zone(s.worldSeed), s.player.pos)) s.player.pos = { ...s.rift!.gate };
  return fell(s, 60 * 40, s => !!s.rift!.clear);
}

describe('Nether Rifts', () => {
  it('every zone has somewhere to step out, enough to fight close by, and a rift to find on open ground', () => {
    const thin: string[] = [];
    for (const k of ZONES) {
      const z = zone(zoneSeed(7, k));
      expect(guardianIn(k), k).toBeTruthy();
      for (const seed of [1, 2, 3]) {
        const sp = riftSpot(z, seed * 7919), way = route(z, sp.at, [sp.gate]);
        expect(standable(z, sp.at) && standable(z, sp.gate), k).toBe(true);
        expect(way, `${k}: a way to the rift`).toBeTruthy();
        expect(way!.d, k).toBeLessThan(RIFT.gate[1] * 1.5);
        expect(flat(sp.at, sp.gate), k).toBeGreaterThan(8);
        expect(Math.min(...z.camps.map(c => flat(c, sp.at))), k).toBeGreaterThan(9);
        if (sp.slots * RIFT.pack < RIFT.need) thin.push(`${k} ${sp.slots}`);
      }
    }
    expect(thin).toEqual([]);
  }, 120000);

  it('opens at 60, or at any level with the switch; never from out in the wild', () => {
    expect(riftOpen(atRift(59))).toBe(false);
    expect(enter(atRift(59)).state.rift).toBeUndefined();
    expect(enter(atRift(20), 'in', true).state.rift?.on).toBe(true);
    const s = atRift(); s.player.pos.x += 30;
    expect(enter(s).state.rift).toBeUndefined();
  });

  it('stands beside the Sanctum\'s door, not in it, clear of the city\'s buildings', () => {
    for (const seed of [5, 7, 99]) {
      const s = newGame(5, zoneSeed(seed, 'town'), { level: 60 }), at = riftAt(s)!, ps = zone(s.worldSeed).town!.pieces;
      expect(flat(at, doorOf(ps.find(q => q.kind.startsWith('t_sanctum'))!, 1.5))).toBeGreaterThan(5);
      expect(Math.min(...ps.map(q => flat(q, at) - (q.r || 0)))).toBeGreaterThan(1);
    }
  });

  it('takes you in among a zone\'s mobs at depth 1, its bar empty, the arrow leading nowhere yet', () => {
    const { state: s, events } = enter(atRift());
    expect(s.rift).toMatchObject({ depth: 1, fill: 0, on: true });
    expect(hereKind(s)).toBe(s.rift!.zone);
    expect(s.player.pos).toEqual(s.rift!.at);
    expect(events.map(e => e.type)).toEqual(['riftIn', 'flew']);
    expect(questWay(s)).toBeNull();
  });

  it('fills by the pack whatever its size, a rare worth more; full, the rift breaks open and the arrow leads to it', () => {
    expect(riftWorth('goblin', 6, false) * 6).toBe(RIFT.pack); expect(riftWorth('goblin', 3, false) * 3).toBe(RIFT.pack);
    expect(riftWorth('goblin', 1, true)).toBe(RIFT.rare); expect(riftWorth('stag', 1, false)).toBe(RIFT.passive);
    let { state: s } = enter(atRift());
    s = run(s, 5).s;
    const e = s.enemies.find(e => e.camp > 0 && !e.rare)!;
    s.player.pos = { x: e.pos.x + 1, z: e.pos.z };
    const one = fell(s, 60 * 10, s => s.rift!.fill > 0);
    expect(one.s.rift!.fill).toBeGreaterThan(0);
    s = one.s; s.rift!.fill = RIFT.need - 0.05;
    const more = s.enemies.find(e => e.camp > 0 && e.state !== 'dead')!; s.player.pos = { x: more.pos.x + 1, z: more.pos.z };
    const full = fell(s, 60 * 10, s => s.rift!.fill >= RIFT.need);
    expect(full.ev.some(e => e.type === 'riftOpens')).toBe(true);
    expect(questWay(full.s)!.target).toEqual(full.s.rift!.gate);
  });

  it('its guardian comes out as you near it; he\'s down, you step in and are a depth deeper in another zone', () => {
    let { state: s } = enter(atRift()); const first = s.rift!.zone;
    const done = clearDepth(s);
    expect(done.ev.some(e => e.type === 'bossRises')).toBe(true);
    expect(done.ev.some(e => e.type === 'riftClear')).toBe(true);
    s = done.s;
    // (On top of it as he falls: it doesn't carry you off till you've stepped back from it.)
    s.player.pos = { ...s.rift!.gate }; s.enemies = [];
    s = run(s, 30).s; expect(s.rift!.depth).toBe(1);
    s.player.pos = { ...s.rift!.at }; s = run(s, 1).s;
    s.player.pos = { ...s.rift!.gate }; s = run(s, 1).s;
    expect(s.rift).toMatchObject({ depth: 2, fill: 0, on: true }); expect(s.rift!.clear).toBeUndefined();
    expect(s.rift!.zone).not.toBe(first); expect(hereKind(s)).toBe(s.rift!.zone); expect(s.boss).toBeNull();
  });

  it('goes through zones without coming back to one, for as long as you like', () => {
    let { state: s } = enter(atRift()); const been = [s.rift!.zone];
    for (let n = 0; n < 24; n++) {
      Object.assign(s.rift!, { fill: RIFT.need, clear: true, armed: true }); s.player.pos = { ...s.rift!.gate };
      s = step(s, idle).state; been.push(s.rift!.zone);
    }
    expect(s.rift!.depth).toBe(25); expect(new Set(been).size).toBe(25);
  });

  it('home by the Hearthstone it waits as it is; back in, the same zone and bar; or from the first depth again', () => {
    let { state: s } = enter(atRift()); s.rift!.fill = 40; s.rift!.depth = 3; const k = s.rift!.zone;
    s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 999; });
    s = run(s, Math.ceil(5 / TICK), n => ({ hearth: n === 0 })).s;
    expect(hereKind(s)).toBe('town'); expect(s.rift).toMatchObject({ depth: 3, fill: 40 }); expect(s.rift!.on).toBeUndefined();
    s.player.pos = { ...riftAt(s)! };
    expect(enter(s).state.rift).toMatchObject({ depth: 3, fill: 40, zone: k, on: true });
    expect(enter(s, 'new').state.rift).toMatchObject({ depth: 1, fill: 0, on: true });
  });

  it('fallen, you run back from where you stepped out; the bar is kept and the guardian whole again', () => {
    let { state: s } = enter(atRift());
    s.rift!.fill = RIFT.need; s.player.pos = { x: s.rift!.gate.x + 3, z: s.rift!.gate.z };
    s = run(s, 60 * 2).s;
    const boss = () => s.enemies.find(e => e.id === s.boss)!;
    expect(boss()).toBeTruthy(); boss().hp = 5; s.player.hp = 0;
    s = run(s, 1).s; expect(s.phase).toBe('dead'); expect(boss().hp).toBe(boss().maxHp);
    s = run(s, 1, { release: true }).s;
    expect(flat(s.player.pos, s.rift!.at)).toBeLessThan(1); expect(s.rift!.fill).toBe(RIFT.need);
  });

  it('is carried over by an update, where you were in it', () => {
    let { state: s } = enter(atRift()); s.rift!.fill = 55; s.rift!.depth = 4;
    const back = carryOver(fresh(5, s.worldSeed, { level: 60, xp: 0, bounty: true }), JSON.parse(JSON.stringify(s)));
    expect(back.rift).toEqual(s.rift); expect(back.player.pos).toEqual(s.player.pos);
  });
  it('a pack of every kind is one the bar knows', () => { for (const t of Object.keys(ENEMIES) as (keyof typeof ENEMIES)[]) expect(riftWorth(t, packSize(t, 60), false)).toBeGreaterThan(0); });
});
