// The Death Knight's beginning: WoW's own (Steve 2026-12-26: "Do death knights start"), at the gates of Acherus in the Scarlet
// Enclave, at level 55: four of its quests, one after another, on the Lich King's word, then Mograine sends them to the trainer in the
// city; from there on the board, as everybody else. The words: RISEN_STORY in story.ts. Nobody else is flown there (`barred`).
import { ARMOUR_SLOTS, handsOf, rollItem, type ClassId, type GearSlot, type Item } from './loot';
import type { MarkKind } from './landmarks';
import type { QuestId } from './talents';
import type { WildKind } from './world';

export const WAKING = {
  level: 55,
  zone: 'enclave' as WildKind,
  mark: 'acherus' as MarkKind,
  /** In front of the door, in metres from its middle. */
  door: 12,
  quests: ['havenarrows', 'lightspoint', 'crusaderskulls', 'guardian_valroth'] as QuestId[],
  /** In the purse from the start, in copper: something for the trainer. */
  gold: 50000,
};

/** Whether a zone is one a class never goes to: the Enclave, the Death Knights' alone. */
export const barred = (k: string, cls: ClassId = 'knight') => k === WAKING.zone && cls !== 'dreadknight';

/** What he was raised in: a green in every armour slot and a two-handed sword, all of his level. */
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
