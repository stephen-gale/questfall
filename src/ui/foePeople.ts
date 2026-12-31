// Who's drawn as whom in the raids' fights that aren't one boss (encounters.ts): the Trial of the Crusader's twenty-eight champions, each in
// their side's own Tier 9 as WoW dressed them, and the gunships' crews in their own uniforms, all drawn by the tailor after WoW's own models
// (scripts/villains/foes.txt). The census: docs/raid-encounters.md.
import { CHAMPIONS } from '../engine/encounters';
import type { EnemyType } from '../engine/tuning';
import type { Person } from './costume';
import { FOE_CLOTHES } from './foeClothes';
import { LORD_PEOPLE } from './lordPeople';

const SHADOW = new Set(Object.values(CHAMPIONS).flat().flatMap(([role, name]) => role === 'shadow' ? [name] : []));
export const FOE_PEOPLE: Readonly<Record<string, Person>> =
  Object.fromEntries(Object.entries(FOE_CLOTHES).map(([name, p]): [string, Person] => [name, SHADOW.has(name) ? { ...p, shadow: true } : p]));
/** The bosses drawn as people, dressed piece by piece on the players' own figure, by kind. */
export const BOSS_PEOPLE: Partial<Record<EnemyType, Person>> = { ...LORD_PEOPLE, overlord: FOE_PEOPLE['High Overlord Saurfang'], wushoolay: FOE_PEOPLE.Wushoolay };
