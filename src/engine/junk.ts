// Grey junk: WoW's own things, each from the mobs that leave it there (Steve 2026-12-28; docs/junk.md). The lists: junkList.ts.
import { JUNK_AT, JUNK_BY, JUNK_NAMES, JUNK_SETS } from './junkList';

/** One thing a body may leave: its name, its picture (public/junk/) and how often it is this one, against the rest. */
export type Grey = { name: string; icon: string; odds: number };
const table = (row: string) => new Map(row.split(' ').map(p => { const [k, n] = p.split(':'); return [k, +n] as const; }));
const read: Record<string, Map<string, number>> = {};
const inPlace = (place: string) => (read[place] ??= JUNK_AT[place] ? table(JUNK_AT[place]) : new Map());
const anywhere = table(JUNK_BY), sets: Grey[][] = [];
/** What a mob of this kind leaves in this place, the commonest first. */
export function greysOf(place: string, kind: string): Grey[] {
  const n = inPlace(place).get(kind) ?? anywhere.get(kind)!;
  return (sets[n] ??= JUNK_SETS[n].split(' ').map(p => { const [i, odds] = p.split(':').map(Number), [name, icon] = JUNK_NAMES[i].split('|'); return { name, icon, odds }; }));
}
/** The one a roll (0 to 1) picks. */
export function greyFor(place: string, kind: string, r: number): Grey {
  const all = greysOf(place, kind); let left = r * all.reduce((t, g) => t + g.odds, 0);
  return all.find(g => (left -= g.odds) < 0) ?? all[0];
}

/** What ours were called before they were WoW's, and the likest of its own. */
const WAS: Record<string, string> = {
  'Bent Gear': 'Sprung Sprocket', 'Rusty Bolts': 'Crooked Cog', 'Fel Ash': 'Dormant Mana Powder', 'Chipped Horn': 'Cracked Horn', 'Smouldering Cinder': 'Burning Pitch',
  'Scorched Scale': 'Ripped Wyrm Scale', 'Broken Talon': 'Severed Talon', 'Charred Horn': 'Brittle Horn', 'Bent Feather': 'Ruffled Feather', 'Hollow Bone': 'Hollow Wing Bone',
  'Ruffled Plume': 'Plucked Feather', 'Cracked Chitin': 'Fractured Carapace', 'Severed Leg': 'Twitching Leg', 'Broken Stinger': 'Broken Scorpid Leg', 'Cracked Shell': 'Scraped Shell Fragment',
  'Briny Claw': 'Severed Claw', 'Slimy Shell': 'Empty Sea Snail Shell', 'Cracked Scale': 'Dirty Kodo Scale', 'Shed Skin': 'Shed Lizard Skin', 'Dull Claw': 'Chipped Claw',
  'Murky Residue': 'Slimy Ichor', 'Sticky Goo': 'Gelatinous Goo', 'Withered Leaf': 'Imbued Leaf', 'Rotting Bark': 'Shattered Log', 'Squashed Mushroom': 'Death Cap Fungus',
  'Dull Shard': 'Elemental Shard', 'Crumbled Stone': 'Shattered Stone', 'Cooled Ember': 'Lifeless Stone', 'Bone Fragments': 'Gnawed Bone', 'Rotten Rag': 'Dirt Stained Rags',
  'Cracked Skull': 'Broken Skull', 'Ragged Pelt': 'Ruined Pelt', 'Cracked Claw': 'Chipped Claw', 'Torn Hide': 'Torn Bear Pelt', 'Torn Cloth Scrap': 'Dirt Stained Rags',
  'Tarnished Earring': 'Intricate Bauble', 'Cracked Vial': 'Empty Hip Flask', 'Frayed Rag': 'Dirt Stained Rags',
};
/** A saved grey as it is now, with its picture. */
export function nowGrey<T extends { name: string; icon?: string }>(it: T): T {
  const name = WAS[it.name] ?? it.name, row = JUNK_NAMES.find(n => n.startsWith(`${name}|`));
  return row ? { ...it, name, icon: row.split('|')[1] } : it;
}
