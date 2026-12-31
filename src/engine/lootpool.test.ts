import { describe, expect, it } from 'vitest';
import { MAX_LEVEL } from './tuning';
import { ARMOUR_KINDS, ARMOUR_OF, tiersOf, CLASSES, armourType, epicItem, heldBracket, heldOf, plainOf, rollItem, SETS, isSetPiece, starterGear, upgradeItem, usable, type Item, type ItemKind } from './loot';

// Steve (2026-12-15): nothing a class can't use ever drops for it (no plate for the Mage): every loot pool, every class.
describe('loot pools hold only usable items', () => {
  for (const cls of CLASSES) it(cls, () => {
    let seed = 7 + CLASSES.indexOf(cls);
    for (const lvl of [1, 5, 9, 10, 16, 22, 30, 45, 60]) for (const rarity of ['green', 'blue', 'epic'] as const) for (let k = 0; k < 150; k++) {
      let it; [it, seed] = rollItem(seed, Math.max(1, lvl - 2), k, rarity, lvl, cls, {}, lvl < 6 && k % 2 === 0);
      expect(usable(cls, it, lvl), `${cls} L${lvl}: ${it.name}`).toBe(true);
      if (armourType(it)) expect(armourType(it)).toBe(ARMOUR_OF[cls]);
    }
    for (const tier of tiersOf(cls)) for (const kind of Object.keys(SETS[tier][cls].pieces) as ItemKind[]) expect(usable(cls, epicItem(cls, kind, 1, tier)), `${cls} epic ${kind}`).toBe(true);
    for (const it of Object.values(starterGear(cls))) expect(usable(cls, it!, 1), `${cls} starter ${it!.name}`).toBe(true);
  });
});

/** The best of everything held. */
const all = Object.fromEntries((['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'one', 'shield', 'two', 'ranged', 'quiver', 'orb'] as ItemKind[]).map(k => [k, 6]));

// Drops once stopped at item level 30, the cap before 60.
it('drops keep pace with your level to 60, and never pass it', () => {
  let seed = 3;
  for (const lvl of [30, 40, 50, MAX_LEVEL]) for (const rarity of ['green', 'blue', 'epic'] as const) {
    let top = 0;
    for (let k = 0; k < 100; k++) {
      let it; [it, seed] = rollItem(seed, lvl - 2, k, rarity, lvl, 'knight', all);
      expect(it.level).toBeGreaterThanOrEqual(lvl - 2); top = Math.max(top, it.level);
    }
    expect(top, `${rarity} L${lvl}`).toBe(Math.min(MAX_LEVEL, lvl + 3));
  }
});

// Steve 2026-12-23: standalone epics at every level, "just better rares"; the class sets stay level 60's.
it('an epic off a set is a blue with more points at any level, and not a set piece', () => {
  const pts = (it: { stats: object }) => Object.values(it.stats).reduce((a: number, x: number) => a + x, 0);
  for (const cls of CLASSES) for (const lvl of [1, 12, 35, MAX_LEVEL]) for (let seed = 1; seed <= 40; seed++) {
    const [blue] = rollItem(seed, lvl, 1, 'blue', lvl, cls, all), [epic] = rollItem(seed, lvl, 1, 'epic', lvl, cls, all);
    expect([epic.kind, epic.level, epic.name]).toEqual([blue.kind, blue.level, blue.name]);
    expect(epic.rarity).toBe('epic'); expect(epic.suffixes).toHaveLength(2);
    expect(pts(epic), `${cls} L${lvl}`).toBeGreaterThan(pts(blue));
    if (lvl === MAX_LEVEL && ARMOUR_KINDS.includes(epic.kind)) expect(pts(epic)).toBeLessThan(pts(epicItem(cls, epic.kind, 1, tiersOf(cls).at(-1))));
    expect(isSetPiece(epic)).toBe(false); expect(heldBracket(epic)).toBe(heldBracket(blue));
  }
  expect(isSetPiece(epicItem('mage', 'chest', 1))).toBe(true);
});

// Steve 2026-12-29: set pieces come from their own bosses and packs (setDrops.ts), never from any mob about.
it('no roll is a piece of a set', () => {
  for (const cls of CLASSES) { let seed = 11, it: Item; for (const r of ['green', 'blue', 'epic'] as const) for (let k = 0; k < 60; k++) { [it, seed] = rollItem(seed, 55, k, r, 60, cls, {}); expect(isSetPiece(it)).toBe(false); } }
});

// Steve 2026-12-30: "I've picked up Blackened Defias gear so much. Is there a lack in different items to drop?"
it('what you hold already seldom drops again', () => {
  for (const cls of CLASSES) for (const lvl of [8, 15, 28, 45]) for (const rarity of ['green', 'blue'] as const) {
    let again = 0, seed = 5 + lvl, n = 0;
    for (let go = 0; go < 25; go++) { // (the first eight of a level, kept)
      const bag: Item[] = [];
      for (let k = 0; k < 8; k++) { let it; [it, seed] = rollItem(seed, lvl, 1000 * go + k * 7, rarity, lvl, cls, {}, false, undefined, undefined, heldOf(bag)); if (heldOf(bag).includes(plainOf(it))) again++; bag.push(it); n++; }
    }
    expect(again / n, `${cls} L${lvl} ${rarity}`).toBeLessThan(0.12);
  }
});
it('keeps either suit\'s name as a character is loaded', () => {
  for (const cls of ['rogue', 'knight', 'mage', 'shaman'] as const) { let seed = 3; for (const lvl of [5, 15, 25, 35, 45, 58]) for (const r of ['green', 'blue'] as const) for (let k = 0; k < 40; k++) { let it; [it, seed] = rollItem(seed, lvl, k, r, lvl, cls); expect(upgradeItem(it as unknown as Record<string, unknown>)!.name).toBe(it.name); } }
});
