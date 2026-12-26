// A Hunter shoots what her race does (Steve 2026-12-26: "have it so they don't have proficiency for it so it doesn't drop").
import { describe, expect, it } from 'vitest';
import { armsAt, BOSS_ARMS } from '../engine/bossLoot';
import { epicItem, rollItem, setTier, starterGear, tiersOf, toShot, type ShotWith } from '../engine/loot';
import { WEAPON_TYPES } from '../engine/tuning';
import { parseProfile } from './profile';
import { RACES_FOR, shotOf } from './races';

const KINDS: ShotWith[] = ['bow', 'crossbow', 'gun'];
/** What each finds: a gun's only guns, the others bows and crossbows both. */
const FINDS: Record<ShotWith, ShotWith[]> = { bow: ['bow', 'crossbow'], crossbow: ['bow', 'crossbow'], gun: ['gun'] };

describe("a Hunter's weapon goes by her race", () => {
  it('starts as WoW: Dwarves and Tauren guns, Draenei crossbows, everyone else bows', () => {
    expect(Object.fromEntries(RACES_FOR.archer.map(race => [race, shotOf({ race })]))).toEqual({
      dwarf: 'gun', nightelf: 'bow', draenei: 'crossbow', orc: 'bow', troll: 'bow', tauren: 'gun', bloodelf: 'bow' });
  });
  it('guns drop for Dwarves and Tauren, bows and crossbows both for the rest, at every level, and as often', () => {
    for (let level = 1; level <= 60; level += 10) {
      const counts = KINDS.map(shot => {
        let s = 7 + level, n = 0; const seen = new Set<string>();
        for (let i = 0; i < 400; i++) {
          let it; [it, s] = rollItem(s, level, i, i % 3 ? 'green' : 'blue', level, 'archer', undefined, false, undefined, shot);
          if (it.kind === 'ranged') { n++; seen.add(it.weapon!); }
        }
        expect([...seen].sort(), `${shot} at ${level}`).toEqual(FINDS[shot]);
        return n;
      });
      expect(counts[0], `at ${level}`).toBeGreaterThan(10);
      expect(new Set(counts).size, `at ${level}: ${counts}`).toBe(1);
    }
  });
  it('every set has one of each kind, known as a piece of it', () => {
    for (const t of tiersOf('archer')) {
      const all = KINDS.map(shot => epicItem('archer', 'ranged', 1, t, shot));
      expect(all.map(i => i.weapon)).toEqual(KINDS);
      expect(new Set(all.map(i => i.name)).size, all.map(i => i.name).join()).toBe(3);
      for (const i of all) expect(setTier(i), i.name).toBe(t);
    }
  });
  it("a boss's page and his leavings show only what she can use", () => {
    const bosses = [...new Set(BOSS_ARMS.flatMap(a => a.from))] as Parameters<typeof armsAt>[0];
    for (const shot of KINDS) {
      const ranged = armsAt(bosses, 'archer', shot).filter(a => a.kind === 'ranged');
      expect(ranged.length).toBeGreaterThan(5);
      expect([...new Set(ranged.map(a => a.weapon))].sort()).toEqual(FINDS[shot]);
    }
  });
  it('no race hits harder for it', () => {
    expect(KINDS.map(k => WEAPON_TYPES[k].crit)).toEqual([0, 0, 0]);
  });
  it("a Hunter from before finds her ordinary weapons turned, with the same stats; a boss's own stays", () => {
    const old = starterGear('archer').ranged!;
    const blue = rollBow('blue'), set = epicItem('archer', 'ranged', 3, 2, 'bow');
    const boss = { id: 4, kind: 'ranged', name: "Striker's Mark", level: 60, rarity: 'epic', weapon: 'bow', suffixes: [], stats: { agi: 20 } } as const;
    const p = parseProfile(JSON.stringify({ cls: 'archer', race: 'dwarf', cap60: true, xpScale: 10, level: 60, name: 'T', worn: { ranged: blue }, bag: [old, set, boss], skills: [] }));
    expect(p.worn.ranged).toMatchObject({ weapon: 'gun', stats: blue.stats, level: blue.level, rarity: 'blue' });
    expect(p.worn.ranged!.name).not.toBe(blue.name);
    const kept = p.bag.filter(i => i.kind === 'ranged');
    expect(kept.find(i => i.id === old.id)).toMatchObject({ weapon: 'gun', name: 'Old Blunderbuss' });
    expect(setTier(kept.find(i => i.id === 3))).toBe(2); expect(kept.find(i => i.id === 3)!.weapon).toBe('gun');
    expect(kept.find(i => i.id === 4)).toMatchObject({ weapon: 'bow', name: "Striker's Mark" });
    expect(toShot(blue, 'bow', () => false)).toBe(blue); expect(toShot(blue, 'crossbow', () => false)).toBe(blue);
  });
});

function rollBow(rarity: 'blue') {
  for (let s = 1; ; s += 13) { const [it] = rollItem(s, 45, 2, rarity, 45, 'archer'); if (it.kind === 'ranged') return it; }
}
