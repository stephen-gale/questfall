import { describe, expect, it } from 'vitest';
import { newGame as fresh, carryOver, flights, stockBoard, zoneQuests, hereKind, packSize, questWay, riftAt, riftOpen, step } from './sim';
import { riftBlow, riftHealth, riftSet, riftSpot, riftWorth } from './rifts';
import { idle, newGame, run } from './testkit';
import { ENEMIES, RIFT, TICK } from './tuning';
import { EPIC, EPIC_SETS, setTier, type Item } from './loot';
import { guardianIn } from './guardians';
import { rareNamed, rareType } from './rares';
import { doorOf } from './town';
import { route } from './nav';
import { ZONES, standable, zone, zoneSeed } from './world';
import { hasQuests, isRift, MAPS } from './maps';
import type { GameEvent, State } from './types';

const RIFTS = ZONES.filter(isRift);
const flat = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
/** A character of the city beside its rift. */
const atRift = (level = 60): State => { const s = newGame(5, zoneSeed(7, 'town'), { level }); const at = riftAt(s)!; s.player.pos = { ...at }; return s; };
const enter = (s: State, how: 'in' | number = 1, riftAny = false) => step(s, { ...idle, rift: how, riftAny });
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
/** The bar full, its guardian out and killed. */
function clearRift(s: State) {
  s.rift!.fill = RIFT.need;
  s = run(s, 1).s;
  const g = s.enemies.find(e => e.id === s.boss)!;
  for (const e of s.enemies) if (e !== g) e.hp = 0, e.state = 'dead';
  s.player.pos = { x: g.pos.x + 1.6, z: g.pos.z };
  return fell(s, 60 * 40, s => !!s.rift?.home);
}

describe('Nether Rifts', () => {
  it('are the dungeons and only them: every one with a guardian, somewhere to step out and enough to fight close by', () => {
    expect(RIFTS).toEqual(ZONES.filter(k => MAPS[k].dungeon && !MAPS[k].raid)); expect(RIFTS).toHaveLength(58);
    const thin: string[] = [];
    for (const k of RIFTS) {
      const z = zone(zoneSeed(7, k));
      expect(guardianIn(k), k).toBeTruthy();
      for (const seed of [1, 2, 3]) {
        const sp = riftSpot(z, seed * 7919);
        expect(standable(z, sp.at), k).toBe(true);
        expect(Math.min(...z.camps.map(c => flat(c, sp.at))), k).toBeGreaterThan(9);
        if (sp.slots * RIFT.pack < RIFT.need) thin.push(`${k} ${sp.slots}`);
      }
    }
    expect(thin).toEqual([]);
  }, 120000);

  it('no dungeon has a quest or a flight to it; every other zone has both', () => {
    const s = newGame(5, zoneSeed(7, 'town'), { level: 60 });
    for (const k of ZONES) { expect(zoneQuests(s, k).length > 0, k).toBe(!isRift(k)); expect(flights(s).includes(k), k).toBe(!isRift(k)); expect(hasQuests(k), k).toBe(!isRift(k)); }
    for (let n = 0; n < 60; n++) { s.givers = []; stockBoard(s); expect(s.givers.length).toBe(3); expect(s.givers.filter(g => isRift(g.where))).toEqual([]); }
  });

  it('holds its zone\'s rare elites, standing where their camp wakes', () => {
    let found = 0;
    for (let seed = 1; seed < 40 && !found; seed++) {
      const at = atRift(); at.seed = seed * 7919; let s = enter(at).state;
      const c = s.camps.find(c => c.rare);
      if (!c) continue;
      const d = zone(s.worldSeed).camps.find(d => d.id === c.id)!; s.player.pos = { x: d.x, z: d.z }; s.player.hp = s.player.maxHp = 1e6;
      s = run(s, 1).s; const e = s.enemies.find(e => e.rare && e.camp === c.id)!;
      expect(rareType(rareNamed(e.rare!)!)).toBe(e.type); found++;
    }
    expect(found).toBe(1);
  });

  it('opens at 60, or at any level with the switch; never from out in the wild', () => {
    expect(riftOpen(atRift(59))).toBe(false);
    expect(enter(atRift(59)).state.rift).toBeUndefined();
    expect(enter(atRift(20), 1, true).state.rift?.on).toBe(true);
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

  it('takes you in as hard as you picked, into a dungeon, its bar empty, the arrow on its nearest pack', () => {
    const { state: s, events } = enter(atRift(), 3);
    expect(s.rift).toMatchObject({ tier: 3, fill: 0, on: true });
    expect(hereKind(s)).toBe(s.rift!.zone); expect(isRift(s.rift!.zone)).toBe(true);
    expect(s.player.pos).toEqual(s.rift!.at);
    expect(events.map(e => e.type)).toEqual(['riftIn', 'flew']);
    const z = zone(s.worldSeed), near = questWay(s)!.target, d = (p: { x: number; z: number }) => route(z, s.player.pos, [p])?.d ?? Infinity;
    expect(z.camps.some(c => c.x === near.x && c.z === near.z)).toBe(true);
    expect(d(near)).toBeLessThanOrEqual(Math.min(...z.camps.filter(c => !c.boss).map(d)) + 20); // (a pack of beasts that leave you be may be nearer)
    expect(enter(atRift(), 999).state.rift!.tier).toBe(RIFT.tiers);
    expect(enter(atRift(), 'in').state.rift).toBeUndefined(); // (none to go on with)
  });

  it('fills by the pack whatever its size, a rare worth more; what you kill stays dead', () => {
    expect(riftWorth('goblin', 6, false) * 6).toBe(RIFT.pack); expect(riftWorth('goblin', 3, false) * 3).toBe(RIFT.pack);
    expect(riftWorth('goblin', 1, true)).toBe(RIFT.rare); expect(riftWorth('stag', 1, false)).toBe(RIFT.passive);
    let { state: s } = enter(atRift());
    s = run(s, 5).s;
    const e = s.enemies.find(e => e.camp > 0 && !e.rare)!;
    s.player.pos = { x: e.pos.x + 1, z: e.pos.z };
    s = fell(s, 60 * 10, s => s.rift!.fill > 0).s;
    expect(s.rift!.fill).toBeGreaterThan(0);
    const down = s.camps.flatMap(c => Object.values(c.down ?? {}));
    for (const d of down) expect(d).toBeGreaterThan(1e8);
  });

  it('comes to every dungeon before one again, and never the one just given up', () => {
    const s = atRift(); s.recent.rifts = RIFTS.slice(0, -1);
    expect(enter(s).state.rift!.zone).toBe(RIFTS[RIFTS.length - 1]);
    const done = clearRift(enter(s).state).s; expect(done.recent.rifts).toEqual([]); // (that was the last of them: round again)
    const one = clearRift(enter(atRift()).state); expect(one.s.recent.rifts).toEqual([one.s.rift!.zone]);
    expect(one.ev.find(e => e.type === 'riftClear')).toMatchObject({ zone: one.s.rift!.zone });
    for (let n = 0; n < 40; n++) { const t = atRift(); t.seed = n * 77; const a = enter(t).state.rift!; t.rift = { ...a, on: undefined }; expect(enter(t).state.rift!.zone).not.toBe(a.zone); }
  });

  it('the bar full, the guardian comes out near you wherever you are, the arrow on him', () => {
    for (const seed of [1, 2, 3, 4, 5, 6]) {
      const s0 = atRift(); s0.seed = seed * 991; let { state: s } = enter(s0);
      s.rift!.fill = RIFT.need;
      const r = run(s, 1); s = r.s;
      const g = s.enemies.find(e => e.id === s.boss)!;
      expect(g.type).toBe(guardianIn(s.rift!.zone)); expect(r.events.some(e => e.type === 'riftFull')).toBe(true);
      expect(flat(g.pos, s.player.pos), s.rift!.zone).toBeLessThan(RIFT.near[3] + 3); expect(flat(g.pos, s.player.pos), s.rift!.zone).toBeGreaterThan(3);
      expect(standable(zone(s.worldSeed), g.pos)).toBe(true);
      expect(questWay(s)!.target).toEqual(g.pos);
    }
  });

  it('ends when he falls: his loot, then a portal home', () => {
    const done = clearRift(enter(atRift(), 4).state); let s = done.s;
    expect(done.ev.find(e => e.type === 'riftClear')).toMatchObject({ clean: true });
    const fallen = atRift(); const f = enter(fallen, 4).state; f.rift!.fell = true; expect(clearRift(f).ev.find(e => e.type === 'riftClear')).not.toHaveProperty('clean');
    expect(done.ev.filter(e => e.type === 'drop' && (e as { item: Item }).item.rarity !== 'green').length).toBeGreaterThanOrEqual(2); // (two blues or better from IV)
    expect(questWay(s)!.target).toEqual(s.rift!.home);
    // (Home, the rift over, his loot with you.)
    s.enemies = []; s.player.pos = { ...s.rift!.at }; s = run(s, 1).s;
    s.player.pos = { ...s.rift!.home! }; const r = run(s, 1); s = r.s;
    expect(r.events.map(e => e.type)).toContain('riftHome');
    expect(hereKind(s)).toBe('town'); expect(s.rift).toBeUndefined(); expect(flat(s.player.pos, riftAt(s)!)).toBeLessThan(2);
    expect(s.loot).toEqual([]); expect(s.found.length).toBeGreaterThanOrEqual(2);
  });

  it('is harder a tier: more health and harder blows, and only in there', () => {
    const mobs = (tier: number) => { const s0 = atRift(); s0.seed = 77; let { state: s } = enter(s0, tier); s.rift!.fill = RIFT.need; s = run(s, 1).s; return s.enemies.find(e => e.id === s.boss)!.maxHp; };
    expect(mobs(5) / mobs(1)).toBeCloseTo(riftHealth(5), 1); expect(riftBlow(5)).toBeGreaterThan(3);
  });

  it('leaves pieces of Tier 0.5 from I to IX and of Tier 1 at X, never one you hold', () => {
    const drops = (tier: number, n: number, have = {}) => {
      const out: Item[] = [];
      for (let k = 0; k < n; k++) {
        const s0 = atRift(); s0.seed = k * 7919 + tier; s0.have = { ...have }; let { state: s } = enter(s0, tier); s.rift!.fill = RIFT.need; s = run(s, 1).s;
        const g = s.enemies.find(e => e.id === s.boss)!; s.enemies = [g]; g.state = 'chase'; g.t = 0; g.hp = 1; s.player.pos = { x: g.pos.x + 1.6, z: g.pos.z };
        out.push(...fell(s, 600, s => !!s.rift?.home).ev.flatMap(e => e.type === 'drop' ? [e.item] : []).filter(i => setTier(i)));
      }
      return out;
    };
    const one = drops(1, 40), nine = drops(9, 20), ten = drops(10, 20);
    expect(one.length).toBeGreaterThan(3); expect(one.length).toBeLessThan(20); expect(one.every(i => setTier(i) === 1)).toBe(true);
    expect(nine.length).toBeGreaterThan(3); expect(nine.every(i => setTier(i) === 1)).toBe(true);
    expect(ten.length).toBeGreaterThan(3); expect(ten.every(i => setTier(i) === 2)).toBe(true);
    const all = Object.fromEntries(Object.keys(EPIC_SETS.knight.pieces).map(k => [k, EPIC.bracket[1]]));
    expect(drops(1, 15, all)).toEqual([]); expect(drops(10, 15, all).length).toBeGreaterThan(1);
    expect([1, 10, 20, 30, 40].map(t => riftSet(t).set)).toEqual([1, 2, 3, 4, 5]);
  }, 60000);

  it('home by the Hearthstone it waits as it is; back in, the same dungeon and bar; or a new one', () => {
    let { state: s } = enter(atRift(), 6); s.rift!.fill = 40; const k = s.rift!.zone;
    s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 999; });
    s = run(s, Math.ceil(5 / TICK), n => ({ hearth: n === 0 })).s;
    expect(hereKind(s)).toBe('town'); expect(s.rift).toMatchObject({ tier: 6, fill: 40 }); expect(s.rift!.on).toBeUndefined();
    s.player.pos = { ...riftAt(s)! };
    expect(enter(s, 'in').state.rift).toMatchObject({ tier: 6, fill: 40, zone: k, on: true });
    expect(enter(s, 2).state.rift).toMatchObject({ tier: 2, fill: 0, on: true });
  });

  it('fallen, you run back from where you stepped out; the bar is kept and the guardian whole again', () => {
    let { state: s } = enter(atRift());
    s.rift!.fill = RIFT.need;
    s = run(s, 60 * 4).s;
    const boss = () => s.enemies.find(e => e.id === s.boss)!;
    expect(boss()).toBeTruthy(); boss().hp = 5; s.player.hp = 0;
    s = run(s, 1).s; expect(s.phase).toBe('dead'); expect(boss().hp).toBe(boss().maxHp);
    s = run(s, 1, { release: true }).s;
    expect(flat(s.player.pos, s.rift!.at)).toBeLessThan(1); expect(s.rift!.fill).toBe(RIFT.need);
  });

  it('is carried over by an update, where you were in it; one from before every rift was a dungeon is gone, as are quests held in one', () => {
    let { state: s } = enter(atRift(), 2); s.rift!.fill = 55;
    const over = (o: State) => carryOver(fresh(5, s.worldSeed, { level: 60, xp: 0, bounty: true }), JSON.parse(JSON.stringify(o)));
    const back = over(s);
    expect(back.rift).toEqual(s.rift); expect(back.player.pos).toEqual(s.player.pos);
    expect(over({ ...s, rift: { ...s.rift!, zone: 'westfall' } }).rift).toBeUndefined();
    const held = (status: 'taken' | 'done') => over({ ...s, rift: undefined, givers: [{ quest: s.givers[0]?.quest ?? 'chiefBoars', have: 0, status, at: 0, where: RIFTS[0], step: 1 }] }).givers.filter(g => isRift(g.where) && g.status === status);
    expect(held('taken')).toEqual([]); expect(held('done')).toHaveLength(1); // (one done already is still handed in)
  });
  it('a pack of every kind is one the bar knows', () => { for (const t of Object.keys(ENEMIES) as (keyof typeof ENEMIES)[]) expect(riftWorth(t, packSize(t, 60), false)).toBeGreaterThan(0); });
});
