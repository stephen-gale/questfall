// The Death Knight's beginning: WoW's own (Steve 2026-12-26: "Do death knights start"), at the gates of Acherus in the Scarlet
// Enclave, from level 1 as every class (Steve 2026-12-30; 55 till then): four of its quests, one after another, on the Lich King's word, with a visit
// to the trainer in the city after the first; then Mograine sends them to the trainer in the
// city; from there on the board, as everybody else. The words: RISEN_STORY in story.ts. Nobody else is flown there (`barred`).
import { ARMOUR_SLOTS, handsOf, rollItem, type ClassId, type GearSlot, type Item } from './loot';
import type { MarkKind } from './landmarks';
import type { QuestId } from './talents';
import type { WildKind } from './world';

export const WAKING = {
  /** The level they woke at till 2026-12-30: that of the Acherus suit, and of anyone made then and never played. */
  was: 55,
  zone: 'enclave' as WildKind,
  mark: 'acherus' as MarkKind,
  /** In front of the door, in metres from its middle. */
  door: 12,
  /** (`trainer`: the visit there, passed over by whoever has been and learnt all they can.) */
  quests: ['havenarrows', 'trainer', 'lightspoint', 'crusaderskulls', 'guardian_valroth'] as QuestId[],
  /** What they had in the purse, in copper, waking at that level. */
  gold: 50000,
};

/** Whether a zone is one a class never goes to: the Enclave, the Death Knights' alone. */
export const barred = (k: string, cls: ClassId = 'knight') => k === WAKING.zone && cls !== 'dreadknight';

/** What the Knights of the Ebon Blade are raised in: a green in every armour slot and a two-handed sword, all of level 55. */
export function risenGear(): Partial<Record<GearSlot, Item>> {
  const out: Partial<Record<GearSlot, Item>> = {};
  const want: GearSlot[] = [...ARMOUR_SLOTS, 'two'];
  let seed = 1224, id = 1;
  for (let n = 0; n < 4000 && want.some(sl => !out[sl]); n++) {
    let it: Item;
    [it, seed] = rollItem(seed, WAKING.was - 5, id, 'green', WAKING.was, 'dreadknight');
    if (it.level > WAKING.was || !it.stats.str || (it.weapon ? it.kind !== 'two' || it.weapon !== 'sword' : false)) continue;
    const slot = handsOf('dreadknight', it.kind, WAKING.was)[0];
    if (!want.includes(slot) || out[slot]) continue;
    out[slot] = it; id++;
  }
  return out;
}
