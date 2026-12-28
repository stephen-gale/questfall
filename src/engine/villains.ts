// WoW's named quest villains (Steve 2026-12-28; docs/villains.md): the one-of-a-kind enemies its quests send you after, each always on
// its own spot in its zone, under its own name and in its own colours, with its quest on the zone's board. Who and where: villainList.ts,
// made from scripts/villains/villains.txt. They fight by their kind's signature moves, as the rare elites do (RARE_MOVES).
import type { Faction } from './sides';
import type { QuestDef } from './talents';
import type { EnemyType } from './tuning';
import { ZONE_VILLAINS } from './villainList';
import type { ZoneKind } from './world';

export interface Villain {
  type: EnemyType; name: string;
  at: [number, number]; // its spot, in the zone map's cells
  quest: string; item?: string; // WoW's quest, and what's brought back as proof (none: slain is enough)
  model?: string; // its body, if not its kind's
  size?: number; // how much bigger than its kind
  ghost?: true; mane?: number; // (as a rare's)
  side?: Faction; // only this side's enemy: the other's people see a friend, and he isn't there
  said: [string, string]; // offering the quest, and on its handing in
}
export { ZONE_VILLAINS };

const all = Object.entries(ZONE_VILLAINS).flatMap(([zone, l]) => l.map(v => ({ zone: zone as ZoneKind, v }))), NAMED = new Map(all.map(({ v }) => [v.name, v]));
/** The villain of that name. */
export const villainNamed = (name: string): Villain | undefined => NAMED.get(name);
export const villainQuest = (name: string) => `villain_${name.toLowerCase().replace(/[^a-z0-9]/g, '')}` as const;
/** Those who stand in a zone against a side. */
export const villainsIn = (k: ZoneKind, side: Faction): Villain[] => (ZONE_VILLAINS[k] ?? []).filter(v => !v.side || v.side === side);

/** Each one's quest, for its zone's board. */
export const VILLAIN_QUESTS: QuestDef[] = all.map(({ zone, v }) => ({ id: villainQuest(v.name), kind: 'wanted', name: v.quest, item: v.item ?? v.name, items: v.item ?? v.name, need: 1, chance: 1, from: [], xp: 300, in: zone as QuestDef['in'], named: v.name, ...(v.side ? { side: v.side } : {}) }));
export const VILLAIN_STORY = Object.fromEntries(all.map(({ v }) => [villainQuest(v.name), v.said]));
