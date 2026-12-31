// What a kind of mob is drawn as in one place, where WoW's mob of that name there stands on another model than its kind's usual (Steve, 2026-12-30: "All 5";
// "which WoW model does each mob really use?" was never asked). It fights, moves its numbers and is counted as its kind: only the body, its moves and its voice are the
// other's. The list was made from WoW's own tables (each creature's display id and the model it names), then each set beside its picture: scripts/wow-maps/looks.txt.
// Which body, where: scripts/campcoats/bodies.txt.
import { DRAWN } from './campBodies';
import type { EnemyType } from '../engine/tuning';
import { CAMP_PEOPLE } from './campPeople';
import type { Person } from './costume';
import type { ModelKey } from './models';

export interface Drawn { model?: ModelKey; who?: Person; ghost?: boolean; tall?: number; shape?: EnemyType }
/** Every look there is in the table: a mob's coat (view.ts coatOf) from `FROM` up is its place here. */
export const LOOKS: Drawn[] = [];
export const FROM = 1000;
const HERE: Record<string, Partial<Record<EnemyType, number[]>>> = {};
for (const [place, row] of Object.entries(DRAWN)) {
  const here: Partial<Record<EnemyType, number[]>> = (HERE[place] = {});
  for (const bit of row.trim().split(/\s+/)) {
    const [kind, what] = bit.split('=') as [EnemyType, string];
    here[kind] = what === '!' ? (CAMP_PEOPLE[`${place} ${kind}`] ?? []).map(({ ghost, ...who }) => FROM - 1 + LOOKS.push({ who, ghost }))
      : what.split(',').map(w => { const [, model, tall, shape] = w.match(/^(\w+)(?:@([\d.]+))?(?:\/(\w+))?$/)!; return FROM - 1 + LOOKS.push({ model: model as ModelKey, tall: tall ? Number(tall) : undefined, shape: shape as EnemyType | undefined }); });
  }
}
/** Which of the looks a kind has in a place, if not its own. */
export const looksHere = (place: string, type: EnemyType): number[] | undefined => HERE[place]?.[type];
export const campLook = (coat: number): Drawn | undefined => LOOKS[coat - FROM];
/** The models a kind is drawn with in a place, for the tests: a person by their own row's name. */
export const drawnHere = (place: string, type: EnemyType): string[] | undefined => looksHere(place, type)?.map((n, i) => campLook(n)!.model ?? `person${i || ''}`);
