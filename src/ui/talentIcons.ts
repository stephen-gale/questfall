// Talent icons: the first to work on a skill wears that skill's own; every other has a picture of its own
// (scripts/icons/talents.py, public/talents/<class>_<talent>.webp).
import type { ClassId } from '../engine/loot';
import { CLASS_TALENTS } from '../engine/talents';
import { PASSIVES, type AbilityId, type Weapon } from '../engine/tuning';
import { asset } from './asset';
import { iconFor } from './layout';

const worn = new Map<ClassId, Map<string, AbilityId>>();
/** The skill whose icon a talent wears: the first of its class to work on that skill has it, the rest their own. */
export function skillOf(cls: ClassId, talent: string): AbilityId | undefined {
  let mine = worn.get(cls);
  if (!mine) {
    worn.set(cls, mine = new Map());
    const taken = new Set<AbilityId>();
    for (const t of CLASS_TALENTS[cls]) {
      const id = t.bonus?.skill ?? t.mod?.skills[0] ?? t.ready?.skills[0] ?? ([...PASSIVES[cls]] as AbilityId[]).find(p => p === t.id); // (or it is that passive: Reckoning)
      if (id && !taken.has(id)) { taken.add(id); mine.set(t.id, id); }
    }
  }
  return mine.get(talent);
}
/** The place behind each class's tree (a loading picture, public/vistas). */
export const TREE_BACK: Record<ClassId, string> = {
  knight: 'arathi', archer: 'nagrand', mage: 'dalaran', rogue: 'alterac', priest: 'scarletcathedral', warlock: 'hellfire', paladin: 'kingsreach', shaman: 'stormpeaks', druid: 'moonglade', dreadknight: 'icecrowncitadel',
};
/** A square icon, `size` px, with the weapon in hand if its skill shows one. */
export function talentIcon(cls: ClassId, talent: string, size = 56, weapon?: Weapon): string {
  const skill = skillOf(cls, talent);
  return `<span class="picon" style="width:${size}px;height:${size}px">${skill ? iconFor(skill, weapon) : `<img class="paint" src="${asset(`talents/${cls}_${talent}.webp`)}" alt="">`}</span>`;
}
