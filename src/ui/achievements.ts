// Achievements, worth points (Steve 2026-12-24), each character's own (Steve 2026-12-26: "New characters shouldn't have any
// achievements"), kept in its stats (`laststand-stats`). Companions and mounts found are used by every character, but count
// for one only once it has found one itself (`progress`, stats.ts). The
// Achievements screen (Character → Achievements) shows them by category; tapping one not yet earned shows how far along it is.
// Each reads its progress from the lifetime stats (src/ui/stats.ts) or the character, so what was counted before one came in
// counts towards it. The lists of zones, dungeons, raids, bosses, rare elites and foes are made from the game's own data: a
// new zone has its achievements by being there.
// Each asks for real progress (Steve 2026-12-27, having them held against WoW's: "Make all the cuts"): no first of a count, no
// single zone boss or lesser raid boss, no hundred of one family. A new one should take hours, or be one of WoW's own.
import { GARRISON, GARRISON_TYPES, isGarrison, sideHeld } from '../engine/garrison';
import { isRival, RIVAL_TYPES } from '../engine/rivals';
import { GUARDIANS, GUARDIAN_IDS, guardianIn, metBy, type GuardianId } from '../engine/guardians';
import { EXALTED, REP_MAX, pointsWith, repOf, repsOf, standingWith, inWords, type RepId } from '../engine/reputation';
import type { Recent } from '../engine/types';
import { SHARED, REPUTATION, RIVAL, BAG, ENEMY_NAMES, VARIANTS, ZONE_LEVEL, type EnemyType } from '../engine/tuning';
import { ZONES, type ZoneKind } from '../engine/world';
import { ROAD, roadOf, stepOf, stepTier } from '../engine/rifts';
import { MAPS, WORLD_AT, hasQuests, isRift, mapOf } from '../engine/maps';
import { offLimits, questsFor } from '../engine/maps/pact';
import { WAKING, barred } from '../engine/risen';
import type { Faction } from '../engine/sides';
import { FAR, type FarZone } from '../engine/maps/continents';
import { BIOME_LABEL } from '../engine/names';
import { ZONE_RARES, rareType } from '../engine/rares';
import { ZONE_VILLAINS, villainsIn } from '../engine/villains';
import { MAX_LEVEL } from '../engine/talents';
import { COMPANIONS, COMPANION_IDS, type CompanionId } from '../engine/companions';
import { FOR_SALE, KIND_ORDER, MOUNT_IDS, mayHave, mountDef, mountsFor, type MountId } from '../engine/mounts';
import { ARMOUR_SLOTS, CLASSES, CLASS_NAMES, SLOT_NAMES, TIER_NAMES, hasSet, setTier, tiersOf, type ClassId, type GearSlot, type Item, type SetTier } from '../engine/loot';
import type { Stats } from './stats';

/** What an achievement's progress is read from: the character's stats and the account's, its level and what it has. */
export interface Progress {
  stats: Stats; account?: Stats; level: number; worn: Partial<Record<GearSlot, Item | null>>;
  bags?: number; rides?: boolean; swiftRides?: boolean; looks?: string[]; pets?: CompanionId[]; mounts?: MountId[]; cls?: ClassId; side?: Faction; reps?: Recent['reps'];
}
export type CategoryId = 'character' | 'exploration' | 'quests' | 'bosses' | 'villains' | 'rares' | 'rifts' | 'slayer' | 'combat' | 'loot' | 'collections';
/** One of the things an achievement asks for all of. */
export interface Part { name: string; done: boolean }
export interface Achievement {
  id: string; cat: CategoryId; name: string; line: string; goal: number; have: (p: Progress) => number;
  points?: number; // (10 if not said, as WoW's)
  cls?: ClassId; // only this class's to earn
  parts?: (p: Progress) => Part[]; // each thing it asks for, shown ticked or not
}

export const CATEGORIES: { id: CategoryId; name: string; icon: string }[] = [
  { id: 'character', name: 'Character', icon: 'head' },
  { id: 'exploration', name: 'Exploration', icon: 'map' },
  { id: 'quests', name: 'Quests', icon: 'waypoint' },
  { id: 'bosses', name: 'Bosses', icon: 'skull' },
  { id: 'villains', name: 'Villains', icon: 'strike' },
  { id: 'rares', name: 'Rare Elites', icon: 'execute' },
  { id: 'rifts', name: 'Dungeons and Raids', icon: 'orb' },
  { id: 'slayer', name: 'Slayer', icon: 'weapon' },
  { id: 'combat', name: 'Combat', icon: 'heroic' },
  { id: 'loot', name: 'Loot', icon: 'chest' },
  { id: 'collections', name: 'Collections', icon: 'riding' },
];

/** The mob families (every enemy that isn't a boss is in exactly one; checked by the tests). */
export const FAMILIES: { id: string; plural: string; types: EnemyType[] }[] = [
  { id: 'beasts', plural: 'beasts', types: ['rhinocalf', 'mammothcalf', 'tuskcalf', 'bearcub', 'havenhorse', 'lynx', 'warbear', 'fenray', 'underbat', 'warhound', 'ram', 'eagle', 'corehound', 'warboar', 'dragonhawk', 'ravager', 'helboar', 'clefthoof', 'talbuk', 'elekk', 'windroc', 'warpstalker', 'netherray', 'sporebat', 'marshstrider', 'rockflayer', 'hydra', 'mammoth', 'rhino', 'shoveltusk', 'jormungar', 'threshadon', 'scarab', 'wyvern', 'sailback', 'plaguehound', 'grub', 'grubdevourer', 'gorilla', 'silverback', 'hyena', 'chimaera', 'owl', 'kodo', 'thunderlizard', 'wolf', 'canyonwolf', 'silvermane', 'stag', 'zhevra', 'giraffe', 'firehound', 'borer', 'boar', 'plagueboar', 'plaguebear', 'strider', 'raptor', 'bear', 'panther', 'gryphon', 'tiger', 'lion', 'lioness', 'hippogryph', 'worg', 'scorpid', 'snake', 'serpent', 'crab', 'turtle', 'crocolisk', 'basilisk', 'vulture', 'roc', 'bat', 'nightwing', 'windserpent', 'sonofhakkar', 'skycoil', 'frostsaber'] },
  { id: 'vermin', plural: 'vermin', types: ['moth', 'sapphirewasp'] },
  { id: 'goblinoids', plural: 'goblins and kobolds', types: ['goblin', 'shredder', 'hobgoblin', 'goblincaster', 'kobold', 'rockcaller'] },
  { id: 'outlaws', plural: 'bandits, raiders, tribesmen and centaurs', types: ['bandit', 'woodbandit', 'banditmage', 'orc', 'orccaster', 'centaur', 'centaurcaster', 'centaurbrute', 'footpad', 'shadowmage'] },
  { id: 'rivals', plural: 'rival adventurers', types: [...RIVAL_TYPES] },
  { id: 'garrisons', plural: 'enemy guards', types: [...GARRISON_TYPES] },
  { id: 'crusade', plural: 'crusaders', types: ['crusader', 'inquisitor', 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletmedic', 'scarletminer', 'scarletpeasant', 'scarletcaptain'] },
  { id: 'pirates', plural: 'pirates', types: ['buccaneer', 'magus'] },
  { id: 'tauren', plural: 'Tauren', types: ['tauren', 'taurencaster'] },
  { id: 'quillbacks', plural: 'quillbacks', types: ['quilboar', 'earthcaller'] },
  { id: 'undead', plural: 'undead', types: ['convertedhero', 'orcspirit', 'shade', 'deathknight', 'geist', 'valkyr', 'zombie', 'ghoul', 'cryptfiend', 'abomination', 'abomspewer', 'gargoyle', 'banshee', 'apparition', 'minion', 'brute', 'skelmage', 'lich'] },
  { id: 'monsters', plural: 'ogres, yetis, harpies and other monsters', types: ['magnataur', 'ogre', 'ogremage', 'yeti', 'harpy', 'harpycaster'] },
  { id: 'elementals', plural: 'elementals, golems, giants, oozes, tar beasts and moss flayers', types: ['frostwarder', 'slaglord', 'moltengiant', 'shardling', 'runeconstruct', 'irongiant', 'centrifuge', 'ironvrykul', 'tempestgolem', 'boglurker', 'stormrevenant', 'stonerevenant', 'flamerevenant', 'waterrevenant', 'anubisath', 'fungalgiant', 'colossus', 'frostgiant', 'iceelemental', 'bogbeast', 'tarbeast', 'golemling', 'golem', 'wargolem', 'gnometank', 'gnomestrider', 'gnomebot', 'earthen', 'seagiant', 'arcaneelemental', 'airelemental', 'waterelemental', 'rockelemental', 'giant', 'ooze', 'tarooze', 'fencreeper', 'jadeooze'] },
  { id: 'sea', plural: 'naga, gorlocs and creatures of the sea', types: ['frenzy', 'shark', 'eel', 'seal', 'tuskarr', 'bogstrok', 'gorloc', 'naga', 'nagacaster', 'murloc', 'tideseer', 'makrura', 'makrurabrute'] },
  { id: 'dragonkin', plural: 'dragonkin', types: ['wyrm', 'talonguard', 'talonwing', 'infinite', 'infinitecaster', 'frostwyrm', 'manawyrm', 'netherdrake', 'protodrake', 'dragonspawn', 'wyrmkin', 'scalebane', 'faerie', 'whelp', 'drake', 'drakonid', 'drakonidcaster', 'blackwhelp', 'blackdrake', 'blackdrakonid', 'blackflamecaller'] },
  { id: 'moonkin', plural: 'moonkin', types: ['moonkin', 'moonkincaster', 'owlbeast'] },
  { id: 'duskhammer', plural: 'Twilight\'s Hammer cultists', types: ['duskzealot', 'duskdoomsayer'] },
  { id: 'ebonpact', plural: 'Shadow Council cultists', types: ['pactwarlock', 'pactenforcer'] },
  { id: 'satyrs', plural: 'satyrs', types: ['satyr', 'satyrcaster', 'satyrrogue'] },
  { id: 'demons', plural: 'demons of the Legion', types: ['beholder', 'shivarra', 'doomguard', 'deathwatcher', 'proteanhorror', 'eredar', 'ganarg', 'moarg', 'terrorfiend', 'voidwraith', 'demonhunter', 'dreadlord', 'infernal', 'voidwalker', 'succubus', 'felguard', 'felhound', 'imp'] },
  { id: 'worgen', plural: 'worgen', types: ['worgen', 'worgencaster'] },
  { id: 'furbolgs', plural: 'furbolgs', types: ['furbolg', 'furbolgshaman', 'deadfurbolg'] },
  { id: 'sandhive', plural: 'Silithid silithids', types: ['silithidcolossus', 'silithid', 'silithidreaver', 'silithidwasp'] },
  { id: 'spiders', plural: 'spiders and nerubians', types: ['flamespitter', 'nerubian', 'spider', 'spiderlurker', 'tarantula'] },
  { id: 'treants', plural: 'treants', types: ['spore', 'frayer', 'treant', 'treantcaster', 'lasher'] },
  { id: 'dryads', plural: 'dryads', types: ['dryad'] },
  { id: 'nightelves', plural: 'Night Elves', types: ['nightelf', 'nightelfdruid'] },
  { id: 'deathless', plural: 'Forsaken', types: ['gravewarden', 'plaguebrewer', 'deathstalker'] },
  { id: 'cult', plural: 'Cult of the Damned necromancers', types: ['necromancer'] },
  { id: 'gnomes', plural: 'Leper Gnomes', types: ['gnome', 'sparkwright', 'radguard'] },
  { id: 'troggs', plural: 'troggs', types: ['trogg', 'lostone', 'troggcaster'] },
  { id: 'gnolls', plural: 'gnolls and wolvar', types: ['wolvar', 'gnoll', 'gnollmystic', 'gnollbrute'] },
  { id: 'dwarves', plural: 'Dark Iron Dwarves', types: ['irondwarf', 'ironrunner', 'ironguard', 'firebinder'] },
  { id: 'trolls', plural: 'Trolls', types: ['diretroll', 'drakkari', 'drakkarioracle', 'troll', 'trollaxe', 'trollhexer', 'foresttroll', 'foresttrollaxe', 'foresttrollhexer', 'sandtroll', 'sandtrollhexer', 'icetroll', 'icetrollhexer', 'mossflayer', 'mosscannibal'] },
  { id: 'vrykul', plural: 'vrykul, risen and drowned ones too', types: ['vrykul', 'vrykulmaiden', 'vrykulseer', 'vargul', 'kvaldir'] },
  { id: 'felorcs', plural: 'Fel Orcs', types: ['felorc', 'felorccaster'] },
  { id: 'bloodelves', plural: 'Blood Elves', types: ['wretched', 'bloodelf', 'bloodelfcaster'] },
  { id: 'arakkoa', plural: 'arakkoa', types: ['arakkoa', 'arakkoamage'] },
  { id: 'ethereals', plural: 'ethereals', types: ['ethereal', 'etherealcaster'] },
  { id: 'brokenfolk', plural: 'Broken', types: ['broken', 'brokenseer'] },
  { id: 'auchenai', plural: 'Auchenai', types: ['auchenai', 'auchenaipriest'] },
  { id: 'durnhold', plural: 'Durnholde guards', types: ['durnholde'] },
  { id: 'azjol', plural: 'crushers and faceless things', types: ['crusher', 'faceless'] },
  { id: 'ymirhar', plural: 'Ymirjar', types: ['ymirjar', 'ymirjarseer'] },
  { id: 'argents', plural: 'Argent champions', types: ['argent', 'argentpriest'] },
  { id: 'soulguard', plural: 'soulguards and flesh giants', types: ['spectralfootman', 'centaurghost', 'phantommage', 'ghostlypriest', 'soulreaper', 'fleshgiant'] },
  { id: 'moltenguard', plural: 'Flamewakers', types: ['flamewaker', 'flamepriest'] },
  { id: 'gurubashi', plural: 'Gurubashi', types: ['gurubashi', 'gurubashaxe', 'hakkaripriest', 'gurubashberserker', 'witheredmistress'] },
  { id: 'qiraji', plural: 'Qiraji', types: ['qirajiwarrior', 'swarmguard', 'mindslayer', 'obsidian', 'eyetentacle', 'clawtentacle'] },
  { id: 'naxxramas', plural: 'dead and cultists of Naxxramas', types: ['naxcult', 'patchgolem', 'livingmonstrosity', 'necroknight', 'naxxcaptain', 'naxxknight', 'bonyconstruct', 'unholyaxe', 'cavalier'] },
  { id: 'karazahn', plural: 'guests and guardians of Karazhan', types: ['phantomguest', 'spectralpatron', 'operaplayer', 'spectralcharger', 'phasehound', 'arcaneguard', 'homunculus', 'fleshbeast'] },
  { id: 'blacktemple', plural: 'Temple beasts', types: ['dragonturtle'] },
  { id: 'sunwellwatch', plural: 'Sunwell guards', types: ['doomfire', 'reaverguard'] },
  { id: 'eternity', plural: 'Mages and sparks of the Eye', types: ['nexuslord', 'eternityscion', 'powerspark'] },
  { id: 'citadel', plural: 'dead, cultists and San\'layn of the Icecrown Citadel', types: ['thedamned', 'throneservant', 'cultzealot', 'cultadherent', 'plaguegnome', 'pusthorror', 'bloodknight', 'darkmage', 'tactician', 'bonewhelp'] },
  { id: 'tournament', plural: 'snobolds and champions of the coliseum', types: ['snobold', 'champwarrior', 'champwarlock', 'champpaladin', 'champrogue', 'champpriest'] },
  { id: 'ulduar', plural: 'keepers, machines, stars and tentacles of Ulduar', types: ['titankeeper', 'compactbot', 'mechagnome', 'arachnobot', 'bomberbot', 'crushtentacle', 'constellation', 'leafent'] },
  { id: 'magtheridonn', plural: 'servants of Gruul and Magtheridon', types: ['gronnpriest', 'lairbrute', 'hellwarder', 'hellchanneler'] },
  { id: 'golems', plural: 'harvest golems', types: ['harvestgolem', 'harvestwatcher'] },
  { id: 'dinosaurs', plural: 'dinosaurs', types: ['ruinsdweller', 'velociraptor', 'trex', 'pterrordax'] },
];
export const BOSS_TYPES = [...GUARDIAN_IDS] as EnemyType[];
/** Every kind of foe that isn't a boss. */
export const FOES = FAMILIES.flatMap(f => f.types);

/** Those that can be met: a zone's own mobs, those that stand in for them, and the rare elites' kinds. (Some older kinds and
 *  bosses are in no zone now: nothing asks for them.) */
/** Every kind camped in a zone, its small camps' (`bands`) too. */
const campedIn = (z: ZoneKind): EnemyType[] => { const m = MAPS[z as keyof typeof MAPS]; return [...m.pockets, ...(m.bands ?? [])].map(p => p[0]); };
const MET = new Set<EnemyType>(ZONES.flatMap(campedIn));
for (const v of VARIANTS) if (v.kinds.some(k => MET.has(k))) for (const k of [...v.kinds, ...(v.lead ?? [])]) MET.add(k);
for (const r of Object.values(ZONE_RARES).flat()) MET.add(rareType(r));
for (const t of GARRISON_TYPES) MET.add(t);
export const FOES_MET = FOES.filter(t => (isRival(t) ? RIVAL.on : MET.has(t)));

/** The zones in their groups: each continent's, then the dungeons, then the raids. `of` as in "Explorer of ...", `each` as in "Explore every ...". */
interface Region { id: string; of: string; each: string; zones: ZoneKind[] }
const FAR_NAMES: Record<string, string> = { outland: 'Outland', northrend: 'Northrend' };
const farOf = (z: ZoneKind): string | undefined => (FAR as Partial<Record<ZoneKind, FarZone>>)[z]?.continent;
/** (WORLD_AT has the first two continents side by side.) */
const continentOf = (z: ZoneKind) => farOf(z) ?? (WORLD_AT[z][0] < 6 ? 'kalimdor' : 'eastern');
/** Every zone in the order you come to them (Steve 2026-12-24: "level order, so ragefire chasm should be near the top"): the old
 *  world's zones and dungeons by level and then its raids, then each continent's zones, and its dungeons and raids as the road has them. */
const stageOf = (z: ZoneKind) => { const far = Object.keys(FAR_NAMES).indexOf(farOf(z) ?? ''); return far < 0 ? (MAPS[z as keyof typeof MAPS].raid ? 1 : 0) : 2 + far * 2 + (isRift(z) ? 1 : 0); };
const roadAt = (z: ZoneKind) => { const i = ROAD.findIndex(st => st.zone === z); return i < 0 ? ROAD.length : i; };
const byLevel = (z: ZoneKind) => (stageOf(z) ? 0 : ZONE_LEVEL[z as keyof typeof ZONE_LEVEL]);
export const IN_ORDER = [...ZONES].sort((a, b) => stageOf(a) - stageOf(b) || byLevel(a) - byLevel(b) || +isRift(a) - +isRift(b) || (isRift(a) ? roadAt(a) - roadAt(b) : 0));
export const REGIONS: Region[] = ([
  ...Object.entries({ eastern: 'the Eastern Kingdoms', kalimdor: 'Kalimdor', ...FAR_NAMES }).map(([id, name]) => ({ id, of: name, each: `zone of ${name}`, zones: IN_ORDER.filter(z => !MAPS[z].dungeon && !MAPS[z].raid && continentOf(z) === id) })),
  { id: 'dungeons', of: 'the Dungeons', each: 'dungeon of the Eastern Kingdoms and Kalimdor', zones: IN_ORDER.filter(z => MAPS[z].dungeon && !MAPS[z].raid && !farOf(z)) },
  ...Object.entries(FAR_NAMES).map(([id, name]) => ({ id: `dungeons-${id}`, of: `${name}\u2019s Dungeons`, each: `dungeon of ${name}`, zones: IN_ORDER.filter(z => MAPS[z].dungeon && !MAPS[z].raid && farOf(z) === id) })),
  { id: 'raids', of: 'the Raids', each: 'raid', zones: IN_ORDER.filter(z => MAPS[z].raid) },
] as Region[]).filter(r => r.zones.length);

const GOLD = 10000; // (in copper)
const kills = (p: Progress, ts: readonly EnemyType[]) => ts.reduce((n, t) => n + (p.stats.kills[t] ?? 0), 0);
const num = (n: number) => n.toLocaleString('en-GB');
const plain = (b: EnemyType) => ENEMY_NAMES[b].replace(/^The /, '');

/** Quests to hand in in each zone for its achievement. */
export const ZONE_QUESTS = 25;
/** The big families, and what a thousand of one earns. */
const THOUSANDS: Record<string, string> = { beasts: 'Apex Predator', undead: 'Grave Matters', demons: 'The Legion Falls', dragonkin: 'Wyrmbane', elementals: 'Force of Nature', goblinoids: 'No Deal', outlaws: 'Law and Order',
  sea: 'Low Tide', trolls: 'Voodoo Undone', spiders: 'Arachnophobe', monsters: 'Bigger They Are', gnolls: 'Leader of the Pack' };

/** Every achievement as a class has them: its own sets' only, and the harder dungeons called by their tier only if it has a set of it. */
function build(cls: ClassId, side?: Faction): Achievement[] {
  const tiers = tiersOf(cls);
  // (Without the zone only Death Knights go to, nor where his side never does.)
  const goes = (z: ZoneKind) => !barred(z, cls) && !offLimits(z, side), inOrder = IN_ORDER.filter(goes), regions = REGIONS.map(r => ({ ...r, zones: r.zones.filter(goes) })), road = roadOf(side);
  // (Nor for what's found only where he never goes: a companion's or mount's zones, a kind of mob's.)
  const findable = (d: { zones?: readonly string[] } | undefined) => !d?.zones || d.zones.some(z => goes(z as ZoneKind));
  const lives = (z: ZoneKind) => [...campedIn(z), ...(ZONE_RARES[z] ?? []).map(rareType)];
  const near = new Set<EnemyType>(inOrder.flatMap(lives)), far = new Set<EnemyType>(IN_ORDER.filter(z => !goes(z)).flatMap(lives).filter(t => !near.has(t)));
  const a: Achievement[] = [];
  const add = (cat: CategoryId, id: string, name: string, line: string, goal: number, have: (p: Progress) => number, points?: number) => a.push({ id, cat, name, line, goal, have, ...(points ? { points } : {}) });
  /** One for all of a list of things. */
  const every = <T>(cat: CategoryId, id: string, name: string, line: string, things: readonly T[], called: (t: T) => string, done: (p: Progress, t: T) => boolean, points?: number) => {
    add(cat, id, name, line, things.length, p => things.reduce((n, t) => n + (done(p, t) ? 1 : 0), 0), points);
    a[a.length - 1].parts = p => things.map(t => ({ name: called(t), done: done(p, t) }));
  };
  /** One for each of several counts: [how many, its name, its points]. */
  const counts = (cat: CategoryId, id: string, rows: [number, string, number?][], line: (n: number) => string, have: (p: Progress) => number) => { for (const [n, name, points] of rows) add(cat, `${id}${n}`, name, line(n), n, have, points); };
  const label = (z: ZoneKind) => BIOME_LABEL[z];

  // Character: levels, riding, and every class.
  // (A Death Knight wakes past most of them, and riding.)
  const start = cls === 'dreadknight' ? WAKING.level : 0;
  for (const l of [10, 20, 30, 40, 50]) if (l > start) add('character', `level${l}`, `Level ${l}`, `Reach level ${l}`, l, p => Math.max(p.level, p.stats.bestLevel)); // (60 is the class's own, below)
  if (!start) add('character', 'rides', 'In the Saddle', 'Learn to ride', 1, p => p.rides ? 1 : 0);
  add('character', 'swiftrides', 'Full Gallop', 'Learn to ride a swift mount', 1, p => p.swiftRides ? 1 : 0);
  // (The highest any character has reached as it; but this one's own class must be its own doing, so a new character has none of these.)
  const classLevel = (p: Progress, c: string) => { if (c !== p.cls) return p.account?.classes?.[c] ?? 0; const l = Math.max(p.level, p.stats.bestLevel); return l > start ? l : 0; };
  if (SHARED.on) every('character', 'classes10', 'Jack of All Trades', 'Reach level 10 as every class', CLASSES, c => CLASS_NAMES[c], (p, c) => classLevel(p, c) >= 10, 25);
  for (const c of CLASSES) { add('character', `class-${c}`, `Master ${CLASS_NAMES[c]}`, `Reach level ${MAX_LEVEL} as a ${CLASS_NAMES[c]}`, MAX_LEVEL, p => classLevel(p, c), 25); a[a.length - 1].cls = c; }
  if (SHARED.on) every('character', 'classes60', 'Master of All', `Reach level ${MAX_LEVEL} as every class`, CLASSES, c => CLASS_NAMES[c], (p, c) => classLevel(p, c) >= MAX_LEVEL, 100);

  // Exploration: places discovered; each zone explored all over (kept for good, as WoW's map: Steve 2026-12-17), then a continent's, then every one.
  // (Flying to each zone went: Steve, 2026-12-15, quests in each zone instead.)
  const explored = (p: Progress, z: ZoneKind) => !!p.stats.explored?.[z];
  counts('exploration', 'discover', [[50, 'Pathfinder'], [200, 'Cartographer'], [500, 'Off the Map', 25]], n => `Discover ${n} places`, p => p.stats.discovered ?? 0);
  // (Zones alone: a dungeon is completed, not explored.)
  const wild = (z: ZoneKind) => !isRift(z);
  for (const r of regions) if (r.zones.some(wild)) every('exploration', `explore-in-${r.id}`, `Explorer of ${r.of}`, `Explore every ${r.each}`, r.zones.filter(wild), label, explored, 25);
  every('exploration', 'explore-all', 'Seasoned Explorer', 'Explore every zone', inOrder.filter(wild), label, explored, 50);
  for (const z of inOrder.filter(wild)) add('exploration', `explore-${z}`, `Explore ${label(z)}`, `Discover every place in ${label(z)}`, 1, p => explored(p, z) ? 1 : 0);

  // Quests: how many, the board cleared, and one in every zone.
  const helped = (p: Progress, z: ZoneKind) => !!p.stats.questZones[z];
  counts('quests', 'quests', [[50, '50 Quests'], [100, '100 Quests'], [250, '250 Quests'], [500, '500 Quests', 25], [1000, '1,000 Quests', 25], [2500, '2,500 Quests', 50]], n => `Hand in ${num(n)} quests`, p => p.stats.quests);
  counts('quests', 'boards', [[10, 'Clean Slate'], [100, 'Board of Honour', 25]], n => `Hand in all three of the board\u2019s quests together ${n} times`, p => p.stats.boards ?? 0);
  // (Only where quests are given: never the dungeons, Steve 2026-12-24.)
  // (Nor where his side has none: `questsFor`.)
  const asks = (z: ZoneKind) => hasQuests(z) && (!side || questsFor(z, side)), questing = inOrder.filter(asks);
  for (const r of regions) if (r.zones.some(asks)) every('quests', `quests-in-${r.id}`, `Hero of ${r.of}`, `Hand in a quest for every ${r.each}`, r.zones.filter(asks), label, helped, 25);
  every('quests', 'quests-zones', 'Known Everywhere', 'Hand in a quest for every zone', questing, label, helped, 50);
  // (Steve, 2026-12-15: so many quests in each zone, in place of flying to each.)
  for (const z of questing) add('quests', `zonequests-${z}`, `Friend of ${label(z)}`, `Hand in ${ZONE_QUESTS} quests in ${label(z)}`, ZONE_QUESTS, p => p.stats.questZones[z] ?? 0);

  // Bosses: how many, a continent's, every one, then each dungeon's and raid's last (and Algalon, as WoW's), and each raid cleared.
  const slain = (p: Progress, b: EnemyType) => !!p.stats.kills[b];
  counts('bosses', 'bosses', [[50, 'Boss Breaker'], [250, 'Boss Crusher', 25], [1000, 'No One Left to Rule', 50]], n => `Defeat ${num(n)} bosses`, p => p.stats.bossesSlain);
  // (A raid has several, each in his own room: MAPS[z].bosses.)
  // (Nor a zone's where his side has no quests: only its quest calls him out.)
  const bossesOf = (z: ZoneKind): EnemyType[] => side && !questsFor(z, side) ? [] : mapOf(z)?.bosses?.map(b => b[0]).filter(b => metBy(b, side)) ?? [guardianIn(z)!].filter(Boolean);
  for (const r of regions) { const raids = r.id === 'raids'; every('bosses', `bosses-in-${r.id}`, `Conqueror of ${r.of}`, `Defeat ${raids ? 'every' : 'the'} boss of every ${r.each}`, r.zones.flatMap(bossesOf), plain, slain, raids ? 100 : 25); }
  const bosses = inOrder.flatMap(bossesOf);
  // (A few share a name, as WoW's: those say which place's.)
  const names = bosses.map(plain), placed = (b: EnemyType) => names.filter(n => n === plain(b)).length > 1 ? `${plain(b)} (${label(GUARDIANS[b as GuardianId].zone as ZoneKind)})` : plain(b);
  every('bosses', 'bosses-all', 'Bane of Bosses', 'Defeat every boss', bosses, placed, slain, 50);
  for (const z of inOrder) {
    for (const b of bossesOf(z) as GuardianId[]) if (isRift(z) && (!GUARDIANS[b].room || b === 'algalon')) add('bosses', `boss-${b}`, `${plain(b)} Defeated`, `Defeat ${ENEMY_NAMES[b]} in ${label(GUARDIANS[b].zone as ZoneKind)}`, 1, p => slain(p, b) ? 1 : 0, mapOf(GUARDIANS[b].zone as ZoneKind)?.raid && !GUARDIANS[b].room ? 25 : 10);
    if (bossesOf(z).length > 1) every('bosses', `cleared-${z}`, `${label(z)} Cleared`, `Defeat every boss of ${label(z)}`, bossesOf(z), plain, slain, 25);
  }

  // Named villains (Steve 2026-12-28): how many, a continent's, every one, a zone's. Only those his side fights.
  const felled = (p: Progress, name: string) => !!p.stats.villains?.[name];
  const villainsOf = (z: ZoneKind) => (side ? villainsIn(z, side) : ZONE_VILLAINS[z] ?? []).map(v => v.name);
  counts('villains', 'villains', [[50, 'Bounty Hunter'], [150, 'The Long Arm', 25], [300, 'Nowhere to Hide', 25]], n => `Defeat ${n} different villains`, p => Object.keys(p.stats.villains ?? {}).length);
  for (const r of regions) { const names = r.zones.flatMap(villainsOf); if (names.length > 1) every('villains', `villains-in-${r.id}`, `Justice for ${r.of}`, `Defeat the villains of every ${r.each}`, names, n => n, felled, 50); }
  every('villains', 'villains-all', 'Public Enemies', 'Defeat every villain', inOrder.flatMap(villainsOf), n => n, felled, 100);
  for (const z of inOrder) { const names = villainsOf(z); if (names.length > 1) every('villains', `villains-${z}`, `Villains of ${label(z)}`, `Defeat every villain of ${label(z)}`, names, n => n, felled); }

  // Rare elites: how many, a zone's, a continent's, every one.
  const beaten = (p: Progress, name: string) => !!p.stats.rares?.[name];
  const raresOf = (z: ZoneKind) => (ZONE_RARES[z] ?? []).map(r => r.name), named = inOrder.flatMap(raresOf);
  counts('rares', 'rares', [[1, 'Rare Sight'], [10, 'Silver Lining'], [50, 'Trophy Hunter'], [100, 'Most Wanted', 25], [250, 'Rarely Seen Again', 25]], n => n === 1 ? 'Defeat a rare elite' : `Defeat ${n} different rare elites`, p => Object.keys(p.stats.rares ?? {}).length);
  for (const r of regions) { const names = r.zones.flatMap(raresOf); if (names.length > 1) every('rares', `rares-in-${r.id}`, `Hunter of ${r.of}`, `Defeat the rare elites of every ${r.each}`, names, n => n, beaten, 50); }
  every('rares', 'rares-all', 'The Rarest of Them All', 'Defeat every rare elite', named, n => n, beaten, 100);
  for (const z of inOrder) { const names = raresOf(z); if (names.length > 1) every('rares', `rares-${z}`, `Rares of ${label(z)}`, `Defeat every rare elite of ${label(z)}`, names, n => n, beaten); }

  // Dungeons and raids: how far along the road, how many, then every place of each region without falling. (Completing each is
  // defeating its boss, counted there.)
  counts('rifts', 'dungeons', [[50, 'Dungeon Crawler'], [200, 'Set in Stone', 25], [500, 'Part of the Furniture', 50]], n => `Complete ${n} dungeons and raids`, p => p.stats.dungeons ?? 0);
  const passed = (p: Progress) => road.filter(st => st.id in (p.stats.riftZones ?? {})).length;
  for (const n of [10, 20, 30, 40, 50, 60, 70, 80]) if (n < road.length) add('rifts', `road${n}`, `${n} Down the Road`, `Complete ${n} different dungeons and raids at the Meeting Stone`, n, passed, n < 30 ? 10 : n < 60 ? 25 : 50);
  every('rifts', 'road-all', 'The End of the Road', `Complete every dungeon and raid at the Meeting Stone, ${hasSet(cls, 1) ? 'Tier 0.5' : 'the harder ones'} and all`, road.map(st => st.id), id => label(stepOf(id)!.zone) + (id.endsWith('+') ? ` (${stepTier(stepOf(id)!, cls)})` : ''), (p, id) => id in (p.stats.riftZones ?? {}), 100);
  const unscathed = (p: Progress, z: ZoneKind) => z in (p.stats.cleanZones ?? {});
  for (const r of regions) if (r.zones.some(isRift)) every('rifts', `cleanrifts-in-${r.id}`, `Unscathed in ${r.of}`, `Complete every ${r.each} without falling`, r.zones.filter(isRift), label, unscathed, 50);
  every('rifts', 'cleanrifts-all', 'Dungeon Master', 'Complete every dungeon and raid without falling', inOrder.filter(isRift), label, unscathed, 100);

  // Slayer: enemies defeated, each family, and one of every kind.
  counts('slayer', 'kills', [[10000, '10,000 Kills'], [50000, '50,000 Kills', 25], [100000, '100,000 Kills', 50]], n => `Defeat ${num(n)} enemies`, p => p.stats.enemiesDefeated);
  const families = FAMILIES.filter(f => f.types.some(t => FOES_MET.includes(t))).sort((a, b) => +!!THOUSANDS[b.id] - +!!THOUSANDS[a.id]); // (the big ones first)
  every('slayer', 'families-all', 'Enemy of Everyone', 'Defeat 100 of every family of foe', families, f => f.plural[0].toUpperCase() + f.plural.slice(1), (p, f) => kills(p, f.types) >= 100, 50);
  every('slayer', 'bestiary', 'Bestiary', 'Defeat one of every kind of foe', FOES_MET.filter(t => !far.has(t) && (!side || !isGarrison(t) || sideHeld(GARRISON[t].people) !== side)), // (his own side's guards are no foes of his)
    t => ENEMY_NAMES[t], (p, t) => !!p.stats.kills[t], 50);
  for (const f of families) if (THOUSANDS[f.id]) add('slayer', `thousand-${f.id}`, THOUSANDS[f.id], `Defeat 1,000 ${f.plural}`, 1000, p => kills(p, f.types), 25);

  // Combat (the total damage first: earned long before the crits and dodges, Steve 2026-12-21).
  counts('combat', 'damage', [[1000000000, 'Billion', 50], [10000000000, 'Ten Billion', 50]], n => `Deal ${num(n)} damage`, p => p.stats.damageDealt);
  // (It keeps the id it had before damage was shown as WoW's, half as much at 60: SHOWN.)
  add('combat', 'bighit150000', 'Overkill', 'Deal 75,000 damage in one hit', 75000, p => p.stats.bigHit ?? 0, 50);
  counts('combat', 'atonce', [[15, 'Clean Sweep', 25]], n => `Defeat ${n} enemies within two seconds`, p => p.stats.atOnce ?? 0);
  counts('combat', 'streak', [[1000, 'Hard to Kill', 25], [5000, 'Living Legend', 50]], n => `Defeat ${num(n)} enemies in a row without falling`, p => p.stats.bestStreak ?? 0);
  counts('combat', 'crits', [[25000, 'Surgical', 25]], n => `Land ${num(n)} critical hits`, p => p.stats.crits);
  counts('combat', 'dodges', [[1000, 'Untouchable']], n => `Dodge ${num(n)} blows`, p => p.stats.dodges);
  counts('combat', 'interrupts', [[100, 'Spellbreaker']], n => `Interrupt ${n} spells`, p => p.stats.interrupts ?? 0);
  counts('combat', 'camps', [[2500, 'Scorched Earth', 25]], n => `Clear ${num(n)} camps`, p => p.stats.campsCleared);
  if (RIVAL.on) for (const n of [1, 10, 50]) add('combat', `honour${n}`, n === 1 ? 'An Honourable Kill' : `${n} Honourable Kills`, `Defeat ${n === 1 ? 'a rival adventurer' : `${n} rival adventurers`}`, n, p => kills(p, RIVAL_TYPES));

  // Reputations, while they're in the game (REPUTATION.on): how many Exalted, then each his side knows.
  if (REPUTATION.on) {
    const known = repsOf(side ?? 'alliance'), exalted = (p: Progress, id: RepId) => standingWith(p, id) === EXALTED;
    counts('character', 'exalted', [[1, 'Friends in High Places'], [5, 'Well Connected', 25], [10, 'Everybody\u2019s Friend', 25], [20, 'The Diplomatic Service', 50]], n => n === 1 ? 'Become Exalted with a faction' : `Become Exalted with ${n} factions`, p => known.filter(id => exalted(p, id)).length);
    every('character', 'exalted-all', 'Beloved by All', 'Become Exalted with every faction', known, id => repOf(id).name, exalted, 100);
    // (WoW's own for several together, each with its title: titles.ts)
    const all = (id: string, name: string, line: string, reps: RepId[], points: number) => every('character', id, name, line, reps, r => repOf(r).name, exalted, points);
    all('exalted-cities', 'Ambassador', 'Become Exalted with each of your side\u2019s cities', side === 'horde' ? ['orgrimmar', 'thunderbluff', 'undercity', 'silvermoon', 'darkspear'] : ['kingsreach', 'ironforge', 'gnomeregan', 'darnassus', 'exodar'], 50);
    all('exalted-argent', 'The Argent Champion', 'Become Exalted with the Argent Dawn and the Argent Crusade', ['argentdawn', 'argentcrusade'], 50);
    all('exalted-cenarios', 'Guardian of Cenarius', 'Become Exalted with the Cenarion Circle and the Cenarion Expeditioners', ['cenarion', 'expedition'], 50);
    for (const id of known) add('character', `exalted-${id}`, repOf(id).name, `Become Exalted with ${inWords(id)}`, REP_MAX, p => pointsWith(p, id), 25);
  }

  // Loot.
  counts('loot', 'items', [[2500, 'Dragon\u2019s Hoard', 25]], n => `Pick up ${num(n)} items`, p => p.stats.itemsFound);
  counts('loot', 'blues', [[250, 'Out of the Blue', 25]], n => `Pick up ${n} rare (blue) items`, p => p.stats.blues);
  counts('loot', 'epics', [[100, 'Purple Reign', 25]], n => `Pick up ${n} epic items`, p => p.stats.epics ?? 0);
  counts('loot', 'chests', [[25, 'Lid Lifter'], [100, 'X Marks the Spot', 25]], n => `Open ${n} treasure chests`, p => p.stats.chests ?? 0);
  for (const [g, name, points] of [[25, 'Deep Pockets', 10], [250, 'Gold Fever', 25]] as const) add('loot', `gold${g}`, name, `Earn ${g} gold from quests and fallen enemies`, g, p => Math.floor((p.stats.coin ?? 0) / GOLD), points);
  // The bags, once all are bought (one each till 2026-12-27; it keeps the last one's id).
  add('loot', 'bag4', 'Bags of Room', 'Buy every bag a merchant sells', BAG.bags.length, p => p.bags ?? 0);
  const wears = (p: Progress, sl: GearSlot, ...of: Item['rarity'][]) => !!p.worn[sl] && of.includes(p.worn[sl]!.rarity);
  every('loot', 'blue-set', 'Dressed in Blue', 'Wear rare (blue) or better armour in every armour slot', ARMOUR_SLOTS, sl => SLOT_NAMES[sl], (p, sl) => wears(p, sl, 'blue', 'epic'));
  every('loot', 'epic-set', 'Dressed to Kill', 'Wear epic armour in every armour slot', ARMOUR_SLOTS, sl => SLOT_NAMES[sl], (p, sl) => wears(p, sl, 'epic'), 25);
  add('loot', 'full-set', 'Matching Outfit', 'Wear all eight pieces of a class set', ARMOUR_SLOTS.length, p => {
    const n: Partial<Record<SetTier, number>> = {};
    for (const sl of ARMOUR_SLOTS) { const it = p.worn[sl], t = it ? setTier(it) : undefined; if (t !== undefined) n[t] = (n[t] ?? 0) + 1; }
    return Math.max(0, ...Object.values(n));
  }, 25);

  // Collections: class sets (the character's own: another class's are other sets), then companions and mounts.
  const setDone = (p: Progress, t: number) => ARMOUR_SLOTS.every(sl => p.looks?.includes(`${sl}:t${t}`));
  tiers.forEach(t => every('collections', `set${t}`, `Tier ${TIER_NAMES[t]}`, `Find all eight pieces of your class\u2019s Tier ${TIER_NAMES[t]} set`, ARMOUR_SLOTS, sl => SLOT_NAMES[sl], (p, sl) => !!p.looks?.includes(`${sl}:t${t}`), t < 1 ? 10 : t < 6 ? 25 : 50));
  every('collections', 'sets-all', 'Best Dressed', 'Find every piece of every one of your class\u2019s sets', tiers, t => `Tier ${TIER_NAMES[t]}`, setDone, 100);
  counts('collections', 'pets', [[1, 'Loyal Friend'], [5, 'Little Pack'], [15, 'Menagerie', 25], [30, 'Pied Piper', 50]], n => n === 1 ? 'Find a companion' : `Find ${n} companions`, p => p.pets?.length ?? 0);
  every('collections', 'pets-all', 'One of Everything', 'Find every companion', COMPANION_IDS.filter(id => findable(COMPANIONS[id])), id => COMPANIONS[id].name, (p, id) => !!p.pets?.includes(id), 100);
  const has = (p: Progress, id: MountId) => !!p.mounts?.includes(id), found = MOUNT_IDS.filter(id => mountDef(id).from && mayHave({ cls }, id) && findable(mountDef(id).from)), rider = { cls, race: side !== 'horde' ? 'human' : cls === 'paladin' ? 'bloodelf' : 'orc' }, sold = FOR_SALE.filter(id => mayHave(rider, id));
  counts('collections', 'mounts', [[10, 'Stable Hand'], [25, 'Stable Master', 25]], n => `Own ${n} mounts`, p => p.mounts?.length ?? 0);
  every('collections', 'mount-kinds', 'Horses for Courses', 'Own one of every kind of mount sold in the cities', KIND_ORDER.filter(k => sold.some(id => mountDef(id).kind === k)), k => KIND_NAMES[k] ?? k, (p, k) => sold.some(id => mountDef(id).kind === k && has(p, id)), 25);
  every('collections', 'mounts-sold', 'Bought the Lot', 'Own every mount sold in the cities', sold, id => mountDef(id).name, has, 50);
  counts('collections', 'found', [[1, 'Never for Sale', 25], [5, 'Spoils of the Hunt', 50]], n => n === 1 ? 'Find a rare mount' : `Find ${n} rare mounts`, p => p.mounts?.filter(id => found.includes(id)).length ?? 0);
  every('collections', 'tanks', 'Bug Collector', 'Find all five Qiraji Battle Tanks', found.filter(id => mountDef(id).kind === 'tank'), id => mountDef(id).name, has, 50);
  every('collections', 'found-all', 'The Whole Herd', 'Find every rare mount', found, id => mountDef(id).name, has, 100);
  // (Those its trainer teaches too: its whole collection.)
  every('collections', 'mounts-all', 'No Stall Empty', 'Own every mount there is for you', mountsFor(rider).filter(id => findable(mountDef(id).from)), id => mountDef(id).name, has, 100);
  return a;
}
const KIND_NAMES: Partial<Record<string, string>> = { horse: 'Horse', ram: 'Ram', sabre: 'Sabre', strider: 'Mechanostrider', wolf: 'Wolf', raptor: 'Raptor', kodo: 'Kodo', bones: 'Skeletal Horse', hawkstrider: 'Hawkstrider', elekk: 'Elekk', gryphon: 'Gryphon', wyvern: 'Wind Rider', mammoth: 'Mammoth', bear: 'Bear', talbuk: 'Talbuk', netherray: 'Nether Ray', netherdrake: 'Netherwing Drake', hippogryph: 'Hippogryph', drake: 'Drake', protodrake: 'Proto-Drake', scourgegryphon: 'Winged Steed' };
/** Every one there is (the Warrior's: he has every tier's set, and both sides' zones), and a class's own on its side. */
export const ACHIEVEMENTS = build('knight');
const lists = new Map<string, Achievement[]>();
export function achievementsOf(cls?: ClassId, side?: Faction): Achievement[] {
  if (!cls && !side) return ACHIEVEMENTS;
  const id = `${cls} ${side}`;
  if (!lists.has(id)) lists.set(id, build(cls ?? 'knight', side).filter(a => !cls || !a.cls || a.cls === cls));
  return lists.get(id)!;
}

/** How far along an achievement is (capped at its goal). */
export const progressOf = (a: Achievement, p: Progress) => Math.min(a.goal, Math.max(0, a.have(p)));
/** Those whose goal is reached but aren't marked earned yet. */
export const newlyEarned = (p: Progress) => achievementsOf(p.cls, p.side).filter(a => !p.stats.earned[a.id] && a.have(p) >= a.goal);
/** Earned and in all, for one category (or every one). */
export function tally(earned: Record<string, number>, cat?: CategoryId, cls?: ClassId, side?: Faction) {
  const of = achievementsOf(cls, side).filter(a => !cat || a.cat === cat);
  return { earned: of.filter(a => earned[a.id]).length, total: of.length };
}
/** How much of something is done, in per cent, never rounded up: 100% only when it all is. */
export const share = (have: number, all: number, places = 1) => { const by = 10 ** places, n = all ? Math.floor(have * 100 * by / all + 1e-6) / by : 0; return n === 0 || n >= 100 ? `${n}%` : `${n.toFixed(places)}%`; };
/** What an achievement is worth, and what those earned come to. */
export const worth = (a: Achievement) => a.points ?? 10;
export const pointsOf = (earned: Record<string, number>) => ACHIEVEMENTS.reduce((n, a) => n + (earned[a.id] ? worth(a) : 0), 0);
export const pointsIn = (cls: ClassId, side?: Faction) => achievementsOf(cls, side).reduce((n, a) => n + worth(a), 0);
