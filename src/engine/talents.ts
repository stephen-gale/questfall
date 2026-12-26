// Progression that lasts, early-WoW style: the character's level and XP are kept between runs (XP is never wasted),
// every level past the first gives a talent point, and talents are what change the abilities. Gear (green items, see
// loot.ts) adds stats. Each run also has a quest (its items summon the Chieftain, whose death completes the run).
// All numbers here; their effects are read through mods() below.
import { MAX_LEVEL, pace, ARPG, ABILITIES, CHANNELS, ABILITY_SCALE, AUTO, CHARGE, DEFENCE, LEVEL_GAP, MOUNT, MOUNT_LEVEL, NORMAL_SWING, PLAYER, RAGE, RANGED, STYLE_RISK, SWING, WEAPON_TYPES, CLASS_ABILITIES, LOW, PASSIVES, TRAINED, TWIN, ownMove, rankLevels, RANK, LEVELLING, QUEST, type AbilityId, type EnemyType, type Ground, type PetFamily, type RageAbility } from './tuning';
import { mountPace } from './mounts';
import { IDENTITY, skillOf, strikes } from './skills';
import type { SetBonus } from './sets';
import { CLASS_TALENTS, TREE_NAMES, TALENTS, ARCHER_TALENTS, MAGE_TALENTS, ROGUE_TALENTS, PRIEST_TALENTS, WARLOCK_TALENTS, PALADIN_TALENTS, SHAMAN_TALENTS, DRUID_TALENTS } from './talentTrees';
import { GUARDIANS, GUARDIAN_IDS, type GuardianId } from './guardians';
import { GARRISON, GARRISON_TYPES, guardsWith, type Garrisoned, type GarrisonType } from './garrison';
import { RIVAL_TYPES, type RivalType } from './rivals';
import type { Recent, State } from './types';
import type { DungeonKind } from './world';
import { glyphMod, worksFx, type Works } from './professions';
import type { ZoneId } from './maps/zones';
import { CLASS_BASE_STATS, CLASS_STAT_FX, OWN_RATING, PRIMARY, isRanged, levelFx, levelScale, ratingFor, type ClassId, type ItemKind, type Kit, type ShotWith, type Style } from './loot';

/** Everything that can change how the character plays, in plain units. Talents set them, and so do gear's stats. */
export interface Effects {
  damage?: number; // +fraction to everything you deal
  haste?: number; // +fraction attack speed
  hp?: number; // +max health
  crit?: number; // chance to crit (double damage)
  critDamage?: number; // +fraction on top of a crit's double
  leech?: number; // health back per hit
  move?: number; // +fraction move speed
  regen?: number; // health comes back this much faster (and a little sooner)
  chargeCd?: number; // −fraction Charge cooldown
  chargeDamage?: number; // +fraction Charge damage
  parry?: number; // +chance to parry an enemy's blow
  dodge?: number; // +chance to dodge an enemy's blow
  block?: number; // +chance to block with a shield
  overpower?: number; // +fraction Overpower damage
  thorns?: number; // damage back when you block a hit
  cleave?: number; // per rank: Cleave hits one more enemy
  shock?: number; // per rank: Charge stuns everything near where you land for this many seconds
  sweep?: number; // 1: Overpower hits everything around you
  rageGain?: number; // +fraction rage from everything
  rageCost?: number; // abilities cost this much less rage
  rageMax?: number; // more rage you can hold
  rageDamage?: number; // +fraction damage while you have at least half your rage
  rageHeal?: number; // Thunder Clap heals this fraction of max health
  rampage?: number; // 1: Thunder Clap hitting three or more enemies gives some rage back
  armour?: number; // gear: armour (cuts hits, by the attacker's level)
  expertise?: number; // −chance for your blows to miss, or enemies to dodge or parry them
  // The Archer's (each the twin of a Knight's above; the Mage's talents use the same)
  multishot?: number; // per rank: Multi-Shot hits one more enemy (Improved Cleave's twin)
  concCd?: number; // −fraction Concussive Shot cooldown (Improved Charge's)
  concDamage?: number; // +fraction Concussive Shot damage (Momentum's)
  trapStun?: number; // per rank: Frost Trap also stuns what it catches for this many seconds (Shockwave's)
  rapidfire?: number; // +fraction Rapid Fire damage (Improved Overpower's)
  barrage?: number; // 1: Rapid Fire hits everything near the target (Sweeping Strikes')
  trapHeal?: number; // Frost Trap springing heals this fraction of max health (Fervour's)
  // The class trees' own (talentTrees.ts)
  regenRes?: number; // +fraction to how fast Energy, Focus or Mana comes back
  critRage?: number; // resource back on a crit
  killRage?: number; // and on a kill
  killCd?: number; // a kill takes this many seconds off every cooldown
  dots?: number; // +fraction damage over time
  dotLeech?: number; // the share of damage over time that heals you
  slowDamage?: number; // +fraction damage to slowed enemies
  stunDamage?: number; // to stunned ones
  lowDamage?: number; // to those under a third of their health
  shieldDamage?: number; // while a shield is on you
  guard?: number; // +fraction to what Power Word: Shield holds
  pet?: number; // +fraction pet, demon or totem damage
  petHp?: number; // and its health
  // The three trees' own (Steve 2026-12-25: "Improve the talent trees. Copy wows if you need to"); all counted in blows, never by the clock
  autos?: number; // +fraction auto attack damage
  catch?: number; // auto attacks catch this many more enemies in reach
  flurry?: number; // after a crit, your next FLURRY auto attacks come this much faster
  enrage?: number; // after a blow taken, your next ENRAGE hits are this much harder
  wound?: number; // a crit leaves a wound (or a burn) worth this share of it over WOUND
  clear?: number; // chance for an auto attack to make your next move cost nothing
  extra?: number; // chance for an auto attack to strike twice
  stunChance?: number; // chance for an auto attack to stun, DAZE seconds
  cheat?: number; // once a fight, what would have killed you leaves you with this share of your health
  wards?: number; // −fraction damage taken
  lowTaken?: number; // and under LOW of your health
  healing?: number; // +fraction health from your own healing
  drink?: number; // this share of the damage you deal heals you
  killHeal?: number; // a kill gives back this share of your health
  counter?: number; // dodging, parrying or blocking a blow strikes back for this share of a normal swing
  avoidRage?: number; // and puts this much in the bar
  spikes?: number; // a blow that lands on you hurts whoever dealt it, a share of a normal swing
  slowCrit?: number; // +chance to crit slowed enemies
  stunCrit?: number; // and stunned ones
  dotCrit?: number; // chance for damage over time to crit
  perDot?: number; // +fraction damage for each bleed, poison, plague or burn of yours on an enemy
  petHaste?: number; petCrit?: number; // your pet's
  petHeal?: number; // this share of your pet's damage heals you
  // What professions make (professions.ts): shares of all you deal, all your health and all your armour, and what goes off on a blow
  might?: number; vigour?: number; plating?: number;
  burn?: number; // PROFESSIONS.burn of your blows burn for this share again
  drain?: number; // PROFESSIONS.drain of them heal this share of your health
  rally?: number; // every PROFESSIONS.rally.every of them, the next few hit this much harder
}
export type Effect = keyof Effects;

/** What a talent (or glyph) does to one move: Talent.mod, every rank added up. */
export interface SkillMod { damage: number; cooldown: number; charges: number; heal: number; crit: number; cost: number; gain: number; stun: number; slow: number; next: number; ticks: number }
const NO_MOD: SkillMod = { damage: 0, cooldown: 0, charges: 0, heal: 0, crit: 0, cost: 0, gain: 0, stun: 0, slow: 0, next: 0, ticks: 0 };
export interface Talent {
  id: string; name: string; max: number;
  /** What it does with this many ranks in it, in words (talentText.ts), so the words always say what the numbers do. */
  text: (ranks: number) => string;
  tree: number; tier: number; col: number; // which of its class's three trees, its row there (0 at the top) and its place along the row
  fx: Effects; // per rank
  when?: 'two' | 'one' | 'dual'; // only with a two-handed weapon, with one-handed (and a shield, or one in each hand), or with one in each hand
  /** What it does to some of your moves, a rank: more damage, a shorter cooldown (fractions), more charges, and a share of
   *  your health healed as they land; +chance to crit, less cost, more in the bar from a builder (a fraction), seconds of
   *  stun and slow on what they hit, more boosted blows (Skill.next, petNext), and more ticks of their damage over time or ground. */
  mod?: { skills: AbilityId[] } & Partial<SkillMod>;
  /** What readies a move: an auto attack or crit of yours, a tick of damage over time, a blow avoided, or one of these
   *  moves landing; a rank's chance to do it. `skills` are off cooldown at once (what only pops up, pops up; what only
   *  finishes the nearly dead works on anyone once). */
  ready?: { by: 'auto' | 'crit' | 'dot' | 'avoid' | AbilityId[]; skills: AbilityId[]; chance: number };
  /** What it adds as one of your skills lands, as a class set's (sets.ts): a burst, its damage over time spread, burning
   *  ground, enemies dragged in. */
  bonus?: Omit<SetBonus, 'at' | 'line'>;
}

/** Each class's three trees (talentTrees.ts), WoW's own. A row opens once ROW_POINTS for each row above it are spent in
 *  its tree, so everything on a row opens at the same level (abilities are learned by level, not here); none needs
 *  another (Steve 2026-12-23: "All talents on the same row should be available at the same time"). */
export { CLASS_TALENTS, TREE_NAMES, TALENTS, ARCHER_TALENTS, MAGE_TALENTS, ROGUE_TALENTS, PRIEST_TALENTS, WARLOCK_TALENTS, PALADIN_TALENTS, SHAMAN_TALENTS, DRUID_TALENTS };
/** Points spent in a tree to open each of its rows, per row above: 5, as WoW's, so the last opens with 30 (level 40). */
export const ROW_POINTS = 5;
export type Talents = Record<string, number>;

export const talent = (id: string, cls: ClassId = 'knight') => CLASS_TALENTS[cls].find(t => t.id === id) ?? Object.values(CLASS_TALENTS).flat().find(t => t.id === id);
/** The level of the first talent point (Steve, 2026-12-16: level 2 came so quickly that going back to the city for it
 *  felt strange; WoW's come from 10 too). */
export const TALENT_LEVEL = 10;
/** A talent point every level from TALENT_LEVEL, as WoW's (Steve 2026-12-19): 51 at level 60, of the 76 ranks in a tree. */
export const pointsAt = (level: number) => level < TALENT_LEVEL ? 0 : level - TALENT_LEVEL + 1;
export const spent = (t: Talents) => Object.values(t).reduce((a, b) => a + b, 0);
/** Points spent in one of a class's trees (in its rows above `tier`, if given). */
export const spentIn = (t: Talents, tree: number, cls: ClassId = 'knight', tier = Infinity) => CLASS_TALENTS[cls].filter(x => x.tree === tree && x.tier < tier).reduce((a, x) => a + (t[x.id] ?? 0), 0);
/** The points a row needs spent in its tree. */
export const rowGate = (tier: number): number => tier * ROW_POINTS;
/** Whether a tree's row is open: enough points spent in the rows above it. */
export const tierOpen = (t: Talents, tree: number, tier: number, cls: ClassId = 'knight') => spentIn(t, tree, cls, tier) >= rowGate(tier);
/** Why a talent can't be learned yet (or null if it can, points aside). */
export function talentLock(t: Talents, id: string, cls: ClassId = 'knight'): string | null {
  const d = CLASS_TALENTS[cls].find(x => x.id === id);
  if (!d) return 'unknown';
  return tierOpen(t, d.tree, d.tier, cls) ? null : `Needs ${rowGate(d.tier)} points in ${TREE_NAMES[cls][d.tree]}`;
}
/** The tree most of your points are in, if there is one: what you'd call yourself in WoW. */
export function mainTree(t: Talents, cls: ClassId): number | null {
  const n = [0, 1, 2].map(k => spentIn(t, k, cls)), most = Math.max(...n);
  return most > 0 && n.filter(x => x === most).length === 1 ? n.indexOf(most) : null;
}
/** Whether one more point can go into a talent. */
export const canLearn = (t: Talents, level: number, id: string, cls: ClassId = 'knight') => {
  const d = CLASS_TALENTS[cls].find(x => x.id === id);
  return !!d && (t[id] ?? 0) < d.max && spent(t) < pointsAt(level) && !talentLock(t, id, cls);
};

/** Keep only the ranks that are allowed, from the top rows down (too few points, or a tree since changed). */
export function validTalents(t: Talents | undefined, level: number, cls: ClassId = 'knight'): Talents {
  const out: Talents = {};
  for (const d of [...CLASS_TALENTS[cls]].sort((a, b) => a.tier - b.tier)) for (let r = 0; r < (t?.[d.id] ?? 0); r++) if (canLearn(out, level, d.id, cls)) out[d.id] = (out[d.id] ?? 0) + 1;
  return out;
}

/** Add effects together. */
export function addFx(...all: Effects[]): Effects {
  const out: Effects = {};
  for (const fx of all) for (const [k, v] of Object.entries(fx)) out[k as Effect] = (out[k as Effect] ?? 0) + (v as number);
  return out;
}
export const talentFx = (t: Talents, cls: ClassId = 'knight', style: Style = 'shield'): Effects =>
  addFx(...Object.entries(t).map(([id, r]) => { const d = talent(id, cls); return d && holding(d, style) ? Object.fromEntries(Object.entries(d.fx).map(([k, v]) => [k, v * r])) : {}; }));
/** Whether a talent works with the weapons in your hands (Talent.when). */
const holding = (d: Talent, style: Style) => !d.when || (d.when === 'one' ? style !== 'two' : style === d.when);

/** What the character brings into a run: level, XP, talents and gear's effects. */
export interface Build { works?: Works; bounty?: boolean; risen?: boolean; looks?: string[]; intro?: boolean; trained?: AbilityId[]; ranks?: Partial<Record<AbilityId, number>>; rides?: boolean; mount?: string; mounts?: string[]; pets?: string[]; skills?: string[]; level: number; xp: number; recent?: Recent; rageAbility?: RageAbility; talents?: Talents; kit?: Kit; style?: Style; cls?: ClassId; shot?: ShotWith; pet?: PetFamily | null; have?: Partial<Record<ItemKind, number>> }

/** XP for each kill, and how much each character level takes. */
export const XP: Record<EnemyType, number> = { fleetdefender: 4, scarletinfantry: 4, scarletmarksman: 4, scarletmedic: 4, scarletminer: 4, scarletpeasant: 3, scarletcaptain: 8, havenhorse: 4, thedamned: 7, throneservant: 7, cultzealot: 6, cultadherent: 6, plaguegnome: 5, pusthorror: 10, bloodknight: 7, darkmage: 7, tactician: 7, bonewhelp: 5, snobold: 5, champwarrior: 8, champwarlock: 7, champpaladin: 7, champrogue: 7, champpriest: 7, titankeeper: 8, compactbot: 7, mechagnome: 6, arachnobot: 8, bomberbot: 5, crushtentacle: 8, constellation: 7, leafent: 8, nexuslord: 7, eternityscion: 7, powerspark: 5, frostwarder: 7, lynx: 6, warbear: 8, doomfire: 9, reaverguard: 9, dragonturtle: 8, gronnpriest: 8, phantomguest: 6, spectralpatron: 6, operaplayer: 7, spectralcharger: 6, phasehound: 6, arcaneguard: 9, homunculus: 5, fleshbeast: 8, lairbrute: 9, hellwarder: 7, hellchanneler: 8, naxcult: 7, patchgolem: 8, livingmonstrosity: 8, necroknight: 8, naxxcaptain: 8, naxxknight: 7, bonyconstruct: 6, unholyaxe: 7, cavalier: 8, witheredmistress: 7, gurubashi: 7, gurubashaxe: 7, hakkaripriest: 7, gurubashberserker: 8, sonofhakkar: 7, qirajiwarrior: 8, swarmguard: 7, mindslayer: 8, obsidian: 9, eyetentacle: 6, clawtentacle: 6, flamewaker: 7, flamepriest: 7, moltengiant: 9, slaglord: 7, talonguard: 8, talonwing: 8, shardling: 6, spectralfootman: 6, phantommage: 6, ghostlypriest: 6, ruinsdweller: 6, ymirjar: 6, ymirjarseer: 6, ironvrykul: 6, runeconstruct: 6, irongiant: 8, crusher: 8, faceless: 7, diretroll: 6, fleshgiant: 7, argent: 5, argentpriest: 5, soulreaper: 6, centrifuge: 6, auchenai: 5, auchenaipriest: 5, wretched: 4, durnholde: 4, shivarra: 6, doomguard: 6, tempestgolem: 6, bogstrok: 5, boglurker: 5, fenray: 4, underbat: 4, frayer: 5, proteanhorror: 5, deathwatcher: 6, warhound: 4, infinite: 5, infinitecaster: 5, warboar: 4, frostwyrm: 7, stormrevenant: 5, stonerevenant: 5, flamerevenant: 5, waterrevenant: 5, deathknight: 5, ram: 4, eagle: 3, corehound: 6, silithidcolossus: 6, manawyrm: 4, anubisath: 6, eredar: 6, dragonhawk: 4, felorc: 5, felorccaster: 5, bloodelf: 4, bloodelfcaster: 4, demonhunter: 6, arakkoa: 4, arakkoamage: 4, ethereal: 4, etherealcaster: 4, broken: 4, brokenseer: 4, ganarg: 3, moarg: 6, terrorfiend: 6, voidwraith: 5, rockflayer: 5, fungalgiant: 6, colossus: 7, ravager: 4, helboar: 4, clefthoof: 6, talbuk: 4, elekk: 6, windroc: 3, warpstalker: 4, netherray: 4, netherdrake: 6, sporebat: 3, marshstrider: 5, moth: 3, hydra: 6, magnataur: 7, nerubian: 5, geist: 3, valkyr: 6, wolvar: 4, gorloc: 4, protodrake: 6, vrykul: 5, vrykulmaiden: 4, vrykulseer: 4, vargul: 5, kvaldir: 5, mammoth: 6, rhino: 6, shoveltusk: 5, irondwarf: 5, ironrunner: 4, drakkari: 4, drakkarioracle: 4, jormungar: 5, sapphirewasp: 3, frostgiant: 8, iceelemental: 6, ...Object.fromEntries(RIVAL_TYPES.map(t => [t, 16])) as Record<RivalType, number>, ...Object.fromEntries(GARRISON_TYPES.map(t => [t, GARRISON[t].xp])) as Record<GarrisonType, number>, gnometank: 5, gnomestrider: 3, gnomebot: 5, giraffe: 4, firehound: 3, arcaneelemental: 4, lostone: 3, earthen: 4, seagiant: 8, scarab: 3, threshadon: 5, duskzealot: 3, duskdoomsayer: 3, wyvern: 5, wargolem: 6, dragonspawn: 5, wyrmkin: 4, scalebane: 6, ...Object.fromEntries(GUARDIAN_IDS.map(g => [g, 60])) as Record<GuardianId, number>, sailback: 4, deadfurbolg: 4, frostsaber: 4, blackflamecaller: 4, blackdrakonid: 5, blackdrake: 5, blackwhelp: 3, shadowmage: 3, footpad: 2, jadeooze: 3, fencreeper: 4, cryptfiend: 6, mossflayer: 4, mosscannibal: 3, plaguehound: 4, trogg: 3, troggcaster: 3, dreadlord: 9, grub: 3, grubdevourer: 5, abomination: 6, abomspewer: 6, imp: 3, voidwalker: 5, gargoyle: 4, tarbeast: 4, bogbeast: 7, plaguebear: 5, plagueboar: 2, pactwarlock: 4, pactenforcer: 5, treant: 6, treantcaster: 6, faerie: 3, shredder: 7, pterrordax: 3, owl: 3, chimaera: 6, lion: 4, lioness: 3, hyena: 3, harvestgolem: 4, harvestwatcher: 6, windserpent: 3, skycoil: 6, vulture: 2, roc: 5, boar: 2, gnome: 2, sparkwright: 3, radguard: 3, gravewarden: 3, plaguebrewer: 3, necromancer: 4, deathstalker: 3, nightelf: 4, nightwarden: 60, jadelord: 62, nightelfdruid: 4, bear: 5, panther: 3, gryphon: 5, tiger: 4, hippogryph: 5, worg: 4, felhound: 5, worgen: 4, worgencaster: 4, banshee: 4, apparition: 4, scorpid: 4, serpent: 5, silithid: 3, silithidreaver: 6, silithidwasp: 2, crab: 3, turtle: 5, makrura: 3, makrurabrute: 5, crocolisk: 4, basilisk: 4, kodo: 6, thunderlizard: 5, furbolg: 4, furbolgshaman: 4, satyr: 4, satyrcaster: 4, satyrrogue: 4, succubus: 4, felguard: 6, dryad: 4, dryadthorn: 4, moonkin: 5, moonkincaster: 4, owlbeast: 7, goblin: 2, minion: 2, brute: 5, chieftain: 60, archer: 2, skelmage: 3, guard: 10, wolf: 2, hobgoblin: 5, goblincaster: 3, rat: 1, spider: 4, spiderlurker: 5, tarantula: 5, wasp: 2, snake: 4, frog: 1, zombie: 3, bandit: 2, woodbandit: 2, banditmage: 3, ogre: 10, ogremage: 8, bat: 2, nightwing: 5, prickling: 1, thornhulk: 5, snowling: 1, canyonwolf: 2, silvermane: 2, raider: 2, yeti: 5, sporeking: 60, lich: 60, bogtyrant: 60, sandreaver: 60, rimefiend: 60, orc: 3, stag: 4, zhevra: 4, borer: 4, lasher: 4, fox: 1, raptor: 2, ooze: 3, spikeooze: 2, tarooze: 4, mushnub: 1, mushbrute: 5, mirefin: 2, ghost: 2, wraith: 4, whelp: 3, drake: 5, golemling: 2, golem: 5, airelemental: 4, waterelemental: 4, rockelemental: 5, infernal: 6, giant: 9, witch: 3, bull: 5, strider: 2, armabee: 2, tribal: 2, monkroose: 5, birb: 1, wyrm: 60, hag: 60, thunderhoof: 60, witchdoctor: 60, harpy: 2, velociraptor: 2, trex: 8, triceratops: 5, stegosaurus: 5, parasaurolophus: 2, apatosaurus: 10, corsair: 2, finback: 2, jawbrute: 5, drowned: 2, gunner: 3, tentacle: 4, redgale: 60, naga: 3, kobold: 2, murloc: 2, tideseer: 3, rockcaller: 3, quilboar: 3, earthcaller: 3, nagacaster: 3, harpycaster: 3, drakonid: 5, drakonidcaster: 4, ironguard: 5, firebinder: 4, orccaster: 3, gnoll: 2, gnollmystic: 3, gnollbrute: 5, centaur: 5, ghoul: 3, centaurcaster: 4, centaurbrute: 7, troll: 3, trollaxe: 3, trollhexer: 3, foresttroll: 3, foresttrollaxe: 3, sandtroll: 3, sandtrollhexer: 3, matriarch: 60, tyrantking: 60, foresttrollhexer: 3, warlord: 60, tauren: 4, taurencaster: 4, gorilla: 4, silverback: 6, icetroll: 3, icetrollhexer: 3, crusader: 4, inquisitor: 4, buccaneer: 3, magus: 3 }; // (little: the quest gives most of a run's XP)
export { MAX_LEVEL };
/** (Growth with level goes at `pace`, tuning.ts.) */
/** A grind between levels: a pair of quests (one of each) at the run level meant for you gives about 580 XP on Run I
 *  (260 + 200, the Chieftain 60, the kills the rest), so a level takes about one and a half pairs up to level 11 (the amount needed grows at the
 *  same pace as the run levels' XP bonus, ×1.6 every 6 levels), and steadily more after (+12% more a level). */
/** XP from one level to the next. The first few come quickly (Steve, 2026-12-17: about 5 kills to level 2, 10 more to
 *  level 3; a starting zone's nearest mobs give about 2.3 XP each), so your first talents and the feel of levelling come
 *  early; from level 10 it's the grind. */
export const EARLY_XP = [200, 480, 720, 1000, 1800, 2300, 2800, 3300, 3750]; // (the first about the first quest, then a quest or so each to levels 3–5; from 5 on a climb to LEVELLING's own pace at 10, no level a wall after the one before: Steve 2026-12-25)
/** How many times level 20's work a level takes past it (LEVELLING.longer): 1.02 at 21, 2 at 59. */
const longer = (level: number) => { const [a, b, most] = LEVELLING.longer; return most ** (Math.max(0, level - a) / (b - a)); };
export const xpToNext = (level: number) => level < LEVELLING.from ? EARLY_XP[level - 1] : Math.round(LEVELLING.quests * QUEST.xp * mobScale(level).xp * longer(level) / 10) * 10; // (a level as many quests' XP at your level from LEVELLING.from, and past 20 a little more each: Steve 2026-12-25)
/** Each level past the first also raises the character's attributes (BASE_STATS in loot.ts: +3 Strength, +2 Stamina,
 *  +1 Agility, +1 Spirit), which is +3% damage, +4 health, +0.4% crit and 3% faster health back. */

/** How a mob's health, damage and XP grow: ×1.5, ×1.35 and ×1.6 every six levels. */
export const RUN = { hp: 1.5, damage: 1.35, xp: 1.6 };
/** How hard rank `rank` of an ability hits, as everything does halfway to its next rank (RANK.every ÷ 2 levels on from
 *  the level it comes at), against a level-1 one: mods().rank divides this by your level's. The trainer shows what a
 *  new rank adds as this against the one before (Steve 2026-12-18: "show what extra it does compared to the previous
 *  rank, like gear comparisons do"). */
export const rankPower = (id: AbilityId, rank: number) => {
  const levels = rankLevels(id), at = levels[Math.min(levels.length, Math.max(1, rank)) - 1];
  return Math.pow(RUN.hp, (pace(Math.min(MAX_LEVEL, at + RANK.every / 2)) - 1) / 6);
};
/** What a rank adds to the one before's damage, as a fraction (0.34: a third more); 0 for rank 1 or an unranked move. */
export const rankGain = (id: AbilityId, rank: number) => rank < 2 || rankLevels(id).length < rank ? 0 : rankPower(id, rank) / rankPower(id, rank - 1) - 1;
export const runScale = (n: number) => ({ hp: Math.pow(RUN.hp, n - 1), damage: Math.pow(RUN.damage, n - 1), xp: Math.pow(RUN.xp, n - 1) }); // (n steps of six levels, plus one)
/** Mob levels, as in WoW. Every mob in a zone is of its one level (ZONE_LEVEL); a boss there fights as
 *  one 3 above it and his guards 2 (`Enemy.lift`), as do those in a dungeon, whose levels say so. A mob's health, damage and XP grow with its level (×1.5, ×1.35 and ×1.6 every
 *  six levels, the same as from one run level to the next), and the gap between its level and yours colours its level
 *  and changes the fight both ways, by `step` a level (each way capped):
 *  grey (10+ below: no contest, no XP), green (3–9 below: easy), white (within 2), red (3–9 above: hard),
 *  skull (10+ above: certain death). */
export const MOB = { hp: 3, band: 8, step: 1.12, dealt: [0.25, 3] as const, taken: [0.25, 4] as const, grey: -10, green: -3, red: 3, skull: 10, xpDown: 0.12, xpUp: 0.05, xpRed: 0.15, xpMin: 0.1, xpMax: 1.3, xpRedMax: 2.2, greyQuest: 0.05, outgrown: 0.2 };
export type Con = 'grey' | 'green' | 'white' | 'red' | 'skull';
export const con = (mob: number, me: number): Con => {
  const d = mob - me;
  return d <= MOB.grey ? 'grey' : d <= MOB.green ? 'green' : d < MOB.red ? 'white' : d < MOB.skull ? 'red' : 'skull';
};
const clamp = (v: number, [lo, hi]: readonly [number, number]) => Math.min(hi, Math.max(lo, v));
/** What your hits do to a mob of `mob` level (×), and what its hits do to you (×). */
export const dealtBy = (mob: number, me: number) => clamp(Math.pow(MOB.step, me - mob), MOB.dealt);
export const takenFrom = (mob: number, me: number) => clamp(Math.pow(MOB.step, mob - me), MOB.taken);
/** The hit table against a mob `gap` levels above you (below: negative), as Classic WoW's (LEVEL_GAP): your chance to
 *  miss, and its to dodge and parry (`parry` only if it's armed; `kind` spell: a miss is a resist, no dodge or parry;
 *  ranged: no parry). */
export const hitTable = (gap: number, kind: 'melee' | 'ranged' | 'spell', armed: boolean) => {
  const G = LEVEL_GAP, far = gap >= G.far;
  if (kind === 'spell') return { miss: Math.min(G.spellMax, Math.max(G.spellMin, far ? G.spellFar + G.spellFarPer * (gap - G.far) : G.spell + G.spellPer * gap)), dodge: 0, parry: 0 };
  const near = Math.max(0, G.dodge + G.dodgePer * gap);
  return {
    miss: far ? G.missFar + G.missFarPer * gap : Math.max(0, G.miss + G.missPer * gap),
    dodge: Math.max(DEFENCE.mobMin, near),
    parry: kind === 'melee' && armed ? (far ? G.parryFar + G.parryFarPer * (gap - G.far) : near) : 0,
  };
};
/** A glancing blow (auto-attack swings only): its chance against a mob `gap` levels above you, and the share of the
 *  hit it does, `lo` to `hi` (rolled between). */
export const glancing = (gap: number) => {
  const G = LEVEL_GAP, d = 5 * gap, [la, lb, lm] = G.glanceLo, [ha, hb, hmin, hmax] = G.glanceHi;
  return { chance: Math.min(1, Math.max(0, G.glance + G.glancePer * gap)), lo: Math.max(0.01, Math.min(lm, la - lb * d)), hi: Math.max(hmin, Math.min(hmax, ha - hb * d)) };
};
/** A mob `gap` levels above you: its chance to crush you (×LEVEL_GAP.crushMult), none under three above. */
export const crushing = (gap: number) => gap >= LEVEL_GAP.far ? Math.min(1, LEVEL_GAP.crush + LEVEL_GAP.crushPer * (gap - LEVEL_GAP.far)) : 0;
/** Mobs below level 10 are gentler, to learn on: `EASY` of the health and damage (and a new character's quests ask half),
 *  the rest coming back a little each level to `full` (all at once, on top of the fourth mob in each pack, level 10 was
 *  much the deadliest: the bot playtest, 2026-12-23). */
export const EASY = { below: 10, full: 15, hp: 0.7, damage: 0.7 };
const eased = (level: number, share: number) => share + (1 - share) * Math.min(1, Math.max(0, (level - EASY.below + 1) / (EASY.full - EASY.below + 1)));
export const mobScale = (level: number) => { const p = pace(Math.max(1, level)); return { hp: ARPG.hp * MOB.hp * Math.pow(RUN.hp, (p - 1) / 6) * eased(level, EASY.hp), damage: ARPG.damage * Math.pow(RUN.damage, (p - 1) / 6) * eased(level, EASY.damage), xp: ARPG.xp * Math.pow(RUN.xp, (p - 1) / 6) }; };
/** XP for a kill (or quest) of `mob` level: falling away fast below you (−12% a level, to a tenth) so lower runs
 *  aren't worth farming, a little more above (+5% a level, to ×1.3), none for grey (a grey quest a twentieth). `zone`: out in
 *  the zones a red one pays for its danger (+15% a level from the first, to ×2.2). */
export const xpFor = (mob: number, me: number, quest = false, zone = false) => {
  const d = mob - me;
  if (con(mob, me) === 'grey') return quest ? MOB.greyQuest : 0;
  if (zone && d >= MOB.red) return Math.min(MOB.xpRedMax, 1 + MOB.xpRed * d);
  return d < 0 ? Math.max(MOB.xpMin, 1 + MOB.xpDown * d) : Math.min(MOB.xpMax, 1 + MOB.xpUp * d);
};
/** How many times its type's XP a kill pays a character of level `me`: ARPG.kill in the first levels, easing to half that (LEVELLING.kill) by level 20. */
export const killPay = (me: number) => ARPG.kill * LEVELLING.kill ** Math.max(0, Math.min(1, (me - LEVELLING.ease[0]) / (LEVELLING.ease[1] - LEVELLING.ease[0])));
/** (The first Questfall's zones, a band of levels each:) XP in a zone you've outgrown, your level past the top of its band (Steve 2026-12-18: "heavily
 *  reduced"): `outgrown` of it, on top of `xpFor`. */
export const outgrownXp = (base: number, me: number) => me > Math.min(MAX_LEVEL, base + MOB.band) ? MOB.outgrown : 1;
/** A camp's mobs' level from the band's bottom `base` (heavies a level up), and a boss's and his guards'. */
export const campLevel = (base: number, tier: number, heavy = false) => Math.min(MAX_LEVEL, base + Math.min(MOB.band, Math.round(tier * MOB.band / 3) + (heavy ? 1 : 0)));
/** A boss's level (and his guards'), from his quest's. */
export const bossLevel = (questLevel: number, guard = false) => Math.min(MAX_LEVEL + 2, questLevel + (guard ? 2 : 3));
/** A quest's level: yours, within the zone's band (from `base`), so a zone's quests go green, then grey, as you outgrow it. */
export const questLevel = (base: number, me: number) => Math.min(base + MOB.band, Math.max(base, me));

/** Quests: each run starts with one, to collect so many of something from one kind of mob (each kill of that kind has
 *  `chance` to give one). Finishing it gives a chunk of XP (`QUEST.xp`, × the run level's XP) and the Chieftain rises
 *  where you are; killing him completes the run. A run's quest is picked from those the map has enough mobs for. */
/** Quests, one after another for as long as the run goes on (a new one is taken up as soon as one's done), picked at
 *  random from those the map has enough of the right mobs for (never the same twice running). A **collect** quest asks
 *  for so many of something from one kind of mob (each kill has `chance` to give one); a **Chieftain** quest asks you
 *  to slay so many of one kind of mob, then he rises, and defeating him finishes it. Each finished quest gives its XP
 *  (× the run level's XP) and a reward item (a blue `LOOT.blueChance` of the time). */
export type QuestId = `guardian_${GuardianId}` | `assault_${Garrisoned}` | 'havenarrows' | 'lightspoint' | 'crusaderskulls' | 'crusadecitizens' | 'havenbridles' | 'crusadesoldiers' | 'legionseals' | 'chiefFelguards' | 'barbedwhips' | 'chiefSuccubi' | 'snoboldtribute' | 'chiefSnobolds' | 'amaniLynx' | 'amaniBears' | 'sunwellDoomfire' | 'chiefTurtles' | 'gronnbeads' | 'dancecards' | 'chiefOpera' | 'arcanecores' | 'chiefFleshbeasts' | 'chiefBrutes' | 'wardkeys' | 'chiefNaxxKnights' | 'patchthread' | 'cultvows' | 'chiefUnholyAxes' | 'chiefGurubash' | 'gravewraps' | 'bijous' | 'bloodscales' | 'chiefQiraj' | 'scarabcoins' | 'chiefObsidian' | 'chiefTentacles' | 'waxseals' | 'chiefMoulten' | 'coreslag' | 'chiefTalons' | 'shardchips' | 'chiefPhantoms' | 'dwellerfins' | 'ymirhelms' | 'chiefYmirhar' | 'constructrunes' | 'chiefRuneconstructs' | 'ironrivets' | 'chiefIronVrykul' | 'diretusks' | 'argentfavours' | 'chiefArgents' | 'soulchains' | 'chiefSoulguards' | 'centrirings' | 'soulprisms' | 'chiefAuchenay' | 'manacrystals' | 'chiefWretched' | 'durnholdkeys' | 'chiefDurnhold' | 'infinitesands' | 'chiefInfinite' | 'houndcollars' | 'bogstrockclaws' | 'chiefBogstrocks' | 'frayerpetals' | 'chiefFrayers' | 'golemcores' | 'horrorteeth' | 'raylights' | 'batskins' | 'chiefEagles' | 'warplates' | 'chiefWarBoars' | 'manaessence' | 'chiefManaWyrms' | 'wyrmbones' | 'revenantplates' | 'chiefRevenants' | 'runeblades' | 'chiefDeathKnights' | 'ramhorns' | 'eaglefeathers' | 'bloodvials' | 'chiefFelOrcs' | 'sunfurysigils' | 'chiefBloodElves' | 'ravenplumes' | 'chiefArakkoa' | 'etherealwraps' | 'chiefEthereals' | 'murkbeads' | 'chiefBroken' | 'felgears' | 'chiefMoarg' | 'huntertattoos' | 'chiefDemonHunters' | 'fiendteeth' | 'chiefTerrorfiends' | 'voidshreds' | 'chiefVoidwraiths' | 'flayershards' | 'chiefRockflayers' | 'giantspores' | 'chiefFungalGiants' | 'chiefColossi' | 'ravagerlegs' | 'chiefRavagers' | 'hellboarribs' | 'chiefHellboars' | 'clefthide' | 'chiefClefthoofs' | 'talbukhorns' | 'chiefTalbuks' | 'elekktusks' | 'windrocfeathers' | 'chiefWindrocs' | 'warpscales' | 'chiefWarpstalkers' | 'raybulbs' | 'chiefNetherRays' | 'netherscales' | 'batspores' | 'chiefSporebats' | 'walkersacs' | 'mothsilk' | 'chiefMoths' | 'chiefHydras' | 'tuskrings' | 'chiefMagnataurs' | 'chitinplates' | 'chiefNerubians' | 'nooses' | 'chiefGeists' | 'valkyrfeathers' | 'chiefValkyr' | 'wolvarteeth' | 'chiefWolvar' | 'gorlocpearls' | 'chiefGorlocs' | 'protoscales' | 'chiefProtodrakes' | 'beardrings' | 'chiefVrykul' | 'ribembers' | 'chiefVargul' | 'kvaldirkelp' | 'chiefKvaldir' | 'mammothwool' | 'chiefMammoths' | 'rhinohorns' | 'chiefRhinos' | 'tuskscoops' | 'chiefShoveltusks' | 'ironrunes' | 'chiefIronDwarves' | 'mojophials' | 'chiefDrakkari' | 'icefangs' | 'chiefJormungar' | 'sapphirewings' | 'chiefSapphireWasps' | 'frosthearts' | 'chiefFrostGiants' | 'icecores' | 'chiefIceElementals' | 'wyrmtalons' | 'chiefDragonspawn' | 'letter' | 'trainer' | 'talents' | 'market' | 'sailspines' | 'chiefBaskers' | 'insignia' | 'chiefCrusade' | 'bossFelwood' | 'livingmoss' | 'chiefFlayers' | 'fiendcarapace' | 'chiefCryptfiends' | 'mosscharms' | 'chiefMossrot' | 'plaguefangs' | 'stoneshards' | 'chiefTroggs' | 'dreadsignets' | 'chiefDreadlords' | 'grubichor' | 'chiefGrubs' | 'meathooks' | 'chiefAboms' | 'imphorns' | 'felcores' | 'chiefInfernals' | 'imphorns' | 'voidessence' | 'chiefVoidwalkers' | 'gargoyletalons' | 'chiefGargoyles' | 'pitchglobs' | 'chiefTarbeasts' | 'blightpelts' | 'blighttusks' | 'chiefBlight' | 'pactsigils' | 'chiefPact' | 'owlbeasttalons' | 'chiefOwlbeasts' | 'chimaerahorns' | 'chiefChimaeras' | 'livingbark' | 'chiefTreants' | 'glands' | 'chiefLizards' | 'faeriewings' | 'chiefFaeries' | 'sawblades' | 'chiefShredders' | 'veils' | 'chiefBanshees' | 'starfallen' | 'chiefStarfallen' | 'pterrorscales' | 'chiefPterrordax' | 'stonetears' | 'chiefGiants' | 'owlplumes' | 'chiefOwls' | 'chimaerahorns' | 'chiefChimaeras' | 'kodohorns' | 'chiefKodos' | 'hoodscales' | 'chiefHooded' | 'lionmanes' | 'chiefLions' | 'hyenamanes' | 'chiefHyenas' | 'chimaerahorns' | 'chiefChimaeras' | 'chitin' | 'chiefSilithids' | 'dryadblooms' | 'chiefDryads' | 'golemcogs' | 'chiefGolems' | 'pantherpelts' | 'chiefPanthers' | 'gorillafangs' | 'chiefGorillas' | 'moonkinfeathers' | 'chiefMoonkin' | 'chiefBats' | 'gryphonquills' | 'chiefGryphons' | 'serpentcrests' | 'chiefSerpents' | 'chiefOozes' | 'crabclaws' | 'chiefCrabs' | 'crocteeth' | 'chiefCrocs' | 'crystals' | 'chiefBasilisks' | 'carrion' | 'chiefVultures' | 'venomsacs' | 'chiefScorpids' | 'scutes' | 'chiefSnapjaws' | 'pincers' | 'chiefMakrura' | 'boartusks' | 'chiefBoars' | 'grizzlypelts' | 'chiefBears' | 'tigerpelts' | 'saberpelts' | 'chiefSabers' | 'creeperroots' | 'chiefCreepers' | 'chiefTigers' | 'hippofeathers' | 'chiefHippogryphs' | 'worgpelts' | 'chiefWorgs' | 'feltendrils' | 'chiefFelhounds' | 'worgenclaws' | 'chiefWorgen' | 'satyrhorns' | 'chiefSatyrs' | 'necklaces' | 'chiefFurbolgs' | 'plaguevials' | 'grimoire' | 'fetishes' | 'bones' | 'moonsilver' | 'chiefElves' | 'bossMoonwood' | 'manes' | 'ears' | 'pelts' | 'tusks' | 'tails' | 'silk' | 'chiefSpiders' | 'stingers' | 'fangs' | 'hearts' | 'talons' | 'scarves' | 'spines' | 'furs' | 'axes' | 'chiefRaiders' | 'chiefSnakes' | 'chiefBandits' | 'chiefGoblins' | 'chiefWolves' | 'chiefDead' | 'chiefHobs' | 'hides' | 'batwings' | 'chiefOgres' | 'beads' | 'antlers' | 'claws' | 'slime' | 'caps' | 'scales' | 'ectoplasm' | 'chiefOrcs' | 'chiefGhosts' | 'dragonscales' | 'cores' | 'charms' | 'horns' | 'beaks' | 'chiefStriders' | 'masks' | 'feathers' | 'plumes' | 'sickles' | 'plates' | 'chiefRaptors' | 'chiefWhelps' | 'chiefBulls' | 'chiefTribe' | 'bossPeaks' | 'bossHaunted' | 'bossPlains' | 'bossJungle'
  | 'chiefHarpies' | 'bossCanyons' | 'bossCrater' | 'bossPlague' | 'bossHinterlands' | 'doubloons' | 'ink' | 'pearls' | 'candles' | 'windmotes' | 'chiefSandgales' | 'livingwater' | 'chiefBrinecrests' | 'livingstone' | 'chiefCragfists' | 'cogs' | 'quills' | 'murlocfins' | 'trolltusks' | 'tufts' | 'sigils' | 'ingots' | 'chiefDrowned' | 'bossCove'
  | 'frogleg' | 'zhevrahooves' | 'borerplates' | 'lasherpetals' | 'chiefLashers' | 'golemrunes' | 'chiefWarGolems' | 'wyvernstings' | 'chiefWyverns' | 'threshercrests' | 'chiefThreshers' | 'browgems' | 'chiefEarthen' | 'bonecharms' | 'chiefLostOnes' | 'tankvalves' | 'chiefTanks' | 'sentrylamps' | 'chiefSentries' | 'nullcoils' | 'chiefBots' | 'giraffetails' | 'chiefGiraffes' | 'emberfangs' | 'chiefHounds' | 'leycrystals' | 'chiefRemnants' | 'seashells' | 'chiefSeaGiants' | 'scarabcases' | 'chiefScarabs' | 'dusktracts' | 'chiefDuskhammer' | 'chiefBorers' | 'chiefZhevras' | 'heartwood' | 'frosttufts' | 'dustpelts' | 'silverpelts' | 'chiefSilvermanes' | 'foxbrush' | 'shells' | 'monkroose' | 'dinohides' | 'fins' | 'chiefYetis' | 'chiefGnomes' | 'chiefCorsairs' | 'chiefNaga' | 'chiefTrolls' | 'chiefRaptorPacks' | 'chiefDwarves' | 'chiefGolems' | 'chiefQuill' | 'chiefTauren' | 'chiefZombies' | 'chiefMurlocs' | 'chiefDeathless' | 'chiefCentaurs' | 'chiefKobolds' | 'chiefGnolls' | 'bowstrings' | 'chiefSkelmages' | 'chiefGhouls' | 'seeds' | 'chiefSentinels' | 'chiefStags'
  | 'bossForest' | 'bossCave' | 'bossCrypt' | 'bossSwamp' | 'bossDesert' | 'bossSnow'
  | 'stolencrates' | 'stolenore' | 'meadowbloom' | 'mirecaps' | 'gravemoss' | 'sunthistle' | 'frostbloom' | 'starlilies' | 'bloodvine' | 'driftcargo'
  | 'torchtents' | 'holywater' | 'felcauldrons' | 'charges' | 'waymarkers' | 'proclamations' | 'snares'
  | 'dispatch' | 'provisions' | 'poultice' | 'letters'
  | 'dragonhawkdown' | 'chiefDragonhawks' | 'lynxcollars' | 'sunhawkmissives' | 'chiefSunhawks' | 'everblooms' | 'ghostcaps' | 'azurescrap' | 'redcrystals'
  | 'wantedEdric' | 'wantedSilas';
/** The kinds of quest (Steve, 2026-12-17, WoW's: objects in the world and deliveries as well as kills). **gather**:
 *  things lying in the world (crates, herbs) picked up by walking to each and pressing Loot (or tapping it); **use**:
 *  the quest's item used on things in the world (a torch on their tents, holy water on the graves), one press each by
 *  them, which brings their camp down on you; **deliver**: something carried to someone out in the zone, at one of its
 *  landmarks, handed in to them (who then has quests of their own: a chain led across the zone). */
export type QuestKind = 'collect' | 'slay' | 'boss' | 'gather' | 'use' | 'deliver' | 'explore' | 'wanted';
export interface QuestDef {
  id: QuestId; kind: QuestKind; name: string;
  item: string; items: string; // what's collected (collect) or what the count says (slay: "Goblins slain"; boss: his name)
  off?: true; // never offered: a boss not yet rebuilt WoW-style (Steve, 2026-12-14), his code kept for when he is, or an objective WoW never had (Steve, 2026-12-17)
  in?: ZoneId; // a guardian's quest: his zone, and only there (guardians.ts)
  ground?: Ground; // a boss quest: whose ground he waits on (in his lair: the forest's ruins, or the far room of an area)
  need: number; chance: number; from: EnemyType[]; xp: number;
  /** Against a town or post of the other side's (assaults.ts): the people who hold it. As it's given, `held`: the place, whose guards alone count. */
  assault?: Garrisoned; held?: string;
  /** gather and use: the model of the things (public/models/props, or 'poster'), where they lie ('camps': round camps of
   *  `from`; 'open': about the zone's open country; 'marks': one by each of several landmarks), and the zones they're
   *  found in, by look or by the zone itself (none: any wild zone with camps of `from`), but for those in `not`. use: what it says to do ("Burn {n} war tents"), the item
   *  used (none: by hand) and how it looks done. */
  thing?: string; lie?: 'camps' | 'open' | 'marks'; zones?: (DungeonKind | ZoneId)[]; not?: ZoneId[]; ask?: string; tool?: string; fx?: 'fire' | 'holy' | 'plant' | 'tear';
  /** wanted (Steve 2026-12-18, from a WoW clip's "Bounty on Garrick Padfoot"): a named outlaw always to be found at one
   *  of the zone's landmarks (`mark`) with a `guard` by him, no summoning; his head (`item`) looted from his body.
   *  He's one of `type` (its model and blows), tougher (WANTED), carrying a torch if `torch`. */
  outlaw?: { name: string; type: EnemyType; guard: EnemyType; mark: string; torch?: true };
}
/** Whether a quest's count goes up from kills (its mobs must be about in numbers for it to be given). */
export const killQuest = (q: QuestDef) => q.kind === 'collect' || q.kind === 'slay';
const SKELETONS: EnemyType[] = ['minion', 'archer', 'skelmage', 'brute'];
/** Whose camps the objects of a gather or use quest lie round. */
const RAIDERS: EnemyType[] = ['bandit', 'woodbandit', 'banditmage', 'footpad', 'shadowmage', 'gnoll', 'gnollmystic', 'gnollbrute', 'goblin', 'goblincaster', 'hobgoblin', 'raider', 'corsair', 'buccaneer', 'jawbrute', 'magus', 'murloc', 'tideseer'];
const DIGGERS: EnemyType[] = ['kobold', 'rockcaller', 'trogg', 'troggcaster', 'gnome', 'sparkwright', 'radguard', 'ironguard', 'firebinder'];
const WARBANDS: EnemyType[] = ['orc', 'orccaster', 'centaur', 'centaurcaster', 'centaurbrute', 'quilboar', 'earthcaller', 'tribal', 'troll', 'trollaxe', 'trollhexer', 'foresttroll', 'foresttrollaxe', 'foresttrollhexer', 'sandtroll', 'sandtrollhexer', 'ogre', 'ogremage', 'tauren', 'taurencaster', 'gnoll', 'gnollmystic', 'gnollbrute'];
const RESTLESS: EnemyType[] = [...SKELETONS, 'zombie', 'ghoul', 'ghost', 'wraith', 'banshee', 'mossflayer', 'mosscannibal', 'gravewarden', 'deathstalker'];
const FEL: EnemyType[] = ['satyr', 'satyrcaster', 'satyrrogue', 'imp', 'pactwarlock', 'pactenforcer', 'felhound', 'infernal', 'voidwalker', 'dreadlord', 'plaguebrewer', 'necromancer'];
const ZEALOTS: EnemyType[] = ['duskzealot', 'duskdoomsayer', 'bandit', 'woodbandit', 'banditmage', 'footpad', 'shadowmage', 'crusader', 'inquisitor', 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletmedic', 'pactwarlock', 'pactenforcer', 'necromancer'];
const PROWLERS: EnemyType[] = ['wolf', 'worg', 'hyena', 'lion', 'lioness', 'tiger', 'panther', 'bear', 'canyonwolf', 'silvermane', 'fox', 'boar'];
/** What every quest against the other side's towns has in common. */
const assault = { kind: 'slay', item: '{tag} guard slain', items: '{tag} guards', need: 7, chance: 1, xp: 260 } as const;
export const QUESTS: QuestDef[] = [
  // Each zone's guardian, waiting in its lair (guardians.ts): in place of the boss of its look.
  ...GUARDIAN_IDS.map((g): QuestDef => ({ id: `guardian_${g}`, kind: 'boss', name: GUARDIANS[g].name, item: GUARDIANS[g].name, items: GUARDIANS[g].name, need: 1, chance: 1, from: [g], xp: 520, in: GUARDIANS[g].zone })),
  { id: 'bones', kind: 'collect', name: 'Rattling Bones', item: 'Skeleton bone', items: 'Skeleton bones', need: 10, chance: 0.65, from: SKELETONS, xp: 260 },
  { id: 'ears', kind: 'collect', name: 'Goblin Trophies', item: 'Goblin ear', items: 'Goblin ears', need: 12, chance: 0.45, from: ['goblin', 'goblincaster'], xp: 260 },
  { id: 'pelts', kind: 'collect', name: 'Grey Pelts', item: 'Wolf pelt', items: 'Wolf pelts', need: 8, chance: 0.5, from: ['wolf'], xp: 260 },
  { id: 'tails', kind: 'collect', name: 'Rat Tails', item: 'Rat tail', items: 'Rat tails', need: 10, chance: 0.65, from: ['rat'], xp: 260 },
  { id: 'silk', kind: 'collect', name: 'Spider Silk', item: 'Silk gland', items: 'Silk glands', need: 5, chance: 0.7, from: ['spider', 'spiderlurker', 'tarantula'], xp: 260 },
  { id: 'stingers', kind: 'collect', name: 'Wasp Stingers', item: 'Stinger', items: 'Stingers', need: 10, chance: 0.6, from: ['wasp'], xp: 260 },
  { id: 'hoodscales', kind: 'collect', name: 'Hood Scales', item: 'Hood scale', items: 'Hood scales', need: 6, chance: 0.6, from: ['serpent'], xp: 260 },
  { id: 'fangs', kind: 'collect', name: 'Venom Fangs', item: 'Adder fang', items: 'Adder fangs', need: 6, chance: 0.6, from: ['snake'], xp: 260 },
  { id: 'hearts', kind: 'collect', name: 'Rotting Hearts', item: 'Rotting heart', items: 'Rotting hearts', need: 8, chance: 0.6, from: ['zombie'], xp: 260 },
  { id: 'talons', kind: 'collect', name: 'Ghoul Talons', item: 'Ghoul talon', items: 'Ghoul talons', need: 10, chance: 0.6, from: ['ghoul'], xp: 260 },
  { id: 'insignia', kind: 'collect', name: 'Oathbreaker', item: 'Crimson insignia', items: 'Crimson insignia', need: 10, chance: 0.55, from: ['crusader', 'inquisitor'], xp: 260 },
  { id: 'scarves', kind: 'collect', name: 'Bandit Colours', item: 'Bandit scarf', items: 'Bandit scarves', need: 10, chance: 0.55, from: ['bandit', 'woodbandit', 'banditmage', 'footpad', 'shadowmage'], xp: 260 },
  { id: 'serpentcrests', kind: 'collect', name: 'Crests of the Wind', item: 'Serpent crest', items: 'Serpent crests', need: 8, chance: 0.55, from: ['windserpent', 'skycoil'], xp: 260 },
  { id: 'glands', kind: 'collect', name: 'Lightning Glands', item: 'Lightning gland', items: 'Lightning glands', need: 6, chance: 0.6, from: ['thunderlizard'], xp: 260 },
  { id: 'kodohorns', kind: 'collect', name: 'Kodo Horns', item: 'Kodo horn', items: 'Kodo horns', need: 6, chance: 0.6, from: ['kodo'], xp: 260 },
  { id: 'stonetears', kind: 'collect', name: 'Stonetears', item: 'Stonetear', items: 'Stonetears', need: 5, chance: 0.6, from: ['giant'], xp: 280 },
  { id: 'livingmoss', kind: 'collect', name: 'Living Moss', item: 'Clump of living moss', items: 'Clumps of living moss', need: 6, chance: 0.6, from: ['bogbeast'], xp: 270 },
  { id: 'sailspines', kind: 'collect', name: 'Sail Spines', item: 'Sail spine', items: 'Sail spines', need: 8, chance: 0.6, from: ['sailback'], xp: 260 },
  { id: 'pitchglobs', kind: 'collect', name: 'Pitch Globs', item: 'Pitch glob', items: 'Pitch globs', need: 6, chance: 0.6, from: ['tarbeast'], xp: 270 },
  { id: 'creeperroots', kind: 'collect', name: 'Root Cause', item: 'Creeper root', items: 'Creeper roots', need: 6, chance: 0.6, from: ['fencreeper'], xp: 270 },
  { id: 'crystals', kind: 'collect', name: 'Crystal Harvest', item: 'Basilisk crystal', items: 'Basilisk crystals', need: 8, chance: 0.6, from: ['basilisk'], xp: 260 },
  { id: 'crocteeth', kind: 'collect', name: 'Crocolisk Teeth', item: 'Crocolisk tooth', items: 'Crocolisk teeth', need: 8, chance: 0.6, from: ['crocolisk'], xp: 260 },
  { id: 'pincers', kind: 'collect', name: 'Makrura Pincers', item: 'Makrura pincer', items: 'Makrura pincers', need: 8, chance: 0.55, from: ['makrura', 'makrurabrute'], xp: 260 },
  { id: 'scutes', kind: 'collect', name: 'Snapjaw Scutes', item: 'Spiked scute', items: 'Spiked scutes', need: 6, chance: 0.6, from: ['turtle'], xp: 260 },
  { id: 'crabclaws', kind: 'collect', name: 'Crawler Claws', item: 'Crawler claw', items: 'Crawler claws', need: 8, chance: 0.6, from: ['crab'], xp: 260 },
  { id: 'chitin', kind: 'collect', name: 'Light Armour', item: 'Chitin shard', items: 'Chitin shards', need: 10, chance: 0.55, from: ['silithid', 'silithidreaver', 'silithidwasp'], xp: 260 },
  { id: 'venomsacs', kind: 'collect', name: 'Scorpid Venom', item: 'Venom sac', items: 'Venom sacs', need: 8, chance: 0.6, from: ['scorpid'], xp: 260 },
  { id: 'spines', kind: 'collect', name: 'Cactus Spines', item: 'Spine', items: 'Spines', need: 10, chance: 0.65, from: ['prickling'], xp: 260 },
  { id: 'worgpelts', kind: 'collect', name: 'Worg Pelts', item: 'Worg pelt', items: 'Worg pelts', need: 6, chance: 0.6, from: ['worg'], xp: 260 },
  { id: 'voidessence', kind: 'collect', name: 'Essence of the Void', item: 'Void essence', items: 'Void essences', need: 8, chance: 0.6, from: ['voidwalker'], xp: 260 },
  { id: 'starfallen', kind: 'collect', name: 'Highborne Essence', item: 'Highborne essence', items: 'Highborne essences', need: 8, chance: 0.6, from: ['apparition'], xp: 260 },
  { id: 'dreadsignets', kind: 'collect', name: 'Signets of Dread', item: 'Dread signet', items: 'Dread signets', need: 4, chance: 0.75, from: ['dreadlord'], xp: 280 },
  { id: 'felcores', kind: 'collect', name: 'Smouldering Fel Cores', item: 'Fel core', items: 'Fel cores', need: 5, chance: 0.7, from: ['infernal'], xp: 260 },
  { id: 'fiendcarapace', kind: 'collect', name: 'Fiend Carapace', item: 'Carapace shard', items: 'Carapace shards', need: 8, chance: 0.6, from: ['cryptfiend'], xp: 260 },
  { id: 'gargoyletalons', kind: 'collect', name: 'Gargoyle Talons', item: 'Gargoyle talon', items: 'Gargoyle talons', need: 8, chance: 0.6, from: ['gargoyle'], xp: 260 },
  { id: 'veils', kind: 'collect', name: 'Shreds of the Veil', item: 'Banshee veil', items: 'Banshee veils', need: 8, chance: 0.55, from: ['banshee'], xp: 260 },
  { id: 'mosscharms', kind: 'collect', name: 'Grave-Moss Charms', item: 'Grave-moss charm', items: 'Grave-moss charms', need: 8, chance: 0.6, from: ['mossflayer', 'mosscannibal'], xp: 260 },
  { id: 'meathooks', kind: 'collect', name: 'Butcher\'s Hooks', item: 'Rusted meat hook', items: 'Rusted meat hooks', need: 6, chance: 0.6, from: ['abomination', 'abomspewer'], xp: 260 },
  { id: 'worgenclaws', kind: 'collect', name: 'Worgen Claws', item: 'Worgen claw', items: 'Worgen claws', need: 8, chance: 0.55, from: ['worgen', 'worgencaster'], xp: 260 },
  { id: 'hippofeathers', kind: 'collect', name: 'Hippogryph Feathers', item: 'Hippogryph feather', items: 'Hippogryph feathers', need: 8, chance: 0.6, from: ['hippogryph'], xp: 260 },
  { id: 'hyenamanes', kind: 'collect', name: 'Bristly Manes', item: 'Bristly mane', items: 'Bristly manes', need: 8, chance: 0.6, from: ['hyena'], xp: 240 },
  { id: 'lionmanes', kind: 'collect', name: 'Lion Pelts', item: 'Lion pelt', items: 'Lion pelts', need: 8, chance: 0.6, from: ['lion', 'lioness'], xp: 260 },
  { id: 'tigerpelts', kind: 'collect', name: 'Striped Pelts', item: 'Striped pelt', items: 'Striped pelts', need: 8, chance: 0.6, from: ['tiger'], xp: 260 },
  { id: 'saberpelts', kind: 'collect', name: 'Pale as Morning', item: 'Sabercat pelt', items: 'Sabercat pelts', need: 8, chance: 0.6, from: ['frostsaber'], xp: 260 },
  { id: 'silverpelts', kind: 'collect', name: 'Silvermane Pelts', item: 'Silvermane pelt', items: 'Silvermane pelts', need: 8, chance: 0.5, from: ['silvermane'], xp: 260 },
  { id: 'gryphonquills', kind: 'collect', name: 'Gryphon Quills', item: 'Gryphon quill', items: 'Gryphon quills', need: 6, chance: 0.6, from: ['gryphon'], xp: 260 },
  { id: 'gorillafangs', kind: 'collect', name: 'Gorilla Fangs', item: 'Gorilla fang', items: 'Gorilla fangs', need: 8, chance: 0.6, from: ['gorilla', 'silverback'], xp: 260 },
  { id: 'pantherpelts', kind: 'collect', name: 'Panther Pelts', item: 'Panther pelt', items: 'Panther pelts', need: 8, chance: 0.6, from: ['panther'], xp: 260 },
  { id: 'grizzlypelts', kind: 'collect', name: 'Grizzly Pelts', item: 'Grizzly pelt', items: 'Grizzly pelts', need: 6, chance: 0.6, from: ['bear'], xp: 260 },
  { id: 'grubichor', kind: 'collect', name: 'Grub Ichor', item: 'Vial of grub ichor', items: 'Vials of grub ichor', need: 8, chance: 0.6, from: ['grub', 'grubdevourer'], xp: 260 },
  { id: 'blightpelts', kind: 'collect', name: 'Blighted Pelts', item: 'Blighted pelt', items: 'Blighted pelts', need: 6, chance: 0.6, from: ['plaguebear'], xp: 260 },
  { id: 'plaguefangs', kind: 'collect', name: 'Plaguehound Fangs', item: 'Plaguehound fang', items: 'Plaguehound fangs', need: 8, chance: 0.55, from: ['plaguehound'], xp: 260 },
  { id: 'blighttusks', kind: 'collect', name: 'Rotten Tusks', item: 'Rotten tusk', items: 'Rotten tusks', need: 8, chance: 0.55, from: ['plagueboar'], xp: 260 },
  { id: 'furs', kind: 'collect', name: 'Yeti Furs', item: 'Yeti fur', items: 'Yeti furs', need: 6, chance: 0.6, from: ['yeti'], xp: 260 },
  { id: 'axes', kind: 'collect', name: 'Raider Axes', item: 'Raider axe', items: 'Raider axes', need: 10, chance: 0.55, from: ['raider'], xp: 260 },
  { id: 'tusks', kind: 'collect', name: 'Brass Knuckles', item: 'Brass knuckle', items: 'Brass knuckles', need: 3, chance: 0.6, from: ['hobgoblin'], xp: 260 },
  { id: 'hides', kind: 'collect', name: 'Ogre Hides', item: 'Ogre hide', items: 'Ogre hides', need: 2, chance: 0.8, from: ['ogre', 'ogremage'], xp: 260 },
  { id: 'batwings', kind: 'collect', name: 'Bat Wings', item: 'Bat wing', items: 'Bat wings', need: 10, chance: 0.6, from: ['bat', 'nightwing'], xp: 260 },
  { id: 'chiefBats', kind: 'slay', name: 'Not a Cloud', item: 'Bat slain', items: 'Bats slain', need: 12, chance: 1, from: ['bat', 'nightwing'], xp: 200 },
  { id: 'beads', kind: 'collect', name: 'Orcish War Beads', item: 'War bead', items: 'War beads', need: 8, chance: 0.55, from: ['orc', 'orccaster'], xp: 260 },
  { id: 'dusktracts', kind: 'collect', name: 'The End Is Written', item: 'Twilight\'s Hammer tract', items: 'Twilight\'s Hammer tracts', need: 8, chance: 0.6, from: ['duskzealot', 'duskdoomsayer'], xp: 260 },
  { id: 'threshercrests', kind: 'collect', name: 'Something in the Water', item: 'Thresher crest', items: 'Thresher crests', need: 6, chance: 0.65, from: ['threshadon'], xp: 260 },
  { id: 'scarabcases', kind: 'collect', name: 'Hard Shell, Soft Purse', item: 'Scarab wing case', items: 'Scarab wing cases', need: 8, chance: 0.6, from: ['scarab'], xp: 260 },
  { id: 'tankvalves', kind: 'collect', name: 'Letting Off Steam', item: 'Boiler valve', items: 'Boiler valves', need: 6, chance: 0.65, from: ['gnometank'], xp: 270 },
  { id: 'sentrylamps', kind: 'collect', name: 'Eyes of the City', item: 'Green lamp', items: 'Green lamps', need: 8, chance: 0.6, from: ['gnomestrider'], xp: 260 },
  { id: 'nullcoils', kind: 'collect', name: 'Null and Void', item: 'Null coil', items: 'Null coils', need: 6, chance: 0.6, from: ['gnomebot'], xp: 270 },
  { id: 'giraffetails', kind: 'collect', name: 'A Tall Order', item: 'Giraffe tail tuft', items: 'Giraffe tail tufts', need: 5, chance: 0.7, from: ['giraffe'], xp: 260 },
  { id: 'emberfangs', kind: 'collect', name: 'Hot Teeth', item: 'Ember fang', items: 'Ember fangs', need: 8, chance: 0.6, from: ['firehound'], xp: 260 },
  { id: 'leycrystals', kind: 'collect', name: 'Loose Magic', item: 'Ley crystal', items: 'Ley crystals', need: 6, chance: 0.6, from: ['arcaneelemental'], xp: 270 },
  { id: 'bonecharms', kind: 'collect', name: 'What They Keep', item: 'Bone charm', items: 'Bone charms', need: 7, chance: 0.6, from: ['lostone'], xp: 260 },
  { id: 'browgems', kind: 'collect', name: 'Written in Stone', item: 'Brow gem', items: 'Brow gems', need: 6, chance: 0.6, from: ['earthen'], xp: 260 },
  { id: 'beardrings', kind: 'collect', name: 'Rings on Their Beards', item: 'Beard ring', items: 'Beard rings', need: 8, chance: 0.6, from: ['vrykul', 'vrykulmaiden', 'vrykulseer'], xp: 260 },
  { id: 'ribembers', kind: 'collect', name: 'What Keeps Them Warm', item: 'Rib ember', items: 'Rib embers', need: 6, chance: 0.6, from: ['vargul'], xp: 260 },
  { id: 'kvaldirkelp', kind: 'collect', name: 'Out of the Fog', item: 'Drowned braid', items: 'Drowned braids', need: 8, chance: 0.6, from: ['kvaldir'], xp: 260 },
  { id: 'mammothwool', kind: 'collect', name: 'Warm for the Winter', item: 'Bundle of wool', items: 'Bundles of wool', need: 6, chance: 0.6, from: ['mammoth'], xp: 260 },
  { id: 'rhinohorns', kind: 'collect', name: 'Horn of Plenty', item: 'Rhino horn', items: 'Rhino horns', need: 5, chance: 0.7, from: ['rhino'], xp: 260 },
  { id: 'tuskscoops', kind: 'collect', name: 'Snow Shovels', item: 'Shovel tusk', items: 'Shovel tusks', need: 6, chance: 0.7, from: ['shoveltusk'], xp: 260 },
  { id: 'ironrunes', kind: 'collect', name: 'Read Between the Rivets', item: 'Iron rune plate', items: 'Iron rune plates', need: 8, chance: 0.6, from: ['irondwarf', 'ironrunner'], xp: 260 },
  { id: 'mojophials', kind: 'collect', name: 'Bottled Gods', item: 'Mojo phial', items: 'Mojo phials', need: 8, chance: 0.6, from: ['drakkari', 'drakkarioracle'], xp: 260 },
  { id: 'icefangs', kind: 'collect', name: 'Cold Comfort', item: 'Ice fang', items: 'Ice fangs', need: 6, chance: 0.6, from: ['jormungar'], xp: 260 },
  { id: 'sapphirewings', kind: 'collect', name: 'Stained Glass', item: 'Sapphire wing', items: 'Sapphire wings', need: 10, chance: 0.6, from: ['sapphirewasp'], xp: 260 },
  { id: 'frosthearts', kind: 'collect', name: 'Heart of Ice', item: 'Frozen heart', items: 'Frozen hearts', need: 4, chance: 0.7, from: ['frostgiant'], xp: 260 },
  { id: 'icecores', kind: 'collect', name: 'Something Blue', item: 'Glimmering core', items: 'Glimmering cores', need: 6, chance: 0.6, from: ['iceelemental'], xp: 260 },
  { id: 'tuskrings', kind: 'collect', name: 'Ring Bearer', item: 'Iron tusk ring', items: 'Iron tusk rings', need: 4, chance: 0.7, from: ['magnataur'], xp: 260 },
  { id: 'chitinplates', kind: 'collect', name: 'Thick Skinned', item: 'Chitin plate', items: 'Chitin plates', need: 8, chance: 0.6, from: ['nerubian'], xp: 260 },
  { id: 'nooses', kind: 'collect', name: 'At the End of the Rope', item: 'Frayed noose', items: 'Frayed nooses', need: 8, chance: 0.65, from: ['geist'], xp: 260 },
  { id: 'valkyrfeathers', kind: 'collect', name: 'Light as a Feather', item: 'Pale feather', items: 'Pale feathers', need: 6, chance: 0.6, from: ['valkyr'], xp: 260 },
  { id: 'wolvarteeth', kind: 'collect', name: 'Tightening the Belt', item: 'Belt tooth', items: 'Belt teeth', need: 10, chance: 0.6, from: ['wolvar'], xp: 260 },
  { id: 'gorlocpearls', kind: 'collect', name: 'Shiny Things', item: 'Humming pearl', items: 'Humming pearls', need: 8, chance: 0.6, from: ['gorloc'], xp: 260 },
  { id: 'protoscales', kind: 'collect', name: 'The First Dragons', item: 'Ancient scale', items: 'Ancient scales', need: 6, chance: 0.6, from: ['protodrake'], xp: 260 },
  { id: 'bloodvials', kind: 'collect', name: 'Bad Blood', item: 'Vial of red blood', items: 'Vials of red blood', need: 8, chance: 0.6, from: ['felorc', 'felorccaster'], xp: 260 },
  { id: 'sunfurysigils', kind: 'collect', name: 'Papers, Please', item: 'Sunfury signet', items: 'Sunfury signets', need: 8, chance: 0.6, from: ['bloodelf', 'bloodelfcaster'], xp: 260, not: ['azuremyst', 'bloodmyst'] },
  { id: 'ravenplumes', kind: 'collect', name: 'Feathering the Nest', item: 'Raven plume', items: 'Raven plumes', need: 10, chance: 0.6, from: ['arakkoa', 'arakkoamage'], xp: 260 },
  { id: 'etherealwraps', kind: 'collect', name: 'That\'s a Wrap', item: 'Enchanted binding', items: 'Enchanted bindings', need: 8, chance: 0.6, from: ['ethereal', 'etherealcaster'], xp: 260 },
  { id: 'murkbeads', kind: 'collect', name: 'What Was Theirs', item: 'Draenei prayer bead', items: 'Draenei prayer beads', need: 8, chance: 0.6, from: ['broken', 'brokenseer'], xp: 260 },
  { id: 'felgears', kind: 'collect', name: 'Spare Parts', item: 'Fel-stained cog', items: 'Fel-stained cogs', need: 10, chance: 0.6, from: ['ganarg'], xp: 260 },
  { id: 'huntertattoos', kind: 'collect', name: 'Eyes Open', item: 'Runed blindfold', items: 'Runed blindfolds', need: 6, chance: 0.6, from: ['demonhunter'], xp: 260 },
  { id: 'fiendteeth', kind: 'collect', name: 'Second Helpings', item: 'Belly tooth', items: 'Belly teeth', need: 8, chance: 0.6, from: ['terrorfiend'], xp: 260 },
  { id: 'voidshreds', kind: 'collect', name: 'Dark Matter', item: 'Shred of the void', items: 'Shreds of the void', need: 8, chance: 0.6, from: ['voidwraith'], xp: 260 },
  { id: 'flayershards', kind: 'collect', name: 'Crystal Clear', item: 'Flayer crystal', items: 'Flayer crystals', need: 8, chance: 0.6, from: ['rockflayer'], xp: 260 },
  { id: 'giantspores', kind: 'collect', name: 'Fun Guy', item: 'Spore sac', items: 'Spore sacs', need: 5, chance: 0.7, from: ['fungalgiant'], xp: 260 },
  { id: 'ravagerlegs', kind: 'collect', name: 'Leg Work', item: 'Ravager scythe', items: 'Ravager scythes', need: 8, chance: 0.6, from: ['ravager'], xp: 260 },
  { id: 'hellboarribs', kind: 'collect', name: 'Hot Pork', item: 'Helboar rib', items: 'Helboar ribs', need: 8, chance: 0.6, from: ['helboar'], xp: 260 },
  { id: 'clefthide', kind: 'collect', name: 'Thick as a Hide', item: 'Clefthoof hide', items: 'Clefthoof hides', need: 5, chance: 0.7, from: ['clefthoof'], xp: 260 },
  { id: 'talbukhorns', kind: 'collect', name: 'On the Horns', item: 'Talbuck horn', items: 'Talbuck horns', need: 8, chance: 0.6, from: ['talbuk'], xp: 260 },
  { id: 'elekktusks', kind: 'collect', name: 'Never Forget', item: 'Elek tusk', items: 'Elek tusks', need: 5, chance: 0.7, from: ['elekk'], xp: 260 },
  { id: 'windrocfeathers', kind: 'collect', name: 'Light Fingers', item: 'Windroc feather', items: 'Windroc feathers', need: 10, chance: 0.6, from: ['windroc'], xp: 260 },
  { id: 'warpscales', kind: 'collect', name: 'Now You See It', item: 'Warp scale', items: 'Warp scales', need: 8, chance: 0.6, from: ['warpstalker'], xp: 260 },
  { id: 'warplates', kind: 'collect', name: 'Pigs in Plate', item: 'Boar plate', items: 'Boar plates', need: 8, chance: 0.6, from: ['warboar'], xp: 260 },
  { id: 'manaessence', kind: 'collect', name: 'Bottle the Glow', item: 'Mana essence', items: 'Mana essences', need: 8, chance: 0.6, from: ['manawyrm'], xp: 260 },
  { id: 'raybulbs', kind: 'collect', name: 'Bright Sparks', item: 'Ray bulb', items: 'Ray bulbs', need: 8, chance: 0.6, from: ['netherray'], xp: 260 },
  { id: 'netherscales', kind: 'collect', name: 'Scale of the Problem', item: 'Nether scale', items: 'Nether scales', need: 6, chance: 0.6, from: ['netherdrake'], xp: 260 },
  { id: 'batspores', kind: 'collect', name: 'Dust to Dust', item: 'Bright spores', items: 'Bright spores', need: 10, chance: 0.65, from: ['sporebat'], xp: 260 },
  { id: 'walkersacs', kind: 'collect', name: 'Water, Water', item: 'Marsh Walker sac', items: 'Marsh Walker sacs', need: 5, chance: 0.7, from: ['marshstrider'], xp: 260 },
  { id: 'mothsilk', kind: 'collect', name: 'To the Flame', item: 'Teromoth silk', items: 'Teromoth silk', need: 10, chance: 0.6, from: ['moth'], xp: 260, not: ['azuremyst', 'bloodmyst'] },
  { id: 'wyrmbones', kind: 'collect', name: 'A Proper Burning', item: 'Frostbrood rib', items: 'Frostbrood ribs', need: 5, chance: 0.7, from: ['frostwyrm'], xp: 260 },
  { id: 'revenantplates', kind: 'collect', name: 'Empty Suits', item: 'Revenant plate', items: 'Revenant plates', need: 8, chance: 0.6, from: ['stormrevenant', 'stonerevenant', 'flamerevenant', 'waterrevenant'], xp: 260 },
  { id: 'runeblades', kind: 'collect', name: 'Blade and Switch', item: 'Runeblade shard', items: 'Runeblade shards', need: 8, chance: 0.6, from: ['deathknight'], xp: 260 },
  { id: 'ramhorns', kind: 'collect', name: 'Round the Bend', item: 'Frosthorn horn', items: 'Frosthorn horns', need: 6, chance: 0.7, from: ['ram'], xp: 260 },
  { id: 'eaglefeathers', kind: 'collect', name: 'Feather in Your Cap', item: 'Eagle feather', items: 'Eagle feathers', need: 10, chance: 0.6, from: ['eagle'], xp: 260 },
  { id: 'soulprisms', kind: 'collect', name: 'Grave Robbing, Robbed', item: 'Auchenai prayer bead', items: 'Auchenai prayer beads', need: 8, chance: 0.6, from: ['auchenai', 'auchenaipriest'], xp: 260 },
  { id: 'manacrystals', kind: 'collect', name: 'Crystal Habit', item: 'Wretched crystal', items: 'Wretched crystals', need: 10, chance: 0.6, from: ['wretched'], xp: 260 },
  { id: 'durnholdkeys', kind: 'collect', name: 'Under Lock and Key', item: 'Durnholde cell key', items: 'Durnholde cell keys', need: 6, chance: 0.6, from: ['durnholde'], xp: 260 },
  { id: 'infinitesands', kind: 'collect', name: 'Sands of Time', item: 'Pinch of black sand', items: 'Pinches of black sand', need: 8, chance: 0.6, from: ['infinite', 'infinitecaster'], xp: 260 },
  { id: 'houndcollars', kind: 'collect', name: 'Off the Leash', item: 'Spiked collar', items: 'Spiked collars', need: 6, chance: 0.7, from: ['warhound'], xp: 260 },
  { id: 'bogstrockclaws', kind: 'collect', name: 'In a Pinch', item: 'Bogstrok claw', items: 'Bogstrok claws', need: 6, chance: 0.6, from: ['bogstrok'], xp: 260 },
  { id: 'frayerpetals', kind: 'collect', name: 'Pick of the Bunch', item: 'Frayer petal', items: 'Frayer petals', need: 8, chance: 0.6, from: ['frayer'], xp: 260 },
  { id: 'golemcores', kind: 'collect', name: 'Peace and Quiet', item: 'Tempestforge core', items: 'Tempestforge cores', need: 5, chance: 0.6, from: ['tempestgolem'], xp: 260 },
  { id: 'horrorteeth', kind: 'collect', name: 'Say Aah', item: 'Horror tooth', items: 'Horror teeth', need: 8, chance: 0.6, from: ['proteanhorror'], xp: 260, not: ['azuremyst'] },
  { id: 'raylights', kind: 'collect', name: 'Night Light', item: 'Ray lantern', items: 'Ray lanterns', need: 6, chance: 0.6, from: ['fenray'], xp: 260 },
  { id: 'batskins', kind: 'collect', name: 'Blind Luck', item: 'Underbat hood', items: 'Underbat hoods', need: 8, chance: 0.6, from: ['underbat'], xp: 260 },
  { id: 'ymirhelms', kind: 'collect', name: 'Hats Off', item: 'Ymirjar helm', items: 'Ymirjar helms', need: 6, chance: 0.6, from: ['ymirjar'], xp: 260 },
  { id: 'constructrunes', kind: 'collect', name: 'Reading Matter', item: 'Rune shard', items: 'Rune shards', need: 8, chance: 0.6, from: ['runeconstruct'], xp: 260 },
  { id: 'ironrivets', kind: 'collect', name: 'Riveting', item: 'Titanium rivet', items: 'Titanium rivets', need: 10, chance: 0.6, from: ['ironvrykul'], xp: 260 },
  { id: 'diretusks', kind: 'collect', name: 'Long in the Tooth', item: 'Dire tusk', items: 'Dire tusks', need: 6, chance: 0.6, from: ['diretroll'], xp: 260 },
  { id: 'argentfavours', kind: 'collect', name: 'Fair Play', item: 'Champion\'s favour', items: 'Champion\'s favours', need: 8, chance: 0.6, from: ['argent', 'argentpriest'], xp: 260 },
  { id: 'soulchains', kind: 'collect', name: 'Loose Ends', item: 'Soul chain', items: 'Soul chains', need: 6, chance: 0.6, from: ['soulreaper'], xp: 260 },
  { id: 'centrirings', kind: 'collect', name: 'Going Round in Circles', item: 'Centrifuge ring', items: 'Centrifuge rings', need: 5, chance: 0.6, from: ['centrifuge'], xp: 260 },
  { id: 'dwellerfins', kind: 'collect', name: 'What Eck Left', item: 'Dweller fin', items: 'Dweller fins', need: 6, chance: 0.6, from: ['ruinsdweller'], xp: 260 },
  { id: 'shardchips', kind: 'collect', name: 'A Bit of Krystallus', item: 'Amber chip', items: 'Amber chips', need: 8, chance: 0.6, from: ['shardling'], xp: 260 },
  { id: 'waxseals', kind: 'collect', name: 'Sealed with a Hiss', item: 'Flamewaker seal', items: 'Flamewaker seals', need: 8, chance: 0.6, from: ['flamewaker', 'flamepriest'], xp: 260 },
  { id: 'coreslag', kind: 'collect', name: 'Still Warm', item: 'Hot slag', items: 'lumps of hot slag', need: 10, chance: 0.65, from: ['slaglord'], xp: 260 },
  { id: 'gravewraps', kind: 'collect', name: 'All Wrapped Up', item: 'Grave wrapping', items: 'grave wrappings', need: 8, chance: 0.6, from: ['witheredmistress'], xp: 260 },
  { id: 'bijous', kind: 'collect', name: 'Hakkar Bijous', item: 'Hakkar bijou', items: 'Hakkar bijous', need: 8, chance: 0.55, from: ['hakkaripriest'], xp: 260 },
  { id: 'bloodscales', kind: 'collect', name: 'Son of a Serpent', item: 'Scarlet feather', items: 'scarlet feathers', need: 10, chance: 0.6, from: ['sonofhakkar'], xp: 260 },
  { id: 'scarabcoins', kind: 'collect', name: 'Small Change', item: 'Scarab coin', items: 'scarab coins', need: 10, chance: 0.6, from: ['mindslayer', 'swarmguard'], xp: 260 },
  { id: 'patchthread', kind: 'collect', name: 'A Stitch in Time', item: 'Spool of gut thread', items: 'spools of gut thread', need: 8, chance: 0.6, from: ['patchgolem', 'livingmonstrosity'], xp: 260 },
  { id: 'cultvows', kind: 'collect', name: 'Terms and Conditions', item: 'Signed vow', items: 'signed vows', need: 8, chance: 0.55, from: ['naxcult'], xp: 260 },
  { id: 'dancecards', kind: 'collect', name: 'Last Dance', item: 'Dance card', items: 'dance cards', need: 10, chance: 0.55, from: ['phantomguest', 'spectralpatron'], xp: 260 },
  { id: 'arcanecores', kind: 'collect', name: 'Some Assembly Required', item: 'Violet core', items: 'violet cores', need: 6, chance: 0.6, from: ['arcaneguard'], xp: 260 },
  { id: 'wardkeys', kind: 'collect', name: 'Under Lock and Key', item: 'Warden\'s key', items: 'wardens\' keys', need: 8, chance: 0.6, from: ['hellwarder', 'hellchanneler'], xp: 260 },
  { id: 'gronnbeads', kind: 'collect', name: 'Two Heads, One Prayer', item: 'Knucklebone bead', items: 'knucklebone beads', need: 7, chance: 0.6, from: ['gronnpriest'], xp: 260 },
  { id: 'seashells', kind: 'collect', name: 'Shell Company', item: 'Giant scallop shell', items: 'Giant scallop shells', need: 5, chance: 0.6, from: ['seagiant'], xp: 280 },
  { id: 'wyvernstings', kind: 'collect', name: 'The Sharp End', item: 'Wyvern sting', items: 'Wyvern stings', need: 6, chance: 0.65, from: ['wyvern'], xp: 260 },
  { id: 'golemrunes', kind: 'collect', name: 'Written in Iron', item: 'Golem rune', items: 'Golem runes', need: 6, chance: 0.65, from: ['wargolem'], xp: 260 },
  { id: 'lasherpetals', kind: 'collect', name: 'Petals with Teeth', item: 'Lasher petal', items: 'Lasher petals', need: 8, chance: 0.6, from: ['lasher'], xp: 260 },
  { id: 'borerplates', kind: 'collect', name: 'Harder than Stone', item: 'Borer plate', items: 'Borer plates', need: 8, chance: 0.6, from: ['borer'], xp: 260 },
  { id: 'zhevrahooves', kind: 'collect', name: 'Hooves of the Zhevra', item: 'Zhevra Hoof', items: 'Zhevra Hooves', need: 5, chance: 0.7, from: ['zhevra'], xp: 260 },
  { id: 'antlers', kind: 'collect', name: 'A Fine Rack', item: 'Antler', items: 'Antlers', need: 5, chance: 0.7, from: ['stag'], xp: 260 },
  { id: 'claws', kind: 'collect', name: 'Raptor Claws', item: 'Raptor claw', items: 'Raptor claws', need: 10, chance: 0.55, from: ['raptor'], xp: 260 },
  { id: 'slime', kind: 'collect', name: 'Ooze Samples', item: 'Ooze sample', items: 'Ooze samples', need: 10, chance: 0.6, from: ['ooze', 'tarooze', 'jadeooze'], xp: 260 },
  { id: 'livingstone', kind: 'collect', name: 'Living Stone', item: 'Living stone', items: 'Living stones', need: 6, chance: 0.6, from: ['rockelemental'], xp: 260 },
  { id: 'livingwater', kind: 'collect', name: 'Living Water', item: 'Globe of living water', items: 'Globes of living water', need: 6, chance: 0.6, from: ['waterelemental'], xp: 260 },
  { id: 'windmotes', kind: 'collect', name: 'Motes of Wind', item: 'Mote of wind', items: 'Motes of wind', need: 6, chance: 0.6, from: ['airelemental'], xp: 260 },
  { id: 'stoneshards', kind: 'collect', name: 'Trogg Stones', item: 'Stone shard', items: 'Stone shards', need: 10, chance: 0.55, from: ['trogg', 'troggcaster'], xp: 260 },
  { id: 'candles', kind: 'collect', name: 'Candle Stubs', item: 'Candle stub', items: 'Candle stubs', need: 10, chance: 0.6, from: ['kobold', 'rockcaller'], xp: 260 },
  // Moonwood's (its night elves' Sentinel Sigils is below).
  { id: 'chiefOwlbeasts', kind: 'slay', name: 'Owlbeast Country', item: 'Owlbeast slain', items: 'Owlbeasts slain', need: 10, chance: 1, from: ['owlbeast'], xp: 200 },
  { id: 'chiefMoonkin', kind: 'slay', name: 'Clear the Roosts', item: 'Moonkin slain', items: 'Moonkin slain', need: 10, chance: 1, from: ['moonkin', 'moonkincaster'], xp: 200 },
  { id: 'chiefDryads', kind: 'slay', name: 'Thorns in the Glade', item: 'Dryad slain', items: 'Dryads slain', need: 12, chance: 1, from: ['dryad', 'dryadthorn'], xp: 200 },
  { id: 'chiefFelhounds', kind: 'slay', name: 'Call Off the Hounds', item: 'Felhound slain', items: 'Felhounds slain', need: 8, chance: 1, from: ['felhound'], xp: 200 },
  { id: 'chiefPact', kind: 'slay', name: 'Break the Shadow Council', item: 'Cultist slain', items: 'Cultists slain', need: 12, chance: 1, from: ['pactwarlock', 'pactenforcer'], xp: 200 },
  { id: 'chiefSatyrs', kind: 'slay', name: 'Drive Out the Bleakheart', item: 'Satyr slain', items: 'Satyrs slain', need: 12, chance: 1, from: ['satyr', 'satyrcaster', 'satyrrogue'], xp: 200 },
  { id: 'chiefFurbolgs', kind: 'slay', name: 'Trouble in the Dens', item: 'Furbolg slain', items: 'Furbolgs slain', need: 12, chance: 1, from: ['furbolg', 'furbolgshaman', 'deadfurbolg'], xp: 200 },
  { id: 'chiefElves', kind: 'slay', name: 'Break the Watch', item: 'Night elf slain', items: 'Night elves slain', need: 12, chance: 1, from: ['nightelf', 'nightelfdruid'], xp: 200 },
  { id: 'bossMoonwood', kind: 'boss', name: 'The Night Warden', item: 'Night Warden', items: 'The Night Warden', need: 1, chance: 1, from: ['nightwarden'], xp: 520, ground: 'moonwood' },
  { id: 'bossHinterlands', kind: 'boss', name: 'The Vilebranch Warlord', item: 'Vilebranch Warlord', items: 'The Vilebranch Warlord', need: 1, chance: 1, from: ['warlord'], xp: 520, ground: 'hinterlands' },
  { id: 'bossFelwood', kind: 'boss', name: 'The Jadefire Lord', item: 'Jadefire Lord', items: 'The Jadefire Lord', need: 1, chance: 1, from: ['jadelord'], xp: 520, ground: 'felwood' },
  { id: 'owlbeasttalons', kind: 'collect', name: 'Owlbeast Talons', item: 'Owlbeast talon', items: 'Owlbeast talons', need: 8, chance: 0.6, from: ['owlbeast'], xp: 260 },
  { id: 'moonkinfeathers', kind: 'collect', name: 'Moonkin Feathers', item: 'Moonkin feather', items: 'Moonkin feathers', need: 8, chance: 0.6, from: ['moonkin', 'moonkincaster'], xp: 260 },
  { id: 'dryadblooms', kind: 'collect', name: 'Moonpetal Lilies', item: 'Moonpetal lily', items: 'Moonpetal lilies', need: 8, chance: 0.6, from: ['dryad', 'dryadthorn'], xp: 260 },
  { id: 'feltendrils', kind: 'collect', name: 'Fel Tendrils', item: 'Fel tendril', items: 'Fel tendrils', need: 6, chance: 0.6, from: ['felhound'], xp: 260 },
  { id: 'pactsigils', kind: 'collect', name: 'Sigils of the Pact', item: 'Ebon sigil', items: 'Ebon sigils', need: 8, chance: 0.6, from: ['pactwarlock', 'pactenforcer'], xp: 260 },
  { id: 'legionseals', kind: 'collect', name: 'Marching Orders', item: 'Legion seal', items: 'Legion seals', need: 5, chance: 0.6, from: ['felguard'], xp: 260 },
  { id: 'chiefFelguards', kind: 'slay', name: 'Break Ranks', item: 'Felguard slain', items: 'Felguards slain', need: 8, chance: 1, from: ['felguard'], xp: 220 },
  { id: 'barbedwhips', kind: 'collect', name: 'Whip Round', item: 'Barbed whip', items: 'Barbed whips', need: 5, chance: 0.6, from: ['succubus'], xp: 260 },
  { id: 'chiefSuccubi', kind: 'slay', name: 'Cold Shoulder', item: 'Succubus banished', items: 'Succubi banished', need: 8, chance: 1, from: ['succubus'], xp: 200 },
  { id: 'snoboldtribute', kind: 'collect', name: 'Return to Sender', item: 'Sack of tribute', items: 'Sacks of tribute', need: 5, chance: 0.6, from: ['snobold'], xp: 260 },
  { id: 'chiefSnobolds', kind: 'slay', name: 'Small and Many', item: 'Snobold slain', items: 'Snobolds slain', need: 8, chance: 1, from: ['snobold'], xp: 200 },
  { id: 'imphorns', kind: 'collect', name: 'Imp Horns', item: 'Imp horn', items: 'Imp horns', need: 8, chance: 0.6, from: ['imp'], xp: 260 },
  { id: 'satyrhorns', kind: 'collect', name: 'Satyr Horns', item: 'Satyr horn', items: 'Satyr horns', need: 8, chance: 0.6, from: ['satyr', 'satyrcaster', 'satyrrogue'], xp: 260 },
  { id: 'necklaces', kind: 'collect', name: 'Claw Necklaces', item: 'Claw necklace', items: 'Claw necklaces', need: 8, chance: 0.6, from: ['furbolg', 'furbolgshaman', 'deadfurbolg'], xp: 260 },
  { id: 'moonsilver', kind: 'collect', name: 'Sentinel Sigils', item: 'Sentinel sigil', items: 'Sentinel sigils', need: 10, chance: 0.55, from: ['nightelf', 'nightelfdruid'], xp: 260 },
  { id: 'plaguevials', kind: 'collect', name: 'Plague Vials', item: 'Plague vial', items: 'Plague vials', need: 8, chance: 0.55, from: ['gravewarden', 'plaguebrewer', 'deathstalker'], xp: 260 },
  { id: 'grimoire', kind: 'collect', name: 'Forbidden Pages', item: 'Forbidden page', items: 'Forbidden pages', need: 8, chance: 0.6, from: ['necromancer'], xp: 260 },
  { id: 'manes', kind: 'collect', name: 'Gnoll Manes', item: 'Mane tuft', items: 'Mane tufts', need: 10, chance: 0.55, from: ['gnoll', 'gnollmystic', 'gnollbrute'], xp: 260 },
  { id: 'cogs', kind: 'collect', name: 'Glowing Cogs', item: 'Glowing cog', items: 'Glowing cogs', need: 10, chance: 0.55, from: ['gnome', 'sparkwright', 'radguard'], xp: 260 },
  { id: 'quills', kind: 'collect', name: 'Quilboar Quills', item: 'Barbed quill', items: 'Barbed quills', need: 10, chance: 0.6, from: ['quilboar', 'earthcaller'], xp: 260 },
  { id: 'caps', kind: 'collect', name: 'Mushnub Caps', item: 'Mushnub cap', items: 'Mushnub caps', need: 10, chance: 0.6, from: ['mushnub', 'mushbrute'], xp: 260 },
  { id: 'trolltusks', kind: 'collect', name: 'Troll Tusks', item: 'Troll tusk', items: 'Troll tusks', need: 10, chance: 0.55, from: ['troll', 'trollaxe', 'trollhexer', 'foresttroll', 'foresttrollaxe', 'foresttrollhexer', 'sandtroll', 'sandtrollhexer', 'icetroll', 'icetrollhexer'], xp: 260 },
  { id: 'murlocfins', kind: 'collect', name: 'Murloc Fins', item: 'Murloc fin', items: 'Murloc fins', need: 8, chance: 0.55, from: ['murloc', 'tideseer'], xp: 260 },
  { id: 'fetishes', kind: 'collect', name: 'Grimtotem Fetishes', item: 'Totem fetish', items: 'Totem fetishes', need: 8, chance: 0.6, from: ['tauren', 'taurencaster'], xp: 260 },
  { id: 'livingbark', kind: 'collect', name: 'Living Bark', item: 'Strip of living bark', items: 'Strips of living bark', need: 6, chance: 0.6, from: ['treant', 'treantcaster'], xp: 270 },
  { id: 'sawblades', kind: 'collect', name: 'Bent Sawblades', item: 'Bent sawblade', items: 'Bent sawblades', need: 5, chance: 0.6, from: ['shredder'], xp: 260 },
  { id: 'golemcogs', kind: 'collect', name: 'Rusted Cogs', item: 'Rusted cog', items: 'Rusted cogs', need: 8, chance: 0.6, from: ['harvestgolem', 'harvestwatcher'], xp: 260 },
  { id: 'tufts', kind: 'collect', name: 'Centaur Tail Tufts', item: 'Tail tuft', items: 'Tail tufts', need: 8, chance: 0.6, from: ['centaur', 'centaurcaster', 'centaurbrute'], xp: 260 },
  { id: 'scales', kind: 'collect', name: 'Mirefin Scales', item: 'Mirefin scale', items: 'Mirefin scales', need: 10, chance: 0.55, from: ['mirefin'], xp: 260 },
  { id: 'ectoplasm', kind: 'collect', name: 'Ectoplasm', item: 'Ectoplasm', items: 'Ectoplasm', need: 8, chance: 0.6, from: ['ghost', 'wraith'], xp: 260 },
  { id: 'wyrmtalons', kind: 'collect', name: 'Wyrmkin Talons', item: 'Wyrmkin talon', items: 'Wyrmkin talons', need: 8, chance: 0.6, from: ['dragonspawn', 'wyrmkin', 'scalebane'], xp: 260 },
  { id: 'dragonscales', kind: 'collect', name: 'Dragon Scales', item: 'Dragon scale', items: 'Dragon scales', need: 8, chance: 0.6, from: ['whelp', 'drake', 'drakonid', 'blackwhelp', 'blackdrake', 'blackdrakonid'], xp: 260 },
  { id: 'sigils', kind: 'collect', name: 'Broodguard Sigils', item: 'Brood sigil', items: 'Brood sigils', need: 6, chance: 0.6, from: ['drakonid', 'drakonidcaster', 'blackdrakonid', 'blackflamecaller'], xp: 260 },
  { id: 'ingots', kind: 'collect', name: 'Smouldering Ingots', item: 'Smouldering ingot', items: 'Smouldering ingots', need: 8, chance: 0.6, from: ['ironguard', 'firebinder'], xp: 260 },
  { id: 'cores', kind: 'collect', name: 'Smouldering Cores', item: 'Smouldering core', items: 'Smouldering cores', need: 8, chance: 0.6, from: ['golemling', 'golem'], xp: 260 },
  { id: 'charms', kind: 'collect', name: "Witches' Charms", item: 'Witch charm', items: 'Witch charms', need: 6, chance: 0.6, from: ['witch'], xp: 260 },
  { id: 'horns', kind: 'collect', name: 'Bull Horns', item: 'Bull horn', items: 'Bull horns', need: 4, chance: 0.7, from: ['bull'], xp: 260 },
  { id: 'boartusks', kind: 'collect', name: 'Boar Tusks', item: 'Boar tusk', items: 'Boar tusks', need: 8, chance: 0.55, from: ['boar'], xp: 260 },
  { id: 'beaks', kind: 'collect', name: 'Strider Beaks', item: 'Strider beak', items: 'Strider beaks', need: 8, chance: 0.85, from: ['strider'], xp: 260 },
  { id: 'masks', kind: 'collect', name: 'Tribal Masks', item: 'Tribal mask', items: 'Tribal masks', need: 8, chance: 0.55, from: ['tribal'], xp: 260 },
  { id: 'feathers', kind: 'collect', name: 'Bright Feathers', item: 'Bright feather', items: 'Bright feathers', need: 10, chance: 0.6, from: ['birb'], xp: 260 },
  { id: 'plumes', kind: 'collect', name: 'Harpy Plumes', item: 'Crimson plume', items: 'Crimson plumes', need: 10, chance: 0.55, from: ['harpy', 'harpycaster'], xp: 260 },
  { id: 'sickles', kind: 'collect', name: 'Sickle Claws', item: 'Sickle claw', items: 'Sickle claws', need: 10, chance: 0.55, from: ['velociraptor'], xp: 260 },
  { id: 'plates', kind: 'collect', name: 'Stegosaur Plates', item: 'Back plate', items: 'Back plates', need: 5, chance: 0.7, from: ['stegosaurus'], xp: 260 },
  { id: 'chiefOozes', kind: 'slay', name: 'Mopping Up', item: 'Ooze slain', items: 'Oozes slain', need: 10, chance: 1, from: ['ooze', 'tarooze', 'jadeooze'], xp: 200 },
  { id: 'chiefTreants', kind: 'slay', name: 'Root and Branch', item: 'Treant felled', items: 'Treants felled', need: 6, chance: 1, from: ['treant', 'treantcaster'], xp: 210 },
  { id: 'chiefShredders', kind: 'slay', name: 'Stop the Logging', item: 'Shredder wrecked', items: 'Shredders wrecked', need: 6, chance: 1, from: ['shredder'], xp: 200 },
  { id: 'chiefGoblins', kind: 'slay', name: 'Thin the Rabble', item: 'Goblin slain', items: 'Goblins slain', need: 15, chance: 1, from: ['goblin', 'goblincaster'], xp: 200 },
  { id: 'chiefWolves', kind: 'slay', name: 'Wolves at the Door', item: 'Wolf slain', items: 'Wolves slain', need: 10, chance: 1, from: ['wolf'], xp: 200 },
  { id: 'chiefDead', kind: 'slay', name: 'Lay Them to Rest', item: 'Skeleton slain', items: 'Skeletons slain', need: 12, chance: 1, from: SKELETONS, xp: 200 },
  { id: 'chiefSpiders', kind: 'slay', name: 'Clear the Webs', item: 'Spider slain', items: 'Spiders slain', need: 10, chance: 1, from: ['spider', 'spiderlurker', 'tarantula'], xp: 200 },
  { id: 'chiefHooded', kind: 'slay', name: 'The Hooded Ones', item: 'Serpent slain', items: 'Serpents slain', need: 6, chance: 1, from: ['serpent'], xp: 200 },
  { id: 'chiefSnakes', kind: 'slay', name: 'Cold Blood', item: 'Adder slain', items: 'Adders slain', need: 8, chance: 1, from: ['snake'], xp: 200 },
  { id: 'chiefSerpents', kind: 'slay', name: 'Ground the Serpents', item: 'Wind serpent slain', items: 'Wind serpents slain', need: 10, chance: 1, from: ['windserpent', 'skycoil'], xp: 200 },
  { id: 'chiefLizards', kind: 'slay', name: 'The Thunder Herds', item: 'Thunder lizard slain', items: 'Thunder lizards slain', need: 8, chance: 1, from: ['thunderlizard'], xp: 200 },
  { id: 'chiefKodos', kind: 'slay', name: 'The Kodo Herds', item: 'Kodo slain', items: 'Kodos slain', need: 8, chance: 1, from: ['kodo'], xp: 200 },
  { id: 'chiefGiants', kind: 'slay', name: 'Felling the Mountain', item: 'Giant slain', items: 'Giants slain', need: 5, chance: 1, from: ['giant'], xp: 220 },
  { id: 'chiefFlayers', kind: 'slay', name: 'Walking Compost', item: 'Moss flayer uprooted', items: 'Flayers uprooted', need: 6, chance: 1, from: ['bogbeast'], xp: 220 },
  { id: 'chiefBaskers', kind: 'slay', name: 'Sun Loungers', item: 'Basker slain', items: 'Baskers slain', need: 8, chance: 1, from: ['sailback'], xp: 210 },
  { id: 'chiefTarbeasts', kind: 'slay', name: 'Out of the Pits', item: 'Tar beast slain', items: 'Tar beasts slain', need: 6, chance: 1, from: ['tarbeast'], xp: 220 },
  { id: 'chiefCreepers', kind: 'slay', name: 'The Undergrowth', item: 'Creeper slain', items: 'Creepers slain', need: 6, chance: 1, from: ['fencreeper'], xp: 220 },
  { id: 'chiefBasilisks', kind: 'slay', name: 'Eyes of Stone', item: 'Basilisk slain', items: 'Basilisks slain', need: 10, chance: 1, from: ['basilisk'], xp: 200 },
  { id: 'chiefCrocs', kind: 'slay', name: 'Not a Log', item: 'Crocolisk slain', items: 'Crocolisks slain', need: 10, chance: 1, from: ['crocolisk'], xp: 200 },
  { id: 'chiefMakrura', kind: 'slay', name: 'Clacking on the Shore', item: 'Makrura slain', items: 'Makrura slain', need: 10, chance: 1, from: ['makrura', 'makrurabrute'], xp: 200 },
  { id: 'chiefSnapjaws', kind: 'slay', name: 'Shell Game', item: 'Snapjaw slain', items: 'Snapjaws slain', need: 8, chance: 1, from: ['turtle'], xp: 200 },
  { id: 'chiefCrabs', kind: 'slay', name: 'Shell Shock', item: 'Crawler slain', items: 'Crawlers slain', need: 10, chance: 1, from: ['crab'], xp: 200 },
  { id: 'chiefSilithids', kind: 'slay', name: 'Break the Swarm', item: 'Hive insect slain', items: 'Hive insects slain', need: 12, chance: 1, from: ['silithid', 'silithidreaver', 'silithidwasp'], xp: 200 },
  { id: 'chiefScorpids', kind: 'slay', name: 'Shake Out Your Boots', item: 'Scorpid slain', items: 'Scorpids slain', need: 10, chance: 1, from: ['scorpid'], xp: 200 },
  { id: 'chiefBandits', kind: 'slay', name: 'Stand and Deliver', item: 'Bandit slain', items: 'Bandits slain', need: 12, chance: 1, from: ['bandit', 'woodbandit', 'banditmage', 'footpad', 'shadowmage'], xp: 200 },
  { id: 'chiefRaiders', kind: 'slay', name: 'Raiders in the Snow', item: 'Raider slain', items: 'Raiders slain', need: 12, chance: 1, from: ['raider'], xp: 200 },
  // The bosses, each waiting in his lair on his own ground: go there and defeat him.
  { id: 'bossForest', kind: 'boss', name: 'The Chieftain', item: 'Chieftain', items: 'The Chieftain', need: 1, chance: 1, from: ['chieftain'], xp: 520, ground: 'forest' },
  { id: 'bossCave', kind: 'boss', name: 'The Hollow King', item: 'Hollow King', items: 'The Hollow King', need: 1, chance: 1, from: ['sporeking'], xp: 520, ground: 'cave', off: true },
  { id: 'bossCrypt', kind: 'boss', name: 'The Lich', item: 'Lich', items: 'The Lich', need: 1, chance: 1, from: ['lich'], xp: 520, ground: 'crypt', off: true },
  { id: 'bossSwamp', kind: 'boss', name: 'The Bog Tyrant', item: 'Bog Tyrant', items: 'The Bog Tyrant', need: 1, chance: 1, from: ['bogtyrant'], xp: 520, ground: 'swamp', off: true },
  { id: 'bossDesert', kind: 'boss', name: 'The Sand Reaver', item: 'Sand Reaver', items: 'The Sand Reaver', need: 1, chance: 1, from: ['sandreaver'], xp: 520, ground: 'desert', off: true },
  { id: 'bossSnow', kind: 'boss', name: 'The Rime Fiend', item: 'Rime Fiend', items: 'The Rime Fiend', need: 1, chance: 1, from: ['rimefiend'], xp: 520, ground: 'snow', off: true },
  { id: 'chiefOgres', kind: 'slay', name: 'Ogre Hunt', item: 'Ogre slain', items: 'Ogres slain', need: 2, chance: 1, from: ['ogre', 'ogremage'], xp: 200 },
  { id: 'chiefOrcs', kind: 'slay', name: 'The Orcish Threat', item: 'Orc slain', items: 'Orcs slain', need: 10, chance: 1, from: ['orc', 'orccaster'], xp: 200 },
  { id: 'chiefGhosts', kind: 'slay', name: 'Restless Spirits', item: 'Spirit laid to rest', items: 'Spirits laid to rest', need: 10, chance: 1, from: ['ghost', 'wraith'], xp: 200 },
  { id: 'chiefWhelps', kind: 'slay', name: 'Snuff the Brood', item: 'Whelp slain', items: 'Whelps slain', need: 10, chance: 1, from: ['whelp', 'blackwhelp'], xp: 200 },
  { id: 'chiefStriders', kind: 'slay', name: 'Thin the Flock', item: 'Strider slain', items: 'Striders slain', need: 10, chance: 1, from: ['strider'], xp: 200 },
  { id: 'chiefBoars', kind: 'slay', name: 'Root Them Out', item: 'Boar slain', items: 'Boars slain', need: 10, chance: 1, from: ['boar'], xp: 200 },
  { id: 'chiefBulls', kind: 'slay', name: 'Thin the Herd', item: 'Bull slain', items: 'Bulls slain', need: 4, chance: 1, from: ['bull'], xp: 200 },
  { id: 'chiefTribe', kind: 'slay', name: 'Drums in the Jungle', item: 'Tribesman slain', items: 'Tribesmen slain', need: 10, chance: 1, from: ['tribal'], xp: 200 },
  { id: 'chiefRaptors', kind: 'slay', name: 'Clever Girls', item: 'Velociraptor slain', items: 'Velociraptors slain', need: 12, chance: 1, from: ['velociraptor'], xp: 200 },
  { id: 'bossPeaks', kind: 'boss', name: 'The Ember Wyrm', item: 'Ember Wyrm', items: 'The Ember Wyrm', need: 1, chance: 1, from: ['wyrm'], xp: 520, ground: 'peaks' },
  { id: 'bossHaunted', kind: 'boss', name: 'The Hollow Hag', item: 'Hollow Hag', items: 'The Hollow Hag', need: 1, chance: 1, from: ['hag'], xp: 520, ground: 'haunted', off: true },
  { id: 'bossPlains', kind: 'boss', name: 'Old Thunderhoof', item: 'Thunderhoof', items: 'Old Thunderhoof', need: 1, chance: 1, from: ['thunderhoof'], xp: 520, ground: 'barrens', off: true },
  { id: 'bossJungle', kind: 'boss', name: 'The Witch Doctor', item: 'Witch Doctor', items: 'The Witch Doctor', need: 1, chance: 1, from: ['witchdoctor'], xp: 520, ground: 'jungle', off: true },
  { id: 'chiefHobs', kind: 'slay', name: 'Knuckle Down', item: 'Venture Co. Enforcer slain', items: 'Goblin Bruisers slain', need: 6, chance: 1, from: ['hobgoblin'], xp: 200 },
  // The red canyons' (its harpies' Harpy Plumes is above).
  { id: 'chiefHarpies', kind: 'slay', name: 'Clip Their Wings', item: 'Harpy slain', items: 'Harpies slain', need: 12, chance: 1, from: ['harpy', 'harpycaster'], xp: 200 },
  { id: 'bossPlague', kind: 'boss', name: 'The Lich', item: 'Lich', items: 'The Lich', need: 1, chance: 1, from: ['lich'], xp: 520, ground: 'plague' }, // (the crypt's, the Plaguelands' since 2026-12-15)
  { id: 'bossCanyons', kind: 'boss', name: 'The Storm Matriarch', item: 'Storm Matriarch', items: 'The Storm Matriarch', need: 1, chance: 1, from: ['matriarch'], xp: 520, ground: 'canyons' },
  { id: 'bossCrater', kind: 'boss', name: 'The Tyrant King', item: 'Tyrant King', items: 'The Tyrant King', need: 1, chance: 1, from: ['tyrantking'], xp: 520, ground: 'crater' },
  // The pirate cove's.
  { id: 'doubloons', kind: 'collect', name: 'Stolen Doubloons', item: 'Doubloon', items: 'Doubloons', need: 12, chance: 0.5, from: ['corsair', 'finback', 'jawbrute', 'buccaneer', 'magus'], xp: 260 },
  { id: 'pearls', kind: 'collect', name: 'Black Pearls', item: 'Black pearl', items: 'Black pearls', need: 8, chance: 0.5, from: ['naga', 'nagacaster'], xp: 260 },
  { id: 'ink', kind: 'collect', name: 'Ink from the Deep', item: 'Ink sac', items: 'Ink sacs', need: 5, chance: 0.7, from: ['tentacle'], xp: 260 },
  { id: 'chiefDrowned', kind: 'slay', name: 'Back to the Deep', item: 'Drowned laid to rest', items: 'Drowned laid to rest', need: 10, chance: 1, from: ['drowned', 'gunner'], xp: 200 },
  { id: 'bossCove', kind: 'boss', name: 'Captain Redbrine', item: 'Captain Redbrine', items: 'Captain Redbrine', need: 1, chance: 1, from: ['redgale'], xp: 520, ground: 'cove', off: true },
  // Quests for mobs that had none, and slay quests for families with only a collect one (so every zone offers several).
  { id: 'frogleg', kind: 'collect', name: 'Frog Legs', item: 'Frog leg', items: 'Frog legs', need: 10, chance: 0.65, from: ['frog'], xp: 260 },
  { id: 'owlplumes', kind: 'collect', name: 'Owl Plumes', item: 'Owl plume', items: 'Owl plumes', need: 8, chance: 0.6, from: ['owl'], xp: 260 },
  { id: 'chiefOwls', kind: 'slay', name: 'Hush the Night', item: 'Owl slain', items: 'Owls slain', need: 10, chance: 1, from: ['owl'], xp: 200 },
  { id: 'faeriewings', kind: 'collect', name: 'Glimmering Wingscales', item: 'Glimmering wingscale', items: 'Glimmering wingscales', need: 8, chance: 0.6, from: ['faerie'], xp: 260 },
  { id: 'chiefFaeries', kind: 'slay', name: 'Wings in the Canopy', item: 'Faerie dragon slain', items: 'Faerie dragons slain', need: 10, chance: 1, from: ['faerie'], xp: 200 },
  { id: 'pterrorscales', kind: 'collect', name: 'Pterrordax Scales', item: 'Pterrordax scale', items: 'Pterrordax scales', need: 10, chance: 0.55, from: ['pterrordax'], xp: 260 },
  { id: 'chiefPterrordax', kind: 'slay', name: 'Beware the Skies', item: 'Pterrordax slain', items: 'Pterrordaxes slain', need: 12, chance: 1, from: ['pterrordax'], xp: 200 },
  { id: 'carrion', kind: 'collect', name: 'Carrion Feathers', item: 'Carrion feather', items: 'Carrion feathers', need: 10, chance: 0.55, from: ['vulture', 'roc'], xp: 260 },
  { id: 'chiefVultures', kind: 'slay', name: 'Clear the Skies', item: 'Carrion bird slain', items: 'Carrion birds slain', need: 12, chance: 1, from: ['vulture', 'roc'], xp: 200 },
  { id: 'chimaerahorns', kind: 'collect', name: 'Chimaera Horns', item: 'Chimaera horn', items: 'Chimaera horns', need: 8, chance: 0.6, from: ['chimaera'], xp: 260 },
  { id: 'chiefChimaeras', kind: 'slay', name: 'Two Heads, No Mercy', item: 'Chimaera slain', items: 'Chimaeras slain', need: 8, chance: 1, from: ['chimaera'], xp: 200 },
  { id: 'heartwood', kind: 'collect', name: 'Thornhulk Heartwood', item: 'Heartwood', items: 'Heartwood', need: 6, chance: 0.6, from: ['thornhulk'], xp: 260 },
  { id: 'frosttufts', kind: 'collect', name: 'Frost Tufts', item: 'Frost tuft', items: 'Frost tufts', need: 10, chance: 0.65, from: ['snowling'], xp: 260 },
  { id: 'dustpelts', kind: 'collect', name: 'Dusty Pelts', item: 'Canyon wolf pelt', items: 'Canyon wolf pelts', need: 8, chance: 0.5, from: ['canyonwolf'], xp: 260 },
  { id: 'foxbrush', kind: 'collect', name: 'Red Fox Brushes', item: 'Fox brush', items: 'Fox brushes', need: 4, chance: 0.7, from: ['fox'], xp: 260 },
  { id: 'shells', kind: 'collect', name: 'Armabee Shells', item: 'Armabee shell', items: 'Armabee shells', need: 8, chance: 0.6, from: ['armabee'], xp: 260 },
  { id: 'monkroose', kind: 'collect', name: 'Monkroose Tails', item: 'Striped tail', items: 'Striped tails', need: 4, chance: 0.7, from: ['monkroose'], xp: 260 },
  { id: 'dinohides', kind: 'collect', name: 'Thick Hides', item: 'Thick hide', items: 'Thick hides', need: 8, chance: 0.6, from: ['triceratops', 'parasaurolophus', 'apatosaurus', 'stegosaurus', 'trex'], xp: 260 },
  { id: 'fins', kind: 'collect', name: 'Finback Fins', item: 'Finback fin', items: 'Finback fins', need: 10, chance: 0.6, from: ['finback'], xp: 260 },
  { id: 'chiefWorgs', kind: 'slay', name: 'Out After Dark', item: 'Worg slain', items: 'Worgs slain', need: 8, chance: 1, from: ['worg'], xp: 200 },
  { id: 'chiefVoidwalkers', kind: 'slay', name: 'Banish the Bound', item: 'Voidwalker banished', items: 'Voidwalkers banished', need: 10, chance: 1, from: ['voidwalker'], xp: 200 },
  { id: 'chiefStarfallen', kind: 'slay', name: 'Restless Spirits', item: 'Apparition laid to rest', items: 'Apparitions laid to rest', need: 10, chance: 1, from: ['apparition'], xp: 200 },
  { id: 'chiefDreadlords', kind: 'slay', name: 'Lords of the Dusk', item: 'Dreadlord slain', items: 'Dreadlords slain', need: 4, chance: 1, from: ['dreadlord'], xp: 220 },
  { id: 'chiefInfernals', kind: 'slay', name: 'Stones from the Sky', item: 'Infernal shattered', items: 'Infernals shattered', need: 6, chance: 1, from: ['infernal'], xp: 200 },
  { id: 'chiefCryptfiends', kind: 'slay', name: 'Cut the Threads', item: 'Crypt fiend slain', items: 'Crypt fiends slain', need: 8, chance: 1, from: ['cryptfiend'], xp: 200 },
  { id: 'chiefGargoyles', kind: 'slay', name: 'Ground the Gargoyles', item: 'Gargoyle shattered', items: 'Gargoyles shattered', need: 10, chance: 1, from: ['gargoyle'], xp: 200 },
  // The Death Knight's first (risen.ts), never on the board: WoW's own, by its names.
  { id: 'havenarrows', kind: 'gather', name: 'Tonight We Dine In Havenshire', item: 'Saronite Arrow', items: 'Saronite Arrows', need: 8, chance: 1, from: [], xp: 240, thing: 'lm_fd_saronite', lie: 'open', off: true },
  { id: 'lightspoint', kind: 'slay', name: 'Massacre At Light\'s Point', item: 'Scarlet Fleet Defender slain', items: 'Scarlet Fleet Defenders slain', need: 10, chance: 1, from: ['fleetdefender'], xp: 200, off: true },
  { id: 'crusaderskulls', kind: 'collect', name: 'Noth\'s Special Brew', item: 'Crusader Skull', items: 'Crusader Skulls', need: 7, chance: 0.7, from: ['scarletinfantry', 'scarletmarksman', 'scarletcaptain'], xp: 240, off: true },
  // And the Scarlet Enclave's, for afterwards.
  { id: 'crusadecitizens', kind: 'slay', name: 'An End To All Things', item: 'Scarlet citizen slain', items: 'Scarlet citizens slain', need: 11, chance: 1, from: ['scarletpeasant', 'scarletminer'], xp: 200 },
  { id: 'havenbridles', kind: 'collect', name: 'Grand Theft Palomino', item: 'Havenshire bridle', items: 'Havenshire bridles', need: 5, chance: 0.8, from: ['havenhorse'], xp: 240 },
  { id: 'crusadesoldiers', kind: 'slay', name: 'Ambush At The Overlook', item: 'Scarlet soldier slain', items: 'Scarlet soldiers slain', need: 10, chance: 1, from: ['scarletinfantry', 'scarletmarksman', 'scarletcaptain'], xp: 200 },
  { id: 'chiefBanshees', kind: 'slay', name: 'Hush the Wailing', item: 'Banshee laid to rest', items: 'Banshees laid to rest', need: 10, chance: 1, from: ['banshee'], xp: 200 },
  { id: 'chiefMossrot', kind: 'slay', name: 'Lay Them Down', item: 'Mossflayer slain', items: 'Mossflayers slain', need: 10, chance: 1, from: ['mossflayer', 'mosscannibal'], xp: 200 },
  { id: 'chiefAboms', kind: 'slay', name: 'Unstitched', item: 'Abomination slain', items: 'Abominations slain', need: 6, chance: 1, from: ['abomination', 'abomspewer'], xp: 200 },
  { id: 'chiefWorgen', kind: 'slay', name: 'The Nightbane Pack', item: 'Worgen slain', items: 'Worgen slain', need: 10, chance: 1, from: ['worgen', 'worgencaster'], xp: 200 },
  { id: 'chiefHippogryphs', kind: 'slay', name: 'Wings over the Treetops', item: 'Hippogryph slain', items: 'Hippogryphs slain', need: 10, chance: 1, from: ['hippogryph'], xp: 200 },
  { id: 'chiefHyenas', kind: 'slay', name: 'The Laughing Pack', item: 'Hyena slain', items: 'Hyenas slain', need: 12, chance: 1, from: ['hyena'], xp: 200 },
  { id: 'chiefLions', kind: 'slay', name: 'Pride Before a Fall', item: 'Lion slain', items: 'Lions slain', need: 10, chance: 1, from: ['lion', 'lioness'], xp: 200 },
  { id: 'chiefTigers', kind: 'slay', name: 'Tiger Hunt', item: 'Tiger slain', items: 'Tigers slain', need: 10, chance: 1, from: ['tiger'], xp: 200 },
  { id: 'chiefSabers', kind: 'slay', name: 'Sabre Rattling', item: 'Sabercat slain', items: 'Sabercats slain', need: 10, chance: 1, from: ['frostsaber'], xp: 200 },
  { id: 'chiefSilvermanes', kind: 'slay', name: 'Howls in the Hills', item: 'Silvermane slain', items: 'Silvermanes slain', need: 10, chance: 1, from: ['silvermane'], xp: 200 },
  { id: 'chiefGryphons', kind: 'slay', name: 'Mind Your Head', item: 'Gryphon slain', items: 'Gryphons slain', need: 8, chance: 1, from: ['gryphon'], xp: 200 },
  { id: 'chiefGorillas', kind: 'slay', name: 'Chest Beaters', item: 'Gorilla slain', items: 'Gorillas slain', need: 10, chance: 1, from: ['gorilla', 'silverback'], xp: 200 },
  { id: 'chiefPanthers', kind: 'slay', name: 'Not Fireflies', item: 'Panther slain', items: 'Panthers slain', need: 10, chance: 1, from: ['panther'], xp: 200 },
  { id: 'chiefBears', kind: 'slay', name: 'Bear Country', item: 'Bear slain', items: 'Bears slain', need: 8, chance: 1, from: ['bear'], xp: 200 },
  { id: 'chiefGrubs', kind: 'slay', name: 'Crush the Brood', item: 'Carrion grub slain', items: 'Carrion grubs slain', need: 10, chance: 1, from: ['grub', 'grubdevourer'], xp: 200 },
  { id: 'chiefBlight', kind: 'slay', name: 'Cull the Blighted', item: 'Blighted beast slain', items: 'Blighted beasts slain', need: 10, chance: 1, from: ['plaguebear', 'plagueboar', 'plaguehound'], xp: 200 },
  { id: 'chiefYetis', kind: 'slay', name: 'Big Feet', item: 'Yeti slain', items: 'Yetis slain', need: 6, chance: 1, from: ['yeti'], xp: 200 },
  { id: 'chiefGnomes', kind: 'slay', name: 'Gnomes Gone Bad', item: 'Gnome slain', items: 'Gnomes slain', need: 12, chance: 1, from: ['gnome', 'sparkwright', 'radguard'], xp: 200 },
  { id: 'chiefCorsairs', kind: 'slay', name: 'Repel Boarders', item: 'Pirate slain', items: 'Pirates slain', need: 15, chance: 1, from: ['corsair', 'finback', 'jawbrute', 'buccaneer', 'magus'], xp: 200 },
  { id: 'chiefNaga', kind: 'slay', name: 'Turn the Tide', item: 'Naga slain', items: 'Naga slain', need: 10, chance: 1, from: ['naga', 'nagacaster'], xp: 200 },
  { id: 'chiefCrusade', kind: 'slay', name: 'Zeal Unchecked', item: 'Crusader slain', items: 'Crusaders slain', need: 12, chance: 1, from: ['crusader', 'inquisitor'], xp: 200 },
  { id: 'chiefTrolls', kind: 'slay', name: 'Troll Trouble', item: 'Troll slain', items: 'Trolls slain', need: 12, chance: 1, from: ['troll', 'trollaxe', 'trollhexer', 'foresttroll', 'foresttrollaxe', 'foresttrollhexer', 'sandtroll', 'sandtrollhexer', 'icetroll', 'icetrollhexer'], xp: 200 },
  { id: 'chiefRaptorPacks', kind: 'slay', name: 'Feeding Time', item: 'Raptor slain', items: 'Raptors slain', need: 12, chance: 1, from: ['raptor'], xp: 200 },
  { id: 'chiefDwarves', kind: 'slay', name: 'Douse the Forges', item: 'Dwarf slain', items: 'Dwarves slain', need: 10, chance: 1, from: ['ironguard', 'firebinder'], xp: 200 },
  { id: 'chiefGolems', kind: 'slay', name: 'Cinders to Ash', item: 'Elemental slain', items: 'Elementals slain', need: 10, chance: 1, from: ['golemling', 'golem'], xp: 200 },
  { id: 'chiefQuill', kind: 'slay', name: 'Bristles and Tusks', item: 'Quilboar slain', items: 'Quilboar slain', need: 12, chance: 1, from: ['quilboar', 'earthcaller'], xp: 200 },
  { id: 'chiefTauren', kind: 'slay', name: 'The Grimtotem Feud', item: 'Grimtotem slain', items: 'Grimtotem slain', need: 10, chance: 1, from: ['tauren', 'taurencaster'], xp: 200 },
  { id: 'chiefZombies', kind: 'slay', name: 'Feed the Pyre', item: 'Corpse burned', items: 'Corpses burned', need: 12, chance: 1, from: ['zombie', 'ghoul'], xp: 200 },
  { id: 'chiefMurlocs', kind: 'slay', name: 'Muddy Waters', item: 'Murloc slain', items: 'Murlocs slain', need: 12, chance: 1, from: ['murloc', 'tideseer'], xp: 200 },
  { id: 'chiefDeathless', kind: 'slay', name: 'The Forsaken Watch', item: 'Forsaken slain', items: 'Forsaken slain', need: 10, chance: 1, from: ['gravewarden', 'plaguebrewer', 'deathstalker'], xp: 200 },
  { id: 'chiefDragonspawn', kind: 'slay', name: 'Blood of the Wyrm', item: 'Dragonspawn slain', items: 'Dragonspawn slain', need: 10, chance: 1, from: ['dragonspawn', 'wyrmkin', 'scalebane'], xp: 200 },
  { id: 'chiefCentaurs', kind: 'slay', name: 'Hooves of War', item: 'Centaur slain', items: 'Centaurs slain', need: 8, chance: 1, from: ['centaur', 'centaurcaster', 'centaurbrute'], xp: 200 },
  { id: 'chiefCragfists', kind: 'slay', name: 'The Hill Complains', item: 'Elemental slain', items: 'Elementals slain', need: 8, chance: 1, from: ['rockelemental'], xp: 200 },
  { id: 'chiefBrinecrests', kind: 'slay', name: 'Only Water', item: 'Elemental slain', items: 'Elementals slain', need: 8, chance: 1, from: ['waterelemental'], xp: 200 },
  { id: 'chiefSandgales', kind: 'slay', name: 'Still the Storm', item: 'Elemental slain', items: 'Elementals slain', need: 8, chance: 1, from: ['airelemental'], xp: 200 },
  { id: 'chiefTroggs', kind: 'slay', name: 'Back into the Deep', item: 'Trogg slain', items: 'Troggs slain', need: 10, chance: 1, from: ['trogg', 'troggcaster'], xp: 200 },
  { id: 'chiefKobolds', kind: 'slay', name: 'Snuff the Candles', item: 'Kobold slain', items: 'Kobolds slain', need: 12, chance: 1, from: ['kobold', 'rockcaller'], xp: 200 },
  { id: 'chiefGnolls', kind: 'slay', name: 'Paws Off', item: 'Gnoll slain', items: 'Gnolls slain', need: 12, chance: 1, from: ['gnoll', 'gnollmystic', 'gnollbrute'], xp: 200 },
  // The crypt's and Moonwood's, thin after each kind kept to one zone.
  { id: 'bowstrings', kind: 'collect', name: 'Cut Their Strings', item: 'Gut bowstring', items: 'Gut bowstrings', need: 8, chance: 0.6, from: ['archer'], xp: 260 },
  { id: 'chiefSkelmages', kind: 'slay', name: 'Silence the Bonecallers', item: 'Mage slain', items: 'Mages slain', need: 8, chance: 1, from: ['skelmage'], xp: 200 },
  { id: 'chiefGhouls', kind: 'slay', name: 'Gnawing Hunger', item: 'Ghoul slain', items: 'Ghouls slain', need: 12, chance: 1, from: ['ghoul'], xp: 200 },
  { id: 'seeds', kind: 'collect', name: 'Moonbloom Seeds', item: 'Moonbloom seed', items: 'Moonbloom seeds', need: 8, chance: 0.6, from: ['nightelfdruid'], xp: 260 },
  { id: 'chiefSentinels', kind: 'slay', name: 'Shadows of the Sentinels', item: 'Sentinel slain', items: 'Sentinels slain', need: 12, chance: 1, from: ['nightelf'], xp: 200 },
  { id: 'chiefDuskhammer', kind: 'slay', name: 'Not Today', item: 'Cultist slain', items: 'Cultists slain', need: 12, chance: 1, from: ['duskzealot', 'duskdoomsayer'], xp: 200 },
  { id: 'chiefThreshers', kind: 'slay', name: 'The One That Got Away', item: 'Thresher slain', items: 'Threshers slain', need: 8, chance: 1, from: ['threshadon'], xp: 200 },
  { id: 'chiefScarabs', kind: 'slay', name: 'Underfoot', item: 'Scarab slain', items: 'Scarabs slain', need: 12, chance: 1, from: ['scarab'], xp: 200 },
  { id: 'chiefTanks', kind: 'slay', name: 'Parked for Good', item: 'Crawler wrecked', items: 'Crawlers wrecked', need: 6, chance: 1, from: ['gnometank'], xp: 210 },
  { id: 'chiefSentries', kind: 'slay', name: 'Off Duty', item: 'Sentry wrecked', items: 'Sentries wrecked', need: 10, chance: 1, from: ['gnomestrider'], xp: 200 },
  { id: 'chiefBots', kind: 'slay', name: 'Out of Warranty', item: 'Enforcer wrecked', items: 'Enforcers wrecked', need: 7, chance: 1, from: ['gnomebot'], xp: 210 },
  { id: 'chiefGiraffes', kind: 'slay', name: 'Heads Above', item: 'Giraffe slain', items: 'Giraffes slain', need: 5, chance: 1, from: ['giraffe'], xp: 200 },
  { id: 'chiefHounds', kind: 'slay', name: 'Call Off the Dogs', item: 'Hound slain', items: 'Hounds slain', need: 12, chance: 1, from: ['firehound'], xp: 200 },
  { id: 'chiefRemnants', kind: 'slay', name: 'Bright and Angry', item: 'Remnant slain', items: 'Remnants slain', need: 8, chance: 1, from: ['arcaneelemental'], xp: 210 },
  { id: 'chiefLostOnes', kind: 'slay', name: 'No Way Home', item: 'Outcast slain', items: 'Outcasts slain', need: 10, chance: 1, from: ['lostone'], xp: 200 },
  { id: 'chiefEarthen', kind: 'slay', name: 'Old Orders', item: 'Mason slain', items: 'Masons slain', need: 8, chance: 1, from: ['earthen'], xp: 200 },
  { id: 'chiefVrykul', kind: 'slay', name: 'Cut Them Down to Size', item: 'Vrykul slain', items: 'Vrykul slain', need: 10, chance: 1, from: ['vrykul', 'vrykulmaiden', 'vrykulseer'], xp: 200 },
  { id: 'chiefVargul', kind: 'slay', name: 'Twice Dead', item: 'Vargul slain', items: 'Vargul slain', need: 8, chance: 1, from: ['vargul'], xp: 200 },
  { id: 'chiefKvaldir', kind: 'slay', name: 'Back Under the Waves', item: 'Raider slain', items: 'Raiders slain', need: 10, chance: 1, from: ['kvaldir'], xp: 200 },
  { id: 'chiefMammoths', kind: 'slay', name: 'The Ground Shakes', item: 'Mammoth slain', items: 'Mammoths slain', need: 6, chance: 1, from: ['mammoth'], xp: 200 },
  { id: 'chiefRhinos', kind: 'slay', name: 'Charge Sheet', item: 'Rhino slain', items: 'Rhinos slain', need: 7, chance: 1, from: ['rhino'], xp: 200 },
  { id: 'chiefShoveltusks', kind: 'slay', name: 'Venison for Ninety', item: 'Shoveltusk slain', items: 'Shoveltusks slain', need: 7, chance: 1, from: ['shoveltusk'], xp: 200 },
  { id: 'chiefIronDwarves', kind: 'slay', name: 'Metal Fatigue', item: 'Iron dwarf slain', items: 'Iron dwarves slain', need: 10, chance: 1, from: ['irondwarf', 'ironrunner'], xp: 200 },
  { id: 'chiefDrakkari', kind: 'slay', name: 'Steps of the Ziggurat', item: 'Drakkari slain', items: 'Drakkari slain', need: 12, chance: 1, from: ['drakkari', 'drakkarioracle'], xp: 200 },
  { id: 'chiefJormungar', kind: 'slay', name: 'Holes in the Snow', item: 'Worm slain', items: 'Worms slain', need: 8, chance: 1, from: ['jormungar'], xp: 200 },
  { id: 'chiefSapphireWasps', kind: 'slay', name: 'The Buzz about the Hive', item: 'Wasp slain', items: 'Wasps slain', need: 12, chance: 1, from: ['sapphirewasp'], xp: 200 },
  { id: 'chiefFrostGiants', kind: 'slay', name: 'The Bigger They Are', item: 'Frost giant slain', items: 'Frost giants slain', need: 5, chance: 1, from: ['frostgiant'], xp: 200 },
  { id: 'chiefIceElementals', kind: 'slay', name: 'Break the Ice', item: 'Elemental broken', items: 'Elementals broken', need: 8, chance: 1, from: ['iceelemental'], xp: 200 },
  { id: 'chiefMagnataurs', kind: 'slay', name: 'Beneath Their Feet', item: 'Magnataur slain', items: 'Magnataur slain', need: 5, chance: 1, from: ['magnataur'], xp: 200 },
  { id: 'chiefNerubians', kind: 'slay', name: 'Under the Floor', item: 'Nerubian slain', items: 'Nerubians slain', need: 9, chance: 1, from: ['nerubian'], xp: 200 },
  { id: 'chiefGeists', kind: 'slay', name: 'Hop, Skip and Drop', item: 'Geist slain', items: 'Geists slain', need: 12, chance: 1, from: ['geist'], xp: 200 },
  { id: 'chiefValkyr', kind: 'slay', name: 'Not Chosen Today', item: 'Valkyr slain', items: 'Valkyr slain', need: 7, chance: 1, from: ['valkyr'], xp: 200 },
  { id: 'chiefWolvar', kind: 'slay', name: 'Badgered', item: 'Wolvar slain', items: 'Wolvar slain', need: 12, chance: 1, from: ['wolvar'], xp: 200 },
  { id: 'chiefGorlocs', kind: 'slay', name: 'Big Mouths', item: 'Gorloc slain', items: 'Gorlocs slain', need: 10, chance: 1, from: ['gorloc'], xp: 200 },
  { id: 'chiefProtodrakes', kind: 'slay', name: 'Counting Sheep', item: 'Proto-Drake slain', items: 'Proto-Drakes slain', need: 6, chance: 1, from: ['protodrake'], xp: 200 },
  { id: 'chiefFelOrcs', kind: 'slay', name: 'Seeing Red', item: 'Fel orc slain', items: 'Fel orcs slain', need: 12, chance: 1, from: ['felorc', 'felorccaster'], xp: 200 },
  { id: 'chiefBloodElves', kind: 'slay', name: 'Lights Out', item: 'Blood elf slain', items: 'Blood elves slain', need: 11, chance: 1, from: ['bloodelf', 'bloodelfcaster'], xp: 200, not: ['azuremyst', 'bloodmyst'] },
  { id: 'chiefArakkoa', kind: 'slay', name: 'Out of the Trees', item: 'Arakkoa slain', items: 'Arakkoa slain', need: 12, chance: 1, from: ['arakkoa', 'arakkoamage'], xp: 200 },
  { id: 'chiefEthereals', kind: 'slay', name: 'No Refunds', item: 'Ethereal slain', items: 'Ethereals slain', need: 10, chance: 1, from: ['ethereal', 'etherealcaster'], xp: 200 },
  { id: 'chiefBroken', kind: 'slay', name: 'Broken Promises', item: 'Broken slain', items: 'Broken slain', need: 11, chance: 1, from: ['broken', 'brokenseer'], xp: 200 },
  { id: 'chiefMoarg', kind: 'slay', name: 'Management', item: 'Overseer slain', items: 'Overseers slain', need: 6, chance: 1, from: ['moarg'], xp: 200 },
  { id: 'chiefDemonHunters', kind: 'slay', name: 'Blind Fury', item: 'Demon hunter slain', items: 'Demon hunters slain', need: 8, chance: 1, from: ['demonhunter'], xp: 200 },
  { id: 'chiefTerrorfiends', kind: 'slay', name: 'Two Mouths to Feed', item: 'Terrorfiend slain', items: 'Terrorfiends slain', need: 7, chance: 1, from: ['terrorfiend'], xp: 200 },
  { id: 'chiefVoidwraiths', kind: 'slay', name: 'Avoid the Void', item: 'Voidwraith slain', items: 'Voidwraiths slain', need: 9, chance: 1, from: ['voidwraith'], xp: 200 },
  { id: 'chiefRockflayers', kind: 'slay', name: 'Clip the Scythes', item: 'Flayer slain', items: 'Flayers slain', need: 10, chance: 1, from: ['rockflayer'], xp: 200 },
  { id: 'chiefFungalGiants', kind: 'slay', name: 'Cap in Hand', item: 'Fungus giant slain', items: 'Fungus giants slain', need: 5, chance: 1, from: ['fungalgiant'], xp: 200 },
  { id: 'chiefColossi', kind: 'slay', name: 'Hard as Nails', item: 'Colossus slain', items: 'Colossi slain', need: 5, chance: 1, from: ['colossus'], xp: 200 },
  { id: 'chiefRavagers', kind: 'slay', name: 'Off the Menu', item: 'Ravager slain', items: 'Ravagers slain', need: 12, chance: 1, from: ['ravager'], xp: 200 },
  { id: 'chiefHellboars', kind: 'slay', name: 'Boar War', item: 'Helboar slain', items: 'Helboars slain', need: 11, chance: 1, from: ['helboar'], xp: 200 },
  { id: 'chiefClefthoofs', kind: 'slay', name: 'Bull at a Gate', item: 'Clefthoof slain', items: 'Clefthoof slain', need: 6, chance: 1, from: ['clefthoof'], xp: 200 },
  { id: 'chiefTalbuks', kind: 'slay', name: 'Fair Game', item: 'Talbuck slain', items: 'Talbucks slain', need: 10, chance: 1, from: ['talbuk'], xp: 200 },
  { id: 'chiefWindrocs', kind: 'slay', name: 'Bird Strike', item: 'Windroc slain', items: 'Windrocs slain', need: 12, chance: 1, from: ['windroc'], xp: 200 },
  { id: 'chiefWarpstalkers', kind: 'slay', name: 'Stalk the Stalkers', item: 'Warp Stalker slain', items: 'Warpstalkers slain', need: 11, chance: 1, from: ['warpstalker'], xp: 200 },
  { id: 'chiefEagles', kind: 'slay', name: 'Off the Flight Path', item: 'Eagle slain', items: 'Eagles slain', need: 10, chance: 1, from: ['eagle'], xp: 200 },
  { id: 'chiefWarBoars', kind: 'slay', name: 'Break the Charge', item: 'War boar slain', items: 'War boars slain', need: 10, chance: 1, from: ['warboar'], xp: 200 },
  { id: 'chiefManaWyrms', kind: 'slay', name: 'A Drain on Resources', item: 'Mana wyrm slain', items: 'Mana wyrms slain', need: 10, chance: 1, from: ['manawyrm'], xp: 200 },
  { id: 'chiefNetherRays', kind: 'slay', name: 'Ray of Hope', item: 'Netherskate slain', items: 'Netherskates slain', need: 10, chance: 1, from: ['netherray'], xp: 200 },
  { id: 'chiefSporebats', kind: 'slay', name: 'Spore Loser', item: 'Sporebat slain', items: 'Sporebats slain', need: 12, chance: 1, from: ['sporebat'], xp: 200 },
  { id: 'chiefMoths', kind: 'slay', name: 'Lamps Out', item: 'Teromoth slain', items: 'Teromoths slain', need: 12, chance: 1, from: ['moth'], xp: 200 },
  { id: 'chiefHydras', kind: 'slay', name: 'Heads You Lose', item: 'Hydra slain', items: 'Hydras slain', need: 5, chance: 1, from: ['hydra'], xp: 200 },
  { id: 'chiefRevenants', kind: 'slay', name: 'Loose Weather', item: 'Revenant slain', items: 'Revenants slain', need: 10, chance: 1, from: ['stormrevenant', 'stonerevenant', 'flamerevenant', 'waterrevenant'], xp: 200 },
  { id: 'chiefDeathKnights', kind: 'slay', name: 'Knight School', item: 'Death knight slain', items: 'Death knights slain', need: 10, chance: 1, from: ['deathknight'], xp: 200 },
  { id: 'chiefAuchenay', kind: 'slay', name: 'Quiet as the Grave', item: 'Auchenai slain', items: 'Auchenai slain', need: 10, chance: 1, from: ['auchenai', 'auchenaipriest'], xp: 200 },
  { id: 'chiefWretched', kind: 'slay', name: 'Out of Their Misery', item: 'Wretched slain', items: 'Wretched slain', need: 12, chance: 1, from: ['wretched'], xp: 200 },
  { id: 'chiefDurnhold', kind: 'slay', name: 'History Lesson', item: 'Durnholde guard slain', items: 'Durnholde guards slain', need: 10, chance: 1, from: ['durnholde'], xp: 200 },
  { id: 'chiefInfinite', kind: 'slay', name: 'A Stitch in Time', item: 'Infinity dragonkin slain', items: 'Infinity dragonkin slain', need: 9, chance: 1, from: ['infinite', 'infinitecaster'], xp: 200 },
  { id: 'chiefBogstrocks', kind: 'slay', name: 'First Things First', item: 'Bogstrok slain', items: 'Bogstrocks slain', need: 10, chance: 1, from: ['bogstrok'], xp: 200 },
  { id: 'chiefFrayers', kind: 'slay', name: 'Weeding', item: 'Frayer slain', items: 'Frayers slain', need: 10, chance: 1, from: ['frayer'], xp: 200 },
  { id: 'chiefYmirhar', kind: 'slay', name: 'A Good Death, Twice', item: 'Ymirjar slain', items: 'Ymirjar slain', need: 10, chance: 1, from: ['ymirjar', 'ymirjarseer'], xp: 200 },
  { id: 'chiefRuneconstructs', kind: 'slay', name: 'Stone Deaf', item: 'Runeconstruct broken', items: 'Runeconstructs broken', need: 8, chance: 1, from: ['runeconstruct'], xp: 200 },
  { id: 'chiefIronVrykul', kind: 'slay', name: 'Metal Fatigue', item: 'Siegebreaker broken', items: 'Siegebreakers broken', need: 9, chance: 1, from: ['ironvrykul'], xp: 200 },
  { id: 'chiefArgents', kind: 'slay', name: 'Best of Ten', item: 'Champion bested', items: 'Champions bested', need: 10, chance: 1, from: ['argent', 'argentpriest'], xp: 200 },
  { id: 'chiefSoulguards', kind: 'slay', name: 'Reaping What They Sow', item: 'Soulguard slain', items: 'Soulguards slain', need: 9, chance: 1, from: ['soulreaper'], xp: 200 },
  { id: 'chiefPhantoms', kind: 'slay', name: 'The Whole Shift', item: 'Phantom laid to rest', items: 'Phantoms laid to rest', need: 10, chance: 1, from: ['spectralfootman', 'phantommage', 'ghostlypriest'], xp: 200 },
  { id: 'chiefMoulten', kind: 'slay', name: 'Mind Your Head', item: 'Molten Giant broken', items: 'Molten Giants broken', need: 6, chance: 1, from: ['moltengiant'], xp: 200 },
  { id: 'chiefTalons', kind: 'slay', name: 'Changing of the Guard', item: 'Deathtalon broken', items: 'Deathtalons broken', need: 10, chance: 1, from: ['talonguard', 'talonwing'], xp: 200 },
  { id: 'chiefGurubash', kind: 'slay', name: 'Blood Is Thicker', item: 'Gurubashi troll slain', items: 'Gurubashi trolls slain', need: 10, chance: 1, from: ['gurubashi', 'gurubashaxe', 'gurubashberserker'], xp: 200 },
  { id: 'chiefQiraj', kind: 'slay', name: 'A Thousand Years Later', item: 'Qiraji broken', items: 'Qiraji broken', need: 10, chance: 1, from: ['qirajiwarrior', 'swarmguard'], xp: 200 },
  { id: 'chiefObsidian', kind: 'slay', name: 'House of Glass', item: 'Obsidian Destroyer shattered', items: 'Obsidian Destroyers shattered', need: 6, chance: 1, from: ['obsidian'], xp: 200 },
  { id: 'chiefTentacles', kind: 'slay', name: 'Eyes Bigger Than His Belly', item: 'Tentacle severed', items: 'tentacles severed', need: 8, chance: 1, from: ['eyetentacle', 'clawtentacle'], xp: 200 },
  { id: 'chiefNaxxKnights', kind: 'slay', name: 'Death Takes a Holiday', item: 'Death knight unhorsed', items: 'Death knights put down', need: 10, chance: 1, from: ['cavalier', 'naxxknight', 'naxxcaptain', 'necroknight'], xp: 200 },
  { id: 'chiefUnholyAxes', kind: 'slay', name: 'An Axe to Grind', item: 'Unholy Axe broken', items: 'Unholy Axes broken', need: 6, chance: 1, from: ['unholyaxe'], xp: 200 },
  { id: 'chiefOpera', kind: 'slay', name: 'Break a Leg', item: 'Spectral Performer slain', items: 'Opera Players slain', need: 8, chance: 1, from: ['operaplayer'], xp: 200 },
  { id: 'chiefTurtles', kind: 'slay', name: 'Turtle Neck', item: 'Dragon turtle slain', items: 'Dragon turtles slain', need: 6, chance: 1, from: ['dragonturtle'], xp: 200 },
  // Eversong's, the Ghostlands', Azuremyst's and Bloodmyst's own.
  { id: 'dragonhawkdown', kind: 'collect', name: 'Down Payment', item: 'Dragonhawk plume', items: 'Dragonhawk plumes', need: 8, chance: 0.6, from: ['dragonhawk'], xp: 255 },
  { id: 'chiefDragonhawks', kind: 'slay', name: 'Out of the Sun', item: 'Dragonhawk slain', items: 'Dragonhawks slain', need: 9, chance: 1, from: ['dragonhawk'], xp: 195 },
  { id: 'lynxcollars', kind: 'collect', name: 'Somebody\'s Cat', item: 'Lynx collar', items: 'Lynx collars', need: 7, chance: 0.6, from: ['lynx'], xp: 255, zones: ['eversong', 'ghostlands'] },
  { id: 'sunhawkmissives', kind: 'collect', name: 'Other People\'s Post', item: 'Sunhawk missive', items: 'Sunhawk missives', need: 8, chance: 0.6, from: ['bloodelf', 'bloodelfcaster'], xp: 260, zones: ['bloodmyst'] },
  { id: 'chiefSunhawks', kind: 'slay', name: 'Uninvited', item: 'Blood elf slain', items: 'Blood elves slain', need: 11, chance: 1, from: ['bloodelf', 'bloodelfcaster'], xp: 200, zones: ['azuremyst', 'bloodmyst'] },
  { id: 'amaniLynx', kind: 'slay', name: 'Here, Kitty', item: 'Lynx slain', items: 'Lynxes slain', need: 8, chance: 1, from: ['lynx'], xp: 195 },
  { id: 'amaniBears', kind: 'slay', name: 'Bear Necessities', item: 'War bear slain', items: 'War bears slain', need: 6, chance: 1, from: ['warbear'], xp: 200 },
  { id: 'sunwellDoomfire', kind: 'slay', name: 'Out With It', item: 'Destroyer slain', items: 'Destroyers slain', need: 5, chance: 1, from: ['doomfire'], xp: 205 },
  { id: 'chiefFleshbeasts', kind: 'slay', name: 'Mind the Teeth', item: 'Fleshbeast slain', items: 'Fleshbeasts slain', need: 6, chance: 1, from: ['fleshbeast'], xp: 200 },
  { id: 'chiefBrutes', kind: 'slay', name: 'Doormen', item: 'Lair Brute slain', items: 'Lair Brutes slain', need: 6, chance: 1, from: ['lairbrute'], xp: 200 },
  { id: 'chiefSeaGiants', kind: 'slay', name: 'High Tide', item: 'Sea giant slain', items: 'Sea giants slain', need: 5, chance: 1, from: ['seagiant'], xp: 220 },
  { id: 'chiefWyverns', kind: 'slay', name: 'Shadows on the Cliffs', item: 'Wyvern slain', items: 'Wyverns slain', need: 8, chance: 1, from: ['wyvern'], xp: 200 },
  { id: 'chiefWarGolems', kind: 'slay', name: 'Break the Mould', item: 'Golem broken', items: 'Golems broken', need: 6, chance: 1, from: ['wargolem'], xp: 200 },
  { id: 'chiefLashers', kind: 'slay', name: 'Weeding', item: 'Lasher slain', items: 'Lashers slain', need: 8, chance: 1, from: ['lasher'], xp: 200 },
  { id: 'chiefBorers', kind: 'slay', name: 'The Ground Moves', item: 'Borer slain', items: 'Borers slain', need: 8, chance: 1, from: ['borer'], xp: 200 },
  { id: 'chiefZhevras', kind: 'slay', name: 'Stripes on the Plain', item: 'Zhevra slain', items: 'Zhevras slain', need: 6, chance: 1, from: ['zhevra'], xp: 200 },
  { id: 'chiefStags', kind: 'slay', name: 'The Young Trees', item: 'Stag slain', items: 'Stags slain', need: 6, chance: 1, from: ['stag'], xp: 200 },
  // Objects in the world and deliveries (Steve, 2026-12-17), as WoW's own kinds (Steve: "Review real wow quest types
  // and objectives and use those rather than making up your own"): things to pick up by their camps or about the open
  // country (Milly's Harvest, Cactus Apple Surprise, Fungal Spores), the quest's item used on one thing of theirs, which
  // brings the camp down on you (Scarlet Diversions: burn the command tent), a landmark to scout (Explore: The Northern
  // Pylon), and errands to someone out at a landmark (Deliver / Find and speak: a giver's second step, the one it's
  // carried to having quests of their own). The made-up ones (snares, proclamations, graves, cauldrons, charges) are off.
  // Wanted (Steve 2026-12-18): a named outlaw and his guard, always at the same landmark (WANTED), his head the proof.
  { id: 'wantedEdric', kind: 'wanted', name: 'Wanted: Edric Vane', item: 'Edric\'s Head', items: 'Edric\'s Head', need: 1, chance: 1, from: [], xp: 300, zones: ['plains'],
    outlaw: { name: 'Edric Vane', type: 'woodbandit', guard: 'woodbandit', mark: 'windmill', torch: true } },
  { id: 'wantedSilas', kind: 'wanted', name: 'Wanted: Silas Dunmore', item: 'Silas\'s Signet', items: 'Silas\'s Signet', need: 1, chance: 1, from: [], xp: 300, zones: ['desert'],
    outlaw: { name: 'Silas Dunmore', type: 'bandit', guard: 'bandit', mark: 'ruins', torch: true } },
  { id: 'stolencrates', kind: 'gather', name: 'Recovered Goods', item: 'Stolen crate', items: 'Stolen crates', need: 6, chance: 1, from: RAIDERS, xp: 260, thing: 'mk_crate', lie: 'camps' },
  // (Stolen goods all lie in crates, so they're easy to find (Steve 2026-12-18); the ore was a lump lost among the rocks.)
  { id: 'stolenore', kind: 'gather', name: 'Ore Gone Missing', item: 'Crate of stolen ore', items: 'Crates of stolen ore', need: 6, chance: 1, from: DIGGERS, xp: 260, thing: 'mk_crate', lie: 'camps' },
  { id: 'everblooms', kind: 'gather', name: 'Something for the Vase', item: 'Golden everbloom', items: 'Golden everblooms', need: 8, chance: 1, from: [], xp: 240, thing: 'lm_fd_everbloom', lie: 'open', zones: ['eversong'] },
  { id: 'ghostcaps', kind: 'gather', name: 'Do Not Lick', item: 'Ghostcap', items: 'Ghostcaps', need: 8, chance: 1, from: [], xp: 240, thing: 'lm_fd_ghostcaps', lie: 'open', zones: ['ghostlands'] },
  { id: 'azurescrap', kind: 'gather', name: 'Some Assembly Required', item: 'Piece of the Exodar', items: 'Pieces of the Exodar', need: 8, chance: 1, from: [], xp: 240, thing: 'lm_fd_azurescrap', lie: 'open', zones: ['azuremyst'] },
  { id: 'redcrystals', kind: 'gather', name: 'A Touch of Red', item: 'Red crystal sample', items: 'Red crystal samples', need: 8, chance: 1, from: [], xp: 240, thing: 'lm_fd_bloodcrystal', lie: 'open', zones: ['bloodmyst'] },
  { id: 'meadowbloom', kind: 'gather', name: 'Meadowbloom', item: 'Meadowbloom', items: 'Meadowblooms', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_flower_2', lie: 'open', zones: ['forest', 'hinterlands'] },
  { id: 'mirecaps', kind: 'gather', name: 'Mirecaps', item: 'Mirecap', items: 'Mirecaps', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_mush_1', lie: 'open', zones: ['swamp', 'crater', 'jungle'] },
  { id: 'gravemoss', kind: 'gather', name: 'Gravemoss', item: 'Tuft of gravemoss', items: 'Tufts of gravemoss', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_mush_3', lie: 'open', zones: ['haunted', 'plague', 'felwood'], not: ['ghostlands'] },
  { id: 'sunthistle', kind: 'gather', name: 'Sunthistle', item: 'Sunthistle', items: 'Sunthistles', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_flower_4', lie: 'open', zones: ['desert', 'barrens', 'canyons', 'peaks'], not: ['borean'] },
  { id: 'frostbloom', kind: 'gather', name: 'Frostbloom', item: 'Frostbloom', items: 'Frostblooms', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_flower_3', lie: 'open', zones: ['snow', 'borean'] },
  { id: 'starlilies', kind: 'gather', name: 'Starlit Lilies', item: 'Starlit lily', items: 'Starlit lilies', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_flower_1', lie: 'open', zones: ['moonwood'], not: ['azuremyst', 'bloodmyst'] },
  { id: 'bloodvine', kind: 'gather', name: 'Bloodvine', item: 'Coil of bloodvine', items: 'Coils of bloodvine', need: 8, chance: 1, from: [], xp: 240, thing: 'sw_vine', lie: 'open', zones: ['jungle', 'cove'] },
  { id: 'driftcargo', kind: 'gather', name: 'Washed Ashore', item: 'Barrel of cargo', items: 'Barrels of cargo', need: 6, chance: 1, from: [], xp: 240, thing: 'pk_barrel', lie: 'open', zones: ['cove'] },
  { id: 'torchtents', kind: 'use', name: 'Up in Smoke', item: 'Command tent', items: 'Command tent burned', need: 1, chance: 1, from: WARBANDS, xp: 260, thing: 'tent', lie: 'camps', ask: 'Burn their command tent', tool: 'Flask of lamp oil', fx: 'fire' },
  { id: 'holywater', off: true, kind: 'use', name: 'Rest for the Restless', item: 'Open grave', items: 'Graves consecrated', need: 5, chance: 1, from: RESTLESS, xp: 260, thing: 'hw_dirt_grave', lie: 'camps', ask: 'Consecrate {n} open graves', tool: 'Flask of holy water', fx: 'holy' },
  { id: 'felcauldrons', off: true, kind: 'use', name: 'Purge the Taint', item: 'Fel cauldron', items: 'Cauldrons cleansed', need: 4, chance: 1, from: FEL, xp: 260, thing: 'mk_cauldron', lie: 'camps', ask: 'Cleanse {n} fel cauldrons', tool: 'Purifying salts', fx: 'holy' },
  { id: 'charges', off: true, kind: 'use', name: 'Bring Down the Tunnels', item: 'Tunnel mouth', items: 'Charges set', need: 4, chance: 1, from: DIGGERS, xp: 260, thing: 'rb_stone_l', lie: 'camps', ask: 'Set {n} blasting charges by their diggings', tool: 'Blasting charge', fx: 'fire' },
  { id: 'proclamations', off: true, kind: 'use', name: 'Tear Them Down', item: 'Proclamation', items: 'Proclamations torn down', need: 5, chance: 1, from: ZEALOTS, xp: 240, thing: 'poster', lie: 'camps', ask: 'Tear down {n} proclamations', fx: 'tear' },
  { id: 'snares', off: true, kind: 'use', name: 'Set the Snares', item: 'Game trail', items: 'Snares set', need: 4, chance: 1, from: PROWLERS, xp: 240, thing: 'mk_chain', lie: 'camps', ask: 'Set {n} snares by their dens', tool: "Trapper's snare", fx: 'plant' },
  { id: 'waymarkers', kind: 'explore', name: 'Scouting Ahead', item: 'Landmark', items: 'Landmark scouted', need: 1, chance: 1, from: [], xp: 200, lie: 'marks' },
  // (The city gate warden's, a new character's third, after their trainer: back to Goldshire, the letter delivered
  // walking in through its walls (the breadcrumb's way: State.crumb). Never offered by a zone: `off`.)
  // (A new character's second: Goldshire's Marshal sends them to their class trainer in the city, handed in by tapping
  // the trainer's building there. Never offered by a zone: `off`.)
  { id: 'trainer', kind: 'deliver', name: 'Visit Your Trainer', item: 'Letter of introduction', items: 'Letter of introduction', need: 1, chance: 1, from: [], xp: 150, off: true },
  // The other side's towns and posts (Steve 2026-12-25: "Add quests to slay mobs in those settlements"; assaults.ts): {held} the place, {tag} what its guards go by.
  { ...assault, id: 'assault_human', name: 'The Fall of {held}', assault: 'human', from: guardsWith('human') },
  { ...assault, id: 'assault_dwarf', name: 'Hammer and Tongs at {held}', assault: 'dwarf', from: guardsWith('dwarf') },
  { ...assault, id: 'assault_gnome', name: 'Short Work at {held}', assault: 'gnome', from: guardsWith('gnome') },
  { ...assault, id: 'assault_nightelf', name: 'The Sack of {held}', assault: 'nightelf', from: guardsWith('nightelf') },
  { ...assault, id: 'assault_highelf', name: 'Silence at {held}', assault: 'highelf', from: guardsWith('highelf') },
  { ...assault, id: 'assault_draenei', name: 'Lights Out at {held}', assault: 'draenei', from: guardsWith('draenei') },
  { ...assault, id: 'assault_orc', name: 'The March on {held}', assault: 'orc', from: guardsWith('orc') },
  { ...assault, id: 'assault_troll', name: 'No Quarter at {held}', assault: 'troll', from: guardsWith('troll') },
  { ...assault, id: 'assault_tauren', name: 'Trouble at {held}', assault: 'tauren', from: guardsWith('tauren') },
  { ...assault, id: 'assault_deathless', name: 'The Late Guards of {held}', assault: 'deathless', from: guardsWith('deathless') },
  { ...assault, id: 'assault_bloodelf', name: 'The Pride of {held}', assault: 'bloodelf', from: guardsWith('bloodelf') },
  // (Last Stand's errands in the city between bounties (Steve 2026-12-20): done the moment you open the building; no reward.)
  { id: 'talents', kind: 'deliver', name: 'A Talent Point to Spend', item: 'Talent point', items: 'Talent point', need: 1, chance: 1, from: [], xp: 0, off: true },
  { id: 'market', kind: 'deliver', name: 'Bags Full', item: 'Full bags', items: 'Full bags', need: 1, chance: 1, from: [], xp: 0, off: true },
  { id: 'letter', kind: 'deliver', name: 'A Letter for Goldshire', item: 'Sealed letter', items: 'Sealed letter', need: 1, chance: 1, from: [], xp: 0, off: true },
  { id: 'dispatch', kind: 'deliver', name: 'Urgent Dispatch', item: 'Sealed dispatch', items: 'Sealed dispatch', need: 1, chance: 1, from: [], xp: 150 },
  { id: 'provisions', kind: 'deliver', name: 'Provisions for the Watch', item: 'Sack of provisions', items: 'Sack of provisions', need: 1, chance: 1, from: [], xp: 150 },
  { id: 'poultice', kind: 'deliver', name: "A Healer's Errand", item: 'Herbal poultice', items: 'Herbal poultice', need: 1, chance: 1, from: [], xp: 150 },
  { id: 'letters', kind: 'deliver', name: 'Word from Home', item: 'Bundle of letters', items: 'Bundle of letters', need: 1, chance: 1, from: [], xp: 150 },
];
/** How many of a quest's mobs a map needs before it can be given (× need / chance; under 1 as cleared camps come
 *  back). (The arrow at the screen edge always points to the nearest of them.) */

/** What your talents do to one of your moves (Talent.mod), every rank added up. */
export function skillMod(s: Pick<State, 'talents' | 'cls' | 'works'>, own: AbilityId) {
  const out = { ...NO_MOD };
  for (const [id, n] of Object.entries(s.talents ?? {})) {
    const d = n ? MODS[s.cls ?? 'knight'].get(id) : undefined;
    if (d?.skills.includes(own)) for (const k in NO_MOD) out[k as keyof SkillMod] += (d[k as keyof SkillMod] ?? 0) * n;
  }
  const g = glyphMod(s.works, own, COOLS(own));
  if (g) { out.damage += g.damage; out.cooldown += g.cooldown; }
  return out;
}
/** A move that waits on a cooldown (a glyph shortens it), or doesn't (a glyph makes it hit harder). */
export const COOLS = (own: AbilityId) => { const k = skillOf(own); return k ? !k.damage && !k.dot && !k.ground && !!k.cooldown : (TWIN[own] ?? own) === 'trap'; };
/** The moves a glyph can be made for: all but the interrupt. */
export const glyphable = (cls: ClassId) => CLASS_ABILITIES[cls].filter(id => !['pummel', 'scatter'].includes(TWIN[id] ?? id));
/** Everything on you at once: talents, gear, and what your professions have made. */
export const allFx = (s: Pick<State, 'talents' | 'cls' | 'gear' | 'works'> & { style?: Style }): Effects => addFx(talentFx(s.talents, s.cls ?? 'knight', s.style), s.gear, worksFx(s.works));
const MODS = Object.fromEntries(Object.entries(CLASS_TALENTS).map(([c, t]) => [c, new Map(t.filter(x => x.mod).map(x => [x.id, x.mod!]))])) as Record<ClassId, Map<string, NonNullable<Talent['mod']>>>;
/** What your talents add as a skill of yours lands (Talent.bonus). */
export const talentBonuses = (s: State, skill: AbilityId) => CLASS_TALENTS[s.cls ?? 'knight'].filter(t => t.bonus?.skill === skill && (s.talents?.[t.id] ?? 0) > 0).map(t => t.bonus!);
/** What your talents may ready (Talent.ready), each with its chance at the ranks you have. */
export const readies = (s: State) => READIES[s.cls ?? 'knight'].filter(t => (s.talents?.[t.id] ?? 0) > 0).map(t => ({ ...t.ready!, chance: t.ready!.chance * s.talents[t.id]! }));
const READIES = Object.fromEntries(Object.entries(CLASS_TALENTS).map(([c, t]) => [c, t.filter(x => x.ready)])) as Record<ClassId, Talent[]>;
const f = (s: State, k: Effect) => s.fx[k] ?? 0;
const clamp01 = (most: number, x: number) => Math.max(0, Math.min(most, x)); // (a chance: never below nothing)
// The level's attributes, cached per level (mods() runs often).
const lvCache = new Map<string, Effects>();
const lv = (s: State, k: Effect) => { const key = `${s.cls ?? 'knight'}${s.level}`; let e = lvCache.get(key); if (!e) lvCache.set(key, e = levelFx(s.level, s.cls ?? 'knight')); return e[k] ?? 0; };

/** Your level's power: together with the Strength each level gives (+3% damage a level), damage grows ×1.5 every six
 *  levels, the same as enemies' health from one run level to the next. So at the level meant for a run level a fight
 *  takes the same number of hits whichever run it is, and going back down a run or two makes mobs fall in one or two. */
export const levelPower = (level: number, cls: ClassId = 'knight') => Math.pow(RUN.hp, (pace(level) - 1) / 6) / (1 + (CLASS_STAT_FX[cls][PRIMARY[cls]].damage ?? 0) * CLASS_BASE_STATS[cls][PRIMARY[cls]].per * (pace(level) - 1));

/** Every effect, in one place. */
/** Whether a free move (Effects.clear) can be this one: anything that costs, but an interrupt. */
export const freed = (id: AbilityId) => ABILITIES[id].rage > 0 && !['pummel', 'scatter'].includes(TWIN[id] ?? id);
export const mods = (s: State) => {
  const style: Style = s.style ?? 'shield', close = s.level >= IDENTITY.close.level ? s.cls ?? 'knight' : undefined, kit = s.kit?.styles?.[style], weapon = kit?.weapon ?? 'sword', wt = WEAPON_TYPES[weapon];
  const speed = (1 + f(s, 'haste')) * ((s.player?.flurry ?? 0) > 0 ? 1 + f(s, 'flurry') : 1), auto = AUTO[style];
  const maxHp = Math.round((PLAYER.hp + f(s, 'hp') + lv(s, 'hp')) * (1 + f(s, 'vigour')) * (close === 'druid' && style === 'shield' ? 1 + IDENTITY.close.hide : 1));
  return {
    style, weapon, off: kit?.off,
    /** Everything you deal is multiplied by `out` (gear and level, the weapon's damage against your level's);
     *  everything you take by `taken`. */
    out: (1 + f(s, 'might')) * (1 + f(s, 'damage') + lv(s, 'damage')) * levelPower(s.level, s.cls ?? 'knight') * weaponFactor(kit?.rating ?? OWN_RATING, s.level)
      * ((s.player?.rage ?? 0) >= (RAGE.max + f(s, 'rageMax')) / 2 ? 1 + f(s, 'rageDamage') : 1) * STYLE_RISK[style].dealt
      * ((s.player?.enraged ?? 0) > 0 ? 1 + f(s, 'enrage') : 1),
    taken: (1 - Math.min(0.5, f(s, 'wards'))) * (s.player && s.player.hp < s.player.maxHp * LOW ? 1 - f(s, 'lowTaken') : 1) * STYLE_RISK[style].taken * (close === 'knight' && s.player ? 1 - IDENTITY.close.grit - (IDENTITY.close.hurt - IDENTITY.close.grit) * (1 - clamp01(1, s.player.hp / s.player.maxHp)) : close === 'paladin' ? 1 - IDENTITY.close.faith : close === 'dreadknight' ? 1 - IDENTITY.close.pall : 1),
    speed,
    /** Auto attack: seconds between main-hand (and off-hand) swings, their damage, reach, and the weapon's extras. */
    swingTime: ARPG.swing * auto.speed * wt.speed / speed, swingDamage: auto.damage * wt.speed,
    offTime: auto.off ? ARPG.swing * auto.speed * WEAPON_TYPES[kit?.off ?? 'sword'].speed / speed : 0, offDamage: (auto.off ?? 0) * WEAPON_TYPES[kit?.off ?? 'sword'].speed,
    reach: SWING.reach + wt.reach + ARPG.reach, splash: Math.max(ARPG.splash, SWING.splash[style] + wt.splash) + f(s, 'catch'), swingCrit: wt.crit, swingStagger: wt.stagger,
    again: { main: wt.again ?? 0, off: WEAPON_TYPES[kit?.off ?? 'sword'].again ?? 0 },
    /** An ability's damage unit: a normal swing, by style (two-handed abilities hit harder, dual wield's less). */
    unit: NORMAL_SWING * ABILITY_SCALE[style],
    /** A move's cooldown, s (0: none), and how many times it can be used before that matters (Skill.charges). */
    cooldown: (id: AbilityId): number => {
      const own = ownMove(s.cls ?? 'knight', id), base = TWIN[id] ?? id, k = skillOf(base), t = 1 - skillMod(s, own).cooldown, r = isRanged(s.cls);
      const quick = (s.level === 1 ? CHARGE.first : 1) * (1 - Math.min(0.6, f(s, r ? 'concCd' : 'chargeCd')));
      return t * (k ? (k.cooldown ?? 0) * (k.rage < 0 ? quick : 1) : base === 'charge' ? CHARGE.cooldown * quick : base === 'concussive' ? ABILITIES.concussive.cooldown * quick : base === 'thunderclap' ? ABILITIES.thunderclap.cooldown : base === 'trap' ? ABILITIES.trap.cooldown : 0);
    },
    charges: (id: AbilityId): number => (skillOf(TWIN[id] ?? id)?.charges ?? 1) + skillMod(s, ownMove(s.cls ?? 'knight', id)).charges,
    /** What your talents do to a move (Talent.mod), added up. */
    skill: (id: AbilityId) => skillMod(s, ownMove(s.cls ?? 'knight', id)),
    regenRes: 1 + f(s, 'regenRes'),
    cost: (id: AbilityId) => ABILITIES[id].rage <= 0 ? 0 : s.player?.free && freed(id) ? 0 : Math.max(0, ABILITIES[id].rage - f(s, 'rageCost') - skillMod(s, ownMove(s.cls ?? 'knight', id)).cost),
    /** The share of an ability's damage its rank lets through (`id`: the Warrior's or Hunter's move it runs as). As WoW's,
     *  the rank carries the growth, not your level (Steve 2026-12-18: a rank you haven't trained should clearly fall
     *  behind): each rank hits as everything does halfway to the next (RANK.every ÷ 2 levels on), whatever your level,
     *  so a new rank is a step up (about a third) and one left untrained falls further behind every level. */
    rank: (id: AbilityId) => {
      const own = ownMove(s.cls ?? 'knight', id), more = 1 + skillMod(s, own).damage, levels = rankLevels(own);
      if (!s.ranks || levels.length < 2) return more; // (none given: every rank, as before ranks)
      const most = s.trained ? Math.pow(RUN.hp, (pace(Math.min(MAX_LEVEL, s.level + RANK.every / 2)) - 1) / 6) : Infinity; // (a move whose level has moved up since it was trained: no harder than your own level allows)
      return more * Math.min(rankPower(own, s.ranks[own] ?? 1), most) / Math.pow(RUN.hp, (pace(s.level) - 1) / 6);
    },
    /** The rank held of a move (`id`: the Warrior's or Hunter's it runs as); 1 when no ranks are given. */
    rankN: (id: AbilityId) => rankHeld(s, id),
    /** What the ranks add besides damage (RANK.extra): Charge's stun and the rage it gives, Thunder Clap's slow,
     *  Concussive Shot's slow and the Focus it gives. */
    chargeStun: CHARGE.stun + RANK.extra.stun * (rankHeld(s, 'charge') - 1) + skillMod(s, ownMove(s.cls ?? 'knight', 'charge')).stun,
    chargeGain: (-ABILITIES.charge.rage + RANK.extra.gain * (rankHeld(s, 'charge') - 1)) * (1 + skillMod(s, ownMove(s.cls ?? 'knight', 'charge')).gain),
    clapSlow: ABILITIES.thunderclap.slow + RANK.extra.slow * (rankHeld(s, 'thunderclap') - 1),
    concDaze: ABILITIES.concussive.daze + RANK.extra.daze * (rankHeld(s, 'concussive') - 1),
    concGain: (-ABILITIES.concussive.rage + RANK.extra.gain * (rankHeld(s, 'concussive') - 1)) * (1 + skillMod(s, ownMove(s.cls ?? 'knight', 'concussive')).gain),
    /** Whether a move is learned (the Mage's spells also answer for the Archer twins they work as: sim.ts runs them as those). */
    knows: (id: AbilityId) => ([...CLASS_ABILITIES[s.cls ?? 'knight'], ...PASSIVES[s.cls ?? 'knight']] as AbilityId[]).some(x => (x === id || TWIN[x] === id) && (ABILITIES[x].level > 1 && s.trained && TRAINED(s.cls ?? 'knight').includes(x) ? s.trained.includes(x) : s.level >= ABILITIES[x].level)), // (an ability past level 1 once it's trained: MONEY.train; passives too: TRAINED) // (at the class's own move's level: the Rogue's Eviscerate early, Garrote late)
    /** The Archer's Auto Shot (the Mage's Shoot): seconds between shots, each arrow's damage (before `out`; × the ranged
     *  weapon's rating against the melee weapon's, as `out` carries the melee one's), and range. */
    archer: isRanged(s.cls),
    shotTime: ARPG.swing * RANGED.speed * WEAPON_TYPES[s.kit?.ranged?.weapon ?? 'bow'].speed / speed, // (ARPG.swing: as quick as the swings, Steve 2026-12-20: classes balanced)
    shotDamage: RANGED.damage * WEAPON_TYPES[s.kit?.ranged?.weapon ?? 'bow'].speed * weaponFactor(s.kit?.ranged?.rating ?? OWN_RATING, s.level) / weaponFactor(kit?.rating ?? OWN_RATING, s.level),
    shotCrit: WEAPON_TYPES[s.kit?.ranged?.weapon ?? 'bow'].crit,
    /** An Archer's shot ability's damage unit: a normal swing, by her ranged weapon (against the melee one in `out`). */
    shotUnit: NORMAL_SWING * weaponFactor(s.kit?.ranged?.rating ?? OWN_RATING, s.level) / weaponFactor(kit?.rating ?? OWN_RATING, s.level),
    mountAfter: MOUNT.after, // seconds of running before you mount
    mountSpeed: 1 + mountPace(s.mount), // × move speed on your mount
    move: 1 + f(s, 'move'),
    concCd: ABILITIES.concussive.cooldown * (s.level === 1 ? CHARGE.first : 1) * (1 - Math.min(0.6, f(s, 'concCd'))), concDamage: ABILITIES.concussive.damage * (1 + f(s, 'concDamage')),
    multiTargets: ABILITIES.multishot.targets + f(s, 'multishot'),
    rapidfire: ABILITIES.rapidfire.damage * (1 + f(s, 'rapidfire')), barrage: f(s, 'barrage') > 0,
    trapStun: f(s, 'trapStun'), trapHeal: f(s, 'trapHeal'),
    maxHp,
    crit: Math.min(1, f(s, 'crit') + lv(s, 'crit')), critMult: 2 + f(s, 'critDamage') + Math.max(0, f(s, 'crit') + lv(s, 'crit') - 1), // (chance past certain goes to a crit's damage: the late sets')
    leech: f(s, 'leech'),
    cleaveTargets: ABILITIES.cleave.targets + f(s, 'cleave') + (s.cls === 'druid' && style === 'shield' ? IDENTITY.bear : 0),
    bleeds: (s.cls === 'druid' && style === 'two' ? 1 + IDENTITY.cat : 1) * (1 + f(s, 'dots')),
    critRage: f(s, 'critRage'), killRage: f(s, 'killRage'), killCd: f(s, 'killCd'), dotLeech: f(s, 'dotLeech'), pet: 1 + f(s, 'pet'), petHp: 1 + f(s, 'petHp'), guard: 1 + f(s, 'guard'),
    slowDamage: f(s, 'slowDamage'), stunDamage: f(s, 'stunDamage'), lowDamage: f(s, 'lowDamage'), shieldDamage: f(s, 'shieldDamage'), // (her bleeds, as a cat)
    riding: s.level >= MOUNT_LEVEL && s.rides !== false, // (bought from the trainer: MONEY.riding)
    chargeCd: CHARGE.cooldown * (s.level === 1 ? CHARGE.first : 1) * (1 - Math.min(0.6, f(s, 'chargeCd'))), chargeDamage: CHARGE.damage * (1 + f(s, 'chargeDamage')),
    shock: f(s, 'shock') ? { radius: 3.5, stun: f(s, 'shock') } : null,
    /** Your hit table against an enemy's blow: dodge (Agility), parry (style and Strength), block (a shield). */
    dodge: clamp01(DEFENCE.max, DEFENCE.dodge + f(s, 'dodge') + lv(s, 'dodge')) + (close === 'rogue' ? IDENTITY.close.evade : 0),
    parry: isRanged(s.cls) ? 0 : clamp01(DEFENCE.max, DEFENCE.parry[style] + f(s, 'parry') + lv(s, 'parry')), // (the Archer: no blade to parry with)
    blockChance: style === 'shield' ? clamp01(DEFENCE.blockMax, (kit?.block ?? DEFENCE.block) + f(s, 'block')) : 0,
    blockReduce: DEFENCE.blockReduce,
    overpower: ABILITIES.overpower.damage * (1 + f(s, 'overpower')),
    autos: 1 + f(s, 'autos'), flurry: f(s, 'flurry'), enrage: f(s, 'enrage'), wound: f(s, 'wound'), clear: f(s, 'clear'), extra: f(s, 'extra'), stunChance: f(s, 'stunChance'),
    cheat: f(s, 'cheat'), healing: 1 + f(s, 'healing'), drink: f(s, 'drink'), killHeal: f(s, 'killHeal'), counter: f(s, 'counter'), avoidRage: f(s, 'avoidRage'), spikes: f(s, 'spikes'),
    slowCrit: f(s, 'slowCrit'), stunCrit: f(s, 'stunCrit'), dotCrit: f(s, 'dotCrit'), perDot: f(s, 'perDot'), petHaste: 1 + f(s, 'petHaste'), petCrit: f(s, 'petCrit'), petHeal: f(s, 'petHeal'),
    /** Gear's armour (against an attacker's level). */
    armour: f(s, 'armour') * (1 + f(s, 'plating')),
    burn: f(s, 'burn'), drain: f(s, 'drain'), rally: f(s, 'rally'),
    sweep: f(s, 'sweep') > 0,
    thorns: f(s, 'thorns'),
    rageGain: 1 + f(s, 'rageGain'),
    rageMax: RAGE.max + f(s, 'rageMax'), // how much rage you can hold
    rageHeal: f(s, 'rageHeal'), rampage: f(s, 'rampage') > 0,
    regenAfter: Math.max(1.5, PLAYER.regenAfter - 2.4 * (f(s, 'regen') + lv(s, 'regen'))), regen: Math.max(PLAYER.regen, maxHp * PLAYER.regenShare) * (1 + f(s, 'regen') + lv(s, 'regen')),
  };
};

/** A weapon's damage against what your level expects: a weapon of your level ×1, older ones less, newer more (by the
 *  square root, between ×0.6 and ×1.3). */
export const weaponFactor = (rating: number, level: number) => Math.max(0.6, Math.min(1.3, Math.sqrt(rating / ratingFor(level))));
/** What's left of a hit from a mob of `mobLevel` after armour. */
export const defence = (s: State, mobLevel: number) => {
  const m = mods(s);
  return 1 - m.armour / (m.armour + DEFENCE.armourK * levelScale(mobLevel));
};

/** An ability rank's own figure, as WoW's tooltips give it (Steve 2026-12-18: "just show what WoW shows"): fixed by the
 *  rank alone, not your gear, talents or level ("Heroic Strike: +44 damage"), what the move itself adds before a mob
 *  of your level and crits (Heroic Strike's, Cleave's and Arcane Shot's: their bonus on top of the swing or shot).
 *  `rank`: the one held if not given. `each`: every enemy it reaches takes this; `over`: a bleed or poison, this much
 *  in all over that many seconds. Null for what deals no damage (the traps). */
export const abilityFigure = (s: State, id: AbilityId, rank?: number): { amount: number; each?: true; over?: number } | null => {
  const base: AbilityId = TWIN[id] ?? id, own = ownMove(s.cls ?? 'knight', base);
  // As a level-1 character with nothing on: the rank's own share (mods().rank) is then all that's left.
  const bare: State = { ...s, level: 1, trained: undefined, talents: {}, fx: {}, kit: { cls: s.cls, armour: {}, styles: {} }, style: 'shield', ranks: { ...s.ranks, [own]: rank ?? rankHeld(s, base) } };
  const m = mods(bare), r = m.rank(base), A = ABILITIES;
  const hit = (x: number) => Math.max(1, Math.round(x * m.out));
  const dot = (per: number, d: { ticks: number; every: number }) => ({ amount: hit(per) * d.ticks, over: d.ticks * d.every });
  const c = CHANNELS[own]; // (channelled: all its ticks together)
  if (c) { const k = skillOf(base), n = c.ticks * c.each; return { amount: hit((k ? m.shotUnit * k.damage! : base === 'multishot' ? m.shotDamage * A.multishot.share : m.shotUnit * (base === 'rapidfire' ? m.rapidfire : A.killshot.damage)) * r * n), over: Math.round(c.ticks * c.every * 10) / 10 }; }
  switch (base) {
    case 'charge': return { amount: hit(m.chargeDamage * r), each: true };
    case 'heroic': return { amount: hit(m.unit * A.heroic.bonus * r) };
    case 'cleave': return { amount: hit(m.unit * A.cleave.bonus * r), each: true };
    case 'rend': return dot(m.unit * A.rend.damage * r, A.rend);
    case 'overpower': return { amount: hit(m.unit * m.overpower * r) };
    case 'thunderclap': return { amount: hit(m.unit * A.thunderclap.damage * r), each: true };
    case 'execute': return { amount: hit(m.unit * A.execute.damage * r) };
    case 'arcane': return { amount: hit(m.shotUnit * A.arcane.bonus * r) };
    case 'multishot': return { amount: hit(m.shotDamage * A.multishot.share * r), each: true };
    case 'sting': return dot(m.shotUnit * A.sting.damage * r, A.sting);
    case 'concussive': return { amount: hit(m.shotUnit * m.concDamage * r) };
    case 'rapidfire': return { amount: hit(m.shotUnit * m.rapidfire * r) };
    case 'killshot': return { amount: hit(m.shotUnit * A.killshot.damage * r) };
    default: {
      const k = skillOf(base);
      if (!k || !strikes(k)) return null;
      const u = m.archer ? m.shotUnit : m.unit, g = k.ground;
      if (k.damage) return { amount: hit(u * k.damage * r), ...(k.radius ? { each: true as const } : {}) };
      if (k.dot) return dot(u * k.dot.damage * r, k.dot);
      return { amount: hit(u * g!.damage! * r) * g!.ticks, over: Math.round(g!.ticks * g!.every * 10) / 10 };
    }
  }
};

/** The rank of a move held (`id`: the Warrior's or Hunter's it runs as, or the class's own): 1 with no ranks given. */
export const rankHeld = (s: State, id: AbilityId) => {
  if (!s.ranks) return 1;
  const own = ownMove(s.cls ?? 'knight', id), n = rankLevels(own).length;
  return Math.min(n, Math.max(1, s.ranks[own] ?? 1));
};
/** The state as it would be with rank `rank` of `id` (the class's own move), for showing what a rank would do. */
export const withRank = (s: State, id: AbilityId, rank?: number): State => rank === undefined || !s.ranks ? s : { ...s, ranks: { ...s.ranks, [ownMove(s.cls ?? 'knight', TWIN[id] ?? id)]: rank } };
