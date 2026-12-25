// The Dread Knight's beginning (2026-12-24; our own, not WoW's): not a new recruit but a warrior of long ago, woken at
// level 55 under a burial hill in Deadwinds Pass. Three quests out there, one after another, then the trainer in the city;
// from there on the board, as everybody else. The words: RISEN_STORY in story.ts. The hill: 'wakingbarrow' (landmarks.ts).
import { ARMOUR_SLOTS, handsOf, rollItem, type GearSlot, type Item } from './loot';
import type { MarkKind } from './landmarks';
import type { QuestId } from './talents';
import type { WildKind } from './world';

export const WAKING = {
  level: 55,
  zone: 'deadwind' as WildKind,
  mark: 'wakingbarrow' as MarkKind,
  /** In front of the door, in metres from the hill's middle. */
  door: 5.5,
  quests: ['barrowdead', 'barrowgoods', 'guardian_twinmage'] as QuestId[],
  /** In the purse from the start, in copper: something for the trainer. */
  gold: 50000,
};

/** What he was buried in: a green in every armour slot and a two-handed sword, all of his level. */
export function risenGear(): Partial<Record<GearSlot, Item>> {
  const out: Partial<Record<GearSlot, Item>> = {};
  const want: GearSlot[] = [...ARMOUR_SLOTS, 'two'];
  let seed = 1224, id = 1;
  for (let n = 0; n < 4000 && want.some(sl => !out[sl]); n++) {
    let it: Item;
    [it, seed] = rollItem(seed, WAKING.level - 5, id, 'green', WAKING.level, 'dreadknight');
    if (it.level > WAKING.level || !it.stats.str || (it.weapon ? it.kind !== 'two' || it.weapon !== 'sword' : false)) continue;
    const slot = handsOf('dreadknight', it.kind, WAKING.level)[0];
    if (!want.includes(slot) || out[slot]) continue;
    out[slot] = it; id++;
  }
  return out;
}
