import type { EnemyType } from './tuning';
import type { GuardianMove, MoveLook } from './guardians';
import { ZONE_RARES } from './rareList';

/** One of a zone's rare elites (rareList.ts): one of WoW's own rares, in its own zone and its own colours (docs/rares.md). */
export interface ZoneRare {
  of: EnemyType; // whose place in a camp it takes
  as?: EnemyType; // what it is, if another kind (a two-headed ogre among the ogres)
  name: string;
  model?: string; // its body, if not its kind's (an ogre lord in iron: scripts/blender/rares.py)
  ghost?: true; // a spirit: drawn a little see-through
  plain?: true; // in its body's own colours: no coat painted for it
  mane?: number; // a lion's mane, if not its own brown
  at?: [number, number]; // his own spot, in the zone's cells, where he has one no camp stands on (a fish out in the sea): none but he is ever there
  size?: number; // how much bigger than its kind, where WoW's is a giant one (a beetle as big as a horse)
}
export { ZONE_RARES };

const NAMED = new Map(Object.values(ZONE_RARES).flat().map(r => [r.name, r]));
/** The rare elite of that name. */
export const rareNamed = (name: string): ZoneRare | undefined => NAMED.get(name);
/** What he's called in the tables of who leaves what (bossLoot.ts, setDrops.ts). */
export const rareId = (name: string) => `rare:${name.toLowerCase().replace(/'/g, '').replace(/[^a-z0-9]+/g, '_')}`;
/** The name of the coat it's drawn in (models/r-<name>.webp), and of its picture as a pet. */
export const rareCoat = (name: string) => `r-${name.toLowerCase().replace(/[^a-z0-9]/g, '')}`;
/** What it is. */
export const rareType = (r: ZoneRare): EnemyType => r.as ?? r.of;

/** A rare elite's signature moves between its blows, as the zones' guardians have, by what it is. */
export const RARE_MOVES: { of: EnemyType[]; moves: GuardianMove[] }[] = [
  { of: ['basilisk'], moves: [
    { kind: 'nova', name: 'Crystal Burst', look: 'storm', every: 11, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['frenzy', 'shark'], moves: [
    { kind: 'charge', name: 'Rush', look: 'water', every: 12, time: 0.7, from: 4, hit: 1.1 },
    { kind: 'enrage', name: 'Blood Frenzy', look: 'blood', below: 0.35, hit: 1.25 }] },
  { of: ['turtle'], moves: [
    { kind: 'heal', name: 'Withdraw', look: 'water', every: 24, time: 3, below: 0.5, share: 0.08 },
    { kind: 'nova', name: 'Shell Slam', look: 'earth', every: 12, time: 1.5, radius: 4, hit: 1.4 }] },
  ...(['spiderlurker', 'spider', 'tarantula'] as const).map(type => ({ of: [type] as EnemyType[], moves: [
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 10, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 }] as GuardianMove[] })),
  { of: ['raptor', 'velociraptor'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Shrill Cry', look: 'blood', below: 0.35, hit: 1.25 }] },
  { of: ['gorilla'], moves: [
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 11, time: 1.4, radius: 4.5, hit: 1.4 },
    { kind: 'enrage', name: 'Chest Pounding', look: 'blood', below: 0.35, hit: 1.25 }] },
  { of: ['yeti'], moves: [
    { kind: 'charge', name: 'Horn Rush', look: 'frost', every: 13, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Icefall', look: 'frost', every: 12, time: 1.6, radius: 4.5, hit: 1.4 }] },
  { of: ['hyena'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Cackling Frenzy', look: 'blood', below: 0.4, hit: 1.3 }] },
  { of: ['scorpid', 'corehound'], moves: [
    { kind: 'bolt', name: 'Burning Venom', look: 'fire', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Tail Lash', look: 'venom', every: 12, time: 1.4, radius: 4, hit: 1.4 }] },
  { of: ['ooze', 'tarooze', 'jadeooze'], moves: [
    { kind: 'nova', name: 'Engulf', look: 'venom', every: 11, time: 1.6, radius: 4.5, hit: 1.4 },
    { kind: 'heal', name: 'Digest', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['thunderlizard'], moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 9, time: 1.8, hit: 1.2, shot: 'lightning', speed: 16 },
    { kind: 'nova', name: 'Thunderstomp', look: 'storm', every: 13, time: 1.5, radius: 5, hit: 1.4 }] },
  { of: ['wolf', 'canyonwolf', 'silvermane'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'frost', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Freezing Howl', look: 'frost', every: 13, time: 1.6, radius: 4.5, hit: 1.4 }] },
  { of: ['boar', 'helboar'], moves: [
    { kind: 'charge', name: 'Goring Rush', look: 'earth', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Seeing Red', look: 'blood', below: 0.35, hit: 1.25 }] },
  { of: ['bear', 'plaguebear'], moves: [
    { kind: 'nova', name: 'Ground Slam', look: 'earth', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'heal', name: 'Regrowth', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['lion', 'lioness', 'tiger', 'panther', 'warpstalker'], moves: [
    { kind: 'charge', name: 'Leap', look: 'blood', every: 11, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Mighty Roar', look: 'storm', every: 14, time: 1.5, radius: 4.5, hit: 1.3 }] },
  { of: ['vulture'], moves: [
    { kind: 'charge', name: 'Swoop', look: 'storm', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Wing Buffet', look: 'storm', every: 13, time: 1.4, radius: 4.5, hit: 1.3 }] },
  { of: ['murloc', 'tideseer'], moves: [
    { kind: 'nova', name: 'Tidal Sweep', look: 'water', every: 11, time: 1.4, radius: 4.2, hit: 1.4 }] },
  { of: ['kobold', 'rockcaller'], moves: [
    { kind: 'nova', name: 'Hot Wax', look: 'fire', every: 11, time: 1.5, radius: 4, hit: 1.4 }] },
  { of: ['trogg'], moves: [
    { kind: 'nova', name: 'Boulder Slam', look: 'earth', every: 10, time: 1.6, radius: 4.2, hit: 1.6 }] },
  { of: ['zombie', 'vargul'], moves: [
    { kind: 'nova', name: 'Bursting Boils', look: 'venom', every: 11, time: 1.6, radius: 4.2, hit: 1.4 },
    { kind: 'heal', name: 'Rise Again', look: 'venom', every: 25, time: 3, below: 0.4, share: 0.1 }] },
  { of: ['minion', 'brute', 'skelmage'], moves: [
    { kind: 'charge', name: 'Death March', look: 'blood', every: 13, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Reaping Arc', look: 'blood', every: 11, time: 1.4, radius: 4, hit: 1.5 }] },
  { of: ['banshee', 'apparition', 'voidwalker'], moves: [
    { kind: 'bolt', name: 'Heartache', look: 'frost', every: 9, time: 1.7, hit: 1.2, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Death Wail', look: 'frost', every: 13, time: 1.6, radius: 4.8, hit: 1.4 }] },
  { of: ['rockelemental'], moves: [
    { kind: 'nova', name: 'Earthquake', look: 'earth', every: 12, time: 1.7, radius: 5, hit: 1.5 },
    { kind: 'heal', name: 'Take Root', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['satyr', 'satyrcaster'], moves: [
    { kind: 'bolt', name: 'Fel Fire', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Cruel Laughter', look: 'venom', every: 13, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['furbolg', 'deadfurbolg'], moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['naga'], moves: [
    { kind: 'bolt', name: 'Forked Lightning', look: 'storm', every: 9, time: 1.7, hit: 1.2, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Riptide', look: 'water', every: 12, time: 1.5, radius: 4.8, hit: 1.4 }] },
  { of: ['harpy'], moves: [
    { kind: 'charge', name: 'Swoop', look: 'blood', every: 11, time: 0.8, from: 5, hit: 1.2 }] },
  { of: ['ghoul'], moves: [
    { kind: 'charge', name: 'Frenzied Leap', look: 'blood', every: 11, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Ravenous', look: 'blood', below: 0.4, hit: 1.3 }] },
  { of: ['ogre', 'ogremage'], moves: [
    { kind: 'nova', name: 'Mighty Smash', look: 'earth', every: 11, time: 1.7, radius: 4.8, hit: 1.6 },
    { kind: 'enrage', name: 'Me Mad Now', look: 'blood', below: 0.35, hit: 1.25 }] },
  { of: ['worg'], moves: [
    { kind: 'charge', name: 'Savage Pounce', look: 'blood', every: 11, time: 0.7, from: 5, hit: 1.2 }] },
  { of: ['silithid', 'silithidreaver', 'silithidwasp', 'silithidcolossus'], moves: [
    { kind: 'bolt', name: 'Acid Spit', look: 'venom', every: 10, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 }] },
  { of: ['goblin'], moves: [
    { kind: 'charge', name: 'Rocket Boost', look: 'fire', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Goblin Dynamite', look: 'fire', every: 13, time: 1.7, radius: 4.5, hit: 1.5 }] },
  { of: ['centaur', 'centaurbrute', 'cavalier'], moves: [
    { kind: 'charge', name: 'Trample', look: 'earth', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Great Cleave', look: 'blood', every: 12, time: 1.4, radius: 4.5, hit: 1.4 }] },
  { of: ['gnoll', 'gnollbrute'], moves: [
    { kind: 'nova', name: 'Rending Sweep', look: 'blood', every: 11, time: 1.4, radius: 4.2, hit: 1.4 }] },
  { of: ['quilboar'], moves: [
    { kind: 'charge', name: 'Tusk Rush', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Bursting Quills', look: 'blood', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['orc', 'felguard'], moves: [
    { kind: 'charge', name: 'Warpath', look: 'fire', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Great Cleave', look: 'fire', every: 11, time: 1.4, radius: 4.2, hit: 1.5 }] },
  { of: ['foresttroll', 'foresttrollaxe', 'sandtroll', 'icetroll', 'mosscannibal'], moves: [
    { kind: 'charge', name: 'Berserker Leap', look: 'blood', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Berserk', look: 'blood', below: 0.4, hit: 1.3 }] },
  { of: ['abomination'], moves: [
    { kind: 'nova', name: 'Bile Burst', look: 'venom', every: 11, time: 1.6, radius: 4.8, hit: 1.4 },
    { kind: 'enrage', name: 'Play Rough', look: 'blood', below: 0.35, hit: 1.25 }] },
  { of: ['cryptfiend', 'ravager'], moves: [
    { kind: 'bolt', name: 'Crypt Venom', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'hex', speed: 12 },
    { kind: 'nova', name: 'Locust Swarm', look: 'blood', every: 13, time: 1.6, radius: 4.8, hit: 1.4 }] },
  { of: ['gargoyle'], moves: [
    { kind: 'heal', name: 'Stone Slumber', look: 'earth', every: 24, time: 3, below: 0.5, share: 0.1 },
    { kind: 'charge', name: 'Falling Statue', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.3 }] },
  { of: ['waterelemental'], moves: [
    { kind: 'bolt', name: 'Pressure Jet', look: 'water', every: 9, time: 1.7, hit: 1.2, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Undertow', look: 'water', every: 12, time: 1.6, radius: 4.8, hit: 1.4 }] },
  { of: ['makrura', 'crab'], moves: [
    { kind: 'nova', name: 'Shearing Claw', look: 'water', every: 11, time: 1.4, radius: 4.2, hit: 1.5 },
    { kind: 'heal', name: 'Hardened Shells', look: 'water', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['imp'], moves: [
    { kind: 'bolt', name: 'Fire Bolt', look: 'storm', every: 7, time: 1.6, hit: 1.2, shot: 'fireball', speed: 14 }] },
  { of: ['owlbeast'], moves: [
    { kind: 'bolt', name: 'Moonfire', look: 'frost', every: 9, time: 1.7, hit: 1.2, shot: 'moonfire', speed: 14 },
    { kind: 'nova', name: 'Falling Stars', look: 'storm', every: 13, time: 1.7, radius: 5, hit: 1.4 }] },
  { of: ['trollhexer', 'foresttrollhexer', 'sandtrollhexer'], moves: [
    { kind: 'bolt', name: 'Hex Bolt', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'hex', speed: 12 },
    { kind: 'heal', name: 'Healing Ward', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['nagacaster', 'valkyr', 'airelemental', 'taurencaster', 'centaurcaster', 'gnollmystic', 'nightelfdruid'], moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 9, time: 1.7, hit: 1.2, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Whirling Gust', look: 'storm', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['arcaneelemental'], moves: [
    { kind: 'bolt', name: 'Arcane Bolt', look: 'frost', every: 9, time: 1.7, hit: 1.2, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['earthcaller'], moves: [
    { kind: 'bolt', name: 'Rock Shard', look: 'earth', every: 9, time: 1.7, hit: 1.2, shot: 'rock', speed: 12 },
    { kind: 'nova', name: 'Earth Spike', look: 'earth', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['necromancer', 'duskdoomsayer', 'worgencaster', 'orccaster'], moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'blood', every: 8, time: 1.7, hit: 1.2, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Curse of Agony', look: 'blood', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['inquisitor', 'firebinder', 'succubus', 'banditmage', 'bloodelfcaster', 'eredar'], moves: [
    { kind: 'bolt', name: 'Fire Blast', look: 'fire', every: 8, time: 1.7, hit: 1.2, shot: 'fireball', speed: 13 },
    { kind: 'nova', name: 'Flamestrike', look: 'fire', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['wyrmkin'], moves: [
    { kind: 'bolt', name: 'Dragonfire Bolt', look: 'fire', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 13 },
    { kind: 'nova', name: "Dragon's Breath", look: 'fire', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['scalebane'], moves: [
    { kind: 'nova', name: "Dragon's Breath", look: 'fire', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'charge', name: 'Lunge', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.2 }] },
  { of: ['golemling', 'infernal'], moves: [
    { kind: 'nova', name: 'Inferno', look: 'fire', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'bolt', name: 'Hurl Flame', look: 'fire', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 }] },
  { of: ['crusader', 'footpad', 'woodbandit', 'ironguard', 'gnome', 'vrykul', 'vrykulmaiden', 'lostone', 'tauren', 'worgen', 'buccaneer', 'nightelf', 'deathstalker', 'bloodelf'], moves: [
    { kind: 'charge', name: 'Rush', look: 'blood', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['bat', 'owl', 'hippogryph', 'wyvern', 'chimaera', 'netherray', 'moth'], moves: [
    { kind: 'charge', name: 'Dive', look: 'storm', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Wing Buffet', look: 'storm', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['strider', 'zhevra', 'mammoth', 'rhino', 'kodo'], moves: [
    { kind: 'charge', name: 'Trample', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Stomp', look: 'earth', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['frostsaber'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Feral Rage', look: 'blood', below: 0.4, hit: 1.3 }] },
  { of: ['borer', 'jormungar'], moves: [
    { kind: 'nova', name: 'Burrowing Quake', look: 'earth', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'bolt', name: 'Acid Spit', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'hex', speed: 11 }] },
  { of: ['giant', 'wargolem', 'harvestgolem', 'harvestwatcher', 'gnomestrider', 'gnometank', 'anubisath'], moves: [
    { kind: 'nova', name: 'Ground Slam', look: 'earth', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'charge', name: 'Lumbering Charge', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.2 }] },
  { of: ['bogbeast', 'fencreeper'], moves: [
    { kind: 'nova', name: 'Entangling Roots', look: 'venom', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'heal', name: 'Regrowth', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['drake', 'blackdrake', 'dragonhawk'], moves: [
    { kind: 'bolt', name: 'Fireball', look: 'fire', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Flame Breath', look: 'fire', every: 12, time: 1.6, radius: 5, hit: 1.4 }] },
  { of: ['crocolisk', 'threshadon', 'hydra'], moves: [
    { kind: 'charge', name: 'Lunge', look: 'water', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Death Roll', look: 'water', every: 12, time: 1.5, radius: 4.5, hit: 1.5 }] },
  { of: ['plaguehound'], moves: [
    { kind: 'charge', name: 'Plagued Bite', look: 'venom', every: 11, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Bloodscent', look: 'blood', below: 0.4, hit: 1.3 }] },
  { of: ['windserpent'], moves: [
    { kind: 'bolt', name: 'Lightning Breath', look: 'storm', every: 9, time: 1.7, hit: 1.2, shot: 'lightning', speed: 15 },
    { kind: 'charge', name: 'Dive', look: 'storm', every: 12, time: 0.8, from: 5, hit: 1.2 }] },
  { of: ['serpent', 'sporebat'], moves: [
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'hex', speed: 12 },
    { kind: 'nova', name: 'Coil Lash', look: 'venom', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  { of: ['scarab'], moves: [
    { kind: 'charge', name: 'Horn Toss', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'heal', name: 'Carapace', look: 'earth', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  { of: ['trex'], moves: [
    { kind: 'nova', name: 'Crushing Stomp', look: 'earth', every: 12, time: 1.6, radius: 5.2, hit: 1.5 },
    { kind: 'enrage', name: 'Primal Roar', look: 'blood', below: 0.4, hit: 1.3 }] },
  { of: ['plaguebrewer'], moves: [
    { kind: 'bolt', name: 'Vile Flask', look: 'venom', every: 8, time: 1.7, hit: 1.2, shot: 'hex', speed: 12 },
    { kind: 'nova', name: 'Plague Cloud', look: 'venom', every: 12, time: 1.6, radius: 4.8, hit: 1.4 }] },
  { of: ['treant', 'treantcaster'], moves: [
    { kind: 'bolt', name: 'Thorn Volley', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'hex', speed: 11 },
    { kind: 'nova', name: 'Entangling Roots', look: 'earth', every: 12, time: 1.6, radius: 4.8, hit: 1.4 }] },
  { of: ['faerie', 'manawyrm'], moves: [
    { kind: 'bolt', name: 'Arcane Bolt', look: 'storm', every: 8, time: 1.6, hit: 1.2, shot: 'moonfire', speed: 14 },
    { kind: 'nova', name: 'Mana Flare', look: 'storm', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
];
/** Moves of a rare's own: what it does in WoW, by its name there (its kind has none here, or does otherwise). Outland's, Northrend's and
 *  the last of the old world's (2026-12-28). A blow is at whoever it's fighting, a nova round it, a call its help. */
const nova = (name: string, look: MoveLook, every = 12, radius = 4.5, hit = 1.4): GuardianMove => ({ kind: 'nova', name, look, every, time: 1.6, radius, hit });
const blow = (name: string, look: MoveLook, every = 10, hit = 1.4): GuardianMove => ({ kind: 'blow', name, look, every, time: 1.2, reach: 3.2, hit });
const rush = (name: string, look: MoveLook, every = 12, hit = 1.2): GuardianMove => ({ kind: 'charge', name, look, every, time: 0.8, from: 5, hit });
const bolt = (name: string, look: MoveLook, shot: Extract<GuardianMove, { kind: 'bolt' }>['shot'], every = 9, speed = 13): GuardianMove => ({ kind: 'bolt', name, look, every, time: 1.7, hit: 1.2, shot, speed });
const rage = (name: string, look: MoveLook = 'blood', below = 0.35): GuardianMove => ({ kind: 'enrage', name, look, below, hit: 1.25 });
const mend = (name: string, look: MoveLook = 'venom'): GuardianMove => ({ kind: 'heal', name, look, every: 25, time: 3, below: 0.5, share: 0.08 });
export const RARE_OWN: Record<string, GuardianMove[]> = {
  "Ol' Eary": [blow('Blood in the Water', 'blood', 11, 1.4), rage('Blood Frenzy')],
  'Crusty': [bolt('Bubblebeam', 'water', 'waterbolt'), blow('Claw Grasp', 'blood', 13), rage('Enrage')],
  'Mekthorg the Wild': [nova('Whirlwind', 'blood'), rush('Pike Vault', 'earth'), rage('Enrage')],
  'Fulgorge': [bolt('Poison Spit', 'venom', 'hex')],
  'Vorakem Doomspeaker': [blow('Hamstring', 'blood'), rage('Enrage')],
  'Bog Lurker': [nova('War Stomp', 'earth'), mend('Fungal Regrowth')],
  'Coilfang Emissary': [bolt('Frostbolt', 'frost', 'waterbolt'), nova('Frost Nova', 'frost'), nova('Arcane Explosion', 'storm', 17)],
  'Marticar': [bolt('Forked Lightning Tether', 'storm', 'lightning', 9, 15), nova('Magnetic Pull', 'storm')],
  'Crippler': [blow('Debilitating Strike', 'blood'), mend('Bone Armor', 'frost')],
  'Doomsayer Jurim': [bolt('Incinerate', 'fire', 'fireball'), bolt('Corruption', 'venom', 'shadow', 14), nova('Fear', 'blood', 16)],
  'Okrek': [bolt('Fireball', 'fire', 'fireball'), bolt('Shadow Bolt', 'blood', 'shadow', 13), blow('Scorch', 'fire', 11, 1.2)],
  "Bro'Gaz the Clanless": [nova('Flamestrike', 'fire'), mend('Heal', 'storm')],
  'Goretooth': [blow('Gushing Wound', 'blood'), { ...mend('Blood Leech', 'blood'), below: 0.6 } as GuardianMove],
  'Voidhunter Yar': [bolt('Shadow Bolt', 'blood', 'shadow', 7)],
  'Hemathion': [nova('Flame Breath', 'fire', 11, 5), nova('Terrifying Roar', 'storm', 17), blow('Devour', 'blood', 13, 1.5)],
  'Morcrush': [nova('War Stomp', 'earth', 11, 5, 1.5)],
  "Speaker Mar'grom": [bolt('Fireball', 'fire', 'fireball'), bolt('Frostbolt', 'frost', 'waterbolt', 12)],
  'Chief Engineer Lorthander': [bolt('Arcane Bolt', 'storm', 'moonfire', 7), blow('Slow', 'frost', 13, 1)],
  'Ever-Core the Punisher': [nova('Suppression', 'storm', 11)],
  'Nuramoc': [bolt('Poison Bolt', 'venom', 'hex', 8)],
  'Ambassador Jerrikar': [blow('Dark Strike', 'blood', 8)],
  'Collidus the Warp-Watcher': [bolt('Focused Bursts', 'storm', 'moonfire', 8), nova('Psychic Scream', 'blood', 15), rush('Blink', 'storm', 14, 1)],
  'Kraator': [nova('Immolation', 'fire', 9)],
  'King Ping': [rush('Belly Flop', 'water'), blow('Flipper Thwack', 'water', 8)],
  'Fumblub Gearwind': [bolt('Machine Gun', 'fire', 'bolt', 8, 18), bolt('Shoot', 'earth', 'bolt', 13, 18)],
  "Crazed Indu'le Survivor": [blow('Brutal Strike', 'blood', 9, 1.5), rage('Crazed')],
  'Syreian the Bonecarver': [bolt('Frost Arrow', 'frost', 'bolt', 9, 17), bolt('Shoot', 'earth', 'bolt', 13, 18), blow('Improved Wing Clip', 'blood', 12, 1.1)],
  'Grocklar': [blow('Stone Fist', 'earth', 9, 1.5), nova('Stone Stomp', 'earth')],
  'Seething Hate': [nova('Seething Evil', 'blood', 10)],
  'Griegen': [blow('Smash', 'blood', 9, 1.5)],
  'Aotona': [blow('Eye Peck', 'blood', 9), nova('Wing Buffet', 'storm')],
  'Dirkee': [blow('Mechano Kick', 'earth', 9), bolt('Suppressive Fire', 'fire', 'bolt', 11, 18)],
  'Azshir the Sleepless': [bolt('Call of the Grave', 'venom', 'shadow'), { ...mend('Soul Siphon', 'blood'), below: 0.6 } as GuardianMove, nova('Terrify', 'frost', 15)],
  'Dark Iron Ambassador': [bolt('Fireball', 'fire', 'fireball'), nova('Fire Shield', 'fire', 14, 3.6, 1.2)],
  'Deathsworn Captain': [nova('Cleave', 'blood', 10, 3.8), blow('Hamstring', 'blood', 13, 1.1)],
  'Dustwraith': [blow('Sinister Strike', 'blood', 8), blow('Virulent Poison', 'venom', 13, 1.2)],
  'Hearthsinger Forresten': [nova('Enchanting Lullaby', 'storm', 15), nova('Demoralizing Shout', 'blood', 19, 5, 1.1), bolt('Shoot', 'earth', 'bolt', 9, 18)],
  'Meshlok the Harvester': [blow('Strike', 'earth', 8), nova('War Stomp', 'earth')],
  'Miner Johnson': [blow('Pierce Armor', 'earth', 9, 1.5)],
  'Verek': [blow('Thrash', 'blood', 8), rage('Enrage')],
  "Tsu'zee": [blow('Sinister Strike', 'blood', 7), blow('Gouge', 'blood', 13, 1.1), nova('Blind', 'earth', 18, 3.8, 1)],
  'Watch Commander Zalaphil': [blow('Shield Bash', 'earth', 9)],
  'Dalaran Spellscribe': [bolt('Frostbolt', 'frost', 'waterbolt', 7), nova('Freeze', 'frost', 14)],
  'Gluggle': [bolt('Acid Splash', 'venom', 'hex')],
  'Skarr the Unbreakable': [nova('Cleave', 'blood', 11, 4), blow('Knockdown', 'earth', 14, 1.2), blow('Mortal Strike', 'blood', 9, 1.6)],
  'Veyzhak the Cannibal': [blow('Rend', 'blood', 9), rage('Enrage')],
  'Zekkis': [bolt('Curse of Blood', 'blood', 'shadow'), nova('Contagion of Rot', 'venom')],
  'The Behemoth': [nova('Ground Slam', 'earth', 11, 5, 1.5)],
  'Silithid Ravager': [nova('Strong Cleave', 'blood', 10, 3.8, 1.5)],
  'Greater Firebird': [nova('Fire Nova', 'fire'), rage('Crimson Fury', 'fire')],
  'Soriid the Devourer': [rush('Rushing Charge', 'earth'), blow('Rend', 'blood', 10)],
};
const MOVES = new Map(RARE_MOVES.flatMap(m => m.of.map(t => [t, m.moves] as const)));
/** The few rares that call help in WoW, by name, with what they call (Steve 2026-12-27: only those that should). */
export const RARE_CALLS: Record<string, GuardianMove> = {
  'Dark Iron Ambassador': { kind: 'call', name: 'Summon Burning Servant', look: 'fire', at: [0.6], type: 'golemling', n: 1 },
  'Terrorspark': { kind: 'call', name: 'Summon Flamekin Rager', look: 'fire', at: [0.6], type: 'golemling', n: 1 },
  'Silithid Harvester': { kind: 'call', name: 'Summon Harvester Swarm', look: 'venom', at: [0.6], type: 'silithidwasp', n: 1 },
  'Clutchmother Zavas': { kind: 'call', name: 'Spawn Egg', look: 'venom', at: [0.8, 0.55, 0.3], type: 'grub', n: 1 },
  'Crystal Fang': { kind: 'call', name: 'Summon Spire Spiderling', look: 'venom', at: [0.6, 0.3], type: 'spider', n: 1 },
};
const CALLERS = new Map(Object.entries(RARE_CALLS).map(([name, call]) => [name, [...(RARE_OWN[name] ?? MOVES.get(rareType(NAMED.get(name)!)) ?? []), call]]));
/** A named villain's (villains.ts) whose kind has no rare elite to take them from: by how it fights. */
export const PLAIN_MOVES: Record<'caster' | 'fighter', GuardianMove[]> = {
  caster: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'blood', every: 8, time: 1.7, hit: 1.2, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }],
  fighter: [
    { kind: 'charge', name: 'Charge', look: 'blood', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }],
};
/** Those of them who fight from a distance (`villains.test.ts` holds this to ENEMIES, which can't be read from here: tuning.ts is made from the guardians). */
export const FAR_FIGHTERS = new Set<EnemyType>(['goblincaster', 'dryad', 'gundwarf', 'pactwarlock', 'shadowmage', 'arakkoamage', 'felorccaster', 'brokenseer', 'drakonidcaster', 'etherealcaster', 'vrykulseer', 'ironrunner', 'wyrmkin', 'cultadherent']);
export const villainMoves = (t: EnemyType): GuardianMove[] => MOVES.get(t) ?? PLAIN_MOVES[FAR_FIGHTERS.has(t) ? 'caster' : 'fighter'];
export const rareMoves = (t: EnemyType, name?: string): GuardianMove[] | undefined => (name && (CALLERS.get(name) ?? RARE_OWN[name])) || MOVES.get(t);
