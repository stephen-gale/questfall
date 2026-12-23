// The rift guardians to be (Steve 2026-12-23: "we'll want the bosses to be the possible rift guardians. For zones, notable
// elite enemies will be the rift guardians, such as Hogger"): each zone's notable elite, and in time each dungeon's own
// boss. Till rifts are built, each is his zone's boss quest: waiting in the zone's lair with two of his kind (sim.ts
// spawnBoss). Every zone's guardian, built or not, and the pictures each was made from: docs/guardians.md.
import type { EnemyDef, EnemyType } from './tuning';
import type { ZoneId } from './maps/zones';
import { RARE_FORMS, rareForm } from './rares';
import { isRival, rivalMoves, type Rival, type RivalType } from './rivals';

/** A guardian's signature move, used between blows. None needs a quick thumb: the area ones hit once and are paid for in
 *  health, and the casts are there to be interrupted (or stunned) for less of it. `every`: s between uses.
 *  - **nova**: winds up over `time` s, then hits everything within `radius` m, for `hit` × his blow.
 *  - **charge**: from `from` m or further off he lowers his head for `time` s and runs you down, for `hit` × his blow.
 *  - **bolt**: a `time` s cast, then a shot for `hit` × his blow.
 *  - **heal**: a `time` s cast once he's below `below` of his health, then he has `share` of it back.
 *  - **call**: `n` of `type` run in to help as he falls to each of `at` (shares of his health).
 *  - **enrage**: below `below` of his health, his blows are `hit` times as hard and come that much quicker. */
export type GuardianMove = { name: string; look: MoveLook } & (
  | { kind: 'nova'; every: number; time: number; radius: number; hit: number }
  | { kind: 'charge'; every: number; time: number; from: number; hit: number }
  | { kind: 'bolt'; every: number; time: number; hit: number; shot: NonNullable<EnemyDef['ranged']>['shot']; speed: number }
  | { kind: 'heal'; every: number; time: number; below: number; share: number }
  | { kind: 'call'; at: number[]; type: EnemyType; n: number }
  | { kind: 'enrage'; below: number; hit: number });
/** What a move is made of: how the UI colours it. */
export type MoveLook = 'earth' | 'frost' | 'fire' | 'storm' | 'venom' | 'blood' | 'water';

export type GuardianId = 'hogger' | 'stitches' | 'bangalash' | 'arugalson' | 'fozruk' | 'mosh' | 'vagash' | 'margol' | 'arikara' | 'arrachea' | 'brumeran' | 'oakenscowl' | 'besseleth' | 'murkdeep' | 'edana'
  | 'foereaper' | 'sooty' | 'maggoteye' | 'zaricotl' | 'volchan' | 'twinmage' | 'sharptalon' | 'zalazane' | 'emberstrife' | 'deathclasp' | 'azuregos' | 'banehollow' | 'mutanus' | 'eranikus' | 'alzzin' | 'balnazzar' | 'wyrmthalak' | 'somnus' | 'vancleeve' | 'herod' | 'arugal' | 'drakkisath' | 'thredd' | 'caliph' | 'nathanos' | 'doane' | 'whitemane' | 'gandling' | 'gathilzog' | 'nekrosk' | 'kromzer' | 'mugthul' | 'gordokk' | 'taragamon' | 'helculer' | 'thalnus' | 'ukorz' | 'charlgah' | 'thaurisson' | 'tortheldrim' | 'araj' | 'amnennar' | 'kazzek' | 'azrethok' | 'thermaplugg' | 'hexx' | 'omen' | 'akumei' | 'archaedus' | 'theradris' | 'rivendere'
  | 'crystalbark' | 'perobas' | 'thelzan' | 'ursoc' | 'drakuru' | 'krush' | 'timelost' | 'blackknight' | 'vyragosa' | 'archavon' // (Northrend's)
  // (The raids': each one's last boss, then his captains.)
  | 'kilnfather' | 'slagmaw' | 'brannoch' | 'cullet' | 'colossus'
  | 'vesperine' | 'clinker' | 'tithetaker' | 'bellwarden' | 'ashlily' | 'lategod' | 'quarryqueen' | 'obo' | 'zanjeko' | 'mortartreader' | 'borrowedking' | 'magistrate' | 'husk' | 'lamplighter' | 'delver' | 'castellan' | 'tallow' | 'nought' | 'pell' | 'battery';

export interface Guardian {
  zone: ZoneId; name: string;
  /** One of a raid's captains (ZoneMap.captains): no quest or rift of his own, both are the zone's guardian's. */
  captain?: true;
  /** The mob whose body, blow and voice are his. */
  base: Exclude<EnemyType, GuardianId | RivalType>;
  escort: EnemyType;
  def: Pick<EnemyDef, 'hp' | 'damage' | 'radius' | 'reach' | 'windup'> & Partial<EnemyDef>;
  moves: GuardianMove[];
  /** How he stands, where his weapon asks for other than his kind's way (a clip). */
  idle?: string;
}

export const GUARDIANS: Record<GuardianId, Guardian> = {
  // Elwynn's Hogger: Rushing Charge, Head Crack, Eating, his pack called in.
  hogger: { zone: 'plains', name: 'Hogger', base: 'gnollbrute', escort: 'gnoll', def: { hp: 1100, damage: 24, radius: 0.73, reach: 2.6, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Head Crack', look: 'earth', every: 11, time: 1.4, radius: 4, hit: 1.4 },
    { kind: 'heal', name: 'Eating', look: 'blood', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Summon Minions', look: 'earth', at: [0.7, 0.35], type: 'gnoll', n: 3 }] },
  // Duskwood's Stitches: Aura of Rot.
  stitches: { zone: 'haunted', name: 'Stitches', base: 'abomination', escort: 'ghoul', def: { hp: 1450, damage: 30, radius: 1.07, reach: 2.8, windup: 1.35, speed: 2.4 }, moves: [
    { kind: 'nova', name: 'Aura of Rot', look: 'venom', every: 9, time: 1.6, radius: 5, hit: 1 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Raise the Dead', look: 'venom', at: [0.65, 0.35], type: 'zombie', n: 3 }] },
  // Stranglethorn's King Bangalash: Leaping Rush, Mangle.
  bangalash: { zone: 'jungle', name: 'King Bangalesh', base: 'tiger', escort: 'panther', def: { hp: 1150, damage: 24, radius: 0.8, reach: 2.4, windup: 0.85, speed: 4.6 }, moves: [
    { kind: 'charge', name: 'Leaping Rush', look: 'blood', every: 9, time: 0.7, from: 4.5, hit: 1.3 },
    { kind: 'nova', name: 'Mangle', look: 'blood', every: 10, time: 1.2, radius: 3.4, hit: 1.5 },
    { kind: 'call', name: 'Call of the Pride', look: 'blood', at: [0.7, 0.35], type: 'panther', n: 2 }] },
  // Silverpine's Son of Arugal: Arugal's Gift.
  arugalson: { zone: 'silverpine', name: 'Son of Arugal', base: 'worgen', escort: 'worg', def: { hp: 1200, damage: 26, radius: 0.73, reach: 2.1, windup: 0.95, speed: 4.0 }, moves: [
    { kind: 'bolt', name: 'Arugal\'s Gift', look: 'storm', every: 11, time: 2, hit: 1.4, shot: 'shadow', speed: 10 },
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Bloodlust', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Howl', look: 'blood', at: [0.65, 0.35], type: 'worg', n: 2 }] },
  // Arathi's Fozruk: Ground Tremor, Trample.
  fozruk: { zone: 'arathi', name: 'Fozrok', base: 'giant', escort: 'rockelemental', def: { hp: 1550, damage: 33, radius: 1.4, reach: 3.6, windup: 1.5, speed: 2.2 }, moves: [
    { kind: 'nova', name: 'Ground Tremor', look: 'earth', every: 10, time: 1.8, radius: 6, hit: 1.2 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 14, time: 1.2, radius: 4, hit: 1 },
    { kind: 'call', name: 'Followers', look: 'earth', at: [0.65, 0.35], type: 'kobold', n: 3 }] },
  // Un'Goro's King Mosh: Terrifying Roar, Trample, Rend.
  mosh: { zone: 'crater', name: 'King Moshu', base: 'trex', escort: 'velociraptor', def: { hp: 1350, damage: 31, radius: 1.53, reach: 3.6, windup: 1.45, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Terrifying Roar', look: 'blood', every: 13, time: 1.7, radius: 6.5, hit: 0.9 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 11, time: 1.3, radius: 4.5, hit: 1.2 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.25, hit: 1.25 },
    { kind: 'call', name: 'Bellow', look: 'blood', at: [0.6], type: 'velociraptor', n: 3 }] },
  // Dun Morogh's Vagash: Glacial Roar.
  vagash: { zone: 'dunmorogh', name: 'Vagosh', base: 'yeti', escort: 'wolf', def: { hp: 1300, damage: 26, radius: 0.87, reach: 2.5, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Glacial Roar', look: 'frost', every: 10, time: 1.6, radius: 5.5, hit: 1.1 },
    { kind: 'charge', name: 'Charge', look: 'earth', every: 13, time: 0.8, from: 5, hit: 1.1 },
    { kind: 'call', name: 'Howl', look: 'frost', at: [0.65, 0.35], type: 'wolf', n: 3 }] },
  // Searing Gorge's Margol the Rager: Chained Bolt, Thunderclap.
  margol: { zone: 'searinggorge', name: 'Margul the Rager', base: 'thunderlizard', escort: 'golemling', def: { hp: 1400, damage: 28, radius: 1.47, reach: 3.2, windup: 1.15, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Chained Bolt', look: 'storm', every: 9, time: 2, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 12, time: 1.4, radius: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Rage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Shaken Loose', look: 'earth', at: [0.6], type: 'golemling', n: 2 }] },
  // Thousand Needles' Arikara: Lightning Bolt, Enrage.
  arikara: { zone: 'thousandneedles', name: 'Arikora', base: 'windserpent', escort: 'windserpent', def: { hp: 1150, damage: 24, radius: 0.73, reach: 2.3, windup: 1.0, speed: 3.9 }, moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 7, time: 1.8, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.35, hit: 1.35 },
    { kind: 'call', name: 'Call of the Winds', look: 'storm', at: [0.7, 0.35], type: 'windserpent', n: 2 }] },
  // Mulgore's Arra'chea: Rushing Charge, Thunderclap.
  arrachea: { zone: 'mulgore', name: 'Arra\'cheya', base: 'kodo', escort: 'kodo', def: { hp: 1500, damage: 28, radius: 1.7, reach: 3.4, windup: 1.25, speed: 3.4 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 10, time: 0.9, from: 6, hit: 1.3 },
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 11, time: 1.5, radius: 5.5, hit: 1.1 },
    { kind: 'call', name: 'Stampede', look: 'earth', at: [0.6], type: 'kodo', n: 2 }] },
  // Winterspring's Brumeran: Lightning Breath, Enrage.
  brumeran: { zone: 'snow', name: 'Brumeron', base: 'chimaera', escort: 'chimaera', def: { hp: 1350, damage: 28, radius: 1.07, reach: 3.2, windup: 1.2, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Lightning Breath', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Wing Buffet', look: 'frost', every: 13, time: 1.3, radius: 5, hit: 0.9 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Brood', look: 'frost', at: [0.55], type: 'chimaera', n: 2 }] },
  // Teldrassil's Oakenscowl.
  oakenscowl: { zone: 'teldrassil', name: 'Oakscowl', base: 'treant', escort: 'treant', def: { hp: 1200, damage: 25, radius: 0.67, reach: 2.1, windup: 1.35, speed: 2.4 }, moves: [
    { kind: 'nova', name: 'Grasping Roots', look: 'venom', every: 11, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'heal', name: 'Regrowth', look: 'venom', every: 25, time: 2.6, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Awaken', look: 'venom', at: [0.65], type: 'treant', n: 2 }] },
  // Stonetalon's Besseleth: Venom Sting, Web.
  besseleth: { zone: 'canyons', name: 'Besselith', base: 'spider', escort: 'spider', def: { hp: 1200, damage: 25, radius: 0.73, reach: 2.1, windup: 1.05, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Venom Sting', look: 'venom', every: 8, time: 1.8, hit: 1.3, shot: 'hex', speed: 10 },
    { kind: 'call', name: 'Hatch', look: 'venom', at: [0.7, 0.35], type: 'spider', n: 3 }] },
  // Darkshore's Murkdeep: Sunder Armour, his murlocs come out of the sea.
  murkdeep: { zone: 'darkshore', name: 'Murkydeep', base: 'murloc', escort: 'murloc', def: { hp: 1150, damage: 23, radius: 0.56, reach: 2, windup: 0.95, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Tidal Slam', look: 'water', every: 10, time: 1.4, radius: 4.5, hit: 1.2 },
    { kind: 'call', name: 'Mrglglgl!', look: 'water', at: [0.7, 0.35], type: 'murloc', n: 3 }] },
  // Feralas's Edana Hatetalon: Chain Lightning, Lightning Cloud.
  edana: { zone: 'forest', name: 'Edanna Hatetalon', base: 'harpy', escort: 'harpy', def: { hp: 1150, damage: 25, radius: 0.6, reach: 2, windup: 1.0, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 8, time: 1.8, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Lightning Cloud', look: 'storm', every: 12, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Call the Flock', look: 'storm', at: [0.7, 0.35], type: 'harpy', n: 3 }] },
  // Westfall's Foe Reaper 4000.
  foereaper: { zone: 'westfall', name: 'Foe Reaper 4000', base: 'harvestgolem', escort: 'harvestgolem', def: { hp: 1400, damage: 28, radius: 0.93, reach: 2.5, windup: 1.2, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Reaping Whirl', look: 'blood', every: 10, time: 1.5, radius: 4.5, hit: 1.3 },
    { kind: 'enrage', name: 'Overdrive', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Harvest', look: 'earth', at: [0.7, 0.35], type: 'harvestgolem', n: 2 }] },
  // Loch Modan's Ol' Sooty: Sundering Swipe.
  sooty: { zone: 'lochmodan', name: 'Old Sooty', base: 'bear', escort: 'bear', def: { hp: 1250, damage: 25, radius: 0.93, reach: 2.4, windup: 0.95, speed: 4.0 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Sundering Swipe', look: 'blood', every: 10, time: 1.2, radius: 3.6, hit: 1.4 },
    { kind: 'call', name: 'Roar', look: 'blood', at: [0.7, 0.35], type: 'bear', n: 2 }] },
  // Tirisfal's Maggot Eye: Curse of Thule, Life Harvest.
  maggoteye: { zone: 'tirisfal', name: 'Maggot-Eye', base: 'gnoll', escort: 'gnoll', def: { hp: 1100, damage: 23, radius: 0.6, reach: 2, windup: 1.0, speed: 3.4 }, moves: [
    { kind: 'bolt', name: 'Curse of Thule', look: 'venom', every: 9, time: 1.8, hit: 1.3, shot: 'shadow', speed: 10 },
    { kind: 'heal', name: 'Life Harvest', look: 'blood', every: 25, time: 2.8, below: 0.55, share: 0.06 },
    { kind: 'call', name: 'Rot Hide Pack', look: 'venom', at: [0.7, 0.35], type: 'gnoll', n: 3 }] },
  // Badlands' Zaricotl.
  zaricotl: { zone: 'badlands', name: 'Zaricotle', base: 'roc', escort: 'vulture', def: { hp: 1150, damage: 25, radius: 1, reach: 2.7, windup: 0.95, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Swoop', look: 'blood', every: 9, time: 0.7, from: 4.5, hit: 1.3 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 12, time: 1.3, radius: 4.5, hit: 1 },
    { kind: 'call', name: 'Carrion Call', look: 'blood', at: [0.7, 0.35], type: 'vulture', n: 3 }] },
  // The Burning Steppes' Volchan: Fire Nova, Flamecrack.
  volchan: { zone: 'peaks', name: 'Volchun', base: 'giant', escort: 'golemling', def: { hp: 1550, damage: 33, radius: 1.4, reach: 3.6, windup: 1.5, speed: 2.2 }, moves: [
    { kind: 'nova', name: 'Fire Nova', look: 'fire', every: 9, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'nova', name: 'Flamecrack', look: 'fire', every: 15, time: 1.9, radius: 6.5, hit: 1.2 },
    { kind: 'call', name: 'Eruption', look: 'fire', at: [0.65, 0.35], type: 'golemling', n: 3 }] },
  // Deadwind Pass's ogre mages: they stand off and cast, Bloodlust.
  twinmage: { zone: 'deadwind', name: 'Deadwind Twinmage', base: 'ogremage', escort: 'ogre', def: { hp: 1200, damage: 25, radius: 1.1, reach: 2.2, windup: 1.3, speed: 2.4, ranged: { shot: 'fireball', speed: 9, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Arcane Blast', look: 'storm', every: 10, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'enrage', name: 'Bloodlust', look: 'blood', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Two-Voiced Bellow', look: 'blood', at: [0.65, 0.35], type: 'ogre', n: 1 }] },
  // Ashenvale's Sharptalon: Pierce Armour.
  sharptalon: { zone: 'moonwood', name: 'Sharp Talon', base: 'hippogryph', escort: 'hippogryph', def: { hp: 1250, damage: 26, radius: 1.13, reach: 2.8, windup: 1.0, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Swoop', look: 'storm', every: 10, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Pierce Armour', look: 'blood', every: 11, time: 1.3, radius: 4, hit: 1.3 },
    { kind: 'call', name: 'Shrill Cry', look: 'storm', at: [0.7, 0.35], type: 'hippogryph', n: 2 }] },
  // Durotar's Zalazane: Healing Wave, Shrink, and the trolls he's hexed.
  zalazane: { zone: 'durotar', name: 'Zalazain', base: 'trollhexer', escort: 'troll', def: { hp: 1100, damage: 22, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shrink', look: 'venom', every: 10, time: 1.8, hit: 1.3, shot: 'hex', speed: 10 },
    { kind: 'heal', name: 'Healing Wave', look: 'water', every: 25, time: 2.6, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Hexed Trolls', look: 'venom', at: [0.7, 0.35], type: 'troll', n: 3 }] },
  // Dustwallow's Emberstrife: Flame Breath, Cleave.
  emberstrife: { zone: 'dustwallow', name: 'Emberstrive', base: 'wyrm', escort: 'blackwhelp', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.6 }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 9, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 13, time: 1.6, radius: 6, hit: 1 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.25, hit: 1.25 },
    { kind: 'call', name: 'Hatchlings', look: 'fire', at: [0.65, 0.35], type: 'blackwhelp', n: 3 }] },
  // Silithus's Deathclasp: Knock Away, Poison.
  deathclasp: { zone: 'silithus', name: 'Deathclaspe', base: 'scorpid', escort: 'scorpid', def: { hp: 1400, damage: 28, radius: 0.73, reach: 2.1, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Knock Away', look: 'earth', every: 10, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Poison', look: 'venom', every: 9, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 },
    { kind: 'call', name: 'From the Sand', look: 'venom', at: [0.7, 0.35], type: 'scorpid', n: 2 }] },
  // Azshara's Azuregos: Manastorm, Frost Breath.
  azuregos: { zone: 'cove', name: 'Azuregus', base: 'wyrm', escort: 'dragonspawn', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'Manastorm', look: 'frost', every: 12, time: 1.8, radius: 6.5, hit: 1.1 },
    { kind: 'bolt', name: 'Frost Breath', look: 'frost', every: 9, time: 2, hit: 1.4, shot: 'waterbolt', speed: 11 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.25, hit: 1.25 },
    { kind: 'call', name: 'Wings of Azhara', look: 'frost', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // Felwood's Lord Banehollow: Shadow Shock, Carrion Swarm.
  banehollow: { zone: 'felwood', name: 'Lord Banehallow', base: 'dreadlord', escort: 'felhound', def: { hp: 1350, damage: 28, radius: 0.8, reach: 2.9, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Carrion Swarm', look: 'venom', every: 11, time: 1.6, radius: 5.5, hit: 1.1 },
    { kind: 'bolt', name: 'Shadow Shock', look: 'storm', every: 9, time: 1.8, hit: 1.3, shot: 'shadow', speed: 12 },
    { kind: 'call', name: 'Loose the Hounds', look: 'venom', at: [0.7, 0.35], type: 'felhound', n: 2 }] },
  // The Wailing Caverns' Mutanus: Thundercrack, Terrify.
  mutanus: { zone: 'wailingcaverns', name: 'Mutanus the Devourer', base: 'murloc', escort: 'murloc', def: { hp: 1350, damage: 27, radius: 0.56, reach: 2, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Thundercrack', look: 'storm', every: 10, time: 1.5, radius: 5, hit: 1.2 },
    { kind: 'nova', name: 'Terrify', look: 'venom', every: 15, time: 1.7, radius: 6, hit: 0.9 },
    { kind: 'enrage', name: 'Devour', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Mrrgrglbrgl!', look: 'water', at: [0.7, 0.35], type: 'murloc', n: 3 }] },
  // The Sunken Temple's Shade of Eranikus: War Stomp, Acid Breath, Thrash.
  eranikus: { zone: 'sunkentemple', name: 'Shade of Eranicus', base: 'wyrm', escort: 'wyrmkin', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 12, time: 1.7, radius: 6, hit: 1 },
    { kind: 'bolt', name: 'Acid Breath', look: 'venom', every: 9, time: 2, hit: 1.4, shot: 'hex', speed: 11 },
    { kind: 'enrage', name: 'Thrash', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Out of the Dream', look: 'venom', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // Dire Maul's Alzzin the Wildshaper: Knock Away, Wither, Wild Regeneration, his imps.
  alzzin: { zone: 'diremauleast', name: 'Alzzin the Wildshaper', base: 'satyr', escort: 'satyr', def: { hp: 1300, damage: 24, radius: 0.6, reach: 1.9, windup: 1.0, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Knock Away', look: 'earth', every: 11, time: 1.3, radius: 4.5, hit: 1.2 },
    { kind: 'bolt', name: 'Wither', look: 'venom', every: 10, time: 1.8, hit: 1.3, shot: 'hex', speed: 11 },
    { kind: 'heal', name: 'Wild Regeneration', look: 'venom', every: 25, time: 2.6, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Come, Minions!', look: 'fire', at: [0.5], type: 'imp', n: 4 }] },
  // Stratholme's Balnazzar: Psychic Scream, Mind Blast, the dead he raises.
  balnazzar: { zone: 'stratholmeliving', name: 'Balnazzer', base: 'dreadlord', escort: 'zombie', def: { hp: 1450, damage: 30, radius: 0.8, reach: 2.9, windup: 1.15, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Mind Blast', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Psychic Scream', look: 'storm', every: 13, time: 1.6, radius: 6, hit: 0.9 },
    { kind: 'enrage', name: 'Fury of the Legion', look: 'blood', below: 0.25, hit: 1.3 },
    { kind: 'call', name: 'Raise Dead', look: 'venom', at: [0.65, 0.35], type: 'zombie', n: 3 }] },
  // Lower Blackrock Spire's Overlord Wyrmthalak: Sweeping Slam, his warders at half health, Frenzy.
  wyrmthalak: { zone: 'lowerblackrock', name: 'Overlord Wyrmthalek', base: 'scalebane', escort: 'dragonspawn', def: { hp: 1350, damage: 28, radius: 1.27, reach: 3.2, windup: 1.25, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Sweeping Slam', look: 'earth', every: 10, time: 1.5, radius: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Warders', look: 'fire', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // The Swamp of Sorrows' Somnus: Corrosive Acid Breath, Wing Flap.
  somnus: { zone: 'swamp', name: 'Somnis', base: 'wyrm', escort: 'wyrmkin', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.7 }, moves: [
    { kind: 'bolt', name: 'Acid Breath', look: 'venom', every: 9, time: 2, hit: 1.4, shot: 'hex', speed: 11 },
    { kind: 'nova', name: 'Wing Flap', look: 'earth', every: 12, time: 1.6, radius: 6, hit: 1 },
    { kind: 'call', name: 'Dreamers', look: 'venom', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // The Deadmines' Edwin VanCleef: Dual Wield, his Allies called in.
  vancleeve: { zone: 'cave', name: 'Edwin VanCleeve', base: 'woodbandit', escort: 'woodbandit', def: { hp: 1350, damage: 23, radius: 0.55, reach: 2, windup: 0.85, speed: 4.0, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'nova', name: 'Whirling Cutlasses', look: 'blood', every: 10, time: 1.3, radius: 4, hit: 1.3 },
    { kind: 'charge', name: 'Lunge', look: 'blood', every: 12, time: 0.7, from: 4.5, hit: 1.2 },
    { kind: 'enrage', name: 'Cornered', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'Allies', look: 'blood', at: [0.7, 0.35], type: 'woodbandit', n: 3 }] },
  // The Scarlet Armoury's Herod: Rushing Charge, Whirlwind, Frenzy, and the trainees who come running.
  herod: { zone: 'scarletarmoury', name: 'Herod', base: 'crusader', escort: 'crusader', def: { hp: 1350, damage: 29, radius: 0.6, reach: 2.2, windup: 1.2, speed: 3.4, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'blood', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Whirlwind', look: 'blood', every: 11, time: 1.6, radius: 5, hit: 1.4 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Trainees', look: 'fire', at: [0.65, 0.35], type: 'crusader', n: 3 }] },
  // Shadowfang Keep's Archmage Arugal: Void Bolt, Thundershock, Arugal's Curse (his sons come).
  arugal: { zone: 'shadowfang', name: 'Archmage Arugal', base: 'inquisitor', escort: 'worgen', def: { hp: 1100, damage: 23, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Void Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Thundershock', look: 'storm', every: 12, time: 1.5, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Arugal\'s Curse', look: 'venom', at: [0.7, 0.35], type: 'worgen', n: 2 }] },
  // Upper Blackrock Spire's General Drakkisath: Flamestrike, Conflagration, Rage, his guard.
  drakkisath: { zone: 'upperblackrock', name: 'General Drakkisath', base: 'dragonspawn', escort: 'dragonspawn', def: { hp: 1450, damage: 29, radius: 1.13, reach: 3.2, windup: 1.2, speed: 3.0 }, moves: [
    { kind: 'nova', name: 'Flamestrike', look: 'fire', every: 11, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Conflagration', look: 'fire', every: 10, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'enrage', name: 'Rage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Elite Guard', look: 'fire', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // The Stockade's Bazil Thredd: Battle Shout, Smoke Bomb, the jailbreak he started.
  thredd: { zone: 'stockade', name: 'Bazil Thredd', base: 'woodbandit', escort: 'woodbandit', def: { hp: 1300, damage: 24, radius: 0.55, reach: 2, windup: 0.9, speed: 3.9, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'nova', name: 'Smoke Bomb', look: 'storm', every: 11, time: 1.4, radius: 4.5, hit: 1.1 },
    { kind: 'enrage', name: 'Battle Shout', look: 'blood', below: 0.35, hit: 1.25 },
    { kind: 'call', name: 'Jailbreak', look: 'blood', at: [0.7, 0.35], type: 'woodbandit', n: 3 }] },
  // Tanaris's Caliph Scorpidsting, leader of the Wastewander: poison, the sands, his bandits.
  caliph: { zone: 'desert', name: 'Caliph Scorpidstinger', base: 'bandit', escort: 'bandit', def: { hp: 1400, damage: 25, radius: 0.55, reach: 2, windup: 0.9, speed: 4.0, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'charge', name: 'Sand Step', look: 'earth', every: 12, time: 0.7, from: 4.5, hit: 1.2 },
    { kind: 'bolt', name: 'Scorpid Venom', look: 'venom', every: 10, time: 1.8, hit: 1.3, shot: 'hex', speed: 11 },
    { kind: 'call', name: 'Bandits', look: 'earth', at: [0.7, 0.35], type: 'bandit', n: 3 }] },
  // Eastern Plaguelands' Nathanos Blightcaller: Multi-Shot's axe, Shadow Shot, his blighthounds.
  nathanos: { zone: 'epl', name: 'Nathanus Blightcaller', base: 'gravewarden', escort: 'plaguehound', def: { hp: 1400, damage: 28, radius: 0.55, reach: 2, windup: 0.95, speed: 3.8, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'bolt', name: 'Thrown Axe', look: 'blood', every: 9, time: 1.6, hit: 1.4, shot: 'axe', speed: 12 },
    { kind: 'nova', name: 'Blight', look: 'venom', every: 12, time: 1.6, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Blighthounds', look: 'venom', at: [0.7, 0.35], type: 'plaguehound', n: 2 }] },
  // The Scarlet Library's Arcanist Doan: Arcane Explosion, Detonation, his guards.
  doane: { zone: 'scarletlibrary', name: 'Arcanist Doane', base: 'inquisitor', escort: 'crusader', def: { hp: 1100, damage: 23, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'fireball', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 9, time: 1.3, radius: 4, hit: 1.0 },
    { kind: 'nova', name: 'Detonation', look: 'fire', every: 17, time: 2.6, radius: 7, hit: 1.8 },
    { kind: 'call', name: 'Guards', look: 'fire', at: [0.65, 0.35], type: 'crusader', n: 2 }] },
  // The Scarlet Cathedral's High Inquisitor Whitemane: Holy Smite, Heal, Arise, My Champion.
  whitemane: { zone: 'scarletcathedral', name: 'High Inquisitor Whitemayne', base: 'inquisitor', escort: 'crusader', def: { hp: 1150, damage: 23, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.1, ranged: { shot: 'bolt', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Holy Smite', look: 'fire', every: 9, time: 2, hit: 1.5, shot: 'bolt', speed: 12 },
    { kind: 'heal', name: 'Heal', look: 'fire', every: 22, time: 2.8, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Arise, My Champion', look: 'fire', at: [0.65, 0.35], type: 'crusader', n: 2 }] },
  // Scholomance's Darkmaster Gandling: Arcane Missiles, Curse, and the pupils he raises.
  gandling: { zone: 'crypt', name: 'Darkmaster Gandeling', base: 'necromancer', escort: 'minion', def: { hp: 1200, damage: 25, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Harsh Lesson', look: 'venom', every: 12, time: 1.6, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Rise!', look: 'venom', at: [0.7, 0.35], type: 'minion', n: 3 }] },
  // Redridge's Gath'Ilzogg: Shield Slam, Battle Stance, the keep's grunts.
  gathilzog: { zone: 'redridge', name: 'Gath\'Ilzog', base: 'orc', escort: 'orc', def: { hp: 1400, damage: 26, radius: 0.6, reach: 2, windup: 1.05, speed: 3.4 }, moves: [
    { kind: 'charge', name: 'Shield Rush', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Sundering Blow', look: 'blood', every: 10, time: 1.4, radius: 4, hit: 1.3 },
    { kind: 'call', name: 'To the Keep!', look: 'blood', at: [0.7, 0.35], type: 'orc', n: 3 }] },
  // The Wetlands' Chieftain Nek'rosh: Battle Shout, Demoralizing Shout, his clan.
  nekrosk: { zone: 'wetlands', name: 'Chieftain Nek\'rosk', base: 'orc', escort: 'orc', def: { hp: 1400, damage: 29, radius: 0.6, reach: 2.2, windup: 1.2, speed: 3.3, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Long Cut', look: 'blood', every: 10, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'enrage', name: 'Battle Shout', look: 'blood', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Clan Horn', look: 'blood', at: [0.65, 0.35], type: 'orc', n: 3 }] },
  // The Barrens' Warlord Krom'zar, the centaur warlord: Battle Shout, Strike, his clans.
  kromzer: { zone: 'barrens', name: 'Warlord Krom\'zer', base: 'centaur', escort: 'centaur', def: { hp: 1350, damage: 28, radius: 1, reach: 2.8, windup: 1.05, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Lance Charge', look: 'earth', every: 10, time: 0.8, from: 6, hit: 1.3 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 12, time: 1.4, radius: 4.5, hit: 1.1 },
    { kind: 'enrage', name: 'Battle Shout', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'War Horn', look: 'blood', at: [0.65, 0.35], type: 'centaur', n: 2 }] },
  // Alterrac's Mug'thol, who wears the Crown of Will: Strike, the crown's will, his ogres.
  mugthul: { zone: 'alterac', name: 'Mug\'thul', base: 'ogre', escort: 'ogre', def: { hp: 1550, damage: 32, radius: 1.13, reach: 3.2, windup: 1.35, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Ground Slam', look: 'earth', every: 11, time: 1.7, radius: 5.5, hit: 1.3 },
    { kind: 'bolt', name: 'Crown of Will', look: 'storm', every: 13, time: 2, hit: 1.3, shot: 'shadow', speed: 10 },
    { kind: 'call', name: 'Obey!', look: 'storm', at: [0.65, 0.35], type: 'ogre', n: 2 }] },
  // Dire Maul North's King Gordok: Berserker Charge, War Stomp, Mortal Strike, his ogres.
  gordokk: { zone: 'diremaulnorth', name: 'King Gordokk', base: 'ogre', escort: 'ogre', def: { hp: 1550, damage: 34, radius: 1.13, reach: 3.2, windup: 1.4, speed: 2.7, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'charge', name: 'Berserker Charge', look: 'blood', every: 13, time: 0.9, from: 5.5, hit: 1.2 },
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'enrage', name: 'Mortal Strike', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Guards!', look: 'blood', at: [0.65, 0.35], type: 'ogre', n: 2 }] },
  // Ragefire Chasm's Taragaman the Hungerer: Uppercut, Fire Nova, the cult's imps.
  taragamon: { zone: 'ragefire', name: 'Taragamon the Hungerer', base: 'felguard', escort: 'satyr', def: { hp: 1250, damage: 25, radius: 0.8, reach: 3.2, windup: 1.25, speed: 3.1, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Fire Nova', look: 'fire', every: 10, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'charge', name: 'Uppercut', look: 'fire', every: 13, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Feed Me', look: 'fire', at: [0.7, 0.35], type: 'imp', n: 2 }] },
  // Hillsbrad's Helcular, raised by his own rod: Shadow Bolt, his puppets.
  helculer: { zone: 'hillsbrad', name: 'Helculer', base: 'plaguebrewer', escort: 'minion', def: { hp: 1150, damage: 24, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, clipAttack: 'Spellcast_Shoot', ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'heal', name: 'The Rod\'s Gift', look: 'blood', every: 24, time: 2.8, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Puppets', look: 'venom', at: [0.7, 0.35], type: 'minion', n: 3 }] },
  // The Scarlet Graveyard's Bloodmage Thalnos: Flame Spike, Shadow Bolt, the graves opening.
  thalnus: { zone: 'scarletgraveyard', name: 'Bloodmage Thalnus', base: 'skelmage', escort: 'minion', def: { hp: 1100, damage: 23, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'fireball', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Flame Spike', look: 'fire', every: 11, time: 1.7, radius: 5, hit: 1.3 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'Open Graves', look: 'venom', at: [0.65, 0.35], type: 'minion', n: 3 }] },
  // Zul'Farrak's Chief Ukorz Sandscalp: Wide Slash, Cleave, Frenzy, his tribe.
  ukorz: { zone: 'zulfarak', name: 'Chief Ukorz Sandscalpe', base: 'sandtroll', escort: 'sandtroll', def: { hp: 1400, damage: 29, radius: 0.6, reach: 2.2, windup: 1.15, speed: 3.6, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Wide Slash', look: 'blood', every: 10, time: 1.5, radius: 5, hit: 1.3 },
    { kind: 'charge', name: 'Leap', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'War Cry', look: 'blood', at: [0.65, 0.35], type: 'sandtroll', n: 3 }] },
  // Razorfen Kraul's Charlga Razorflank: Chain Bolt, Mana Spike, Purity's heal, her guard.
  charlgah: { zone: 'razorfenkraul', name: 'Charlgah Razorflank', base: 'earthcaller', escort: 'quilboar', def: { hp: 1150, damage: 24, radius: 0.67, reach: 1.8, windup: 1.1, speed: 2.8, ranged: { shot: 'lightning', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Chain Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'lightning', speed: 12 },
    { kind: 'heal', name: 'Renew', look: 'venom', every: 24, time: 2.8, below: 0.6, share: 0.06 },
    { kind: 'nova', name: 'Bramble Burst', look: 'earth', every: 13, time: 1.7, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Defend the Spire', look: 'earth', at: [0.65, 0.35], type: 'quilboar', n: 2 }] },
  // Blackrock Depths' Emperor Dagran Thaurissan: Hand of Thaurissan, Avatar of Flame, his guard.
  thaurisson: { zone: 'blackrockdepths', name: 'Emperor Dagran Thaurisson', base: 'ironguard', escort: 'ironguard', def: { hp: 1500, damage: 31, radius: 0.6, reach: 2.1, windup: 1.2, speed: 2.9 }, moves: [
    { kind: 'bolt', name: 'Hand of Thaurisson', look: 'fire', every: 9, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'nova', name: 'Hammerfall', look: 'fire', every: 12, time: 1.7, radius: 5.5, hit: 1.3 },
    { kind: 'enrage', name: 'Avatar of Flame', look: 'fire', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Imperial Guard', look: 'fire', at: [0.65, 0.35], type: 'ironguard', n: 3 }] },
  // Dire Maul West's Prince Tortheldrin: Whirlwind, Arcane Blast, Thrash, the shades of his people.
  tortheldrim: { zone: 'diremaulwest', name: 'Prince Tortheldrim', base: 'nightelf', escort: 'apparition', def: { hp: 1400, damage: 30, radius: 0.55, reach: 2, windup: 0.9, speed: 4.0, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'nova', name: 'Whirlwind', look: 'storm', every: 10, time: 1.5, radius: 5, hit: 1.4 },
    { kind: 'bolt', name: 'Arcane Blast', look: 'storm', every: 11, time: 2, hit: 1.4, shot: 'moonfire', speed: 12 },
    { kind: 'enrage', name: 'Thrash', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'Shades', look: 'storm', at: [0.65, 0.35], type: 'apparition', n: 2 }] },
  // West Plaguelands' Araj the Summoner: Frostbolt, Frost Nova, berserkers and wraiths called up.
  araj: { zone: 'plague', name: 'Araj the Summoner', base: 'skelmage', escort: 'minion', def: { hp: 1250, damage: 26, radius: 0.56, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 9, time: 2, hit: 1.5, shot: 'waterbolt', speed: 11 },
    { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 12, time: 1.7, radius: 5.5, hit: 1.2 },
    { kind: 'call', name: 'Summon Berserkers', look: 'venom', at: [0.75, 0.5, 0.25], type: 'minion', n: 2 }] },
  // Razorfen Downs' Amnennar the Coldbringer: Frostbolt, Frost Nova, Frost Spectres.
  amnennar: { zone: 'razorfendowns', name: 'Amnennar the Coldbringer', base: 'skelmage', escort: 'archer', def: { hp: 1150, damage: 25, radius: 0.56, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'waterbolt', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 8, time: 1.9, hit: 1.5, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 11, time: 1.6, radius: 6, hit: 1.3 },
    { kind: 'call', name: 'Frost Spectres', look: 'frost', at: [0.66, 0.33], type: 'minion', n: 3 }] },
  // The Blasted Lands' Lord Kazzak (Classic's): Shadow Bolt Volley, Cleave, Capture Soul's heal, Supreme Mode.
  kazzek: { zone: 'blastedlands', name: 'Lord Kazzek', base: 'felguard', escort: 'felhound', def: { hp: 1550, damage: 33, radius: 0.8, reach: 3.2, windup: 1.25, speed: 3.1, clipAttack: '1H_Melee_Attack_Chop' }, idle: 'Idle', moves: [
    { kind: 'nova', name: 'Shadow Volley', look: 'storm', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'bolt', name: 'Void Bolt', look: 'storm', every: 12, time: 2, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'heal', name: 'Capture Soul', look: 'blood', every: 26, time: 2.8, below: 0.5, share: 0.05 },
    { kind: 'enrage', name: 'Supreme', look: 'blood', below: 0.25, hit: 1.35 },
    { kind: 'call', name: 'Hounds of the Scar', look: 'venom', at: [0.6], type: 'felhound', n: 2 }] },
  // Desolace's Lord Azrethoc: his Bellow, Shadow Torch, Enrage, the coven's imps.
  azrethok: { zone: 'desolace', name: 'Lord Azrethok', base: 'felguard', escort: 'imp', def: { hp: 1650, damage: 30, radius: 0.8, reach: 3.2, windup: 1.2, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, idle: 'Idle', moves: [
    { kind: 'nova', name: 'Bellow', look: 'fire', every: 10, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'charge', name: 'Rush', look: 'earth', every: 13, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'The Coven\'s Gift', look: 'fire', at: [0.7, 0.35], type: 'imp', n: 3 }] },
  // Gnomeregan's Mekgineer Thermaplugg: his walking bombs, Knock Away, the steam.
  thermaplugg: { zone: 'gnomeregan', name: 'Mekgineer Thermaplugg', base: 'shredder', escort: 'gnome', def: { hp: 1700, damage: 29, radius: 1.1, reach: 3, windup: 1.25, speed: 2.9, clipAttack: 'Unarmed_Melee_Attack_Punch_A' }, idle: 'Unarmed_Idle', moves: [
    { kind: 'nova', name: 'Steam Blast', look: 'fire', every: 11, time: 1.7, radius: 5.5, hit: 1.3 },
    { kind: 'charge', name: 'Knock Away', look: 'earth', every: 13, time: 1.0, from: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Rocket', look: 'fire', every: 12, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'call', name: 'Open the Vents', look: 'venom', at: [0.7, 0.35], type: 'gnome', n: 4 }] },
  // The Hinterlands' Vile Priestess Hexx: Hex, Shadow Word: Pain, Renew, her guard.
  hexx: { zone: 'hinterlands', name: 'Vile Priestess Hex', base: 'foresttroll', escort: 'foresttroll', def: { hp: 1100, damage: 24, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.2, clipAttack: 'Spellcast_Shoot', ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shadow Word: Pain', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'heal', name: 'Greater Heal', look: 'venom', every: 24, time: 2.8, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Guard Me', look: 'venom', at: [0.65, 0.35], type: 'foresttroll', n: 2 }] },
  // Moonglade's Omen, woken by the festival's rockets: Cleave, Starfall, his minions out of the lake.
  omen: { zone: 'moonglade', name: 'Omen', base: 'plaguehound', escort: 'wolf', def: { hp: 1550, damage: 30, radius: 0.67, reach: 2.3, windup: 1.1, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Starfall', look: 'storm', every: 11, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'charge', name: 'Pounce', look: 'frost', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Both Heads', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Minions of Omen', look: 'frost', at: [0.7, 0.35], type: 'wolf', n: 3 }] },
  // Blackfathom Deeps' Aku'mai: Poison Cloud, Frenzied Rage, the murlocs of the pool.
  akumei: { zone: 'blackfathom', name: 'Aku\'mei', base: 'threshadon', escort: 'murloc', def: { hp: 1500, damage: 29, radius: 1.13, reach: 3.2, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Poison Cloud', look: 'venom', every: 10, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 12, time: 2, hit: 1.3, shot: 'waterbolt', speed: 11 },
    { kind: 'enrage', name: 'Frenzied Rage', look: 'blood', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Feeding Time', look: 'water', at: [0.7, 0.35], type: 'murloc', n: 3 }] },
  // Uldaman's Archaedas: Ground Tremor (its stun left out), the stone keepers waking round him.
  archaedus: { zone: 'uldaman', name: 'Archaedus', base: 'wargolem', escort: 'trogg', def: { hp: 1550, damage: 32, radius: 1.1, reach: 3.2, windup: 1.4, speed: 2.6, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Ground Tremor', look: 'earth', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'charge', name: 'Hammer Rush', look: 'earth', every: 14, time: 1.0, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Awaken the Keepers', look: 'earth', at: [0.75, 0.5, 0.25], type: 'wargolem', n: 1 }] },
  // Maraudon's Princess Theradras: Boulder, Dust Field, Repulsive Gaze (its fear left out), her stone.
  theradris: { zone: 'maraudon', name: 'Princess Theradris', base: 'rockelemental', escort: 'rockelemental', def: { hp: 1550, damage: 31, radius: 1, reach: 2.8, windup: 1.35, speed: 2.7, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Dust Field', look: 'earth', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'bolt', name: 'Boulder', look: 'earth', every: 11, time: 2, hit: 1.5, shot: 'rock', speed: 11 },
    { kind: 'call', name: 'Mother\'s Children', look: 'earth', at: [0.65, 0.35], type: 'rockelemental', n: 2 }] },
  // Stratholme's Baron Rivendare: Shadow Bolt, Unholy Aura, Cleave, Raise Dead.
  rivendere: { zone: 'stratholmedead', name: 'Baron Rivendere', base: 'gravewarden', escort: 'minion', def: { hp: 1600, damage: 33, radius: 0.9, reach: 2.8, windup: 1.15, speed: 3.9, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Ride Down', look: 'storm', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Unholy Aura', look: 'venom', every: 12, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 13, time: 2, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'Raise Dead', look: 'venom', at: [0.65, 0.35], type: 'minion', n: 4 }] },
  // The Drowned Glassworks (docs/raids.md), a raid of our own: the master who climbed into his furnace to keep it lit.
  kilnfather: { zone: 'glassworks', name: 'The Kilnfather', base: 'infernal', escort: 'firehound', def: { hp: 2100, damage: 36, radius: 1.45, reach: 3.7, windup: 1.35, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Open the Doors', look: 'fire', every: 11, time: 1.9, radius: 7, hit: 1.4 },
    { kind: 'bolt', name: 'Gather and Throw', look: 'fire', every: 9, time: 2, hit: 1.4, shot: 'fireball', speed: 10 },
    { kind: 'call', name: 'Rake the Coals', look: 'fire', at: [0.75, 0.5, 0.25], type: 'firehound', n: 3 },
    { kind: 'enrage', name: 'White Heat', look: 'fire', below: 0.25, hit: 1.35 }] },
  // The hound the stokers fed on slag.
  slagmaw: { zone: 'glassworks', captain: true, name: 'Slagmaw', base: 'firehound', escort: 'firehound', def: { hp: 1400, damage: 28, radius: 0.75, reach: 2.4, windup: 0.95, speed: 4.4 }, moves: [
    { kind: 'charge', name: 'Off the Chain', look: 'fire', every: 9, time: 0.8, from: 4.5, hit: 1.3 },
    { kind: 'nova', name: 'Cough Up Cinders', look: 'fire', every: 11, time: 1.5, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Whistle for the Litter', look: 'fire', at: [0.6, 0.3], type: 'firehound', n: 2 }] },
  // The foreman, still running his shift.
  brannoch: { zone: 'glassworks', captain: true, name: 'Foreman Brannoch', base: 'ironguard', escort: 'ironguard', def: { hp: 1550, damage: 31, radius: 0.67, reach: 2, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Down Tools', look: 'earth', every: 10, time: 1.5, radius: 5, hit: 1.4 },
    { kind: 'charge', name: 'Mind Your Backs', look: 'earth', every: 13, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Next Shift', look: 'earth', at: [0.65, 0.3], type: 'ironguard', n: 2 }] },
  // The mirror maker, gone looking for herself in the glass.
  cullet: { zone: 'glassworks', captain: true, name: 'Sister Cullet', base: 'firebinder', escort: 'firebinder', def: { hp: 1350, damage: 28, radius: 0.67, reach: 1.7, windup: 1.05, speed: 3.2, ranged: { shot: 'waterbolt', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Splinter', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Seven Years', look: 'frost', every: 12, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'heal', name: 'Mend the Pane', look: 'frost', every: 25, time: 3, below: 0.5, share: 0.06 }] },
  // The works' masterpiece: a guard of green bottle glass, cast in one pour.
  colossus: { zone: 'glassworks', captain: true, name: 'The Bottle Green Colossus', base: 'wargolem', escort: 'wargolem', def: { hp: 1750, damage: 34, radius: 1.13, reach: 3.2, windup: 1.4, speed: 2.5 }, moves: [
    { kind: 'nova', name: 'Shatter', look: 'venom', every: 10, time: 1.8, radius: 6, hit: 1.4 },
    { kind: 'charge', name: 'Rolling Pour', look: 'venom', every: 13, time: 1, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Crazed', look: 'venom', below: 0.3, hit: 1.3 }] },
  // The Hushed Eyrie (docs/raids.md): a dragon queen whose egg has been cold a hundred years, and nobody's dared to tell her.
  vesperine: { zone: 'hushedeyrie', name: 'Mother Vesperine', base: 'wyrm', escort: 'wyrmkin', def: { hp: 2150, damage: 36, radius: 1.27, reach: 3.5, windup: 1.45, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Who Woke Me', look: 'frost', every: 11, time: 1.9, radius: 7, hit: 1.4 },
    { kind: 'bolt', name: 'Cold Breath', look: 'frost', every: 9, time: 2, hit: 1.4, shot: 'waterbolt', speed: 11 },
    { kind: 'call', name: 'Call the Nursery', look: 'frost', at: [0.75, 0.5, 0.25], type: 'whelp', n: 3 },
    { kind: 'enrage', name: 'She Knows', look: 'blood', below: 0.25, hit: 1.35 }] },
  // A drake too fat to fly.
  clinker: { zone: 'hushedeyrie', captain: true, name: 'Old Clinker', base: 'drake', escort: 'whelp', def: { hp: 1550, damage: 30, radius: 1.33, reach: 3.4, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'charge', name: 'Attempt Take-off', look: 'storm', every: 10, time: 1, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Belly Flop', look: 'earth', every: 11, time: 1.7, radius: 6, hit: 1.4 },
    { kind: 'enrage', name: 'Winded', look: 'storm', below: 0.3, hit: 1.25 }] },
  // Who comes round for the queen's tenth.
  tithetaker: { zone: 'hushedeyrie', captain: true, name: 'The Tithe-Taker', base: 'scalebane', escort: 'dragonspawn', def: { hp: 1600, damage: 32, radius: 1.27, reach: 3.2, windup: 1.2, speed: 3 }, moves: [
    { kind: 'nova', name: 'One in Ten', look: 'earth', every: 10, time: 1.6, radius: 5, hit: 1.4 },
    { kind: 'heal', name: 'Interest', look: 'blood', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Collectors', look: 'earth', at: [0.65, 0.3], type: 'dragonspawn', n: 2 }] },
  // Who took the clappers out of the bells, and carries the biggest.
  bellwarden: { zone: 'hushedeyrie', captain: true, name: 'The Bellwarden', base: 'drakonid', escort: 'drakonid', def: { hp: 1550, damage: 31, radius: 0.8, reach: 2.9, windup: 1.2, speed: 3 }, moves: [
    { kind: 'nova', name: 'Muffled Toll', look: 'storm', every: 9, time: 1.6, radius: 6, hit: 1.3 },
    { kind: 'charge', name: 'No Running', look: 'earth', every: 13, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Last Bell', look: 'storm', below: 0.3, hit: 1.3 }] },
  // The nurse, still turning the eggs.
  ashlily: { zone: 'hushedeyrie', captain: true, name: 'Nurse Ashlily', base: 'wyrmkin', escort: 'whelp', def: { hp: 1350, damage: 28, radius: 1.07, reach: 1.7, windup: 1.05, speed: 3.2, ranged: { shot: 'waterbolt', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Bedtime', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'heal', name: 'There, There', look: 'water', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Wake the Little Ones', look: 'frost', at: [0.7, 0.35], type: 'whelp', n: 3 }] },
  // The Unfinished Temple: the god its builders never meant to finish it for, tired of waiting.
  lategod: { zone: 'latetemple', name: 'The Late God', base: 'giant', escort: 'rockelemental', def: { hp: 2200, damage: 37, radius: 1.4, reach: 3.6, windup: 1.45, speed: 2.5 }, moves: [
    { kind: 'nova', name: 'Lay the Foundations', look: 'earth', every: 11, time: 2, radius: 7, hit: 1.4 },
    { kind: 'charge', name: 'Long Overdue', look: 'earth', every: 12, time: 1.1, from: 6, hit: 1.3 },
    { kind: 'call', name: 'The Walls Get Up', look: 'earth', at: [0.7, 0.35], type: 'rockelemental', n: 2 },
    { kind: 'enrage', name: 'Out of Patience', look: 'fire', below: 0.25, hit: 1.35 }] },
  // Who does the temple's statues, one look at a time.
  quarryqueen: { zone: 'latetemple', captain: true, name: 'The Quarry Queen', base: 'basilisk', escort: 'basilisk', def: { hp: 1500, damage: 30, radius: 1.13, reach: 2.5, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Hold That Pose', look: 'earth', every: 10, time: 1.6, radius: 5, hit: 1.4 },
    { kind: 'charge', name: 'Rockfall', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Chips off the Block', look: 'earth', at: [0.6, 0.3], type: 'basilisk', n: 1 }] },
  // Who hauls the stones up, and has begun to hide them.
  obo: { zone: 'latetemple', captain: true, name: 'Haulmaster Obo', base: 'silverback', escort: 'gorilla', def: { hp: 1550, damage: 32, radius: 0.8, reach: 2.4, windup: 1.2, speed: 3.2 }, moves: [
    { kind: 'charge', name: 'Heave', look: 'earth', every: 10, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Drop It', look: 'earth', every: 11, time: 1.5, radius: 5, hit: 1.4 },
    { kind: 'call', name: 'Rope Gang', look: 'earth', at: [0.65, 0.3], type: 'gorilla', n: 2 }] },
  // The surveyor, whose plans get longer every year.
  zanjeko: { zone: 'latetemple', captain: true, name: 'Surveyor Zanjeko', base: 'trollhexer', escort: 'troll', def: { hp: 1350, damage: 28, radius: 0.64, reach: 1.7, windup: 1.05, speed: 3.2, ranged: { shot: 'hex', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Red Ink', look: 'venom', every: 8, time: 1.8, hit: 1.4, shot: 'hex', speed: 12 },
    { kind: 'nova', name: 'Draw a Line', look: 'fire', every: 12, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'call', name: 'Send for the Masons', look: 'venom', at: [0.65, 0.35], type: 'troll', n: 2 }] },
  // The beast that treads the mortar.
  mortartreader: { zone: 'latetemple', captain: true, name: 'Mortar-Treader', base: 'thunderlizard', escort: 'gorilla', def: { hp: 1750, damage: 33, radius: 1.47, reach: 3.2, windup: 1.35, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Tread the Mix', look: 'earth', every: 9, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'charge', name: 'Loose in the Yard', look: 'earth', every: 13, time: 1, from: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Setting Hard', look: 'earth', below: 0.3, hit: 1.3 }] },
  // The Borrowed City: the thing that found a crown, and what it thinks a king does.
  borrowedking: { zone: 'borrowedcity', name: 'The Borrowed King', base: 'scorpid', escort: 'silithidreaver', def: { hp: 2100, damage: 36, radius: 1, reach: 2.6, windup: 1.2, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Royal Decree', look: 'earth', every: 10, time: 1.8, radius: 7, hit: 1.4 },
    { kind: 'charge', name: 'Audience', look: 'venom', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'call', name: 'Loyal Subjects', look: 'earth', at: [0.75, 0.5, 0.25], type: 'silithid', n: 3 },
    { kind: 'enrage', name: 'Off with the Head', look: 'blood', below: 0.25, hit: 1.35 }] },
  // Who holds court, and finds everyone guilty.
  magistrate: { zone: 'borrowedcity', captain: true, name: 'The Magistrate', base: 'silithidreaver', escort: 'silithidreaver', def: { hp: 1550, damage: 31, radius: 0.86, reach: 2.6, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Order', look: 'earth', every: 10, time: 1.5, radius: 5, hit: 1.4 },
    { kind: 'charge', name: 'Approach the Bench', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Twelve Good Drones', look: 'earth', at: [0.65, 0.3], type: 'silithid', n: 3 }] },
  // The dressmaker, who fits the customer to the dress.
  husk: { zone: 'borrowedcity', captain: true, name: 'Madam Husk', base: 'cryptfiend', escort: 'cryptfiend', def: { hp: 1500, damage: 30, radius: 0.93, reach: 2.5, windup: 1.05, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Pins and Needles', look: 'venom', every: 9, time: 1.5, radius: 5, hit: 1.3 },
    { kind: 'heal', name: 'Take It In', look: 'blood', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'enrage', name: 'Loose Thread', look: 'venom', below: 0.3, hit: 1.3 }] },
  // Who lights the lamps every evening, in a city with no evenings.
  lamplighter: { zone: 'borrowedcity', captain: true, name: 'The Lamplighter', base: 'silithidwasp', escort: 'silithidwasp', def: { hp: 1350, damage: 28, radius: 0.67, reach: 2.1, windup: 0.9, speed: 4.2 }, moves: [
    { kind: 'bolt', name: 'Light the Lamp', look: 'fire', every: 8, time: 1.8, hit: 1.4, shot: 'fireball', speed: 12 },
    { kind: 'charge', name: 'To the Flame', look: 'fire', every: 11, time: 0.8, from: 4.5, hit: 1.2 },
    { kind: 'call', name: 'Dusk', look: 'fire', at: [0.65, 0.3], type: 'silithidwasp', n: 2 }] },
  // Who digs the graves, and then has to find someone for them.
  delver: { zone: 'borrowedcity', captain: true, name: 'Old Delver', base: 'borer', escort: 'borer', def: { hp: 1650, damage: 32, radius: 0.8, reach: 2.9, windup: 1.2, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Six Feet', look: 'earth', every: 10, time: 1.7, radius: 6, hit: 1.4 },
    { kind: 'bolt', name: 'Spadeful', look: 'earth', every: 11, time: 1.8, hit: 1.3, shot: 'rock', speed: 11 },
    { kind: 'enrage', name: 'Work to Do', look: 'earth', below: 0.3, hit: 1.3 }] },
  // Northrend's (Steve, 2026-12-23). The Borean Tundra's Old Crystalbark.
  crystalbark: { zone: 'borean', name: 'Old Crystalbarke', base: 'treant', escort: 'treant', def: { hp: 1550, damage: 31, radius: 1.1, reach: 2.9, windup: 1.4, speed: 2.4 }, moves: [
    { kind: 'nova', name: 'Uncontrolled Energy', look: 'storm', every: 10, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'heal', name: 'Crystal Sap', look: 'frost', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Awaken', look: 'venom', at: [0.65, 0.35], type: 'treant', n: 2 }] },
  // The Howling Fjord's Perobas the Bloodthirster.
  perobas: { zone: 'howlingfjord', name: 'Perobus the Bloodthirster', base: 'worgen', escort: 'worg', def: { hp: 1400, damage: 29, radius: 0.73, reach: 2.2, windup: 0.95, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 10, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'heal', name: 'Bloodthirst', look: 'blood', every: 24, time: 2.6, below: 0.55, share: 0.06 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Howl', look: 'blood', at: [0.65, 0.35], type: 'worg', n: 3 }] },
  // Dragonblight's Thel'zan the Duskbringer.
  thelzan: { zone: 'dragonblight', name: "Thel'zun the Duskbringer", base: 'skelmage', escort: 'ghoul', def: { hp: 1450, damage: 30, radius: 0.6, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 12, time: 1.6, radius: 5.5, hit: 1.1 },
    { kind: 'call', name: 'Rise', look: 'venom', at: [0.7, 0.35], type: 'ghoul', n: 3 }] },
  // The Grizzly Hills' Ursoc.
  ursoc: { zone: 'grizzly', name: 'Ursok', base: 'bear', escort: 'bear', def: { hp: 1650, damage: 32, radius: 1.25, reach: 3, windup: 1.15, speed: 3.8 }, moves: [
    { kind: 'nova', name: 'Overwhelm', look: 'blood', every: 10, time: 1.3, radius: 4.2, hit: 1.4 },
    { kind: 'charge', name: 'Barrelling Momentum', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Roaring Cacophony', look: 'blood', every: 17, time: 1.8, radius: 7, hit: 1 },
    { kind: 'enrage', name: 'Blood Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Roar', look: 'blood', at: [0.6], type: 'bear', n: 2 }] },
  // Zul'Drak's Overlord Drakuru.
  drakuru: { zone: 'zuldrak', name: 'Overlord Drakuro', base: 'mossflayer', escort: 'zombie', def: { hp: 1500, damage: 31, radius: 0.8, reach: 2.4, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'venom', every: 9, time: 1.8, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Blight Crystal', look: 'venom', every: 12, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'call', name: 'Rise, Drakkari!', look: 'venom', at: [0.7, 0.35], type: 'zombie', n: 3 },
    { kind: 'enrage', name: 'Overlord', look: 'blood', below: 0.25, hit: 1.3 }] },
  // Sholazar's King Krush.
  krush: { zone: 'sholazar', name: 'King Krusch', base: 'trex', escort: 'velociraptor', def: { hp: 1650, damage: 34, radius: 1.6, reach: 3.7, windup: 1.4, speed: 3.6 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 11, time: 1, from: 6, hit: 1.3 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 10, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Ferocity', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Bellow', look: 'blood', at: [0.6], type: 'velociraptor', n: 3 }] },
  // The Storm Peaks' Time-Lost Proto-Drake.
  timelost: { zone: 'stormpeaks', name: 'The Time-Lost Proto Dragon', base: 'drake', escort: 'drake', def: { hp: 1550, damage: 32, radius: 1.2, reach: 3.2, windup: 1.2, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Time Shift', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Time Lapse', look: 'earth', every: 12, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'heal', name: 'Turn Back', look: 'storm', every: 28, time: 3, below: 0.45, share: 0.07 }] },
  // Icecrown's Black Knight, out by the tournament.
  blackknight: { zone: 'icecrown', name: 'The Blackened Knight', base: 'gravewarden', escort: 'ghoul', def: { hp: 1650, damage: 34, radius: 0.75, reach: 2.6, windup: 1.15, speed: 3.5 }, moves: [
    { kind: 'nova', name: 'Obliterate', look: 'frost', every: 9, time: 1.4, radius: 4.2, hit: 1.4 },
    { kind: 'charge', name: 'Death Grip', look: 'venom', every: 12, time: 0.8, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Death and Decay', look: 'venom', every: 16, time: 1.9, radius: 6.5, hit: 1.1 },
    { kind: 'call', name: 'Army of the Dead', look: 'venom', at: [0.65, 0.35], type: 'ghoul', n: 4 }] },
  // Crystalsong's: Vyragosa of the blue flight, come down from the peaks to the Azure Front.
  vyragosa: { zone: 'crystalsong', name: 'Vyragossa', base: 'drake', escort: 'wyrmkin', def: { hp: 1500, damage: 31, radius: 1.2, reach: 3.2, windup: 1.2, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Frost Breath', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Frost Cleave', look: 'frost', every: 11, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'To Me!', look: 'frost', at: [0.65, 0.35], type: 'wyrmkin', n: 2 }] },
  // Wintergrasp's Archavon the Stone Watcher.
  archavon: { zone: 'wintergrasp', name: 'Archavan the Stone Watcher', base: 'giant', escort: 'rockelemental', def: { hp: 1850, damage: 36, radius: 1.5, reach: 3.8, windup: 1.55, speed: 2.3 }, moves: [
    { kind: 'nova', name: 'Stomp', look: 'earth', every: 10, time: 1.8, radius: 6.5, hit: 1.3 },
    { kind: 'bolt', name: 'Rock Shards', look: 'earth', every: 8, time: 1.8, hit: 1.3, shot: 'rock', speed: 12 },
    { kind: 'charge', name: 'Crushing Leap', look: 'earth', every: 14, time: 1, from: 6, hit: 1.2 },
    { kind: 'enrage', name: 'Berserk', look: 'blood', below: 0.25, hit: 1.3 }] },
  // Holdfast: the commander who was told to hold till relieved.
  castellan: { zone: 'holdfast', name: 'The Castellan', base: 'crusader', escort: 'gravewarden', def: { hp: 2100, damage: 36, radius: 0.6, reach: 2.2, windup: 1.2, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Hold the Line', look: 'frost', every: 10, time: 1.8, radius: 6, hit: 1.4 },
    { kind: 'charge', name: 'Sortie', look: 'storm', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'call', name: 'Man the Walls', look: 'frost', at: [0.75, 0.5, 0.25], type: 'minion', n: 4 },
    { kind: 'enrage', name: 'No Surrender', look: 'blood', below: 0.25, hit: 1.35 }] },
  // The quartermaster, counting out nothing for four hundred.
  tallow: { zone: 'holdfast', captain: true, name: 'Quartermaster Tallow', base: 'plaguebrewer', escort: 'ghoul', def: { hp: 1400, damage: 29, radius: 0.6, reach: 1.7, windup: 1.05, speed: 3.1 }, moves: [
    { kind: 'bolt', name: 'Short Rations', look: 'venom', every: 8, time: 1.8, hit: 1.4, shot: 'hex', speed: 11 },
    { kind: 'nova', name: 'Tip the Pot', look: 'venom', every: 11, time: 1.6, radius: 5, hit: 1.3 },
    { kind: 'call', name: 'Dinner Bell', look: 'venom', at: [0.65, 0.3], type: 'ghoul', n: 3 }] },
  // The sergeant, drilling what's left of the men.
  nought: { zone: 'holdfast', captain: true, name: 'Sergeant Nought', base: 'gravewarden', escort: 'minion', def: { hp: 1600, damage: 32, radius: 0.6, reach: 2.1, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'charge', name: 'At the Double', look: 'earth', every: 10, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'About Turn', look: 'earth', every: 10, time: 1.4, radius: 4.5, hit: 1.4 },
    { kind: 'call', name: 'Fall In', look: 'earth', at: [0.7, 0.35], type: 'minion', n: 4 }] },
  // The drummer, who never got the order to stop.
  pell: { zone: 'holdfast', captain: true, name: 'Drummer Pell', base: 'banshee', escort: 'banshee', def: { hp: 1400, damage: 29, radius: 0.67, reach: 2, windup: 0.95, speed: 3.8 }, moves: [
    { kind: 'nova', name: 'Drum Roll', look: 'storm', every: 8, time: 1.6, radius: 6, hit: 1.3 },
    { kind: 'heal', name: 'Rally', look: 'storm', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'enrage', name: 'Quick March', look: 'storm', below: 0.3, hit: 1.25 }] },
  // What roosts where the guns were.
  battery: { zone: 'holdfast', captain: true, name: 'Old Battery', base: 'gargoyle', escort: 'gargoyle', def: { hp: 1550, damage: 31, radius: 0.73, reach: 2.3, windup: 1.05, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Broadside', look: 'fire', every: 9, time: 1.9, hit: 1.4, shot: 'fireball', speed: 13 },
    { kind: 'charge', name: 'Point Blank', look: 'earth', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Recoil', look: 'fire', every: 13, time: 1.6, radius: 5, hit: 1.2 }] },
};

/** The older bosses (BOSSES, tuning.ts), each still his look's till its zones have guardians of their own, call for help
 *  too (Steve 2026-12-23, from the Immortal review: helpers during a fight, so skills that hit a crowd stay useful). */
const OLD_BOSSES: Partial<Record<EnemyType, GuardianMove[]>> = Object.fromEntries(([
  ['chieftain', 'Rise!', 'venom', 'minion', 3], ['nightwarden', 'To Arms!', 'storm', 'nightelf', 2], ['warlord', 'War Drums', 'blood', 'foresttroll', 2], ['jadelord', 'Fel Call', 'venom', 'satyr', 2],
  ['wyrm', 'Hatchlings', 'fire', 'blackwhelp', 3], ['lich', 'Raise Dead', 'frost', 'ghoul', 3], ['matriarch', 'Call the Flock', 'storm', 'harpy', 3], ['tyrantking', 'Bellow', 'blood', 'velociraptor', 3],
] as [EnemyType, string, MoveLook, EnemyType, number][]).map(([boss, name, look, type, n]) => [boss, [{ kind: 'call', name, look, type, n, at: [0.65, 0.35] }]]));

export const GUARDIAN_IDS = Object.keys(GUARDIANS) as GuardianId[];
/** The guardian a kind of enemy is, if it's one. */
export const guardianOf = (t: EnemyType): Guardian | undefined => GUARDIANS[t as GuardianId];
/** A boss's signature moves (none for an ordinary mob). */
/** A pack leader's one great blow (LEADER, tuning.ts). */
export const LEADER_MOVES: GuardianMove[] = [{ kind: 'nova', name: 'Crushing Blow', look: 'blood', every: 9, time: 2.2, radius: 3.4, hit: 3 }];
/** An enemy's own signature moves, if it has any. */
export const movesFor = (e: { type: EnemyType; lead?: true; rare?: string; rival?: Rival }): GuardianMove[] | undefined => { const f = e.rare ? rareForm(e.type) : undefined; return f ? RARE_FORMS[f].moves : e.lead ? LEADER_MOVES : e.rival && isRival(e.type) ? rivalMoves(e.type, e.rival.race) : movesOf(e.type); };
export const movesOf = (t: EnemyType): GuardianMove[] | undefined => guardianOf(t)?.moves ?? OLD_BOSSES[t];
/** A zone's guardian, if he's built. */
export const guardianIn = (k: string): GuardianId | undefined => GUARDIAN_IDS.find(g => GUARDIANS[g].zone === k && !GUARDIANS[g].captain);
