// What reputations look like (src/engine/reputation.ts): each faction's crest, its bar, and the Reputation screen's rows.
import { TITLES } from './titles';
import { EXALTED, REPS, STANDINGS, placesOfRep, pointsWith, repOf, repsOf, standingWith, within, type Era, type RepId, type Standing } from '../engine/reputation';
import { hasQuests } from '../engine/maps';
import { questsFor } from '../engine/maps/pact';
import { BIOME_LABEL } from '../engine/names';
import type { Faction } from '../engine/sides';
import type { Recent } from '../engine/types';
import { asset } from './asset';

/** WoW's own colours for them. */
export const STANDING_COLOUR = ['#d8c840', '#3ec43e', '#22c492', '#3aa8f0', '#b878ff'] as const;
export const ERA_NAMES: Record<Era, string> = { old: 'Eastern Kingdom and Kalimdor', outland: 'Outland', northrend: 'Northrend' };
/** Who drew the glyphs the crests' emblems are put together from (scripts/crests.py). */
export const CREST_AUTHORS = ['carl-olsen', 'delapouite', 'lorc', 'sparker'];
/** A faction's crest: its emblem on a hanging banner of its tabard's colours, painted by scripts/crests.py. */
export const crest = (id: RepId, size = 40): string => `<img class="crest" src="${asset(`crests/${id}.webp`)}" width="${size}" height="${Math.round(size * 1.15)}" alt="">`;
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
    return of.length ? `<h3 class="mounthead"><b>${ERA_NAMES[era]}</b></h3>${of.map(id => `<button class="rep" data-rep="${id}">${crest(id, 42)}<span><b>${REPS[id].name}</b>${repBar(r, id)}</span></button>`).join('')}` : '';
  }).join('') };
};
/** A faction, close to: what earns its reputation. */
export const repCard = (r: Known, id: RepId, side: Faction): string => {
  const places = placesOfRep(id, side), list = (ks: typeof places, of: string) => ks.length ? `<p class="what"><b>${of}</b> ${ks.map(k => BIOME_LABEL[k]).join(', ')}</p>` : '';
  return `<div class="comptip">${crest(id, 72)}<h3>${REPS[id].name}</h3>${repBar(r, id)}</div>${list(places.filter(k => hasQuests(k) && questsFor(k, side)), 'Quests')}${list(places.filter(k => !hasQuests(k)), 'Dungeons')}<p class="what"><b>Exalted</b> Title: ${TITLES.find(t => t.rep === id)?.text}</p>`;
};
