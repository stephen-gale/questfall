// Presses, charges, damage over time, pack leaders and the talents that change skills (Steve 2026-12-23, "Do all recommendations").
import { describe, expect, it } from 'vitest';
import { chargesLeft, newGame, newMove, setStyle, step } from './sim';
import { addFx, mods, talentFx } from './talents';
import { CLASSES, kitOf, ratingFor, type ClassId, type Item } from './loot';
import { ABILITIES, CLASS_ABILITIES, LEADER, PRESS, RAGE, TICK, bossHp, resourceOf, CHARGE, GCD, gcdOf, type AbilityId } from './tuning';
import { GIVES } from './skills';
import { detour } from './nav';
import { standable, zone, zoneSeed, type ZoneKind } from './world';
import type { Enemy, GameEvent, Input, State } from './types';

const idle: Input = { move: { x: 0, z: 0 }, strike: false, ability: null };
const camp = [...zone(7).camps].filter(c => !c.boss).find(c => { for (let a = 0; a < 16; a++) for (const d of [3, 6, 9, 12]) if (!standable(zone(7), { x: c.x + Math.sin(a / 16 * 6.28) * d, z: c.z + Math.cos(a / 16 * 6.28) * d })) return false; return true; })!;
/** A character with enemies held still round them. */
function fight(cls: ClassId, level: number, spots: [number, number][] = [[0, -1.6]]): State {
  const s = newGame(1, 7, { level, xp: 0, cls });
  for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; }
  s.player.pos = { x: camp.x, z: camp.z }; s.player.facing = Math.PI;
  const ranged = !['knight', 'rogue', 'paladin', 'druid'].includes(cls), w = (kind: Item['kind'], weapon: Item['weapon']): Item => ({ id: 9, kind, name: 'w', level, weapon, damage: ratingFor(level), suffixes: [], stats: {} });
  s.kit = kitOf(ranged ? { ranged: w('ranged', cls === 'archer' ? 'bow' : 'wand') } : { main: w('one', 'sword') }, cls, level);
  setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1, crit: -1, dodge: -1, parry: -1, block: -1 };
  s.player.hp = s.player.maxHp = mods(s).maxHp; s.player.rage = 100; s.recent.places = {};
  s.enemies = spots.map(([x, z], k): Enemy => ({ id: 100 + k, type: 'goblin', level, camp: 0, home: { x: camp.x + x, z: camp.z + z }, pos: { x: camp.x + x, z: camp.z + z }, knock: { x: 0, z: 0 }, facing: 0, hp: 1e6, maxHp: 1e6, state: 'stunned', t: 99, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 }));
  s.nextId = 500;
  return s;
}
function run(s: State, seconds: number, press: (tick: number) => AbilityId | null = () => null) {
  const events: GameEvent[] = [];
  for (let k = 0; k < Math.max(1, Math.ceil(seconds / TICK)); k++) { const r = step(s, { ...idle, ability: press(k) }); s = r.state; events.push(...r.events); }
  return { s, events };
}
const used = (ev: GameEvent[]) => ev.flatMap(e => e.type === 'ability' ? [e.id] : []);

describe('presses', () => {
  it('one made during another move goes off as soon as the global cooldown is over', () => {
    const r = run(fight('knight', 60), GCD.all + 0.3, k => k === 0 ? 'mortalstrike' : k === 3 ? 'heroic' : null);
    expect(used(r.events)).toEqual(['mortalstrike', 'heroic']);
  });
  it('is not kept for long: nothing goes off by itself well after', () => {
    const s = fight('knight', 60); s.player.press = { id: 'heroic', t: PRESS.keep }; s.player.action = { kind: 'none' };
    const later = { ...s, player: { ...s.player, press: { id: 'heroic' as AbilityId, t: TICK / 2 } } };
    expect(used(run(later, 1).events)).toEqual([]);
  });
});

describe('charges', () => {
  it('Heroic Leap goes twice, then waits; one comes back a cooldown later', () => {
    let s = fight('knight', 60, [[0, -6]]); s.enemies[0].type = 'hogger';
    const left = () => chargesLeft(s.player, mods(s), 'heroicleap');
    expect(left()).toBe(2); s = run(s, 0.8, k => k ? null : 'heroicleap').s; expect(left()).toBe(1);
    s = run(s, 0.8, k => k ? null : 'heroicleap').s; expect(left()).toBe(0);
    s = run(s, mods(s).cooldown('heroicleap')).s; expect(left()).toBeGreaterThan(0);
  });
  it('a talent gives another', () => {
    const s = fight('archer', 60); s.talents = { trueshotAura: 1 };
    expect(mods(s).charges('aimedshot')).toBe(2);
  });
});

describe('each class its own', () => {
  it('every class\'s bar is filled by its Primary, auto attacks landing and blows taken, never by time', () => {
    for (const c of CLASSES) {
      const rest = fight(c, 60, []); rest.player.rage = 10; expect(run(rest, 6).s.player.rage, c).toBe(10);
      const auto = fight(c, 60); auto.player.rage = 10; auto.player.auto = true; auto.player.target = 100; expect(run(auto, 6).s.player.rage, c).toBeGreaterThan(15);
      const hit = fight(c, 60); hit.enemies[0].state = 'chase'; hit.enemies[0].t = hit.enemies[0].cd = 0; hit.player.swingT = hit.player.offT = hit.player.shotT = 99; hit.player.rage = 10; if (hit.pet) hit.pet.state = 'down'; // (or it's the ghoul that's hit)
      const r = run(hit, 6), blows = r.events.filter(e => e.type === 'hurt' || e.type === 'blocked').length; expect(blows, c).toBeGreaterThan(0); expect(r.s.player.rage, c).toBeCloseTo(10 + RAGE.hit * blows);
    }
    for (const c of CLASSES) { const s = fight(c, 20, [[0, -1.6]]); s.player.rage = 0; s.player.swingT = s.player.offT = s.player.shotT = 99; const big = (CLASS_ABILITIES[c] as readonly AbilityId[]).find(id => ABILITIES[id].rage < 0)!; expect(run(s, 1.5, k => k ? null : big).s.player.rage, c).toBeCloseTo(mods(s).chargeGain); expect(ABILITIES[big].rage).toBe(-GIVES); }
    expect(resourceOf('druid', 'shield')).toBe('rage'); expect(resourceOf('druid', 'two')).toBe('focus'); expect(resourceOf('rogue', 'dual')).toBe('focus');
  });
  it('a talent’s bonus lands with its skill', () => {
    const go = (talents: Record<string, number>) => { const s = fight('druid', 60, [[0, -1.6], [2.5, -1.6]]); s.player.swingT = 9; s.talents = talents; s.fx = addFx(talentFx(talents, 'druid'), { ...s.gear, expertise: 1, crit: -1 }); return new Set(run(s, 0.8, k => k ? null : 'mangle').events.flatMap(e => e.type === 'hit' ? [e.id] : [])).size; };
    expect(go({})).toBe(1); expect(go({ pulverize: 1 })).toBe(2);
  });
});

describe('pack leaders and bosses', () => {
  const led = () => { const s = fight('knight', 30, [[0, -1.8], [1, 8], [-1, 8]]); const e = s.enemies[0]; e.type = 'orc'; e.lead = true; e.state = 'chase'; e.t = 0; e.cd = 0; s.player.hp = s.player.maxHp = 5000; return s; };
  it('winds up one slow blow you can see coming, and it hits hard', () => {
    const r = run(led(), 6), start = r.events.findIndex(e => e.type === 'move' && e.at === 'start');
    expect(start).toBeGreaterThanOrEqual(0);
    expect(r.events.some(e => e.type === 'move' && e.at !== 'start')).toBe(true);
  });
  it('a stun breaks it off', () => {
    let s = led(); for (let k = 0; k < 400 && s.enemies[0].move === undefined; k++) s = step(s, idle).state;
    expect(s.enemies[0].move).toBeDefined();
    s.enemies[0].state = 'stunned'; s.enemies[0].t = 1;
    expect(run(s, 1.5).events.some(e => e.type === 'move' && e.at !== 'start')).toBe(false);
  });
  it('leads some whole packs from its level on, none before, and only in a dungeon (Steve 2026-12-24)', () => {
    const share = (level: number, k: ZoneKind = 'stockade') => { let n = 0, packs = 0; for (let seed = 1; seed < 9; seed++) { let s = newGame(seed, zoneSeed(7, k), { level, xp: 0 });
      for (const c of zone(s.worldSeed).camps.filter(c => !c.boss && c.enemies.length).slice(0, 5)) { s.player.pos = { x: c.x + 9, z: c.z }; s = step(s, idle).state; } packs += s.enemies.length; n += s.enemies.filter(e => e.lead).length; } return n / packs; };
    expect(share(LEADER.level - 1)).toBe(0); expect(share(30)).toBeGreaterThan(0.01); expect(share(30, 'plains')).toBe(0);
  });
  it('a boss is hardier the higher he stands', () => { expect(bossHp(60) / bossHp(10)).toBeGreaterThan(2.5); });
});

describe('the start', () => {
  it('the first button is ready sooner while it is the only one', () => {
    expect(mods(fight('knight', 1)).chargeCd).toBeLessThan(CHARGE.cooldown); expect(mods(fight('knight', 2)).chargeCd).toBe(CHARGE.cooldown);
  });
  it('a new move waiting at the trainer calls you back, at 2, 4 and 6', () => {
    const s = (level: number, trained: string[]) => ({ cls: 'knight' as ClassId, level, trained: trained as AbilityId[] });
    expect(newMove(s(1, []))).toBe(false); expect(newMove(s(2, []))).toBe(true); expect(newMove(s(3, ['heroic']))).toBe(false); expect(newMove(s(4, ['heroic']))).toBe(true);
  });
  it('the arrow leads round what stands between, not into it', () => {
    const z = zone(zoneSeed(zoneSeed(27, 'town'), 'haunted')), clear = (a: { x: number; z: number }, b: { x: number; z: number }) => { for (let k = 1; k <= 40; k++) if (!standable(z, { x: a.x + (b.x - a.x) * k / 40, z: a.z + (b.z - a.z) * k / 40 })) return false; return true; };
    let bent = 0;
    for (let k = 0; k < 400; k++) {
      const from = { x: -190 + (k % 20) * 20, z: -190 + Math.floor(k / 20) * 20 }, to = { x: from.x - 6, z: from.z - 9 };
      if (!standable(z, from) || clear(from, to)) continue;
      const d = detour(z, from, to); if (d === to) continue;
      bent++; expect(clear(from, d)).toBe(true);
    }
    expect(bent).toBeGreaterThan(0);
  });
});

describe('the global cooldown, everywhere but Diablo mode (Steve 2026-12-30)', () => {
  const off: Input = { ...idle, diablo: true };
  it('holds the next move for WoW\'s 1.5 s, the Rogue\'s for 1, and keeps a press made meanwhile', () => {
    for (const [cls, secs] of [['knight', GCD.all], ['rogue', GCD.rogue]] as [ClassId, number][]) {
      const id: AbilityId = cls === 'rogue' ? 'sinister' : 'heroic', at: number[] = []; let s = fight(cls, 20);
      expect(gcdOf(cls, s.style, true)).toBe(secs); expect(gcdOf(cls, s.style, undefined)).toBe(0);
      for (let k = 0; k < 4 / TICK; k++) { const r = step(s, { ...idle, ability: k % 12 === 0 ? id : null }); s = r.state; if (r.events.some(e => e.type === 'ability' && e.id === id)) at.push(k * TICK); }
      expect(at.length, cls).toBeGreaterThan(1); for (let i = 1; i < at.length; i++) expect(at[i] - at[i - 1], cls).toBeGreaterThan(secs - 0.05);
    }
  });
  it('is gone in Diablo mode, enemies\' health up for the more moves, as hurt as they were, and back after', () => {
    let s = step(fight('knight', 60), idle).state; s.player.auto = false; expect(s.paced).toBe(true);
    const e = s.enemies[0]; e.camp = 0; e.maxHp = 1e6; e.hp = 5e5;
    s = step(s, off).state; expect(s.paced).toBeUndefined(); expect(s.player.gcd).toBe(0); expect(s.enemies[0].maxHp).toBeGreaterThan(1.1e6); expect(s.enemies[0].hp / s.enemies[0].maxHp).toBeCloseTo(0.5, 2);
    s = step(s, idle).state; expect(s.paced).toBe(true); expect(Math.abs(s.enemies[0].maxHp - 1e6)).toBeLessThan(3);
  });
});
