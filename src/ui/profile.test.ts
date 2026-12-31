import { describe, expect, it } from 'vitest';
import type { Item } from '../engine/loot';
import { newAt, baseGap, addItem, against, bagSize, canTrain, openStacks, sell, compare, equip, hasLook, learnLook, lookKey, parseProfile, shownWorn, worth, type Profile } from './profile';
import { ARMOUR_OF, ARMOUR_SLOTS, CLASSES, epicItem, handsOf, levelScale, PRIMARY, isRanged, kitOf, ratingFor, rollItem, setTier, styleLevel } from '../engine/loot';
import { mods, xpToNext } from '../engine/talents';
import { newGame } from '../engine/testkit';
import { BAG, STYLE_LEVEL } from '../engine/tuning';
import { zone, zoneSeed } from '../engine/world';

const ring = (level: number, stats: Item['stats']): Item => ({ id: level, kind: 'chest', name: 'Test', level, suffixes: [], stats, material: 'plate', armour: 10 });

describe('gear comparison', () => {
  it("weighs attributes by class: a Knight's Strength, an Archer's Agility", () => {
    const str = ring(10, { str: 6 }), agi = ring(10, { agi: 6 });
    expect(worth('knight', str)).toBeGreaterThan(worth('knight', agi));
    expect(worth('archer', agi)).toBeGreaterThan(worth('archer', ring(10, { str: 6 })));
    // (A Knight wearing Agility sees the same level's Strength as better, and a higher level's Agility as worse than it.)
    const p = { cls: 'knight', level: 12, worn: { chest: agi }, bag: [] } as never;
    expect(compare(p, str)).toBe('up');
    const q = { cls: 'knight', level: 12, worn: { chest: str }, bag: [] } as never;
    expect(compare(q, ring(12, { agi: 7 }))).toBe('down');
  });
  it('goes by the armour you see, not the item level: a level up with the same armour and a point less Spirit is worse', () => {
    const worn = ring(7, { str: 2, spi: 3 }), next = ring(8, { str: 2, spi: 2 });
    expect(compare({ cls: 'knight', level: 8, worn: { chest: worn }, bag: [] } as never, next)).toBe('down');
    expect(compare({ cls: 'knight', level: 8, worn: { chest: worn }, bag: [] } as never, { ...next, armour: 12 })).toBe('up');
  });
  it('never lets a point or two of armour outweigh a real gain in the main attribute, for any class', () => {
    for (const cls of CLASSES) for (const level of [5, 19, 40, 60]) for (const kind of ARMOUR_SLOTS) {
      const material = ARMOUR_OF[cls], main = PRIMARY[cls], other = main === 'str' ? 'int' : 'str';
      const boots = (armour: number, stats: Item['stats']): Item => ({ id: armour, kind, name: 'Test', level, suffixes: [], stats, material, armour }) as Item;
      const p = { cls, level, worn: { [kind]: boots(4, { [other]: 3, spi: 2 }) }, bag: [] } as never;
      expect(compare(p, boots(3, { [main]: 7, spi: 2 })), `${cls} ${level} ${kind}`).toBe('up'); // (Steve's Blackened Defias Boots)
      expect(compare(p, boots(5, { [other]: 3, spi: 2 })), `${cls} ${level} ${kind}`).toBe('up'); // (all else the same, more armour's better)
    }
  });
  it("weighs a weapon's damage as the fight does: its worth in points is what those points would add", () => {
    for (const cls of CLASSES) for (const level of [12, 20, 40, 60]) {
      const far = isRanged(cls), main = PRIMARY[cls], slot = far ? 'ranged' : 'main';
      const arm = (lv: number, points: number): Item => ({ id: lv, kind: far ? 'ranged' : 'one', name: 'w', level: lv, weapon: cls === 'archer' ? 'bow' : far ? 'staff' : 'mace', damage: ratingFor(lv), suffixes: [], stats: { [main]: points } });
      const deals = (it: Item) => { const m = mods(newGame(1, 7, { level, xp: 0, cls, kit: kitOf({ [slot]: it }, cls) })); return m.out * (far ? m.shotDamage : 1) * (1 + m.crit); };
      const held = arm(level - 3, 20), better = arm(level, 20), points = baseGap({ cls, level, worn: { [slot]: held }, style: 'shield' }, better, held);
      expect(deals(better) / deals(held), `${cls} ${level}`).toBeGreaterThan(1);
      const by = Math.log(deals(better) / deals(held)) / (Math.log(deals(arm(level, 30)) / deals(better)) / 10);
      expect(points / by, `${cls} ${level}`).toBeGreaterThan(0.75); expect(points / by, `${cls} ${level}`).toBeLessThan(1.25);
    }
  });
  it('counts one of two weapons for half', () => {
    const arm = (id: number, level: number): Item => ({ id, kind: 'one', name: 'w', level, weapon: 'dagger', damage: ratingFor(level), suffixes: [], stats: {} });
    const main = arm(1, 20), off = arm(2, 20), one = { cls: 'rogue', level: 23, worn: { main }, style: 'shield' } as const, both = { ...one, worn: { main, off } };
    expect(baseGap(both, arm(3, 23), off) / baseGap(one, arm(3, 23), main)).toBeCloseTo(0.5, 1);
  });
  it("counts nothing for an attribute that isn't the class's: 1 of its own beats any amount", () => {
    const OTHER = { mage: ['int', 'agi'], priest: ['int', 'agi'], warlock: ['int', 'agi'], shaman: ['int', 'agi'], archer: ['agi', 'str'], rogue: ['agi', 'str'], druid: ['agi', 'str'], knight: ['str', 'int'], paladin: ['str', 'int'], dreadknight: ['str', 'int'] } as const;
    for (const cls of CLASSES) {
      const [own, other] = OTHER[cls], material = ARMOUR_OF[cls];
      const mine = { ...ring(10, { [own]: 1 }), material }, theirs = { ...ring(10, { [other]: 99 }), material };
      expect(compare({ cls, level: 12, worn: { chest: theirs }, bag: [] } as never, mine), cls).toBe('up');
      expect(compare({ cls, level: 12, worn: { chest: mine }, bag: [] } as never, theirs), cls).toBe('down');
      expect(compare({ cls, level: 12, worn: { chest: { ...mine, stats: {} } }, bag: [] } as never, theirs), cls).toBe('same');
    }
  });
  it('goes by attributes alone for an orb, which has no armour or damage: a higher item level gains nothing', () => {
    const orb = (level: number, stats: Item['stats']): Item => ({ id: level, kind: 'orb', name: 'Orb', level, suffixes: [], stats });
    const p = { cls: 'warlock', level: 60, worn: { quiver: orb(20, { int: 1 }) }, bag: [], skills: ['orb', 'quiver'] } as never;
    expect(compare(p, orb(30, { agi: 20 }))).toBe('down');
    expect(compare(p, orb(20, { int: 2 }))).toBe('up');
  });
});

describe('transmog', () => {
  it("collects only your class's set armour, for good, and shows a picked look over what's worn", () => {
    const p = { cls: 'knight', level: 60, worn: { chest: ring(36, {}) }, bag: [] } as unknown as Profile;
    expect(learnLook(p, ring(36, {}))).toBe(false); // (not of a set)
    expect(learnLook(p, epicItem('mage', 'chest', 1, 2))).toBe(false); // (another class's)
    expect(learnLook(p, rollItem(3, 60, 1, 'epic', 60, 'knight', {}, false, undefined, true)[0])).toBe(false); // (a weapon)
    expect(learnLook(p, epicItem('knight', 'chest', 1, 0))).toBe(true); expect(learnLook(p, epicItem('knight', 'chest', 2, 0))).toBe(false);
    learnLook(p, epicItem('knight', 'chest', 3, 12));
    expect(p.looks).toEqual(['chest:t0', 'chest:t12']);
    p.mog = { chest: 12 };
    expect(setTier(shownWorn(p).chest)).toBe(12); expect(p.worn.chest!.level).toBe(36); // (only how it's shown)
    p.mog = { chest: 5 }; expect(shownWorn(p).chest).toBe(p.worn.chest); // (a look not collected: its own)
  });
  it("drops looks saved when any armour's could be worn, keeping the sets' held", () => {
    const p = parseProfile(JSON.stringify({ cls: 'knight', cap60: true, slots8: true, level: 60, xp: 0, talents: {}, worn: { chest: epicItem('knight', 'chest', 1, 2) }, bag: [], nextItem: 9, looks: ['chest:3', 'head:5'], mog: { chest: 3 } }));
    expect(p.looks).toEqual(['chest:t2']); expect(p.mog).toBeUndefined();
    expect(parseProfile(JSON.stringify({ ...p, mog: { chest: 2 } })).mog).toEqual({ chest: 2 });
  });
  it('gives a character from before bracers and belts its own, no weaker for it', () => {
    const six = ['head', 'shoulders', 'chest', 'hands', 'legs', 'feet'] as const, old = { cls: 'mage', cap60: true, level: 60, bag: [], nextItem: 9 };
    // A set worn whole is still whole, and so is one found (its looks).
    const set = parseProfile(JSON.stringify({ ...old, worn: Object.fromEntries(six.map((k, i) => [k, epicItem('mage', k, i, 3)])), looks: six.map(k => lookKey(k, 5)) }));
    expect(ARMOUR_SLOTS.map(sl => setTier(set.worn[sl]))).toEqual(ARMOUR_SLOTS.map(() => 3));
    for (const sl of ARMOUR_SLOTS) for (const t of [3, 5] as const) expect(hasLook(set, sl, t), `${sl} ${t}`).toBe(true);
    // Greens as they were rolled before: a point's weight and more armour each.
    const green = (kind: Item['kind'], share: number): Item => ({ id: 1, kind, name: `Umbral ${kind} of the Owl`, level: 35, material: 'cloth', armour: Math.round(share * 8 * levelScale(35) * 0.6), suffixes: ['of the Owl'], stats: { int: 9, spi: 9 } });
    const worn = { head: green('head', 0.6), shoulders: green('shoulders', 0.6), chest: green('chest', 1), hands: green('hands', 0.5), legs: green('legs', 0.8), feet: green('feet', 0.5) };
    const p = parseProfile(JSON.stringify({ ...old, level: 35, worn })), sum = (w: object, of: (i: Item) => number) => Object.values(w).reduce((t, i) => t + of(i as Item), 0);
    expect(p.worn.wrists!.name).toBe('Windchaser Cuffs of the Owl'); expect(p.worn.waist!.name).toBe('Windchaser Cinch of the Owl'); expect(p.worn.waist!.id).not.toBe(p.worn.wrists!.id);
    for (const of of [(i: Item) => i.armour!, (i: Item) => i.stats.int! + i.stats.spi!]) expect(Math.abs(sum(p.worn, of) / sum(worn, of) - 1)).toBeLessThan(0.04);
    expect(parseProfile(JSON.stringify(p)).worn).toEqual(p.worn); // (once only)
    expect(parseProfile(JSON.stringify({ cls: 'knight' })).worn.wrists).toBeUndefined();
  });
  it('every city has a blacksmith (the wardrobe)', () => {
    for (let s = 1; s <= 40; s++) expect(zone(zoneSeed(s * 7919, 'town')).town!.pieces.some(q => q.kind.startsWith('t_blacksmith_'))).toBe(true);
  }, 120000); // (forty cities laid out: about 5 s on a slow machine)
});

describe('off hand', () => {
  const sword: Item = { id: 0, kind: 'one', weapon: 'sword', name: 'Blade', level: 5, quality: 'common', stats: {}, damage: 5 } as unknown as Item;
  it('only classes that dual wield wear a one-hander in the off hand', () => {
    expect(handsOf('knight', 'one', 99)).toEqual(['main', 'off']);
    expect(handsOf('rogue', 'one', 99)).toEqual(['main', 'off']);
    expect(handsOf('paladin', 'one', 99)).toEqual(['main']);
    expect(handsOf('druid', 'one', 99)).toEqual(['main']);
    // No off hand to choose until Dual Wield's learnt (Steve, 2026-12-18).
    expect(handsOf('knight', 'one', STYLE_LEVEL.dual - 1)).toEqual(['main']);
    expect(handsOf('knight', 'one', STYLE_LEVEL.dual)).toEqual(['main', 'off']);
    expect(handsOf('rogue', 'one', styleLevel('rogue', 'dual') - 1)).toEqual(['main']);
  });
  it('the same greys stack, 64 a slot, a full bag or not; ones from before stacks are stacked on loading', () => {
    const rag = (id: number, name = 'Rag'): Item => ({ id, kind: 'junk', name, level: 5, rarity: 'poor', value: 3, suffixes: [], stats: {} });
    const p = parseProfile(JSON.stringify({ cls: 'knight', level: 5, bag: [rag(1), rag(2), rag(3, 'Fang')], nextItem: 9 }));
    expect(p.bag.map(i => [i.name, i.count ?? 1, i.value])).toEqual([['Rag', 2, 6], ['Fang', 1, 3]]);
    while (p.bag.length < bagSize(p)) addItem(p, rag(0, `Odd ${p.bag.length}`));
    for (let k = 0; k < BAG.stack - 2; k++) expect(addItem(p, rag(0))).toBe('bag');
    expect(p.bag[0].count).toBe(BAG.stack); expect(p.bag).toHaveLength(bagSize(p));
    expect(openStacks(p)).not.toContain('Rag'); expect(addItem(p, rag(0))).toBe('lost'); // (that one full, and no slot for another)
    expect(sell(p, p.bag[0].id)).toBe(BAG.stack * 3);
  });
  it('compares a one-hander only with the main hand until Dual Wield is learnt', () => {
    const held = { ...sword, id: 1, name: 'Held' } as Item, p = { cls: 'knight', level: STYLE_LEVEL.dual - 1, worn: { main: held } } as unknown as Profile;
    expect(against(p, sword)).toBe(held); // (not the empty off hand)
    p.level = STYLE_LEVEL.dual;
    expect(against(p, sword)).toBe(held); // (bought at the trainer, not given by level: Steve 2026-12-21)
    p.skills = ['dual'];
    expect(against(p, sword)).toBeUndefined();
  });
  it("a Paladin's off-hand weapon from an old save goes back into the bag, and equip won't put one there", () => {
    const p = parseProfile(JSON.stringify({ cls: 'paladin', level: 20, worn: { off: { ...sword, id: 7 } }, bag: [{ ...sword, id: 8 }], nextItem: 9 }));
    expect(p.worn.off).toBeUndefined();
    expect(p.bag.map(i => i.id)).toContain(7);
    equip(p, 8, 'off');
    expect(p.worn.off).toBeUndefined();
    expect(p.worn.main?.id).toBe(8);
  });
  it('a character from when the cap was 30 is moved onto the 60 scale once, its gear too (30 is 60)', () => {
    const p = parseProfile(JSON.stringify({ cls: 'knight', level: 10, xp: 500, worn: { main: { ...sword, id: 7, level: 10 } }, bag: [{ ...sword, id: 8, level: 30 }], nextItem: 9 }));
    expect(p.level).toBe(20); expect(p.xp).toBe(0); expect(p.worn.main?.level).toBe(20); expect(p.bag[0].level).toBe(60); expect(p.cap60).toBe(true);
    expect(parseProfile(JSON.stringify(p)).level).toBe(20); // (only once)
    expect(parseProfile(JSON.stringify({ cls: 'mage' })).level).toBe(1); // (a new one)
  });
  it('XP saved before it was shown ten times bigger is multiplied up, once (Steve 2026-12-20)', () => {
    const p = parseProfile(JSON.stringify({ cls: 'knight', cap60: true, xpCurve: 2, level: 9, xp: 140 }));
    expect(p.xp).toBe(1400); expect(parseProfile(JSON.stringify(p)).xp).toBe(1400);
  });
});

describe('a character saved while the opening moves came sooner (2026-12-23)', () => {
  it('keeps the second move, and its damage over time goes back a rank, once only', () => {
    const p = parseProfile(JSON.stringify({ cls: 'mage', cap60: true, dots4: true, level: 21, xp: 0, trained: ['ignite'], ranks: { ignite: 4 } }));
    expect(p.trained).toContain('fireblast'); expect(p.ranks).toEqual({ ignite: 3 }); // (third at 20)
    expect(parseProfile(JSON.stringify(p)).ranks).toEqual({ ignite: 3 });
  });
});

describe('the seven bags (2026-12-28)', () => {
  const old = (bags?: number) => parseProfile(JSON.stringify({ cls: 'knight', cap60: true, level: 30, xp: 0, trained: [], bags }));
  it('starts at 8 slots and gains 4 with each bag, up to 32', () => {
    const p = parseProfile(JSON.stringify({ cls: 'knight' }));
    expect([...Array(BAG.bags.length + 1).keys()].map(n => bagSize({ ...p, bags: (p.bags ?? 0) + n }))).toEqual([8, 12, 16, 20, 24, 28, 32]);
  });
  it('keeps as many bags as an older character had bought, each at its new size', () => {
    expect([0, 1, 2, 3, 4].map(n => bagSize(old(n)))).toEqual([8, 12, 16, 20, 24]);
  });
});

describe('whether the trainer has anything for you', () => {
  it("asks for the level and the money, and stops once it's all bought", () => {
    const p = (o: object) => parseProfile(JSON.stringify({ cls: 'knight', cap60: true, xp: 0, ...o }));
    expect(canTrain(p({ level: 1, gold: 99999 }))).toBe(false);
    expect(canTrain(p({ level: 8, gold: 0 }))).toBe(false);
    expect(canTrain(p({ level: 8, gold: 99999 }))).toBe(true);
    expect([1, 2, 3, 4, 5, 6].filter(l => newAt('priest', l))).toEqual([2, 4, 6]); // (said as new only at the level it comes)
  });
});

describe('a character saved before levels took twice as long (2026-12-30)', () => {
  it('keeps its level and how full its bar was, once', () => {
    for (const [level, before] of [[3, 720], [7, 2800], [30, xpToNext(30) / 2]]) {
      const p = parseProfile(JSON.stringify({ cls: 'knight', cap60: true, xpScale: 10, level, xp: Math.round(before * 0.4) }));
      expect(p.level).toBe(level);
      expect(p.xp / xpToNext(level), `level ${level}`).toBeCloseTo(0.4, 2);
      expect(parseProfile(JSON.stringify(p)).xp).toBe(p.xp);
    }
  });
});
