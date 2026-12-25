// Talent icons: one that works on a skill wears that skill's own; every other has a picture of its own
// (scripts/icons/extras.py, public/talents/<class>_<talent>.webp).
import type { ClassId } from '../engine/loot';
import { CLASS_TALENTS } from '../engine/talents';
import { asset } from './asset';
import { iconFor } from './layout';

/** The skill whose icon a talent wears, if it works on one. */
export const skillOf = (cls: ClassId, talent: string) => { const t = CLASS_TALENTS[cls].find(x => x.id === talent); return t?.bonus?.skill ?? t?.mod?.skills[0]; };
/** A square icon, `size` px. */
export function talentIcon(cls: ClassId, talent: string, size = 56): string {
  const skill = skillOf(cls, talent);
  return `<span class="picon" style="width:${size}px;height:${size}px">${skill ? iconFor(skill) : `<img class="paint" src="${asset(`talents/${cls}_${talent}.webp`)}" alt="">`}</span>`;
}
