// What reputations look like (src/engine/reputation.ts): each faction's crest, its bar, and the Reputation screen's rows.
import { TITLES } from './titles';
import { EXALTED, REPS, STANDINGS, placesOfRep, pointsWith, repOf, repsOf, standingWith, within, type Era, type RepId, type Standing } from '../engine/reputation';
import { hasQuests } from '../engine/maps';
import { questsFor } from '../engine/maps/pact';
import { BIOME_LABEL } from '../engine/names';
import { CITY_LABEL, type Faction } from '../engine/sides';
import { MOUNT_IDS, RACE_MOUNTS, mountDef, soldAt } from '../engine/mounts';
import { RACE_NAMES, type RaceId } from './races';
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
/** The mounts a standing opens at a market: a faction's own by name, or a race's (not your own, which needs none). */
const mountsBy = (id: RepId, race: string): string => ([3, 4] as const).map(at => {
  const own = Object.entries(RACE_MOUNTS).find(([, m]) => m.rep === id && m.race !== race), names = [...MOUNT_IDS.filter(m => { const n = mountDef(m).rep; return n?.at === at && n.of.includes(id); }).map(m => mountDef(m).name), ...(own && at === EXALTED ? [`${RACE_NAMES[own[1].race as RaceId]} mounts`] : [])];
  return names.length ? `<p class="what"><b>${STANDINGS[at]}</b> ${names.join(', ')}, sold in ${own ? CITY_LABEL[own[1].city] : CITY_LABEL[soldAt(MOUNT_IDS.find(m => mountDef(m).rep?.of.includes(id))!)[0]]}</p>` : '';
}).join('');
/** A faction, close to: what earns its reputation, and what it brings. */
export const repCard = (r: Known, id: RepId, side: Faction, race: string): string => {
  const places = placesOfRep(id, side), list = (ks: typeof places, of: string) => ks.length ? `<p class="what"><b>${of}</b> ${ks.map(k => BIOME_LABEL[k]).join(', ')}</p>` : '';
  return `<div class="comptip">${crest(id, 72)}<h3>${REPS[id].name}</h3>${repBar(r, id)}</div>${list(places.filter(k => hasQuests(k) && questsFor(k, side)), 'Quests')}${list(places.filter(k => !hasQuests(k)), 'Dungeons')}${mountsBy(id, race)}<p class="what"><b>Exalted</b> Title: ${TITLES.find(t => t.rep === id)?.text}</p>`;
};
