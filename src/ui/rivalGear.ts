// What a rival adventurer wears (rivals.ts): a set of his class's gear of about his level, rolled as your own drops are,
// each piece from his own seed so he looks the same all through.
import { ARMOUR_SLOTS, CLASS_GEAR, epicItem, isRanged, SETS, rollItem, type ClassId, type GearSlot, type Item, type ItemKind, type Style } from '../engine/loot';
import { shotOf } from './races';
import type { Rival } from '../engine/rivals';

/** How each class fights: the pieces in his hands, and the style they make. */
const HANDS: Partial<Record<ClassId, [GearSlot, ItemKind][]>> = { knight: [['two', 'two']], rogue: [['main', 'one'], ['off', 'one']], druid: [['two', 'two']], archer: [['ranged', 'ranged'], ['quiver', 'quiver']] };
export const rivalStyle = (cls: ClassId): Style => cls === 'rogue' ? 'dual' : isRanged(cls) ? 'shield' : 'two';

export function rivalGear(r: Rival, level: number): { worn: Partial<Record<GearSlot, Item>>; style: Style } {
  const worn: Partial<Record<GearSlot, Item>> = {}, want: [GearSlot, ItemKind][] = [...ARMOUR_SLOTS.map((s): [GearSlot, ItemKind] => [s, s as ItemKind]), ...(HANDS[r.cls] ?? [['ranged', 'ranged'], ['quiver', 'orb']] as [GearSlot, ItemKind][])];
  let seed = r.seed;
  for (const [slot, kind] of want) {
    if (!CLASS_GEAR[r.cls].kinds.includes(kind) || ((slot === 'head' || slot === 'shoulders') && level < 20)) continue; // (helms and shoulders from 20, as yours)
    for (let n = 0; n < 200 && !worn[slot]; n++) { // (rolled till it's the kind wanted)
      let it: Item; [it, seed] = rollItem(seed, Math.max(1, level - 5), 9e6 + (r.seed % 1e6), 'green', 99, r.cls, undefined, false, undefined, shotOf(r));
      if (it.kind === kind) worn[slot] = it;
    }
  }
  return { worn, style: rivalStyle(r.cls) };
}

/** What the Faction Champions wear (encounters.ts): the whole of their class's Tier 9, as WoW dressed them, and the weapon it comes with. */
export function championGear(cls: ClassId): { worn: Partial<Record<GearSlot, Item>>; style: Style } {
  const has = SETS[TIER_9][cls]?.pieces ?? {}, hands = HANDS[cls] ?? [['ranged', 'ranged']] as [GearSlot, ItemKind][];
  return { worn: Object.fromEntries([...ARMOUR_SLOTS.map((s): [GearSlot, ItemKind] => [s, s as ItemKind]), ...hands].filter(([, k]) => has[k]).map(([s, k], n) => [s, epicItem(cls, k, 8e6 + n, TIER_9)])), style: rivalStyle(cls) };
}
const TIER_9 = 11; // (SetTier: Trial of the Crusader's)
