// Talent icons: the first to work on a skill wears that skill's own; every other has a picture of its own
// (scripts/icons/talents.py, public/talents/<class>_<talent>.webp).
import type { ClassId } from '../engine/loot';
import { CLASS_TALENTS } from '../engine/talents';
import type { AbilityId } from '../engine/tuning';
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
      const id = t.bonus?.skill ?? t.mod?.skills[0] ?? t.ready?.skills[0];
      if (id && !taken.has(id)) { taken.add(id); mine.set(t.id, id); }
    }
  }
  return mine.get(talent);
}
/** The place behind each class's three trees (a loading picture, public/vistas): one in the tree's mood. */
export const TREE_BACK: Record<ClassId, [string, string, string]> = {
  knight: ['arathi', 'ragefire', 'ironforge'], archer: ['nagrand', 'redridge', 'jungle'], mage: ['dalaran', 'moltencore', 'icecrown'], rogue: ['alterac', 'cove', 'shadowfang'],
  priest: ['scarletcathedral', 'exodar', 'shadowmoon'], warlock: ['plague', 'hellfire', 'searinggorge'], paladin: ['silvermoon', 'kingsreach', 'scarletarmoury'],
  shaman: ['stormpeaks', 'durotar', 'zangarmarsh'], druid: ['sholazar', 'grizzly', 'moonglade'], dreadknight: ['naxxramas', 'icecrowncitadel', 'epl'],
};
/** A square icon, `size` px. */
export function talentIcon(cls: ClassId, talent: string, size = 56): string {
  const skill = skillOf(cls, talent);
  return `<span class="picon" style="width:${size}px;height:${size}px">${skill ? iconFor(skill) : `<img class="paint" src="${asset(`talents/${cls}_${talent}.webp`)}" alt="">`}</span>`;
}
