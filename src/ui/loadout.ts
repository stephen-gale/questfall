// Which skills are on the buttons (Steve 2026-12-23: "many skills to unlock but the player selects their load out"): one
// on the big button (one of the class's two builders) and four round it, from everything learnt. The three that pop up
// (after a dodge or a kill, on the nearly dead, the interrupt) take no slot. The Druid keeps one set for each form.
import { ABILITIES, type AbilityId } from '../engine/tuning';
import type { ClassId, Style } from '../engine/loot';
import { arcOf, bigsOf, slotSkillsOf } from './classes';

export const SLOTS_HELD = 4;
export interface Loadout { big: AbilityId; slots: AbilityId[] }
/** As kept with the character: what was picked (what's missing is filled in). */
export type Loadouts = Partial<Record<'main' | 'cat', { big?: AbilityId; slots?: AbilityId[] }>>;
/** Which of a class's sets a style uses. */
export const setFor = (cls: ClassId, style: Style) => (cls === 'druid' && style === 'two' ? 'cat' : 'main');

/** What's on the buttons: the picks still known, in their places, and any empty slot filled with the first learnt of the
 *  rest, so a new skill goes on by itself while there's room. */
export function loadoutOf(cls: ClassId, kept: Loadouts | undefined, set: 'main' | 'cat', knows: (id: AbilityId) => boolean): Loadout {
  const mine = kept?.[set] ?? kept?.main, bigs = bigsOf(cls), pool = slotSkillsOf(cls), arc = arcOf(cls);
  const big = mine?.big && bigs.includes(mine.big) && knows(mine.big) ? mine.big : bigs[0];
  const slots = [...new Set(mine?.slots ?? [])].filter(id => pool.includes(id) && knows(id)).slice(0, SLOTS_HELD);
  const rest = pool.filter(id => knows(id) && !slots.includes(id)).sort((a, b) => ABILITIES[a].level - ABILITIES[b].level).slice(0, SLOTS_HELD - slots.length);
  const place = (id: AbilityId) => { const k = arc.indexOf(id); return k < 0 ? arc.length : k; };
  return { big, slots: [...slots, ...rest.sort((a, b) => place(a) - place(b))] };
}
/** The loadout with `id` put in slot `k` (one already on a button changes places with what's there); a builder goes on
 *  the big button. */
export function withSkill(l: Loadout, cls: ClassId, id: AbilityId, k: number): Loadout {
  if (bigsOf(cls).includes(id)) return { ...l, big: id };
  const slots = [...l.slots], was = slots.indexOf(id), at = Math.min(k, slots.length);
  if (at === slots.length) { if (was < 0 && slots.length < SLOTS_HELD) slots.push(id); return { ...l, slots }; }
  if (was >= 0) slots[was] = slots[at];
  slots[at] = id;
  return { ...l, slots };
}

/** A set that works well together for each class, best first: the first four known are used. Only the playtest bot and the
 *  tests use these: the game no longer offers them (Steve 2026-12-27). */
export const SUGGESTED: Record<ClassId, { big: AbilityId; slots: AbilityId[] }> = {
  knight: { big: 'heroicleap', slots: ['bladestorm', 'mortalstrike', 'whirlwind', 'cleave', 'heroic', 'rend', 'thunderclap'] },
  archer: { big: 'disengage', slots: ['chimerashot', 'killcommand', 'explosiveshot', 'multishot', 'rapidfire', 'aimedshot', 'sting', 'arcane', 'trap'] },
  mage: { big: 'scorch', slots: ['meteor', 'pyroblast', 'flamestrike', 'blizzard', 'fireblast', 'missiles', 'coneofcold', 'ignite', 'nova'] },
  rogue: { big: 'shadowstep', slots: ['killingspree', 'envenom', 'sliceanddice', 'instantpoison', 'garrote', 'eviscerate', 'bladeflurry', 'sinister'] },
  priest: { big: 'penance', slots: ['halo', 'mindsear', 'swdeath', 'devouringplague', 'pwshield', 'holynova', 'mindblast', 'swpain'] },
  warlock: { big: 'chaosbolt', slots: ['inferno', 'seedofcorruption', 'curseofagony', 'immolate', 'rainoffire', 'corruption', 'shadowbolt', 'drainlife'] },
  paladin: { big: 'crusaderstrike', slots: ['avengingwrath', 'divinestorm', 'exorcism', 'avengersshield', 'sealcommand', 'consecration', 'judgement', 'flashoflight'] },
  shaman: { big: 'thunderstorm', slots: ['earthquake', 'lavaburst', 'flameshock', 'chainlightning', 'stormstrike', 'magmatotem', 'lightningbolt', 'healingstream'] },
  druid: { big: 'wildcharge', slots: ['berserk', 'thrash', 'mangle', 'swipe', 'rake', 'claw', 'roar'] },
  dreadknight: { big: 'runebreaker', slots: ['barrowlegion', 'hoarblast', 'gravehunger', 'plaguebolt', 'marrowcleave', 'rimestrike', 'blightstrike', 'defiledground'] },
};
/** The Druid's as a cat. */
export const SUGGESTED_CAT = { big: 'wildcharge' as AbilityId, slots: ['berserk', 'mangle', 'rip', 'shred', 'thrash', 'rake', 'swipe', 'claw'] as AbilityId[] };
export function suggested(cls: ClassId, set: 'main' | 'cat', knows: (id: AbilityId) => boolean): Loadout {
  const want = set === 'cat' ? SUGGESTED_CAT : SUGGESTED[cls];
  return loadoutOf(cls, { [set]: { big: want.big, slots: want.slots.filter(knows) } }, set, knows);
}
