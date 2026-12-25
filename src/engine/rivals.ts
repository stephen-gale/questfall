// Rival adventurers (Steve's backlog, 2026-12-18: "random PvP encounters: rival Horde adventurers met at random in the
// wild, named like players, fighting as a class; Honourable Kill on a kill, maybe ranks"): now and then, out in a zone, one
// of the other side's comes looking for you. Each is a class with that class's own moves, on the guardians' machinery
// (guardians.ts: everything he winds up can be stepped out of or interrupted, and nothing stuns or roots you).
// Who, when and what you get: here and RIVAL (tuning.ts); how they come and go: updateRival (sim.ts).
import type { ClassId } from './loot';
import type { EnemyDef, EnemyType } from './tuning';
import type { GuardianMove } from './guardians';
import { rand } from './rng';
import { sideOfRace, type Faction } from './sides';

/** Both sides' peoples (ids as src/ui/races.ts's): the ones you meet are the other side's to you. */
export const RIVAL_RACES = ['orc', 'troll', 'tauren', 'deathless', 'human', 'dwarf', 'nightelf', 'gnome', 'draenei'] as const;
export type RivalRace = (typeof RIVAL_RACES)[number];
export type RivalType = 'rivalwarrior' | 'rivalhunter' | 'rivalrogue' | 'rivalmage' | 'rivalpriest' | 'rivalwarlock' | 'rivalshaman' | 'rivaldruid';
/** One of them: his class (whose gear he wears), people, name, and rank (0: none yet; RIVAL_RANKS). `seed`: his gear's. */
export interface Rival { cls: ClassId; race: RivalRace; name: string; rank: number; seed: number }

interface RivalClass { cls: ClassId; label: string; races: RivalRace[]; def: EnemyDef; moves: GuardianMove[]; pets?: Partial<Record<RivalRace, EnemyType>>; jokes: string }
const MELEE = { radius: 0.45, speed: 5.6, active: 0.08, recover: 0.4, cooldown: 0.9, reach: 1.6, arc: 1.7, poise: true, knockScale: 0.4, spawn: 0.4, hurt: 0.12 };
const CASTER = { ...MELEE, speed: 4.6, active: 0.05, recover: 0.45, cooldown: 1.5, reach: 1.3, arc: 1, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9 };
/** Each class (the Paladin is the Commonwealth's alone, as Classic's): who may be one (as WoW's), its numbers and moves. */
export const RIVALS: Record<RivalType, RivalClass> = {
  rivalwarrior: { cls: 'knight', label: 'Warrior', races: ['orc', 'troll', 'tauren', 'deathless'], jokes: 'Chargealot Hitstuff Bigsmash Ragebar Tankington Overpowerd',
    def: { ...MELEE, hp: 900, damage: 18, windup: 0.8, reach: 1.9, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.72, clipTo: 1.35 }, moves: [
      { kind: 'charge', name: 'Charge', look: 'blood', every: 14, time: 0.6, from: 5, hit: 0.8 },
      { kind: 'nova', name: 'Thunder Clap', look: 'storm', every: 10, time: 1.2, radius: 4, hit: 1.1 },
      { kind: 'enrage', name: 'Recklessness', look: 'blood', below: 0.3, hit: 1.3 }] },
  rivalhunter: { cls: 'archer', label: 'Hunter', races: ['orc', 'troll', 'tauren'], jokes: 'Arrowdynamic Pullsalot Petnamedbob Multishotz Bowsmith Trapezoid',
    def: { ...CASTER, hp: 760, damage: 16, windup: 0.8, clipAttack: '2H_Ranged_Shoot', clipFrom: 0.1, clipImpact: 0.4, clipTo: 1.0, ranged: { shot: 'bolt', speed: 15, range: 5.5 } }, pets: { orc: 'wolf', troll: 'raptor', tauren: 'hyena', dwarf: 'bear', nightelf: 'frostsaber' }, moves: [
      { kind: 'call', name: 'Call Pet', look: 'earth', at: [1], type: 'wolf', n: 1 },
      { kind: 'bolt', name: 'Aimed Shot', look: 'earth', every: 11, time: 2.2, hit: 2, shot: 'bolt', speed: 18 },
      { kind: 'nova', name: 'Explosive Trap', look: 'fire', every: 13, time: 1.4, radius: 3.6, hit: 1.4 }] },
  rivalrogue: { cls: 'rogue', label: 'Rogue', races: ['orc', 'troll', 'deathless'], jokes: 'Stabbity Backstabbeth Sneakattak Pickpockett Vanishedlol Shivers',
    def: { ...MELEE, hp: 720, damage: 13, windup: 0.6, cooldown: 0.6, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.2, clipImpact: 0.55, clipTo: 1.0 }, moves: [
      { kind: 'charge', name: 'Ambush', look: 'venom', every: 16, time: 0.5, from: 2.5, hit: 1.8 },
      { kind: 'nova', name: 'Fan of Knives', look: 'venom', every: 9, time: 1.1, radius: 3.8, hit: 1.6 },
      { kind: 'enrage', name: 'Adrenaline Rush', look: 'storm', below: 0.35, hit: 1.25 }] },
  rivalmage: { cls: 'mage', label: 'Mage', races: ['troll', 'deathless'], jokes: 'Critzilla Aoejoe Sheepthis Blinkyy Icebloke Frostbyte',
    def: { ...CASTER, hp: 760, damage: 21, windup: 0.9, ranged: { shot: 'waterbolt', speed: 11, range: 5.2 } }, moves: [
      { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 10, time: 1.2, radius: 4.2, hit: 1 },
      { kind: 'bolt', name: 'Pyroblast', look: 'fire', every: 13, time: 2.8, hit: 2.2, shot: 'fireball', speed: 11 }] },
  rivalpriest: { cls: 'priest', label: 'Priest', races: ['troll', 'deathless'], jokes: 'Oomagain Holyjoe Bubblewrap Renewable Smitey Hpfour',
    def: { ...CASTER, hp: 780, damage: 18, windup: 0.9, ranged: { shot: 'moonfire', speed: 11, range: 5.2 } }, moves: [
      { kind: 'heal', name: 'Flash Heal', look: 'water', every: 12, time: 2, below: 0.55, share: 0.14 },
      { kind: 'nova', name: 'Holy Nova', look: 'fire', every: 11, time: 1.2, radius: 4, hit: 1.2 },
      { kind: 'bolt', name: 'Mind Blast', look: 'venom', every: 10, time: 2, hit: 1.7, shot: 'shadow', speed: 12 }] },
  rivalwarlock: { cls: 'warlock', label: 'Warlock', races: ['orc', 'deathless'], jokes: 'Dotdotboom Fearfull Soulshardz Lifetapper Doomcookie Cursedalot',
    def: { ...CASTER, hp: 780, damage: 18, windup: 0.95, ranged: { shot: 'shadow', speed: 10, range: 5.2 } }, pets: { orc: 'voidwalker', deathless: 'imp', human: 'voidwalker', gnome: 'imp' }, moves: [
      { kind: 'call', name: 'Summon Demon', look: 'venom', at: [1], type: 'imp', n: 1 },
      { kind: 'heal', name: 'Drain Life', look: 'venom', every: 14, time: 2.4, below: 0.5, share: 0.1 },
      { kind: 'bolt', name: 'Soul Fire', look: 'fire', every: 13, time: 2.6, hit: 2, shot: 'fireball', speed: 11 }] },
  rivalshaman: { cls: 'shaman', label: 'Shaman', races: ['orc', 'troll', 'tauren'], jokes: 'Totemtastic Zaptism Shockolate Wattson Ankhhh Thunderpantz',
    def: { ...CASTER, hp: 800, damage: 18, windup: 0.9, ranged: { shot: 'lightning', speed: 12, range: 5.2 } }, moves: [
      { kind: 'heal', name: 'Healing Wave', look: 'water', every: 15, time: 2.6, below: 0.5, share: 0.17 },
      { kind: 'nova', name: 'Fire Nova Totem', look: 'fire', every: 10, time: 1.5, radius: 4.4, hit: 1.3 },
      { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 11, time: 2, hit: 1.7, shot: 'lightning', speed: 14 }] },
  // (He fights as a bear: view.ts `shapeOf`.)
  rivaldruid: { cls: 'druid', label: 'Druid', races: ['tauren'], jokes: 'Moocifer Treehugga Barkskin Pawsome Bearlythere Moonfirez',
    def: { ...MELEE, hp: 900, damage: 15, radius: 0.6, windup: 0.8, reach: 1.9, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 }, moves: [
      { kind: 'charge', name: 'Feral Charge', look: 'earth', every: 13, time: 0.6, from: 5, hit: 0.8 },
      { kind: 'nova', name: 'Swipe', look: 'blood', every: 8, time: 1, radius: 3.4, hit: 1.3 },
      { kind: 'heal', name: 'Frenzied Regeneration', look: 'blood', every: 16, time: 2.4, below: 0.4, share: 0.13 }] },
};
/** Which of the Commonwealth's peoples each class may be, met by a Blood Pact character (as WoW's; its Shamans draenei, not dwarves, Steve 2026-12-25). */
const COMMONWEALTH: Record<RivalType, RivalRace[]> = {
  rivalwarrior: ['human', 'dwarf', 'nightelf', 'gnome'], rivalhunter: ['dwarf', 'nightelf'], rivalrogue: ['human', 'dwarf', 'nightelf', 'gnome'], rivalmage: ['human', 'gnome'],
  rivalpriest: ['human', 'dwarf', 'nightelf'], rivalwarlock: ['human', 'gnome'], rivalshaman: ['draenei'], rivaldruid: ['nightelf'],
};
/** Who may be one of a class, met by a character on `side`. */
export const foesOf = (t: RivalType, side: Faction): RivalRace[] => (side === 'horde' ? COMMONWEALTH[t] : RIVALS[t].races);
export const RIVAL_TYPES = Object.keys(RIVALS) as RivalType[];
export const isRival = (t: EnemyType): t is RivalType => t in RIVALS;
export const typeOfRival = (r: Rival): RivalType => RIVAL_TYPES.find(t => RIVALS[t].cls === r.cls)!;

/** A rival's moves: his class's, his pet or demon his people's own. (Looked up every tick: made once each.) */
const made = new Map<string, GuardianMove[]>();
export function rivalMoves(t: RivalType, race: RivalRace): GuardianMove[] {
  const k = `${t}|${race}`, c = RIVALS[t];
  let m = made.get(k);
  if (!m) made.set(k, m = c.moves.map(m => (m.kind === 'call' ? { ...m, type: c.pets?.[race] ?? m.type } : m)));
  return m;
}

/** Names as players pick them: their people's, or now and then a joke on their class. */
const NAMES: Record<RivalRace, string> = {
  orc: 'Grokmar Zugmog Drekka Morgash Kargruk Urzog Thokmar Garmoth Skarnak Ruknar Borgul Gashna Mokthar Krushna Dargal Hargoth Throkk Ugrash Varoksen Brakgul',
  troll: "Zalji Jinzo Rokhali Zenjiru Vozuko Tazrin Kazjin Jumala Zulwatha Rastavi Mojoh Tikkito Zuljarra Rakjin Senzuko Hexjin Voodan Tunjali Razzaki Zanduli",
  tauren: 'Moolissa Grazehoof Tahomo Beefstroke Hoofhearted Stonemane Cloudhorn Muunoo Cowabungah Mesahoof Brokenhorn Windgrazer Bovinity Rainmane Tallgrass Hamuul Steakout Plainstep Ruminate Thunderhide',
  deathless: 'Mortivus Gravelle Rotgrin Ashmourne Coldwick Vexley Palewyn Dregan Crypta Hollowell Morrigrave Wormwood Sepulcher Graves Tombstoned Marrowyn Bonejangle Withers Nightmoss Corpsie',
  human: 'Aldwin Rosalind Garrick Brennan Elspeth Tobias Marcella Rowan Cedrik Isolda Darrow Wynnefred Halbert Corwyn Ysmay Percival Leofric Matilde Osbert Knightlyy',
  dwarf: 'Brunhilda Thorgrum Dagna Magnir Barleybeard Alehammer Hildrun Kegstand Durgrim Stoutlad Ironmug Helgrid Bromgar Rockbiter Gimblin Muradon Beardlock Anvilina Thrainn Coalbeard',
  nightelf: 'Sylvaris Elunara Thalorin Moonpaw Kaelith Starwhisper Lunessa Fandris Shadeleaf Aeloria Illidude Nightfern Velaria Dorandel Leafblower Mirethas Ashalaen Silverglade Treehugz Wispette',
  gnome: 'Fizzbolt Tinkerella Cogsworthy Punchline Sprocketeer Wizzlebang Nibblet Gearloose Anklebiter Millie Boltwick Shortfuse Pipkin Tiddles Smolrage Gizmina Copperknob Bitsy Overclock Kneecapper',
  draenei: 'Vaalun Irideska Khazriel Nuulora Tolaan Hoofington Azurene Maladren Velouria Exodude Ruulani Tailspin Jorvaan Shaluu Crystalle Boraan Naarly Oruuna Phaelix Spacegoat',
};

/** Honourable Kills, and the rank they bring (Classic's names, and as many of them): each side's its own. A rank is yours for good: no decay. */
export const RANKS: [string, number][] = [['Private', 1], ['Corporal', 3], ['Sergeant', 6], ['Master Sergeant', 10], ['Sergeant Major', 15], ['Knight', 21], ['Knight-Lieutenant', 28], ['Knight-Captain', 36],
  ['Knight-Champion', 45], ['Lieutenant Commander', 55], ['Commander', 66], ['Marshal', 78], ['Field Marshal', 91], ['Grand Marshal', 105]];
export const RIVAL_RANKS = ['Scout', 'Grunt', 'Sergeant', 'Senior Sergeant', 'First Sergeant', 'Stone Guard', 'Blood Guard', 'Legionnaire', 'Centurion', 'Champion', 'Lieutenant General', 'General', 'Warlord', 'High Warlord'];
/** The rank so many Honourable Kills bring: 1 the first, 0 none. */
export const rankAt = (kills: number) => RANKS.filter(([, n]) => kills >= n).length;
export const rankName = (kills: number, side: Faction = 'alliance'): string | undefined => rankTitle(rankAt(kills), side);
const rankTitle = (n: number, side: Faction): string | undefined => (side === 'horde' ? RIVAL_RANKS[n - 1] : RANKS[n - 1]?.[0]);
export const rivalName = (r: Rival) => r.rank ? `${rankTitle(r.rank, sideOfRace(r.race))} ${r.name}` : r.name;

/** The next of them, for a character of `level`: any class but the last one's, and anyone but the last. */
export function rollRival(seed: number, level: number, last?: Rival, side: Faction = 'alliance'): [Rival, number] {
  const r = () => { let v: number; [v, seed] = rand(seed); return v; }, pick = <T>(xs: T[]) => xs[Math.floor(r() * xs.length)];
  const type = pick(RIVAL_TYPES.filter(t => RIVALS[t].cls !== last?.cls)), c = RIVALS[type], race = pick(foesOf(type, side));
  const names = (r() < 0.3 ? c.jokes : NAMES[race]).split(' ').filter(n => n !== last?.name);
  const name = pick(names), rank = Math.min(RIVAL_RANKS.length, Math.floor(level / 60 * RIVAL_RANKS.length * (0.35 + r() * 0.65)));
  return [{ cls: c.cls, race, name, rank, seed: Math.floor(r() * 1e9) }, seed];
}
