import { barred } from './risen';
import { BOSS_EASE } from './bossEase';
import { armOf } from './bossLoot';
import { describe, expect, it } from 'vitest';
import { blowOf, mobHp, newGame as fresh, bossesUp, bountiesReady, tidyBounties, carryOver, flights, zoneQuests, hereKind, packSize, questWay, stoneAt, step } from './sim';
import { questsFor } from './maps/pact';
import { ORDER, ROAD, roadOf, stepBefore, riftBlow, riftHealth, bossRoom, riftSpot, riftWorth, roadReached, sparePacks, stepOf, stepTier, stepOpen, stepsOpen } from './rifts';
import { idle, newGame, run } from './testkit';
import { mods } from './talents';
import { DEEP, ENEMIES, PASSIVE, RIFT, RIFT_LOOT, SHOOTERS, SHOT, TICK, TOUGH, between } from './tuning';
import { EPIC, pieceKey, isSetPiece, setTier, SETS, LOOT, usable, type Item } from './loot';
import { guardianIn } from './guardians';
import { rareNamed, rareType, ZONE_RARES } from './rares';
import { route } from './nav';
import { ZONES, collide, standable, zone, zoneSeed } from './world';
import { otherSide, seedFor, type Faction } from './sides';
import { alongOf, hasQuests, isRift, MAPS } from './maps';
import type { Enemy, GameEvent, State } from './types';
import type { ZoneKind } from './world';

const RIFTS = ZONES.filter(isRift);
/** Whether a set before its own has no place yet (the Ruby Sanctum's, till Ulduar's in). */
const waits = (k: string) => { const set = ORDER.findIndex(ps => ps.includes(k)); return ORDER.slice(0, Math.max(0, set)).some(ps => !ps.some(p => (ZONES as string[]).includes(p))); };
const flat = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
/** A character of the city beside its Meeting Stone, all that its level allows open to it. */
const atStone = (level = 60): State => { const s = newGame(5, zoneSeed(7, 'town'), { level }); s.player.pos = { ...stoneAt(s)! }; s.recent.road = ROAD[ROAD.length - 1].id; return s; };
const dungeon = (s: State, id: string, riftAny = false) => step(s, { ...idle, rift: { id }, riftAny });
const enter = (s: State, how = 'moltencore', riftAny = false) => how === 'in' ? step(s, { ...idle, rift: 'in' }) : dungeon(s, how, riftAny);
/** What a rift's guardian leaves, `n` times over: a set's pieces only. */
function sets(go: () => State, n: number, mind = (_: State) => {}) {
  const out: Item[] = [];
  for (let k = 0; k < n; k++) {
    const s0 = go(); s0.seed = Math.imul(k + 1, 0x9e3779b1) | 0; mind(s0);
    const at = s0.rift; let s = s0; s.rift = at; s = run(s, 1).s;
    const g = s.enemies.find(e => e.id === s.boss)!; s.enemies = [g]; g.state = 'chase'; g.t = 0; g.hp = 1; s.player.pos = { x: g.pos.x + 1.6, z: g.pos.z };
    out.push(...fell(s, 1800, s => !!s.rift?.home).ev.flatMap(e => e.type === 'drop' ? [e.item] : []));
  }
  return out;
}
/** Kill everything after you (and never fall), standing where you are. */
function fell(s: State, ticks: number, ok = (_: State) => false) {
  const ev: GameEvent[] = [];
  for (let k = 0; k < ticks && !ok(s); k++) {
    s.player.hp = s.player.maxHp = 1e6; // (however hard one blow lands on a knight with no gear)
    for (const e of s.enemies) if (e.state !== 'dead') { e.hp = Math.min(e.hp, 1); }
    const r = step(s, { ...idle, strike: k % 20 === 0 }); s = r.state; ev.push(...r.events);
  }
  return { s, ev };
}
/** Straight to its boss, and he's killed. */
function clearRift(s: State) {
  s = run(s, 1).s;
  const g = s.enemies.find(e => e.id === s.boss)!;
  for (const e of s.enemies) if (e !== g) e.hp = 0, e.state = 'dead';
  s.player.pos = { x: g.pos.x + 1.6, z: g.pos.z };
  return fell(s, 60 * 40, s => !!s.rift?.home);
}

describe('the dungeons and raids', () => {
  it('are one road in WoW\'s order: the levelling dungeons, then each set\'s, harder a step at a time', () => {
    expect(new Set(ROAD.map(st => st.id)).size).toBe(ROAD.length); expect([...new Set(ROAD.map(st => st.zone))].sort()).toEqual(RIFTS.filter(k => !waits(k)).sort());
    const early = ROAD.filter(st => st.set === null); expect(early).toHaveLength(17); expect(ROAD.slice(0, 17)).toEqual(early); // (a new raid not in ORDER would come out here)
    for (let i = 1; i < ROAD.length; i++) { expect(ROAD[i].level, ROAD[i].id).toBeGreaterThanOrEqual(ROAD[i - 1].level); expect(ROAD[i].hard, ROAD[i].id).toBeGreaterThanOrEqual(ROAD[i - 1].hard); expect(ROAD[i].set ?? -1).toBeGreaterThanOrEqual(ROAD[i - 1].set ?? -1); }
    // (The late nine twice over, each to be picked for itself: Steve, "Tier 0 and tier 0.5 need to be selections".)
    for (const k of ORDER[0]) { expect(stepOf(k)).toMatchObject({ zone: k, set: 0, hard: 1 }); expect(stepOf(`${k}+`)).toMatchObject({ zone: k, set: 1, level: 60 }); expect(stepOf(`${k}+`)!.hard).toBeGreaterThan(1); }
    expect(['moltencore', 'onyxiaslair', 'zulgurub', 'naxxramas', 'ramparts', 'sunwell', 'naxxramas+'].map(id => stepOf(id)!.set)).toEqual([2, 3, 4, 5, 6, 8, 9]);
  });

  it('each opens once the one before is beaten, and at its level; one from before the road keeps what it had', () => {
    const open = (level: number, rifts: string[], id: string, road?: string, side: Faction = 'horde') => stepOpen(level, { rifts, road }, id, side);
    expect(open(12, [], 'ragefire')).toBe(false); expect(open(13, [], 'ragefire')).toBe(true); expect(open(60, [], 'wailingcaverns')).toBe(false);
    expect(open(16, ['ragefire'], 'wailingcaverns')).toBe(false); expect(open(17, ['ragefire'], 'wailingcaverns')).toBe(true);
    expect(open(60, ['stratholmedead'], 'blackrockdepths+')).toBe(true); expect(open(59, ['stratholmedead'], 'blackrockdepths+')).toBe(false); expect(open(60, ['stratholmedead+'], 'moltencore')).toBe(true);
    expect(open(60, ['moltencore'], 'moltencore')).toBe(true); expect(open(60, [], 'nowhere')).toBe(false);
    expect(stepsOpen(17, { rifts: [] }, 'horde')).toBe(1); expect(stepsOpen(17, { rifts: ['ragefire'] }, 'horde')).toBe(2);
    // (Before it: by level, and by the hardest rift.)
    expect(roadReached(1)).toBe(''); expect(ROAD.filter(st => open(30, [], st.id, roadReached(30))).length).toBe(roadOf('horde').filter(st => st.level <= 30).length);
    expect(roadReached(60)).toBe('stratholmedead'); expect(open(60, [], 'crypt', roadReached(60))).toBe(true); expect(open(60, [], 'blackrockdepths+', roadReached(60))).toBe(false);
    expect(roadReached(60, 1)).toBe('moltencore'); expect(stepOf(roadReached(60, 32))!.zone).toBe('naxxramas');
  });

  it('each side\'s capital has its own, closed to the other, and the road goes on without it (Steve 2026-12-28)', () => {
    for (const [side, shut] of [['alliance', 'ragefire'], ['horde', 'stockade']] as const) {
      const road = roadOf(side); expect(ROAD.filter(st => !road.includes(st)).map(st => st.id)).toEqual([shut]);
      expect(stepOpen(60, { rifts: ROAD.map(st => st.id), road: ROAD[ROAD.length - 1].id }, shut, side)).toBe(false);
      road.forEach((st, i) => { expect(stepOpen(60, { rifts: i ? [road[i - 1].id] : [] }, st.id, side), st.id).toBe(true); if (i) expect(stepOpen(60, { rifts: [] }, st.id, side), st.id).toBe(false); });
      const s = newGame(5, zoneSeed(seedFor(7, side), 'town'), { level: 60 }); s.player.pos = { ...stoneAt(s)! }; expect(dungeon(s, shut, true).state.rift).toBeUndefined();
      const theirs = newGame(5, zoneSeed(seedFor(7, otherSide(side)), 'town'), { level: 60 }); theirs.player.pos = { ...stoneAt(theirs)! }; const r = dungeon(theirs, shut, true).state; expect(r.rift?.on).toBe(true);
      expect(carryOver(newGame(5, zoneSeed(seedFor(7, side), 'town'), { level: 60 }), r).rift).toBeUndefined(); // (left in one from before)
    }
    expect(stepBefore('gnomeregan', 'horde')?.zone).not.toBe('stockade'); expect(stepOpen(17, {}, 'wailingcaverns', 'alliance')).toBe(true);
  });

  it('an ordinary mob in any of them is stronger than its kind out in the zones (Steve 2026-12-29)', () => {
    const base = newGame(5, zoneSeed(7, 'westfall'), { level: 60 });
    for (const st of ROAD) for (const cls of ['knight', 'druid'] as const) {
      const at = (k: ZoneKind): State => ({ ...base, worldSeed: zoneSeed(7, k), level: st.level, cls }), out = at('westfall'), deep = at(st.zone); deep.rift = { id: st.id, zone: st.zone, at: { x: 0, z: 0 }, face: 0, on: true };
      for (const type of ['wolf', 'goblin', 'orc', 'ogre', 'skelmage'] as const) for (const more of [{}, { rare: 'x' }]) {
        const e = { type, level: st.level, camp: 1, ...more } as Enemy;
        expect(mobHp(deep, type, st.level) / mobHp(out, type, st.level), `${st.id} ${type}`).toBeGreaterThan(DEEP.hp - 0.01);
        expect(blowOf(deep, e) / blowOf(out, e), `${st.id} ${type}`).toBeGreaterThan(DEEP.blow - 0.01);
        expect(blowOf(deep, e, true) * SHOT.deep / blowOf(out, e, true), `${st.id} ${type}'s shot`).toBeGreaterThan(DEEP.blow - 0.01);
      }
    }
    expect(Math.min(DEEP.hp, DEEP.blow)).toBeGreaterThan(1);
  }, 30000);

  it('you go into the one you pick, if it\'s open to you', () => {
    const s0 = (level: number) => { const s = atStone(level); delete s.recent.road; return s; };
    expect(dungeon(s0(12), 'wailingcaverns').state.rift).toBeUndefined(); expect(dungeon(s0(20), 'cave').state.rift).toBeUndefined(); expect(dungeon(s0(12), 'sunwell', true).state.rift?.on).toBe(true);
    const from = s0(20); from.recent.rifts = ['cave']; const r = dungeon(from, 'wailingcaverns'); let s = r.state;
    expect(s.rift).toMatchObject({ id: 'wailingcaverns', zone: 'wailingcaverns', on: true }); expect(hereKind(s)).toBe('wailingcaverns');
    const hp = (id: string) => { let s = dungeon(atStone(), id).state; s.seed = 9; s = run(s, 1).s; return s.enemies.find(e => e.id === s.boss)!.maxHp; };
    expect(hp('stratholmedead+') / hp('stratholmedead')).toBeCloseTo(riftHealth(stepOf('stratholmedead+')!.hard) * BOSS_EASE['stratholmedead+'] * between(TOUGH.boss, stepOf('stratholmedead+')!.hard) / between(TOUGH.boss, 1), 1);
    // (Home beside the stone; a rare or an epic, a tick on the list, the next one open.)
    const done = clearRift(s); s = done.s; expect(s.recent.rifts).toEqual(['cave', 'wailingcaverns']); expect(done.ev.find(e => e.type === 'riftClear')).toMatchObject({ id: 'wailingcaverns' });
    expect(done.ev.some(e => e.type === 'drop' && (e.item.rarity === 'blue' || e.item.rarity === 'epic'))).toBe(true); expect(stepOpen(20, s.recent, ROAD[2].id, 'alliance')).toBe(true);
    s.enemies = []; s.player.pos = { ...s.rift!.at }; s = run(s, 1).s; s.player.pos = { ...s.rift!.home! }; s = run(s, 1).s;
    expect(hereKind(s)).toBe('town'); expect(flat(s.player.pos, stoneAt(s)!)).toBeLessThan(5);
    const away = atStone(); away.player.pos.x += 30; expect(enter(away).state.rift).toBeUndefined();
  });

  it('the Meeting Stone stands on its own in the middle of the square, where the streets meet, open all round', () => {
    for (const seed of [5, 7, 99]) {
      const s = newGame(5, zoneSeed(seed, 'town'), { level: 60 }), at = stoneAt(s)!, z = zone(s.worldSeed), t = z.town!, solid = t.pieces.filter(q => q.r > 0 && q.kind !== 't_meeting_stone' && q.kind !== '_wall');
      expect(at.x).toBeCloseTo(t.gates[0].at.x); expect(Math.min(...solid.map(q => flat(q, at) - q.r))).toBeGreaterThan(7);
      for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; const p = { x: at.x + Math.sin(a) * 3.8, z: at.z + Math.cos(a) * 3.8 }, v = { ...p }; collide(s.worldSeed, v, 0.45); expect(flat(v, p), `${seed} ${k}`).toBeLessThan(0.1); } // (3.8: where a dungeon's portal home leaves you)
      expect(route(z, t.flight.land, [{ x: at.x, z: at.z + 3.8 }])).toBeTruthy();
    }
  });

  it('are the dungeons and raids and only them: every one with a guardian, its way in, a walk to the boss\'s room, and enough to fight', () => {
    expect(RIFTS).toEqual(ZONES.filter(k => MAPS[k].dungeon)); expect(RIFTS.length).toBeGreaterThanOrEqual(74);
    const thin: string[] = [];
    for (const k of RIFTS) {
      const z = zone(zoneSeed(7, k));
      expect(guardianIn(k), k).toBeTruthy();
      const sp = riftSpot(z), room = bossRoom(z);
      expect(standable(z, sp.at), k).toBe(true); expect(flat(sp.at, z.flight.land), k).toBeLessThan(RIFT.inside);
      expect(Math.min(...z.camps.map(c => flat(c, sp.at))), k).toBeGreaterThan(9);
      expect(route(z, sp.at, [room]), k).toBeTruthy(); expect(flat(sp.at, room), k).toBeGreaterThan(60); // (the boss's room is a walk away)
      // (Every stretch of the way in has a pack by it, but at its ends and by a raid's other bosses.)
      const spare = sparePacks(z), way = route(z, sp.at, [room])!.way, packs = z.camps.filter(c => !spare.has(c.id));
      const over = (p: { x: number; z: number }) => !!z.bridges?.some(b => { const { t, s } = alongOf(b, p.x, p.z); return Math.abs(t) < b.long / 2 && Math.abs(s) < b.wide; }); // (a bridge is kept clear: Serpentshrine's last is 88 m)
      let bare = 0, most = 0; way.forEach((p, n) => { bare = packs.some(c => flat(c, p) < RIFT.beside) ? 0 : bare + (n && !over(p) ? flat(p, way[n - 1]) : 0); most = Math.max(most, bare); });
      const long = way.reduce((n, p, k) => n + (k ? flat(p, way[k - 1]) : 0), 0);
      if (most > Math.max(RIFT.bare * 2, long / RIFT.packs[0] * 1.6)) thin.push(`${k} ${most.toFixed(0)} m`);
    }
    expect(thin).toEqual([]);
  }, 120000);

  it('has no more packs along the way to the last boss than RIFT.packs, and leaves every rare a camp', () => {
    let some = 0;
    for (const k of RIFTS) {
      const z = zone(zoneSeed(7, k)), spare = sparePacks(z), way = route(z, riftSpot(z).at, [bossRoom(z)])!.way; some += spare.size;
      const on = z.camps.filter(c => !c.boss && !spare.has(c.id) && c.enemies.some(t => !PASSIVE.includes(t)) && way.some(p => flat(p, c) < RIFT.beside));
      expect(on.length, k).toBeLessThanOrEqual((MAPS[k].bosses?.length ?? 0) > 2 ? RIFT.packs[1] : RIFT.packs[0]);
      expect(z.camps.some(c => c.boss && spare.has(c.id)), k).toBe(false);
      for (const r of ZONE_RARES[k] ?? []) if (z.camps.some(c => !c.boss && c.enemies.includes(r.of))) expect(z.camps.some(c => !c.boss && !spare.has(c.id) && c.enemies.includes(r.of)), `${k} ${r.name}`).toBe(true);
    }
    expect(some).toBeGreaterThan(200);
    const s = enter(atStone(), 'utgardekeep').state, left = sparePacks(zone(s.worldSeed)); expect(left.size).toBeGreaterThan(20); expect(s.camps.filter(c => c.status === 'cleared').length).toBe(left.size);
  }, 120000);
  it('no dungeon or raid has a quest or a flight to it; every other zone has a flight, and quests where his side has a town', () => {
    const s = newGame(5, zoneSeed(7, 'town'), { level: 60 });
    for (const k of ZONES.filter(k => !barred(k))) { expect(zoneQuests(s, k).length > 0, k).toBe(!isRift(k) && questsFor(k, 'alliance')); expect(flights(s).includes(k), k).toBe(!isRift(k) && questsFor(k, 'alliance')); expect(hasQuests(k), k).toBe(!isRift(k)); }
  });

  it('holds its zone\'s rare elites, standing where their camp wakes', () => {
    let found = 0;
    for (let seed = 1; seed < 40 && !found; seed++) {
      const at = atStone(); at.seed = seed * 7919; let s = dungeon(at, roadOf('alliance')[seed % 25].id).state;
      const c = s.camps.find(c => c.rare);
      if (!c) continue;
      const d = zone(s.worldSeed).camps.find(d => d.id === c.id)!; s.player.pos = { x: d.x, z: d.z }; s.player.hp = s.player.maxHp = 1e6;
      s = run(s, 1).s; const e = s.enemies.find(e => e.rare && e.camp === c.id)!;
      expect(rareType(rareNamed(e.rare!)!)).toBe(e.type); found++;
    }
    expect(found).toBe(1);
  });

  it('steps you in at its way in, its bosses in their rooms already, the arrow on one of them', () => {
    const { state: s, events } = enter(atStone(), 'ramparts');
    expect(s.rift).toMatchObject({ id: 'ramparts', on: true });
    expect(hereKind(s)).toBe(s.rift!.zone); expect(isRift(s.rift!.zone)).toBe(true);
    expect(s.player.pos).toEqual(s.rift!.at);
    expect(events.map(e => e.type)).toEqual(['riftIn', 'flew']);
    expect(s.boss).toBeNull(); const at = questWay(s)!.target; expect([bossRoom(zone(s.worldSeed)), ...zone(s.worldSeed).camps.filter(c => c.boss)].some(c => Math.hypot(c.x - at.x, c.z - at.z) < 1)).toBe(true);
    expect(enter(atStone(), 'in').state.rift).toBeUndefined(); // (none to go on with)
  });

  it('in a raid the arrow goes boss to boss, the last one last; one you go on past is left be (Steve 2026-12-24)', () => {
    let s = enter(atStone()).state;
    const z = zone(s.worldSeed), last = guardianIn('moltencore'), side = z.camps.filter(c => c.boss && c.enemies[0] !== last), met = new Set<number>();
    const d = (p: { x: number; z: number }) => route(z, s.player.pos, [p])?.d ?? Infinity;
    expect(side.length).toBe(MAPS.moltencore.bosses!.length - 1);
    { let f = structuredClone(s); const c = side.find(c => flat(c, questWay(f)!.target) < 0.01)!, far = side.find(o => flat(o, c) > 60)!;
      const by = (p: { x: number; z: number }) => { f.player.hp = f.player.maxHp = 1e6; f.enemies = []; f.player.pos = { x: p.x + 3, z: p.z }; f = run(f, 31).s; };
      by(c); by(far); f.player.pos = { x: c.x + 50, z: c.z }; expect(f.rift!.left).toContain(c.id); by(c); expect(f.rift!.left).not.toContain(c.id); }
    for (let n = 0; n < side.length; n++) {
      const to = questWay(s)!.target, c = side.find(c => !met.has(c.id) && flat(c, to) < 0.01)!;
      expect(c, `${n}`).toBeTruthy(); met.add(c.id);
      expect(d(c)).toBeLessThanOrEqual(Math.min(...side.filter(c => !met.has(c.id)).map(d)) + 1);
      s.player.pos = { x: c.x + 3, z: c.z }; s.player.hp = s.player.maxHp = 1e6; s = run(s, 1).s;
      const b = s.enemies.find(e => e.camp === c.id && e.slot === 0)!;
      b.pos = { x: c.x + 1, z: c.z }; expect(questWay(s)!.target).toEqual(b.pos); // (where he is, not where he stood)
      s.enemies = [b]; b.state = 'chase'; b.hp = 1;
      s = fell(s, 600, s => s.camps.find(o => o.id === c.id)!.down?.[0] !== undefined).s; s.enemies = [];
    }
    expect(questWay(s)!.target).toEqual(bossRoom(z));
  });

  it('its bosses besides the last are marked on the maps till they\'re down, in dungeons and raids alike (Steve 2026-12-29)', () => {
    expect(bossesUp(newGame(5, zoneSeed(7, 'westfall')))).toEqual([]);
    for (const k of ['blackrockdepths', 'moltencore', 'utgardekeep', 'icecrowncitadel'] as const) { // (that every place's bosses are camps of theirs: maps.test.ts)
      const s = atStone(); s.rift = { id: k, zone: k, ...riftSpot(zone(zoneSeed(7, k))) };
      const f = enter(s, 'in').state, rooms = zone(f.worldSeed).camps.filter(c => c.boss && c.enemies[0] !== guardianIn(k)), up = bossesUp(f);
      expect(up.map(b => b.type).sort(), k).toEqual(rooms.map(c => c.enemies[0]).sort());
      expect(up.length, k).toBeGreaterThan(0);
      const c = f.camps.find(c => c.id === up[0].camp)!; c.status = 'cleared'; c.down = { 0: RIFT.gone };
      expect(bossesUp(f).length, k).toBe(up.length - 1);
    }
  });
  it('earns its faction the same by the pack whatever its size, a rare more; what you kill stays dead', () => {
    expect(riftWorth('goblin', 6, false) * 6).toBe(RIFT.pack); expect(riftWorth('goblin', 3, false) * 3).toBe(RIFT.pack);
    expect(riftWorth('goblin', 1, true)).toBe(RIFT.rare); expect(riftWorth('stag', 1, false)).toBe(RIFT.passive);
    expect(riftWorth('goblin', 1, false, 'moltencore')).toBe(RIFT.pack * RIFT.raid); expect(riftWorth(guardianIn('gruulslair')!, 1, false, 'gruulslair')).toBe(RIFT.boss);
    let { state: s } = enter(atStone());
    { const spare = sparePacks(zone(s.worldSeed)), c = zone(s.worldSeed).camps.find(c => !c.boss && !spare.has(c.id) && c.enemies.some(t => !PASSIVE.includes(t)))!; s.player.pos = { x: c.x + 3, z: c.z }; }
    s = run(s, 5).s;
    const e = s.enemies.find(e => e.camp > 0 && !e.rare && s.camps.some(c => c.id === e.camp))!;
    s.player.pos = { x: e.pos.x + 1, z: e.pos.z };
    s = fell(s, 60 * 10, s => s.camps.some(c => Object.keys(c.down ?? {}).length > 0)).s;
    const down = s.camps.flatMap(c => Object.values(c.down ?? {}));
    for (const d of down) expect(d).toBeGreaterThan(1e8);
    expect(down.length).toBeGreaterThan(0);
  });

  it('its boss stands in his own room from the start and waits there, the arrow on him (Steve 2026-12-25)', () => {
    for (const k of ['moltencore', 'onyxiaslair', 'ahnruins', 'ramparts', 'violethold', 'hallsofreflection', 'nexus']) {
      let { state: s } = enter(atStone(), k); const room = bossRoom(zone(s.worldSeed));
      s.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; }); s.enemies = [];
      const r = run(s, 1); s = r.s;
      const g = s.enemies.find(e => e.id === s.boss)!;
      expect(g.type).toBe(guardianIn(s.rift!.zone));
      expect(flat(g.pos, room), k).toBeLessThan(6); expect(standable(zone(s.worldSeed), g.pos)).toBe(true);
      s = run(s, 60 * 5).s; const b = s.enemies.find(e => e.id === s.boss)!;
      expect(b.state, k).toBe('idle'); expect(questWay(s)!.target).toEqual(b.pos);
    }
  });

  it('ends when he falls: his loot, then a portal home', () => {
    const done = clearRift(enter(atStone()).state); let s = done.s;
    expect(done.ev.find(e => e.type === 'riftClear')).toMatchObject({ clean: true });
    const fallen = atStone(); const f = enter(fallen).state; f.rift!.fell = true; expect(clearRift(f).ev.find(e => e.type === 'riftClear')).not.toHaveProperty('clean');
    expect(done.ev.filter(e => e.type === 'drop' && (e as { item: Item }).item.rarity !== 'green').length).toBeGreaterThanOrEqual(1); // (the piece of its set)
    expect(questWay(s)!.target).toEqual(s.rift!.home);
    // (Home, the rift over, his loot with you.)
    s.enemies = []; s.player.pos = { ...s.rift!.at }; s = run(s, 1).s;
    s.player.pos = { ...s.rift!.home! }; const r = run(s, 1); s = r.s;
    expect(r.events.map(e => e.type)).toContain('riftHome');
    expect(hereKind(s)).toBe('town'); expect(s.rift!.on).toBeUndefined(); expect(flat(s.player.pos, stoneAt(s)!)).toBeLessThan(4);
    // (Back in, he's still down, the portal still there; reset, he stands again.)
    const id = s.rift!.id, at = structuredClone(s); at.player.pos = { ...stoneAt(at)! }; const back = run(enter(at, id).state, 5).s; expect(back.rift!.home).toBeTruthy(); expect(back.boss).toBeNull();
    const anew = run(step(at, { ...idle, rift: { id, reset: true } }).state, 5).s; expect(anew.rift!.home).toBeUndefined(); expect(anew.boss).not.toBeNull();
    expect(s.loot).toEqual([]); expect(s.found.length).toBeGreaterThanOrEqual(1);
  });

  it('is harder a set: more health and harder blows', () => {
    const boss = (id: string) => { const s0 = atStone(); s0.seed = 77; let { state: s } = enter(s0, id); s = run(s, 1).s; return s.enemies.find(e => e.id === s.boss)!.maxHp; };
    expect(boss('naxxramas+') / boss('naxxramas')).toBeCloseTo(riftHealth(stepOf('naxxramas+')!.hard) / riftHealth(40) * BOSS_EASE['naxxramas+'] / BOSS_EASE.naxxramas * between(TOUGH.boss, stepOf('naxxramas+')!.hard) / between(TOUGH.boss, 40), 1); expect(riftBlow(10)).toBeGreaterThan(3);
  });

  it('its last boss always leaves the piece that\'s his in WoW, had already or not, and a token; one with none, no piece (Steve 2026-12-29: "Do they drop from the right sub bosses?")', () => {
    const looks = ORDER.flatMap((_, t) => Object.keys(SETS[t].knight.pieces).map(k => pieceKey(k, t as never)));
    for (const [level, id, set, kind] of [[58, 'crypt', 0, 'head'], [60, 'stratholmedead+', 1, 'legs'], [60, 'moltencore', 3, 'legs'], [60, 'onyxiaslair', 3, 'head'], [60, 'blackwinglair', 3, 'chest'], [60, 'blackrockdepths', null, null]] as const) {
      const got = sets(() => dungeon(atStone(level), id).state, 3, s => { for (const c of s.camps) c.status = 'cleared'; s.looks = [...looks]; }).filter(isSetPiece);
      expect(got.map(i => [setTier(i), i.kind]), id).toEqual(set === null ? [] : Array(3).fill([set, kind]));
    }
    // (No set there: a rare, now and then an epic; at 60 a piece of the set, the token and a piece of none.)
    const low = sets(() => dungeon(atStone(20), 'wailingcaverns').state, 30, s => { for (const c of s.camps) c.status = 'cleared'; }), epics = low.filter(i => i.rarity === 'epic').length;
    expect(low.length).toBe(30); expect(low.filter(i => i.rarity === 'blue').length).toBe(30 - epics); expect(epics).toBeGreaterThan(0); expect(epics).toBeLessThan(15);
    for (const id of ['crypt', 'crypt+', 'moltencore']) {
      const left = sets(() => dungeon(atStone(), id).state, 3, s => { for (const c of s.camps) c.status = 'cleared'; }).filter(i => i.rarity === 'epic' || isSetPiece(i) || armOf(i));
      expect(left.filter(i => isSetPiece(i)).length, id).toBe(3); expect(left.filter(i => !isSetPiece(i)).length, id).toBe(3);
    }
    const done = clearRift(enter(atStone(), 'crypt+').state); expect(done.ev.filter(e => e.type === 'token')).toMatchObject([{ set: 1, n: 1 }]); expect(done.s.recent.tokens).toEqual({ 1: 1 });
    expect(clearRift(dungeon(atStone(), 'wailingcaverns').state).s.recent.tokens).toBeUndefined();
  }, 120000);

  it('leaves the Death Knight two pieces of no set where he has none, one as good as a set\'s, and no token; from Tier 7 his own (Steve 2026-12-25)', () => {
    const his = (id: string) => { const s = newGame(5, zoneSeed(7, 'town'), { level: 60, cls: 'dreadknight' }); s.player.pos = { ...stoneAt(s)! }; s.recent.road = ROAD[ROAD.length - 1].id; return dungeon(s, id).state; };
    const points = (i: Item) => Object.values(i.stats).reduce((n, v) => n + v!, 0) / (LOOT.weight[i.kind] ?? 1);
    for (const [id, set] of [['crypt', 0], ['moltencore', 2], ['sunwell', 8]] as const) {
      const left = sets(() => his(id), 4, s => { for (const c of s.camps) c.status = 'cleared'; }).filter(i => i.rarity === 'epic' || armOf(i));
      expect(left.length, id).toBe(8); expect(left.some(i => isSetPiece(i)), id).toBe(false); expect(left.every(i => usable('dreadknight', i)), id).toBe(true);
      if (set) expect(left.filter(i => points(i) > LOOT.budget(50) * EPIC.budget[set] * 0.9).length, id).toBeGreaterThanOrEqual(4);
    }
    expect(clearRift(his('moltencore')).s.recent.tokens).toBeUndefined();
    expect(sets(() => his('naxxramas+'), 3).filter(i => setTier(i) === 9).length).toBe(3); expect(clearRift(his('naxxramas+')).s.recent.tokens).toEqual({ 9: 1 });
    expect(['crypt', 'crypt+', 'moltencore', 'naxxramas+', 'ragefire'].map(id => stepTier(stepOf(id)!, 'dreadknight'))).toEqual([null, 'Harder', null, 'Tier 7', null]); expect(stepTier(stepOf('crypt+')!, 'mage')).toBe('Tier 0.5');
  }, 120000);
  it('trades tokens for the piece you choose, at the Meeting Stone', () => {
    const go = (n: number, more = {}, off = 0) => { const s = atStone(); s.recent.tokens = { 2: n }; s.player.pos.x += off; return step(s, { ...idle, trade: { set: 2, kind: 'head' }, bagRoom: 3, ...more }); };
    const r = go(RIFT_LOOT.price + 1); expect(r.state.recent.tokens).toEqual({ 2: 1 });
    const it = r.events.find(e => e.type === 'pickup') as { item: Item }; expect([setTier(it.item), it.item.kind]).toEqual([2, 'head']);
    for (const no of [go(RIFT_LOOT.price - 1), go(9, { bagRoom: 0 }), go(9, {}, 40), go(9, { trade: { set: 2, kind: 'junk' } })]) expect(no.events.some(e => e.type === 'pickup')).toBe(false);
  });

  it('a raid\'s other bosses wait in their rooms and leave an epic of no set, no token (Steve 2026-12-24)', () => {
    let s = enter(atStone()).state; const z = zone(s.worldSeed), rooms = z.camps.filter(c => c.boss), last = guardianIn('moltencore');
    expect(rooms.length).toBeGreaterThan(5);
    const c = rooms.find(c => c.enemies[0] !== last)!; s.player.hp = s.player.maxHp = 1e6; s.player.pos = { x: c.x, z: c.z + 2 }; s = run(s, 2).s;
    const b = s.enemies.find(e => e.camp === c.id && e.type === c.enemies[0])!; expect(b).toBeTruthy();
    s.enemies = [b]; b.state = 'chase'; b.hp = 1; s.player.pos = { x: b.pos.x + 1.6, z: b.pos.z }; s = fell(s, 600, s => s.camps.find(o => o.id === c.id)!.down?.[0] !== undefined).s;
    expect(s.rift!.home).toBeUndefined(); expect(s.recent.tokens).toBeUndefined();
    const left = [...s.loot.map(l => l.item), ...s.found, ...s.enemies.flatMap(e => e.items ?? [])].filter(i => i.rarity === 'epic'); expect(left.length).toBe(1); expect(isSetPiece(left[0])).toBe(false);
  });

  it('home by the Hearthstone it waits as you left it, the dead still dead; or a new one', () => {
    let { state: s } = enter(atStone()); const k = s.rift!.zone, c = s.camps.find(c => c.status === 'dormant')!;
    s.enemies = []; s.rift!.slain = { [c.id]: { 0: -1 } };
    s.camps.forEach(o => { if (o !== c && o.status !== 'cleared') { o.status = 'cleared'; o.timer = 999; } });
    s = run(s, Math.ceil(5 / TICK), n => ({ hearth: n === 0 })).s;
    expect(hereKind(s)).toBe('town'); expect(s.rift).toMatchObject({ id: 'moltencore' }); expect(s.rift!.on).toBeUndefined();
    s.player.pos = { ...stoneAt(s)! };
    const back = enter(s, 'in').state; expect(back.rift).toMatchObject({ id: 'moltencore', zone: k, on: true }); expect(back.camps.find(o => o.id === c.id)!.down![0]).toBeGreaterThan(1e8);
    const other = enter(s, 'crypt+').state; expect(other.rift).toMatchObject({ id: 'crypt+', zone: 'crypt', on: true }); expect(other.rift!.slain).toBeUndefined();
    // (And the first is still as it was, by its name, till it's reset.)
    const home = structuredClone(s); home.rift = other.rift; delete home.rift!.on; home.kept = other.kept;
    const again = enter(home).state; expect(again.rift).toMatchObject({ id: 'moltencore', slain: { [c.id]: { 0: -1 } } }); expect(again.camps.find(o => o.id === c.id)!.down![0]).toBeGreaterThan(1e8); expect(again.kept?.moltencore).toBeUndefined();
    const anew = step(home, { ...idle, rift: { id: 'moltencore', reset: true } }).state; expect(anew.rift!.slain).toBeUndefined(); expect(anew.kept?.moltencore).toBeUndefined(); expect(anew.camps.find(o => o.id === c.id)!.down).toBeUndefined();
  });

  it('one of a pack killed stays dead though the rest sleep and wake again, and over an update (Steve 2026-12-30)', () => {
    let { state: s } = enter(atStone()); s = run(s, 1).s;
    const z = zone(s.worldSeed), by = (x: number, zz: number) => { s.player.pos = { x, z: zz }; s.player.hp = s.player.maxHp = 1e6; s = run(s, 1).s; };
    const c = z.camps.find(d => !d.boss && !d.rare && !d.who && s.camps.find(o => o.id === d.id)!.status === 'dormant' && packSize(d.enemies[0], 60, true) > 1)!, n = packSize(c.enemies[0], 60, true);
    const up = () => s.enemies.filter(e => e.camp === c.id && e.slot === 0 && e.state !== 'dead');
    by(c.x + 30, c.z); expect(up()).toHaveLength(n);
    s.enemies = up(); const [e, ...rest] = s.enemies; e.state = 'chase'; e.hp = 1; for (const o of rest) { o.pos = { x: o.pos.x + 25, z: o.pos.z }; o.home = { ...o.pos }; } s.player.pos = { x: e.pos.x + 1.6, z: e.pos.z };
    for (let k = 0; k < 600 && !s.rift!.slain?.[c.id]; k++) { s.player.hp = 1e6; s = step(s, { ...idle, strike: k % 20 === 0 }).state; }
    expect(s.rift!.slain![c.id][0]).toBe(1);
    s.enemies = []; s.camps.find(o => o.id === c.id)!.status = 'dormant'; by(c.x + 30, c.z); expect(up()).toHaveLength(n - 1);
    s = carryOver(fresh(5, s.worldSeed, { level: 60, xp: 0, bounty: true }), JSON.parse(JSON.stringify(s))); by(c.x + 30, c.z); expect(up()).toHaveLength(n - 1);
    s.rift!.lay = 1; s = carryOver(fresh(5, s.worldSeed, { level: 60, xp: 0, bounty: true }), JSON.parse(JSON.stringify(s))); expect(s.rift!.slain).toBeUndefined(); // (laid out otherwise since: all back)
  });

  it('fallen, you run back from where you stepped out; the boss is whole again', () => {
    let { state: s } = enter(atStone());
    s = run(s, 60 * 4).s;
    const boss = () => s.enemies.find(e => e.id === s.boss)!;
    expect(boss()).toBeTruthy(); boss().hp = 5; s.player.hp = 0;
    s = run(s, 1).s; expect(s.phase).toBe('dead'); expect(boss().hp).toBe(boss().maxHp);
    s = run(s, 1, { release: true }).s;
    expect(flat(s.player.pos, s.rift!.at)).toBeLessThan(1);
  });

  it('bosses that can\'t walk (C\'Thun, Yogg-Saron) are never knocked from their place, and take you on again after you fall', () => {
    for (const id of ['ahntemple', 'ulduar']) {
      let s = enter(atStone(), id, true).state; s = run(s, 1).s;
      const him = () => s.enemies.find(e => e.id === s.boss)!, at = { ...him().pos }; expect(ENEMIES[him().type]).toMatchObject({ speed: 0, rooted: true, knockScale: 0 });
      s.enemies = [him()]; him().state = 'home'; him().pos = { x: at.x + 2, z: at.z }; // (as one knocked off it was, in a fight already under way)
      s = run(s, 60).s; expect(him().state, id).toBe('idle');
    }
  });
  it('a boss and those he called in, sent home to the one spot, all settle there', () => {
    let s = enter(atStone(), 'nexus', true).state; s = run(s, 60 * 3).s;
    const him = s.enemies.find(e => e.id === s.boss)!, at = him.home; him.state = 'home'; him.pos = { x: at.x + 4, z: at.z };
    s.enemies = [him, ...[0, 1, 2].map(k => ({ ...structuredClone(him), id: 9000 + k, type: 'whelp' as const, home: { ...at }, pos: { x: at.x - 2 + k, z: at.z + 2 }, hp: 10, maxHp: 10 }))];
    s = run(s, 60 * 6).s; expect(s.enemies.map(e => e.state)).not.toContain('home');
  });
  it('a pack of casters takes turns: only so many cast at once', () => {
    let s = enter(atStone(), 'ahntemple', true).state; s = run(s, 60 * 2).s; const p = s.player.pos, one = s.enemies[0]; let most = 0;
    s.enemies = Array.from({ length: 9 }, (_, k) => ({ ...structuredClone(one), id: 9000 + k, type: 'mindslayer' as const, state: 'chase' as const, cd: 0, hp: 1e9, maxHp: 1e9, camp: 0, home: { ...p }, pos: { x: p.x - 4 + k, z: p.z - 8 } }));
    s.player.hp = s.player.maxHp = 1e9;
    for (let k = 0; k < 60 * 6; k++) { s = run(s, 1).s; most = Math.max(most, s.enemies.filter(e => e.id >= 9000 && (e.state === 'windup' || e.state === 'strike')).length); }
    expect(most).toBe(SHOOTERS);
  });
  it('health comes back as fast for one in a raid\'s set as in the first greens', () => {
    const s = newGame(5, zoneSeed(7, 'town'), { level: 60 }); s.fx = { ...s.fx, hp: 3000 }; expect(mods(s).regen).toBeGreaterThan(mods(s).maxHp * 0.039);
  });
  it('is carried over by an update, where you were in it; one from before every rift was a dungeon is gone, as are quests held in one', () => {
    let { state: s } = enter(atStone(), 'naxxramas+');
    const over = (o: State) => carryOver(fresh(5, s.worldSeed, { level: 60, xp: 0, bounty: true }), JSON.parse(JSON.stringify(o)));
    const back = over(s);
    expect(back.rift).toEqual(s.rift); expect(back.player.pos).toEqual(s.player.pos);
    expect(over({ ...s, rift: { ...s.rift!, id: 'westfall', zone: 'westfall' } }).rift).toBeUndefined();
    const { id: _, ...old } = s.rift!; expect(over({ ...s, rift: { ...old, tier: 7 } as never }).rift).toMatchObject({ id: 'naxxramas' }); // (from when it had a rift's number)
    const held = (status: 'taken' | 'done') => over({ ...s, rift: undefined, givers: [{ quest: s.givers[0]?.quest ?? 'chiefBoars', have: 0, status, at: 0, where: RIFTS[0], step: 1 }] }).givers.filter(g => isRift(g.where) && g.status === status);
    expect(held('taken')).toEqual([]); expect(held('done')).toHaveLength(1); // (one done already is still handed in)
  });
  it('a quest still held in a dungeon goes as the character is loaded, whatever version saved it; the rest of the set hands in without it', () => {
    const s = fresh(5, zoneSeed(7, 'plains'), { level: 9, xp: 0, bounty: true });
    const held = (where: ZoneKind, status: 'taken' | 'done') => ({ quest: 'chiefCorsairs' as const, have: status === 'done' ? 25 : 3, need: 25, status, at: 0, where, step: 1 });
    const tidied = (...givers: State['givers']) => { const t: State = { ...s, givers }; tidyBounties(t); return t; };
    for (const status of ['taken', 'done'] as const) {
      const t = tidied(held('cave', status), held('plains', 'done'));
      expect(t.givers.map(g => g.where)).toEqual(['plains']); expect(bountiesReady(t)).toBe(true);
    }
    const alone = tidied(held('cave', 'taken'));
    expect(alone.givers).toHaveLength(3); expect(alone.givers.every(g => g.status === 'offer' && g.where === 'plains')).toBe(true); // (three new ones on the board)
  });
  it('a pack of every kind earns its faction something', () => { for (const t of Object.keys(ENEMIES) as (keyof typeof ENEMIES)[]) expect(riftWorth(t, packSize(t, 60), false)).toBeGreaterThan(0); });
});

describe('XP in a dungeon', () => {
  it("is RIFT.xp of a mob's outdoors, and all of a boss's", () => {
    /** The XP one blow's kill gives, in the dungeon as it runs or as if it were open country. */
    const kill = (boss: boolean, on: boolean) => {
      let s = enter(atStone(30), 'gnomeregan').state; const c = zone(s.worldSeed).camps.find(c => !c.boss && c.enemies.some(t => !PASSIVE.includes(t)))!;
      if (!boss) s.player.pos = { x: c.x, z: c.z };
      s = run(s, 1).s;
            const e = boss ? s.enemies.find(e => e.id === s.boss)! : s.enemies.find(e => e.state !== 'dead' && !PASSIVE.includes(e.type))!;
      s.enemies = [e]; e.state = 'chase'; e.t = 0; e.hp = 1; s.player.pos = { x: e.pos.x + 1.6, z: e.pos.z }; if (!on) delete s.rift;
      const paid = fell(s, 600, s => s.kills > 0).ev.filter(e => e.type === 'xp').map(e => (e as { amount: number }).amount); return boss ? Math.max(...paid) : paid.at(-1)!; // (the kill's: a place found on the way pays too)
    };
    expect(kill(false, true) / kill(false, false)).toBeCloseTo(RIFT.xp, 1);
    expect(kill(true, true)).toBe(kill(true, false));
  });
});
