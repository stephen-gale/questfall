// What reputations look like (src/engine/reputation.ts): each faction's crest, its bar, and the Reputation screen's rows.
import { EXALTED, REPS, STANDINGS, placesOfRep, pointsWith, repOf, repsOf, standingWith, titleOf, within, type Era, type RepId, type Standing } from '../engine/reputation';
import { hasQuests } from '../engine/maps';
import { BIOME_LABEL } from '../engine/names';
import type { Faction } from '../engine/sides';
import type { Recent } from '../engine/types';
import { CRESTS } from './crests';

/** WoW's own colours for them. */
export const STANDING_COLOUR = ['#d8c840', '#3ec43e', '#22c492', '#3aa8f0', '#b878ff'] as const;
export const ERA_NAMES: Record<Era, string> = { old: 'Eastern Kingdom and Kalimdar', outland: 'Outland', northrend: 'Northrend' };
/** A faction's crest: its emblem on a hanging cloth of its tabard's colours. */
export const crest = (id: RepId, size = 40): string => { const [cloth, mark, glyph] = CRESTS[id];
  return `<svg class="crest" width="${size}" height="${size * 1.15}" viewBox="0 0 80 92" aria-hidden="true"><path d="M4 3h72v68L40 89 4 71z" fill="${cloth}" stroke="#0a090b" stroke-width="4"/><path d="M9 8h62v60L40 83 9 68z" fill="none" stroke="${mark}" stroke-opacity=".55" stroke-width="2"/><g transform="translate(16 14) scale(.094)" fill="${mark}"><path d="${glyph}"/></g></svg>`; };
export const standingName = (n: Standing) => `<span style="color:${STANDING_COLOUR[n]}">${STANDINGS[n]}</span>`;

type Known = Pick<Recent, 'reps'> | undefined;
const num = (n: number) => n.toLocaleString('en-GB');
/** Its bar: how far into the standing. */
export const repBar = (r: Known, id: RepId): string => { const n = standingWith(r, id), { got, of } = within(pointsWith(r, id));
  return `<span class="repbar"><i style="width:${got / of * 100}%;background-color:${STANDING_COLOUR[n]}"></i><em>${STANDINGS[n]}${n === EXALTED ? '' : ` · ${num(got)} / ${num(of)}`}</em></span>`; };
/** The rows, an era at a time, of those a character's met (or hasn't). */
export const repRows = (r: Known, side: Faction, met: boolean): { n: number; html: string } => {
  const ids = repsOf(side).filter(id => (pointsWith(r, id) > 0) === met);
  return { n: ids.length, html: (Object.keys(ERA_NAMES) as Era[]).map(era => {
    const of = ids.filter(id => repOf(id).era === era);
    return of.length ? `<h3 class="mounthead"><b>${ERA_NAMES[era]}</b></h3>${of.map(id => `<button class="rep" data-rep="${id}">${crest(id, 36)}<span><b>${REPS[id].name}</b>${repBar(r, id)}</span></button>`).join('')}` : '';
  }).join('') };
};
/** What the next standing brings. */
const BRINGS: Record<Exclude<Standing, 0>, string> = { 1: 'a purse of coins', 2: 'a rare item', 3: 'an epic item', 4: 'an epic item and a title' };
/** A faction, close to: what earns its reputation, and what's next (or its title to wear). */
export const repCard = (r: Known, id: RepId, side: Faction, wearing: boolean): string => {
  const n = standingWith(r, id), places = placesOfRep(id, side), list = (ks: typeof places, of: string) => ks.length ? `<p class="what"><b>${of}</b> ${ks.map(k => BIOME_LABEL[k]).join(', ')}</p>` : '';
  return `<div class="comptip">${crest(id, 72)}<h3>${REPS[id].name}</h3>${repBar(r, id)}</div>${list(places.filter(hasQuests), 'Quests')}${list(places.filter(k => !hasQuests(k)), 'Dungeons')}`
    + (n < EXALTED ? `<p class="what"><b>${STANDINGS[n + 1]}</b> ${BRINGS[(n + 1) as 1]}</p>` : `<button class="cgo${wearing ? ' alt' : ''}">${wearing ? 'Remove title' : `Wear “${titleOf(id)}”`}</button>`);
};
