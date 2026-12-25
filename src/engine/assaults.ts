// Quests against the other side's towns and posts (Steve 2026-12-25: "Add quests to slay mobs in those settlements"): one for
// each people who hold any (`assault` in talents.ts), in every zone where they do, at one named place of theirs: only its own
// guards count, whoever they are. Worked out from the zone's map alone, so the board never lays a zone out to offer one.
import { placeTag, sideHeld, type Garrisoned } from './garrison';
import { hasQuests } from './maps';
import { mapFor } from './maps/pact';
import type { ZoneMap } from './maps/types';
import type { ZoneId } from './maps/zones';
import { peoplesOf } from './peoples';
import { otherSide, type Faction } from './sides';
import type { QuestDef } from './talents';

/** How hard a held place's guards are, from its map: the further from where you land the harder, as the wild's are, a town's at least 2. */
export function holdTier(map: ZoneMap, place: string): number {
  const at = map.marks.find(m => m[0] === place); if (!at) return 2;
  const off = (x: number, y: number) => Math.hypot(x - map.settle[0], y - map.settle[1]), far = Math.max(...map.pockets.flatMap(p => p[3].map(([x, y]) => off(x, y))));
  return Math.max(map.rival?.name === place ? 2 : 0, Math.min(3, Math.floor(off(at[2], at[3]) / far * 4)));
}

/** Where a side attacks a people in a zone: their town there, or the first post they hold most of; and how hard its guards are. */
export function assaultAt(k: string, side: Faction, people: Garrisoned): { place: string; tier: number } | undefined {
  if (sideHeld(people) === side || !hasQuests(k as ZoneId)) return undefined;
  const map = mapFor(k as ZoneId, side), theirs = otherSide(side);
  const town = map.rival && peoplesOf(k, theirs).find(([p]) => p !== 'goblin' && sideHeld(p) === theirs)?.[0] === people ? map.rival.name : undefined;
  const place = town ?? map.posts?.find(p => p.who[0] === people)?.at;
  return place === undefined ? undefined : { place, tier: holdTier(map, place) };
}

const said = new Map<string, QuestDef>();
/** An assault as it's given in a zone: its place named, in its title and its count ("Astranaar guards"). */
export function assaultIn(q: QuestDef, k: string, side: Faction): QuestDef {
  const id = `${q.id}:${k}:${side}`, hit = said.get(id); if (hit) return hit;
  const at = q.assault && assaultAt(k, side, q.assault); if (!at) return q;
  const fill = (t: string) => t.replace('{held}', at.place.replace(/^The /, 'the ')).replace('{tag}', placeTag(at.place)), out = { ...q, name: fill(q.name), item: fill(q.item), items: fill(q.items), held: at.place };
  said.set(id, out);
  return out;
}
