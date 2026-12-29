import { describe, expect, it } from 'vitest';
import { MAX_LEVEL } from './tuning';
import { ARMOUR_KINDS, ARMOUR_OF, tiersOf, CLASSES, armourType, epicItem, heldBracket, rollItem, SETS, isSetPiece, setOf, setTier, starterGear, usable, type Item, type ItemKind } from './loot';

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

/** All of Tier 0 held, so blues are any (from level 50 they're its pieces till then). */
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

// Steve 2026-12-23: "50-60: tier 0".
it('from level 50 each blue is a piece of the class’s Tier 0 it lacks, till it has them all, or one for the hands, which no set has', () => {
  for (const cls of CLASSES) {
    const kinds = Object.keys(SETS[0][cls].pieces) as ItemKind[], have: Partial<Record<ItemKind, number>> = {}; let seed = 11, it: Item, hands = 0;
    for (let k = 0; k < 200 && Object.keys(have).length < kinds.length; k++) { [it, seed] = rollItem(seed, 48, k, 'blue', 50, cls, have); if (!ARMOUR_KINDS.includes(it.kind)) { expect(isSetPiece(it)).toBe(false); hands++; continue; }
      expect([setOf(it), setTier(it), it.rarity]).toEqual([cls, 0, 'blue']); expect(have[it.kind]).toBeUndefined(); have[it.kind] = heldBracket(it); }
    if (kinds.length) expect(hands, cls).toBeGreaterThan(0);
    expect(Object.keys(have).sort()).toEqual([...kinds].sort());
    for (const [base, lvl, held] of [[48, 50, have], [47, 49, {}], [20, 60, {}]] as const) for (let k = 0; k < 30; k++) { [it, seed] = rollItem(seed, base, k, 'blue', lvl, cls, held); expect(isSetPiece(it)).toBe(false); }
    for (const r of ['green', 'epic'] as const) for (let k = 0; k < 30; k++) { [it, seed] = rollItem(seed, 58, k, r, 60, cls, {}); expect(isSetPiece(it)).toBe(false); }
  }
});
