import { describe, expect, it } from 'vitest';
import { newGame as fresh, carryOver, flights, stockBoard, zoneQuests, hereKind, packSize, questWay, riftAt, riftOpen, stoneAt, dungeonOpen, step } from './sim';
import { hardOf, LADDER, LATE, placesAt, riftBlow, riftHealth, riftSet, riftSpot, riftWorth, STONE, stoneNewest } from './rifts';
import { idle, newGame, run } from './testkit';
import { ENEMIES, RIFT, TICK, ZONE_LEVEL } from './tuning';
import { ARMOUR_KINDS, EPIC, EPIC_SETS, pieceKey, setTier, SETS, rollItem, type Item } from './loot';
import { guardianIn } from './guardians';
import { rareNamed, rareType } from './rares';
import { doorOf } from './town';
import { route } from './nav';
import { ZONES, standable, zone, zoneSeed } from './world';
import { hasQuests, isRift, MAPS } from './maps';
import type { GameEvent, State } from './types';
import type { WildKind } from './world';

const RIFTS = ZONES.filter(isRift);
const flat = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
/** A character of the city beside its rift. */
const atRift = (level = 60): State => { const s = newGame(5, zoneSeed(7, 'town'), { level }); const at = riftAt(s)!; s.player.pos = { ...at }; return s; };
/** One beside its Meeting Stone. */
const atStone = (level = 60): State => { const s = newGame(5, zoneSeed(7, 'town'), { level }); s.player.pos = { ...stoneAt(s)! }; return s; };
const enter = (s: State, how: 'in' | number = 1, riftAny = false) => step(s, { ...idle, rift: how === 'in' ? how : { tier: how }, riftAny });
const dungeon = (s: State, zone: WildKind, riftAny = false) => step(s, { ...idle, rift: { tier: 0, zone }, riftAny });
/** What a rift's guardian leaves, `n` times over: a set's pieces only. */
function sets(go: () => State, n: number, mind = (_: State) => {}) {
  const out: Item[] = [];
  for (let k = 0; k < n; k++) {
    const s0 = go(); s0.seed = k * 7919 + 1; mind(s0);
    const at = s0.rift; let s = s0; s.rift = at; s.rift!.fill = RIFT.need; s = run(s, 1).s;
    const g = s.enemies.find(e => e.id === s.boss)!; s.enemies = [g]; g.state = 'chase'; g.t = 0; g.hp = 1; s.player.pos = { x: g.pos.x + 1.6, z: g.pos.z };
    out.push(...fell(s, 600, s => !!s.rift?.home).ev.flatMap(e => e.type === 'drop' ? [e.item] : []));
  }
  return out;
}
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
const riftWorthOf = (k: WildKind) => riftWorth('goblin', 1, false, k) / RIFT.pack;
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
  it('are in WoW\'s order: the old world\'s dungeons at the Meeting Stone, then each raid and dungeon at its own numbers, a new set every ten', () => {
    expect(STONE).toHaveLength(26); expect(STONE.map(k => ZONE_LEVEL[k])).toEqual(STONE.map(k => ZONE_LEVEL[k]).sort((a, b) => a - b));
    expect(LATE.filter(k => !(STONE as string[]).includes(k))).toEqual([]); expect(STONE.slice(-9)).toEqual(STONE.filter(k => LATE.includes(k)));
    const held = new Set<string>(); for (let t = 1; t <= RIFT.tiers; t++) { expect(placesAt(t).length, `${t}`).toBeGreaterThan(0); placesAt(t).forEach(k => held.add(k)); }
    expect([...held, ...STONE].sort()).toEqual([...RIFTS].sort()); // (every one somewhere, none twice)
    expect(LADDER.map(l => l[0])).toEqual(LADDER.map(l => l[0]).sort((a, b) => a - b));
    expect([1, 10, 11, 20, 21, 31, 41, 51, 61, 71, 81, 91, 101, 110].map(t => riftSet(t, 'moltencore', 60)!.set)).toEqual([2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12]);
    expect(placesAt(1)).toEqual(['moltencore']); expect(placesAt(12)).toEqual(['onyxiaslair']); expect(placesAt(20)).toEqual(['blackwinglair']); expect(placesAt(35)).toEqual(['naxxramas']);
    // (Tier 0 while levelling, Tier 0.5 at 60; none from the lower ones.)
    expect(riftSet(0, 'crypt', 58)).toEqual({ set: 0, chance: 1 }); expect(riftSet(0, 'crypt', 60)!.set).toBe(1); expect(riftSet(0, 'ragefire', 60)).toBeNull(); expect(riftSet(0, 'crypt', 49)).toBeNull();
    // (Harder a step at a time, the last dungeon leading into Rift 1.)
    expect([...LATE.map(k => hardOf(0, k as WildKind, 60)), hardOf(1, 'moltencore', 60)]).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]); expect(hardOf(0, 'crypt', 58)).toBe(1);
  });

  it('a dungeon opens at its level at the Meeting Stone, the one you pick, as its mobs are outside', () => {
    expect(dungeonOpen(atStone(12), 'ragefire')).toBe(false); expect(dungeon(atStone(12), 'ragefire').state.rift).toBeUndefined();
    expect(dungeon(atStone(12), 'ragefire', true).state.rift?.on).toBe(true); expect(dungeon(atStone(60), 'moltencore').state.rift).toBeUndefined();
    const r = dungeon(atStone(20), 'wailingcaverns'); let s = r.state;
    expect(s.rift).toMatchObject({ tier: 0, zone: 'wailingcaverns', on: true, fill: 0 }); expect(hereKind(s)).toBe('wailingcaverns');
    const hp = (k: () => State) => { let s = k(); s.seed = 9; s.rift!.fill = RIFT.need; s = run(s, 1).s; return s.enemies.find(e => e.id === s.boss)!.maxHp; };
    expect(hp(() => dungeon(atStone(60), 'stratholmedead').state) / hp(() => { const s = dungeon(atStone(60), 'stratholmedead').state; s.level = 59; return s; })).toBeGreaterThan(riftHealth(9) * 0.8);
    // (Home beside the stone; a blue the first time, a tick on the list.)
    const done = clearRift(s); s = done.s; expect(s.recent.rifts).toEqual(['wailingcaverns']); expect(done.ev.find(e => e.type === 'riftClear')).toMatchObject({ tier: 0 });
    expect(done.ev.some(e => e.type === 'drop' && e.item.rarity === 'blue')).toBe(true);
    s.enemies = []; s.player.pos = { ...s.rift!.at }; s = run(s, 1).s; s.player.pos = { ...s.rift!.home! }; s = run(s, 1).s;
    expect(hereKind(s)).toBe('town'); expect(flat(s.player.pos, stoneAt(s)!)).toBeLessThan(5);
  });

  it('the Meeting Stone stands clear in the city, beside the quest board', () => {
    for (const seed of [5, 7, 99]) {
      const s = newGame(5, zoneSeed(seed, 'town'), { level: 60 }), at = stoneAt(s)!, z = zone(s.worldSeed), ps = z.town!.pieces.filter(q => q.kind !== 't_meeting_stone');
      expect(Math.min(...ps.map(q => flat(q, at) - (q.r || 0)))).toBeGreaterThan(1.3);
      expect(standable(z, { x: at.x, z: at.z + 2.6 })).toBe(true); expect(standable(z, { x: at.x + 2.2, z: at.z + 1.5 })).toBe(true); expect(standable(z, { x: at.x - 2.2, z: at.z + 1.5 })).toBe(true); // (its back to the plots, as the board's)
    }
  });

  it('are the dungeons and raids and only them: every one with a guardian, somewhere to step out and enough to fight close by', () => {
    expect(RIFTS).toEqual(ZONES.filter(k => MAPS[k].dungeon)); expect(RIFTS.length).toBeGreaterThanOrEqual(74);
    const thin: string[] = [];
    for (const k of RIFTS) {
      const z = zone(zoneSeed(7, k));
      expect(guardianIn(k), k).toBeTruthy();
      for (const seed of [1, 2, 3]) {
        const sp = riftSpot(z, seed * 7919);
        expect(standable(z, sp.at), k).toBe(true);
        expect(Math.min(...z.camps.map(c => flat(c, sp.at))), k).toBeGreaterThan(9);
        if (sp.slots * RIFT.pack * riftWorthOf(k) + 10 * ((MAPS[k].bosses?.length ?? 1) - 1) < RIFT.need) thin.push(`${k} ${sp.slots}`);
      }
    }
    expect(thin).toEqual([]);
  }, 120000);

  it('no dungeon or raid has a quest or a flight to it; every other zone has both', () => {
    const s = newGame(5, zoneSeed(7, 'town'), { level: 60 });
    for (const k of ZONES) { expect(zoneQuests(s, k).length > 0, k).toBe(!isRift(k)); expect(flights(s).includes(k), k).toBe(!isRift(k)); expect(hasQuests(k), k).toBe(!isRift(k)); }
    for (let n = 0; n < 60; n++) { s.givers = []; stockBoard(s); expect(s.givers.length).toBe(3); expect(s.givers.filter(g => isRift(g.where))).toEqual([]); }
  });

  it('holds its zone\'s rare elites, standing where their camp wakes', () => {
    let found = 0;
    for (let seed = 1; seed < 40 && !found; seed++) {
      const at = atStone(); at.seed = seed * 7919; let s = dungeon(at, STONE[seed % STONE.length]).state;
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
    expect(riftWorth('goblin', 1, false, 'moltencore')).toBe(RIFT.pack * RIFT.raid); expect(riftWorth(guardianIn('gruulslair')!, 1, false, 'gruulslair')).toBe(RIFT.boss);
    let { state: s } = enter(atRift());
    s = run(s, 5).s;
    const e = s.enemies.find(e => e.camp > 0 && !e.rare)!;
    s.player.pos = { x: e.pos.x + 1, z: e.pos.z };
    s = fell(s, 60 * 10, s => s.rift!.fill > 0).s;
    expect(s.rift!.fill).toBeGreaterThan(0);
    const down = s.camps.flatMap(c => Object.values(c.down ?? {}));
    for (const d of down) expect(d).toBeGreaterThan(1e8);
  });

  it('takes you to the place you picked of those its number holds, and no other', () => {
    const at = (tier: number, zone?: WildKind) => step(atRift(), { ...idle, rift: { tier, zone } }).state.rift!.zone;
    expect(at(41, 'slavepens')).toBe('slavepens'); expect(at(41)).toBe('ramparts'); expect(at(41, 'sunwell')).toBe('ramparts'); expect(at(1, 'crypt')).toBe('moltencore');
  });

  it('the bar full, the guardian comes out near you wherever you are, the arrow on him', () => {
    for (const seed of [1, 2, 3, 4, 5, 6]) {
      const s0 = atRift(); s0.seed = seed * 991; let { state: s } = enter(s0, [1, 11, 24, 41, 72, 75][seed - 1]);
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

  it('is harder a number: more health and harder blows, and only in there', () => {
    const mobs = (tier: number) => { const s0 = atRift(); s0.seed = 77; let { state: s } = enter(s0, tier); s.rift!.fill = RIFT.need; s = run(s, 1).s; return s.enemies.find(e => e.id === s.boss)!.maxHp; };
    expect(mobs(5) / mobs(1)).toBeCloseTo(riftHealth(14) / riftHealth(10), 1); expect(riftBlow(5)).toBeGreaterThan(3);
  });

  it('leaves its own set\'s pieces: Tier 0 from the late dungeons while levelling, Tier 0.5 at 60, Tier 1 from Rift 1, Tier 2 from 11; never one you\'ve found', () => {
    const got = (go: () => State, n: number, mind?: (s: State) => void) => sets(go, n, mind).filter(i => setTier(i) !== undefined), high = (go: () => State, n: number, mind?: (s: State) => void) => got(go, n, mind).filter(i => setTier(i)); // (a blue may be a Tier 0 piece still missing anywhere from 50)
    const zero = got(() => dungeon(atStone(57), 'crypt', true).state, 6), half = high(() => dungeon(atStone(), 'stratholmedead').state, 16), one = high(() => enter(atRift(), 1).state, 16), two = high(() => enter(atRift(), 11).state, 16);
    expect(zero).toHaveLength(6); for (const [xs, t] of [[zero, 0], [half, 1], [one, 2], [two, 3]] as const) { expect(xs.length, `${t}`).toBeGreaterThan(2); expect(xs.every(i => setTier(i) === t), `${t}`).toBe(true); }
    expect(high(() => dungeon(atStone(), 'ragefire').state, 10)).toEqual([]);
    // (All of it found and held: none. Better held but its armour never found: still those, Steve's reason to go back.)
    const best = Object.fromEntries(Object.keys(EPIC_SETS.knight.pieces).map(k => [k, EPIC.bracket[12]])), looks = Object.keys(SETS[2].knight.pieces).map(k => pieceKey(k, 2));
    expect(high(() => enter(atRift(), 1).state, 10, s => { s.have = { ...best }; s.looks = [...looks]; })).toEqual([]);
    const old = high(() => enter(atRift(), 1).state, 16, s => { s.have = { ...best }; s.looks = []; }); expect(old.length).toBeGreaterThan(1); expect(old.every(i => ARMOUR_KINDS.includes(i.kind))).toBe(true);
  }, 60000);

  it('has something new at the Meeting Stone as each dungeon opens, and at 60', () => {
    expect([12, 13, 16, 17, 23, 24, 58, 59, 60].map(stoneNewest)).toEqual([0, 13, 13, 17, 22, 24, 58, 58, 60]);
  });

  it('any blue from level 50 is a Tier 0 piece you lack, then one never found though you wear better (Steve 2026-12-24: "ensure players can go back and collect all sets")', () => {
    const best = Object.fromEntries(Object.keys(SETS[0].knight.pieces).map(k => [k, EPIC.bracket[12]])), all = Object.keys(SETS[0].knight.pieces).filter(k => ARMOUR_KINDS.includes(k as never)).map(k => pieceKey(k, 0));
    const blue = (have: typeof best, looks: string[], seed = 5) => rollItem(seed, 55, 1, 'blue', 60, 'knight', have, false, looks)[0];
    for (const miss of all) { const it = blue(best, all.filter(k => k !== miss)); expect(pieceKey(it.kind, setTier(it)!)).toBe(miss); }
    expect(setTier(blue(best, all))).toBeUndefined();
    for (let n = 1; n < 20; n++) expect(blue({ ...best, legs: 0 }, [], n).kind).toBe('legs');
  });

  it('a raid\'s other bosses wait in their rooms, fill the bar and may leave a piece; the last comes when it\'s full', () => {
    let s = enter(atRift(), 1).state; const z = zone(s.worldSeed), rooms = z.camps.filter(c => c.boss), last = guardianIn('moltencore');
    expect(rooms.length).toBeGreaterThan(5);
    const c = rooms.find(c => c.enemies[0] !== last)!; s.player.hp = s.player.maxHp = 1e6; s.player.pos = { x: c.x, z: c.z + 2 }; s = run(s, 2).s;
    const b = s.enemies.find(e => e.camp === c.id && e.type === c.enemies[0])!; expect(b).toBeTruthy();
    s.enemies = [b]; b.state = 'chase'; b.hp = 1; s.player.pos = { x: b.pos.x + 1.6, z: b.pos.z }; s = fell(s, 600, s => s.rift!.fill > 0).s;
    expect(s.rift!.fill).toBeGreaterThanOrEqual(RIFT.boss); expect(s.rift!.home).toBeUndefined();
    const lair = rooms.find(c => c.enemies[0] === last)!; s.enemies = []; s.player.pos = { x: lair.x, z: lair.z }; s = run(s, 3).s; expect(s.enemies.some(e => e.type === last)).toBe(false);
  });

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
