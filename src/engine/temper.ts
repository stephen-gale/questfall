// Who comes for you on sight and who leaves you be till you hit them, as WoW has each mob in its own place (Steve 2026-12-30): a kind by what it stands
// for there (a turtle bites in one zone and basks in the next), some by your side, and each rare elite and villain by its own name. The lists are
// temperList.ts, made from WoW's own tables by scripts/temper/temper.py; a kind they leave out goes by PASSIVE (tuning.ts).
import { sideOf, type Faction } from './sides';
import { ANGRY, CALM, CALM_NAMED, CALM_TO } from './temperList';
import { isBoss, PASSIVE, type EnemyType } from './tuning';
import type { Enemy, State } from './types';
import { zoneKind, type ZoneKind } from './world';

const setsOf = (rows: Readonly<Record<string, string>>) => new Map(Object.entries(rows).map(([z, l]) => [z, new Set(l.split(' '))]));
const calm = setsOf(CALM), angry = setsOf(ANGRY), calmTo = { alliance: setsOf(CALM_TO.alliance), horde: setsOf(CALM_TO.horde) };
const named = { both: new Set(CALM_NAMED.both), alliance: new Set(CALM_NAMED.alliance), horde: new Set(CALM_NAMED.horde) }, wild = new Set<EnemyType>(PASSIVE);

/** Whether a kind leaves you be in a place: everyone, or (`side`) those of your side too. */
export const leavesBe = (t: EnemyType, k: ZoneKind, side?: Faction): boolean =>
  !!calm.get(k)?.has(t) || (wild.has(t) && !angry.get(k)?.has(t)) || (!!side && !!calmTo[side].get(k)?.has(t));
/** Whether this one does: never a boss, a rival or his pet, one in a raid's fight or one called in. */
export function mild(s: State, e: Enemy): boolean {
  if (e.rival || e.foe || e.as || e.owner || isBoss(e.type)) return false;
  const side = sideOf(s.townSeed), own = e.rare ?? e.named;
  return own ? named.both.has(own) || named[side].has(own) : leavesBe(e.type, zoneKind(s.worldSeed), side);
}
