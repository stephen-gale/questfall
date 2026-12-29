// The class sets' bonuses (sets.ts): what counts towards them, and each changing its skill only with enough worn.
import { describe, expect, it } from 'vitest';
import { SUGGESTED } from '../ui/loadout';
import { ARMOUR_KINDS, CLASSES, hasSet, tiersOf, SETS, epicItem, freshPiece, setTier, type SetTier, isRanged, kitOf, rollItem, setOf, type ClassId, type GearSlot, type Item, type ItemKind } from './loot';
import { BONUSES, setCount } from './sets';
import { newGame, setStyle, step } from './sim';
import { mods } from './talents';
import { ABILITIES, CLASS_ABILITIES, TICK, type AbilityId } from './tuning';
import { standable, zone } from './world';
import type { Enemy, GameEvent, State } from './types';
import guide from '../../docs/mechanics.md?raw';

const SLOT: Partial<Record<ItemKind, GearSlot>> = { one: 'main', orb: 'quiver' };
/** The first `n` pieces of a class's set worn: its armour first. */
function wear(cls: ClassId, n: number, tier: SetTier = 2) {
  const kinds = (Object.keys(SETS[tier][cls].pieces) as ItemKind[]).slice(0, n);
  return Object.fromEntries(kinds.map((k, i) => [SLOT[k] ?? k, epicItem(cls, k, i + 1, tier)])) as Partial<Record<GearSlot, Item>>;
}
const camp = [...zone(7).camps].filter(c => !c.boss).find(c => { for (let a = 0; a < 16; a++) for (const d of [3, 6, 9, 12]) if (!standable(zone(7), { x: c.x + Math.sin(a / 16 * 6.28) * d, z: c.z + Math.cos(a / 16 * 6.28) * d })) return false; return true; })!;
function fight(cls: ClassId, pieces: number, spots: [number, number][], tier: SetTier = 2): State {
  const s = newGame(1, 7, { level: 60, xp: 0, cls });
  for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; }
  s.player.pos = { x: camp.x, z: camp.z }; s.player.facing = Math.PI;
  s.kit = kitOf(wear(cls, pieces, tier), cls, 60);
  setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1, crit: -1, dodge: -1, parry: -1, block: -1 };
  s.player.maxHp = mods(s).maxHp; s.player.hp = s.player.maxHp / 2; s.player.rage = 100; s.recent.places = {};
  s.player.swingT = s.player.shotT = 99; s.player.calm = 0; // (just hurt, so no health comes back by itself)
  s.enemies = spots.map(([x, z], k): Enemy => ({ id: 100 + k, type: 'goblin', level: 60, camp: 0, home: { x: camp.x + x, z: camp.z + z }, pos: { x: camp.x + x, z: camp.z + z }, knock: { x: 0, z: 0 }, facing: 0, hp: 1e6, maxHp: 1e6, state: 'stunned', t: 99, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 }));
  s.nextId = 500;
  return s;
}
function use(s: State, ability: AbilityId, seconds = 2.8) {
  const events: GameEvent[] = [];
  for (let k = 0; k < seconds / TICK; k++) { const r = step(s, { move: { x: 0, z: 0 }, strike: false, ability: k ? null : ability }); s = r.state; events.push(...r.events); }
  return { s, events };
}

const TIERS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] as const, AT = [[3, 6], [3, 6], [2, 4, 6], [2, 4, 6], [3, 5], ...Array(8).fill([2, 4, 6])];
describe('the class sets', () => {
  it('are thirteen to a class, the Death Knight\'s only WoW\'s own four, Tiers 7 to 10 (Steve 2026-12-25)', () => {
    for (const cls of CLASSES) expect(tiersOf(cls), cls).toEqual(cls === 'dreadknight' ? [9, 10, 11, 12] : [...TIERS]);
  });
  it('count the armour, only of your own class’s set', () => {
    for (const cls of CLASSES) {
      const last = tiersOf(cls).at(-1)!; expect(setCount(kitOf(wear(cls, 6, last), cls, 60), last)).toBe(6);
      for (const tier of TIERS) for (const kind of Object.keys(SETS[tier][cls].pieces) as ItemKind[]) { const it = epicItem(cls, kind, 1, tier); expect([setOf(it), setTier(it)]).toEqual([cls, tier]); }
      for (let seed = 1; seed < 40; seed++) expect(setOf(rollItem(seed, 55, 1, 'epic', 60, cls)[0])).toBeUndefined();
    }
    // (Some of each: both counted, apart. One found when its set gave less is brought up.)
    const first = wear('mage', 10, 1), both = kitOf({ ...first, head: epicItem('mage', 'head', 9), chest: epicItem('mage', 'chest', 10) }, 'mage', 60);
    expect([setCount(both, 1), setCount(both, 2)]).toEqual([6, 2]);
    // (A piece saved under its set's old name is the same piece under WoW's.)
    expect(freshPiece({ ...epicItem('priest', 'legs', 6, 1), name: 'Hallowed Skirt' })).toEqual(epicItem('priest', 'legs', 6, 1));
    // (One from the hour Tier 0.5 was the blues' set: Tier 0's now.)
    const blue = epicItem('mage', 'chest', 4, 0); expect(blue.rarity).toBe('blue'); expect(freshPiece(blue)).toEqual(blue); expect(freshPiece({ ...epicItem('mage', 'chest', 4, 1), rarity: 'blue' })).toEqual(blue);
    const now = epicItem('mage', 'head', 9); expect(freshPiece({ ...now, stats: { int: 1 } })).toEqual(now); expect(now.stats.int!).toBeGreaterThan(first.head!.stats.int!);
    expect(setCount(kitOf(wear('knight', 11), 'knight', 60))).toBe(8); expect(setCount(kitOf(wear('paladin', 6), 'knight', 60))).toBe(0);
  });
  it('are armour alone: WoW\'s sets never had a weapon, shield, quiver or orb of their own (Steve 2026-12-28: "Also remove weapons, shields, quivers and orbs made up")', () => {
    for (const tier of TIERS) for (const cls of tiersOf('knight').includes(tier) ? CLASSES : []) if (hasSet(cls, tier)) expect(Object.keys(SETS[tier][cls].pieces).sort(), `${cls} ${tier}`).toEqual([...ARMOUR_KINDS].sort());
  });
  it('change skills the class’s suggested sets take from: at the pieces each tier’s do', () => {
    for (const cls of CLASSES) for (const tier of TIERS) {
      expect(BONUSES[tier][cls].map(b => b.at)).toEqual(hasSet(cls, tier) ? AT[tier] : []);
      for (const b of BONUSES[tier][cls]) { expect(CLASS_ABILITIES[cls], b.skill).toContain(b.skill); expect([SUGGESTED[cls].big, ...SUGGESTED[cls].slots], `${cls} ${b.skill}`).toContain(b.skill); expect(b.line).toContain(ABILITIES[b.skill].name); }
    }
  });
  for (const tier of TIERS) for (const cls of CLASSES) for (const b of BONUSES[tier][cls]) it(`${cls} ${b.at}: ${b.line}`, () => {
    const spots: [number, number][] = isRanged(cls) && !['halo', 'magmatotem', 'coneofcold', 'nova', 'holynova'].includes(b.skill) ? [[0, -7], [2.5, -7], [-2.5, -7]] : [[0, -1.6], [2.5, -1.6], [-2.5, -1.6]];
    const without = use(fight(cls, b.at - 1, spots, tier), b.skill), withIt = use(fight(cls, b.at, spots, tier), b.skill);
    const seen = (r: typeof withIt) => r.events.some(e => e.type === 'setBonus' && e.id === b.skill) || (!!b.ground && r.s.grounds?.some(g => g.id === b.skill));
    expect(withIt.events.some(e => e.type === 'ability' && e.id === b.skill)).toBe(true);
    expect(seen(without)).toBeFalsy(); expect(seen(withIt)).toBe(true);
    if (b.burst?.spread) expect(withIt.s.enemies.every(e => e.bleed > 0 || e.dots?.some(d => d.id === b.skill))).toBe(true);
    if (b.burst?.damage || b.ground) expect(withIt.events.filter(e => e.type === 'hit').length).toBeGreaterThan(without.events.filter(e => e.type === 'hit').length);
    if (b.heal) expect(withIt.s.player.hp / withIt.s.player.maxHp).toBeGreaterThan(without.s.player.hp / without.s.player.maxHp + 0.03);
  });
  it('drag enemies in close, but never a boss', () => {
    for (const type of ['goblin', 'hogger'] as const) {
      const s = fight('knight', 6, [[0, -2], [6, 0]]); s.enemies[1].type = type;
      const e = use(s, 'whirlwind', 1.2).s.enemies[1], far = Math.hypot(e.pos.x - camp.x, e.pos.z - camp.z);
      if (type === 'goblin') { expect(far).toBeLessThan(3.2); expect(far).toBeGreaterThan(0.8); } else expect(far).toBeGreaterThan(5.5);
    }
  });
  it('are as docs/mechanics.md lists them', () => {
    for (const tier of TIERS) for (const cls of CLASSES) if (hasSet(cls, tier)) expect(guide).toContain(`| ${SETS[tier][cls].name} | ${BONUSES[tier][cls].map(b => b.line).join(' | ')} |`);
  });
});
