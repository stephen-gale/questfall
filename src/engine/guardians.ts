// The rift guardians to be (Steve 2026-12-23: "we'll want the bosses to be the possible rift guardians. For zones, notable
// elite enemies will be the rift guardians, such as Hogger"): each zone's notable elite, and in time each dungeon's own
// boss. Till rifts are built, each is his zone's boss quest: waiting in the zone's lair with two of his kind (sim.ts
// spawnBoss). Every zone's guardian, built or not, and the pictures each was made from: docs/guardians.md.
import type { EnemyDef, EnemyType } from './tuning';
import type { ZoneId } from './maps/zones';
import { rareMoves } from './rares';
import type { GarrisonType } from './garrison';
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
  | { kind: 'blow'; every: number; time: number; reach: number; hit: number } // (at whoever he's fighting: stepping away doesn't save you)
  | { kind: 'charge'; every: number; time: number; from: number; hit: number }
  | { kind: 'bolt'; every: number; time: number; hit: number; shot: NonNullable<EnemyDef['ranged']>['shot']; speed: number }
  | { kind: 'heal'; every: number; time: number; below: number; share: number }
  | { kind: 'call'; at: number[]; type: EnemyType; n: number }
  | { kind: 'enrage'; below: number; hit: number });
/** What a move is made of: how the UI colours it. */
export type MoveLook = 'earth' | 'frost' | 'fire' | 'storm' | 'venom' | 'blood' | 'water';

export type GuardianId = 'valroth' | 'zulmarosh' | 'darkhan' | 'srisstiz' | 'sironas' | 'hogger' | 'stitches' | 'bangalash' | 'arugalson' | 'fozruk' | 'mosh' | 'vagash' | 'margol' | 'arikara' | 'arrachea' | 'brumeran' | 'oakenscowl' | 'besseleth' | 'murkdeep' | 'edana'
  | 'foereaper' | 'sooty' | 'maggoteye' | 'zaricotl' | 'volchan' | 'twinmage' | 'sharptalon' | 'zalazane' | 'emberstrife' | 'deathclasp' | 'azuregos' | 'banehollow' | 'mutanus' | 'eranikus' | 'alzzin' | 'balnazzar' | 'wyrmthalak' | 'somnus' | 'vancleeve' | 'herod' | 'arugal' | 'drakkisath' | 'thredd' | 'caliph' | 'nathanos' | 'doane' | 'whitemane' | 'gandling' | 'gathilzog' | 'nekrosk' | 'kromzer' | 'mugthul' | 'gordokk' | 'taragamon' | 'helculer' | 'thalnus' | 'ukorz' | 'charlgah' | 'thaurisson' | 'tortheldrim' | 'araj' | 'amnennar' | 'kazzek' | 'azrethok' | 'thermaplugg' | 'hexx' | 'omen' | 'akumei' | 'archaedus' | 'theradris' | 'rivendere'
  | 'crystalbark' | 'perobas' | 'thelzan' | 'ursoc' | 'drakuru' | 'krush' | 'timelost' | 'blackknight' | 'vyragosa' | 'archavon' // (Northrend's)
  | 'felreaver' | 'boglash' | 'terokk' | 'durn' | 'grulloc' | 'dimensius' | 'doomwalker' // (Outland's)
  | 'vazruden' | 'kelidan' | 'kargath' | 'quagmirran' | 'blackstalker' | 'kalithresh' | 'shaffar' | 'maladaar' | 'ikiss' | 'murmur' | 'epochhunter' | 'aeonus' | 'pathaleon' | 'warpsplinter' | 'skyriss' | 'kaelthas' // (Outland's dungeons')
  | 'ingvar' | 'ymiron' | 'keristrasza' | 'eregos' | 'anubarak' | 'volazj' | 'tharonja' | 'cyanigosa' | 'galdarah' | 'sjonnir' | 'loken' | 'malganis' | 'trialknight' | 'devourer' | 'tyrannus' | 'marwyn' // (Northrend's dungeons')
  | 'lucifronn' | 'magmadarr' | 'gehennash' | 'gharr' | 'geddonn' | 'shazrah' | 'sulfuronn' | 'golemmag' | 'executis' | 'ragnarros' | 'razorgorr' | 'vaelastrass' | 'lashlayar' | 'firemawe' | 'ebonrocc' | 'flamegorr' | 'chromaggos' | 'nefarion' | 'onyxea'
  | 'venoxis' | 'jeklikk' | 'marlii' | 'thekall' | 'arlokk' | 'mandokirr' | 'grilek' | 'hazzarah' | 'renatakki' | 'gahzranka' | 'jindoo' | 'hakkarr' | 'kurinnax' | 'rajax' | 'moamm' | 'buruu' | 'ayamis' | 'ossiriann' | 'skeramm' | 'kryy' | 'yaujj' | 'vemm' | 'sarturra' | 'fankris' | 'viscidius' | 'huhurann' | 'veknilosh' | 'veklorr' | 'ourro' | 'cthunn'
  | 'anubrekhan' | 'faerlinna' | 'maexna' | 'nothh' | 'heigann' | 'lothebb' | 'razuvius' | 'gothikk' | 'korthaz' | 'blaumeuxx' | 'zelliek' | 'rivendair' | 'patchwerck' | 'grobulus' | 'glutt' | 'stalag' | 'feugenn' | 'thadius' | 'saphiron' | 'kelthuzadd'
  | 'hyakkis' | 'shadikkith' | 'rokadd' | 'attumenn' | 'moroess' | 'maidenvirtue' | 'bigbadwolf' | 'oldcrone' | 'romullo' | 'curattor' | 'shadearan' | 'illhooff' | 'netherspight' | 'blackhande' | 'nightbayne' | 'malchezzar' | 'kroshh' | 'olmm' | 'kigler' | 'blindeyes' | 'maulgarr' | 'gruull' | 'magtheridonn'
  | 'hydross' | 'lurkerbelow' | 'leotheras' | 'karathress' | 'morogrim' | 'vashj' | 'alar' | 'voidreaver' | 'solarian' | 'thaladred' | 'sanguinar' | 'capernian' | 'telonicus' | 'kaelthass' | 'winterchill' | 'anetheron' | 'kazrogal' | 'azgalor' | 'archimonde'
  | 'najentus' | 'supremus' | 'shadeakama' | 'teron' | 'gurtogg' | 'reliquary' | 'shahraz' | 'gathios' | 'zerevor' | 'malande' | 'veras' | 'illidan'
  | 'akilzon' | 'nalorakk' | 'janalai' | 'halazzi' | 'malacrass' | 'zuljin' | 'kalecgos' | 'sathrovarr' | 'brutallus' | 'felmyst' | 'alythess' | 'sacrolash' | 'muru' | 'entropius' | 'kiljaeden'
  | 'tenebron' | 'shadron' | 'vesperon' | 'sartharion' | 'malygos' | 'flamewatcher' | 'stormwatcher' | 'icewatcher' | 'stonewatcher' | 'saviana' | 'baltharus' | 'zarithrian' | 'halion'
  | 'leviathan' | 'ignis' | 'razorscale' | 'xt' | 'steelbreaker' | 'molgeim' | 'brundir' | 'kologarn' | 'auriaya' | 'hodir' | 'thorim' | 'freya' | 'mimiron' | 'vezax' | 'algalon' | 'yoggsaron'
  | 'gormok' | 'dreadscale' | 'acidmaw' | 'icehowl' | 'jaraxxus' | 'gorgrim' | 'fjola' | 'eydis' | 'anubarakk'
  | 'marrowgar' | 'deathwhisper' | 'overlord' | 'saurfang' | 'festergut' | 'rotface' | 'putricide' | 'valanar' | 'keleseth' | 'taldaram' | 'lanathel' | 'svalna' | 'sindragosa' | 'lichking'; // (the raids of the old world, each raid's bosses in their order, its last the last)

export interface Guardian {
  zone: ZoneId; name: string;
  /** The mob whose body, blow and voice are his. */
  base: Exclude<EnemyType, GuardianId | RivalType | GarrisonType>;
  escort: EnemyType;
  def: Pick<EnemyDef, 'hp' | 'damage' | 'radius' | 'reach' | 'windup'> & Partial<EnemyDef>;
  moves: GuardianMove[];
  /** One of a raid's lesser bosses: he waits in his own room (`ZoneMap.bosses`), and the raid's last is its guardian. */
  room?: true;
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
  bangalash: { zone: 'jungle', name: 'King Bangalash', base: 'tiger', escort: 'panther', def: { hp: 1150, damage: 24, radius: 0.8, reach: 2.4, windup: 0.85, speed: 4.6 }, moves: [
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
  fozruk: { zone: 'arathi', name: 'Fozruk', base: 'giant', escort: 'rockelemental', def: { hp: 1550, damage: 33, radius: 1.4, reach: 3.6, windup: 1.5, speed: 2.2 }, moves: [
    { kind: 'nova', name: 'Ground Tremor', look: 'earth', every: 10, time: 1.8, radius: 6, hit: 1.2 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 14, time: 1.2, radius: 4, hit: 1 },
    { kind: 'call', name: 'Followers', look: 'earth', at: [0.65, 0.35], type: 'kobold', n: 3 }] },
  // Un'Goro's King Mosh: Terrifying Roar, Trample, Rend.
  mosh: { zone: 'crater', name: 'King Mosh', base: 'trex', escort: 'velociraptor', def: { hp: 1350, damage: 31, radius: 1.53, reach: 3.6, windup: 1.45, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Terrifying Roar', look: 'blood', every: 13, time: 1.7, radius: 6.5, hit: 0.9 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 11, time: 1.3, radius: 4.5, hit: 1.2 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.25, hit: 1.25 },
    { kind: 'call', name: 'Bellow', look: 'blood', at: [0.6], type: 'velociraptor', n: 3 }] },
  // Dun Morogh's Vagash: Glacial Roar.
  vagash: { zone: 'dunmorogh', name: 'Vagash', base: 'yeti', escort: 'wolf', def: { hp: 1300, damage: 26, radius: 0.87, reach: 2.5, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Glacial Roar', look: 'frost', every: 10, time: 1.6, radius: 5.5, hit: 1.1 },
    { kind: 'charge', name: 'Charge', look: 'earth', every: 13, time: 0.8, from: 5, hit: 1.1 },
    { kind: 'call', name: 'Howl', look: 'frost', at: [0.65, 0.35], type: 'wolf', n: 3 }] },
  // Searing Gorge's Margol the Rager: Chained Bolt, Thunderclap.
  margol: { zone: 'searinggorge', name: 'Margol the Rager', base: 'thunderlizard', escort: 'golemling', def: { hp: 1400, damage: 28, radius: 1.47, reach: 3.2, windup: 1.15, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Chained Bolt', look: 'storm', every: 9, time: 2, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 12, time: 1.4, radius: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Rage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Shaken Loose', look: 'earth', at: [0.6], type: 'golemling', n: 2 }] },
  // Thousand Needles' Arikara: Lightning Bolt, Enrage.
  arikara: { zone: 'thousandneedles', name: 'Arikara', base: 'windserpent', escort: 'windserpent', def: { hp: 1150, damage: 24, radius: 0.73, reach: 2.3, windup: 1.0, speed: 3.9 }, moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 7, time: 1.8, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.35, hit: 1.35 },
    { kind: 'call', name: 'Call of the Winds', look: 'storm', at: [0.7, 0.35], type: 'windserpent', n: 2 }] },
  // Mulgore's Arra'chea: Rushing Charge, Thunderclap.
  arrachea: { zone: 'mulgore', name: 'Arra\'chea', base: 'kodo', escort: 'kodo', def: { hp: 1500, damage: 28, radius: 1.7, reach: 3.4, windup: 1.25, speed: 3.4 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 10, time: 0.9, from: 6, hit: 1.3 },
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 11, time: 1.5, radius: 5.5, hit: 1.1 },
    { kind: 'call', name: 'Stampede', look: 'earth', at: [0.6], type: 'kodo', n: 2 }] },
  // Winterspring's Brumeran: Lightning Breath, Enrage.
  brumeran: { zone: 'snow', name: 'Brumeran', base: 'chimaera', escort: 'chimaera', def: { hp: 1350, damage: 28, radius: 1.07, reach: 3.2, windup: 1.2, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Lightning Breath', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Wing Buffet', look: 'frost', every: 13, time: 1.3, radius: 5, hit: 0.9 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Brood', look: 'frost', at: [0.55], type: 'chimaera', n: 2 }] },
  // Eversong's Chieftain Zul'Marosh: Cleave, his axe throwers called in.
  zulmarosh: { zone: 'eversong', name: 'Chieftain Zul\'Marosh', base: 'foresttroll', escort: 'foresttrollaxe', def: { hp: 1100, damage: 23, radius: 0.73, reach: 2.7, windup: 1.2, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 9, time: 1.3, radius: 3.6, hit: 1.4 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Call of the Amani', look: 'blood', at: [0.65, 0.35], type: 'foresttrollaxe', n: 2 }] },
  // The Ghostlands' Dar'Khan Drathir: Shadow Bolt, Shadow Nova, the dead got up again.
  darkhan: { zone: 'ghostlands', name: 'Dar\'Khan Drathir', base: 'necromancer', escort: 'minion', def: { hp: 1150, damage: 25, radius: 0.6, reach: 2, windup: 1.1, speed: 3.2, clipAttack: 'Spellcast_Shoot', ranged: { shot: 'shadow', speed: 10, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt Volley', look: 'venom', every: 8, time: 1.9, hit: 1.4, shot: 'shadow', speed: 10 },
    { kind: 'nova', name: 'Shadow Nova', look: 'venom', every: 12, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Raise Dead', look: 'venom', at: [0.7, 0.35], type: 'minion', n: 3 }] },
  // Azuremyst's Warlord Sriss'tiz: Tidal Wave, Frenzy.
  srisstiz: { zone: 'azuremyst', name: 'Warlord Sriss\'tiz', base: 'naga', escort: 'naga', def: { hp: 1150, damage: 23, radius: 0.93, reach: 2.7, windup: 1.2, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Tidal Slam', look: 'water', every: 10, time: 1.5, radius: 4.6, hit: 1.2 },
    { kind: 'enrage', name: 'Frenzy', look: 'water', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Out of the Deep', look: 'water', at: [0.65, 0.35], type: 'nagacaster', n: 2 }] },
  // Bloodmyst's Sironas: Curse of Blood, Immolate, Uppercut.
  sironas: { zone: 'bloodmyst', name: 'Sironas', base: 'bloodelfcaster', escort: 'bloodelf', def: { hp: 1250, damage: 25, radius: 0.73, reach: 2.4, windup: 1.1, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Immolate', look: 'fire', every: 8, time: 1.8, hit: 1.3, shot: 'fireball', speed: 11 },
    { kind: 'nova', name: 'Uppercut', look: 'blood', every: 11, time: 1.2, radius: 3.4, hit: 1.4 },
    { kind: 'heal', name: 'Feeding on the Coil', look: 'venom', every: 25, time: 2.8, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Sunhawks, to Me', look: 'fire', at: [0.65, 0.35], type: 'bloodelf', n: 2 }] },
  // The Scarlet Enclave's High Inquisitor Valroth: Scarlet Punishment, Renew, the prison's guard.
  valroth: { zone: 'enclave', name: 'High Inquisitor Valroth', base: 'inquisitor', escort: 'crusader', def: { hp: 1200, damage: 25, radius: 0.73, reach: 2.4, windup: 1.1, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Inquisitor\'s Penance', look: 'fire', every: 9, time: 1.9, hit: 1.4, shot: 'bolt', speed: 12 },
    { kind: 'nova', name: 'Scarlet Punishment', look: 'blood', every: 12, time: 1.5, radius: 4.4, hit: 1.2 },
    { kind: 'heal', name: 'Renew', look: 'fire', every: 24, time: 2.6, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Bar the Doors', look: 'fire', at: [0.65, 0.35], type: 'crusader', n: 2 }] },
  // Teldrassil's Oakenscowl.
  oakenscowl: { zone: 'teldrassil', name: 'Oakenscowl', base: 'treant', escort: 'treant', def: { hp: 1200, damage: 25, radius: 0.67, reach: 2.1, windup: 1.35, speed: 2.4 }, moves: [
    { kind: 'nova', name: 'Grasping Roots', look: 'venom', every: 11, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'heal', name: 'Regrowth', look: 'venom', every: 25, time: 2.6, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Awaken', look: 'venom', at: [0.65], type: 'treant', n: 2 }] },
  // Stonetalon's Besseleth: Venom Sting, Web.
  besseleth: { zone: 'canyons', name: 'Besseleth', base: 'spiderlurker', escort: 'spiderlurker', def: { hp: 1200, damage: 25, radius: 0.73, reach: 2.1, windup: 1.05, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Venom Sting', look: 'venom', every: 8, time: 1.8, hit: 1.3, shot: 'hex', speed: 10 },
    { kind: 'call', name: 'Hatch', look: 'venom', at: [0.7, 0.35], type: 'spiderlurker', n: 3 }] },
  // Darkshore's Murkdeep: Sunder Armor, his murlocs come out of the sea.
  murkdeep: { zone: 'darkshore', name: 'Murkdeep', base: 'murloc', escort: 'murloc', def: { hp: 1150, damage: 23, radius: 0.56, reach: 2, windup: 0.95, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Tidal Slam', look: 'water', every: 10, time: 1.4, radius: 4.5, hit: 1.2 },
    { kind: 'call', name: 'Mrglglgl!', look: 'water', at: [0.7, 0.35], type: 'murloc', n: 3 }] },
  // Feralas's Edana Hatetalon: Chain Lightning, Lightning Cloud.
  edana: { zone: 'forest', name: 'Edana Hatetalon', base: 'harpy', escort: 'harpy', def: { hp: 1150, damage: 25, radius: 0.6, reach: 2, windup: 1.0, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 8, time: 1.8, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Lightning Cloud', look: 'storm', every: 12, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Call the Flock', look: 'storm', at: [0.7, 0.35], type: 'harpy', n: 3 }] },
  // Westfall's Foe Reaper 4000.
  foereaper: { zone: 'westfall', name: 'Foe Reaper 4000', base: 'harvestgolem', escort: 'harvestgolem', def: { hp: 1400, damage: 28, radius: 0.93, reach: 2.5, windup: 1.2, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Reaping Whirl', look: 'blood', every: 10, time: 1.5, radius: 4.5, hit: 1.3 },
    { kind: 'enrage', name: 'Overdrive', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Harvest', look: 'earth', at: [0.7, 0.35], type: 'harvestgolem', n: 2 }] },
  // Loch Modan's Ol' Sooty: Sundering Swipe.
  sooty: { zone: 'lochmodan', name: 'Ol\' Sooty', base: 'bear', escort: 'bear', def: { hp: 1250, damage: 25, radius: 0.93, reach: 2.4, windup: 0.95, speed: 4.0 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Sundering Swipe', look: 'blood', every: 10, time: 1.2, radius: 3.6, hit: 1.4 },
    { kind: 'call', name: 'Roar', look: 'blood', at: [0.7, 0.35], type: 'bear', n: 2 }] },
  // Tirisfal's Maggot Eye: Curse of Thule, Life Harvest.
  maggoteye: { zone: 'tirisfal', name: 'Maggot Eye', base: 'gnoll', escort: 'gnoll', def: { hp: 1100, damage: 23, radius: 0.6, reach: 2, windup: 1.0, speed: 3.4 }, moves: [
    { kind: 'bolt', name: 'Curse of Thule', look: 'venom', every: 9, time: 1.8, hit: 1.3, shot: 'shadow', speed: 10 },
    { kind: 'heal', name: 'Life Harvest', look: 'blood', every: 25, time: 2.8, below: 0.55, share: 0.06 },
    { kind: 'call', name: 'Rot Hide Pack', look: 'venom', at: [0.7, 0.35], type: 'gnoll', n: 3 }] },
  // Badlands' Zaricotl.
  zaricotl: { zone: 'badlands', name: 'Zaricotl', base: 'roc', escort: 'vulture', def: { hp: 1150, damage: 25, radius: 1, reach: 2.7, windup: 0.95, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Swoop', look: 'blood', every: 9, time: 0.7, from: 4.5, hit: 1.3 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 12, time: 1.3, radius: 4.5, hit: 1 },
    { kind: 'call', name: 'Carrion Call', look: 'blood', at: [0.7, 0.35], type: 'vulture', n: 3 }] },
  // The Burning Steppes' Volchan: Fire Nova, Flamecrack.
  volchan: { zone: 'peaks', name: 'Volchan', base: 'giant', escort: 'golemling', def: { hp: 1550, damage: 33, radius: 1.4, reach: 3.6, windup: 1.5, speed: 2.2 }, moves: [
    { kind: 'nova', name: 'Fire Nova', look: 'fire', every: 9, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'nova', name: 'Flamecrack', look: 'fire', every: 15, time: 1.9, radius: 6.5, hit: 1.2 },
    { kind: 'call', name: 'Eruption', look: 'fire', at: [0.65, 0.35], type: 'golemling', n: 3 }] },
  // Deadwind Pass's ogre mages: they stand off and cast, Bloodlust.
  twinmage: { zone: 'deadwind', name: 'Deadwind Ogre Mage', base: 'ogremage', escort: 'ogre', def: { hp: 1200, damage: 25, radius: 1.1, reach: 2.2, windup: 1.3, speed: 2.4, ranged: { shot: 'fireball', speed: 9, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Arcane Blast', look: 'storm', every: 10, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'enrage', name: 'Bloodlust', look: 'blood', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Two-Voiced Bellow', look: 'blood', at: [0.65, 0.35], type: 'ogre', n: 1 }] },
  // Ashenvale's Sharptalon: Pierce Armor.
  sharptalon: { zone: 'moonwood', name: 'Sharptalon', base: 'hippogryph', escort: 'hippogryph', def: { hp: 1250, damage: 26, radius: 1.13, reach: 2.8, windup: 1.0, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Swoop', look: 'storm', every: 10, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Pierce Armor', look: 'blood', every: 11, time: 1.3, radius: 4, hit: 1.3 },
    { kind: 'call', name: 'Shrill Cry', look: 'storm', at: [0.7, 0.35], type: 'hippogryph', n: 2 }] },
  // Durotar's Zalazane: Healing Wave, Shrink, and the trolls he's hexed.
  zalazane: { zone: 'durotar', name: 'Zalazane', base: 'trollhexer', escort: 'troll', def: { hp: 1100, damage: 22, radius: 0.5, reach: 1.6, windup: 1.1, speed: 3.0, ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shrink', look: 'venom', every: 10, time: 1.8, hit: 1.3, shot: 'hex', speed: 10 },
    { kind: 'heal', name: 'Healing Wave', look: 'water', every: 25, time: 2.6, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Hexed Trolls', look: 'venom', at: [0.7, 0.35], type: 'troll', n: 3 }] },
  // Dustwallow's Emberstrife: Flame Breath, Cleave.
  emberstrife: { zone: 'dustwallow', name: 'Emberstrife', base: 'drake', escort: 'blackwhelp', def: { hp: 1250, damage: 24, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.6 }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 9, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 13, time: 1.6, radius: 6, hit: 1 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.25, hit: 1.15 },
    { kind: 'call', name: 'Hatchlings', look: 'fire', at: [0.5], type: 'blackwhelp', n: 2 }] },
  // Silithus's Deathclasp: Knock Away, Poison.
  deathclasp: { zone: 'silithus', name: 'Deathclasp', base: 'scorpid', escort: 'scorpid', def: { hp: 1400, damage: 28, radius: 0.73, reach: 2.1, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Knock Away', look: 'earth', every: 10, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Poison', look: 'venom', every: 9, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 },
    { kind: 'call', name: 'From the Sand', look: 'venom', at: [0.7, 0.35], type: 'scorpid', n: 2 }] },
  // Azshara's Azuregos: Manastorm, Frost Breath.
  azuregos: { zone: 'cove', name: 'Azuregos', base: 'wyrm', escort: 'dragonspawn', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'Manastorm', look: 'frost', every: 12, time: 1.8, radius: 6.5, hit: 1.1 },
    { kind: 'bolt', name: 'Frost Breath', look: 'frost', every: 9, time: 2, hit: 1.4, shot: 'waterbolt', speed: 11 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.25, hit: 1.25 },
    { kind: 'call', name: 'Wings of Azshara', look: 'frost', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // Felwood's Lord Banehollow: Shadow Shock, Carrion Swarm.
  banehollow: { zone: 'felwood', name: 'Lord Banehollow', base: 'dreadlord', escort: 'felhound', def: { hp: 1350, damage: 28, radius: 0.8, reach: 2.9, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Carrion Swarm', look: 'venom', every: 11, time: 1.6, radius: 5.5, hit: 1.1 },
    { kind: 'bolt', name: 'Shadow Shock', look: 'storm', every: 9, time: 1.8, hit: 1.3, shot: 'shadow', speed: 12 },
    { kind: 'call', name: 'Loose the Hounds', look: 'venom', at: [0.7, 0.35], type: 'felhound', n: 2 }] },
  // The Wailing Caverns' Mutanus: Thundercrack, Terrify.
  mutanus: { zone: 'wailingcaverns', name: 'Mutanus the Devourer', base: 'murloc', escort: 'murloc', def: { hp: 1350, damage: 27, radius: 0.56, reach: 2, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Thundercrack', look: 'storm', every: 10, time: 1.5, radius: 5, hit: 1.2 },
    { kind: 'nova', name: 'Terrify', look: 'venom', every: 15, time: 1.7, radius: 6, hit: 0.9 },
    { kind: 'enrage', name: 'Devour', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Mrrgrglbrgl!', look: 'water', at: [0.7, 0.35], type: 'murloc', n: 3 }] },
  // The Temple of Atal'Hakkar's Shade of Eranikus: War Stomp, Acid Breath, Thrash.
  eranikus: { zone: 'sunkentemple', name: 'Shade of Eranikus', base: 'wyrm', escort: 'wyrmkin', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.6 }, moves: [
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
  balnazzar: { zone: 'stratholmeliving', name: 'Balnazzar', base: 'dreadlord', escort: 'zombie', def: { hp: 1450, damage: 30, radius: 0.8, reach: 2.9, windup: 1.15, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Mind Blast', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Psychic Scream', look: 'storm', every: 13, time: 1.6, radius: 6, hit: 0.9 },
    { kind: 'enrage', name: 'Fury of the Legion', look: 'blood', below: 0.25, hit: 1.3 },
    { kind: 'call', name: 'Raise Dead', look: 'venom', at: [0.65, 0.35], type: 'zombie', n: 3 }] },
  // Lower Blackrock Spire's Overlord Wyrmthalak: Sweeping Slam, his warders at half health, Frenzy.
  wyrmthalak: { zone: 'lowerblackrock', name: 'Overlord Wyrmthalak', base: 'scalebane', escort: 'dragonspawn', def: { hp: 1350, damage: 28, radius: 1.27, reach: 3.2, windup: 1.25, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Sweeping Slam', look: 'earth', every: 10, time: 1.5, radius: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Warders', look: 'fire', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // The Swamp of Sorrows' Somnus: Corrosive Acid Breath, Wing Flap.
  somnus: { zone: 'swamp', name: 'Somnus', base: 'wyrm', escort: 'wyrmkin', def: { hp: 1350, damage: 29, radius: 1.27, reach: 3.5, windup: 1.5, speed: 2.7 }, moves: [
    { kind: 'bolt', name: 'Acid Breath', look: 'venom', every: 9, time: 2, hit: 1.4, shot: 'hex', speed: 11 },
    { kind: 'nova', name: 'Wing Flap', look: 'earth', every: 12, time: 1.6, radius: 6, hit: 1 },
    { kind: 'call', name: 'Dreamers', look: 'venom', at: [0.65, 0.35], type: 'dragonspawn', n: 2 }] },
  // The Deadmines' Edwin VanCleef: Dual Wield, his Allies called in.
  vancleeve: { zone: 'cave', name: 'Edwin VanCleef', base: 'woodbandit', escort: 'woodbandit', def: { hp: 1350, damage: 23, radius: 0.55, reach: 2.0, windup: 0.85, speed: 4.0, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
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
  arugal: { zone: 'shadowfang', name: 'Archmage Arugal', base: 'inquisitor', escort: 'worgen', def: { hp: 1100, damage: 23, radius: 0.55, reach: 1.9, windup: 1.1, speed: 3.0, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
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
  thredd: { zone: 'stockade', name: 'Bazil Thredd', base: 'woodbandit', escort: 'woodbandit', def: { hp: 1300, damage: 24, radius: 0.55, reach: 2.0, windup: 0.9, speed: 3.9, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'nova', name: 'Smoke Bomb', look: 'storm', every: 11, time: 1.4, radius: 4.5, hit: 1.1 },
    { kind: 'enrage', name: 'Battle Shout', look: 'blood', below: 0.35, hit: 1.25 },
    { kind: 'call', name: 'Jailbreak', look: 'blood', at: [0.7, 0.35], type: 'woodbandit', n: 3 }] },
  // Tanaris's Caliph Scorpidsting, leader of the Wastewander: poison, the sands, his bandits.
  caliph: { zone: 'desert', name: 'Caliph Scorpidsting', base: 'bandit', escort: 'bandit', def: { hp: 1400, damage: 25, radius: 0.55, reach: 2.0, windup: 0.9, speed: 4.0, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'charge', name: 'Sand Step', look: 'earth', every: 12, time: 0.7, from: 4.5, hit: 1.2 },
    { kind: 'bolt', name: 'Scorpid Venom', look: 'venom', every: 10, time: 1.8, hit: 1.3, shot: 'hex', speed: 11 },
    { kind: 'call', name: 'Bandits', look: 'earth', at: [0.7, 0.35], type: 'bandit', n: 3 }] },
  // Eastern Plaguelands' Nathanos Blightcaller: Multi-Shot's axe, Shadow Shot, his blighthounds.
  nathanos: { zone: 'epl', name: 'Nathanos Blightcaller', base: 'gravewarden', escort: 'plaguehound', def: { hp: 1400, damage: 28, radius: 0.55, reach: 2.0, windup: 0.95, speed: 3.8, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'bolt', name: 'Thrown Axe', look: 'blood', every: 9, time: 1.6, hit: 1.4, shot: 'axe', speed: 12 },
    { kind: 'nova', name: 'Blight', look: 'venom', every: 12, time: 1.6, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Blighthounds', look: 'venom', at: [0.7, 0.35], type: 'plaguehound', n: 2 }] },
  // The Scarlet Library's Arcanist Doan: Arcane Explosion, Detonation, his guards.
  doane: { zone: 'scarletlibrary', name: 'Arcanist Doan', base: 'inquisitor', escort: 'crusader', def: { hp: 1100, damage: 23, radius: 0.55, reach: 1.9, windup: 1.1, speed: 3.0, ranged: { shot: 'fireball', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 9, time: 1.3, radius: 4, hit: 1.0 },
    { kind: 'nova', name: 'Detonation', look: 'fire', every: 17, time: 2.6, radius: 7, hit: 1.8 },
    { kind: 'call', name: 'Guards', look: 'fire', at: [0.65, 0.35], type: 'crusader', n: 2 }] },
  // The Scarlet Cathedral's High Inquisitor Whitemane: Holy Smite, Heal, Arise, My Champion.
  whitemane: { zone: 'scarletcathedral', name: 'High Inquisitor Whitemane', base: 'inquisitor', escort: 'crusader', def: { hp: 1150, damage: 23, radius: 0.55, reach: 1.9, windup: 1.1, speed: 3.1, ranged: { shot: 'bolt', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Holy Smite', look: 'fire', every: 9, time: 2, hit: 1.5, shot: 'bolt', speed: 12 },
    { kind: 'heal', name: 'Heal', look: 'fire', every: 22, time: 2.8, below: 0.6, share: 0.06 },
    { kind: 'call', name: 'Arise, My Champion', look: 'fire', at: [0.65, 0.35], type: 'crusader', n: 2 }] },
  // Scholomance's Darkmaster Gandling: Arcane Missiles, Curse, and the pupils he raises.
  gandling: { zone: 'crypt', name: 'Darkmaster Gandling', base: 'necromancer', escort: 'minion', def: { hp: 1200, damage: 25, radius: 0.55, reach: 1.9, windup: 1.1, speed: 3.0, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Harsh Lesson', look: 'venom', every: 12, time: 1.6, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Rise!', look: 'venom', at: [0.7, 0.35], type: 'minion', n: 3 }] },
  // Redridge's Gath'Ilzogg: Shield Slam, Battle Stance, the keep's grunts.
  gathilzog: { zone: 'redridge', name: 'Gath\'Ilzogg', base: 'orc', escort: 'orc', def: { hp: 1400, damage: 26, radius: 0.6, reach: 2.0, windup: 1.05, speed: 3.4 }, moves: [
    { kind: 'charge', name: 'Shield Rush', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Sundering Blow', look: 'blood', every: 10, time: 1.4, radius: 4, hit: 1.3 },
    { kind: 'call', name: 'To the Keep!', look: 'blood', at: [0.7, 0.35], type: 'orc', n: 3 }] },
  // Wetlands' Chieftain Nek'rosh: Battle Shout, Demoralizing Shout, his clan.
  nekrosk: { zone: 'wetlands', name: 'Chieftain Nek\'rosh', base: 'orc', escort: 'orc', def: { hp: 1400, damage: 29, radius: 0.6, reach: 2.2, windup: 1.2, speed: 3.3, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Long Cut', look: 'blood', every: 10, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'enrage', name: 'Battle Shout', look: 'blood', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Clan Horn', look: 'blood', at: [0.65, 0.35], type: 'orc', n: 3 }] },
  // The Barrens' Warlord Krom'zar, the centaur warlord: Battle Shout, Strike, his clans.
  kromzer: { zone: 'barrens', name: 'Warlord Krom\'zar', base: 'centaur', escort: 'centaur', def: { hp: 1350, damage: 28, radius: 1, reach: 2.8, windup: 1.05, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Lance Charge', look: 'earth', every: 10, time: 0.8, from: 6, hit: 1.3 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 12, time: 1.4, radius: 4.5, hit: 1.1 },
    { kind: 'enrage', name: 'Battle Shout', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'War Horn', look: 'blood', at: [0.65, 0.35], type: 'centaur', n: 2 }] },
  // Alterac's Mug'thol, who wears the Crown of Will: Strike, the crown's will, his ogres.
  mugthul: { zone: 'alterac', name: 'Mug\'thol', base: 'ogre', escort: 'ogre', def: { hp: 1550, damage: 32, radius: 1.13, reach: 3.2, windup: 1.35, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Ground Slam', look: 'earth', every: 11, time: 1.7, radius: 5.5, hit: 1.3 },
    { kind: 'bolt', name: 'Crown of Will', look: 'storm', every: 13, time: 2, hit: 1.3, shot: 'shadow', speed: 10 },
    { kind: 'call', name: 'Obey!', look: 'storm', at: [0.65, 0.35], type: 'ogre', n: 2 }] },
  // Dire Maul North's King Gordok: Berserker Charge, War Stomp, Mortal Strike, his ogres.
  gordokk: { zone: 'diremaulnorth', name: 'King Gordok', base: 'ogre', escort: 'ogre', def: { hp: 1550, damage: 34, radius: 1.13, reach: 3.2, windup: 1.4, speed: 2.7, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'charge', name: 'Berserker Charge', look: 'blood', every: 13, time: 0.9, from: 5.5, hit: 1.2 },
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'enrage', name: 'Mortal Strike', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Guards!', look: 'blood', at: [0.65, 0.35], type: 'ogre', n: 2 }] },
  // Ragefire Chasm's Taragaman the Hungerer: Uppercut, Fire Nova, the cult's imps.
  taragamon: { zone: 'ragefire', name: 'Taragaman the Hungerer', base: 'felguard', escort: 'satyr', def: { hp: 1250, damage: 25, radius: 0.8, reach: 3.2, windup: 1.25, speed: 3.1, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Fire Nova', look: 'fire', every: 10, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'charge', name: 'Uppercut', look: 'fire', every: 13, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Feed Me', look: 'fire', at: [0.7, 0.35], type: 'imp', n: 2 }] },
  // Hillsbrad's Helcular, raised by his own rod: Shadow Bolt, his puppets.
  helculer: { zone: 'hillsbrad', name: 'Helcular', base: 'plaguebrewer', escort: 'minion', def: { hp: 1150, damage: 24, radius: 0.55, reach: 1.9, windup: 1.1, speed: 3.0, clipAttack: 'Spellcast_Shoot', ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'heal', name: 'The Rod\'s Gift', look: 'blood', every: 24, time: 2.8, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Puppets', look: 'venom', at: [0.7, 0.35], type: 'minion', n: 3 }] },
  // The Scarlet Graveyard's Bloodmage Thalnos: Flame Spike, Shadow Bolt, the graves opening.
  thalnus: { zone: 'scarletgraveyard', name: 'Bloodmage Thalnos', base: 'necromancer', escort: 'minion', def: { hp: 1100, damage: 23, radius: 0.55, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'fireball', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Flame Spike', look: 'fire', every: 11, time: 1.7, radius: 5, hit: 1.3 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'Gorefiend\'s Grasp', look: 'venom', at: [0.65, 0.35], type: 'minion', n: 3 }] },
  // Zul'Farrak's Chief Ukorz Sandscalp: Wide Slash, Cleave, Frenzy, his tribe.
  ukorz: { zone: 'zulfarak', name: 'Chief Ukorz Sandscalp', base: 'sandtroll', escort: 'sandtroll', def: { hp: 1400, damage: 29, radius: 0.6, reach: 2.2, windup: 1.15, speed: 3.6, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Wide Slash', look: 'blood', every: 10, time: 1.5, radius: 5, hit: 1.3 },
    { kind: 'charge', name: 'Leap', look: 'earth', every: 12, time: 0.8, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'War Cry', look: 'blood', at: [0.65, 0.35], type: 'sandtroll', n: 3 }] },
  // Razorfen Kraul's Charlga Razorflank: Chain Bolt, Mana Spike, Purity's heal, her guard.
  charlgah: { zone: 'razorfenkraul', name: 'Charlga Razorflank', base: 'earthcaller', escort: 'quilboar', def: { hp: 1150, damage: 24, radius: 0.67, reach: 1.8, windup: 1.1, speed: 2.8, ranged: { shot: 'lightning', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Chain Bolt', look: 'storm', every: 9, time: 2, hit: 1.5, shot: 'lightning', speed: 12 },
    { kind: 'heal', name: 'Renew', look: 'venom', every: 24, time: 2.8, below: 0.6, share: 0.06 },
    { kind: 'nova', name: 'Bramble Burst', look: 'earth', every: 13, time: 1.7, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Defend the Spire', look: 'earth', at: [0.65, 0.35], type: 'quilboar', n: 2 }] },
  // Blackrock Depths' Emperor Dagran Thaurissan: Hand of Thaurissan, Avatar of Flame, his guard.
  thaurisson: { zone: 'blackrockdepths', name: 'Emperor Dagran Thaurissan', base: 'ironguard', escort: 'ironguard', def: { hp: 1500, damage: 31, radius: 0.51, reach: 1.9, windup: 1.2, speed: 2.9 }, moves: [
    { kind: 'bolt', name: 'Hand of Thaurissan', look: 'fire', every: 9, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'nova', name: 'Hammerfall', look: 'fire', every: 12, time: 1.7, radius: 5.5, hit: 1.3 },
    { kind: 'enrage', name: 'Avatar of Flame', look: 'fire', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Imperial Guard', look: 'fire', at: [0.65, 0.35], type: 'ironguard', n: 3 }] },
  // Dire Maul West's Prince Tortheldrin: Whirlwind, Arcane Blast, Thrash, the shades of his people.
  tortheldrim: { zone: 'diremaulwest', name: 'Prince Tortheldrin', base: 'nightelf', escort: 'apparition', def: { hp: 1400, damage: 30, radius: 0.55, reach: 2.0, windup: 0.9, speed: 4.0, clipAttack: 'Dualwield_Melee_Attack_Chop', clipImpact: 0.45 }, moves: [
    { kind: 'nova', name: 'Whirlwind', look: 'storm', every: 10, time: 1.5, radius: 5, hit: 1.4 },
    { kind: 'bolt', name: 'Arcane Blast', look: 'storm', every: 11, time: 2, hit: 1.4, shot: 'moonfire', speed: 12 },
    { kind: 'enrage', name: 'Thrash', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'Shades', look: 'storm', at: [0.65, 0.35], type: 'apparition', n: 2 }] },
  // Western Plaguelands' Araj the Summoner: Frostbolt, Frost Nova, berserkers and wraiths called up.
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
  kazzek: { zone: 'blastedlands', name: 'Lord Kazzak', base: 'felguard', escort: 'felhound', def: { hp: 1550, damage: 33, radius: 0.65, reach: 2.6, windup: 1.25, speed: 3.1, clipAttack: '1H_Melee_Attack_Chop' }, idle: 'Idle', moves: [
    { kind: 'nova', name: 'Shadow Volley', look: 'storm', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'bolt', name: 'Void Bolt', look: 'storm', every: 12, time: 2, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'heal', name: 'Capture Soul', look: 'blood', every: 26, time: 2.8, below: 0.5, share: 0.05 },
    { kind: 'enrage', name: 'Supreme', look: 'blood', below: 0.25, hit: 1.35 },
    { kind: 'call', name: 'Hounds of the Scar', look: 'venom', at: [0.6], type: 'felhound', n: 2 }] },
  // Desolace's Lord Azrethoc: his Bellow, Shadow Torch, Enrage, the coven's imps.
  azrethok: { zone: 'desolace', name: 'Lord Azrethoc', base: 'felguard', escort: 'imp', def: { hp: 1350, damage: 22, radius: 0.75, reach: 2.9, windup: 1.2, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, idle: 'Idle', moves: [
    { kind: 'nova', name: 'Bellow', look: 'fire', every: 10, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'charge', name: 'Rush', look: 'earth', every: 13, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.15 },
    { kind: 'call', name: 'The Coven\'s Gift', look: 'fire', at: [0.5], type: 'imp', n: 2 }] },
  // Gnomeregan's Mekgineer Thermaplugg: his walking bombs, Knock Away, the steam.
  thermaplugg: { zone: 'gnomeregan', name: 'Mekgineer Thermaplugg', base: 'shredder', escort: 'gnome', def: { hp: 1700, damage: 29, radius: 1.1, reach: 3, windup: 1.25, speed: 2.9, clipAttack: 'Unarmed_Melee_Attack_Punch_A' }, idle: 'Unarmed_Idle', moves: [
    { kind: 'nova', name: 'Steam Blast', look: 'fire', every: 11, time: 1.7, radius: 5.5, hit: 1.3 },
    { kind: 'charge', name: 'Knock Away', look: 'earth', every: 13, time: 1.0, from: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Rocket', look: 'fire', every: 12, time: 2, hit: 1.4, shot: 'fireball', speed: 11 },
    { kind: 'call', name: 'Open the Vents', look: 'venom', at: [0.7, 0.35], type: 'gnome', n: 4 }] },
  // The Hinterlands' Vile Priestess Hexx: Hex, Shadow Word: Pain, Renew, her guard.
  hexx: { zone: 'hinterlands', name: 'Vile Priestess Hexx', base: 'foresttroll', escort: 'foresttroll', def: { hp: 1100, damage: 24, radius: 0.55, reach: 1.9, windup: 1.1, speed: 3.2, clipAttack: 'Spellcast_Shoot', ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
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
  akumei: { zone: 'blackfathom', name: 'Aku\'mai', base: 'threshadon', escort: 'murloc', def: { hp: 1500, damage: 29, radius: 1.13, reach: 3.2, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Poison Cloud', look: 'venom', every: 10, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 12, time: 2, hit: 1.3, shot: 'waterbolt', speed: 11 },
    { kind: 'enrage', name: 'Frenzied Rage', look: 'blood', below: 0.35, hit: 1.3 },
    { kind: 'call', name: 'Feeding Time', look: 'water', at: [0.7, 0.35], type: 'murloc', n: 3 }] },
  // Uldaman's Archaedas: Ground Tremor (its stun left out), the stone keepers waking round him.
  archaedus: { zone: 'uldaman', name: 'Archaedas', base: 'wargolem', escort: 'trogg', def: { hp: 1550, damage: 32, radius: 1.1, reach: 3.2, windup: 1.4, speed: 2.6, clipAttack: '2H_Melee_Attack_Chop' }, idle: '2H_Melee_Idle', moves: [
    { kind: 'nova', name: 'Ground Tremor', look: 'earth', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'charge', name: 'Hammer Rush', look: 'earth', every: 14, time: 1.0, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Awaken the Keepers', look: 'earth', at: [0.75, 0.5, 0.25], type: 'wargolem', n: 1 }] },
  // Maraudon's Princess Theradras: Boulder, Dust Field, Repulsive Gaze (its fear left out), her stone.
  theradris: { zone: 'maraudon', name: 'Princess Theradras', base: 'rockelemental', escort: 'rockelemental', def: { hp: 1550, damage: 31, radius: 1, reach: 2.8, windup: 1.35, speed: 2.7, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Dust Field', look: 'earth', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'bolt', name: 'Boulder', look: 'earth', every: 11, time: 2, hit: 1.5, shot: 'rock', speed: 11 },
    { kind: 'call', name: 'Mother\'s Children', look: 'earth', at: [0.65, 0.35], type: 'rockelemental', n: 2 }] },
  // Stratholme's Baron Rivendare: Shadow Bolt, Unholy Aura, Cleave, Raise Dead.
  rivendere: { zone: 'stratholmedead', name: 'Baron Rivendare', base: 'cavalier', escort: 'minion', def: { hp: 1600, damage: 33, radius: 0.9, reach: 2.8, windup: 1.15, speed: 3.9 }, moves: [
    { kind: 'charge', name: 'Ride Down', look: 'storm', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Unholy Aura', look: 'venom', every: 12, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 13, time: 2, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'Raise Dead', look: 'venom', at: [0.65, 0.35], type: 'minion', n: 4 }] },
  // Northrend's (Steve, 2026-12-23). The Borean Tundra's Old Crystalbark.
  crystalbark: { zone: 'borean', name: 'Old Crystalbark', base: 'treant', escort: 'treant', def: { hp: 1550, damage: 31, radius: 1.1, reach: 2.9, windup: 1.4, speed: 2.4 }, moves: [
    { kind: 'nova', name: 'Uncontrollable Energy', look: 'storm', every: 10, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'heal', name: 'Crystal Sap', look: 'frost', every: 25, time: 3, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Awaken', look: 'venom', at: [0.65, 0.35], type: 'treant', n: 2 }] },
  // The Howling Fjord's Perobas the Bloodthirster.
  perobas: { zone: 'howlingfjord', name: 'Perobas the Bloodthirster', base: 'worgen', escort: 'worg', def: { hp: 1400, damage: 29, radius: 0.73, reach: 2.2, windup: 0.95, speed: 4.2 }, moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 10, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'heal', name: 'Bloodthirst', look: 'blood', every: 24, time: 2.6, below: 0.55, share: 0.06 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Howl', look: 'blood', at: [0.65, 0.35], type: 'worg', n: 3 }] },
  // Dragonblight's Thel'zan the Duskbringer.
  thelzan: { zone: 'dragonblight', name: "Thel'zan the Duskbringer", base: 'skelmage', escort: 'ghoul', def: { hp: 1450, damage: 30, radius: 0.6, reach: 1.8, windup: 1.1, speed: 3.0, ranged: { shot: 'hex', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 12, time: 1.6, radius: 5.5, hit: 1.1 },
    { kind: 'call', name: 'Rise', look: 'venom', at: [0.7, 0.35], type: 'ghoul', n: 3 }] },
  // The Grizzly Hills' Ursoc.
  ursoc: { zone: 'grizzly', name: 'Ursoc', base: 'bear', escort: 'bear', def: { hp: 1650, damage: 32, radius: 1.25, reach: 3, windup: 1.15, speed: 3.8 }, moves: [
    { kind: 'nova', name: 'Overwhelm', look: 'blood', every: 10, time: 1.3, radius: 4.2, hit: 1.4 },
    { kind: 'charge', name: 'Barrelling Momentum', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Roaring Cacophony', look: 'blood', every: 17, time: 1.8, radius: 7, hit: 1 },
    { kind: 'enrage', name: 'Blood Frenzy', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Roar', look: 'blood', at: [0.6], type: 'bear', n: 2 }] },
  // Zul'Drak's Overlord Drakuru.
  drakuru: { zone: 'zuldrak', name: 'Overlord Drakuru', base: 'mossflayer', escort: 'zombie', def: { hp: 1500, damage: 31, radius: 0.68, reach: 2, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'venom', every: 9, time: 1.8, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Blight Crystal', look: 'venom', every: 12, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'call', name: 'Rise, Drakkari!', look: 'venom', at: [0.7, 0.35], type: 'zombie', n: 3 },
    { kind: 'enrage', name: 'Overlord', look: 'blood', below: 0.25, hit: 1.3 }] },
  // Sholazar's King Krush.
  krush: { zone: 'sholazar', name: 'King Krush', base: 'trex', escort: 'velociraptor', def: { hp: 1650, damage: 34, radius: 1.6, reach: 3.7, windup: 1.4, speed: 3.6 }, moves: [
    { kind: 'charge', name: 'Rushing Charge', look: 'earth', every: 11, time: 1, from: 6, hit: 1.3 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 10, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Ferocity', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Bellow', look: 'blood', at: [0.6], type: 'velociraptor', n: 3 }] },
  // The Storm Peaks' Time-Lost Proto-Drake.
  timelost: { zone: 'stormpeaks', name: 'Time-Lost Proto-Drake', base: 'protodrake', escort: 'protodrake', def: { hp: 1550, damage: 32, radius: 1.2, reach: 3.2, windup: 1.2, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Time Shift', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Time Lapse', look: 'earth', every: 12, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'heal', name: 'Turn Back', look: 'storm', every: 28, time: 3, below: 0.45, share: 0.07 }] },
  // Icecrown's Black Knight, out by the tournament.
  blackknight: { zone: 'icecrown', name: 'The Black Knight', base: 'gravewarden', escort: 'ghoul', def: { hp: 1650, damage: 34, radius: 0.75, reach: 2.6, windup: 1.15, speed: 3.5 }, moves: [
    { kind: 'nova', name: 'Obliterate', look: 'frost', every: 9, time: 1.4, radius: 4.2, hit: 1.4 },
    { kind: 'charge', name: 'Death Grip', look: 'venom', every: 12, time: 0.8, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Death and Decay', look: 'venom', every: 16, time: 1.9, radius: 6.5, hit: 1.1 },
    { kind: 'call', name: 'Army of the Dead', look: 'venom', at: [0.65, 0.35], type: 'ghoul', n: 4 }] },
  // Crystalsong's: Vyragosa of the blue flight, come down from the peaks to the Azure Front.
  vyragosa: { zone: 'crystalsong', name: 'Vyragosa', base: 'drake', escort: 'wyrmkin', def: { hp: 1500, damage: 31, radius: 1.2, reach: 3.2, windup: 1.2, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Frost Breath', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Frost Cleave', look: 'frost', every: 11, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.25 },
    { kind: 'call', name: 'To Me!', look: 'frost', at: [0.65, 0.35], type: 'wyrmkin', n: 2 }] },
  // Wintergrasp's Archavon the Stone Watcher.
  archavon: { zone: 'wintergrasp', name: 'Archavon the Warder', base: 'giant', escort: 'rockelemental', def: { hp: 1850, damage: 36, radius: 1.5, reach: 3.8, windup: 1.55, speed: 2.3, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Stomp', look: 'earth', every: 10, time: 1.8, radius: 6.5, hit: 1.3 },
    { kind: 'bolt', name: 'Rock Shards', look: 'earth', every: 8, time: 1.8, hit: 1.3, shot: 'rock', speed: 12 },
    { kind: 'charge', name: 'Crushing Leap', look: 'earth', every: 14, time: 1, from: 6, hit: 1.2 },
    { kind: 'enrage', name: 'Berserk', look: 'blood', below: 0.25, hit: 1.3 }] },
  // Outland's (Steve, 2026-12-23). Hellfire's Fel Reaver.
  felreaver: { zone: 'hellfire', name: 'Fel Reaver', base: 'wargolem', escort: 'moarg', def: { hp: 1850, damage: 36, radius: 1.5, reach: 3.8, windup: 1.55, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 10, time: 1.8, radius: 6.5, hit: 1.3 },
    { kind: 'bolt', name: 'Belching Smog', look: 'venom', every: 9, time: 1.8, hit: 1.3, shot: 'shadow', speed: 11 },
    { kind: 'charge', name: 'Ground Tremor', look: 'earth', every: 14, time: 1, from: 6, hit: 1.2 },
    { kind: 'call', name: 'Siren', look: 'fire', at: [0.65, 0.35], type: 'ganarg', n: 3 }] },
  // Zangarmarsh's Boglash, the great marsh strider of the Dead Mire.
  boglash: { zone: 'zangarmarsh', name: 'Boglash', base: 'marshstrider', escort: 'sporebat', def: { hp: 1550, damage: 31, radius: 1.2, reach: 3.2, windup: 1.2, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Static Field', look: 'storm', every: 12, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'enrage', name: 'Trample', look: 'blood', below: 0.3, hit: 1.3 }] },
  // Terokkar's Terokk, called back above Skettis.
  terokk: { zone: 'terokkar', name: 'Terokk', base: 'arakkoa', escort: 'arakkoamage', def: { hp: 1600, damage: 33, radius: 0.8, reach: 2.4, windup: 1.05, speed: 4 }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt Volley', look: 'storm', every: 9, time: 1.9, hit: 1.3, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 10, time: 1.2, radius: 4.2, hit: 1.4 },
    { kind: 'charge', name: 'Chosen One', look: 'storm', every: 13, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Divine Shield', look: 'blood', below: 0.25, hit: 1.3 },
    { kind: 'call', name: 'Skettis, to Me!', look: 'storm', at: [0.6], type: 'arakkoamage', n: 3 }] },
  // Nagrand's Durn the Hungerer, the gronn who walks round Oshu'gun.
  durn: { zone: 'nagrand', name: 'Durn the Hungerer', base: 'giant', escort: 'ogre', def: { hp: 1850, damage: 36, radius: 1.5, reach: 3.8, windup: 1.5, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 10, time: 1.8, radius: 6.5, hit: 1.3 },
    { kind: 'charge', name: 'Charge', look: 'earth', every: 12, time: 1, from: 6, hit: 1.3 },
    { kind: 'heal', name: 'Decrepit Hunger', look: 'blood', every: 26, time: 2.8, below: 0.5, share: 0.06 }] },
  // Blade's Edge's Grulloc, Gruul's son.
  grulloc: { zone: 'bladesedge', name: 'Grulloc', base: 'giant', escort: 'ogremage', def: { hp: 1800, damage: 35, radius: 1.5, reach: 3.8, windup: 1.45, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Bone Crunch', look: 'blood', every: 9, time: 1.6, radius: 5, hit: 1.4 },
    { kind: 'bolt', name: 'Hurl Boulder', look: 'earth', every: 9, time: 1.8, hit: 1.3, shot: 'rock', speed: 12 },
    { kind: 'enrage', name: 'Grow', look: 'earth', below: 0.4, hit: 1.3 },
    { kind: 'call', name: 'Feed Me!', look: 'blood', at: [0.65], type: 'ogre', n: 2 }] },
  // Netherstorm's Dimensius the All-Devouring.
  dimensius: { zone: 'netherstorm', name: 'Dimensius the All-Devouring', base: 'voidwalker', escort: 'voidwraith', def: { hp: 1700, damage: 34, radius: 1.4, reach: 3.4, windup: 1.35, speed: 2.9 }, moves: [
    { kind: 'bolt', name: 'Shadow Spiral', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Shadow Vault', look: 'storm', every: 12, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'call', name: 'Feed on Them', look: 'storm', at: [0.75, 0.4], type: 'voidwraith', n: 3 },
    { kind: 'heal', name: 'Devour', look: 'storm', every: 28, time: 3, below: 0.45, share: 0.07 }] },
  // Shadowmoon Valley's Doomwalker, at the Black Temple's gate.
  doomwalker: { zone: 'shadowmoon', name: 'Doomwalker', base: 'wargolem', escort: 'infernal', def: { hp: 1950, damage: 37, radius: 1.6, reach: 4, windup: 1.6, speed: 2.7 }, moves: [
    { kind: 'charge', name: 'Overrun', look: 'earth', every: 11, time: 1, from: 6, hit: 1.4 },
    { kind: 'nova', name: 'Earthquake', look: 'earth', every: 12, time: 2, radius: 7.5, hit: 1.2 },
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 9, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'enrage', name: 'Crush Armor', look: 'fire', below: 0.25, hit: 1.4 }] },
  // Hellfire Ramparts' Vazruden the Herald, on Nazan's back.
  vazruden: { zone: 'ramparts', name: 'Vazruden the Herald', base: 'drake', escort: 'felorc', def: { hp: 1650, damage: 33, radius: 1.3, reach: 3.3, windup: 1.25, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Fireball', look: 'fire', every: 8, time: 1.8, hit: 1.4, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Cone of Fire', look: 'fire', every: 12, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'nova', name: 'Bellowing Roar', look: 'earth', every: 17, time: 1.6, radius: 5, hit: 1 },
    { kind: 'call', name: 'To the Ramparts', look: 'fire', at: [0.65, 0.35], type: 'felorc', n: 3 }] },
  // The Blood Furnace's Keli'dan the Breaker.
  kelidan: { zone: 'bloodfurnace', name: 'Keli\'dan the Breaker', base: 'felorccaster', escort: 'felorccaster', def: { hp: 1450, damage: 29, radius: 0.7, reach: 1.9, windup: 1.1, speed: 3.1, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt Volley', look: 'storm', every: 8, time: 1.9, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Burning Nova', look: 'fire', every: 15, time: 2.4, radius: 7, hit: 1.7 },
    { kind: 'call', name: 'Channelers', look: 'venom', at: [0.7, 0.35], type: 'felorccaster', n: 2 }] },
  // The Shattered Halls' Warchief Kargath Bladefist.
  kargath: { zone: 'shatteredhalls', name: 'Warchief Kargath Bladefist', base: 'felorc', escort: 'felorc', def: { hp: 1700, damage: 34, radius: 0.71, reach: 2.5, windup: 1.05, speed: 3.9, clipAttack: 'Dualwield_Melee_Attack_Slice' }, moves: [
    { kind: 'nova', name: 'Blade Dance', look: 'blood', every: 11, time: 1.4, radius: 5.5, hit: 1.3 },
    { kind: 'charge', name: 'Bladefist', look: 'blood', every: 12, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Bloodlust', look: 'blood', below: 0.3, hit: 1.3 },
    { kind: 'call', name: 'Shattered Hands', look: 'blood', at: [0.65, 0.35], type: 'felorc', n: 3 }] },
  // The Slave Pens' Quagmirran.
  quagmirran: { zone: 'slavepens', name: 'Quagmirran', base: 'fungalgiant', escort: 'bogstrok', def: { hp: 1650, damage: 33, radius: 1.4, reach: 3.4, windup: 1.4, speed: 2.6 }, moves: [
    { kind: 'bolt', name: 'Acid Spray', look: 'venom', every: 8, time: 1.8, hit: 1.3, shot: 'hex', speed: 10 },
    { kind: 'nova', name: 'Uppercut', look: 'earth', every: 11, time: 1.3, radius: 4.4, hit: 1.4 },
    { kind: 'nova', name: 'Poison Volley', look: 'venom', every: 16, time: 1.9, radius: 6.5, hit: 1.1 }] },
  // The Underbog's Black Stalker.
  blackstalker: { zone: 'underbog', name: 'The Black Stalker', base: 'marshstrider', escort: 'fenray', def: { hp: 1500, damage: 30, radius: 1.2, reach: 3.2, windup: 1.15, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Static Charge', look: 'storm', every: 12, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'call', name: 'Spore Striders', look: 'venom', at: [0.65, 0.35], type: 'fenray', n: 3 }] },
  // The Steamvault's Warlord Kalithresh.
  kalithresh: { zone: 'steamvault', name: 'Warlord Kalithresh', base: 'naga', escort: 'naga', def: { hp: 1650, damage: 33, radius: 0.85, reach: 3, windup: 1.15, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Head Crack', look: 'earth', every: 10, time: 1.4, radius: 4.4, hit: 1.4 },
    { kind: 'charge', name: 'Impale', look: 'blood', every: 13, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Warlord\'s Rage', look: 'water', below: 0.35, hit: 1.4 },
    { kind: 'call', name: 'Coilfang Guard', look: 'water', at: [0.65, 0.35], type: 'naga', n: 3 }] },
  // The Mana-Tombs' Nexus-Prince Shaffar.
  shaffar: { zone: 'manatombs', name: 'Nexus-Prince Shaffar', base: 'etherealcaster', escort: 'ethereal', def: { hp: 1450, damage: 29, radius: 0.7, reach: 1.8, windup: 1.1, speed: 3.4, ranged: { shot: 'waterbolt', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 12, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'call', name: 'Ethereal Beacon', look: 'storm', at: [0.75, 0.5, 0.25], type: 'etherealcaster', n: 2 }] },
  // The Auchenai Crypts' Exarch Maladaar.
  maladaar: { zone: 'auchenai', name: 'Exarch Maladaar', base: 'auchenaipriest', escort: 'auchenai', def: { hp: 1550, damage: 30, radius: 0.8, reach: 1.9, windup: 1.15, speed: 3, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Ribbon of Souls', look: 'storm', every: 8, time: 1.9, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Soul Scream', look: 'frost', every: 13, time: 1.8, radius: 6.5, hit: 1.2 },
    { kind: 'heal', name: 'Stolen Soul', look: 'frost', every: 26, time: 2.8, below: 0.5, share: 0.06 },
    { kind: 'call', name: 'Avatar of the Martyred', look: 'frost', at: [0.4], type: 'auchenai', n: 3 }] },
  // The Sethekk Halls' Talon King Ikiss.
  ikiss: { zone: 'sethekk', name: 'Talon King Ikiss', base: 'arakkoamage', escort: 'arakkoa', def: { hp: 1450, damage: 29, radius: 0.85, reach: 2.2, windup: 1.1, speed: 3.5, ranged: { shot: 'lightning', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 13, time: 2.4, radius: 7, hit: 1.7 },
    { kind: 'bolt', name: 'Arcane Volley', look: 'storm', every: 8, time: 1.8, hit: 1.3, shot: 'lightning', speed: 12 },
    { kind: 'call', name: 'Sethekk Guard', look: 'storm', at: [0.65, 0.35], type: 'arakkoa', n: 3 }] },
  // The Shadow Labyrinth's Murmur.
  murmur: { zone: 'shadowlab', name: 'Murmur', base: 'airelemental', escort: 'voidwraith', def: { hp: 1900, damage: 36, radius: 1.7, reach: 4, windup: 1.5, speed: 2.2 }, moves: [
    { kind: 'nova', name: 'Sonic Boom', look: 'storm', every: 14, time: 2.6, radius: 7.5, hit: 1.8 },
    { kind: 'bolt', name: 'Murmur\'s Touch', look: 'storm', every: 8, time: 1.8, hit: 1.3, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Resonance', look: 'storm', every: 10, time: 1.4, radius: 5, hit: 1.1 }] },
  // Old Hillsbrad's Epoch Hunter.
  epochhunter: { zone: 'oldhillsbrad', name: 'Epoch Hunter', base: 'drake', escort: 'infinite', def: { hp: 1550, damage: 31, radius: 1.2, reach: 3.2, windup: 1.2, speed: 3.8 }, moves: [
    { kind: 'bolt', name: 'Sand Breath', look: 'earth', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 12, time: 1.5, radius: 5.5, hit: 1.2 },
    { kind: 'call', name: 'Infinity Defilers', look: 'storm', at: [0.7, 0.35], type: 'infinite', n: 3 }] },
  // The Black Morass's Aeonus.
  aeonus: { zone: 'blackmorass', name: 'Aeonus', base: 'wyrm', escort: 'infinite', def: { hp: 1750, damage: 34, radius: 1.4, reach: 3.6, windup: 1.4, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Sand Breath', look: 'earth', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 10, time: 1.3, radius: 5, hit: 1.3 },
    { kind: 'nova', name: 'Time Stop', look: 'storm', every: 16, time: 2.2, radius: 7, hit: 1.2 },
    { kind: 'call', name: 'Rift Keepers', look: 'storm', at: [0.65, 0.35], type: 'infinitecaster', n: 2 }] },
  // The Mechanar's Pathaleon the Calculator.
  pathaleon: { zone: 'mechanar', name: 'Pathaleon the Calculator', base: 'bloodelfcaster', escort: 'bloodelf', def: { hp: 1450, damage: 29, radius: 0.65, reach: 1.8, windup: 1.05, speed: 3.5, ranged: { shot: 'fireball', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Arcane Torrent', look: 'storm', every: 11, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'heal', name: 'Mana Tap', look: 'storm', every: 26, time: 2.6, below: 0.5, share: 0.06 },
    { kind: 'bolt', name: 'Arcane Bolt', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'call', name: 'Nether Wraiths', look: 'storm', at: [0.7, 0.35], type: 'voidwraith', n: 3 }] },
  // The Botanica's Warp Splinter.
  warpsplinter: { zone: 'botanica', name: 'Warp Splinter', base: 'treant', escort: 'frayer', def: { hp: 1700, damage: 34, radius: 1.4, reach: 3.6, windup: 1.45, speed: 2.5 }, moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'nova', name: 'Arcane Volley', look: 'storm', every: 14, time: 1.9, radius: 7, hit: 1.1 },
    { kind: 'call', name: 'Saplings', look: 'venom', at: [0.7, 0.4], type: 'frayer', n: 3 },
    { kind: 'heal', name: 'Drink the Saplings', look: 'venom', every: 28, time: 3, below: 0.45, share: 0.06 }] },
  // The Arcatraz's Harbinger Skyriss.
  skyriss: { zone: 'arcatraz', name: 'Harbinger Skyriss', base: 'eredar', escort: 'proteanhorror', def: { hp: 1650, damage: 32, radius: 1, reach: 2.8, windup: 1.2, speed: 3.1 }, moves: [
    { kind: 'bolt', name: 'Mind Rend', look: 'storm', every: 8, time: 1.9, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Fear', look: 'storm', every: 13, time: 1.7, radius: 6, hit: 1.1 },
    { kind: 'call', name: 'Illusions', look: 'storm', at: [0.66, 0.33], type: 'proteanhorror', n: 3 }] },
  // The Magisters' Terrace's Kael'thas Sunstrider.
  kaelthas: { zone: 'magisters', name: 'Kael\'thas Sunstrider', base: 'bloodelfcaster', escort: 'bloodelfcaster', def: { hp: 1700, damage: 33, radius: 0.8, reach: 2, windup: 1.05, speed: 3.5, ranged: { shot: 'fireball', speed: 11, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Pyroblast', look: 'fire', every: 10, time: 2.4, hit: 1.8, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Flame Strike', look: 'fire', every: 12, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'nova', name: 'Gravity Lapse', look: 'storm', every: 19, time: 2, radius: 7, hit: 1.1 },
    { kind: 'call', name: 'Sunblade Guard', look: 'fire', at: [0.65, 0.35], type: 'bloodelf', n: 3 }] },
  // Utgarde Keep's Ingvar the Plunderer.
  ingvar: { zone: 'utgardekeep', name: 'Ingvar the Plunderer', base: 'vrykul', escort: 'vrykul', def: { hp: 1700, damage: 34, radius: 0.9, reach: 3, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Smash', look: 'earth', every: 10, time: 1.8, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Staggering Roar', look: 'blood', every: 16, time: 1.6, radius: 6, hit: 1 },
    { kind: 'heal', name: 'Annhylde\'s Call', look: 'frost', every: 60, time: 3, below: 0.35, share: 0.15 },
    { kind: 'call', name: 'Dragonflayers', look: 'blood', at: [0.6], type: 'vrykul', n: 3 }] },
  // Utgarde Pinnacle's King Ymiron.
  ymiron: { zone: 'utgardepinnacle', name: 'King Ymiron', base: 'ymirjar', escort: 'ymirjar', def: { hp: 1850, damage: 35, radius: 0.9, reach: 2.8, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Dark Slash', look: 'blood', every: 10, time: 1.4, radius: 4.6, hit: 1.5 },
    { kind: 'nova', name: 'Bane', look: 'storm', every: 15, time: 2, radius: 6.5, hit: 1.2 },
    { kind: 'bolt', name: 'Spirit Strike', look: 'frost', every: 9, time: 1.8, hit: 1.3, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'The King\'s Dead', look: 'frost', at: [0.7, 0.35], type: 'ymirjar', n: 2 }] },
  // The Nexus's Keristrasza.
  keristrasza: { zone: 'nexus', name: 'Keristrasza', base: 'wyrm', escort: 'whelp', def: { hp: 1650, damage: 33, radius: 1.4, reach: 3.6, windup: 1.4, speed: 2.9 }, moves: [
    { kind: 'bolt', name: 'Crystalfire Breath', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Intense Cold', look: 'frost', every: 13, time: 2, radius: 7, hit: 1.1 },
    { kind: 'nova', name: 'Crystallize', look: 'frost', every: 19, time: 2.2, radius: 6, hit: 1.3 },
    { kind: 'call', name: 'Azure Whelps', look: 'frost', at: [0.6], type: 'whelp', n: 3 }] },
  // The Oculus's Ley-Guardian Eregos.
  eregos: { zone: 'oculus', name: 'Ley-Guardian Eregos', base: 'wyrm', escort: 'centrifuge', def: { hp: 1700, damage: 33, radius: 1.4, reach: 3.6, windup: 1.4, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Arcane Volley', look: 'storm', every: 7, time: 1.6, hit: 1.2, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Planar Shift', look: 'storm', every: 17, time: 2.4, radius: 7, hit: 1.5 },
    { kind: 'enrage', name: 'Enraged Assault', look: 'storm', below: 0.4, hit: 1.3 },
    { kind: 'call', name: 'Ley-Whelps', look: 'storm', at: [0.7, 0.35], type: 'whelp', n: 3 }] },
  // Azjol-Nerub's Anub'arak.
  anubarak: { zone: 'azjolnerub', name: 'Anub\'arak', base: 'crusher', escort: 'nerubian', def: { hp: 1800, damage: 35, radius: 1.6, reach: 3.8, windup: 1.35, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Pound', look: 'earth', every: 10, time: 2.2, radius: 5.5, hit: 1.7 },
    { kind: 'bolt', name: 'Impaling Spines', look: 'earth', every: 9, time: 1.7, hit: 1.3, shot: 'rock', speed: 12 },
    { kind: 'nova', name: 'Leeching Swarm', look: 'venom', every: 16, time: 2, radius: 6.5, hit: 1.1 },
    { kind: 'call', name: 'Carrion Beetles', look: 'venom', at: [0.75, 0.5, 0.25], type: 'scarab', n: 4 }] },
  // Ahn'kahet's Herald Volazj.
  volazj: { zone: 'ahnkahet', name: 'Herald Volazj', base: 'faceless', escort: 'duskzealot', def: { hp: 1650, damage: 31, radius: 1.2, reach: 3, windup: 1.3, speed: 2.8, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Mind Flay', look: 'storm', every: 8, time: 1.8, hit: 1.3, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Shadow Bolt Volley', look: 'storm', every: 12, time: 1.8, radius: 6.5, hit: 1.2 },
    { kind: 'nova', name: 'Shiver', look: 'frost', every: 17, time: 1.6, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Insanity', look: 'storm', at: [0.66, 0.33], type: 'faceless', n: 1 }] },
  // Drak'Tharon Keep's The Prophet Tharon'ja.
  tharonja: { zone: 'draktharon', name: 'The Prophet Tharon\'ja', base: 'windserpent', escort: 'mossflayer', def: { hp: 1600, damage: 32, radius: 1, reach: 3, windup: 1.15, speed: 3.5 }, moves: [
    { kind: 'bolt', name: 'Lightning Breath', look: 'storm', every: 8, time: 1.7, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Curse of Life', look: 'blood', every: 13, time: 2, radius: 6.5, hit: 1.2 },
    { kind: 'nova', name: 'Poison Cloud', look: 'venom', every: 17, time: 1.8, radius: 5.5, hit: 1.1 },
    { kind: 'call', name: 'The Risen', look: 'venom', at: [0.6, 0.3], type: 'mossflayer', n: 3 }] },
  // The Violet Hold's Cyanigosa.
  cyanigosa: { zone: 'violethold', name: 'Cyanigosa', base: 'wyrm', escort: 'wyrmkin', def: { hp: 1700, damage: 33, radius: 1.4, reach: 3.6, windup: 1.35, speed: 3.1 }, moves: [
    { kind: 'bolt', name: 'Blizzard Breath', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Arcane Vacuum', look: 'storm', every: 16, time: 2.2, radius: 7, hit: 1.2 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 11, time: 1.3, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Portal Guardians', look: 'storm', at: [0.7, 0.35], type: 'wyrmkin', n: 3 }] },
  // Gundrak's Gal'darah.
  galdarah: { zone: 'gundrak', name: 'Gal\'darah', base: 'drakkari', escort: 'drakkari', def: { hp: 1650, damage: 33, radius: 0.68, reach: 2.6, windup: 1.05, speed: 3.8 }, moves: [
    { kind: 'charge', name: 'Stampede', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.4 },
    { kind: 'nova', name: 'Whirling Slash', look: 'blood', every: 11, time: 1.5, radius: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Rhino\'s Blood', look: 'blood', below: 0.45, hit: 1.35 },
    { kind: 'call', name: 'Rhino Spirit', look: 'earth', at: [0.6], type: 'rhino', n: 1 }] },
  // The Halls of Stone's Sjonnir the Ironshaper.
  sjonnir: { zone: 'hallsofstone', name: 'Sjonnir The Ironshaper', base: 'irondwarf', escort: 'irondwarf', def: { hp: 1650, damage: 32, radius: 0.51, reach: 1.9, windup: 1.1, speed: 3.1 }, moves: [
    { kind: 'nova', name: 'Lightning Ring', look: 'storm', every: 13, time: 2, radius: 6.5, hit: 1.4 },
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 8, time: 1.7, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'call', name: 'Forged Iron', look: 'earth', at: [0.75, 0.5, 0.25], type: 'irondwarf', n: 3 }] },
  // The Halls of Lightning's Loken.
  loken: { zone: 'hallsoflightning', name: 'Loken', base: 'ironvrykul', escort: 'ironvrykul', def: { hp: 1850, damage: 35, radius: 1.2, reach: 3.4, windup: 1.35, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Lightning Nova', look: 'storm', every: 14, time: 2.8, radius: 7.5, hit: 1.9 },
    { kind: 'bolt', name: 'Arc Lightning', look: 'storm', every: 7, time: 1.6, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Pulsing Shockwave', look: 'storm', every: 10, time: 1.4, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'The Iron Guard', look: 'storm', at: [0.5], type: 'ironvrykul', n: 2 }] },
  // The Culling of Stratholme's Mal'Ganis.
  malganis: { zone: 'culling', name: 'Mal\'Ganis', base: 'dreadlord', escort: 'zombie', def: { hp: 1700, damage: 33, radius: 1.2, reach: 3.6, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'bolt', name: 'Mind Blast', look: 'storm', every: 8, time: 1.7, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Carrion Swarm', look: 'venom', every: 12, time: 1.9, radius: 6.5, hit: 1.3 },
    { kind: 'nova', name: 'Sleep', look: 'storm', every: 18, time: 1.8, radius: 5, hit: 0.9 },
    { kind: 'heal', name: 'Vampiric Touch', look: 'blood', every: 28, time: 2.6, below: 0.5, share: 0.06 }] },
  // The Trial of the Champion's The Black Knight.
  trialknight: { zone: 'trialchampion', name: 'The Black Knight', base: 'deathknight', escort: 'argent', def: { hp: 1600, damage: 32, radius: 0.6, reach: 2.3, windup: 1.05, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Icy Touch', look: 'frost', every: 10, time: 1.5, radius: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Death\'s Respite', look: 'storm', every: 9, time: 1.7, hit: 1.3, shot: 'shadow', speed: 12 },
    { kind: 'heal', name: 'No Flesh Left', look: 'blood', every: 60, time: 2.6, below: 0.4, share: 0.12 },
    { kind: 'call', name: 'Champions Risen', look: 'venom', at: [0.66, 0.33], type: 'ghoul', n: 3 }] },
  // The Forge of Souls's Devourer of Souls.
  devourer: { zone: 'forgeofsouls', name: 'Devourer of Souls', base: 'voidwraith', escort: 'soulreaper', def: { hp: 1650, damage: 32, radius: 1.3, reach: 3.2, windup: 1.25, speed: 2.8, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Phantom Blast', look: 'storm', every: 8, time: 1.8, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Wailing Souls', look: 'frost', every: 16, time: 2.8, radius: 7.5, hit: 1.8 },
    { kind: 'nova', name: 'Well of Souls', look: 'storm', every: 11, time: 1.8, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Unleashed Souls', look: 'frost', at: [0.7, 0.35], type: 'apparition', n: 3 }] },
  // The Pit of Saron's Scourgelord Tyrannus.
  tyrannus: { zone: 'pitofsaron', name: 'Scourgelord Tyrannus', base: 'deathknight', escort: 'brute', def: { hp: 1700, damage: 34, radius: 1.1, reach: 3.6, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Forceful Smash', look: 'earth', every: 10, time: 1.4, radius: 4.8, hit: 1.5 },
    { kind: 'bolt', name: 'Icy Blast', look: 'frost', every: 8, time: 1.8, hit: 1.3, shot: 'waterbolt', speed: 11 },
    { kind: 'enrage', name: 'Unholy Power', look: 'venom', below: 0.4, hit: 1.4 },
    { kind: 'call', name: 'Fallen Warriors', look: 'frost', at: [0.66, 0.33], type: 'minion', n: 4 }] },
  // The Halls of Reflection's Marwyn.
  marwyn: { zone: 'hallsofreflection', name: 'Marwyn', base: 'deathknight', escort: 'geist', def: { hp: 1600, damage: 32, radius: 0.59, reach: 2.3, windup: 1.05, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Obliterate', look: 'frost', every: 9, time: 1.3, radius: 4.4, hit: 1.5 },
    { kind: 'nova', name: 'Well of Corruption', look: 'venom', every: 13, time: 2, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Shared Suffering', look: 'blood', every: 10, time: 1.8, hit: 1.3, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'Those Who Failed', look: 'frost', at: [0.75, 0.5, 0.25], type: 'geist', n: 3 }] },
  // The Molten Core's Lucifron.
  lucifronn: { zone: 'moltencore', room: true, name: 'Lucifron', base: 'flamewaker', escort: 'flamepriest', def: { hp: 1750, damage: 33, radius: 1, reach: 2.9, windup: 1.15, speed: 3 }, moves: [
    { kind: 'nova', name: 'Impending Doom', look: 'storm', every: 12, time: 2.2, radius: 6, hit: 1.4 },
    { kind: 'bolt', name: 'Shadow Shock', look: 'storm', every: 8, time: 1.6, hit: 1.3, shot: 'shadow', speed: 12 },
    { kind: 'call', name: 'Flamewaker Protectors', look: 'fire', at: [0.7], type: 'flamewaker', n: 2 }] },
  // The Molten Core's Magmadar.
  magmadarr: { zone: 'moltencore', room: true, name: 'Magmadar', base: 'corehound', escort: 'corehound', def: { hp: 2000, damage: 35, radius: 1.5, reach: 3.3, windup: 1.15, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Lava Breath', look: 'fire', every: 8, time: 1.7, hit: 1.4, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Panic', look: 'blood', every: 15, time: 1.7, radius: 6.5, hit: 1 },
    { kind: 'enrage', name: 'Frenzy', look: 'fire', below: 0.5, hit: 1.3 }] },
  // The Molten Core's Gehennas.
  gehennash: { zone: 'moltencore', room: true, name: 'Gehennas', base: 'flamewaker', escort: 'flamewaker', def: { hp: 1750, damage: 33, radius: 1, reach: 2.9, windup: 1.15, speed: 3 }, moves: [
    { kind: 'nova', name: 'Rain of Fire', look: 'fire', every: 11, time: 2, radius: 6, hit: 1.4 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 8, time: 1.6, hit: 1.3, shot: 'shadow', speed: 12 },
    { kind: 'call', name: 'Flamewakers', look: 'fire', at: [0.6], type: 'flamewaker', n: 2 }] },
  // The Molten Core's Garr.
  gharr: { zone: 'moltencore', room: true, name: 'Garr', base: 'slaglord', escort: 'slaglord', def: { hp: 2000, damage: 34, radius: 1.3, reach: 3.1, windup: 1.3, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'Antimagic Pulse', look: 'earth', every: 13, time: 2, radius: 6.5, hit: 1.2 },
    { kind: 'nova', name: 'Stone Slam', look: 'earth', every: 9, time: 1.5, radius: 4.8, hit: 1.5 },
    { kind: 'call', name: 'The Firesworn', look: 'fire', at: [0.8, 0.5, 0.25], type: 'slaglord', n: 2 }] },
  // The Molten Core's Baron Geddon.
  geddonn: { zone: 'moltencore', room: true, name: 'Baron Geddon', base: 'golemling', escort: 'golemling', def: { hp: 1850, damage: 34, radius: 1.1, reach: 2.9, windup: 1.15, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Inferno', look: 'fire', every: 13, time: 2.6, radius: 7.5, hit: 1.7 },
    { kind: 'bolt', name: 'Living Bomb', look: 'fire', every: 9, time: 1.8, hit: 1.4, shot: 'fireball', speed: 10 },
    { kind: 'enrage', name: 'Armageddon', look: 'fire', below: 0.2, hit: 1.5 }] },
  // The Molten Core's Shazzrah.
  shazrah: { zone: 'moltencore', room: true, name: 'Shazzrah', base: 'flamewaker', escort: 'flamepriest', def: { hp: 1700, damage: 32, radius: 1, reach: 2.9, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 8, time: 1.3, radius: 5.5, hit: 1.2 },
    { kind: 'charge', name: 'Gate', look: 'storm', every: 13, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Counterspell', look: 'storm', every: 10, time: 1.5, hit: 1.2, shot: 'lightning', speed: 13 }] },
  // The Molten Core's Sulfuron Harbinger.
  sulfuronn: { zone: 'moltencore', room: true, name: 'Sulfuron Harbinger', base: 'flamewaker', escort: 'flamepriest', def: { hp: 1800, damage: 33, radius: 1, reach: 3, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Flame Spear', look: 'fire', every: 8, time: 1.6, hit: 1.4, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Demoralizing Shout', look: 'blood', every: 14, time: 1.6, radius: 6.5, hit: 1 },
    { kind: 'heal', name: 'Dark Mending', look: 'fire', every: 60, time: 3, below: 0.4, share: 0.12 },
    { kind: 'call', name: 'Flamewaker Priests', look: 'fire', at: [0.75, 0.4], type: 'flamepriest', n: 2 }] },
  // The Molten Core's Golemagg the Incinerator.
  golemmag: { zone: 'moltencore', room: true, name: 'Golemagg the Incinerator', base: 'moltengiant', escort: 'corehound', def: { hp: 2100, damage: 36, radius: 1.5, reach: 3.5, windup: 1.35, speed: 2.5 }, moves: [
    { kind: 'bolt', name: 'Pyroblast', look: 'fire', every: 8, time: 2, hit: 1.6, shot: 'fireball', speed: 9 },
    { kind: 'nova', name: 'Earthquake', look: 'earth', every: 12, time: 2, radius: 6.5, hit: 1.4 },
    { kind: 'call', name: 'Core Ragers', look: 'fire', at: [0.6], type: 'corehound', n: 2 }] },
  // The Molten Core's Majordomo Executus.
  executis: { zone: 'moltencore', room: true, name: 'Majordomo Executus', base: 'flamewaker', escort: 'flamewaker', def: { hp: 1950, damage: 34, radius: 1.05, reach: 3.1, windup: 1.1, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Aegis of the Firelord', look: 'fire', every: 12, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'bolt', name: 'Blast Wave', look: 'fire', every: 9, time: 1.6, hit: 1.4, shot: 'fireball', speed: 12 },
    { kind: 'call', name: 'Flamewaker Elites', look: 'fire', at: [0.75, 0.5, 0.25], type: 'flamewaker', n: 2 }] },
  // The Molten Core's Ragnaros.
  ragnarros: { zone: 'moltencore', name: 'Ragnaros', base: 'flamewaker', escort: 'golemling', def: { hp: 2800, damage: 40, radius: 1.8, reach: 4.4, windup: 1.4, speed: 1.6 }, moves: [
    { kind: 'nova', name: 'Wrath of Ragnaros', look: 'fire', every: 11, time: 2.2, radius: 6, hit: 1.7 },
    { kind: 'nova', name: 'Magma Blast', look: 'fire', every: 17, time: 2.8, radius: 8, hit: 1.6 },
    { kind: 'bolt', name: 'Elemental Fire', look: 'fire', every: 8, time: 1.7, hit: 1.4, shot: 'fireball', speed: 13 },
    { kind: 'call', name: 'Sons of Flame', look: 'fire', at: [0.66, 0.33], type: 'golemling', n: 4 }] },
  // Blackwing Lair's Razorgore the Untamed.
  razorgorr: { zone: 'blackwinglair', room: true, name: 'Razorgore the Untamed', base: 'talonwing', escort: 'orc', def: { hp: 1900, damage: 34, radius: 1.3, reach: 3.1, windup: 1.15, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'bolt', name: 'Fireball Volley', look: 'fire', every: 8, time: 1.7, hit: 1.3, shot: 'fireball', speed: 12 },
    { kind: 'call', name: 'The Hatchery Guard', look: 'blood', at: [0.7, 0.35], type: 'orc', n: 3 }] },
  // Blackwing Lair's Vaelastrasz the Corrupt.
  vaelastrass: { zone: 'blackwinglair', room: true, name: 'Vaelastrasz the Corrupt', base: 'wyrm', escort: 'dragonspawn', def: { hp: 2100, damage: 35, radius: 1.6, reach: 3.9, windup: 1.35, speed: 2.7 }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 8, time: 1.8, hit: 1.5, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Burning Adrenaline', look: 'fire', every: 14, time: 2.6, radius: 7.5, hit: 1.7 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 11, time: 1.3, radius: 5.5, hit: 1.2 }] },
  // Blackwing Lair's Broodlord Lashlayer.
  lashlayar: { zone: 'blackwinglair', room: true, name: 'Broodlord Lashlayer', base: 'talonguard', escort: 'talonguard', def: { hp: 1950, damage: 36, radius: 1.05, reach: 3.1, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Blast Wave', look: 'fire', every: 11, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'nova', name: 'Mortal Strike', look: 'blood', every: 9, time: 1.3, radius: 4.4, hit: 1.6 },
    { kind: 'nova', name: 'Knock Away', look: 'earth', every: 15, time: 1.4, radius: 5, hit: 1.1 }] },
  // Blackwing Lair's Firemaw.
  firemawe: { zone: 'blackwinglair', room: true, name: 'Firemaw', base: 'blackdrake', escort: 'blackwhelp', def: { hp: 1800, damage: 33, radius: 1.3, reach: 3.3, windup: 1.25, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Shadow Flame', look: 'storm', every: 9, time: 1.8, hit: 1.5, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Flame Buffet', look: 'fire', every: 7, time: 1.3, radius: 5, hit: 1.1 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 13, time: 1.6, radius: 6, hit: 1.2 }] },
  // Blackwing Lair's Ebonroc.
  ebonrocc: { zone: 'blackwinglair', room: true, name: 'Ebonroc', base: 'blackdrake', escort: 'blackwhelp', def: { hp: 1800, damage: 33, radius: 1.3, reach: 3.3, windup: 1.25, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Shadow Flame', look: 'storm', every: 9, time: 1.8, hit: 1.5, shot: 'shadow', speed: 12 },
    { kind: 'heal', name: 'Shadow of Ebonroc', look: 'blood', every: 26, time: 2.4, below: 0.6, share: 0.06 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 13, time: 1.6, radius: 6, hit: 1.2 }] },
  // Blackwing Lair's Flamegor.
  flamegorr: { zone: 'blackwinglair', room: true, name: 'Flamegor', base: 'blackdrake', escort: 'blackwhelp', def: { hp: 1850, damage: 34, radius: 1.3, reach: 3.3, windup: 1.2, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Shadow Flame', look: 'storm', every: 9, time: 1.8, hit: 1.5, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Fire Nova', look: 'fire', every: 10, time: 1.7, radius: 6.5, hit: 1.3 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.5, hit: 1.4 }] },
  // Blackwing Lair's Chromaggus.
  chromaggos: { zone: 'blackwinglair', room: true, name: 'Chromaggus', base: 'corehound', escort: 'whelp', def: { hp: 2200, damage: 36, radius: 1.5, reach: 3.4, windup: 1.15, speed: 3.5 }, moves: [
    { kind: 'bolt', name: 'Incinerate', look: 'fire', every: 8, time: 1.7, hit: 1.4, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Frost Burn', look: 'frost', every: 12, time: 2, radius: 6.5, hit: 1.3 },
    { kind: 'nova', name: 'Corrosive Acid', look: 'venom', every: 16, time: 1.8, radius: 6, hit: 1.2 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.35, hit: 1.35 }] },
  // Blackwing Lair's Nefarian.
  nefarion: { zone: 'blackwinglair', name: 'Nefarian', base: 'wyrm', escort: 'minion', def: { hp: 2800, damage: 40, radius: 1.7, reach: 4.2, windup: 1.35, speed: 2.9 }, moves: [
    { kind: 'bolt', name: 'Shadow Flame', look: 'storm', every: 8, time: 1.8, hit: 1.6, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Bellowing Roar', look: 'blood', every: 15, time: 1.8, radius: 7.5, hit: 1.2 },
    { kind: 'nova', name: 'Veil of Shadow', look: 'storm', every: 11, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'call', name: 'The Bone Constructs', look: 'storm', at: [0.66, 0.33, 0.2], type: 'minion', n: 4 }] },
  // Onyxia's Lair's Onyxia.
  onyxea: { zone: 'onyxiaslair', name: 'Onyxia', base: 'wyrm', escort: 'blackwhelp', def: { hp: 2700, damage: 39, radius: 1.7, reach: 4.2, windup: 1.35, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Deep Breath', look: 'fire', every: 14, time: 2.6, hit: 1.9, shot: 'fireball', speed: 15 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 10, time: 1.5, radius: 6, hit: 1.2 },
    { kind: 'nova', name: 'Bellowing Roar', look: 'blood', every: 17, time: 1.8, radius: 7.5, hit: 1.2 },
    { kind: 'call', name: 'Onyxian Whelps', look: 'fire', at: [0.65, 0.4], type: 'blackwhelp', n: 6 }] },
  // Zul'Gurub's High Priest Venoxis.
  venoxis: { zone: 'zulgurub', room: true, name: 'High Priest Venoxis', base: 'drakkarioracle', escort: 'serpent', def: { hp: 1800, damage: 33, radius: 0.67, reach: 2, windup: 1.1, speed: 3.2, ranged: { shot: 'waterbolt', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Holy Nova', look: 'venom', every: 11, time: 1.6, radius: 5.5, hit: 1.2 },
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 8, time: 1.6, hit: 1.3, shot: 'waterbolt', speed: 12 },
    { kind: 'enrage', name: 'Serpent Form', look: 'venom', below: 0.5, hit: 1.35 },
    { kind: 'call', name: 'The Razzashi', look: 'venom', at: [0.7], type: 'serpent', n: 3 }] },
  // Zul'Gurub's High Priestess Jeklik.
  jeklikk: { zone: 'zulgurub', room: true, name: 'High Priestess Jeklik', base: 'terrorfiend', escort: 'bat', def: { hp: 1750, damage: 33, radius: 1, reach: 2.8, windup: 1.05, speed: 3.7 }, moves: [
    { kind: 'nova', name: 'Sonic Burst', look: 'storm', every: 10, time: 1.5, radius: 6, hit: 1.2 },
    { kind: 'charge', name: 'Swoop', look: 'blood', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'heal', name: 'Great Heal', look: 'blood', every: 60, time: 3, below: 0.4, share: 0.12 },
    { kind: 'call', name: 'Bloodseeker Bats', look: 'blood', at: [0.75, 0.5, 0.25], type: 'bat', n: 4 }] },
  // Zul'Gurub's High Priestess Mar'li.
  marlii: { zone: 'zulgurub', room: true, name: 'High Priestess Mar\'li', base: 'drakkarioracle', escort: 'spiderlurker', def: { hp: 1750, damage: 33, radius: 0.69, reach: 2.1, windup: 1.1, speed: 3.2, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Poison Volley', look: 'venom', every: 8, time: 1.6, hit: 1.3, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Enveloping Webs', look: 'frost', every: 13, time: 1.8, radius: 6, hit: 1.1 },
    { kind: 'call', name: 'Spawn of Mar\'li', look: 'venom', at: [0.8, 0.55, 0.3], type: 'spiderlurker', n: 3 }] },
  // Zul'Gurub's High Priest Thekal.
  thekall: { zone: 'zulgurub', room: true, name: 'High Priest Thekal', base: 'drakkarioracle', escort: 'tiger', def: { hp: 1900, damage: 35, radius: 0.65, reach: 2, windup: 1.05, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Mortal Cleave', look: 'blood', every: 9, time: 1.3, radius: 4.6, hit: 1.5 },
    { kind: 'charge', name: 'Tiger\'s Pounce', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.4 },
    { kind: 'enrage', name: 'Tiger Form', look: 'blood', below: 0.45, hit: 1.4 },
    { kind: 'call', name: 'Zulian Tigers', look: 'earth', at: [0.6, 0.3], type: 'tiger', n: 2 }] },
  // Zul'Gurub's High Priestess Arlokk.
  arlokk: { zone: 'zulgurub', room: true, name: 'High Priestess Arlokk', base: 'gurubashi', escort: 'panther', def: { hp: 1850, damage: 35, radius: 0.63, reach: 2.4, windup: 0.95, speed: 4 }, moves: [
    { kind: 'nova', name: 'Whirlwind', look: 'blood', every: 10, time: 1.4, radius: 5, hit: 1.4 },
    { kind: 'charge', name: 'Ravage', look: 'blood', every: 11, time: 0.8, from: 4, hit: 1.4 },
    { kind: 'call', name: 'Zulian Prowlers', look: 'storm', at: [0.8, 0.6, 0.4, 0.2], type: 'panther', n: 2 }] },
  // Zul'Gurub's Bloodlord Mandokir.
  mandokirr: { zone: 'zulgurub', room: true, name: 'Bloodlord Mandokir', base: 'raptor', escort: 'raptor', def: { hp: 2000, damage: 36, radius: 1.3, reach: 3.2, windup: 1.1, speed: 3.8 }, moves: [
    { kind: 'charge', name: 'Charge', look: 'earth', every: 11, time: 0.9, from: 5, hit: 1.4 },
    { kind: 'nova', name: 'Threatening Gaze', look: 'blood', every: 15, time: 2.2, radius: 6.5, hit: 1.6 },
    { kind: 'nova', name: 'Overpower', look: 'blood', every: 9, time: 1.3, radius: 4.6, hit: 1.4 },
    { kind: 'call', name: 'Ohgan\'s Pack', look: 'blood', at: [0.6], type: 'raptor', n: 3 }] },
  // Zul'Gurub's Gri'lek, of the Edge of Madness.
  grilek: { zone: 'zulgurub', room: true, name: 'Gri\'lek', base: 'gurubashberserker', escort: 'gurubashberserker', def: { hp: 1850, damage: 36, radius: 1.1, reach: 3, windup: 1.25, speed: 2.9 }, moves: [
    { kind: 'enrage', name: 'Avatar', look: 'earth', below: 0.6, hit: 1.5 },
    { kind: 'nova', name: 'Ground Tremor', look: 'earth', every: 11, time: 2, radius: 6, hit: 1.4 },
    { kind: 'nova', name: 'Entangling Roots', look: 'venom', every: 15, time: 1.6, radius: 5, hit: 1 }] },
  // Zul'Gurub's Hazza'rah, of the Edge of Madness.
  hazzarah: { zone: 'zulgurub', room: true, name: 'Hazza\'rah', base: 'drakkarioracle', escort: 'apparition', def: { hp: 1700, damage: 33, radius: 0.69, reach: 2.1, windup: 1.1, speed: 3.1, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'nova', name: 'Chain Burn', look: 'storm', every: 10, time: 1.7, radius: 6, hit: 1.3 },
    { kind: 'nova', name: 'Sleep', look: 'storm', every: 16, time: 1.6, radius: 5, hit: 0.9 },
    { kind: 'call', name: 'Nightmare Illusions', look: 'storm', at: [0.75, 0.45, 0.2], type: 'apparition', n: 3 }] },
  // Zul'Gurub's Renataki, of the Edge of Madness.
  renatakki: { zone: 'zulgurub', room: true, name: 'Renataki', base: 'gurubashi', escort: 'gurubashi', def: { hp: 1700, damage: 36, radius: 0.62, reach: 2, windup: 0.9, speed: 4 }, moves: [
    { kind: 'charge', name: 'Ambush', look: 'blood', every: 10, time: 0.7, from: 4, hit: 1.6 },
    { kind: 'nova', name: 'Thousand Blades', look: 'earth', every: 11, time: 1.5, radius: 6.5, hit: 1.2 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.4, hit: 1.35 }] },
  // Zul'Gurub's Gahz'ranka.
  gahzranka: { zone: 'zulgurub', room: true, name: 'Gahz\'ranka', base: 'hydra', escort: 'crocolisk', def: { hp: 2000, damage: 35, radius: 1.5, reach: 3.5, windup: 1.25, speed: 2.9 }, moves: [
    { kind: 'bolt', name: 'Frost Breath', look: 'frost', every: 8, time: 1.8, hit: 1.4, shot: 'waterbolt', speed: 11 },
    { kind: 'nova', name: 'Massive Geyser', look: 'frost', every: 13, time: 2.2, radius: 6.5, hit: 1.5 },
    { kind: 'nova', name: 'Slam', look: 'earth', every: 10, time: 1.5, radius: 5.5, hit: 1.3 }] },
  // Zul'Gurub's Jin'do the Hexxer.
  jindoo: { zone: 'zulgurub', room: true, name: 'Jin\'do the Hexxer', base: 'hakkaripriest', escort: 'witheredmistress', def: { hp: 1900, damage: 34, radius: 0.68, reach: 2.6, windup: 1.1, speed: 3.1, ranged: { shot: 'shadow', speed: 10, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Hex', look: 'storm', every: 8, time: 1.6, hit: 1.4, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Delusions of Jin\'do', look: 'storm', every: 13, time: 1.9, radius: 6.5, hit: 1.2 },
    { kind: 'heal', name: 'Powerful Healing Ward', look: 'venom', every: 40, time: 2.6, below: 0.6, share: 0.08 },
    { kind: 'call', name: 'Shades of Jin\'do', look: 'storm', at: [0.7, 0.4], type: 'apparition', n: 3 }] },
  // Zul'Gurub's Hakkar.
  hakkarr: { zone: 'zulgurub', name: 'Hakkar', base: 'gurubashi', escort: 'sonofhakkar', def: { hp: 2800, damage: 40, radius: 1.7, reach: 4.2, windup: 1.35, speed: 2.8 }, moves: [
    { kind: 'heal', name: 'Blood Siphon', look: 'blood', every: 34, time: 3, below: 0.8, share: 0.06 },
    { kind: 'nova', name: 'Corrupted Blood', look: 'blood', every: 9, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'bolt', name: 'Cause Insanity', look: 'storm', every: 8, time: 1.7, hit: 1.4, shot: 'shadow', speed: 13 },
    { kind: 'call', name: 'Sons of Hakkar', look: 'blood', at: [0.66, 0.33], type: 'sonofhakkar', n: 3 }] },
  // The Ruins of Ahn'Qiraj's Kurinnaxx.
  kurinnax: { zone: 'ahnruins', room: true, name: 'Kurinnaxx', base: 'ravager', escort: 'scarab', def: { hp: 1950, damage: 35, radius: 1.5, reach: 3.3, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Sand Trap', look: 'earth', every: 11, time: 1.8, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Mortal Wound', look: 'blood', every: 9, time: 1.2, radius: 4.4, hit: 1.4 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.4 }] },
  // The Ruins of Ahn'Qiraj's General Rajaxx.
  rajax: { zone: 'ahnruins', room: true, name: 'General Rajaxx', base: 'qirajiwarrior', escort: 'qirajiwarrior', def: { hp: 2050, damage: 36, radius: 1.2, reach: 3.2, windup: 1.15, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Thundercrash', look: 'storm', every: 13, time: 2.2, radius: 7, hit: 1.6 },
    { kind: 'nova', name: 'Backhand', look: 'earth', every: 9, time: 1.3, radius: 4.6, hit: 1.3 },
    { kind: 'call', name: 'Wave upon Wave', look: 'earth', at: [0.85, 0.65, 0.45, 0.25], type: 'swarmguard', n: 2 }] },
  // The Ruins of Ahn'Qiraj's Moam.
  moamm: { zone: 'ahnruins', room: true, name: 'Moam', base: 'obsidian', escort: 'obsidian', def: { hp: 2100, damage: 36, radius: 1.6, reach: 3.7, windup: 1.3, speed: 2.9 }, moves: [
    { kind: 'nova', name: 'Arcane Eruption', look: 'storm', every: 16, time: 2.8, radius: 8, hit: 1.7 },
    { kind: 'nova', name: 'Trample', look: 'earth', every: 9, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'call', name: 'Mana Fiends', look: 'storm', at: [0.6, 0.3], type: 'arcaneelemental', n: 3 }] },
  // The Ruins of Ahn'Qiraj's Buru the Gorger.
  buruu: { zone: 'ahnruins', room: true, name: 'Buru the Gorger', base: 'ravager', escort: 'silithid', def: { hp: 1950, damage: 36, radius: 1.5, reach: 3.3, windup: 1.2, speed: 3.3 }, moves: [
    { kind: 'charge', name: 'Gathering Speed', look: 'earth', every: 11, time: 1, from: 5, hit: 1.5 },
    { kind: 'nova', name: 'Creeping Plague', look: 'venom', every: 13, time: 1.8, radius: 6, hit: 1.2 },
    { kind: 'call', name: 'Hatchlings', look: 'venom', at: [0.75, 0.5, 0.25], type: 'silithid', n: 3 }] },
  // The Ruins of Ahn'Qiraj's Ayamiss the Hunter.
  ayamis: { zone: 'ahnruins', room: true, name: 'Ayamiss the Hunter', base: 'moth', escort: 'silithidwasp', def: { hp: 1850, damage: 34, radius: 1.2, reach: 3.1, windup: 1, speed: 3.8, ranged: { shot: 'waterbolt', speed: 11, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Stinger Spray', look: 'venom', every: 8, time: 1.5, hit: 1.4, shot: 'waterbolt', speed: 14 },
    { kind: 'nova', name: 'Poison Cloud', look: 'venom', every: 13, time: 1.8, radius: 6, hit: 1.2 },
    { kind: 'call', name: 'Larvae', look: 'venom', at: [0.7, 0.4], type: 'grub', n: 4 }] },
  // The Ruins of Ahn'Qiraj's Ossirian the Unscarred.
  ossiriann: { zone: 'ahnruins', name: 'Ossirian the Unscarred', base: 'anubisath', escort: 'anubisath', def: { hp: 2700, damage: 41, radius: 1.6, reach: 4, windup: 1.35, speed: 3 }, moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.8, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Curse of Tongues', look: 'storm', every: 16, time: 1.8, radius: 6, hit: 1 },
    { kind: 'enrage', name: 'Strength of Ossirian', look: 'earth', below: 0.7, hit: 1.4 },
    { kind: 'call', name: 'The Watchers Wake', look: 'earth', at: [0.5], type: 'anubisath', n: 1 }] },
  // The Temple of Ahn'Qiraj's Prophet Skeram.
  skeramm: { zone: 'ahntemple', room: true, name: 'The Prophet Skeram', base: 'mindslayer', escort: 'mindslayer', def: { hp: 1650, damage: 28, radius: 1.1, reach: 3, windup: 1.1, speed: 3.2, ranged: { shot: 'lightning', speed: 11, range: 6 } }, moves: [
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 8, time: 1.4, radius: 5.5, hit: 1.3 },
    { kind: 'bolt', name: 'Earth Shock', look: 'earth', every: 9, time: 1.5, hit: 1.3, shot: 'lightning', speed: 13 },
    { kind: 'call', name: 'Split Images', look: 'storm', at: [0.75, 0.5, 0.25], type: 'mindslayer', n: 2 }] },
  // The Temple of Ahn'Qiraj's Lord Kri.
  kryy: { zone: 'ahntemple', room: true, name: 'Lord Kri', base: 'ravager', escort: 'silithid', def: { hp: 1750, damage: 34, radius: 1.5, reach: 3.2, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Toxic Volley', look: 'venom', every: 9, time: 1.6, radius: 6.5, hit: 1.2 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 8, time: 1.2, radius: 4.6, hit: 1.4 },
    { kind: 'nova', name: 'Toxic Vapors', look: 'venom', every: 15, time: 2, radius: 5.5, hit: 1.4 }] },
  // The Temple of Ahn'Qiraj's Princess Yauj.
  yaujj: { zone: 'ahntemple', room: true, name: 'Princess Yauj', base: 'ravager', escort: 'scarab', def: { hp: 1700, damage: 33, radius: 1.5, reach: 3.2, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Fear', look: 'storm', every: 14, time: 1.6, radius: 7, hit: 1 },
    { kind: 'heal', name: 'Great Heal', look: 'venom', every: 40, time: 2.8, below: 0.6, share: 0.1 },
    { kind: 'call', name: 'Yauj\'s Brood', look: 'venom', at: [0.4, 0.15], type: 'scarab', n: 5 }] },
  // The Temple of Ahn'Qiraj's Vem.
  vemm: { zone: 'ahntemple', room: true, name: 'Vem', base: 'ravager', escort: 'silithid', def: { hp: 1850, damage: 37, radius: 1.5, reach: 3.2, windup: 1.15, speed: 3.5 }, moves: [
    { kind: 'charge', name: 'Berserker Charge', look: 'earth', every: 9, time: 0.9, from: 4, hit: 1.5 },
    { kind: 'nova', name: 'Knockdown', look: 'earth', every: 10, time: 1.4, radius: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Vengeance', look: 'blood', below: 0.3, hit: 1.4 }] },
  // The Temple of Ahn'Qiraj's Battleguard Sartura.
  sarturra: { zone: 'ahntemple', room: true, name: 'Battleguard Sartura', base: 'swarmguard', escort: 'swarmguard', def: { hp: 1900, damage: 36, radius: 0.9, reach: 2.8, windup: 0.95, speed: 4 }, moves: [
    { kind: 'nova', name: 'Whirlwind', look: 'blood', every: 8, time: 1.3, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Sundering Cleave', look: 'earth', every: 11, time: 1.2, radius: 4.6, hit: 1.2 },
    { kind: 'call', name: 'The Royal Guard', look: 'blood', at: [0.8, 0.45], type: 'swarmguard', n: 3 }] },
  // The Temple of Ahn'Qiraj's Fankriss the Unyielding.
  fankris: { zone: 'ahntemple', room: true, name: 'Fankriss the Unyielding', base: 'ravager', escort: 'silithid', def: { hp: 2000, damage: 37, radius: 1.5, reach: 3.4, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Mortal Wound', look: 'blood', every: 8, time: 1.2, radius: 4.8, hit: 1.5 },
    { kind: 'nova', name: 'Entangle', look: 'earth', every: 14, time: 1.7, radius: 6, hit: 1 },
    { kind: 'call', name: 'Spawn of Fankriss', look: 'earth', at: [0.8, 0.6, 0.4, 0.2], type: 'jormungar', n: 1 }] },
  // The Temple of Ahn'Qiraj's Viscidus.
  viscidius: { zone: 'ahntemple', room: true, name: 'Viscidus', base: 'ooze', escort: 'ooze', def: { hp: 2000, damage: 34, radius: 1.5, reach: 3.2, windup: 1.3, speed: 2.4 }, moves: [
    { kind: 'bolt', name: 'Poison Bolt Volley', look: 'venom', every: 7, time: 1.5, hit: 1.2, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Toxic Slime', look: 'venom', every: 12, time: 2, radius: 6, hit: 1.4 },
    { kind: 'call', name: 'Globs of Viscidus', look: 'venom', at: [0.7, 0.4, 0.15], type: 'ooze', n: 3 }] },
  // The Temple of Ahn'Qiraj's Princess Huhuran.
  huhurann: { zone: 'ahntemple', room: true, name: 'Princess Huhuran', base: 'moth', escort: 'silithidwasp', def: { hp: 1950, damage: 35, radius: 1.2, reach: 3.2, windup: 1, speed: 3.8, ranged: { shot: 'waterbolt', speed: 11, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Wyvern Sting', look: 'venom', every: 9, time: 1.5, hit: 1.3, shot: 'waterbolt', speed: 14 },
    { kind: 'nova', name: 'Acid Spit', look: 'venom', every: 12, time: 1.6, radius: 5.5, hit: 1.3 },
    { kind: 'enrage', name: 'Berserk', look: 'blood', below: 0.3, hit: 1.5 }] },
  // The Temple of Ahn'Qiraj's Emperor Vek'nilash.
  veknilosh: { zone: 'ahntemple', room: true, name: 'Emperor Vek\'nilash', base: 'qirajiwarrior', escort: 'scorpid', def: { hp: 2150, damage: 38, radius: 1.2, reach: 3.6, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Unbalancing Strike', look: 'earth', every: 9, time: 1.3, radius: 5, hit: 1.6 },
    { kind: 'nova', name: 'Uppercut', look: 'earth', every: 13, time: 1.4, radius: 4.6, hit: 1.4 },
    { kind: 'heal', name: 'Heal Brother', look: 'fire', every: 40, time: 2.6, below: 0.6, share: 0.08 },
    { kind: 'call', name: 'Qiraji Scorpions', look: 'venom', at: [0.6, 0.3], type: 'scorpid', n: 3 }] },
  // The Temple of Ahn'Qiraj's Emperor Vek'lor.
  veklorr: { zone: 'ahntemple', room: true, name: 'Emperor Vek\'lor', base: 'qirajiwarrior', escort: 'scarab', def: { hp: 2050, damage: 35, radius: 1.2, reach: 3.2, windup: 1.1, speed: 3.2, ranged: { shot: 'shadow', speed: 11, range: 7 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 7, time: 1.6, hit: 1.5, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Blizzard', look: 'frost', every: 12, time: 2.2, radius: 6.5, hit: 1.3 },
    { kind: 'nova', name: 'Arcane Burst', look: 'storm', every: 10, time: 1.3, radius: 5, hit: 1.3 },
    { kind: 'call', name: 'Exploding Scarabs', look: 'fire', at: [0.6, 0.3], type: 'scarab', n: 4 }] },
  // The Temple of Ahn'Qiraj's Ouro.
  ourro: { zone: 'ahntemple', room: true, name: 'Ouro', base: 'clawtentacle', escort: 'scarab', def: { hp: 2200, damage: 38, radius: 1.6, reach: 4, windup: 1.3, speed: 0 }, moves: [
    { kind: 'nova', name: 'Sand Blast', look: 'earth', every: 9, time: 1.8, radius: 6.5, hit: 1.5 },
    { kind: 'nova', name: 'Sweep', look: 'earth', every: 12, time: 1.4, radius: 5.5, hit: 1.3 },
    { kind: 'bolt', name: 'Boulder', look: 'earth', every: 8, time: 1.6, hit: 1.4, shot: 'rock', speed: 13 },
    { kind: 'call', name: 'Dirt Mounds', look: 'earth', at: [0.6, 0.2], type: 'scarab', n: 5 }] },
  // The Temple of Ahn'Qiraj's C'Thun.
  cthunn: { zone: 'ahntemple', name: 'C\'Thun', base: 'eyetentacle', escort: 'eyetentacle', def: { hp: 3000, damage: 41, radius: 2.4, reach: 5, windup: 1.4, speed: 0, ranged: { shot: 'shadow', speed: 12, range: 10 } }, moves: [
    { kind: 'bolt', name: 'Eye Beam', look: 'venom', every: 6, time: 1.6, hit: 1.5, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Dark Glare', look: 'blood', every: 15, time: 3, radius: 9, hit: 1.9 },
    { kind: 'call', name: 'Eye Tentacles', look: 'storm', at: [0.8, 0.5, 0.2], type: 'eyetentacle', n: 3 },
    { kind: 'nova', name: 'Giant Claw', look: 'storm', every: 11, time: 1.5, radius: 6, hit: 1.4 }] },
  // Naxxramas's Anub'Rekhan.
  anubrekhan: { zone: 'naxxramas', room: true, name: 'Anub\'Rekhan', base: 'crusher', escort: 'cryptfiend', def: { hp: 2150, damage: 38, radius: 1.6, reach: 3.6, windup: 1.15, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Impale', look: 'earth', every: 9, time: 1.5, radius: 5.5, hit: 1.4 },
    { kind: 'nova', name: 'Locust Swarm', look: 'venom', every: 17, time: 2.8, radius: 8, hit: 1.6 },
    { kind: 'call', name: 'Crypt Guards', look: 'storm', at: [0.75, 0.4], type: 'cryptfiend', n: 1 }] },
  // Naxxramas's Grand Widow Faerlina.
  faerlinna: { zone: 'naxxramas', room: true, name: 'Grand Widow Faerlina', base: 'naxcult', escort: 'naxcult', def: { hp: 1950, damage: 36, radius: 0.6, reach: 2.3, windup: 1, speed: 3.6, ranged: { shot: 'waterbolt', speed: 11, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Poison Bolt Volley', look: 'venom', every: 8, time: 1.5, hit: 1.3, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Rain of Fire', look: 'fire', every: 12, time: 2.1, radius: 6, hit: 1.4 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.5, hit: 1.4 },
    { kind: 'call', name: 'Her Worshippers', look: 'storm', at: [0.7, 0.35], type: 'naxcult', n: 2 }] },
  // Naxxramas's Maexxna.
  maexna: { zone: 'naxxramas', room: true, name: 'Maexxna', base: 'ravager', escort: 'spiderlurker', def: { hp: 2150, damage: 38, radius: 1.8, reach: 3.9, windup: 1.1, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Web Spray', look: 'frost', every: 16, time: 2.4, radius: 8, hit: 1.3 },
    { kind: 'nova', name: 'Necrotic Poison', look: 'venom', every: 9, time: 1.4, radius: 5, hit: 1.4 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.3, hit: 1.45 },
    { kind: 'call', name: 'Spiderlings', look: 'venom', at: [0.8, 0.6, 0.4, 0.2], type: 'spiderlurker', n: 2 }] },
  // Naxxramas's Noth the Plaguebringer.
  nothh: { zone: 'naxxramas', room: true, name: 'Noth the Plaguebringer', base: 'naxcult', escort: 'minion', def: { hp: 1950, damage: 35, radius: 0.6, reach: 2.3, windup: 1.1, speed: 3.2, ranged: { shot: 'shadow', speed: 11, range: 6 } }, moves: [
    { kind: 'nova', name: 'Curse of the Plaguebringer', look: 'venom', every: 12, time: 2, radius: 7, hit: 1.4 },
    { kind: 'nova', name: 'Cripple', look: 'storm', every: 9, time: 1.4, radius: 5, hit: 1.1 },
    { kind: 'call', name: 'Rise, My Soldiers!', look: 'storm', at: [0.8, 0.55, 0.3], type: 'minion', n: 4 }] },
  // Naxxramas's Heigan the Unclean.
  heigann: { zone: 'naxxramas', room: true, name: 'Heigan the Unclean', base: 'naxcult', escort: 'grub', def: { hp: 1950, damage: 36, radius: 0.59, reach: 2.3, windup: 1.1, speed: 3.2, ranged: { shot: 'waterbolt', speed: 11, range: 6 } }, moves: [
    { kind: 'nova', name: 'Eruption', look: 'venom', every: 7, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'nova', name: 'Decrepit Fever', look: 'venom', every: 14, time: 1.8, radius: 7.5, hit: 1.2 },
    { kind: 'bolt', name: 'Spell Disruption', look: 'storm', every: 11, time: 1.5, hit: 1.2, shot: 'shadow', speed: 13 }] },
  // Naxxramas's Loatheb.
  lothebb: { zone: 'naxxramas', room: true, name: 'Loatheb', base: 'boglurker', escort: 'ooze', def: { hp: 2350, damage: 39, radius: 1.5, reach: 3.7, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Necrotic Aura', look: 'storm', every: 11, time: 1.9, radius: 6.5, hit: 1.3 },
    { kind: 'nova', name: 'Inevitable Doom', look: 'venom', every: 17, time: 2.6, radius: 8, hit: 1.7 },
    { kind: 'call', name: 'Spores', look: 'venom', at: [0.8, 0.6, 0.4, 0.2], type: 'ooze', n: 1 }] },
  // Naxxramas's Instructor Razuvious.
  razuvius: { zone: 'naxxramas', room: true, name: 'Instructor Razuvious', base: 'deathknight', escort: 'deathknight', def: { hp: 2100, damage: 42, radius: 0.6, reach: 2.4, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Disrupting Shout', look: 'storm', every: 12, time: 2, radius: 7, hit: 1.4 },
    { kind: 'nova', name: 'Unbalancing Strike', look: 'earth', every: 9, time: 1.4, radius: 4.4, hit: 1.7 },
    { kind: 'bolt', name: 'Jagged Knife', look: 'blood', every: 10, time: 1.2, hit: 1.2, shot: 'axe', speed: 14 },
    { kind: 'call', name: 'The Understudies', look: 'storm', at: [0.8], type: 'deathknight', n: 3 }] },
  // Naxxramas's Gothik the Harvester.
  gothikk: { zone: 'naxxramas', room: true, name: 'Gothik the Harvester', base: 'naxcult', escort: 'naxxknight', def: { hp: 1950, damage: 36, radius: 0.85, reach: 2.6, windup: 1.1, speed: 3.2, ranged: { shot: 'shadow', speed: 12, range: 7 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 6, time: 1.4, hit: 1.3, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Harvest Soul', look: 'storm', every: 14, time: 2, radius: 7, hit: 1.3 },
    { kind: 'call', name: 'The Unrelenting', look: 'storm', at: [0.85, 0.65, 0.45, 0.25], type: 'deathknight', n: 2 }] },
  // Naxxramas's Thane Korth'azz, of the Four Horsemen.
  korthaz: { zone: 'naxxramas', room: true, name: 'Thane Korth\'azz', base: 'cavalier', escort: 'naxxknight', def: { hp: 1950, damage: 38, radius: 1.3, reach: 3.2, windup: 1.1, speed: 4 }, moves: [
    { kind: 'bolt', name: 'Meteor', look: 'fire', every: 11, time: 2, hit: 1.8, shot: 'fireball', speed: 10 },
    { kind: 'charge', name: 'Trample', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Mark of Korth\'azz', look: 'fire', every: 15, time: 1.6, radius: 6, hit: 1.1 }] },
  // Naxxramas's Lady Blaumeux, of the Four Horsemen.
  blaumeuxx: { zone: 'naxxramas', room: true, name: 'Lady Blaumeux', base: 'cavalier', escort: 'naxxknight', def: { hp: 1850, damage: 36, radius: 1.3, reach: 3.0, windup: 1.1, speed: 3.8, ranged: { shot: 'shadow', speed: 11, range: 6 } }, moves: [
    { kind: 'nova', name: 'Void Zone', look: 'storm', every: 10, time: 2, radius: 5.5, hit: 1.6 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 7, time: 1.4, hit: 1.3, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Mark of Blaumeux', look: 'storm', every: 15, time: 1.6, radius: 6.5, hit: 1.1 }] },
  // Naxxramas's Sir Zeliek, of the Four Horsemen.
  zelliek: { zone: 'naxxramas', room: true, name: 'Sir Zeliek', base: 'cavalier', escort: 'naxxknight', def: { hp: 1850, damage: 36, radius: 1.3, reach: 3.0, windup: 1.1, speed: 3.8, ranged: { shot: 'lightning', speed: 12, range: 6 } }, moves: [
    { kind: 'nova', name: 'Holy Wrath', look: 'storm', every: 11, time: 1.8, radius: 6.5, hit: 1.5 },
    { kind: 'bolt', name: 'Holy Bolt', look: 'storm', every: 7, time: 1.4, hit: 1.3, shot: 'lightning', speed: 14 },
    { kind: 'nova', name: 'Mark of Zeliek', look: 'storm', every: 15, time: 1.6, radius: 6, hit: 1.1 }] },
  // Naxxramas's Baron Rivendare, of the Four Horsemen.
  rivendair: { zone: 'naxxramas', room: true, name: 'Baron Rivendare', base: 'cavalier', escort: 'cavalier', def: { hp: 2150, damage: 40, radius: 1.3, reach: 3.4, windup: 1.05, speed: 4 }, moves: [
    { kind: 'nova', name: 'Unholy Shadow', look: 'storm', every: 9, time: 1.5, radius: 5.5, hit: 1.5 },
    { kind: 'charge', name: 'Deathcharge', look: 'frost', every: 11, time: 0.9, from: 5, hit: 1.4 },
    { kind: 'nova', name: 'Mark of Rivendare', look: 'frost', every: 15, time: 1.6, radius: 6.5, hit: 1.2 },
    { kind: 'enrage', name: 'Unholy Aura', look: 'storm', below: 0.35, hit: 1.35 }] },
  // Naxxramas's Patchwerk.
  patchwerck: { zone: 'naxxramas', room: true, name: 'Patchwerk', base: 'patchgolem', escort: 'patchgolem', def: { hp: 2700, damage: 44, radius: 1.7, reach: 3.6, windup: 1.2, speed: 3 }, moves: [
    { kind: 'nova', name: 'Hateful Strike', look: 'blood', every: 6, time: 1.2, radius: 5, hit: 1.9 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.6 }] },
  // Naxxramas's Grobbulus.
  grobulus: { zone: 'naxxramas', room: true, name: 'Grobbulus', base: 'fleshgiant', escort: 'ooze', def: { hp: 2300, damage: 39, radius: 1.6, reach: 3.5, windup: 1.25, speed: 2.9 }, moves: [
    { kind: 'nova', name: 'Poison Cloud', look: 'venom', every: 10, time: 1.8, radius: 6, hit: 1.5 },
    { kind: 'bolt', name: 'Slime Spray', look: 'venom', every: 8, time: 1.5, hit: 1.3, shot: 'waterbolt', speed: 12 },
    { kind: 'nova', name: 'Mutating Injection', look: 'venom', every: 15, time: 2.4, radius: 7, hit: 1.5 },
    { kind: 'call', name: 'Fallout Slimes', look: 'venom', at: [0.75, 0.5, 0.25], type: 'ooze', n: 2 }] },
  // Naxxramas's Gluth.
  glutt: { zone: 'naxxramas', room: true, name: 'Gluth', base: 'ravager', escort: 'zombie', def: { hp: 2250, damage: 40, radius: 1.8, reach: 3.5, windup: 1.15, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Decimate', look: 'blood', every: 18, time: 2.6, radius: 8, hit: 1.7 },
    { kind: 'nova', name: 'Mortal Wound', look: 'blood', every: 8, time: 1.2, radius: 4.6, hit: 1.4 },
    { kind: 'heal', name: 'Zombie Chow', look: 'blood', every: 45, time: 2.8, below: 0.6, share: 0.08 },
    { kind: 'enrage', name: 'Enrage', look: 'blood', below: 0.35, hit: 1.35 },
    { kind: 'call', name: 'Dinner', look: 'venom', at: [0.8, 0.5], type: 'zombie', n: 4 }] },
  // Naxxramas's Stalagg, Thaddius's keeper.
  stalag: { zone: 'naxxramas', room: true, name: 'Stalagg', base: 'livingmonstrosity', escort: 'livingmonstrosity', def: { hp: 1850, damage: 39, radius: 1.2, reach: 3.1, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Power Surge', look: 'storm', every: 11, time: 1.7, radius: 6, hit: 1.6 },
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 9, time: 1.4, radius: 5, hit: 1.3 }] },
  // Naxxramas's Feugen, Thaddius's keeper.
  feugenn: { zone: 'naxxramas', room: true, name: 'Feugen', base: 'livingmonstrosity', escort: 'livingmonstrosity', def: { hp: 1850, damage: 38, radius: 1.2, reach: 3.1, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Static Field', look: 'storm', every: 9, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.4, radius: 5, hit: 1.3 }] },
  // Naxxramas's Thaddius.
  thadius: { zone: 'naxxramas', room: true, name: 'Thaddius', base: 'livingmonstrosity', escort: 'livingmonstrosity', def: { hp: 2700, damage: 42, radius: 1.8, reach: 4.2, windup: 1.35, speed: 2.9, ranged: { shot: 'lightning', speed: 12, range: 7 } }, moves: [
    { kind: 'nova', name: 'Polarity Shift', look: 'storm', every: 16, time: 2.8, radius: 8.5, hit: 1.8 },
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 7, time: 1.5, hit: 1.4, shot: 'lightning', speed: 14 },
    { kind: 'enrage', name: 'Berserk', look: 'storm', below: 0.35, hit: 1.4 }] },
  // Naxxramas's Sapphiron.
  saphiron: { zone: 'naxxramas', room: true, name: 'Sapphiron', base: 'frostwyrm', escort: 'minion', def: { hp: 2900, damage: 42, radius: 2.4, reach: 4.8, windup: 1.35, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Frost Breath', look: 'frost', every: 17, time: 3, radius: 9, hit: 1.9 },
    { kind: 'nova', name: 'Blizzard', look: 'frost', every: 10, time: 2, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Life Drain', look: 'storm', every: 13, time: 1.7, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Icebolt', look: 'frost', every: 9, time: 1.5, hit: 1.4, shot: 'waterbolt', speed: 13 }] },
  // Naxxramas's Kel'Thuzad.
  kelthuzadd: { zone: 'naxxramas', name: 'Kel\'Thuzad', base: 'naxcult', escort: 'minion', def: { hp: 3100, damage: 42, radius: 1.5, reach: 3.8, windup: 1.3, speed: 3, ranged: { shot: 'waterbolt', speed: 13, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 8, time: 1.5, hit: 1.5, shot: 'waterbolt', speed: 14 },
    { kind: 'nova', name: 'Shadow Fissure', look: 'storm', every: 12, time: 2.4, radius: 6, hit: 1.9 },
    { kind: 'nova', name: 'Frost Blast', look: 'frost', every: 11, time: 1.8, radius: 7, hit: 1.5 },
    { kind: 'call', name: 'Soldiers of the Frozen Wastes', look: 'frost', at: [0.85, 0.6, 0.35], type: 'minion', n: 4 }] },
  // Karazhan's Hyakiss the Lurker.
  hyakkis: { zone: 'karazhan', room: true, name: 'Hyakiss the Lurker', base: 'spider', escort: 'spider', def: { hp: 1500, damage: 33, radius: 1.3, reach: 2.9, windup: 1, speed: 4.2 }, moves: [
    { kind: 'nova', name: 'Hyakiss\'s Web', look: 'frost', every: 13, time: 1.8, radius: 6, hit: 1.2 },
    { kind: 'nova', name: 'Acidic Fangs', look: 'venom', every: 8, time: 1.3, radius: 4.4, hit: 1.4 },
    { kind: 'call', name: 'Coldmist Brood', look: 'frost', at: [0.7, 0.35], type: 'spider', n: 3 }] },
  // Karazhan's Shadikith the Glider.
  shadikkith: { zone: 'karazhan', room: true, name: 'Shadikith the Glider', base: 'bat', escort: 'bat', def: { hp: 1500, damage: 33, radius: 1.1, reach: 2.8, windup: 0.95, speed: 4.6 }, moves: [
    { kind: 'nova', name: 'Sonic Burst', look: 'storm', every: 11, time: 1.6, radius: 6.5, hit: 1.3 },
    { kind: 'charge', name: 'Dive', look: 'blood', every: 9, time: 0.8, from: 5, hit: 1.4 },
    { kind: 'nova', name: 'Wing Buffet', look: 'storm', every: 14, time: 1.4, radius: 5, hit: 1.2 }] },
  // Karazhan's Rokad the Ravager.
  rokadd: { zone: 'karazhan', room: true, name: 'Rokad the Ravager', base: 'phasehound', escort: 'phasehound', def: { hp: 1550, damage: 35, radius: 1.2, reach: 3, windup: 0.95, speed: 4.6 }, moves: [
    { kind: 'nova', name: 'Ravage', look: 'blood', every: 7, time: 1.1, radius: 4.2, hit: 1.6 },
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 10, time: 0.8, from: 5, hit: 1.3 },
    { kind: 'call', name: 'The Pack', look: 'storm', at: [0.6], type: 'phasehound', n: 2 }] },
  // Karazhan's Attumen the Huntsman, on Midnight.
  attumenn: { zone: 'karazhan', room: true, name: 'Attumen the Huntsman', base: 'cavalier', escort: 'spectralcharger', def: { hp: 2100, damage: 38, radius: 1.3, reach: 3.3, windup: 1.05, speed: 4.2 }, moves: [
    { kind: 'nova', name: 'Shadow Cleave', look: 'storm', every: 8, time: 1.3, radius: 5, hit: 1.5 },
    { kind: 'charge', name: 'Berserker Charge', look: 'blood', every: 11, time: 0.9, from: 5, hit: 1.4 },
    { kind: 'nova', name: 'Intangible Presence', look: 'storm', every: 16, time: 1.8, radius: 7, hit: 1.1 },
    { kind: 'call', name: 'From the Stalls', look: 'storm', at: [0.7, 0.35], type: 'spectralcharger', n: 1 }] },
  // Karazhan's Moroes.
  moroess: { zone: 'karazhan', room: true, name: 'Moroes', base: 'phantomguest', escort: 'spectralpatron', def: { hp: 1950, damage: 37, radius: 0.59, reach: 2.2, windup: 0.9, speed: 3.9 }, moves: [
    { kind: 'nova', name: 'Garrote', look: 'blood', every: 12, time: 1.3, radius: 4.4, hit: 1.8 },
    { kind: 'nova', name: 'Gouge', look: 'earth', every: 8, time: 1.0, radius: 3.8, hit: 1.2 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.3, hit: 1.35 },
    { kind: 'call', name: 'His Dinner Guests', look: 'storm', at: [0.85], type: 'phantomguest', n: 4 }] },
  // Karazhan's Maiden of Virtue.
  maidenvirtue: { zone: 'karazhan', room: true, name: 'Maiden of Virtue', base: 'arcaneguard', escort: 'spectralpatron', def: { hp: 2150, damage: 37, radius: 1.1, reach: 3, windup: 1.15, speed: 3, clipAttack: '1H_Melee_Attack_Chop', ranged: { shot: 'lightning', speed: 12, range: 6 } }, moves: [
    { kind: 'nova', name: 'Repentance', look: 'storm', every: 17, time: 2.6, radius: 8, hit: 1.4 },
    { kind: 'nova', name: 'Holy Ground', look: 'storm', every: 7, time: 1.4, radius: 5, hit: 1.2 },
    { kind: 'bolt', name: 'Holy Wrath', look: 'storm', every: 10, time: 1.5, hit: 1.4, shot: 'lightning', speed: 14 }] },
  // Karazhan's Big Bad Wolf, of the Opera.
  bigbadwolf: { zone: 'karazhan', room: true, name: 'The Big Bad Wolf', base: 'worgen', escort: 'operaplayer', def: { hp: 2050, damage: 39, radius: 1.1, reach: 3, windup: 1, speed: 4.4 }, moves: [
    { kind: 'charge', name: 'Run Away, Little One', look: 'blood', every: 10, time: 0.8, from: 4, hit: 1.7 },
    { kind: 'nova', name: 'Terrifying Howl', look: 'storm', every: 14, time: 1.7, radius: 7, hit: 1.2 },
    { kind: 'nova', name: 'Wide Swipe', look: 'blood', every: 7, time: 1.1, radius: 4.6, hit: 1.4 }] },
  // Karazhan's Crone, of the Opera.
  oldcrone: { zone: 'karazhan', room: true, name: 'The Crone', base: 'operaplayer', escort: 'operaplayer', def: { hp: 1950, damage: 36, radius: 0.6, reach: 2.3, windup: 1.1, speed: 3.3, clipAttack: 'Spellcast_Shoot', ranged: { shot: 'lightning', speed: 11, range: 7 } }, moves: [
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 7, time: 1.4, hit: 1.4, shot: 'lightning', speed: 14 },
    { kind: 'nova', name: 'Cyclone', look: 'storm', every: 12, time: 2, radius: 6, hit: 1.5 },
    { kind: 'call', name: 'Dorothea and Friends', look: 'storm', at: [0.8], type: 'operaplayer', n: 3 }] },
  // Karazhan's Romulo (and Julianne), of the Opera.
  romullo: { zone: 'karazhan', room: true, name: 'Romulo and Julianne', base: 'operaplayer', escort: 'spectralpatron', def: { hp: 1950, damage: 37, radius: 0.6, reach: 2.3, windup: 0.95, speed: 3.9 }, moves: [
    { kind: 'nova', name: 'Backward Lunge', look: 'blood', every: 9, time: 1.1, radius: 4.2, hit: 1.5 },
    { kind: 'nova', name: 'Poisoned Thrust', look: 'venom', every: 12, time: 1.3, radius: 4.6, hit: 1.3 },
    { kind: 'enrage', name: 'Daring', look: 'blood', below: 0.5, hit: 1.3 },
    { kind: 'call', name: 'What Light Through Yonder Window', look: 'storm', at: [0.6], type: 'spectralpatron', n: 2 }] },
  // Karazhan's Curator.
  curattor: { zone: 'karazhan', room: true, name: 'The Curator', base: 'arcaneguard', escort: 'manawyrm', def: { hp: 2350, damage: 39, radius: 1.5, reach: 3.6, windup: 1.25, speed: 2.7 }, moves: [
    { kind: 'nova', name: 'Hateful Bolt', look: 'storm', every: 8, time: 1.3, radius: 5, hit: 1.6 },
    { kind: 'nova', name: 'Arcane Infusion', look: 'storm', every: 16, time: 2.4, radius: 7.5, hit: 1.4 },
    { kind: 'enrage', name: 'Evocation', look: 'storm', below: 0.25, hit: 1.4 },
    { kind: 'call', name: 'Astral Flares', look: 'storm', at: [0.85, 0.65, 0.45, 0.25], type: 'manawyrm', n: 2 }] },
  // Karazhan's Shade of Aran.
  shadearan: { zone: 'karazhan', room: true, name: 'Shade of Aran', base: 'spectralpatron', escort: 'waterelemental', def: { hp: 2050, damage: 36, radius: 0.6, reach: 2.3, windup: 1.1, speed: 2.9, ranged: { shot: 'waterbolt', speed: 12, range: 5 } }, moves: [
    { kind: 'nova', name: 'Flame Wreath', look: 'fire', every: 15, time: 2.8, radius: 6.5, hit: 2 },
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 19, time: 3, radius: 8.5, hit: 1.8 },
    { kind: 'bolt', name: 'Frostbolt', look: 'frost', every: 6, time: 1.4, hit: 1.3, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Circular Blizzard', look: 'frost', every: 11, time: 2, radius: 6, hit: 1.3 },
    { kind: 'call', name: 'Conjured Elementals', look: 'frost', at: [0.4], type: 'waterelemental', n: 2 }] },
  // Karazhan's Terestian Illhoof.
  illhooff: { zone: 'karazhan', room: true, name: 'Terestian Illhoof', base: 'homunculus', escort: 'homunculus', def: { hp: 2050, damage: 37, radius: 0.85, reach: 2.4, windup: 1.1, speed: 3.3, ranged: { shot: 'shadow', speed: 11, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 7, time: 1.4, hit: 1.4, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Sacrifice', look: 'fire', every: 15, time: 2.4, radius: 6, hit: 1.6 },
    { kind: 'call', name: 'Kil\'rek and Friends', look: 'fire', at: [0.85, 0.6, 0.35], type: 'homunculus', n: 3 }] },
  // Karazhan's Netherspite.
  netherspight: { zone: 'karazhan', room: true, name: 'Netherspite', base: 'netherdrake', escort: 'manawyrm', def: { hp: 2350, damage: 39, radius: 2, reach: 4.2, windup: 1.25, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Netherbreath', look: 'storm', every: 13, time: 2.3, radius: 8, hit: 1.7 },
    { kind: 'nova', name: 'Void Zone', look: 'storm', every: 9, time: 1.8, radius: 5.5, hit: 1.4 },
    { kind: 'nova', name: 'Nether Burn', look: 'storm', every: 17, time: 1.6, radius: 6.5, hit: 1.1 },
    { kind: 'enrage', name: 'Nether Infusion', look: 'storm', below: 0.25, hit: 1.4 }] },
  // Karazhan's Warchief Blackhand, king of the chessboard.
  blackhande: { zone: 'karazhan', room: true, name: 'Warchief Blackhand', base: 'orc', escort: 'orc', def: { hp: 2200, damage: 41, radius: 0.71, reach: 2.5, windup: 1.1, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Vicious Strike', look: 'blood', every: 7, time: 1.2, radius: 4.8, hit: 1.6 },
    { kind: 'nova', name: 'Weapon Deflection', look: 'earth', every: 13, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'call', name: 'His Pawns', look: 'storm', at: [0.8, 0.55, 0.3], type: 'orc', n: 2 }] },
  // Karazhan's Nightbane.
  nightbayne: { zone: 'karazhan', room: true, name: 'Nightbane', base: 'frostwyrm', escort: 'minion', def: { hp: 2500, damage: 41, radius: 2.3, reach: 4.6, windup: 1.3, speed: 3.3, ranged: { shot: 'fireball', speed: 12, range: 7 } }, moves: [
    { kind: 'nova', name: 'Charred Earth', look: 'fire', every: 9, time: 1.9, radius: 5.5, hit: 1.6 },
    { kind: 'nova', name: 'Bellowing Roar', look: 'storm', every: 17, time: 2.4, radius: 8, hit: 1.2 },
    { kind: 'bolt', name: 'Smoking Blast', look: 'fire', every: 7, time: 1.5, hit: 1.4, shot: 'fireball', speed: 13 },
    { kind: 'call', name: 'Rain of Bones', look: 'storm', at: [0.75, 0.5, 0.25], type: 'minion', n: 3 }] },
  // Karazhan's Prince Malchezaar.
  malchezzar: { zone: 'karazhan', name: 'Prince Malchezaar', base: 'operaplayer', escort: 'infernal', def: { hp: 2900, damage: 42, radius: 1.4, reach: 3.7, windup: 1.2, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Enfeeble', look: 'storm', every: 15, time: 2.4, radius: 7, hit: 1.6 },
    { kind: 'nova', name: 'Shadow Nova', look: 'storm', every: 10, time: 1.8, radius: 6.5, hit: 1.4 },
    { kind: 'enrage', name: 'Gorehowl', look: 'blood', below: 0.35, hit: 1.4 },
    { kind: 'call', name: 'All Realities', look: 'fire', at: [0.85, 0.65, 0.45, 0.25], type: 'infernal', n: 1 }] },
  // Gruul's Lair's Krosh Firehand.
  kroshh: { zone: 'gruulslair', room: true, name: 'Krosh Firehand', base: 'ogremage', escort: 'lairbrute', def: { hp: 1750, damage: 36, radius: 1.1, reach: 3, windup: 1.15, speed: 3, ranged: { shot: 'fireball', speed: 12, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Greater Fireball', look: 'fire', every: 6, time: 1.6, hit: 1.6, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Blast Wave', look: 'fire', every: 10, time: 1.5, radius: 6, hit: 1.5 }] },
  // Gruul's Lair's Olm the Summoner.
  olmm: { zone: 'gruulslair', room: true, name: 'Olm the Summoner', base: 'ogremage', escort: 'felhound', def: { hp: 1700, damage: 35, radius: 1.1, reach: 3, windup: 1.15, speed: 3, ranged: { shot: 'shadow', speed: 11, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Death Coil', look: 'storm', every: 9, time: 1.5, hit: 1.5, shot: 'shadow', speed: 13 },
    { kind: 'nova', name: 'Dark Decay', look: 'venom', every: 13, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'call', name: 'Wild Fel Stalker', look: 'venom', at: [0.75, 0.4], type: 'felhound', n: 1 }] },
  // Gruul's Lair's Kiggler the Crazed.
  kigler: { zone: 'gruulslair', room: true, name: 'Kiggler the Crazed', base: 'ogremage', escort: 'lairbrute', def: { hp: 1650, damage: 35, radius: 1.1, reach: 3, windup: 1.1, speed: 3.2, ranged: { shot: 'lightning', speed: 13, range: 5 } }, moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'lightning', speed: 14 },
    { kind: 'nova', name: 'Greater Polymorph', look: 'storm', every: 14, time: 2, radius: 6, hit: 1.1 },
    { kind: 'nova', name: 'Arcane Explosion', look: 'storm', every: 9, time: 1.6, radius: 5.5, hit: 1.5 }] },
  // Gruul's Lair's Blindeye the Seer.
  blindeyes: { zone: 'gruulslair', room: true, name: 'Blindeye the Seer', base: 'ogremage', escort: 'lairbrute', def: { hp: 1650, damage: 34, radius: 1.1, reach: 3, windup: 1.15, speed: 3 }, moves: [
    { kind: 'heal', name: 'Prayer of Healing', look: 'storm', every: 30, time: 2.6, below: 0.6, share: 0.08 },
    { kind: 'nova', name: 'Greater Power Word: Shield', look: 'storm', every: 12, time: 1.6, radius: 5, hit: 1.2 }] },
  // Gruul's Lair's High King Maulgar.
  maulgarr: { zone: 'gruulslair', room: true, name: 'High King Maulgar', base: 'operaplayer', escort: 'lairbrute', def: { hp: 2300, damage: 42, radius: 1.3, reach: 3.4, windup: 1.2, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Arcing Smash', look: 'blood', every: 7, time: 1.2, radius: 5, hit: 1.6 },
    { kind: 'nova', name: 'Whirlwind', look: 'blood', every: 13, time: 2.2, radius: 6.5, hit: 1.5 },
    { kind: 'enrage', name: 'Flurry', look: 'blood', below: 0.5, hit: 1.35 },
    { kind: 'charge', name: 'Berserker Charge', look: 'blood', every: 11, time: 0.9, from: 5, hit: 1.4 }] },
  // Gruul's Lair's Gruul the Dragonkiller.
  gruull: { zone: 'gruulslair', name: 'Gruul the Dragonkiller', base: 'giant', escort: 'lairbrute', def: { hp: 3000, damage: 43, radius: 2, reach: 4.4, windup: 1.35, speed: 3, clipAttack: '2H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Shatter', look: 'earth', every: 16, time: 2.8, radius: 9, hit: 1.8 },
    { kind: 'nova', name: 'Cave In', look: 'earth', every: 9, time: 1.8, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Hurtful Strike', look: 'blood', every: 7, time: 1.2, radius: 5, hit: 1.5 },
    { kind: 'enrage', name: 'Growth', look: 'blood', below: 0.5, hit: 1.4 }] },
  // Magtheridon's Lair's Magtheridon.
  magtheridonn: { zone: 'magtheridonslair', name: 'Magtheridon', base: 'fleshbeast', escort: 'infernal', def: { hp: 3100, damage: 43, radius: 2.5, reach: 4.8, windup: 1.35, speed: 3 }, moves: [
    { kind: 'nova', name: 'Blast Nova', look: 'fire', every: 19, time: 3.2, radius: 9.5, hit: 2 },
    { kind: 'nova', name: 'Quake', look: 'earth', every: 11, time: 1.8, radius: 7, hit: 1.2 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 7, time: 1.2, radius: 5.4, hit: 1.5 },
    { kind: 'enrage', name: 'The Walls Tremble', look: 'earth', below: 0.3, hit: 1.4 },
    { kind: 'call', name: 'Burning Abyssals', look: 'fire', at: [0.8, 0.55], type: 'infernal', n: 1 }] },
  // Serpentshrine Cavern's Hydross the Unstable.
  hydross: { zone: 'serpentshrine', room: true, name: 'Hydross the Unstable', base: 'waterelemental', escort: 'waterelemental', def: { hp: 2300, damage: 39, radius: 1.5, reach: 3.8, windup: 1.15, speed: 3 }, moves: [
    { kind: 'nova', name: 'Water Tomb', look: 'frost', every: 9, time: 1.6, radius: 5, hit: 1.5 },
    { kind: 'nova', name: 'Vile Sludge', look: 'venom', every: 13, time: 1.8, radius: 6, hit: 1.3 },
    { kind: 'enrage', name: 'Mark of Corruption', look: 'venom', below: 0.5, hit: 1.3 },
    { kind: 'call', name: 'Spawn of Hydross', look: 'frost', at: [0.75, 0.5, 0.25], type: 'waterelemental', n: 2 }] },
  // Serpentshrine Cavern's Lurker Below.
  lurkerbelow: { zone: 'serpentshrine', room: true, name: 'The Lurker Below', base: 'fleshbeast', escort: 'naga', def: { hp: 2450, damage: 40, radius: 2.2, reach: 4.6, windup: 1.3, speed: 2.4 }, moves: [
    { kind: 'nova', name: 'Spout', look: 'frost', every: 16, time: 3, radius: 9, hit: 1.9 },
    { kind: 'nova', name: 'Whirl', look: 'frost', every: 9, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'bolt', name: 'Geyser', look: 'frost', every: 7, time: 1.4, hit: 1.4, shot: 'waterbolt', speed: 12 },
    { kind: 'call', name: 'Coilfang Ambushers', look: 'storm', at: [0.7, 0.35], type: 'naga', n: 3 }] },
  // Serpentshrine Cavern's Leotheras the Blind.
  leotheras: { zone: 'serpentshrine', room: true, name: 'Leotheras the Blind', base: 'demonhunter', escort: 'brokenseer', def: { hp: 2400, damage: 41, radius: 0.65, reach: 2.3, windup: 0.95, speed: 4.3, clipAttack: 'Dualwield_Melee_Attack_Slice' }, moves: [
    { kind: 'nova', name: 'Whirlwind', look: 'blood', every: 12, time: 1.6, radius: 6, hit: 1.8 },
    { kind: 'nova', name: 'Chaos Blast', look: 'fire', every: 8, time: 1.3, radius: 5, hit: 1.4 },
    { kind: 'nova', name: 'Insidious Whisper', look: 'storm', every: 17, time: 2.2, radius: 7, hit: 1.3 },
    { kind: 'enrage', name: 'The Demon Within', look: 'fire', below: 0.4, hit: 1.4 }] },
  // Serpentshrine Cavern's Fathom-Lord Karathress.
  karathress: { zone: 'serpentshrine', room: true, name: 'Fathom-Lord Karathress', base: 'naga', escort: 'nagacaster', def: { hp: 2400, damage: 40, radius: 0.9, reach: 2.4, windup: 1.15, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Cataclysmic Bolt', look: 'storm', every: 9, time: 1.7, hit: 1.7, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Sear Nova', look: 'fire', every: 11, time: 1.7, radius: 6, hit: 1.4 },
    { kind: 'enrage', name: 'Blessing of the Tides', look: 'frost', below: 0.35, hit: 1.4 },
    { kind: 'call', name: 'His Fathom-Guards', look: 'frost', at: [0.85], type: 'nagacaster', n: 3 }] },
  // Serpentshrine Cavern's Morogrim Tidewalker.
  morogrim: { zone: 'serpentshrine', room: true, name: 'Morogrim Tidewalker', base: 'seagiant', escort: 'murloc', def: { hp: 2600, damage: 42, radius: 1.9, reach: 4.4, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Tidal Wave', look: 'frost', every: 10, time: 1.8, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Watery Grave', look: 'frost', every: 17, time: 2.6, radius: 8, hit: 1.5 },
    { kind: 'nova', name: 'Earthquake', look: 'earth', every: 13, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'call', name: 'Tidewalkers', look: 'frost', at: [0.8, 0.55, 0.3], type: 'murloc', n: 4 }] },
  // Serpentshrine Cavern's Lady Vashj.
  vashj: { zone: 'serpentshrine', name: 'Lady Vashj', base: 'nagacaster', escort: 'naga', def: { hp: 3200, damage: 43, radius: 1.3, reach: 3.6, windup: 1.15, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Shock Blast', look: 'storm', every: 8, time: 1.4, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Entangle', look: 'venom', every: 14, time: 2, radius: 7, hit: 1.2 },
    { kind: 'bolt', name: 'Forked Lightning', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'lightning', speed: 14 },
    { kind: 'nova', name: 'Static Charge', look: 'storm', every: 18, time: 2.6, radius: 8.5, hit: 1.6 },
    { kind: 'call', name: 'To Me, My Children', look: 'frost', at: [0.75, 0.55, 0.35], type: 'naga', n: 2 }] },
  // The Eye's Al'ar, the Phoenix God.
  alar: { zone: 'tempestkeep', room: true, name: 'Al\'ar', base: 'fleshbeast', escort: 'dragonhawk', def: { hp: 2500, damage: 40, radius: 1.6, reach: 4, windup: 1.1, speed: 3.8 }, moves: [
    { kind: 'nova', name: 'Flame Quills', look: 'fire', every: 15, time: 2.6, radius: 8.5, hit: 1.7 },
    { kind: 'nova', name: 'Flame Patch', look: 'fire', every: 8, time: 1.6, radius: 5, hit: 1.4 },
    { kind: 'charge', name: 'Dive Bomb', look: 'fire', every: 11, time: 1, from: 5, hit: 1.6 },
    { kind: 'enrage', name: 'Rebirth', look: 'fire', below: 0.4, hit: 1.35 },
    { kind: 'call', name: 'Embers', look: 'fire', at: [0.7, 0.4], type: 'dragonhawk', n: 2 }] },
  // The Eye's Void Reaver.
  voidreaver: { zone: 'tempestkeep', room: true, name: 'Void Reaver', base: 'wargolem', escort: 'arcaneguard', def: { hp: 2650, damage: 42, radius: 2, reach: 4.4, windup: 1.4, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'Pounding', look: 'storm', every: 11, time: 2, radius: 7, hit: 1.6 },
    { kind: 'bolt', name: 'Arcane Orb', look: 'storm', every: 6, time: 1.6, hit: 1.5, shot: 'shadow', speed: 11 },
    { kind: 'nova', name: 'Knock Away', look: 'earth', every: 9, time: 1.2, radius: 5, hit: 1.3 }] },
  // The Eye's High Astromancer Solarian.
  solarian: { zone: 'tempestkeep', room: true, name: 'High Astromancer Solarian', base: 'bloodelfcaster', escort: 'bloodelfcaster', def: { hp: 2300, damage: 39, radius: 0.65, reach: 2.2, windup: 1.1, speed: 3.2, ranged: { shot: 'fireball', speed: 12, range: 6 } }, moves: [
    { kind: 'nova', name: 'Wrath of the Astromancer', look: 'storm', every: 14, time: 2.6, radius: 7.5, hit: 1.9 },
    { kind: 'nova', name: 'Blinding Light', look: 'storm', every: 10, time: 1.6, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Arcane Missiles', look: 'storm', every: 6, time: 1.3, hit: 1.3, shot: 'shadow', speed: 14 },
    { kind: 'call', name: 'Solarium Agents', look: 'storm', at: [0.75, 0.45], type: 'bloodelf', n: 3 }] },
  // The Eye's Thaladred the Darkener.
  thaladred: { zone: 'tempestkeep', room: true, name: 'Thaladred the Darkener', base: 'giant', escort: 'bloodelf', def: { hp: 1700, damage: 40, radius: 0.75, reach: 2.6, windup: 1.1, speed: 3.4, clipAttack: '2H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Psychic Blow', look: 'storm', every: 8, time: 1.2, radius: 4.6, hit: 1.5 },
    { kind: 'nova', name: 'Rend', look: 'blood', every: 11, time: 1.4, radius: 5, hit: 1.4 },
    { kind: 'charge', name: 'Fixed Gaze', look: 'blood', every: 12, time: 1, from: 5, hit: 1.5 }] },
  // The Eye's Lord Sanguinar.
  sanguinar: { zone: 'tempestkeep', room: true, name: 'Lord Sanguinar', base: 'bloodelf', escort: 'bloodelf', def: { hp: 1700, damage: 39, radius: 0.7, reach: 2.4, windup: 1, speed: 3.7, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Bellowing Roar', look: 'storm', every: 13, time: 1.8, radius: 7, hit: 1.2 },
    { kind: 'nova', name: 'Crimson Hammer', look: 'blood', every: 8, time: 1.2, radius: 4.8, hit: 1.5 },
    { kind: 'enrage', name: 'Blood for Blood', look: 'blood', below: 0.3, hit: 1.35 }] },
  // The Eye's Grand Astromancer Capernian.
  capernian: { zone: 'tempestkeep', room: true, name: 'Grand Astromancer Capernian', base: 'bloodelfcaster', escort: 'bloodelfcaster', def: { hp: 1550, damage: 38, radius: 0.6, reach: 2, windup: 1.05, speed: 3.3, ranged: { shot: 'fireball', speed: 12, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Conflagration', look: 'fire', every: 7, time: 1.4, hit: 1.5, shot: 'fireball', speed: 13 },
    { kind: 'nova', name: 'Arcane Burst', look: 'storm', every: 9, time: 1.4, radius: 5.5, hit: 1.5 }] },
  // The Eye's Master Engineer Telonicus.
  telonicus: { zone: 'tempestkeep', room: true, name: 'Master Engineer Telonicus', base: 'bloodelf', escort: 'arcaneguard', def: { hp: 1750, damage: 39, radius: 0.7, reach: 2.3, windup: 1.05, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Bomb', look: 'fire', every: 8, time: 1.6, radius: 5, hit: 1.6 },
    { kind: 'nova', name: 'Remote Toy', look: 'storm', every: 13, time: 2, radius: 6, hit: 1.2 },
    { kind: 'bolt', name: 'Shrapnel', look: 'fire', every: 6, time: 1.3, hit: 1.2, shot: 'fireball', speed: 14 }] },
  // The Eye's Kael'thas Sunstrider.
  kaelthass: { zone: 'tempestkeep', name: 'Kael\'thas Sunstrider', base: 'bloodelfcaster', escort: 'bloodelfcaster', def: { hp: 3300, damage: 43, radius: 0.75, reach: 2.2, windup: 1.1, speed: 3.5, ranged: { shot: 'fireball', speed: 12, range: 6 } }, moves: [
    { kind: 'bolt', name: 'Pyroblast', look: 'fire', every: 10, time: 2.2, hit: 2.1, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Flamestrike', look: 'fire', every: 8, time: 1.8, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Gravity Lapse', look: 'storm', every: 19, time: 3, radius: 9, hit: 1.6 },
    { kind: 'enrage', name: 'Power Beyond', look: 'storm', below: 0.35, hit: 1.4 },
    { kind: 'call', name: 'Phoenix', look: 'fire', at: [0.8, 0.6, 0.4], type: 'dragonhawk', n: 1 }] },
  // Hyjal Summit's Rage Winterchill.
  winterchill: { zone: 'hyjalsummit', room: true, name: 'Rage Winterchill', base: 'skelmage', escort: 'ghoul', def: { hp: 2350, damage: 39, radius: 1.1, reach: 3, windup: 1.15, speed: 3, ranged: { shot: 'waterbolt', speed: 12, range: 6 } }, moves: [
    { kind: 'nova', name: 'Death & Decay', look: 'venom', every: 13, time: 2.2, radius: 7, hit: 1.5 },
    { kind: 'nova', name: 'Frost Nova', look: 'frost', every: 9, time: 1.5, radius: 5.5, hit: 1.3 },
    { kind: 'bolt', name: 'Icebolt', look: 'frost', every: 7, time: 1.5, hit: 1.6, shot: 'waterbolt', speed: 13 },
    { kind: 'call', name: 'The First Wave', look: 'storm', at: [0.7, 0.4], type: 'ghoul', n: 4 }] },
  // Hyjal Summit's Anetheron.
  anetheron: { zone: 'hyjalsummit', room: true, name: 'Anetheron', base: 'dreadlord', escort: 'abomination', def: { hp: 2450, damage: 41, radius: 1, reach: 2.8, windup: 1.1, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Carrion Swarm', look: 'venom', every: 9, time: 1.5, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Sleep', look: 'storm', every: 15, time: 2.2, radius: 7, hit: 1.1 },
    { kind: 'enrage', name: 'Vampiric Aura', look: 'blood', below: 0.4, hit: 1.35 },
    { kind: 'call', name: 'Towering Infernal', look: 'fire', at: [0.75, 0.5, 0.25], type: 'infernal', n: 1 }] },
  // Hyjal Summit's Kaz'rogal.
  kazrogal: { zone: 'hyjalsummit', room: true, name: 'Kaz\'rogal', base: 'felguard', escort: 'felhound', def: { hp: 2550, damage: 43, radius: 1.3, reach: 3.8, windup: 1.2, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, idle: 'Idle', moves: [
    { kind: 'nova', name: 'Malevolent Cleave', look: 'blood', every: 7, time: 1.2, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 12, time: 1.6, radius: 6.5, hit: 1.2 },
    { kind: 'nova', name: 'Mark of Kaz\'rogal', look: 'storm', every: 16, time: 2.6, radius: 8, hit: 1.6 }] },
  // Hyjal Summit's Azgalor.
  azgalor: { zone: 'hyjalsummit', room: true, name: 'Azgalor', base: 'fleshbeast', escort: 'infernal', def: { hp: 2700, damage: 43, radius: 2.2, reach: 4.6, windup: 1.3, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Rain of Fire', look: 'fire', every: 9, time: 1.9, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Howl of Azgalor', look: 'storm', every: 15, time: 1.8, radius: 8, hit: 1.2 },
    { kind: 'nova', name: 'Cleave', look: 'blood', every: 7, time: 1.2, radius: 5.4, hit: 1.5 },
    { kind: 'call', name: 'Doom', look: 'storm', at: [0.7, 0.4], type: 'doomguard', n: 1 }] },
  // Hyjal Summit's Archimonde.
  archimonde: { zone: 'hyjalsummit', name: 'Archimonde', base: 'giant', escort: 'doomguard', def: { hp: 3400, damage: 45, radius: 1.9, reach: 4.6, windup: 1.35, speed: 3.1, clipAttack: '2H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Finger of Death', look: 'venom', every: 13, time: 2.2, radius: 6.5, hit: 1.9 },
    { kind: 'nova', name: 'Air Burst', look: 'storm', every: 10, time: 1.6, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Doomfire', look: 'fire', every: 7, time: 1.6, radius: 5, hit: 1.4 },
    { kind: 'nova', name: 'Fear', look: 'storm', every: 17, time: 2, radius: 8.5, hit: 1.1 },
    { kind: 'call', name: 'The Burning Legion', look: 'fire', at: [0.8, 0.55, 0.3], type: 'doomguard', n: 1 }] },
  // Black Temple's High Warlord Naj'entus.
  najentus: { zone: 'blacktemple', room: true, name: 'High Warlord Naj\'entus', base: 'naga', escort: 'naga', def: { hp: 2450, damage: 41, radius: 1, reach: 2.6, windup: 1.15, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Impaling Spine', look: 'blood', every: 8, time: 1.5, hit: 1.6, shot: 'waterbolt', speed: 14 },
    { kind: 'nova', name: 'Needle Spine', look: 'venom', every: 11, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'nova', name: 'Tidal Burst', look: 'frost', every: 17, time: 2.6, radius: 8.5, hit: 1.6 }] },
  // Black Temple's Supremus.
  supremus: { zone: 'blacktemple', room: true, name: 'Supremus', base: 'infernal', escort: 'felorc', def: { hp: 2700, damage: 43, radius: 2.1, reach: 4.6, windup: 1.3, speed: 2.8 }, moves: [
    { kind: 'nova', name: 'Hateful Strike', look: 'earth', every: 7, time: 1.2, radius: 5.2, hit: 1.6 },
    { kind: 'nova', name: 'Molten Flame', look: 'fire', every: 10, time: 1.9, radius: 6.5, hit: 1.4 },
    { kind: 'charge', name: 'Fixated', look: 'earth', every: 14, time: 1.1, from: 5, hit: 1.6 },
    { kind: 'nova', name: 'Volcano', look: 'fire', every: 16, time: 2.4, radius: 8, hit: 1.5 }] },
  // Black Temple's Shade of Akama.
  shadeakama: { zone: 'blacktemple', room: true, name: 'Shade of Akama', base: 'broken', escort: 'broken', def: { hp: 2400, damage: 40, radius: 0.7, reach: 2.2, windup: 1, speed: 3.8, clipAttack: 'Dualwield_Melee_Attack_Slice' }, moves: [
    { kind: 'nova', name: 'Shadow Cleave', look: 'storm', every: 8, time: 1.2, radius: 5, hit: 1.5 },
    { kind: 'nova', name: 'Broken Bonds', look: 'storm', every: 13, time: 1.8, radius: 6.5, hit: 1.3 },
    { kind: 'call', name: 'Ashtongue Defenders', look: 'earth', at: [0.75, 0.5, 0.25], type: 'broken', n: 2 }] },
  // Black Temple's Teron Gorefiend.
  teron: { zone: 'blacktemple', room: true, name: 'Teron Gorefiend', base: 'naxxknight', escort: 'warhound', def: { hp: 2550, damage: 42, radius: 0.59, reach: 2.4, windup: 1.1, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Crushing Shadows', look: 'storm', every: 9, time: 1.5, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Incinerate', look: 'fire', every: 12, time: 1.6, radius: 5.5, hit: 1.4 },
    { kind: 'nova', name: 'Shadow of Death', look: 'storm', every: 18, time: 2.8, radius: 8.5, hit: 1.8 },
    { kind: 'call', name: 'Shadowy Constructs', look: 'storm', at: [0.7, 0.4], type: 'banshee', n: 3 }] },
  // Black Temple's Gurtogg Bloodboil.
  gurtogg: { zone: 'blacktemple', room: true, name: 'Gurtogg Bloodboil', base: 'felorc', escort: 'felorc', def: { hp: 2700, damage: 44, radius: 0.71, reach: 2.7, windup: 1.25, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Bloodboil', look: 'blood', every: 11, time: 1.8, radius: 7, hit: 1.4 },
    { kind: 'nova', name: 'Arcing Smash', look: 'blood', every: 7, time: 1.2, radius: 5, hit: 1.5 },
    { kind: 'enrage', name: 'Fel Rage', look: 'fire', below: 0.45, hit: 1.4 }] },
  // Black Temple's Reliquary of Souls.
  reliquary: { zone: 'blacktemple', room: true, name: 'Reliquary of Souls', base: 'deathwatcher', escort: 'banshee', def: { hp: 2650, damage: 42, radius: 1.7, reach: 4, windup: 1.2, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'Aura of Suffering', look: 'blood', every: 10, time: 1.7, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Deaden', look: 'frost', every: 13, time: 1.6, radius: 6, hit: 1.3 },
    { kind: 'nova', name: 'Soul Scream', look: 'storm', every: 17, time: 2.4, radius: 8.5, hit: 1.6 },
    { kind: 'call', name: 'Enslaved Souls', look: 'storm', at: [0.75, 0.5, 0.25], type: 'banshee', n: 3 }] },
  // Black Temple's Mother Shahraz.
  shahraz: { zone: 'blacktemple', room: true, name: 'Mother Shahraz', base: 'shivarra', escort: 'succubus', def: { hp: 2600, damage: 43, radius: 1.1, reach: 3.6, windup: 1.05, speed: 3.6 }, moves: [
    { kind: 'nova', name: 'Saber Lash', look: 'blood', every: 7, time: 1.2, radius: 5, hit: 1.5 },
    { kind: 'nova', name: 'Fatal Attraction', look: 'storm', every: 14, time: 2.2, radius: 7.5, hit: 1.5 },
    { kind: 'bolt', name: 'Sinful Beam', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'enrage', name: 'Frenzy', look: 'blood', below: 0.2, hit: 1.4 }] },
  // Black Temple's Gathios the Shatterer.
  gathios: { zone: 'blacktemple', room: true, name: 'Gathios the Shatterer', base: 'bloodelf', escort: 'bloodelf', def: { hp: 1800, damage: 40, radius: 0.7, reach: 2.3, windup: 1.05, speed: 3.5, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Consecration', look: 'fire', every: 9, time: 1.5, radius: 5.5, hit: 1.4 },
    { kind: 'nova', name: 'Hammer of Justice', look: 'fire', every: 13, time: 1.4, radius: 4.8, hit: 1.5 }] },
  // Black Temple's High Nethermancer Zerevor.
  zerevor: { zone: 'blacktemple', room: true, name: 'High Nethermancer Zerevor', base: 'bloodelfcaster', escort: 'bloodelfcaster', def: { hp: 1600, damage: 39, radius: 0.65, reach: 2.1, windup: 1.05, speed: 3.2, ranged: { shot: 'fireball', speed: 12, range: 6 } }, moves: [
    { kind: 'nova', name: 'Flamestrike', look: 'fire', every: 8, time: 1.7, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Blizzard', look: 'frost', every: 12, time: 2, radius: 6, hit: 1.4 }] },
  // Black Temple's Lady Malande.
  malande: { zone: 'blacktemple', room: true, name: 'Lady Malande', base: 'bloodelfcaster', escort: 'bloodelfcaster', def: { hp: 1600, damage: 38, radius: 0.6, reach: 2.1, windup: 1.05, speed: 3.3, ranged: { shot: 'shadow', speed: 12, range: 6 } }, moves: [
    { kind: 'nova', name: 'Empowered Smite', look: 'fire', every: 8, time: 1.5, radius: 5.2, hit: 1.5 },
    { kind: 'nova', name: 'Circle of Healing', look: 'fire', every: 14, time: 1.8, radius: 6, hit: 1.2 }] },
  // Black Temple's Veras Darkshadow.
  veras: { zone: 'blacktemple', room: true, name: 'Veras Darkshadow', base: 'bloodelf', escort: 'bloodelf', def: { hp: 1700, damage: 40, radius: 0.65, reach: 2.1, windup: 0.9, speed: 4.3, clipAttack: 'Dualwield_Melee_Attack_Slice' }, moves: [
    { kind: 'nova', name: 'Deadly Poison', look: 'venom', every: 9, time: 1.3, radius: 5, hit: 1.5 },
    { kind: 'charge', name: 'Vanish', look: 'storm', every: 12, time: 0.9, from: 5, hit: 1.6 }] },
  // Black Temple's Illidan Stormrage.
  illidan: { zone: 'blacktemple', name: 'Illidan Stormrage', base: 'felguard', escort: 'succubus', def: { hp: 3600, damage: 46, radius: 1.4, reach: 3.9, windup: 1.05, speed: 3.8, clipAttack: 'Dualwield_Melee_Attack_Slice' }, idle: 'Idle', moves: [
    { kind: 'nova', name: 'Shear', look: 'blood', every: 7, time: 1.2, radius: 5.2, hit: 1.5 },
    { kind: 'nova', name: 'Flame Crash', look: 'fire', every: 10, time: 1.7, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Eye Blast', look: 'fire', every: 15, time: 2.4, radius: 8, hit: 1.7 },
    { kind: 'enrage', name: 'The Demon Within', look: 'storm', below: 0.35, hit: 1.4 },
    { kind: 'call', name: 'Flames of Azzinoth', look: 'fire', at: [0.75, 0.5, 0.25], type: 'infernal', n: 1 }] },
  // Zul'Aman's Akil'zon.
  akilzon: { zone: 'zulaman', room: true, name: 'Akil\'zon', base: 'hakkaripriest', escort: 'hakkaripriest', def: { hp: 2300, damage: 39, radius: 0.68, reach: 2.7, windup: 1.1, speed: 3.8, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Gust of Wind', look: 'frost', every: 9, time: 1.4, radius: 5.5, hit: 1.4 },
    { kind: 'bolt', name: 'Call Lightning', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Electrical Storm', look: 'storm', every: 17, time: 2.8, radius: 8.5, hit: 1.7 }] },
  // Zul'Aman's Nalorakk.
  nalorakk: { zone: 'zulaman', room: true, name: 'Nalorakk', base: 'gurubashberserker', escort: 'warbear', def: { hp: 2500, damage: 42, radius: 0.68, reach: 2.8, windup: 1.15, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Surge', look: 'earth', every: 11, time: 1.0, from: 5, hit: 1.6 },
    { kind: 'nova', name: 'Brutal Swipe', look: 'blood', every: 7, time: 1.2, radius: 5, hit: 1.5 },
    { kind: 'enrage', name: 'Shape of the Bear', look: 'earth', below: 0.45, hit: 1.4 }] },
  // Zul'Aman's Jan'alai.
  janalai: { zone: 'zulaman', room: true, name: 'Jan\'alai', base: 'hakkaripriest', escort: 'dragonhawk', def: { hp: 2450, damage: 40, radius: 0.68, reach: 2.7, windup: 1.1, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 7, time: 1.4, hit: 1.5, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Fire Bombs', look: 'fire', every: 14, time: 2.4, radius: 8, hit: 1.6 },
    { kind: 'call', name: 'Hatch the Eggs', look: 'fire', at: [0.75, 0.5, 0.25], type: 'dragonhawk', n: 3 }] },
  // Zul'Aman's Halazzi.
  halazzi: { zone: 'zulaman', room: true, name: 'Halazzi', base: 'gurubashberserker', escort: 'lynx', def: { hp: 2500, damage: 42, radius: 0.68, reach: 2.8, windup: 1, speed: 4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Saber Lash', look: 'blood', every: 7, time: 1.2, radius: 5, hit: 1.5 },
    { kind: 'nova', name: 'Earth Shock', look: 'earth', every: 12, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'call', name: 'Spirit of the Lynx', look: 'storm', at: [0.7, 0.4], type: 'lynx', n: 2 }] },
  // Zul'Aman's Hex Lord Malacrass.
  malacrass: { zone: 'zulaman', room: true, name: 'Hex Lord Malacrass', base: 'hakkaripriest', escort: 'gurubashi', def: { hp: 2600, damage: 41, radius: 0.68, reach: 2.7, windup: 1.1, speed: 3.3, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Spirit Bolts', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'hex', speed: 14 },
    { kind: 'nova', name: 'Siphon Soul', look: 'venom', every: 12, time: 1.8, radius: 6.5, hit: 1.5 },
    { kind: 'nova', name: 'Drain Power', look: 'blood', every: 18, time: 2.4, radius: 8, hit: 1.5 }] },
  // Zul'Aman's Zul'jin.
  zuljin: { zone: 'zulaman', name: 'Zul\'jin', base: 'gurubashberserker', escort: 'gurubashaxe', def: { hp: 3300, damage: 45, radius: 0.68, reach: 2.8, windup: 1.05, speed: 3.8, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Whirlwind', look: 'blood', every: 8, time: 1.3, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Creeping Paralysis', look: 'earth', every: 13, time: 1.8, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Lightning Storm', look: 'storm', every: 17, time: 2.6, radius: 8.5, hit: 1.6 },
    { kind: 'enrage', name: 'Shape of the Dragonhawk', look: 'fire', below: 0.35, hit: 1.4 },
    { kind: 'call', name: 'Feather Vortex', look: 'storm', at: [0.6, 0.3], type: 'lynx', n: 2 }] },
  // the Sunwell's Kalecgos.
  kalecgos: { zone: 'sunwell', room: true, name: 'Kalecgos', base: 'wyrm', escort: 'bloodelf', def: { hp: 2700, damage: 42, radius: 1.7, reach: 4.2, windup: 1.3, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Frost Breath', look: 'frost', every: 7, time: 1.5, hit: 1.5, shot: 'waterbolt', speed: 14 },
    { kind: 'nova', name: 'Arcane Buffet', look: 'storm', every: 11, time: 1.6, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Tail Lash', look: 'frost', every: 15, time: 1.8, radius: 7.5, hit: 1.5 }] },
  // the Sunwell's Sathrovarr the Corruptor.
  sathrovarr: { zone: 'sunwell', room: true, name: 'Sathrovarr the Corruptor', base: 'dreadlord', escort: 'homunculus', def: { hp: 2550, damage: 42, radius: 1.45, reach: 4.1, windup: 1.1, speed: 3.5, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Curse of Boundless Agony', look: 'venom', every: 9, time: 1.6, radius: 6, hit: 1.4 },
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 6, time: 1.3, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Corrupting Strike', look: 'storm', every: 14, time: 1.8, radius: 7, hit: 1.6 }] },
  // the Sunwell's Brutallus.
  brutallus: { zone: 'sunwell', room: true, name: 'Brutallus', base: 'fleshbeast', escort: 'doomfire', def: { hp: 2900, damage: 46, radius: 2, reach: 4.5, windup: 1.25, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Meteor Slash', look: 'fire', every: 7, time: 1.3, radius: 5.5, hit: 1.6 },
    { kind: 'nova', name: 'Burn', look: 'fire', every: 12, time: 1.7, radius: 7, hit: 1.4 },
    { kind: 'charge', name: 'Stomp', look: 'earth', every: 15, time: 1.1, from: 5, hit: 1.6 }] },
  // the Sunwell's Felmyst.
  felmyst: { zone: 'sunwell', room: true, name: 'Felmyst', base: 'frostwyrm', escort: 'minion', def: { hp: 2850, damage: 43, radius: 2.2, reach: 4.8, windup: 1.3, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Gas Nova', look: 'venom', every: 9, time: 1.8, radius: 7, hit: 1.4 },
    { kind: 'nova', name: 'Fog of Corruption', look: 'venom', every: 16, time: 2.8, radius: 9, hit: 1.7 },
    { kind: 'call', name: 'Unyielding Dead', look: 'venom', at: [0.75, 0.5, 0.25], type: 'minion', n: 4 }] },
  // the Sunwell's Grand Warlock Alythess.
  alythess: { zone: 'sunwell', room: true, name: 'Grand Warlock Alythess', base: 'bloodelfcaster', escort: 'eredar', def: { hp: 2100, damage: 41, radius: 0.85, reach: 2.6, windup: 1.05, speed: 3.3, ranged: { shot: 'fireball', speed: 12, range: 6 }, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Conflagration', look: 'fire', every: 9, time: 1.7, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Blaze', look: 'fire', every: 13, time: 1.9, radius: 6, hit: 1.4 }] },
  // the Sunwell's Lady Sacrolash.
  sacrolash: { zone: 'sunwell', room: true, name: 'Lady Sacrolash', base: 'bloodelf', escort: 'shivarra', def: { hp: 2100, damage: 42, radius: 0.85, reach: 2.8, windup: 0.95, speed: 4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Shadow Nova', look: 'storm', every: 9, time: 1.5, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Confounding Blow', look: 'storm', every: 14, time: 1.6, radius: 5, hit: 1.5 }] },
  // the Sunwell's M'uru.
  muru: { zone: 'sunwell', room: true, name: 'M\'uru', base: 'deathwatcher', escort: 'voidwraith', def: { hp: 2600, damage: 42, radius: 1.7, reach: 4, windup: 1.25, speed: 2.6 }, moves: [
    { kind: 'nova', name: 'Negative Energy', look: 'storm', every: 8, time: 1.5, radius: 6.5, hit: 1.4 },
    { kind: 'nova', name: 'Darkness', look: 'storm', every: 15, time: 2.4, radius: 8, hit: 1.6 },
    { kind: 'call', name: 'Void Sentinels', look: 'storm', at: [0.75, 0.5, 0.25], type: 'voidwraith', n: 2 }] },
  // the Sunwell's Entropius.
  entropius: { zone: 'sunwell', room: true, name: 'Entropius', base: 'voidwraith', escort: 'voidwraith', def: { hp: 2600, damage: 44, radius: 1.5, reach: 4, windup: 1.15, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Singularity', look: 'storm', every: 10, time: 2, radius: 7.5, hit: 1.6 },
    { kind: 'bolt', name: 'Negative Energy', look: 'storm', every: 6, time: 1.3, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'enrage', name: 'Collapse', look: 'storm', below: 0.3, hit: 1.4 }] },
  // the Sunwell's Kil'jaeden.
  kiljaeden: { zone: 'sunwell', name: 'Kil\'jaeden', base: 'eredar', escort: 'homunculus', def: { hp: 3900, damage: 47, radius: 2.2, reach: 4.8, windup: 1.25, speed: 2.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Legion Lightning', look: 'storm', every: 7, time: 1.4, hit: 1.4, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Fire Bloom', look: 'fire', every: 10, time: 1.8, radius: 6.5, hit: 1.5 },
    { kind: 'nova', name: 'Darkness of a Thousand Souls', look: 'storm', every: 20, time: 3.4, radius: 10, hit: 1.9 },
    { kind: 'call', name: 'Hands of the Deceiver', look: 'fire', at: [0.8, 0.5, 0.25], type: 'homunculus', n: 3 }] },
  // the Obsidian Sanctum's Tenebron.
  tenebron: { zone: 'obsidiansanctum', room: true, name: 'Tenebron', base: 'drake', escort: 'whelp', def: { hp: 2350, damage: 40, radius: 1.5, reach: 3.8, windup: 1.2, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Shadow Breath', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Shadow Fissure', look: 'storm', every: 10, time: 1.7, radius: 6, hit: 1.5 },
    { kind: 'call', name: 'Hatch the Clutch', look: 'storm', at: [0.75, 0.5, 0.25], type: 'whelp', n: 3 }] },
  // the Obsidian Sanctum's Shadron.
  shadron: { zone: 'obsidiansanctum', room: true, name: 'Shadron', base: 'drake', escort: 'wyrmkin', def: { hp: 2400, damage: 41, radius: 1.5, reach: 3.8, windup: 1.2, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Shadow Breath', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Gift of Twilight', look: 'storm', every: 14, time: 2.2, radius: 7.5, hit: 1.6 },
    { kind: 'nova', name: 'Shadow Fissure', look: 'storm', every: 9, time: 1.7, radius: 5.5, hit: 1.4 }] },
  // the Obsidian Sanctum's Vesperon.
  vesperon: { zone: 'obsidiansanctum', room: true, name: 'Vesperon', base: 'drake', escort: 'scalebane', def: { hp: 2450, damage: 42, radius: 1.5, reach: 3.8, windup: 1.15, speed: 3.7 }, moves: [
    { kind: 'nova', name: 'Twilight Torment', look: 'storm', every: 11, time: 1.8, radius: 7, hit: 1.6 },
    { kind: 'bolt', name: 'Shadow Breath', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Shadow Fissure', look: 'storm', every: 9, time: 1.7, radius: 5.5, hit: 1.4 }] },
  // the Obsidian Sanctum's Sartharion.
  sartharion: { zone: 'obsidiansanctum', name: 'Sartharion', base: 'wyrm', escort: 'talonguard', def: { hp: 3500, damage: 46, radius: 2.2, reach: 4.8, windup: 1.3, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 6, time: 1.4, hit: 1.5, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Flame Tsunami', look: 'fire', every: 14, time: 2.6, radius: 9.5, hit: 1.7 },
    { kind: 'nova', name: 'Tail Lash', look: 'earth', every: 9, time: 1.5, radius: 6.5, hit: 1.4 },
    { kind: 'enrage', name: 'Berserk', look: 'fire', below: 0.25, hit: 1.35 }] },
  // the Eye of Eternity's Malygos.
  malygos: { zone: 'eyeofeternity', name: 'Malygos', base: 'wyrm', escort: 'powerspark', def: { hp: 3800, damage: 46, radius: 2.3, reach: 5, windup: 1.3, speed: 3.2 }, moves: [
    { kind: 'bolt', name: 'Arcane Breath', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Vortex', look: 'frost', every: 15, time: 2.8, radius: 10, hit: 1.6 },
    { kind: 'nova', name: 'Surge of Power', look: 'storm', every: 10, time: 1.8, radius: 6.5, hit: 1.5 },
    { kind: 'call', name: 'Power Sparks', look: 'storm', at: [0.8, 0.55, 0.3], type: 'powerspark', n: 3 }] },
  // the Vault of Archavon's Koralon the Flame Watcher.
  flamewatcher: { zone: 'archavon', room: true, name: 'Koralon the Flame Watcher', base: 'giant', escort: 'flamerevenant', def: { hp: 2800, damage: 44, radius: 1.9, reach: 4.4, windup: 1.25, speed: 2.8, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Burning Fury', look: 'fire', every: 8, time: 1.5, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Meteor Fists', look: 'fire', every: 13, time: 1.9, radius: 7.5, hit: 1.6 },
    { kind: 'bolt', name: 'Flaming Cinder', look: 'fire', every: 6, time: 1.4, hit: 1.4, shot: 'fireball', speed: 13 }] },
  // the Vault of Archavon's Emalon the Storm Watcher.
  stormwatcher: { zone: 'archavon', room: true, name: 'Emalon the Storm Watcher', base: 'giant', escort: 'stormrevenant', def: { hp: 2750, damage: 43, radius: 1.9, reach: 4.4, windup: 1.25, speed: 2.8, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Lightning Nova', look: 'storm', every: 11, time: 2.2, radius: 8, hit: 1.6 },
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 6, time: 1.3, hit: 1.4, shot: 'lightning', speed: 15 },
    { kind: 'call', name: 'Overcharged Minions', look: 'storm', at: [0.7, 0.4], type: 'stormrevenant', n: 2 }] },
  // the Vault of Archavon's Toravon the Ice Watcher.
  icewatcher: { zone: 'archavon', room: true, name: 'Toravon the Ice Watcher', base: 'giant', escort: 'frostwarder', def: { hp: 2850, damage: 44, radius: 1.9, reach: 4.4, windup: 1.3, speed: 2.7, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Whiteout', look: 'frost', every: 12, time: 2.4, radius: 8.5, hit: 1.6 },
    { kind: 'bolt', name: 'Freezing Ground', look: 'frost', every: 7, time: 1.4, hit: 1.4, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Frozen Mallet', look: 'frost', every: 9, time: 1.5, radius: 5.5, hit: 1.5 }] },
  // the Vault of Archavon's Archavon the Stone Watcher.
  stonewatcher: { zone: 'archavon', name: 'Archavon the Stone Watcher', base: 'giant', escort: 'stonerevenant', def: { hp: 3500, damage: 46, radius: 2, reach: 4.5, windup: 1.35, speed: 2.8, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Crushing Leap', look: 'earth', every: 11, time: 1.1, from: 6, hit: 1.6 },
    { kind: 'nova', name: 'Stomp', look: 'earth', every: 9, time: 1.6, radius: 7, hit: 1.5 },
    { kind: 'bolt', name: 'Rock Shards', look: 'earth', every: 6, time: 1.4, hit: 1.4, shot: 'rock', speed: 14 },
    { kind: 'enrage', name: 'Berserk', look: 'earth', below: 0.25, hit: 1.35 }] },
  // the Ruby Sanctum's Saviana Ragefire.
  saviana: { zone: 'rubysanctum', room: true, name: 'Saviana Ragefire', base: 'drake', escort: 'wyrmkin', def: { hp: 2550, damage: 43, radius: 1.5, reach: 3.8, windup: 1.15, speed: 3.7 }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 6, time: 1.4, hit: 1.5, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Conflagration', look: 'fire', every: 13, time: 2.2, radius: 8, hit: 1.6 },
    { kind: 'enrage', name: 'Enrage', look: 'fire', below: 0.35, hit: 1.35 }] },
  // the Ruby Sanctum's Baltharus the Warborn.
  baltharus: { zone: 'rubysanctum', room: true, name: 'Baltharus the Warborn', base: 'drakonid', escort: 'talonguard', idle: 'Idle', def: { hp: 2600, damage: 44, radius: 1, reach: 2.7, windup: 1.05, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Blade Tempest', look: 'blood', every: 9, time: 1.4, radius: 6, hit: 1.5 },
    { kind: 'nova', name: 'Repelling Wave', look: 'storm', every: 14, time: 1.8, radius: 7.5, hit: 1.3 },
    { kind: 'charge', name: 'Cleave', look: 'earth', every: 11, time: 1.0, from: 5, hit: 1.5 }] },
  // the Ruby Sanctum's General Zarithrian.
  zarithrian: { zone: 'rubysanctum', room: true, name: 'General Zarithrian', base: 'dragonspawn', escort: 'talonwing', def: { hp: 2650, damage: 44, radius: 1.5, reach: 3.8, windup: 1.15, speed: 3.3 }, moves: [
    { kind: 'nova', name: 'Cleave Armor', look: 'blood', every: 8, time: 1.4, radius: 5.5, hit: 1.5 },
    { kind: 'nova', name: 'Intimidating Roar', look: 'earth', every: 15, time: 2, radius: 8, hit: 1.3 },
    { kind: 'call', name: 'Onyx Flamecallers', look: 'fire', at: [0.75, 0.5, 0.25], type: 'wyrmkin', n: 2 }] },
  // the Ruby Sanctum's Halion.
  halion: { zone: 'rubysanctum', name: 'Halion', base: 'wyrm', escort: 'talonguard', def: { hp: 3850, damage: 47, radius: 2.3, reach: 5, windup: 1.3, speed: 3.1 }, moves: [
    { kind: 'bolt', name: 'Dark Breath', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Meteor Strike', look: 'fire', every: 13, time: 2.4, radius: 8.5, hit: 1.7 },
    { kind: 'nova', name: 'Twilight Cutter', look: 'storm', every: 17, time: 3, radius: 10, hit: 1.7 },
    { kind: 'nova', name: 'Tail Lash', look: 'earth', every: 9, time: 1.5, radius: 6.5, hit: 1.4 }] },
  // Ulduar's Flame Leviathan.
  leviathan: { zone: 'ulduar', room: true, name: 'Flame Leviathan', base: 'protodrake', escort: 'bomberbot', def: { hp: 2700, damage: 42, radius: 2.2, reach: 4.6, windup: 1.2, speed: 3.4 }, moves: [
    { kind: 'nova', name: 'Flame Vents', look: 'fire', every: 9, time: 1.7, radius: 7.5, hit: 1.5 },
    { kind: 'charge', name: 'Battering Ram', look: 'earth', every: 11, time: 1.1, from: 6, hit: 1.6 },
    { kind: 'bolt', name: 'Missile Barrage', look: 'fire', every: 6, time: 1.4, hit: 1.4, shot: 'fireball', speed: 14 }] },
  // Ulduar's Ignis the Furnace Master.
  ignis: { zone: 'ulduar', room: true, name: 'Ignis the Furnace Master', base: 'giant', escort: 'flamerevenant', def: { hp: 2750, damage: 43, radius: 1.9, reach: 4.4, windup: 1.3, speed: 2.7, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Flame Jets', look: 'fire', every: 10, time: 2.0, radius: 8, hit: 1.5 },
    { kind: 'nova', name: 'Scorch', look: 'fire', every: 7, time: 1.4, radius: 5.5, hit: 1.4 },
    { kind: 'call', name: 'Activate Constructs', look: 'fire', at: [0.75, 0.5, 0.25], type: 'runeconstruct', n: 2 }] },
  // Ulduar's Razorscale.
  razorscale: { zone: 'ulduar', room: true, name: 'Razorscale', base: 'protodrake', escort: 'irondwarf', def: { hp: 2700, damage: 43, radius: 1.7, reach: 4, windup: 1.15, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Flame Breath', look: 'fire', every: 6, time: 1.4, hit: 1.5, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Devouring Flame', look: 'fire', every: 11, time: 1.9, radius: 7, hit: 1.5 },
    { kind: 'nova', name: 'Wing Buffet', look: 'earth', every: 15, time: 1.6, radius: 8, hit: 1.3 }] },
  // Ulduar's XT-002 Deconstructor.
  xt: { zone: 'ulduar', room: true, name: 'XT-002 Deconstructor', base: 'giant', escort: 'compactbot', def: { hp: 2850, damage: 44, radius: 2.1, reach: 4.6, windup: 1.35, speed: 2.8, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Tympanic Tantrum', look: 'earth', every: 15, time: 2.6, radius: 10, hit: 1.5 },
    { kind: 'bolt', name: 'Gravity Bomb', look: 'storm', every: 7, time: 1.4, hit: 1.4, shot: 'shadow', speed: 11 },
    { kind: 'call', name: 'New Toys', look: 'storm', at: [0.75, 0.5, 0.25], type: 'bomberbot', n: 3 }] },
  // Ulduar's Steelbreaker.
  steelbreaker: { zone: 'ulduar', room: true, name: 'Steelbreaker', base: 'giant', escort: 'ironvrykul', def: { hp: 2600, damage: 43, radius: 1.7, reach: 4.2, windup: 1.25, speed: 2.9, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'High Voltage', look: 'storm', every: 8, time: 1.6, radius: 6.5, hit: 1.4 },
    { kind: 'charge', name: 'Fusion Punch', look: 'storm', every: 10, time: 1.0, from: 5, hit: 1.7 },
    { kind: 'nova', name: 'Static Disruption', look: 'storm', every: 14, time: 2.0, radius: 8, hit: 1.4 }] },
  // Ulduar's Runemaster Molgeim.
  molgeim: { zone: 'ulduar', room: true, name: 'Runemaster Molgeim', base: 'ironvrykul', escort: 'runeconstruct', def: { hp: 2450, damage: 41, radius: 1, reach: 2.9, windup: 1.1, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Rune of Death', look: 'venom', every: 10, time: 1.9, radius: 7, hit: 1.6 },
    { kind: 'call', name: 'Rune of Summoning', look: 'storm', at: [0.7, 0.4], type: 'powerspark', n: 3 },
    { kind: 'nova', name: 'Shield of Runes', look: 'storm', every: 15, time: 1.7, radius: 6, hit: 1.3 }] },
  // Ulduar's Stormcaller Brundir.
  brundir: { zone: 'ulduar', room: true, name: 'Stormcaller Brundir', base: 'irondwarf', escort: 'irondwarf', def: { hp: 2350, damage: 40, radius: 0.64, reach: 2.1, windup: 1.05, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Overload', look: 'storm', every: 12, time: 2.4, radius: 8.5, hit: 1.7 },
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 5, time: 1.4, hit: 1.4, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Lightning Whirl', look: 'storm', every: 9, time: 1.5, radius: 6, hit: 1.4 }] },
  // Ulduar's Kologarn.
  kologarn: { zone: 'ulduar', room: true, name: 'Kologarn', base: 'giant', escort: 'stonerevenant', def: { hp: 2900, damage: 45, radius: 2.4, reach: 5.4, windup: 1.4, speed: 0, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Shockwave', look: 'earth', every: 12, time: 2.2, radius: 9, hit: 1.5 },
    { kind: 'bolt', name: 'Focused Eyebeam', look: 'frost', every: 5, time: 1.4, hit: 1.4, shot: 'lightning', speed: 16 },
    { kind: 'bolt', name: 'Stone Rubble', look: 'earth', every: 8, time: 1.4, hit: 1.5, shot: 'rock', speed: 13 }] },
  // Ulduar's Auriaya.
  auriaya: { zone: 'ulduar', room: true, name: 'Auriaya', base: 'vrykulmaiden', escort: 'panther', def: { hp: 2700, damage: 42, radius: 1.3, reach: 3.6, windup: 1.05, speed: 3.9, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Terrifying Screech', look: 'storm', every: 15, time: 2.0, radius: 9, hit: 1.3 },
    { kind: 'nova', name: 'Sonic Screech', look: 'storm', every: 8, time: 1.6, radius: 6.5, hit: 1.5 },
    { kind: 'call', name: 'Guardian Swarm', look: 'storm', at: [0.8, 0.5, 0.25], type: 'panther', n: 3 }] },
  // Ulduar's Hodir.
  hodir: { zone: 'ulduar', room: true, name: 'Hodir', base: 'giant', escort: 'iceelemental', def: { hp: 2850, damage: 44, radius: 2, reach: 4.6, windup: 1.35, speed: 2.7, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Flash Freeze', look: 'frost', every: 16, time: 3.0, radius: 10, hit: 1.7 },
    { kind: 'bolt', name: 'Icicle', look: 'frost', every: 5, time: 1.4, hit: 1.4, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Frozen Blows', look: 'frost', every: 9, time: 1.5, radius: 6, hit: 1.5 }] },
  // Ulduar's Thorim.
  thorim: { zone: 'ulduar', room: true, name: 'Thorim', base: 'giant', escort: 'ironvrykul', def: { hp: 2900, damage: 45, radius: 1.9, reach: 4.6, windup: 1.2, speed: 3.1, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Chain Lightning', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Unbalancing Strike', look: 'earth', every: 8, time: 1.4, radius: 5.5, hit: 1.6 },
    { kind: 'nova', name: 'Lightning Charge', look: 'storm', every: 14, time: 2.4, radius: 9, hit: 1.6 }] },
  // Ulduar's Freya.
  freya: { zone: 'ulduar', room: true, name: 'Freya', base: 'vrykulmaiden', escort: 'leafent', def: { hp: 2800, damage: 42, radius: 1.4, reach: 4, windup: 1.1, speed: 3.3, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Sunbeam', look: 'fire', every: 6, time: 1.4, hit: 1.4, shot: 'lightning', speed: 14 },
    { kind: 'nova', name: 'Nature\'s Fury', look: 'venom', every: 12, time: 2.2, radius: 8, hit: 1.6 },
    { kind: 'call', name: 'Allies of Nature', look: 'venom', at: [0.8, 0.6, 0.4, 0.2], type: 'lasher', n: 3 }] },
  // Ulduar's Mimiron.
  mimiron: { zone: 'ulduar', room: true, name: 'Mimiron', base: 'protodrake', escort: 'arachnobot', def: { hp: 3000, damage: 45, radius: 2.2, reach: 4.8, windup: 1.25, speed: 3 }, moves: [
    { kind: 'nova', name: 'Shock Blast', look: 'storm', every: 14, time: 2.8, radius: 9.5, hit: 1.8 },
    { kind: 'bolt', name: 'Plasma Blast', look: 'fire', every: 6, time: 1.4, hit: 1.5, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Laser Barrage', look: 'frost', every: 10, time: 2.0, radius: 7.5, hit: 1.5 },
    { kind: 'call', name: 'Assault Bots', look: 'storm', at: [0.7, 0.45, 0.2], type: 'bomberbot', n: 3 }] },
  // Ulduar's General Vezax.
  vezax: { zone: 'ulduar', room: true, name: 'General Vezax', base: 'faceless', escort: 'faceless', def: { hp: 3050, damage: 46, radius: 1.8, reach: 4.4, windup: 1.25, speed: 3, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Shadow Crash', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Surge of Darkness', look: 'blood', every: 12, time: 1.8, radius: 6.5, hit: 1.7 },
    { kind: 'nova', name: 'Searing Flames', look: 'fire', every: 9, time: 2.0, radius: 7.5, hit: 1.4 }] },
  // Ulduar's Algalon the Observer.
  algalon: { zone: 'ulduar', room: true, name: 'Algalon the Observer', base: 'vrykulmaiden', escort: 'constellation', def: { hp: 3500, damage: 46, radius: 1.7, reach: 4.6, windup: 1.2, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Big Bang', look: 'storm', every: 18, time: 3.4, radius: 11, hit: 1.9 },
    { kind: 'bolt', name: 'Cosmic Smash', look: 'storm', every: 6, time: 1.4, hit: 1.6, shot: 'lightning', speed: 12 },
    { kind: 'nova', name: 'Quantum Strike', look: 'frost', every: 8, time: 1.3, radius: 5.5, hit: 1.5 },
    { kind: 'call', name: 'Living Constellations', look: 'storm', at: [0.75, 0.5, 0.25], type: 'constellation', n: 2 }] },
  // Ulduar's Yogg-Saron.
  yoggsaron: { zone: 'ulduar', name: 'Yogg-Saron', base: 'eyetentacle', escort: 'faceless', def: { hp: 3950, damage: 46, radius: 2.6, reach: 5.6, windup: 1.4, speed: 0, ranged: { shot: 'shadow', speed: 12, range: 10 } }, moves: [
    { kind: 'nova', name: 'Lunatic Gaze', look: 'storm', every: 14, time: 2.8, radius: 10, hit: 1.7 },
    { kind: 'bolt', name: 'Death Ray', look: 'venom', every: 7, time: 1.6, hit: 1.4, shot: 'shadow', speed: 13 },
    { kind: 'call', name: 'Crusher Tentacles', look: 'venom', at: [0.8, 0.55, 0.3], type: 'crushtentacle', n: 1 },
    { kind: 'nova', name: 'Deafening Roar', look: 'earth', every: 19, time: 2.4, radius: 7.5, hit: 1.4 }] },
  // the Trial of the Crusader's Gormok the Impaler.
  gormok: { zone: 'trialcrusader', room: true, name: 'Gormok the Impaler', base: 'magnataur', escort: 'snobold', def: { hp: 2750, damage: 43, radius: 1.6, reach: 4.2, windup: 1.2, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Impale', look: 'earth', every: 9, time: 1.0, from: 5, hit: 1.6 },
    { kind: 'nova', name: 'Staggering Stomp', look: 'earth', every: 13, time: 2.0, radius: 8, hit: 1.5 },
    { kind: 'call', name: 'Rising Anger', look: 'earth', at: [0.75, 0.5, 0.25], type: 'snobold', n: 2 }] },
  // the Trial of the Crusader's Dreadscale.
  dreadscale: { zone: 'trialcrusader', room: true, name: 'Dreadscale', base: 'jormungar', escort: 'snobold', def: { hp: 2550, damage: 42, radius: 1.3, reach: 3.8, windup: 1.1, speed: 3 }, moves: [
    { kind: 'nova', name: 'Molten Spew', look: 'fire', every: 9, time: 1.7, radius: 7, hit: 1.5 },
    { kind: 'bolt', name: 'Fire Spit', look: 'fire', every: 5, time: 1.4, hit: 1.4, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Burning Bile', look: 'fire', every: 15, time: 2.2, radius: 8, hit: 1.5 }] },
  // the Trial of the Crusader's Acidmaw.
  acidmaw: { zone: 'trialcrusader', room: true, name: 'Acidmaw', base: 'jormungar', escort: 'snobold', def: { hp: 2550, damage: 42, radius: 1.3, reach: 3.8, windup: 1.1, speed: 3 }, moves: [
    { kind: 'nova', name: 'Acidic Spew', look: 'venom', every: 9, time: 1.7, radius: 7, hit: 1.5 },
    { kind: 'bolt', name: 'Acid Spit', look: 'venom', every: 5, time: 1.4, hit: 1.4, shot: 'hex', speed: 14 },
    { kind: 'nova', name: 'Paralytic Toxin', look: 'venom', every: 15, time: 2.2, radius: 8, hit: 1.5 }] },
  // the Trial of the Crusader's Icehowl.
  icehowl: { zone: 'trialcrusader', room: true, name: 'Icehowl', base: 'giant', escort: 'snobold', def: { hp: 3000, damage: 45, radius: 2, reach: 4.6, windup: 1.3, speed: 3, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Furious Charge', look: 'frost', every: 13, time: 1.8, from: 5, hit: 1.9 },
    { kind: 'nova', name: 'Massive Crash', look: 'frost', every: 17, time: 2.6, radius: 9.5, hit: 1.6 },
    { kind: 'nova', name: 'Arctic Breath', look: 'frost', every: 9, time: 1.6, radius: 7, hit: 1.4 }] },
  // the Trial of the Crusader's Lord Jaraxxus.
  jaraxxus: { zone: 'trialcrusader', room: true, name: 'Lord Jaraxxus', base: 'giant', escort: 'infernal', def: { hp: 3050, damage: 46, radius: 1.7, reach: 4.6, windup: 1.2, speed: 3.1, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Fel Fireball', look: 'venom', every: 6, time: 1.4, hit: 1.5, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Legion Flame', look: 'fire', every: 11, time: 2.0, radius: 8, hit: 1.6 },
    { kind: 'call', name: 'Infernal Eruption', look: 'fire', at: [0.7, 0.35], type: 'infernal', n: 1 },
    { kind: 'nova', name: 'Fel Lightning', look: 'storm', every: 8, time: 1.5, radius: 6.5, hit: 1.4 }] },
  // the Trial of the Crusader's Gorgrim Shadowcleave, of the Horde's champions.
  gorgrim: { zone: 'trialcrusader', room: true, name: 'Gorgrim Shadowcleave', base: 'giant', escort: 'champwarrior', def: { hp: 2700, damage: 45, radius: 0.71, reach: 2.6, windup: 1, speed: 3.9, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Death Grip', look: 'frost', every: 8, time: 0.9, from: 5, hit: 1.4 },
    { kind: 'nova', name: 'Icebound Strike', look: 'frost', every: 9, time: 1.5, radius: 6, hit: 1.5 },
    { kind: 'bolt', name: 'Death Coil', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'call', name: 'Champions of the Horde', look: 'blood', at: [0.7, 0.35], type: 'champrogue', n: 1 }] },
  // the Trial of the Crusader's Fjola Lightbane.
  fjola: { zone: 'trialcrusader', room: true, name: 'Fjola Lightbane', base: 'vrykulmaiden', escort: 'champpriest', def: { hp: 2700, damage: 43, radius: 1.25, reach: 4.1, windup: 1.05, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Light Vortex', look: 'fire', every: 6, time: 1.4, hit: 1.4, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Surge of Light', look: 'fire', every: 12, time: 2.2, radius: 8.5, hit: 1.6 },
    { kind: 'nova', name: 'Twin Spike', look: 'frost', every: 8, time: 1.3, radius: 5.5, hit: 1.5 }] },
  // the Trial of the Crusader's Eydis Darkbane.
  eydis: { zone: 'trialcrusader', room: true, name: 'Eydis Darkbane', base: 'vrykulmaiden', escort: 'champrogue', def: { hp: 2700, damage: 43, radius: 1.25, reach: 4.1, windup: 1.05, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Dark Vortex', look: 'storm', every: 6, time: 1.4, hit: 1.4, shot: 'shadow', speed: 15 },
    { kind: 'nova', name: 'Surge of Darkness', look: 'blood', every: 12, time: 2.2, radius: 8.5, hit: 1.6 },
    { kind: 'nova', name: 'Twin Spike', look: 'storm', every: 8, time: 1.3, radius: 5.5, hit: 1.5 }] },
  // the Trial of the Crusader's Anub'arak.
  anubarakk: { zone: 'trialcrusader', name: 'Anub\'arak', base: 'crusher', escort: 'nerubian', def: { hp: 3700, damage: 46, radius: 2, reach: 4.8, windup: 1.25, speed: 3 }, moves: [
    { kind: 'bolt', name: 'Impale', look: 'earth', every: 7, time: 1.4, hit: 1.5, shot: 'rock', speed: 13 },
    { kind: 'nova', name: 'Leeching Swarm', look: 'venom', every: 14, time: 2.6, radius: 9.5, hit: 1.6 },
    { kind: 'nova', name: 'Freezing Slash', look: 'frost', every: 8, time: 1.4, radius: 6, hit: 1.6 },
    { kind: 'call', name: 'Nerubian Burrowers', look: 'earth', at: [0.8, 0.55, 0.3], type: 'scarab', n: 2 }] },
  // Icecrown Citadel's Lord Marrowgar.
  marrowgar: { zone: 'icecrowncitadel', room: true, name: 'Lord Marrowgar', base: 'giant', escort: 'thedamned', def: { hp: 3000, damage: 45, radius: 1.9, reach: 4.6, windup: 1.25, speed: 3.2, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Bone Storm', look: 'earth', every: 16, time: 2.6, radius: 9.5, hit: 1.6 },
    { kind: 'bolt', name: 'Coldflame', look: 'frost', every: 6, time: 1.4, hit: 1.4, shot: 'waterbolt', speed: 13 },
    { kind: 'call', name: 'Bone Spike Graveyard', look: 'earth', at: [0.75, 0.5, 0.25], type: 'thedamned', n: 2 }] },
  // Icecrown Citadel's Lady Deathwhisper.
  deathwhisper: { zone: 'icecrowncitadel', room: true, name: 'Lady Deathwhisper', base: 'giant', escort: 'cultadherent', def: { hp: 2850, damage: 44, radius: 1.2, reach: 3.8, windup: 1.15, speed: 3.1, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Shadow Bolt', look: 'storm', every: 5, time: 1.4, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Death and Decay', look: 'venom', every: 12, time: 2.2, radius: 8.5, hit: 1.6 },
    { kind: 'nova', name: 'Frostbolt Volley', look: 'frost', every: 9, time: 1.8, radius: 7, hit: 1.4 },
    { kind: 'call', name: 'Rise Up, Servants', look: 'storm', at: [0.7, 0.35], type: 'cultzealot', n: 2 }] },
  // Icecrown Citadel's High Overlord Saurfang, on his gunship.
  overlord: { zone: 'icecrowncitadel', room: true, name: 'High Overlord Saurfang', base: 'giant', escort: 'orc', def: { hp: 2900, damage: 45, radius: 0.71, reach: 2.7, windup: 1.05, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'charge', name: 'Cleaving Rush', look: 'earth', every: 9, time: 1.0, from: 5, hit: 1.5 },
    { kind: 'bolt', name: 'Rocket Artillery', look: 'fire', every: 7, time: 1.4, hit: 1.5, shot: 'fireball', speed: 13 },
    { kind: 'nova', name: 'Battle Fury', look: 'fire', every: 12, time: 1.9, radius: 7.5, hit: 1.5 },
    { kind: 'call', name: 'Reavers, Attack!', look: 'blood', at: [0.7, 0.35], type: 'orc', n: 2 }] },
  // Icecrown Citadel's Deathbringer Saurfang.
  saurfang: { zone: 'icecrowncitadel', room: true, name: 'Deathbringer Saurfang', base: 'giant', escort: 'fleshbeast', def: { hp: 3050, damage: 46, radius: 0.71, reach: 2.8, windup: 1.1, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Blood Nova', look: 'blood', every: 9, time: 1.7, radius: 7.5, hit: 1.5 },
    { kind: 'bolt', name: 'Boiling Blood', look: 'blood', every: 6, time: 1.4, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'charge', name: 'Rune of Blood', look: 'blood', every: 12, time: 1.0, from: 5, hit: 1.5 },
    { kind: 'call', name: 'Call Blood Beasts', look: 'blood', at: [0.8, 0.55, 0.3], type: 'fleshbeast', n: 2 }] },
  // Icecrown Citadel's Festergut.
  festergut: { zone: 'icecrowncitadel', room: true, name: 'Festergut', base: 'giant', escort: 'pusthorror', def: { hp: 3050, damage: 45, radius: 1.8, reach: 4.4, windup: 1.25, speed: 2.9, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Pungent Blight', look: 'fire', every: 17, time: 2.8, radius: 9.5, hit: 1.7 },
    { kind: 'nova', name: 'Gaseous Blight', look: 'venom', every: 9, time: 1.7, radius: 7, hit: 1.4 },
    { kind: 'bolt', name: 'Vile Gas', look: 'fire', every: 6, time: 1.4, hit: 1.4, shot: 'hex', speed: 13 }] },
  // Icecrown Citadel's Rotface.
  rotface: { zone: 'icecrowncitadel', room: true, name: 'Rotface', base: 'giant', escort: 'plaguegnome', def: { hp: 3050, damage: 45, radius: 1.8, reach: 4.4, windup: 1.25, speed: 2.9, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Slime Spray', look: 'venom', every: 10, time: 1.8, radius: 7.5, hit: 1.5 },
    { kind: 'bolt', name: 'Mutated Infection', look: 'venom', every: 6, time: 1.4, hit: 1.4, shot: 'hex', speed: 13 },
    { kind: 'nova', name: 'Ooze Flood', look: 'venom', every: 16, time: 2.6, radius: 9, hit: 1.6 },
    { kind: 'call', name: 'Sticky Oozes', look: 'venom', at: [0.7, 0.35], type: 'ooze', n: 2 }] },
  // Icecrown Citadel's Professor Putricide.
  putricide: { zone: 'icecrowncitadel', room: true, name: 'Professor Putricide', base: 'giant', escort: 'plaguegnome', def: { hp: 3150, damage: 46, radius: 0.59, reach: 2.6, windup: 1.1, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Malleable Goo', look: 'venom', every: 5, time: 1.4, hit: 1.5, shot: 'hex', speed: 13 },
    { kind: 'nova', name: 'Choking Gas Bomb', look: 'fire', every: 11, time: 2.0, radius: 8, hit: 1.6 },
    { kind: 'nova', name: 'Slime Puddle', look: 'venom', every: 8, time: 1.6, radius: 6.5, hit: 1.4 },
    { kind: 'call', name: 'Unstable Experiment', look: 'venom', at: [0.8, 0.55, 0.3], type: 'ooze', n: 2 }] },
  // Icecrown Citadel's Prince Valanar.
  valanar: { zone: 'icecrowncitadel', room: true, name: 'Prince Valanar', base: 'giant', escort: 'bloodknight', def: { hp: 2750, damage: 43, radius: 1, reach: 3.6, windup: 1.05, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Kinetic Bomb', look: 'earth', every: 6, time: 1.4, hit: 1.5, shot: 'lightning', speed: 13 },
    { kind: 'nova', name: 'Empowered Shock Vortex', look: 'storm', every: 12, time: 2.2, radius: 8.5, hit: 1.6 },
    { kind: 'charge', name: 'Invocation of Blood', look: 'blood', every: 10, time: 1.0, from: 5, hit: 1.4 }] },
  // Icecrown Citadel's Prince Keleseth.
  keleseth: { zone: 'icecrowncitadel', room: true, name: 'Prince Keleseth', base: 'giant', escort: 'darkmage', def: { hp: 2650, damage: 43, radius: 1, reach: 3.6, windup: 1.05, speed: 3.3, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Shadow Lance', look: 'storm', every: 5, time: 1.4, hit: 1.4, shot: 'shadow', speed: 15 },
    { kind: 'nova', name: 'Shadow Resonance', look: 'storm', every: 11, time: 2.0, radius: 8, hit: 1.5 },
    { kind: 'bolt', name: 'Dark Nucleus', look: 'storm', every: 9, time: 1.4, hit: 1.6, shot: 'shadow', speed: 8 }] },
  // Icecrown Citadel's Prince Taldaram.
  taldaram: { zone: 'icecrowncitadel', room: true, name: 'Prince Taldaram', base: 'giant', escort: 'tactician', def: { hp: 2700, damage: 43, radius: 1, reach: 3.6, windup: 1.05, speed: 3.6, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'bolt', name: 'Conjure Flame', look: 'fire', every: 5, time: 1.4, hit: 1.4, shot: 'fireball', speed: 14 },
    { kind: 'nova', name: 'Glittering Sparks', look: 'fire', every: 9, time: 1.7, radius: 7, hit: 1.5 },
    { kind: 'charge', name: 'Vampire\'s Step', look: 'blood', every: 11, time: 1.0, from: 5, hit: 1.4 }] },
  // Icecrown Citadel's Blood-Queen Lana'thel.
  lanathel: { zone: 'icecrowncitadel', room: true, name: 'Blood-Queen Lana\'thel', base: 'giant', escort: 'darkmage', def: { hp: 3200, damage: 46, radius: 1.2, reach: 3.9, windup: 1.1, speed: 3.5, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Bloodbolt Whirl', look: 'blood', every: 15, time: 2.6, radius: 9.5, hit: 1.6 },
    { kind: 'bolt', name: 'Twilight Bloodbolt', look: 'blood', every: 5, time: 1.4, hit: 1.4, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Swarming Shadows', look: 'storm', every: 10, time: 1.8, radius: 7, hit: 1.5 },
    { kind: 'charge', name: 'Vampiric Bite', look: 'blood', every: 12, time: 1.0, from: 5, hit: 1.5 }] },
  // Icecrown Citadel's Sister Svalna.
  svalna: { zone: 'icecrowncitadel', room: true, name: 'Sister Svalna', base: 'valkyr', escort: 'ymirjar', def: { hp: 2750, damage: 43, radius: 1.2, reach: 4.1, windup: 1.1, speed: 3.6 }, moves: [
    { kind: 'bolt', name: 'Impaling Spear', look: 'frost', every: 6, time: 1.4, hit: 1.5, shot: 'waterbolt', speed: 15 },
    { kind: 'nova', name: 'Caress of Death', look: 'frost', every: 11, time: 2.0, radius: 8, hit: 1.6 },
    { kind: 'call', name: 'Rise, Champions', look: 'frost', at: [0.65, 0.3], type: 'ymirjar', n: 2 }] },
  // Icecrown Citadel's Sindragosa.
  sindragosa: { zone: 'icecrowncitadel', room: true, name: 'Sindragosa', base: 'wyrm', escort: 'bonewhelp', def: { hp: 3500, damage: 47, radius: 2.3, reach: 5, windup: 1.3, speed: 3.2 }, moves: [
    { kind: 'nova', name: 'Frost Breath', look: 'frost', every: 8, time: 1.7, radius: 7.5, hit: 1.5 },
    { kind: 'nova', name: 'Blistering Cold', look: 'frost', every: 17, time: 2.8, radius: 9.5, hit: 1.7 },
    { kind: 'bolt', name: 'Ice Tomb', look: 'frost', every: 6, time: 1.4, hit: 1.5, shot: 'waterbolt', speed: 13 },
    { kind: 'call', name: 'Frostwing Brood', look: 'frost', at: [0.7, 0.35], type: 'bonewhelp', n: 3 }] },
  // Icecrown Citadel's Lich King, on the Frozen Throne.
  lichking: { zone: 'icecrowncitadel', name: 'The Lich King', base: 'giant', escort: 'valkyr', def: { hp: 4200, damage: 48, radius: 0.6, reach: 2.7, windup: 1.15, speed: 3.4, clipAttack: '1H_Melee_Attack_Chop' }, moves: [
    { kind: 'nova', name: 'Remorseless Winter', look: 'frost', every: 17, time: 2.8, radius: 8, hit: 1.7 },
    { kind: 'bolt', name: 'Soul Reaper', look: 'storm', every: 6, time: 1.4, hit: 1.5, shot: 'shadow', speed: 14 },
    { kind: 'nova', name: 'Defile', look: 'storm', every: 13, time: 2.1, radius: 6, hit: 1.6 },
    { kind: 'call', name: 'Summon Val\'kyr', look: 'frost', at: [0.75, 0.5, 0.25], type: 'valkyr', n: 1 }] },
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
export const LEADER_MOVES: GuardianMove[] = [{ kind: 'blow', name: 'Crushing Blow', look: 'blood', every: 9, time: 2.2, reach: 2.4, hit: 3 }];
/** An enemy's own signature moves, if it has any. */
export const movesFor = (e: { type: EnemyType; lead?: true; rare?: string; rival?: Rival }): GuardianMove[] | undefined => (e.rare ? rareMoves(e.type) : undefined) ?? (e.lead ? LEADER_MOVES : e.rival && isRival(e.type) ? rivalMoves(e.type, e.rival.race) : movesOf(e.type));
export const movesOf = (t: EnemyType): GuardianMove[] | undefined => guardianOf(t)?.moves ?? OLD_BOSSES[t];
/** A zone's guardian, if he's built. */
export const guardianIn = (k: string): GuardianId | undefined => GUARDIAN_IDS.find(g => GUARDIANS[g].zone === k && !GUARDIANS[g].room);
