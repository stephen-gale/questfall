// The raids' fights that aren't one boss with a health bar (Steve, 2026-12-28: gap 3 of "What Questfall is still missing from WoW"; the
// census: docs/raid-encounters.md). Each stands in a boss's place on the map (`FIGHTS`, by that boss's id) and counts as him once won:
//  - Trial of the Crusader's Faction Champions: six of the other side's fourteen, two of them healers, till all six are down.
//  - Icecrown Citadel's Valithria Dreamwalker: hurt and to be healed. Each who comes for her and falls gives her health back; she's never hurt.
//  - Icecrown Citadel's Gunship Battle: their boarders fall on your deck, and your cannons answer for each; twice their mage freezes the
//    guns, and you cross by rocket pack to be rid of him, their captain at you all the while. He's never killed.
// None of it goes by the clock (docs/design.md). Those in them are ordinary mobs under names of their own (`Enemy.foe`, FOES), with what they
// do (`moves`) and how much of a boss each is worth (`hp`, `hit`). How a fight goes on: updateFight (sim.ts).
import type { ClassId } from './loot';
import type { GuardianId, GuardianMove } from './guardians';
import type { RivalType } from './rivals';
import { rand } from './rng';
import type { Faction } from './sides';
import type { EnemyType } from './tuning';
import type { Vec } from './types';

export type FightId = 'gorgrim' | 'valithria' | 'overlord';
/** The fight you've come to, while it's on (State.fight). `hp`: the dragon's health or the ship's, of 1; the team's is their own added up. */
export interface Fight {
  boss: FightId; camp: number; at: Vec; hp: number; wave: number;
  on?: true; lost?: true; // (begun; and lost: you fell or got clear away, so it starts afresh)
  frozen?: true; iced?: number; // (the ship's: your guns are frozen, and how many times they have been)
  over?: true; // (the ship's: you're on their deck)
}
export const isFight = (t: EnemyType): t is FightId => t in FIGHTS;

/** One who fights in them. `type`: whose numbers and blow it has; `hp`, `hit`: its health and its blow beside its boss's. */
export interface Foe {
  type: EnemyType; hp: number; hit: number; moves?: GuardianMove[];
  /** One of the champions: who's drawn in his side's Tier 9 (view.ts). */
  who?: { cls: ClassId; race: string; sex: 'he' | 'she' };
  heals?: true; form?: EnemyType; coat?: string; pet?: string; // form: the beast or tree he fights as, in that coat; pet: whose name fights beside him
  model?: string; size?: number; spared?: number; // model: drawn as this one; size: beside its kind; spared: beaten back at this share of his health, never killed
  gives?: number; // Valithria's: the share of her health it's worth to her
  leaves?: [name: string, n: number]; // what crawls out of it
}

const nova = (name: string, look: GuardianMove['look'], every: number, time: number, radius: number, hit: number): GuardianMove => ({ kind: 'nova', name, look, every, time, radius, hit });
const bolt = (name: string, look: GuardianMove['look'], every: number, time: number, hit: number, shot: Extract<GuardianMove, { kind: 'bolt' }>['shot'], speed = 13): GuardianMove => ({ kind: 'bolt', name, look, every, time, hit, shot, speed });
const mend = (name: string, look: GuardianMove['look'], every: number, time: number, share: number, below = 0.85): GuardianMove => ({ kind: 'heal', name, look, every, time, share, below });
const rush = (name: string, look: GuardianMove['look'], every: number, hit: number, from = 5): GuardianMove => ({ kind: 'charge', name, look, every, time: 0.7, from, hit });
const rage = (name: string, look: GuardianMove['look'], below: number, hit: number): GuardianMove => ({ kind: 'enrage', name, look, below, hit });

// ---------------------------------------------------------------------------------------------- the Faction Champions

/** What each kind of champion does, in WoW's own spells. */
const ROLES = {
  deathknight: { type: 'rivalwarrior', cls: 'dreadknight', hp: 0.2, hit: 0.34, moves: [rush('Death Grip', 'frost', 12, 0.6), bolt('Death Coil', 'venom', 9, 1.6, 1.3, 'shadow'), nova('Frost Strike', 'frost', 13, 1.3, 3.6, 1.3)] },
  balance: { type: 'rivalpriest', cls: 'druid', hp: 0.17, hit: 0.34, form: 'moonkincaster', moves: [bolt('Starfire', 'storm', 10, 2.2, 1.8, 'moonfire'), bolt('Wrath', 'venom', 7, 1.6, 1.2, 'moonfire')] },
  restodruid: { type: 'rivalpriest', cls: 'druid', hp: 0.16, hit: 0.22, form: 'treantcaster', heals: true, moves: [mend('Nourish', 'venom', 9, 2, 0.16), mend('Regrowth', 'venom', 15, 2.4, 0.22, 0.6)] },
  hunter: { type: 'rivalhunter', cls: 'archer', hp: 0.17, hit: 0.32, moves: [bolt('Aimed Shot', 'earth', 10, 2.2, 1.8, 'bolt', 18), bolt('Explosive Shot', 'fire', 13, 1.8, 1.5, 'fireball', 16)] },
  mage: { type: 'rivalmage', cls: 'mage', hp: 0.16, hit: 0.34, moves: [nova('Arcane Explosion', 'storm', 9, 1.2, 4.2, 1.2), bolt('Arcane Barrage', 'storm', 8, 1.6, 1.4, 'shadow', 16), nova('Frost Nova', 'frost', 15, 1.2, 4.6, 0.8)] },
  holypaladin: { type: 'rivalpriest', cls: 'paladin', hp: 0.18, hit: 0.22, heals: true, moves: [mend('Holy Light', 'fire', 11, 2.4, 0.22, 0.75), mend('Flash of Light', 'fire', 8, 1.8, 0.12), bolt('Holy Shock', 'fire', 10, 1.5, 1.2, 'moonfire')] },
  retribution: { type: 'rivalwarrior', cls: 'paladin', hp: 0.19, hit: 0.34, moves: [nova('Divine Storm', 'fire', 9, 1.3, 4.2, 1.2), bolt('Judgement of Command', 'fire', 11, 1.4, 1.2, 'moonfire', 16), rage('Avenging Wrath', 'fire', 0.4, 1.25)] },
  discipline: { type: 'rivalpriest', cls: 'priest', hp: 0.16, hit: 0.24, heals: true, moves: [mend('Penance', 'water', 9, 1.9, 0.17), mend('Flash Heal', 'water', 13, 1.7, 0.12, 0.95), bolt('Mana Burn', 'storm', 12, 1.8, 1.2, 'shadow')] },
  shadow: { type: 'rivalpriest', cls: 'priest', hp: 0.17, hit: 0.34, moves: [bolt('Mind Blast', 'venom', 9, 1.7, 1.6, 'shadow'), bolt('Vampiric Touch', 'venom', 12, 1.6, 1.3, 'shadow')] },
  rogue: { type: 'rivalrogue', cls: 'rogue', hp: 0.17, hit: 0.27, moves: [nova('Fan of Knives', 'venom', 9, 1.1, 4, 1.4), rush('Shadowstep', 'venom', 13, 1.2, 4)] },
  restoshaman: { type: 'rivalshaman', cls: 'shaman', hp: 0.17, hit: 0.22, heals: true, moves: [mend('Lesser Healing Wave', 'water', 8, 1.8, 0.14), mend('Riptide', 'water', 14, 1.4, 0.14, 0.7)] },
  enhancement: { type: 'rivalwarrior', cls: 'shaman', hp: 0.18, hit: 0.34, moves: [nova('Lava Lash', 'fire', 10, 1.2, 3.6, 1.4), bolt('Earth Shock', 'earth', 11, 1.4, 1.2, 'lightning')] },
  warlock: { type: 'rivalwarlock', cls: 'warlock', hp: 0.17, hit: 0.32, moves: [bolt('Shadow Bolt', 'venom', 8, 1.9, 1.5, 'shadow'), nova('Hellfire', 'fire', 12, 1.8, 4.6, 1.3)] },
  warrior: { type: 'rivalwarrior', cls: 'knight', hp: 0.2, hit: 0.34, moves: [rush('Charge', 'blood', 13, 0.8), nova('Bladestorm', 'blood', 12, 1.6, 4.4, 1.4), nova('Overpower', 'blood', 8, 1, 3, 1.2)] },
} satisfies Record<string, Pick<Foe, 'type' | 'hp' | 'hit' | 'moves' | 'heals' | 'form'> & { type: RivalType; cls: ClassId }>;
type Role = keyof typeof ROLES;
type Champion = readonly [role: Role, name: string, race: string, sex: 'he' | 'she', pet?: string];
/** Each side's fourteen, by their WoW names. */
export const CHAMPIONS: Record<Faction, readonly Champion[]> = {
  alliance: [
    ['deathknight', 'Tyrius Duskblade', 'human', 'he'], ['balance', 'Kavina Grovesong', 'nightelf', 'she'], ['restodruid', 'Melador Valestrider', 'nightelf', 'he'], ['hunter', 'Alyssia Moonstalker', 'nightelf', 'she', 'Cat'],
    ['mage', 'Noozle Whizzlestick', 'gnome', 'he'], ['holypaladin', 'Velanaa', 'draenei', 'she'], ['retribution', 'Baelnor Lightbearer', 'human', 'he'], ['discipline', 'Anthar Forgemender', 'dwarf', 'he'], ['shadow', 'Brienna Nightfell', 'human', 'she'],
    ['rogue', 'Irieth Shadowstep', 'human', 'she'], ['restoshaman', 'Saamul', 'draenei', 'he'], ['enhancement', 'Shaabad', 'draenei', 'he'], ['warlock', 'Serissa Grimdabbler', 'gnome', 'she', 'Zhaagrym'], ['warrior', 'Shocuul', 'draenei', 'he'],
  ],
  horde: [
    ['deathknight', 'Gorgrim Shadowcleave', 'orc', 'he'], ['balance', 'Birana Stormhoof', 'tauren', 'she'], ['restodruid', 'Erin Misthoof', 'tauren', 'she'], ['hunter', 'Ruj\'kah', 'troll', 'she', 'Cat'],
    ['mage', 'Ginselle Blightslinger', 'deathless', 'she'], ['holypaladin', 'Liandra Suncaller', 'bloodelf', 'she'], ['retribution', 'Malithas Brightblade', 'bloodelf', 'he'], ['discipline', 'Caiphus the Stern', 'deathless', 'he'], ['shadow', 'Vivienne Blackwhisper', 'deathless', 'she'],
    ['rogue', 'Maz\'dinah', 'troll', 'she'], ['restoshaman', 'Thrakgar', 'orc', 'he'], ['enhancement', 'Broln Stouthorn', 'tauren', 'he'], ['warlock', 'Harkzog', 'orc', 'he', 'Zhaagrym'], ['warrior', 'Narrhok Steelbreaker', 'tauren', 'he'],
  ],
};
/** Six of a side's fourteen: two healers, two who fight hand to hand and two more of any but healers. */
export function teamOf(side: Faction, seed: number): [string[], number] {
  const all = CHAMPIONS[side], team: string[] = [];
  const pick = (n: number, may: (r: Role) => boolean) => {
    const from = all.filter(([r, name]) => may(r) && !team.includes(name));
    for (let i = 0; i < n; i++) { let v: number; [v, seed] = rand(seed); team.push(from.splice(Math.floor(v * from.length), 1)[0][1]); }
  };
  const heals = (r: Role) => 'heals' in ROLES[r], close = (r: Role) => ROLES[r].type === 'rivalwarrior' || ROLES[r].type === 'rivalrogue';
  pick(2, heals); pick(2, close); pick(2, r => !heals(r));
  return [team, seed];
}

// ----------------------------------------------------------------------------------------------- the Gunship Battle

/** The ship you fight, by whose it is: its name, its captain and its crew. */
export const SHIPS: Record<Faction, { name: string; captain: string; boarders: [string, string, string]; mage: string; shooter: string }> = {
  horde: { name: 'Orgrim\'s Hammer', captain: 'High Overlord Saurfang', boarders: ['Kor\'kron Reaver', 'Kor\'kron Reaver', 'Kor\'kron Sergeant'], mage: 'Kor\'kron Battle-Mage', shooter: 'Kor\'kron Axethrower' },
  alliance: { name: 'The Skybreaker', captain: 'Muradin Bronzebeard', boarders: ['Skybreaker Marine', 'Skybreaker Marine', 'Skybreaker Sergeant'], mage: 'Skybreaker Sorcerer', shooter: 'Skybreaker Rifleman' },
};
const CAPTAIN = [rush('Cleave', 'blood', 9, 1.2), bolt('Rending Throw', 'blood', 7, 1.5, 1.3, 'axe', 15), rage('Battle Fury', 'fire', 0.6, 1.2)];
const SERGEANT = [nova('Bladestorm', 'blood', 11, 1.6, 4.2, 1.5), { kind: 'blow', name: 'Wounding Strike', look: 'blood', every: 8, time: 1.5, reach: 2.4, hit: 1.8 }] satisfies GuardianMove[];
const BELOW_ZERO = [nova('Below Zero', 'frost', 9, 1.8, 5, 1.2)];

/** The fight's own numbers: the marks the guns are frozen at, how many boarders fall for the whole ship, and the ground each needs clear. */
export const GUNSHIP = { ice: [2 / 3, 1 / 3], boarders: 9, wave: 3, leave: 90, flight: 1.5, high: 6, pad: 1.6 } as const;

/** Where it's all fought, in the citadel's map's cells (scripts/wow-maps/northrend/dungeons.txt): your deck's rail runs down at 33, theirs at 35. The first
 *  of each pair is on your own deck; the guns and packs themselves stand by `IN_DUNGEONS` (wayside.ts). */
export const DECKS = {
  pads: [[31.2, 50.2], [36.8, 50.2]], out: [[28.9, 50.2], [39, 50.2]], captain: [37.6, 42.6], mage: [37.6, 45.6], shooters: [[37, 47.8], [39.4, 48]],
  board: [[29.6, 44.4], [28.4, 46.6], [30, 48.2]], guns: [[31.9, 42.8], [31.9, 45.2], [31.9, 47.6]],
} as const;

// ------------------------------------------------------------------------------------------- Valithria Dreamwalker

/** Who comes for her, a wave after another, round and round till she's whole. */
export const DREAM = {
  start: 0.5, // (she's found with half her health)
  held: 0.5, // (what a kill's worth to her with a Suppresser still up, beside its whole)
  few: 1, // (the next come once no more than this many are left)
  waves: [['Risen Archmage', 'Risen Archmage'], ['Suppresser', 'Suppresser', 'Blistering Zombie'], ['Blazing Skeleton', 'Risen Archmage'], ['Gluttonous Abomination']],
  near: 15, leave: 45, ring: 11,
} as const;

export const FIGHTS: Record<FightId, { name: string; side?: true; near: number; leave: number }> = {
  gorgrim: { name: 'Faction Champions', near: 40, leave: 70 },
  valithria: { name: 'Valithria Dreamwalker', near: DREAM.near, leave: DREAM.leave },
  overlord: { name: 'Gunship Battle', near: 22, leave: GUNSHIP.leave },
};
/** How much of a boss each of these is, all told: in health, and in how hard they hit (balance: scripts/playtest/fights.ts). */
export const WORK: Record<FightId, { hp: number; hit: number }> = { gorgrim: { hp: 3.3, hit: 1 }, valithria: { hp: 1.9, hit: 1.6 }, overlord: { hp: 1.5, hit: 1.1 } };

/** The Druids' beasts and trees in their own people's colours (models.ts). */
const COATS: Partial<Record<Role, (race: string) => string>> = { balance: race => `moonkin_${race}`, restodruid: () => 'treant_life' };
/** Everyone in them, by name. */
export const FOES: Record<string, Foe> = {
  ...Object.fromEntries(Object.values(CHAMPIONS).flat().map(([role, name, race, sex, pet]): [string, Foe] => { const { cls, ...r } = ROLES[role], coat = COATS[role]?.(race); return [name, { ...r, who: { cls, race, sex }, ...(coat ? { coat } : {}), ...(pet ? { pet } : {}) }]; })),
  Cat: { type: 'lioness', hp: 0.05, hit: 0.14 },
  Zhaagrym: { type: 'felhound', hp: 0.06, hit: 0.14 },
  // (Boarders: nine of them fall for the whole ship.)
  'Kor\'kron Reaver': { type: 'guardorc', hp: 0.075, hit: 0.42 }, 'Kor\'kron Sergeant': { type: 'guardtauren', hp: 0.12, hit: 0.5, moves: SERGEANT, size: 1.15 },
  'Kor\'kron Axethrower': { type: 'axetroll', hp: 0.05, hit: 0.3 }, 'Kor\'kron Battle-Mage': { type: 'magebloodelf', hp: 0.12, hit: 0.4, moves: BELOW_ZERO },
  'High Overlord Saurfang': { type: 'overlord', hp: 0.5, hit: 0.55, moves: CAPTAIN, spared: 0.25, size: 4 / 3 },
  'Skybreaker Marine': { type: 'guardhuman', hp: 0.075, hit: 0.42 }, 'Skybreaker Sergeant': { type: 'guardhuman', hp: 0.12, hit: 0.5, moves: SERGEANT, size: 1.15 },
  'Skybreaker Rifleman': { type: 'gundwarf', hp: 0.05, hit: 0.3 }, 'Skybreaker Sorcerer': { type: 'magegnome', hp: 0.12, hit: 0.4, moves: BELOW_ZERO },
  'Muradin Bronzebeard': { type: 'overlord', hp: 0.5, hit: 0.55, moves: CAPTAIN, spared: 0.25, size: 4 / 3 },
  // (Valithria's: a kill is worth to her what it took.)
  'Risen Archmage': { type: 'skelmage', model: 'araj', size: 0.75, hp: 0.11, hit: 0.5, gives: 0.055, moves: [nova('Frostbolt Volley', 'frost', 10, 1.8, 6, 1.1), nova('Column of Frost', 'frost', 14, 1.6, 4, 1.3)] },
  'Blazing Skeleton': { type: 'skelmage', model: 'skelmage_blazing', hp: 0.12, hit: 0.5, gives: 0.06, moves: [bolt('Fireball', 'fire', 8, 1.9, 1.3, 'fireball'), nova('Lay Waste', 'fire', 14, 2.2, 6, 1.3)] },
  Suppresser: { type: 'geist', model: 'geist_suppresser', hp: 0.05, hit: 0.3, gives: 0.025 },
  'Blistering Zombie': { type: 'fleshgiant', model: 'fleshgiant_blistered', size: 0.72, hp: 0.1, hit: 0.45, gives: 0.05, moves: [nova('Acid Burst', 'venom', 9, 1.7, 5, 1.4)] },
  'Gluttonous Abomination': { type: 'abomination', model: 'abomination_glutton', hp: 0.16, hit: 0.65, gives: 0.08, moves: [nova('Gut Spray', 'venom', 9, 1.6, 5, 1.2)], leaves: ['Rot Worm', 2] },
  'Rot Worm': { type: 'grub', hp: 0.02, hit: 0.25, gives: 0.01 },
};
export const foeOf = (e: { foe?: string }): Foe | undefined => (e.foe ? FOES[e.foe] : undefined);
/** What a fight's called on its bar: the ship's by its own name. */
export const fightName = (id: FightId, foes: Faction) => (id === 'overlord' ? SHIPS[foes].name : FIGHTS[id].name);
/** The bosses whose names and places a fight has. */
export const FIGHT_IDS = Object.keys(FIGHTS) as (FightId & GuardianId)[];
