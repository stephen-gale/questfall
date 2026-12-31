import { druidForm, formTall, rivalForm } from './druidForms';
import { baked } from './bake';
import { dress } from './gearLook';
import { CAPES, keepCape } from './capes';
import { blowCloak, ownCape } from './cloak';
import { graze, grazes, grazing, ungraze, type Grazing } from './grazing';
import { busy, clipFor, gasOf, pose, unpose, WAYS, waysOf, type Round, type Ways as Habits } from './habits';
import { stirTime } from './stirring';
import { flatten, tread, updateTread } from './tread';
import { isRanged, isCaster, type ClassId, type GearSlot, type Item, type Style } from '../engine/loot';
// Draws the game: interpolates positions between ticks, picks each model's animation from its state (attacks are
// scrubbed frame-exactly to the combat timings), shows wind-up telegraphs, and turns events into hits you can feel.
import { DG_MODEL } from '../engine/dungeonModels';
import { dressOf } from '../engine/dungeons';
import * as THREE from 'three';
import { ABILITY_ICON } from './layout';
import { GAME_ICONS } from './gameIcons';
import { CastHand, Grip, HELD } from './ik';
import { Lean, Twist, give, giveWay, tip, type Give } from './poise';
import { Sheath } from './sheath';
import { Portal } from './portal';
import { decksNear, heightAt, inTar, onDeck, prepareTerrain, setTerrain, sunk, wetAt, withTerrain } from './terrain';
import { padsHere, askedBy, flightBearing, flightSeed, hearthSpot, homeOf, inbound, questDef, zoneRect } from '../engine/sim';
import { ABILITIES, shownHit, ARPG, CHANNELS, FLIGHT, TWIN, ownMove, type AbilityId, type Weapon } from '../engine/tuning';
import { CLASS_UI } from './classes';
import type { ZoneKind } from '../engine/world';
import { LOCAL_NAMES } from './localNames';
import { ZONE_RARES, rareNamed } from '../engine/rares';
import { PET_HEIGHT, lookSlain, petLook, type PetLook } from '../engine/petLooks';
import { ZONE_VILLAINS, villainNamed } from '../engine/villains';
import { GUARDIANS, GUARDIAN_IDS, guardianOf, movesFor, type GuardianId, type GuardianMove, type MoveLook } from '../engine/guardians';
import { GARRISON_TYPES, isGarrison, type GarrisonType } from '../engine/garrison';
import { foesOf, isRival, RIVALS, RIVAL_RACES, RIVAL_TYPES, type Rival, type RivalType } from '../engine/rivals';
import { VILLAIN_PEOPLE } from './villainPeople';
import { campLook, looksHere } from './drawnAs';
import { BOSS_PEOPLE, FOE_PEOPLE } from './foePeople';
import { groom, type Look } from './groom';
import { dressPerson, personModel, waysOfPerson } from './costume';
import { rivalGear } from './rivalGear';
import { DREAM, FOES, GUNSHIP, foeOf, SHIPS } from '../engine/encounters';
import { TAP, DIABLO, blowGround, LEADER, flightOf, type Flight, AWAKEN, ENEMIES, RARE, WANTED, isBoss, PET_FAMILIES, THUNDERCLAP, type EnemyType, type PetFamily, SWING, STRIKE, SWING_CLIPS, PUNCHES, ABILITY_CLIPS, UAL_ATTACKS, type Clip } from '../engine/tuning';
import { lookOf } from '../engine/maps';
import { CELL, campFire, cellProps, tarOf, sceneKind, zone, zoneKind, zoneSeed, type Cave, type DungeonKind, type Zone } from '../engine/world';
import { healersIn } from '../engine/packs';
import { SETTLEMENT } from '../engine/town';
import type { Beast } from '../engine/peoples';
import { QUESTS, con, killQuest, type Con, type QuestDef } from '../engine/talents';
import type { Rarity } from '../engine/loot';
import type { Enemy, GameEvent, Shot, State, Vec } from '../engine/types';
import { buzz, missileOf, sfx } from './audio';
import { scapeOf, stepOf, type Ground } from './soundscape';
import { MOVE_SOUNDS, SKILL_SOUNDS } from './skillSounds';
import { Fx } from './fx';
import { Meteors } from './meteors';
import { SkillFx } from './skillFx';
import { SkillLooks, thrownLook, type Thrown, type Spot } from './skillLooks';
import { bubbleMat, LIFTED, tint } from './glow';
import { SpiritHealers } from './spiritHealer';
import { HAZE, flashLight, updateLight, type Lamp } from './light';
import { DARK, darkOf } from './halls';
import { seaMat, wetSheet } from './water';
import { shadeStrength } from './shade';
import { fireMeshes, type Fire, type GroundGlow } from './fires';
import { GLEAM } from './paint';
import { skillOf, type SkillId } from '../engine/skills';
import { clone as cloneSkinned } from 'three/addons/utils/SkeletonUtils.js';
import { Companion } from './companion';
import { blaze, burning, makeMount, mountReady, requestMount, riddenOf, sit, strideMount, type Blaze, type Steed } from './mounts';
import type { CompanionId } from '../engine/companions';
import { PLACE_SIZES } from './placeSizes';
import { heightOf, madeFrom, shapeUnder, rareModel, KODO_COATS, attach, figureOf, flash, loop, freeFigure, makeFigure, makeProp, once, ready, request, requestAhead, requestMob, letGo, runAndScrub, scrub, type Figure, type ModelKey } from './models';
import { SwordTrail } from './trail';
import { Folk, type Contact, type GiverMark } from './folk';
import { peopleModels, ZonePeople } from './zonePeople';
import { ownGlow, QuestThings } from './questThings';
import { Chests } from './chests';
import { GatherNodes } from './gatherNodes';
import { tierHere } from '../engine/professions';
import { REPS } from '../engine/reputation';
import { Usable, type UsablePiece } from './usable';
import { BEHIND, type Seen } from './behind';
import { Eye, holds } from './cull';
import { rest } from './bodies';
import { SIGHT, WorldView, letGoProps, propGroup, readyProp } from './world';
import { Sky } from './sky';
import { FAR_LOOK } from './farLooks';
import { actOf, beastActOf, RECOIL, STORM, stormOf, type Act } from './skillMoves';
import { blowOf, dipAt, gaitOf, goAt, moveOf, onBeat, turnsOf, type Gait } from './moves';
import { Warmer } from './warm';
import { LavaLife } from './lava';
import { Critters, critterShapes, strikeCritters } from './critters';
import { Wildlife } from './wildlife';
import { Weather } from './weather';
import { BOOT, HOOF, PAW, Prints } from './prints';
import { smokeAt } from './vapours';
import { Ambient, BLOB, BLOB_MAT, GFX, OUT, RES_RATIO, SHADOW_MAP, TABLET, U, applyLook, aimAt, applyTone, blobMesh, flatDisc, ON_GROUND, gradeColour, markMob, outlineFor, quickShaders } from './gfx';

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const lerpAngle = (a: number, b: number, t: number) => a + Math.atan2(Math.sin(b - a), Math.cos(b - a)) * t;

/** Map a combat timeline onto a clip: wind-up plays [from → impact], the rest plays [impact → to]. */
function clipTime(t: number, windup: number, rest: number, from: number, impact: number, to: number) {
  if (t < windup) return lerp(from, impact, t / windup);
  return lerp(impact, to, Math.min(1, (t - windup) / rest));
}

/** Diablo mode's crowds: how many in sight before those standing or walking are drawn afresh every second frame (`from`), or every third (`many`), and how
 *  many are looked for behind the scenery (`seek`). */
const CROWD = { from: 18, many: 40, seek: 8 };
/** The clips in which a two-handed weapon is held in both hands (in the rest the left is busy: a punch, a throw, a shout). */
const BOTH = /^(2H_Melee|Hit_|UAL_Hit|Dodge|Block)/;
/** The clips you turn a blow aside with: which, from when (s), and how fast. */
const GUARD = { block: ['Block_Hit', 0.02, 1.6], dodge: ['Dodge_Backward', 0.05, 0.75], parry: { shield: ['1H_Melee_Attack_Slice_Diagonal', 0.24, 1], two: ['2H_Melee_Attack_Slice', 0.22, 1], dual: ['Dualwield_Melee_Attack_Slice', 0.36, 1] } } satisfies Record<string, unknown> as { block: Guarded; dodge: Guarded; parry: Record<Style, Guarded> };
type Guarded = [clip: string, from: number, rate: number];
/** Turning on the spot, a mob steps round: how fast it must turn (rad a second), how long it goes on stepping after (s), and its walk's pace for each rad a second. */
const PIVOT = { over: 0.8, on: 0.22, pace: 0.3, least: 0.6, most: 1.5 } as const;
/** A blow's jolt: how far it leans (rad) and is shoved (m) by one of full weight, how fast that fades and rocks (a second), a heavy
 *  blow's weight and the most any has. It's all the knock a living mob shows: none is moved from where it stands (Steve, 2026-12-28). */
const JOLT = { lean: 0.24, shove: 0.13, fade: 11, rock: 15, heavy: 1.5, most: 1.8 } as const;
/** What each ground gives off under your feet (0: the ground's own dust); the rest, nothing. */
const HEELS: Partial<Record<Ground, number>> = { snow: 0xffffff, desert: 0, cove: 0, canyons: 0, barrens: 0, peaks: 0, crater: 0, plague: 0 };

interface EnemyView {
  k: number; // how big it is for what lands on it (1: a man): skillLooks.ts
  fig: Figure; type: EnemyType; shadow: THREE.Mesh; blaze?: Blaze; // blaze: the flames at its hooves (mounts.ts)
  zone: THREE.Group; zoneFill: THREE.Mesh; holds?: true; // (holds: its bones can be left as they are for a frame, cull.ts)
  nova?: { ring: THREE.Group; fill: THREE.Mesh; move: number; lane: boolean }; // a guardian's area move: the ground it will take, filling as it winds up
  /** Whether it can be tapped (up, and not hidden), and how far its body reaches either side, m. */
  tappable?: boolean; wide: number;
  stars: THREE.Group; bar: THREE.Group; barFill: THREE.Mesh; lvl: THREE.Mesh; lvlKey: string; quest: THREE.Mesh; debuffs: THREE.Mesh[]; order: Debuff[]; stk?: number; had?: Map<Debuff, number>; // had: how much of each was left last frame, to see one go on
  // debuffs: the icons over the bar, `order` in the order they went on (at most DEBUFFS_SHOWN) // quest: the sword by its level (one of the quest's mobs)
  /** Animation time saved up while it's far off (its animation is stepped less often there). */
  animDt: number;
  /** Whether it's fighting you, and whether it's fallen (behind.ts). */
  fights?: boolean; dead?: boolean;
  flashT: number; last: string; lastPos: THREE.Vector2; deadT: number; spawnT: number; lain: boolean; fled?: boolean; // lain: was lying on the crypt floor (so it gets up rather than climbing out)
  /** Its own idle and death (its type's, or the Universal Animation Library's: scripts/ual.mjs), and how many blows it
   *  has struck and taken (its attacks and hit reactions take turns), and the attack it's striking with now. */
  seen?: number; // (a rival Rogue's: how solid he's drawn)
  idle: string; death: string; blows: number; hits: number; atk: Clip | null;
  /** How it covers the ground (moves.ts), how fast it's been going (m/s, smoothed), how far its body's lifted (m), and how
   *  long since it roared (its rage up). */
  gait: Gait | null; pace: number; lift: number; footing: number; roarT: number;
  /** Gold glints twinkling over its body while there are quest items in it to loot (made the first time). */
  sparkle?: THREE.Group;
  /** Which of its camp's it is, so its body goes as it comes back. */
  slot: string | null;
  /** Thrown, and not down yet. */
  aloft?: boolean;
  /** A blow it's giving way to; which way it faced last, how fast it was turning (rad a second), and how much longer it steps round (s). */
  gave?: Give; faced?: number; turning?: number; turned?: number;
  /** How far down in the water it stands (m), and whether its shadow's hidden for that. */
  id: number; sunk: number; shadeless?: boolean;
  /** The jolt of the last blow it took: which way, how hard, how long ago (s). */
  jolt?: { x: number; z: number; k: number; t: number };
  /** Its head, down to the grass or up watching you (grazing.ts); null if its neck won't. */
  graze?: Grazing | null;
  /** What it does when it's left alone, now and then (habits.ts); null if it has no ways of its own. */
  ways?: Habits | null; still?: boolean;
  /** Where it was last frame, and how fast it's going (m/s). */
  trod?: { x: number; z: number; going: number };
}

/** A body left lying (bodies.ts). */
interface Body { fig: Figure; slot: string | null; sinking: boolean; blaze?: Blaze }

/** How long the throw at a spell's end takes (s); how far a guardian leans back into a great move and down with it, and how
 *  far a stunned one sways (rad); how long a roar lasts (s). */
/** How fast a hero's run is played at his own pace. (His feet would keep to the ground at about 0.65, but that looks heavy.) */
const HERO_RUN = 0.82;
const CAST_LAST = 0.32, GREAT = { back: 0.13, down: 0.12 }, DAZED = 0.07, ROAR = 1.3;
/** A guardian's great move, by what it is and how he fights: thrown down on the ground all round him, cast, or his own blow. */
function greatBlow(f: Figure, own: string, kind: GuardianMove['kind']): Clip | null {
  const spell = own === 'Spellcast_Shoot', clip = kind === 'heal' || (kind === 'nova' && spell) ? 'Spellcast_Raise' : kind === 'bolt' ? 'Spellcast_Shoot'
    : kind === 'nova' || kind === 'blow' ? own.startsWith('2H') ? '2H_Melee_Attack_Spin' : '1H_Melee_Attack_Jump_Chop' : null;
  return clip && moveOf(f, clip) ? onBeat({ clip, from: 0, impact: 0, to: 0 }) : null;
}
/** The clip a figure walks in: its kind's, its own, or the shared one. */
export const walkOf = (f: Figure, c: Ways) => c.walk ?? (f.actions.Walk ? 'Walk' : f.actions.Running_A || f.actions.Running_C ? 'Walking_A' : c.run);
/** A model's clip, or its type's own if the model hasn't that one. */
const has = (f: Figure, clip: string, or: string) => f.actions[clip] ? clip : or;
/** The hit reactions a figure takes turns through: its own, then the library's two. */
const HURTS = ['UAL_Hit_Chest', 'UAL_Hit_Head'];
const hurtClip = (f: Figure, own: string, n: number) => { const all = [own, ...HURTS.filter(h => f.actions[h])]; return all[n % all.length]; };

/** Loot's colours by rarity: the beam, the gem, the comet's head and its trail in the sky. */
type LootColours = { beam: number; gem: number; head: number; trail: number };
/** Adaptive resolution: pixel ratio bounds, how often to check (s), the frame rates (fps) below which it drops and
 *  above which it may rise, and how many good checks in a row before it rises. */
/** Where the guide arrow may sit: px in from the sides, below the top of the screen (the bars) and above its bottom
 *  (the buttons). */
/** The quest arrow head round him on the screen: from his middle (m up from his feet), how far out (px), how
 *  far it nudges on (px), and how close to the objective it shows (m: there, no need). */
const QUEST_ARROW = { mid: 0.9, out: 72, nudge: 5, near: 5 };
/** The dead left lying (Steve, 2026-12-23, as WoW): at most `most` (the oldest sinks away as another falls), none further
 *  than `far` m off; `sink` is how fast one goes (m/s) and `gone` how deep. A body stays till its mob is back, too. */
const BODIES = { most: TABLET ? 12 : 20, far: 60, sink: 0.8, gone: 1.4 };
/** How a thrown body flies (engine THROW): leaning back at the top of its arc (rad), and the small bounce as it lands
 *  (share of the arc's height, s). */
const FLUNG = { lean: 0.7, bounce: 0.14, bounceT: 0.2 };
/** The size of a mob's level by its health bar (m). */
const LEVEL_TAG = 0.75;
/** The four debuffs' places over a bar, by the base classes' moves (Rend, Sunder Armor, Serpent Sting, Hunter's Mark):
 *  each class shows its own twin's icon there (the Mage's Ignite for Serpent Sting, the Rogue's Garrote for Rend…). */
type Debuff = 'rend' | 'sunder' | 'sting' | 'mark' | SkillId; // (and a later skill's burn or bleed, by its own name)
/** Most debuffs' icons over one bar. */
const DEBUFFS_SHOWN = 6;
/** How far over the warrior's feet his health and rage bars sit (m). */
const VITALS_HEIGHT = 2.25;
const GUIDE = { side: 26, top: 110, bottom: 300 };
/** Auto resolution. A pixel budget, not a fixed ratio, so a tablet (three or four times a phone's screen) draws no
 *  more pixels than a phone does: `max` and `min` are the ratios on Steve's 393 × 744 phone, scaled down on bigger
 *  screens by the square root of how much bigger they are (and never below `floor`). */
const RES = { max: 1.25, min: 1, floor: 0.5, every: 1, slow: 50, fast: 58, calm: 4, phone: 393 * 744 };
/** The largest and smallest pixel ratio Auto uses on a `w` × `h` (CSS px) screen. */
export function resRange(w: number, h: number, dpr = devicePixelRatio): [number, number] {
  const k = Math.min(1, Math.sqrt(RES.phone / Math.max(1, w * h)));
  const hi = Math.min(dpr, Math.max(RES.floor, RES.max * k)), lo = Math.min(hi, Math.max(RES.floor, RES.min * k));
  return [hi, lo];
}
export const LOOT_COLOURS: Record<Rarity, LootColours> = {
  poor: { beam: 0x9d9d9d, gem: 0xc8c8c8, head: 0xe0e0e0, trail: 0xb0b0b0 },
  green: { beam: 0x30ff50, gem: 0x8aff9a, head: 0xb0ffb8, trail: 0x40ff60 },
  blue: { beam: 0x2a7cff, gem: 0x9ac8ff, head: 0xb8d8ff, trail: 0x3a8cff },
  epic: { beam: 0xb040ff, gem: 0xe0a8ff, head: 0xf0d0ff, trail: 0xb850ff }, // (an epic: a purple beam, as Diablo's legendaries)
};

/** The outlaws who now and then carry a lit torch in the off hand (Steve 2026-12-18). */
const DOWN = new THREE.Vector3(0, -1, 0), PALM = new THREE.Vector3();
const TORCHBEARERS = new Set<EnemyType>(['woodbandit', 'bandit', 'footpad']);

/** An enemy's figure, armed. The Chieftain is a brute twice as tall; his guards are brutes a little taller than usual,
 *  with their falchions. The Lich is a skeleton mage grown as tall; the other bosses their own (big) models, at that height
 *  too. The skeletons hold weapons built into their models. */
export function enemyFigure(type: EnemyType, coat = 0, rival?: Rival, level = 1, rare?: string, foe?: string): Figure {
  const [key, height] = enemyModel(type, coat, rare, foe);
  const fig = makeFigure(key, height), look = !rare && !foe ? campLook(coat) : undefined, one = foe && personOf(type, foe), person = one || (rare ? VILLAIN_PEOPLE[rare] : !foe && BOSS_PEOPLE[type]);
  if (look?.who) return dressPerson(fig, look.who, look.ghost);
  if (look) return fig;
  if (person) return dressPerson(fig, person, !!rare && !one && villainNamed(rare)?.ghost);
  if (isRival(type)) { keepCape(fig); const g = rivalGear(rival ?? { cls: RIVALS[type].cls, race: RIVALS[type].races[0], name: '', rank: 0, seed: 1 }, level); dress(fig, g.worn, g.style, RIVALS[type].cls); }
  return fig;
}
/** Which coat an enemy wears, where its kind comes in several (the kodo herds: KODO_COATS): by its camp and its place
 *  in it. A herd's kodos stand in camps side by side, numbered in turn, so stepping 5 of the 6 coats a camp gives each of
 *  them a different one. */
/** Its look here, if its kind has another in this place (drawnAs.ts): never one with a name and look of its own. */
const hereLook = (e: Enemy) => { const l = e.rare || e.named || e.foe || e.rival ? undefined : looksHere(coatZone, e.type); return l?.[(e.slot ?? e.id) % l.length]; };
export const coatOf = (e: Enemy) => hereLook(e) ?? (e.rival && shapeOf(e) === 'bear' ? FORM + e.rival.seed % 5 * 2 + (e.rival.race === 'tauren' ? 1 : 0) : e.rival ? RIVAL_RACES.indexOf(e.rival.race) : e.type === 'kodo' ? (e.camp * 5 + (e.slot ?? e.id)) % KODO_COATS.length : DRAGONSPAWN.has(e.type) ? COLOURS.indexOf(flight) : zoneCoat(e.type, e.id));
/** A rival Druid's bear: his people's, in a coat of his own; from here up, so it's never taken for a wild bear's. */
const FORM = 100;
const zoneCoat = (t: EnemyType, id: number) => { const c = ZONE_COATS[t]?.in[coatZone] ?? 0; return Array.isArray(c) ? c[id % c.length] : c; };
/** Whose voice it has: a rival's, his people's (voices.ts). */
export const voiceOf = (e: Enemy) => { const one = e.foe ? personOf(shapeOf(e), e.foe) : campLook(coatOf(e))?.who; return one ? `rival_${one.race}` : e.named && VILLAIN_PEOPLE[e.named] ? `rival_${VILLAIN_PEOPLE[e.named].race}` : e.rival ? `rival_${e.rival.race}` : shapeOf(e); };
/** Whether he's up and at it, and not himself for the while. */
const turned = (e: Enemy) => e.state !== 'idle' && e.state !== 'home' && e.state !== 'dead';
/** Whom one of a raid's fight's is drawn as, unless it's a beast's shape he's in. */
const personOf = (type: EnemyType, foe: string) => (FOES[foe]?.form === type ? undefined : FOE_PEOPLE[foe]);
/** How he moves and fights: a champion as his kind does, or by what's in his hands. */
const foeWays = (foe: string, type: EnemyType) => (FOES[foe].who ? type : waysOfPerson(FOE_PEOPLE[foe], type));
/** The shape an enemy is drawn in: a rival Druid fights as a bear, a champion in her own form, and falls as himself. */
export const shapeOf = (e: Enemy): EnemyType => { const form = foeOf(e)?.form; return form && turned(e) ? form : e.foe && FOE_PEOPLE[e.foe] ? foeWays(e.foe, e.type) : !e.foe && e.type === 'rivaldruid' && turned(e) ? 'bear' : e.named && VILLAIN_PEOPLE[e.named] ? waysOfPerson(VILLAIN_PEOPLE[e.named], e.type) : lookShape(e) ?? e.type; };
const lookShape = (e: Enemy): EnemyType | undefined => { const l = campLook(coatOf(e)); return l && (l.who ? waysOfPerson(l.who, e.type) : l.shape ?? movesOf(l.model!)); };
/** Whose moves a model has: its own kind's, the kind's whose coat it is, or whoever's that is drawn with it elsewhere (`ZONE_COATS`); else none but its own. */
export const movesOf = (k: ModelKey): EnemyType | undefined => {
  const under = shapeUnder(k) as ModelKey;
  return k in CLIPS ? k as EnemyType : under in CLIPS ? under as EnemyType : (Object.keys(ZONE_COATS) as EnemyType[]).find(t => ZONE_COATS[t]!.coats.some(c => c === k || c === under));
};
/** The dragonspawn wear their zone's flight's colours (tuning.ts FLIGHTS): the zone being drawn's, set as it's drawn. */
const DRAGONSPAWN = new Set<EnemyType>(['dragonspawn', 'wyrmkin', 'scalebane']), COLOURS: Flight[] = ['green', 'red', 'blue', 'black'];
let flight: Flight = 'green';
/** The kinds that wear one coat a zone, as WoW's: the first is the model's own, worn wherever `in` names no other. */
const ZONE_COATS: Partial<Record<EnemyType, { coats: ModelKey[]; in: Record<string, number | number[]> }>> = { // (a list: several at once, by their number)
  // The spiders, each zone's in its own WoW colours (the first: the lime ones of Teldrassil and Stonetalon, the Night Web, the Sand Skitterers).
  spiderlurker: { coats: ['lurker_lime', 'lurker_grey', 'lurker_orange', 'lurker_red', 'rarebonespider', 'lurker_violet', 'caverncrawler'], in: { moonwood: 1, moonglade: 1, arathi: 1, redridge: 2, dustwallow: 2, lochmodan: 3, silverpine: 3, cove: 3, icecrown: 4, zulgurub: 4, naxxramas: [5, 1], bladesedge: 6 } }, // (Icecrown's Bone Spiders, the Venombrood)
  spider: { coats: ['spider', 'spider_pale', 'spider_amber', 'spider_green', 'spider_glass', 'spider_ember', 'spider_coldmist'], in: { karazhan: 6, hinterlands: 1, deadwind: 1, plague: 1, wetlands: 2, silithus: 2, dustwallow: 3, searinggorge: 4, lowerblackrock: 4, zuldrak: 5, ghostlands: 1 } },
  tarantula: { coats: ['tarantula', 'tarantula_orange', 'tarantula_lava'], in: { plains: 1, searinggorge: 2 } },
  kobold: { coats: ['kobold', 'kobold_snow'], in: { borean: 1, howlingfjord: 1, dragonblight: 1, grizzly: 1, zuldrak: 1, sholazar: 1, stormpeaks: 1, icecrown: 1, crystalsong: 1, wintergrasp: 1 } }, // (the snobolds)
  eagle: { coats: ['eagle_imperial', 'eagle_goretalon', 'eagle', 'eagle_oiled'], in: { sholazar: 1, stormpeaks: 2, borean: 3 } }, // (Imperial Eagles and Fjord Hawk Matriarchs, Goretalon Rocs, Stormcrest Eagles, Oil-covered Hawks)
    manawyrm: { coats: ['manawyrm_arcane', 'manawyrm_phase', 'manawyrm_serpent'], in: { netherstorm: 1, eversong: 2, ghostlands: 2 } }, // (Dragonblight's Arcane Wyrms, the Phase Hunters)
  windroc: { coats: ['windroc', 'windroc_kaliri'], in: { terokkar: 1 } }, // (the Kaliri)
  talbuk: { coats: ['talbuk', 'talbuk_tan'], in: { bladesedge: 1, netherstorm: 1 } },
  ravager: { coats: ['ravager', 'ravager_dark', 'ravager_specimen', 'ravager_bloodmyst'], in: { bladesedge: 1, azuremyst: 2, bloodmyst: 3 } },
  warpstalker: { coats: ['warpstalker', 'warpstalker_red'], in: { terokkar: 1 } }, // (the Forest Stalkers)
  bloodelf: { coats: ['bloodelf', 'bloodelf_green', 'bloodelf_crimson', 'bloodelf_bloodwarder', 'bloodelf_sunblade', 'bloodelf_shadowsword'], in: { sunwell: [4, 5], tempestkeep: [2, 3], shadowmoon: 1, bloodmyst: 2 } }, // (the Eclipsion)
  bloodelfcaster: { coats: ['bloodelfcaster', 'bloodelfcaster_green', 'bloodelfcaster_novice', 'bloodelfcaster_scryer', 'bloodelfcaster_battlemage', 'bloodelfcaster_archon', 'bloodelfcaster_sunblade', 'bloodelfcaster_shadowsword', 'surveyor'], in: { sunwell: [6, 7], blacktemple: [4, 5], tempestkeep: [2, 3], shadowmoon: 1, cove: 8 } }, // (the Eclipsion)
  netherdrake: { coats: ['netherdrake', 'netherdrake_black'], in: { shadowmoon: 1 } }, // (the Netherwing)
  // Eversong's, the Ghostlands', Azuremyst's and Bloodmyst's, each from its own zone's picture.
  lynx: { coats: ['lynx', 'lynx_springpaw', 'cragstalker'], in: { eversong: 1, thousandneedles: 2 } },
  murloc: { coats: ['murloc', 'murloc_grimscale', 'murloc_zombified', 'murloc_siltfin', 'murloc_blacksilt'], in: { eversong: 1, ghostlands: 2, azuremyst: 3, bloodmyst: 4 } },
  panther: { coats: ['panther', 'tiger_nightstalker'], in: { azuremyst: 1 } },
  stag: { coats: ['stag', 'stag_moongraze'], in: { azuremyst: 1 } },
  owlbeast: { coats: ['owlbeast', 'owlbeast_irradiated'], in: { bloodmyst: 1 } },
  moth: { coats: ['moth', 'moth_vale'], in: { azuremyst: 1 } },
  // The kinds nobody had checked for (scripts/wow-maps/passed.txt), each set beside its own zone's picture.
  hydra: { coats: ['hydra', 'wavethrasher'], in: { cove: 1, dustwallow: 1 } },
  footpad: { coats: ['footpad', 'dalaranworker'], in: { alterac: 1 } },
  durnholde: { coats: ['durnholde', 'deserter'], in: { dustwallow: 1 } },
  scarletpeasant: { coats: ['scarletpeasant', 'tirisfalfarmer', 'deckhand', 'enslavedservant'], in: { tirisfal: 1, dragonblight: 2, blacktemple: 3 } },
  lostone: { coats: ['lostone', 'tuuremhunter'], in: { terokkar: 1 } },
  rhinocalf: { coats: ['rhinocalf', 'clefthoofcalf'], in: { nagrand: 1 } },
  chimaera: { coats: ['chimaera', 'chimaera_bladewing'], in: { bladesedge: 1 } },
  woodbandit: { coats: ['woodbandit', 'wyrmculthewer'], in: { bladesedge: 1 } },
  golemling: { coats: ['golemling', 'golemling_fel'], in: { shadowmoon: 1 } },
  gnomebot: { coats: ['gnomebot', 'sentrybot'], in: { borean: 1 } },
  harvestgolem: { coats: ['harvestgolem', 'harvestcollector'], in: { borean: 1 } },
  spectralfootman: { coats: ['spectralfootman', 'scourgedfootman', 'forgottenpeasant_ghost', 'cursedmarine_ghost', 'cursedsailor', 'servitor_ghost', 'guardsman_ghost', 'servitress_ghost', 'tormentedofficer_ghost', 'torturedsentinel_ghost', 'torturedruid_ghost', 'corpseman_ghost', 'marauderman_ghost', 'corpsewoman_ghost', 'marauderwoman_ghost', 'cursedpaladin_ghost', 'cursedjusticar_ghost', 'condemnedmonk_ghost'], in: { hillsbrad: [15, 16, 17], borean: 1, dragonblight: 2, wetlands: [3, 4], shadowfang: [5, 6, 7, 8], silithus: [9, 10], epl: [11, 12, 13, 14] } },
  centaurghost: { coats: ['centaurmarauder_ghost', 'centaurraider_ghost'], in: { desolace: [0, 1] } },
  skelmage: { coats: ['skelmage', 'skelmage_cursed'], in: { epl: 1 } },
  vulture: { coats: ['vulture', 'fjordcrow'], in: { howlingfjord: 1 } },
  plaguebrewer: { coats: ['plaguebrewer', 'technician', 'apothecary'], in: { dragonblight: 1, icecrown: 2 } },
  mossflayer: { coats: ['mossflayer', 'servantdrakuru'], in: { zuldrak: 1 } },
  runeconstruct: { coats: ['runeconstruct', 'zimrhuk', 'gundrakgolem', 'runeconstruct_sholazar'], in: { zuldrak: 1, gundrak: 2, sholazar: 3 } },
  windserpent: { coats: ['windserpent', 'quetzscion'], in: { zuldrak: 1 } },
  satyrcaster: { coats: ['satyrcaster', 'unboundseer'], in: { crystalsong: 1 } },
  havenhorse: { coats: ['havenhorse', 'mustang'], in: { grizzly: 1 } },
  nightelf: { coats: ['nightelf', 'darnassianscout'], in: { eversong: 1 } },
  deathstalker: { coats: ['deathstalker', 'falconer'], in: { icecrown: 1 } },
  crusader: { coats: ['crusader', 'unyieldingfootman'], in: { hellfire: 1 } },
  orcspirit: { coats: ['nagrandspirit_ghost'], in: {} },
  pactwarlock: { coats: ['pactwarlock', 'felcorrupter'], in: { bladesedge: 1 } },
  phantommage: { coats: ['phantommage', 'kirinvar_ghost', 'writhingmage_ghost'], in: { netherstorm: 1, hillsbrad: 2 } },
  ghostlypriest: { coats: ['ghostlypriest', 'condemnedcleric_ghost', 'condemnedacolyte_ghost'], in: { hillsbrad: [1, 2] } },
  gnome: { coats: ['gnome', 'leprousservant'], in: { dragonblight: 1 } },
  felguard: { coats: ['felguard', 'shocktrooper'], in: { terokkar: 1 } },
  blackdrakonid: { coats: ['blackdrakonid', 'shadowsworn'], in: { shadowmoon: 1 } },
  minion: { coats: ['minion', 'reanimatedminer'], in: { icecrown: 1 } },
  voidwraith: { coats: ['voidwraith', 'collapsingvoid'], in: { hellfire: 1 } },
  airelemental: { coats: ['airelemental', 'airspirit'], in: { shadowmoon: 1 } },
  magnataur: { coats: ['magnataur', 'icehowl'], in: { howlingfjord: 1 } }, // (the Icehollow Behemoths)
  arachnobot: { coats: ['arachnobot', 'defendotank'], in: { borean: 1 } },
  compactbot: { coats: ['compactbot', 'collectatron'], in: { borean: 1 } },
  mechagnome: { coats: ['mechagnome', 'mechalaborer'], in: { borean: 1, stormpeaks: 1 } },
  mammothcalf: { coats: ['mammothcalf', 'emaciatedcalf'], in: { dragonblight: 1 } },
  helboar: { coats: ['helboar', 'helboar_blasted'], in: { blastedlands: 1 } },
  elekk: { coats: ['elekk', 'elekk_demolisher'], in: { shadowmoon: 1 } },
  stormrevenant: { coats: ['stormrevenant', 'stormrevenant_altar'], in: { zuldrak: 1 } },
  valkyr: { coats: ['valkyr', 'valkyr_nascent'], in: { stormpeaks: 1 } },
  bonewhelp: { coats: ['bonewhelp', 'bonewhelp_frostbrood'], in: { icecrown: 1 } },
  geist: { coats: ['geist', 'geist_creeper'], in: { icecrown: 1 } },
  voidwalker: { coats: ['voidwalker', 'voidwalker_enslaved'], in: { icecrown: 1 } },
  zombie: { coats: ['zombie', 'zombie_husk'], in: { terokkar: 1 } },
  tuskarr: { coats: ['tuskarr', 'tuskarr_indule'], in: { dragonblight: 1 } },
  frenzy: { coats: ['frenzy', 'frenzy_gold', 'frenzy_coral', 'frenzy_green'], in: { silverpine: 1, swamp: 3, zulgurub: 1, gundrak: 2 } }, // (Loch, Sharptooth, Mudfin and Canal; Lake and Hooktooth; Drakkari; Sawfin)
  eel: { coats: ['eel', 'eel_shimmer'], in: { terokkar: 1 } },
  beholder: { coats: ['beholder', 'beholder_blue'], in: { netherstorm: 1 } }, // (Death's Watch, the Eyes of Culuthas)
  convertedhero: { coats: ['convertedelf', 'convertedtroll_ghost'], in: { icecrown: [0, 1] } }, // (heroes of every people, turned: some raised, some ghosts)
  bear: { coats: ['bear', 'bear_grizzled', 'bear_icepaw'], in: { bloodmyst: 1, zuldrak: 2 } },
  turtle: { coats: ['turtle', 'turtle_snapper', 'turtle_sand'], in: { eversong: 1, ghostlands: 1, borean: 2 } },
  gnoll: { coats: ['gnoll', 'gnoll_blackpaw', 'slaveworker'], in: { ghostlands: 1, searinggorge: 2 } },
  satyr: { coats: ['satyr', 'satyr_nazzivus'], in: { bloodmyst: 1 } },
  foresttrollaxe: { coats: ['foresttrollaxe', 'foresttrollaxe_amani'], in: { eversong: 1, ghostlands: 1 } },
  foresttroll: { coats: ['foresttroll', 'foresttroll_shadowpine'], in: { eversong: 1, ghostlands: 1 } },
  foresttrollhexer: { coats: ['foresttrollhexer', 'foresttrollhexer_shadowpine'], in: { eversong: 1, ghostlands: 1 } },
  furbolg: { coats: ['furbolg', 'furbolg_bristlelimb'], in: { azuremyst: 1, bloodmyst: 1 } },
  furbolgshaman: { coats: ['furbolgshaman', 'furbolgshaman_bristlelimb'], in: { azuremyst: 1, bloodmyst: 1 } },
  strider: { coats: ['strider', 'strider_timber'], in: { azuremyst: 1 } },
  wretched: { coats: ['wretched', 'wretched_thirsting'], in: { eversong: 1 } },
  // Outland's dungeons': the Greater Bogstrocks; the Arcatraxx's Sentinels and the Sunblade's; the watchers; the frayers' three; the Nightmares.
  bogstrok: { coats: ['bogstrok', 'bogstrok_red'], in: { slavepens: [0, 0, 1] } },
  tempestgolem: { coats: ['tempestgolem', 'tempestgolem_orange', 'tempestgolem_green'], in: { arcatraz: 1, magisters: 2 } },
  deathwatcher: { coats: ['deathwatcher', 'deathwatcher_violet', 'deathwatcher_tan', 'deathwatcher_chaos'], in: { sunwell: 3, auchenai: 1, arcatraz: 2 } },
  frayer: { coats: ['frayer', 'frayer_white', 'frayer_gold', 'frayer_crystal'], in: { botanica: [0, 1, 2], nexus: 3 } },
  proteanhorror: { coats: ['proteanhorror', 'proteanhorror_black'], in: { arcatraz: [0, 0, 1] } },
  // Northrend's dungeons': the Nexus's crystal keepers, Ahn'kahet's cave beasts, Volkhan's slag, the blue flight's drakes and whelps.
  treant: { coats: ['treant', 'treant_crystal', 'treant_tender', 'treant_corrupted'], in: { nexus: 1, eversong: 2, bloodmyst: 3 } },
  fungalgiant: { coats: ['fungalgiant', 'fungalgiant_cave', 'fungalgiant_colossus'], in: { serpentshrine: 2, ahnkahet: 1 } },
  rockelemental: { coats: ['rockelemental', 'rockelemental_slag', 'elementalslave'], in: { hallsoflightning: 1, alterac: 2 } },
  drake: { coats: ['drake', 'drake_azure', 'skytalon'], in: { nexus: 1, oculus: 1, crystalsong: 1, dragonblight: 2 } },
  whelp: { coats: ['whelp', 'azurewhelp', 'whelp_twilight', 'whelp_veridian'], in: { obsidiansanctum: 2, oculus: 1, nexus: 1, bloodmyst: 3, swamp: 3 } },
  giant: { coats: ['giant', 'runegiant'], in: { howlingfjord: 1 } },
  frostgiant: { coats: ['frostgiant', 'runegiant'], in: { grizzly: 1 } }, // (the Stone and Runed Giants, with firs on their backs: one body in WoW)
  bogbeast: { coats: ['bogbeast', 'bogbeast_magicbound'], in: { borean: 1 } }, // (the Magic-bound Ancients)
  borer: { coats: ['borer', 'borer_red', 'borer_teal', 'borer_green'], in: { ragefire: 1, sunkentemple: 2, desolace: 3 } }, // (Earthborers, Murk Worms, Rock Borers)
  threshadon: { coats: ['threshadon', 'threshadon_murk', 'threshadon_green', 'threshadon_deep'], in: { dustwallow: 1, lochmodan: 2, blackfathom: 3 } }, // (the Murk Threshers, the Loch's)
  scarab: { coats: ['scarab', 'scarab_spire', 'scarab_pink'], in: { lowerblackrock: 1, ahnruins: [2, 2, 0] } }, // (the Spire Scarabs, the Shriekers)
  // The raids of the trolls and the qiraji: the Soulflayers, the Razzashi; the Ruins' hive, then the Temple's.
  sonofhakkar: { coats: ['sonofhakkar', 'soulflayer'], in: { zulgurub: [0, 0, 1] } },
  serpent: { coats: ['serpent', 'serpent_razzashi', 'serpent_sandfury'], in: { zulgurub: 1, zulfarak: 2 } },
  raptor: { coats: ['raptor', 'raptor_razzashi'], in: { zulgurub: 1 } },
  silithidreaver: { coats: ['silithidreaver', 'reaver_green', 'reaver_yellow'], in: { ahnruins: [1, 2] } },
  silithid: { coats: ['silithid', 'silithid_brown', 'silithid_teal', 'silithid_red'], in: { ahnruins: [2, 3], ahntemple: [1, 1, 2] } },
  silithidwasp: { coats: ['silithidwasp', 'wasp_white', 'wasp_violet', 'wasp_brown'], in: { ahnruins: [1, 1, 2], ahntemple: [3, 1] } },
  scorpid: { coats: ['scorpid', 'scorpid_grey'], in: { ahntemple: [1, 1, 0] } },
  grub: { coats: ['grub', 'grub_feeder', 'grub_green'], in: { ahnruins: 1, naxxramas: [0, 2] } },
  ooze: { coats: ['ooze', 'ooze_flesh', 'ooze_viscid', 'mamtothblood'], in: { ahnruins: 1, ahntemple: 2, zuldrak: 3 } },
  qirajiwarrior: { coats: ['qirajiwarrior', 'qiraji_gladiator'], in: { ahnruins: [0, 0, 1] } },
  swarmguard: { coats: ['swarmguard', 'swarmguard_needler'], in: { ahnruins: [1, 1, 0] } },
  mindslayer: { coats: ['mindslayer', 'mindslayer_brainwasher'], in: { ahntemple: [0, 0, 1] } },
  // Naxxramas: its spiders' and crypt fiends' bandings, the Stitched Giants, the Frenzied Bats, the Acolytes, the Bile Retchers.
  cryptfiend: { coats: ['cryptfiend', 'cryptfiend_teal', 'cryptfiend_red'], in: { naxxramas: [1, 2] } },
  fleshgiant: { coats: ['fleshgiant', 'fleshgiant_stitched'], in: { naxxramas: 1 } },
  gargoyle: { coats: ['gargoyle', 'gargoyle_stoneskin'], in: { naxxramas: 1 } },
  bat: { coats: ['bat', 'bat_frenzied', 'bat_shadow', 'bat_mist'], in: { naxxramas: 1, karazhan: 2, eversong: 3, ghostlands: 3 } },
  naxcult: { coats: ['naxcult', 'naxcult_acolyte'], in: { naxxramas: [0, 1] } },
  patchgolem: { coats: ['patchgolem', 'patchgolem_retcher'], in: { naxxramas: [0, 1] } },
  // Karazhan: the guests and those who wait on them, the ladies and the hostesses, the Opera's company, its hounds, the Greater Fleshbeasts.
  phantomguest: { coats: ['phantomguest', 'phantomguest_attendant', 'phantomguest_valet', 'spectralcoat_ghost', 'ghostlyblack_ghost', 'spectralgent_ghost', 'ghostlyindigo_ghost', 'spectralblouse_ghost', 'ghostlycharcoal_ghost', 'spectralblond_ghost', 'ghostlyorange_ghost', 'residentauburn_ghost', 'residentspiky_ghost', 'residentdark_ghost', 'residentlong_ghost'], in: { karazhan: [0, 1, 2], stratholmeliving: [3, 4, 5, 6, 7, 8, 9, 10], deadwind: [11, 12, 13, 14] } },
  spectralpatron: { coats: ['spectralpatron', 'spectralpatron_hostess'], in: { karazhan: [0, 1] } },
  operaplayer: { coats: ['strawman', 'tinhead', 'roarlion', 'dorothea'], in: { karazhan: [0, 1, 2, 3] } },
  phasehound: { coats: ['phasehound', 'dreadbeast'], in: { karazhan: [0, 1] } },
  fleshbeast: { coats: ['fleshbeast', 'fleshbeast_greater', 'fleshfiend'], in: { karazhan: [0, 0, 1], netherstorm: 2 } },
  // Serpentshrine Cavern, the Eye and Hyjal Summit.
  naga: { coats: ['naga', 'naga_shatterer', 'naga_serpentguard', 'naga_honor', 'naga_coilskar', 'naga_wrathscale', 'naga_bloodcursed', 'naga_strashaz'], in: { dustwallow: 7, blacktemple: 4, serpentshrine: [1, 2, 3], azuremyst: 5, bloodmyst: 6 } },
  nagacaster: { coats: ['nagacaster', 'nagacaster_priestess', 'nagacaster_screamer', 'nagacaster_witch', 'nagacaster_wrathscale', 'nagacaster_bloodcursed'], in: { serpentshrine: [1, 2, 3], azuremyst: 4, bloodmyst: 5 } },
  tideseer: { coats: ['tideseer', 'tideseer_depth', 'tideseer_shaman', 'tideseer_hydro', 'tideseer_grimscale', 'tideseer_siltfin', 'tideseer_blacksilt'], in: { serpentshrine: [1, 2, 3], eversong: 4, azuremyst: 5, bloodmyst: 6 } },
  broken: { coats: ['broken', 'broken_technician', 'broken_ashtongue', 'dreghooddrudge'], in: { blacktemple: 2, serpentshrine: 1, zangarmarsh: 3 } },
  brokenseer: { coats: ['brokenseer', 'brokenseer_tidecaller', 'brokenseer_ashtongue'], in: { blacktemple: 2, serpentshrine: 1 } },
  boglurker: { coats: ['boglurker', 'boglurker_shrine'], in: { serpentshrine: 1 } },
  marshstrider: { coats: ['marshstrider', 'marshstrider_coilfang'], in: { serpentshrine: 1 } },
  dragonhawk: { coats: ['dragonhawk', 'dragonhawk_phoenix', 'dragonhawk_sunblade', 'dragonhawk_crazed'], in: { sunwell: 2, tempestkeep: 1, eversong: 3, ghostlands: 3 } },
  ghoul: { coats: ['ghoul', 'ghoul_hyjal', 'ghoul_ravenclaw'], in: { hyjalsummit: 1, silverpine: 2 } },
  necromancer: { coats: ['necromancer', 'necromancer_shadowy'], in: { hyjalsummit: 1 } },
  waterelemental: { coats: ['waterelemental', 'waterelemental_aqueous', 'waterelemental_fouled', 'waterelemental_enraged'], in: { blacktemple: 1, bloodmyst: 2, shadowmoon: 3 } },
  felorc: { coats: ['felorc', 'felorc_shadowmoon'], in: { blacktemple: [0, 1] } },
  felorccaster: { coats: ['felorccaster', 'felorccaster_dragonmaw'], in: { blacktemple: [1, 0] } },
  banshee: { coats: ['banshee', 'apparition', 'apparition_violet', 'shade'], in: { darkshore: 1, razorfendowns: 1, crypt: 1, deadwind: 2, snow: 2, blacktemple: 2, plague: 3, scarletgraveyard: 3, naxxramas: 3 } }, // (WoW's wraiths and shades: only its banshees have a gown and a mane, Steve 2026-12-30)
  succubus: { coats: ['succubus', 'succubus_pain'], in: { blacktemple: [0, 1] } },
  satyrrogue: { coats: ['satyrrogue', 'satyrrogue_boneslicer', 'satyrrogue_defiler'], in: { blacktemple: [1, 2] } },
  gurubashi: { coats: ['gurubashi', 'gurubashi_amani'], in: { zulaman: 1 } },
  gurubashaxe: { coats: ['gurubashaxe', 'gurubashaxe_amani'], in: { zulaman: 1 } },
  hakkaripriest: { coats: ['hakkaripriest', 'hakkaripriest_amani', 'hakkaripriest_flame'], in: { zulaman: [1, 2] } },
  gurubashberserker: { coats: ['gurubashberserker', 'gurubashberserker_amani'], in: { zulaman: 1 } },
  arcaneguard: { coats: ['arcaneguard', 'arcaneguard_sunblade', 'arcaneguard_patroller', 'arcaneguard_reaver'], in: { sunwell: 1, eversong: 2, ghostlands: 3 } },
  corehound: { coats: ['corehound', 'corehound_cataclysm'], in: { sunwell: 1 } },
  homunculus: { coats: ['homunculus', 'homunculus_volatile'], in: { sunwell: 1 } },
  faceless: { coats: ['faceless', 'faceless_horror'], in: { ulduar: 1 } },
  shivarra: { coats: ['shivarra', 'shivarra_pain', 'shivarra_destiny', 'shivarra_whisperer'], in: { trialcrusader: 1, netherstorm: 2, hellfire: 3 } },
  infernal: { coats: ['infernal', 'infernal_felflame'], in: { trialcrusader: 1 } },
  clawtentacle: { coats: ['clawtentacle', 'clawtentacle_flesh'], in: { ahntemple: [0, 1] } },
  wargolem: { coats: ['wargolem', 'wargolem_iron', 'wargolem_stone', 'wargolem_black'], in: { blackrockdepths: 1, uldaman: 2, badlands: 2, darkshore: 2, lochmodan: 2, burningsteppes: 3, peaks: 3 } },
  lasher: { coats: ['lasher', 'lasher_green', 'lasher_gold'], in: { wailingcaverns: 1, maraudon: 2, azuremyst: 2, bloodmyst: 1 } }, // (Deviate Lashers, Constrictor Vines)
};
let coatZone = '';
export const setFlight = (kind: string) => { flight = flightOf(kind); coatZone = kind; };
/** The garrisons' models: the elves', trolls', draenei's and Forsaken apothecary's are those their peoples have already (docs/rival-towns.md). */
const GUARD_MODELS: Record<GarrisonType, ModelKey> = {
  guardhuman: 'guardhuman', bowhuman: 'bowhuman', guarddwarf: 'guarddwarf', gundwarf: 'gundwarf', guardgnome: 'guardgnome', magegnome: 'magegnome', guardnightelf: 'nightelf', druidnightelf: 'nightelfdruid', guardhighelf: 'guardhighelf', bowhighelf: 'bowhighelf',
  guarddraenei: 'auchenai', priestdraenei: 'auchenaipriest', guardorc: 'guardorc', shamanorc: 'shamanorc', guardtroll: 'troll', axetroll: 'trollaxe', guardtauren: 'guardtauren', shamantauren: 'shamantauren', guarddeathless: 'guarddeathless', brewerdeathless: 'plaguebrewer',
  guardbloodelf: 'bloodelf', magebloodelf: 'bloodelfcaster',
};
/** Its own name, if it has colours of its own under it: a rare elite's or a villain's. */
export const ownName = (e: Enemy) => e.rare ?? e.named;
/** A kind's model at the height it stands in this place: WoW's own are bigger in one zone than another (placeSizes.ts). */
function placed(type: EnemyType, k: ModelKey): [ModelKey, number?] {
  const q = PLACE_SIZES[coatZone]?.[type], h = q && heightOf(k);
  return h ? [k, h * q] : [k];
}
/** The model an enemy is drawn with, and how tall if not its own height. (`rare`: a rare
 *  elite's or a named villain's name, `ownName`: its kind in colours of its own; `foe`: one of a raid's fight's, encounters.ts, who may be a champion with a body of his own.) */
export function enemyModel(type: EnemyType, coat = 0, rare?: string, foe?: string): [ModelKey, number?] {
  const look = !rare && !foe ? campLook(coat) : undefined; if (look) return look.who ? [personModel(look.who)] : look.tall === undefined && madeFrom(look.model!).file === madeFrom((ZONE_COATS[type]?.coats[0] ?? type) as ModelKey).file ? placed(type, look.model!) : [look.model!, look.tall]; // (its own body in another coat is as tall as its place has it)
  const own = foe ? FOES[foe] : undefined;
  const one = foe && personOf(type, foe); if (one) return [personModel(one)];
  const boss = !foe && !rare && BOSS_PEOPLE[type]; if (boss) { const k = personModel(boss); return [k, (heightOf(k) ?? 1.9) * 4 / 3]; } // (a third taller than his kind)
  if (own?.form === type && own.coat) return [own.coat as ModelKey];
  if (own?.model) return [own.model as ModelKey];
  const person = rare && VILLAIN_PEOPLE[rare]; if (person) { const k = personModel(person); return [k, (heightOf(k) ?? 1.9) * (villainNamed(rare)?.size ?? 1)]; }
  const r = rare ? rareNamed(rare) ?? villainNamed(rare) : undefined;
  // (A villain in another's body is still as tall as his kind.)
  if (r) { const its = enemyModel(type), [kind, height] = !r.model ? its : villainNamed(rare!) ? [r.model as ModelKey, its[1] ?? heightOf(its[0])] : [r.model as ModelKey], h = height ?? heightOf(kind); return [rareModel(kind, r.name, r.ghost, r.mane, 'plain' in r), h && h * (r.size ?? 1)]; }
  if (type === 'bear' && coat >= FORM) { const k = rivalForm((coat - FORM) % 2 ? 'tauren' : 'nightelf', (coat - FORM) >> 1); return [k, formTall(k)]; }
  if (DRAGONSPAWN.has(type)) return placed(type, (coat ? `${type}_${COLOURS[coat]}` : type) as ModelKey);
  if (isRival(type)) return [figureOf(RIVALS[type].cls, [...foesOf(type, 'alliance'), ...foesOf(type, 'horde')].includes(RIVAL_RACES[coat]) ? RIVAL_RACES[coat] : RIVALS[type].races[0])];
  if (isGarrison(type)) return [GUARD_MODELS[type]];
  const zc = ZONE_COATS[type]; if (zc) return placed(type, zc.coats[coat]);
  if (type === 'kodo') return placed(type, KODO_COATS[coat % KODO_COATS.length]);
  return type === 'lich' ? ['skelmage', 4.2] : type === 'wyrm' ? ['blackwyrm', 8.0] : placed(type, type as ModelKey);
}
/** What a pet's drawn as: the beast that was tamed (petLooks.ts), or its family's plainest, at a pet's size; and the mob whose clips and voice it has. */
export function petDrawn(family: PetFamily, id?: string | null): { model: ModelKey; type: EnemyType; height: number } {
  const fam = PET_FAMILIES[family], look = petLook(id), type = look?.type ?? fam.model;
  return { model: look?.model as ModelKey | undefined ?? enemyModel(type, 0, look && !look.boss ? look.name : undefined)[0], type, height: PET_HEIGHT[type] ?? fam.height };
}
/** The places a beast can be slain in. */
export function beastPlaces(l: PetLook): ZoneKind[] {
  if (!l.model) return l.boss ? [GUARDIANS[l.id as GuardianId].zone] : ([...Object.entries(ZONE_RARES), ...Object.entries(ZONE_VILLAINS)] as [ZoneKind, { name: string }[]][]).filter(([, all]) => all.some(r => r.name === l.name)).map(([k]) => k);
  return (Object.entries(LOCAL_NAMES) as [ZoneKind, Partial<Record<EnemyType, string>>][]).filter(([k, kinds]) => (Object.entries(kinds) as [EnemyType, string][]).some(([type, name]) => (looksHere(k, type) ?? [ZONE_COATS[type]?.in[k] ?? 0].flat()).some(c => lookSlain(enemyModel(type, c)[0], name) === l.id))).map(([k]) => k);
}
/** Is an enemy's model in, to draw it? If not, it's asked for (models.ts `request`), and it's drawn once it's in. */
export function enemyReady(type: EnemyType, coat = 0, rare?: string, foe?: string): boolean {
  const k = enemyModel(type, coat, rare, foe)[0];
  if (ready(k)) return true;
  void requestMob(k);
  return false;
}
/** Every model a zone's mobs are drawn with, in the coats they wear there: its camps', and its guardian's with his escort
 *  and whom he calls in, the camps nearest `from` first. (Its rares and villains are fetched as they come near.) */
export function mobModels(z: Zone, from: Vec = z.start): ModelKey[] {
  const far = (c: Vec) => Math.hypot(c.x - from.x, c.z - from.z);
  const types = new Set([...z.camps].sort((a, b) => far(a) - far(b)).flatMap(c => (c.who ? [] : c.enemies)));
  for (const id of GUARDIAN_IDS) if (GUARDIANS[id].zone === z.kind) for (const t of [id, GUARDIANS[id].escort, ...GUARDIANS[id].moves.flatMap(m => m.kind === 'call' ? [m.type] : [])] as EnemyType[]) types.add(t);
  // (A raid's fight of its own: whoever's in it. The champions come as they're met, as rivals do.)
  const ours = z.marks?.find(m => m.kind === 'dg_icc_skybreaker'), theirs = z.marks?.find(m => m.kind === 'dg_icc_gunship'), crew = ours && theirs && SHIPS[theirs.x > ours.x ? 'horde' : 'alliance'];
  const extra: ModelKey[] = [];
  if (crew) for (const n of [crew.captain, crew.mage, crew.shooter, ...crew.boarders]) extra.push(personModel(FOE_PEOPLE[n]));
  if (z.camps.some(c => c.enemies[0] === 'valithria')) for (const n of [...DREAM.waves.flat(), 'Rot Worm']) types.add(FOES[n].type);
  return [...extra, ...[...types].filter(t => !isRival(t)).flatMap(t => {
    const looks = looksHere(z.kind, t); if (looks) return looks.map(c => enemyModel(t, c)[0]);
    if (t === 'kodo') return KODO_COATS;
    const coats = DRAGONSPAWN.has(t) ? COLOURS.indexOf(flightOf(z.kind)) : ZONE_COATS[t]?.in[z.kind] ?? 0;
    return (Array.isArray(coats) ? coats : [coats]).map(c => enemyModel(t, c)[0]);
  })];
}
const foeSize = (e: Enemy) => { const f = foeOf(e); return f?.size ?? (f?.who && shapeOf(e) === e.type ? 4 / 3 : 1); };
/** How high Valithria's ring of runes stands off the floor (m). */
const DAIS = 0.16;
/** How high over a guardian his bar floats: clear of his head, whatever his size. */
const bossTop = (t: EnemyType, more = 0) => { const h = guardianOf(t) && heightOf(t as ModelKey); return h ? Math.max(2.2, h * 0.92) + more : undefined; };
/** The clip an enemy stands about in. */
/** The mobs that go on hooves. */
const HOOFED = /stag|boar|kodo|horse|elekk|talbuk|zhevra|giraffe|ram|goat|clefthoof|caribou|elk|centaur|dryad|thunderlizard|rhino|mammoth|bull/;
export const idleClip = (type: EnemyType) => CLIPS[type].idle;
/** A zone's light (View.LIGHT, LOOKS): a wild zone its biome's, the city the forest's. */
const lightOf = (seed: number): DungeonKind => { const z = zone(seed); if (z.kind !== 'town') return z.dungeons[0]?.kind ?? 'forest'; const l = lookOf(sceneKind(seed)); return l === 'town' ? 'forest' : l; };

export type Ways = { idle: string; run: string; hurt: string; stun: string; death: string; spawn?: string; walk?: string; runScale: number };
const MOB_CLIPS: Record<Exclude<EnemyType, GuardianId | RivalType | GarrisonType>, Ways> = {
  gronnpriest: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  phantomguest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  spectralpatron: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  operaplayer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  spectralcharger: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 1.0 },
  phasehound: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 1.0 },
  arcaneguard: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.65 },
  homunculus: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 },
  dragonturtle: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  lynx: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  warbear: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.5 },
  doomfire: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  reaverguard: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  nexuslord: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  eternityscion: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  powerspark: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  frostwarder: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  titankeeper: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  compactbot: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  mechagnome: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  arachnobot: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  bomberbot: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  crushtentacle: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  constellation: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  leafent: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  snobold: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  champwarrior: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  champwarlock: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  champpaladin: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  champrogue: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  champpriest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  thedamned: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  throneservant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  cultzealot: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  cultadherent: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  plaguegnome: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  pusthorror: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  bloodknight: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  darkmage: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  tactician: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  bonewhelp: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  fleshbeast: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  lairbrute: { idle: '2H_Melee_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  hellwarder: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  hellchanneler: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  naxcult: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  patchgolem: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  livingmonstrosity: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  necroknight: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  naxxcaptain: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  naxxknight: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  bonyconstruct: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  unholyaxe: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  fleetdefender: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  scarletinfantry: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  scarletmarksman: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  scarletmedic: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  scarletminer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  scarletpeasant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  scarletcaptain: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.1 },
  havenhorse: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.1 },
  cavalier: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.1 },
  witheredmistress: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  gurubashi: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  gurubashaxe: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  hakkaripriest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  gurubashberserker: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  sonofhakkar: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 },
  qirajiwarrior: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  swarmguard: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  mindslayer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  obsidian: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  eyetentacle: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  clawtentacle: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  flamewaker: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  flamepriest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  moltengiant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.65 },
  slaglord: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  talonguard: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  talonwing: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  shardling: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  spectralfootman: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  phantommage: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  ghostlypriest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  ruinsdweller: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.1 },
  ymirjar: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  ymirjarseer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  ironvrykul: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  runeconstruct: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  irongiant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  crusher: { idle: 'Idle', run: 'Walk', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  faceless: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  diretroll: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  fleshgiant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  argent: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  argentpriest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  soulreaper: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  centrifuge: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  auchenai: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  auchenaipriest: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  wretched: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  durnholde: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  shivarra: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  doomguard: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  tempestgolem: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  bogstrok: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  boglurker: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  spore: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  flamespitter: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  fenray: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  underbat: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  frayer: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  proteanhorror: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.95 },
  deathwatcher: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  warhound: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.95 },
  infinite: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  infinitecaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  frostwyrm: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.55 },
  stormrevenant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  stonerevenant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  flamerevenant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  waterrevenant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  deathknight: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  ram: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  eagle: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  corehound: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  silithidcolossus: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.6 },
  warboar: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.75 },
  manawyrm: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 },
  anubisath: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  eredar: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  dragonhawk: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  felorc: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  felorccaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  bloodelf: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  bloodelfcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  demonhunter: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.15 },
  arakkoa: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  arakkoamage: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  ethereal: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  etherealcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  broken: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  brokenseer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  ganarg: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  moarg: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  terrorfiend: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  voidwraith: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  rockflayer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  fungalgiant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  colossus: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  ravager: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  helboar: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  clefthoof: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.5 },
  talbuk: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  elekk: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.5 },
  windroc: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  warpstalker: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.7 },
  netherray: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  netherdrake: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.6 },
  sporebat: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  marshstrider: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  moth: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  hydra: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.6 },
  magnataur: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  nerubian: { idle: 'Nerubian_Idle', run: 'Nerubian_Walk', hurt: 'Nerubian_Hit', stun: 'Nerubian_Hit', death: 'Nerubian_Death', runScale: 0.8 },
  geist: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.25 },
  valkyr: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  wolvar: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 },
  gorloc: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 },
  protodrake: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.6 },
  vrykul: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  vrykulmaiden: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  vrykulseer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  vargul: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  kvaldir: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  mammoth: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.5 },
  rhino: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  shoveltusk: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  irondwarf: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  ironrunner: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  drakkari: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  drakkarioracle: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  jormungar: { idle: 'Idle', run: 'Crawl', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  frenzy: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.1 },
  shark: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  eel: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  seal: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  beholder: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  tuskarr: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  rhinocalf: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 1.0 },
  mammothcalf: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.9 },
  tuskcalf: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.9 },
  bearcub: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.8 },
  convertedhero: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  orcspirit: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  shade: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  sapphirewasp: { idle: 'Stinger_Fly', run: 'Stinger_Fly', hurt: 'Stinger_Hit', stun: 'Stinger_Hit', death: 'Stinger_Death', runScale: 1 },
  frostgiant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  iceelemental: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  wyvern: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.7 },
  threshadon: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.6 },
  scarab: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  earthen: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  seagiant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  lostone: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  giraffe: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  firehound: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.75 },
  arcaneelemental: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  gnometank: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  gnomestrider: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  gnomebot: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  wargolem: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  lasher: { idle: 'Idle', run: 'Creep', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  borer: { idle: 'Idle', run: 'Crawl', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  grub: { idle: 'Idle', run: 'Crawl', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  grubdevourer: { idle: 'Idle', run: 'Crawl', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  skelmage: { idle: 'Idle_Combat', run: 'Running_C', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_C_Skeletons', spawn: 'Spawn_Ground_Skeletons', runScale: 1 },
  plaguehound: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  felhound: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  worg: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  worgen: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  worgencaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  cryptfiend: { idle: 'Cryptfiend_Idle', run: 'Cryptfiend_Walk', hurt: 'Cryptfiend_Hit', stun: 'Cryptfiend_Idle', death: 'Cryptfiend_Death', runScale: 0.8 },
  gargoyle: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  mossflayer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.05 },
  mosscannibal: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  abomination: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  abomspewer: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  banshee: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  voidwalker: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  apparition: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  hippogryph: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 }, // (the dragon kit's clips: a trot, the wings beating)
  harvestgolem: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  harvestwatcher: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  lion: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  hyena: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  lioness: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  tiger: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  frostsaber: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  gryphon: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.7 }, // (wings up in a V standing; beating as it lopes)
  panther: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  bear: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  plaguebear: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  wolf: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  snake: { idle: 'Adder_Idle', run: 'Adder_Slither', hurt: 'Adder_Hit', stun: 'Adder_Hit', death: 'Adder_Death', runScale: 0.8 },
  serpent: { idle: 'Serpent_Idle', run: 'Serpent_Slither', hurt: 'Serpent_Hit', stun: 'Serpent_Hit', death: 'Serpent_Death', runScale: 0.8 },
  zombie: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  bandit: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  woodbandit: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  footpad: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  banditmage: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  shadowmage: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  ogre: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  ogremage: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  pterrordax: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 }, // (always on the wing)
  bat: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 }, // (always on the wing: hovering, or leaning into its flight)
  nightwing: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.85 },
  spider: { idle: 'Spider_Idle', run: 'Spider_Walk', hurt: 'Spider_Jump', stun: 'Spider_Idle', death: 'Spider_Death', runScale: 0.9 },
  thunderlizard: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.55 },
  kodo: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.5 },
  basilisk: { idle: 'Basilisk_Idle', run: 'Basilisk_Walk', hurt: 'Basilisk_Hit', stun: 'Basilisk_Idle', death: 'Basilisk_Death', runScale: 0.8 },
  sailback: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  crocolisk: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  makrura: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  makrurabrute: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  turtle: { idle: 'Idle', run: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.8 },
  crab: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.9 },
  silithid: { idle: 'Silithid_Idle', run: 'Silithid_Walk', hurt: 'Silithid_Hit', stun: 'Silithid_Idle', death: 'Silithid_Death', runScale: 0.9 },
  silithidreaver: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.85 },
  silithidwasp: { idle: 'Stinger_Fly', run: 'Stinger_Fly', hurt: 'Stinger_Hit', stun: 'Stinger_Hit', death: 'Stinger_Death', runScale: 1 }, // (always on the wing)
  scorpid: { idle: 'Scorpid_Idle', run: 'Scorpid_Walk', hurt: 'Scorpid_Hit', stun: 'Scorpid_Idle', death: 'Scorpid_Death', runScale: 0.9 },
  tarantula: { idle: 'Spider_Idle', run: 'Spider_Walk', hurt: 'Spider_Jump', stun: 'Spider_Idle', death: 'Spider_Death', runScale: 0.85 },
  spiderlurker: { idle: 'Spider_Idle', run: 'Spider_Walk', hurt: 'Spider_Jump', stun: 'Spider_Idle', death: 'Spider_Death', runScale: 0.85 },
  treant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  treantcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  shredder: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  hobgoblin: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  goblin: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  goblincaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  minion: { idle: 'Idle_Combat', run: 'Running_C', hurt: 'Hit_A', stun: 'Hit_B', death: 'Death_C_Skeletons', spawn: 'Spawn_Ground_Skeletons', runScale: 1 },
  canyonwolf: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  silvermane: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  gorilla: { idle: 'Unarmed_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  silverback: { idle: 'Unarmed_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  yeti: { idle: 'Idle', run: 'Walking_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  lich: { idle: 'Idle_Combat', run: 'Running_C', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_C_Skeletons', spawn: 'Spawn_Ground_Skeletons', runScale: 0.7 },
  orc: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  orccaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  zhevra: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 },
  stag: { idle: 'Idle', run: 'Gallop', walk: 'Walk', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.6 }, // (pacing at a walk: a gallop read as a charge, Steve)
  raptor: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  ooze: { idle: 'Idle', run: 'Walk', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  jadeooze: { idle: 'Idle', run: 'Walk', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  tarooze: { idle: 'Idle', run: 'Walk', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.0 },
  whelp: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.2 },
  blackwhelp: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1.2 },
  drake: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  blackdrake: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  golemling: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  bogbeast: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  tarbeast: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  fencreeper: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  giant: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.6 },
  rockelemental: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  waterelemental: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  airelemental: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  golem: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  infernal: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  strider: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.75 },
  wyrm: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.6 },
  boar: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.75 },
  plagueboar: { idle: 'Idle', run: 'Gallop', hurt: 'Idle_HitReact_Left', stun: 'Idle_HitReact_Left', death: 'Death', runScale: 0.75 },
  drakonid: { idle: '2H_Melee_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  dragonspawn: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  wyrmkin: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  scalebane: { idle: '2H_Melee_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.65 },
  blackdrakonid: { idle: '2H_Melee_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  harpy: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  quilboar: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.05 },
  tauren: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  satyr: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  moonkin: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  owlbeast: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.8 },
  moonkincaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  imp: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.3 },
  satyrcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  dryad: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  dreadlord: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  felguard: { idle: '2H_Melee_Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  succubus: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  duskzealot: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  duskdoomsayer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  pactwarlock: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  pactenforcer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  satyrrogue: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  furbolg: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  deadfurbolg: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  furbolgshaman: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  taurencaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  earthcaller: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  trogg: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  troggcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  rockcaller: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 },
  murloc: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  troll: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  trollaxe: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  trollhexer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  foresttroll: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  foresttrollaxe: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  sandtroll: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.05 },
  sandtrollhexer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  icetroll: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.05 },
  icetrollhexer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  crusader: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  inquisitor: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  buccaneer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  magus: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  tideseer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 },
  kobold: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.15 },
  harpycaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  foresttrollhexer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  drakonidcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  blackflamecaller: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.85 },
  ironguard: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  firebinder: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.2 },
  nagacaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  gnome: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.25 },
  sparkwright: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.15 },
  radguard: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.15 },
  gnoll: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 },
  ghoul: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.15 },
  nightelf: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.05 },
  nightelfdruid: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  gnollmystic: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.0 },
  gravewarden: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  necromancer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  deathstalker: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  plaguebrewer: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.95 },
  gnollbrute: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  centaur: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  centaurcaster: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.7 },
  centaurbrute: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  centaurghost: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.75 },
  naga: { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 0.9 },
  // (The dinosaurs have no flinch of their own: they hold their idle.)
  chimaera: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 }, // (always on the wing, as the vulture)
  vulture: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 }, // (always on the wing: hovering, or leaning into its flight)
  windserpent: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 }, // (always on the wing)
  skycoil: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  owl: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 }, // (always on the wing, as the vulture)
  faerie: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 1 }, // (always on the wing, fluttering)
  roc: { idle: 'Idle', run: 'Fly', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 },
  velociraptor: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.8 }, // (the raptor's model, jungle colours)
  trex: { idle: 'Idle', run: 'Run', hurt: 'Hit', stun: 'Hit', death: 'Death', runScale: 0.7 },
  brute: { idle: 'Idle_Combat', run: 'Walking_D_Skeletons', hurt: 'Hit_A', stun: 'Block_Hit', death: 'Death_C_Skeletons', spawn: 'Spawn_Ground_Skeletons', runScale: 1.2 },
};
/** (The guardians move as their kind, slower for their size.) */
export const CLIPS: Record<EnemyType, Ways> = { ...MOB_CLIPS, ...Object.fromEntries(RIVAL_TYPES.map(t => [t, { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1.1 }])) as Record<RivalType, Ways>, ...Object.fromEntries(GARRISON_TYPES.map(t => [t, { idle: 'Idle', run: 'Running_A', hurt: 'Hit_A', stun: 'Hit_A', death: 'Death_A', runScale: 1 }])) as Record<GarrisonType, Ways>, ...Object.fromEntries(GUARDIAN_IDS.map(g => { const c = MOB_CLIPS[GUARDIANS[g].base]; return [g, { ...c, idle: GUARDIANS[g].idle ?? c.idle, runScale: c.runScale * 0.75 }]; })) as Record<GuardianId, Ways> };
/** What colour a guardian's signature moves are, by what they're made of. */
/** What a guardian's burst sounds like, by what it's of. */
const NOVA_SOUNDS: Record<MoveLook, string> = { earth: 's_quake', frost: 's_freeze', fire: 'land_fireBlast', storm: 's_storm', venom: 's_poison', blood: 's_howl', water: 'land_waterbolt' };
const MOVE_COLOURS: Record<MoveLook, number> = { earth: 0xd8a860, frost: 0x9fd8ff, fire: 0xff8030, storm: 0xb8a0ff, venom: 0x90e040, blood: 0xff4030, water: 0x50b8f0 };

/** The behind-the-back camera, as WoW zoomed right out (Steve): 15 m back and 8.5 m up, about 25° down, with a wide
 *  lens (`fov`, vertical degrees: held upright a phone's view is narrow, so it's wider than a landscape game's), looking
 *  at a point `ahead` of him so you see the ground in front and the horizon.
 *  How it swings round behind him, quickly but never jerking (the usual third-person tricks):
 *  - while he runs it follows the way he's running (smoothed), not the way he faces, so turning to an enemy mid-run
 *    never moves it;
 *  - a small dead zone: it starts turning once he's run more than `start` off its line for `wait` s, then keeps on till
 *    it's within `stop` (so small steering never sways it, and it settles squarely behind him);
 *  - a critically damped spring (`spring`, 1/s) with a top speed (`most`, rad/s): it eases into a turn and out of it;
 *  - once he's stood still `settle` s it eases round behind the way he faces (so after stopping, or in a fight, you
 *    look the way he does without swiping), unless you've turned it by hand since he stopped. */
const CAM_BEHIND = { back: 15, up: 8.5, ahead: 4, lookY: 1.4, fov: 56, start: 0.12, stop: 0.03, wait: 0.06, spring: 3.2, most: 3.2, heading: 6, settle: 0.5, follow: 10, pitchMin: 0.12, pitchMax: 1.3, over: 3 };
/** The top-down view's lens (vertical degrees). */
/** Last Stand's camera, as Diablo 3's (Steve 2026-12-19: further out than Immortal's): high, far back, looking north. */
// (Steve 2026-12-20: "a little isometric", seeing the sides and fronts of things: 45 degrees down, was 57.)
const TOP = { fov: 40, up: 27, back: 27, look: 1.5 };
const TOP_FOV = TOP.fov;


/** Every mob's dizzy stars and health bar share these shapes. */
const STAR_GEO = new THREE.OctahedronGeometry(0.09), STAR_MAT = new THREE.MeshBasicMaterial({ color: 0xffe25a });
/** Who keeps off the ground, so over water too, not down in it: on the wing, or a spirit adrift. */
const ALOFT = new Set<EnemyType>(['spore', 'flamespitter', 'beholder', 'shade', 'bat', 'underbat', 'nightwing', 'owl', 'vulture', 'roc', 'windroc', 'eagle', 'faerie', 'pterrordax', 'chimaera', 'windserpent', 'skycoil', 'dragonhawk', 'silithidwasp', 'sapphirewasp', 'netherray', 'fenray', 'netherdrake', 'sporebat', 'moth', 'manawyrm', 'powerspark', 'harpy', 'harpycaster', 'banshee', 'apparition', 'valkyr', 'airelemental', 'stormrevenant']);
/** Past this much of the way into the water, no shadow lies on it. */
const SHADE_WET = 0.04;
/** What flies as a model of its own (makeShot). */
const THROWN = ['lm_q_hammer', 'lm_q_rock', 'lm_q_spear'] as const;
const BAR_GEO = new THREE.PlaneGeometry(0.8, 0.07), FILL_GEO = new THREE.PlaneGeometry(0.76, 0.04).translate(0.38, 0, 0);
export class View {
  readonly renderer: THREE.WebGLRenderer;
  readonly scene = new THREE.Scene();
  readonly camera = new THREE.PerspectiveCamera(TOP_FOV, 1, 0.3, 140);
  readonly fx: Fx;
  private critters: Critters; // rabbits, rats, cows: WoW's critters
  private wildlife: Wildlife; // birds, butterflies and fish
  readonly weather: Weather; private prints: Prints;
  world: WorldView;
  private folk: Folk;
  private wellKnown: ZonePeople;
  readonly rift: Portal;
  private things: QuestThings;
  private chests: Chests;
  private nodes: GatherNodes;
  /** The buildings you can use (your trainer, the smith, the merchant), glowing softly: usable.ts. */
  private usable: Usable;
  private worldSeed: number;
  private arrow: HTMLElement;
  private player: Figure;
  /** Your mount (mounts.ts), made once it's wanted and its model's in. */
  private steed: Steed | null = null;
  /** The flight master's gryphon, under him while he flies (Steve 2026-12-17: "have gryphons fly you there in real
   *  time"); how high he's flying (m, eased up and down at each end of the flight). */
  private gryphon: Figure;
  /** Which beast that is just now, and whose the flight under way is: the flight master's you took off from. */
  private flier: Beast = 'gryphon';
  private flying: Beast | null = null;
  private alt = 0;
  /** The zone ahead, laid out and its ground built before you get there (where the gryphon or the
   *  Hearthstone's taking you), so going there is a swap with no loading screen. */
  private ahead: { seed: number; world: WorldView | null; at: Vec[] } | null = null;
  /** The zone's own haze (set by its light) and how thick the mist is now: thick out past a zone's
   *  edge in the air, so one zone gives way to the next unseen. */
  private haze = { near: 48, far: 100, colour: new THREE.Color() };
  private mist = 0;
  private standY = 0;
  private cls: ClassId = 'knight';
  private palm?: THREE.Object3D; // (the free hand of whoever's playing)
  private shotAt = -1; // seconds since the Archer's last arrow (for the shooting clip)
  /** The Archer's Frost Trap, set on the ground: a frosted ring with a snowflake. */
  private trapMesh = (() => {
    const g = new THREE.Group();
    const ring = new THREE.Mesh(new THREE.RingGeometry(0.75, 0.95, 24), new THREE.MeshBasicMaterial({ color: 0x9ae0ff, transparent: true, opacity: 0.75, depthWrite: false }));
    ring.rotation.x = -Math.PI / 2; g.add(ring);
    const core = new THREE.Mesh(new THREE.CircleGeometry(0.75, 24), new THREE.MeshBasicMaterial({ color: 0x3a8ab8, transparent: true, opacity: 0.35, depthWrite: false }));
    core.rotation.x = -Math.PI / 2; core.position.y = -0.005; g.add(core);
    for (let k = 0; k < 3; k++) { const bar = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.1), new THREE.MeshBasicMaterial({ color: 0xe0f6ff, transparent: true, opacity: 0.85, depthWrite: false })); bar.rotation.set(-Math.PI / 2, 0, k * Math.PI / 3); g.add(bar); }
    g.visible = false; g.position.y = 0.06;
    return g;
  })();
  private playerShadow: THREE.Mesh;
  /** The Hunter's pet: its beast's model at a companion's size. biteT: seconds since its last bite (its attack clip plays). */
  /** The Druid's form (Bear in the weapon-and-shield style's place, Cat in two-handed's): drawn as the grizzly or the
   *  tiger in place of her own figure, its own clips for running, idling and every blow. */
  private lastDt = 0;
  private figure!: ModelKey; private look_?: Look; // (who they are out of any form)
  private form: { fig: Figure; model: ModelKey; as: 'bear' | 'tiger' } | null = null; // (as: whose clips and ways it has)
  /** The companion following you (companion.ts), and whose it is to be. */
  companionOut: CompanionId | null = null;
  private companion!: Companion;
  private pet: { fig: Figure; family: PetFamily; look?: string; shadow: THREE.Mesh; lastPos: THREE.Vector2; biteT: number; down: boolean; flashT: number; type: EnemyType; pace: number; gait: Gait | null; foot: number } | null = null;
  private enemies = new Map<number, EnemyView>();
  private camPos = new THREE.Vector3();
  private playerFlash = 0;
  private cheer = false;
  /** The last skill used (its class's own), and how long ago; how long a storm of blades has still to spin; whether hers is a bow. */
  private act: { id: AbilityId; t: number } | null = null;
  private storm = 0;
  private bow = true; private gun = false; // (what a Hunter shoots with: neither, a crossbow)
  private dead = false;
  /** How the hero fell (its own death or the Universal Animation Library's), so its corpse lies the same way; how many blows
   *  he's taken (his hit reactions take turns). */
  private fall = 'Death_A';
  private hits = 0;
  private bodies: Body[] = []; // (the dead left lying, oldest first)
  private fellAt = 0; // (when a thrown body last thudded down)
  private corpse: THREE.Object3D | null = null; // (a ghost's body, lying where it fell)
  private healers: SpiritHealers; // (seen by the dead alone)
  private ghosted: Map<THREE.Mesh, THREE.Material | THREE.Material[]> | null = null; // (a ghost: its own materials, kept to put back)
  private sun!: THREE.DirectionalLight;
  private beams = new Map<number, THREE.Group>(); // items on the ground
  // Greens on their way down: a glowing comet arcing through the sky from where it dropped, trailing green light.
  private comets: { id: number; from: THREE.Vector3; to: THREE.Vector3; t: number; head: THREE.Sprite; c: LootColours }[] = [];
  private glows: { s: THREE.Sprite; life: number; max: number; size: number }[] = [];
  private glowTex = (() => {
    const c = document.createElement('canvas'); c.width = c.height = 64;
    const g = c.getContext('2d')!, r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    r.addColorStop(0, '#ffffff'); r.addColorStop(0.25, '#d0d0d0'); r.addColorStop(0.6, '#ffffff22'); r.addColorStop(1, '#00000000'); // white: tinted per rarity
    g.fillStyle = r; g.fillRect(0, 0, 64, 64);
    return baked(c);
  })();
  private hearthGlow = 0; // > 0: the Hearthstone being cast (seconds)
  private hemi: THREE.HemisphereLight;
  private sky = new Sky();
  private under: DungeonKind | null = null; // in the cave, crypt or swamp (their own light and haze), and which
  private caveBits = new THREE.Group(); // torch flames and their glow, the cave mouths, the lantern
  private fires: Fire[] = []; private fireGlow: GroundGlow[] = []; // (fires.ts)
  private lantern!: THREE.Mesh;
  /** How far down in the water he stands (m). */
  private sink = 0;
  private lastStep: { x: number; z: number; walked: number } | null = null; // footsteps: where he last was and how far he's walked since
  private shots = new Map<number, THREE.Object3D>();
  private meteors!: Meteors;
  private skillFx!: SkillFx; private looks!: SkillLooks; private channels = 0; // (how many channelled spells so far)
  private bang: THREE.Sprite;
  /** The quests' golden arrow head, round him on the side the way there leaves (questArrow). */
  private qArrow = document.getElementById('qarrow')!;
  private trail: SwordTrail;
  private time = 0;
  /** What's on the screen, so only that's drawn (cull.ts). */
  private eye = new Eye();
  /** Frames drawn (far mobs' animations step on some of them). */
  private frameN = 0;

  constructor(canvas: HTMLCanvasElement, popLayer: HTMLElement, seed: number, cls: ClassId, figure: ModelKey, look?: Look) {
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: GFX.aa, stencil: true, powerPreference: 'high-performance' }); quickShaders(this.renderer);  // (each zone's ground cut at the seam to the next: world.ts) // (anti-aliasing: Settings → Graphics, from the next launch)
    this.renderer.setPixelRatio(this.ratio);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.3;
    // Shadows: one 1024 px map from the sun, following the warrior, so everything near you casts one.
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFShadowMap;
    // The forest at midday: bright sky light, a high warm sun with short shadows, and a pale green haze in the distance
    // (it also hides where the world stops loading). A light CSS vignette softens the edges (no post-processing: too
    // slow on phones).
    const mist = 0x9cb8ac;
    this.scene.background = new THREE.Color(mist);
    this.scene.fog = new THREE.Fog(mist, 48 * SIGHT.k, 100 * SIGHT.k);
    this.hemi = new THREE.HemisphereLight(0xe8f0ff, 0x4a5638, 1.45);
    this.scene.add(this.hemi);
    const sun = new THREE.DirectionalLight(0xffe8c4, 2.9);
    sun.castShadow = true;
    sun.shadow.mapSize.set(1024, 1024);
    sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.05;
    this.scene.add(sun, sun.target);
    this.sun = sun; this.castAs();
    this.scene.add(this.ambient.points);
    this.scene.add(this.sky.group); // (the sky dome and the far skyline: sky.ts)
    setTerrain(this.renderer, seed, zone(seed)); // (the hills: before the world's built on them)
    this.world = new WorldView(this.scene, seed);
    this.worldSeed = seed;
    this.folk = new Folk(this.scene);
    this.folk.reset(zone(seed)); this.wellKnown = new ZonePeople(this.scene); this.wellKnown.reset(seed);
    this.rift = new Portal(this.scene);
    this.things = new QuestThings(this.scene, this.glowTex);
    for (const k of THROWN) void propGroup(k).catch(() => {}); // (fetched now, so the first thrown isn't late)
    void propGroup('chest').catch(() => {}); // (and kept: fetched as it was come upon, a chest was a glow with nothing in it, opened before it was there)
    this.chests = new Chests(this.scene, this.glowTex);
    this.nodes = new GatherNodes(this.scene, this.glowTex);
    this.usable = new Usable(this.scene);
    // The guide arrow: a golden chevron at the edge of the screen, on the side where the target is.
    this.arrow = document.getElementById('guide')!;
    // (level tags drawn before the game's font had loaded are redrawn once it has)
    void document.fonts?.ready.then(() => { this.tags.clear(); for (const v of this.enemies.values()) v.lvlKey = ''; });
    this.fx = new Fx(this.scene, this.camera, popLayer);
    this.wildlife = new Wildlife(this.scene, this.fx.ripples); this.critters = new Critters(this.scene); this.weather = new Weather(this.scene); this.prints = new Prints(this.scene); this.healers = new SpiritHealers(this.scene);
    this.meteors = new Meteors(this.fx);
    this.looks = new SkillLooks(this.fx, () => this.player.root.position); this.skillFx = new SkillFx(this.scene, this.fx, this.looks, this.spot);
    this.warmer = new Warmer(this.renderer, this.scene, this.camera);
    this.cls = cls;
    this.player = groom(makeFigure(figure), look); this.palm = undefined; this.figure = figure; this.look_ = look;
    this.scene.add(this.player.root);
    this.standY = this.player.body.position.y;
    this.gryphon = makeFigure('gryphon', 3.3);
    this.gryphon.root.visible = false;
    this.player.root.add(this.gryphon.root);
    loop(this.gryphon, 'Idle');
    this.playerShadow = this.blob(0.6);
    this.companion = new Companion(this.scene, r => this.blob(r));
    // A shield (Power Word: Shield, Mana Shield, Divine Shield): a bubble of light round you while it holds, flaring as it's struck.
    this.bubble = new THREE.Mesh(new THREE.SphereGeometry(1.05, 20, 14), bubbleMat()); this.bubble.renderOrder = 5;
    this.bubble.position.y = 0.95; this.bubble.visible = false; this.scene.add(this.bubble);
    loop(this.player, 'Idle');
    this.trail = this.trailOf(cls);
    this.scene.add(this.trail.mesh);
    this.scene.add(this.trapMesh);
    // The red arrow over the enemy you're attacking, pointing down at it, bobbing slowly.
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const g = c.getContext('2d')!;
    g.beginPath(); g.moveTo(40, 14); g.lineTo(88, 14); g.lineTo(88, 58); g.lineTo(112, 58); g.lineTo(64, 116); g.lineTo(16, 58); g.lineTo(40, 58); g.closePath();
    g.lineJoin = 'round'; g.lineWidth = 12; g.strokeStyle = '#1a0606'; g.stroke(); g.fillStyle = '#ffffff'; g.fill();
    const tex = baked(c); tex.colorSpace = THREE.SRGBColorSpace;
    this.bang = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: false, color: 0xff5a3c }));
    this.bang.scale.setScalar(0.9); this.bang.renderOrder = 20; this.bang.visible = false;
    this.scene.add(this.bang);
    this.applyGfx();
  }

  /** The zone's drifting particles (gfx.ts). */
  private ambient = new Ambient();
  private tar = new LavaLife(this.scene, true); // the crater's tar's
  private lava = new LavaLife(this.scene); // the lava's bubbles and sparks
  /** Put the Graphics settings into effect (gfx.ts; Settings → Graphics). Anti-aliasing waits for the next launch. */
  applyGfx() {
    const sun = this.sun, q = GFX.shadows === 'high' && this.lite ? 'low' : GFX.shadows;
    sun.castShadow = q !== 'off';
    if (q !== 'off') {
      const size = SHADOW_MAP[q];
      this.renderer.shadowMap.type = q === 'low' ? THREE.BasicShadowMap : THREE.PCFShadowMap;
      if (sun.shadow.mapSize.x !== size) { sun.shadow.mapSize.set(size, size); sun.shadow.map?.dispose(); sun.shadow.map = null; }
      this.castAs();
    }
    // With no shadows from the sun, the soft blob under each figure darkens to stand in for them.
    BLOB_MAT.opacity = q === 'off' ? BLOB.off : BLOB.on; shadeStrength(q === 'off' ? 1 : 0.4); // (and the scenery's: shade.ts)
    const sz = this.renderer.getSize(new THREE.Vector2()); this.fitRatio(sz.x, sz.y); this.renderer.setSize(sz.x, sz.y, false);
    this.world?.cover.refresh();
    this.eye.again();
  }

  /** Where on screen (px) to put the health and rage bars: just over the warrior's head. */
  /** An enemy's debuffs, in the order they went on (as over its health bar). */
  debuffsOf(id: number): readonly string[] { return this.enemies.get(id)?.order ?? []; }
  /** The debuffs that went on since last asked (or a DoT laid afresh), for main.ts to pop up over whom they took. */
  private gone: { id: number; debuff: Debuff }[] = [];
  freshDebuffs() { const out = this.gone; if (out.length) this.gone = []; return out; }

  /** Which buildings glow as ones you can use. */
  usableBuildings(list: UsablePiece[]) { this.usable.set(list); }
  /** What each quest giver has over their head. */
  giverMarks(marks: GiverMark[]) { this.folk.setMarks(marks); }
  /** The flight master's wing green (a flight path to learn) or gold, or hidden. */
  flightNew(fresh: boolean, hidden = false) { this.folk.setFlightNew(fresh, hidden); }
  /** Who's out in the zone with quests (by its landmarks), and their marks. */
  contacts(list: Contact[]) { this.folk.setContacts(list); }
  /** Someone out in the zone drawn near a point on the screen (their giver's index), if any. */
  contactAt(x: number, y: number) { const c = this.box; return this.folk.contactAt(x, y, this.camera, c.clientWidth, c.clientHeight); }
  /** A quest's thing in the world drawn near a point on the screen (its id), if any. */
  nodeAt(x: number, y: number) { const c = this.box; return this.things.nodeAt(x, y, this.camera, c.clientWidth, c.clientHeight); }
  /** Whether the treasure chest is drawn near a point on the screen, for tapping it. */
  chestAt(x: number, y: number) { const c = this.box; return this.chests.at(x, y, this.camera, c.clientWidth, c.clientHeight); }
  /** What the townsfolk know of you (folkLife.ts). */
  private readonly you = { at: { x: 0, z: 0 }, mounted: false, level: 1, rain: false };
  /** The quest giver drawn nearest a point on the screen, if any. */
  giverAt(x: number, y: number) { const c = this.box; return this.folk.giverAt(x, y, this.camera, c.clientWidth, c.clientHeight); }

  /** Whether a point on the screen is on a building of the town (its footprint, drawn bigger than the pack has it, up to
   *  its roof): for tapping the barracks or the archery range. */
  buildingAt(x: number, y: number, b: { x: number; z: number; r: number }): boolean {
    const c = this.renderer.domElement, ray = new THREE.Raycaster();
    ray.setFromCamera(new THREE.Vector2(x / c.clientWidth * 2 - 1, 1 - y / c.clientHeight * 2), this.camera);
    const half = (b.r || 2) * 1.7, y0 = heightAt(b.x, b.z); // (r 0: a building walled by its footprint's posts (homes, the tavern): its size by hand)
    return ray.ray.intersectsBox(new THREE.Box3(new THREE.Vector3(b.x - half, y0, b.z - half), new THREE.Vector3(b.x + half, y0 + 8, b.z + half)));
  }

  /** The enemy drawn at a point on the screen (on its body, feet to head, or within TAP.slack px of it), for tapping one to target it. */
  enemyAt(x: number, y: number): number | null {
    const c = this.box;
    let best: number | null = null, bestD = 1;
    const side = new THREE.Vector3().setFromMatrixColumn(this.camera.matrixWorld, 0), on = (v: THREE.Vector3) => { v.project(this.camera); return { x: (v.x + 1) / 2 * c.clientWidth, y: (1 - v.y) / 2 * c.clientHeight, z: v.z }; };
    for (const [id, v] of this.enemies) {
      if (!v.tappable) continue;
      const at = v.fig.root.position.clone(); at.y += heightAt(at.x, at.z);
      const foot = on(at.clone()), head = on(at.clone().setY(at.y + v.stars.position.y)), wide = on(at.clone().addScaledVector(side, v.wide));
      if (foot.z > 1) continue;
      const ux = head.x - foot.x, uy = head.y - foot.y, k = Math.max(0, Math.min(1, ((x - foot.x) * ux + (y - foot.y) * uy) / (ux * ux + uy * uy || 1)));
      const d = Math.hypot(foot.x + ux * k - x, foot.y + uy * k - y) / (Math.hypot(wide.x - foot.x, wide.y - foot.y) + TAP.slack); // (by its own size, so a boss doesn't take the taps meant for one before him)
      if (d < bestD) { bestD = d; best = id; }
    }
    return best;
  }

  /** Whether a body with quest items in it (sparkling) is drawn near a point on the screen, for tapping one to loot. */
  corpseAt(x: number, y: number): boolean {
    const c = this.box;
    for (const v of this.enemies.values()) {
      if (!v.sparkle?.visible) continue;
      const p = v.sparkle.position.clone(); p.y += 0.4; p.project(this.camera);
      if (p.z > 1) continue;
      if (Math.hypot((p.x + 1) / 2 * c.clientWidth - x, (1 - p.y) / 2 * c.clientHeight - y) < 60) return true;
    }
    return false;
  }

  overHead(): { x: number; y: number } {
    const v = this.player.root.position.clone(); v.y += VITALS_HEIGHT + heightAt(v.x, v.z);
    v.project(this.camera);
    const c = this.box;
    return { x: (v.x + 1) / 2 * c.clientWidth, y: (1 - v.y) / 2 * c.clientHeight };
  }

  private lvlGeo = new THREE.PlaneGeometry(LEVEL_TAG, LEVEL_TAG);
  /** The quest-yellow sword shown beside the level of a mob the quest you're on asks for (drawn once). */
  private questMat = (() => {
    const cv = document.createElement('canvas'); cv.width = cv.height = 64;
    const g = cv.getContext('2d')!, path = new Path2D(GAME_ICONS.strike);
    g.translate(6, 6); g.scale(52 / 512, 52 / 512);
    g.shadowColor = '#000000e0'; g.shadowBlur = 5; g.shadowOffsetY = 1; g.fillStyle = '#ffd24a'; g.fill(path); g.fill(path); // (a soft shadow, no black outline: Steve 2026-12-18)
    const tex = baked(cv); tex.colorSpace = THREE.SRGBColorSpace;
    return new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false });
  })();
  private tags = new Map<string, THREE.Texture>();
  /** A mob's level as a little picture (made once per level and colour): the number in its colour with a dark edge, or
   *  a red skull for one 10+ levels above you. */
  /** The debuffs' icons: each ability's own button icon (the same file, so it always matches), in a dark red frame, as
   *  WoW shows a debuff. */
  private bubble!: THREE.Mesh<THREE.BufferGeometry, THREE.ShaderMaterial>;
  private drawShield(left: number, x: number, z: number, dt: number) {
    const u = this.bubble.material.uniforms; u.t.value = this.time; u.hit.value = Math.max(0, u.hit.value - dt * 3.5);
    u.a.value = left > 0 ? Math.min(1, u.a.value + dt * 5) : Math.max(0, u.a.value - dt * 4); // (broken, it bursts outward)
    this.bubble.visible = u.a.value > 0; if (!this.bubble.visible) return;
    this.bubble.position.set(x, 0.95 + this.alt, z); this.bubble.scale.setScalar(left > 0 ? 1 + 0.02 * Math.sin(this.time * 2.4) : 1 + (1 - u.a.value) * 0.5);
    tint(this.bubble.material, this.cls === 'mage' ? 0x9a60ff : this.cls === 'paladin' ? 0xffae30 : 0xffd878);
  }
  /** Whoever stands (nearest) at `p`, for what lands there: how big, and where as they move. */
  private spot = (p: { x: number; z: number }): Spot => {
    let best: EnemyView | undefined, d = 1.6;
    for (const v of this.enemies.values()) { const r = v.fig.root.position, h = Math.hypot(r.x - p.x, r.z - p.z); if (h < d) { d = h; best = v; } }
    const root = best?.fig.root; return { x: p.x, z: p.z, k: best?.k ?? 1, ...(root ? { at: () => root.position } : {}) };
  };
  private debuffImg = new Map<AbilityId, HTMLImageElement>();
  private debuffMats = new Map<AbilityId, THREE.MeshBasicMaterial>();
  private debuffMat(id: AbilityId) {
    const had = this.debuffMats.get(id); if (had) return had;
    const cv = document.createElement('canvas'); cv.width = cv.height = 64;
    const g = cv.getContext('2d')!;
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false });
    this.debuffMats.set(id, mat);
    const img = new Image();
    img.onload = () => {
      g.fillStyle = '#0a0607'; g.fillRect(0, 0, 64, 64); g.drawImage(img, 5, 5, 54, 54);
      g.strokeStyle = '#c0281c'; g.lineWidth = 4; g.strokeRect(3, 3, 58, 58);
      t.needsUpdate = true;
    };
    this.debuffImg.set(id, img); img.src = ABILITY_ICON(id, this.weapon);
    return mat;
  }
  private weapon?: Weapon;
  /** The debuffs follow their buttons: the icons for the weapon type in your main hand. */
  rendIcon(weapon: Weapon) {
    this.weapon = weapon;
    for (const [id, img] of this.debuffImg) { const src = ABILITY_ICON(id, weapon); if (!img.src.endsWith(src.replace(/^\.\//, ''))) img.src = src; }
  }

  private levelTag(level: number, c: Con) {
    const key = `${level}|${c}`;
    let tex = this.tags.get(key);
    if (tex) return tex;
    const cv = document.createElement('canvas'); cv.width = cv.height = 64;
    const g = cv.getContext('2d')!;
    const colour = { grey: '#9d9d9d', green: '#40c040', white: '#f2ead8', red: '#ff3a2a', skull: '#ff3a2a' }[c];
    if (c === 'skull') {
      g.translate(6, 6); g.scale(52 / 512, 52 / 512);
      const path = new Path2D(GAME_ICONS.skull);
      g.shadowColor = '#000000e0'; g.shadowBlur = 5; g.shadowOffsetY = 1; g.fillStyle = colour; g.fill(path); g.fill(path);
    } else {
      g.font = `${level > 9 ? 40 : 46}px "Questfall Figures", "Marcellus", serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
      g.shadowColor = '#000000e8'; g.shadowBlur = 6; g.shadowOffsetY = 1.5;
      g.fillStyle = colour; g.fillText(String(level), 32, 34); g.fillText(String(level), 32, 34);
    }
    tex = baked(cv); tex.colorSpace = THREE.SRGBColorSpace;
    this.tags.set(key, tex);
    return tex;
  }

  /** Point the guide arrow at the objective, from the edge of the screen on its side (clear of the bars at the top and
   *  the buttons at the bottom); hidden when the target's in view or you're close. */
  /** `goal`: the target (the arrow hides once it's near or on screen) and the point down the way there to point at. */
  pointTo(goal: { at: { x: number; z: number }; target: { x: number; z: number } } | null, dead: boolean) {
    const p = this.player.root.position, el = this.arrow;
    const hide = () => { if (!el.hidden) el.hidden = true; };
    if (!goal || dead || Math.hypot(goal.target.x - p.x, goal.target.z - p.z) < 12) return hide();
    const at = goal.at, d = Math.max(0.1, Math.hypot(at.x - p.x, at.z - p.z));
    const { clientWidth: w, clientHeight: h } = this.box;
    const screen = (x: number, z: number) => { const v = new THREE.Vector3(x, 1 + heightAt(x, z), z).project(this.camera); return { x: (v.x + 1) / 2 * w, y: (1 - v.y) / 2 * h, behind: v.z > 1 }; };
    const me = screen(p.x, p.z), there = screen(goal.target.x, goal.target.z);
    const box = { l: GUIDE.side, r: w - GUIDE.side, t: GUIDE.top, b: h - GUIDE.bottom };
    if (!there.behind && there.x > box.l && there.x < box.r && there.y > box.t && there.y < box.b) return hide();
    // From you towards it, out to the edge of that box. The way on screen comes from a point a few metres from you
    // towards it (always in view: the target itself can be past the camera's far plane, which flips its projection).
    const k0 = 4 / d, toward = screen(p.x + (at.x - p.x) * k0, p.z + (at.z - p.z) * k0);
    let dx = toward.x - me.x, dy = toward.y - me.y;
    const len = Math.hypot(dx, dy) || 1; dx /= len; dy /= len;
    const ox = Math.min(box.r, Math.max(box.l, me.x)), oy = Math.min(box.b, Math.max(box.t, me.y));
    const tx = dx > 0 ? (box.r - ox) / dx : dx < 0 ? (box.l - ox) / dx : Infinity;
    const ty = dy > 0 ? (box.b - oy) / dy : dy < 0 ? (box.t - oy) / dy : Infinity;
    const k = Math.min(tx, ty), bob = Math.sin(this.time * 5) * 4;
    el.hidden = false;
    el.style.transform = `translate(${ox + dx * (k + bob)}px, ${oy + dy * (k + bob)}px) rotate(${Math.atan2(dy, dx)}rad)`;
  }

  /** The quests' golden arrow head (Steve 2026-12-19): on the screen, round him on the side the way to the
   *  nearest objective leaves (`way`: from questWay), pointing along it and nudging that way; gone when there's none,
   *  he's there, or he's flying. (Drawn in the world it showed only its edge, or hid behind him, as the camera swung.) */
  questArrow(way: { at: { x: number; z: number }; target: { x: number; z: number } } | null) {
    const p = this.player.root.position, el = this.qArrow;
    const on = !!way && Math.hypot(way.target.x - p.x, way.target.z - p.z) > QUEST_ARROW.near && this.alt < 0.05;
    if (el.hidden === on) el.hidden = !on;
    if (!on) return;
    const dx = way!.at.x - p.x, dz = way!.at.z - p.z, l = Math.hypot(dx, dz) || 1;
    const { clientWidth: w, clientHeight: h } = this.box;
    const screen = (x: number, z: number) => { const v = new THREE.Vector3(x, heightAt(x, z) + QUEST_ARROW.mid, z).project(this.camera); return { x: (v.x + 1) / 2 * w, y: (1 - v.y) / 2 * h }; };
    const me = screen(p.x, p.z), toward = screen(p.x + dx / l * 3, p.z + dz / l * 3);
    let sx = toward.x - me.x, sy = toward.y - me.y;
    const sl = Math.hypot(sx, sy) || 1; sx /= sl; sy /= sl;
    const r = QUEST_ARROW.out + Math.sin(this.time * 4) * QUEST_ARROW.nudge;
    el.style.transform = `translate(${me.x + sx * r}px, ${me.y + sy * r}px) rotate(${Math.atan2(sy, sx)}rad)`;
  }

  /** The enemies whose nameplates are up (your target's, and every one nearby unless Settings → Nameplates says
   *  target only): their little 3D bars are hidden, the plates drawn in their place. */
  private plated = new Set<number>();
  setPlated(ids: Iterable<number>) { this.plated = new Set(ids); }
  /** Where an enemy's nameplate goes on the screen (CSS pixels: the middle of its health bar), or null when there's
   *  none to show (it's gone, or off the screen). */
  plateAt(id: number | null, share = 1): { x: number; y: number } | null { // (share: how far up from its feet to there, 0.5 its middle)
    const v = id === null ? undefined : this.enemies.get(id);
    if (!v) return null;
    const p = v.bar.getWorldPosition(new THREE.Vector3()); p.y = p.y * share + heightAt(p.x, p.z); p.project(this.camera); // (the figures stand at 0: the ground's height is added in their shader)
    if (p.z > 1 || Math.abs(p.x) > 1.1 || Math.abs(p.y) > 1.1) return null;
    const c = this.box;
    return { x: (p.x + 1) / 2 * c.clientWidth, y: (1 - p.y) / 2 * c.clientHeight };
  }

  /** Where a piece of loot's name goes on the screen (CSS pixels: the middle of its foot, just over the gem), or null
   *  while it's still in the air or off the screen. */
  lootAt(id: number): { x: number; y: number } | null {
    const g = this.beams.get(id);
    if (!g) return null;
    const { x, z } = g.position, p = new THREE.Vector3(x, heightAt(x, z) + 1, z).project(this.camera);
    if (p.z > 1 || Math.abs(p.x) > 1.05 || Math.abs(p.y) > 1.05) return null;
    const c = this.box;
    return { x: (p.x + 1) / 2 * c.clientWidth, y: (1 - p.y) / 2 * c.clientHeight };
  }

  /** The mob outlined in red: your target. */
  private aimed: EnemyView | undefined;
  aim(id: number | null) {
    const v = id === null ? undefined : this.enemies.get(id);
    if (v === this.aimed) return;
    if (this.aimed) aimAt(this.aimed.fig.body, false);
    if (v) aimAt(v.fig.body, true);
    this.aimed = v;
  }

  marker(id: number | null, now: boolean) {
    const v = id === null ? undefined : this.enemies.get(id);
    this.bang.visible = !!v;
    if (!v) return;
    const top = bossTop(v.type, 0.9) ?? (isBoss(v.type) ? 4.6 : v.type === 'brute' ? 3.3 : v.type === 'giant' || v.type === 'frostgiant' ? 4.5 : 2.6);
    this.bang.position.set(v.fig.root.position.x, top + 1.05 + Math.sin(this.time * 2.4) * 0.18, v.fig.root.position.z); // (above its health bar)
    (this.bang.material as THREE.SpriteMaterial).color.setHex(now ? 0xffd040 : 0xff2a1c);
    this.bang.scale.setScalar(0.75);
  }

  private blob(r: number) {
    // A soft contact shadow right under the feet; the sun casts the real one (darker with shadows off: applyGfx).
    const m = blobMesh(r);
    m.rotation.x = -Math.PI / 2; m.position.y = 0.015;
    this.scene.add(m);
    return m;
  }

  // Resolution follows the frame rate: it starts at up to 1.25× on a phone (sharp) and steps down a quarter at a time
  // while frames run slow (to 1×, plain CSS pixels), and back up once there's been plenty of headroom for a while. On a
  // bigger screen both ends shrink so the pixel count stays a phone's (resRange).
  private ratio = resRange(innerWidth, innerHeight)[0];
  private frames = 0; private spent = 0; private calm = 0; private stuck = 0;
  /** Shadows held at Low for the session: frames ran slow even at Auto's lowest resolution. */
  private lite = false;
  private adapt(realDt: number) {
    if (realDt > 0.25) return; // (a tab switch or a stall loading something: not the steady frame rate)
    this.frames++; this.spent += realDt;
    if (this.spent < RES.every) return;
    const avg = this.spent / this.frames; this.frames = 0; this.spent = 0;
    if (GFX.res !== 'auto') return; // (a fixed resolution: Settings → Graphics)
    const was = this.ratio, cap = GFX.fps / 60; // (at a 30 fps cap, slow and fast are halved)
    const s = this.renderer.getSize(new THREE.Vector2()), [hi, lo] = resRange(s.x, s.y);
    if (avg > 1 / (RES.slow * cap)) {
      // Still slow at the lowest resolution (a weak tablet's GPU): the sun's shadows drop to Low for this session.
      if (this.ratio <= lo && !this.lite && ++this.stuck >= RES.calm) { this.lite = true; this.applyGfx(); }
      this.ratio = Math.max(lo, this.ratio - 0.25); this.calm = 0;
    }
    else if (avg < 1 / (RES.fast * cap) && ++this.calm >= RES.calm) { this.ratio = Math.min(hi, this.ratio + 0.25); this.calm = 0; }
    if (this.ratio !== was) { this.renderer.setPixelRatio(this.ratio); this.renderer.setSize(s.x, s.y, false); }
  }

  /** The pixel ratio for a `w` × `h` screen: a fixed setting (scaled down on big screens as Auto is), or Auto's kept in its range. */
  private fitRatio(w: number, h: number) {
    const [hi, lo] = resRange(w, h);
    this.ratio = GFX.res === 'auto' ? Math.min(hi, Math.max(lo, this.ratio)) : Math.min(devicePixelRatio, RES_RATIO[GFX.res] * resRange(w, h, Infinity)[0] / RES.max);
    this.renderer.setPixelRatio(this.ratio);
  }

  /** The canvas's size on the page, kept: asked of the page itself every frame, it laid the whole page out again each time. */
  readonly box = { clientWidth: innerWidth, clientHeight: innerHeight };
  private readonly boxed = new ResizeObserver(() => this.fitBox());
  private fitBox() { const c = this.renderer.domElement; this.box.clientWidth = c.clientWidth; this.box.clientHeight = c.clientHeight; }

  resize(w: number, h: number) {
    this.boxed.observe(this.renderer.domElement); this.fitBox();
    this.fitRatio(w, h);
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.eye.again();
  }

  /** Everything round the start ready to show (the scenery, the folk, the mobs in sight), so nothing pops in. */
  prepare(s: State) {
    const p = s.player.pos, near = s.enemies.filter(e => e.state !== 'dead' && Math.hypot(e.pos.x - p.x, e.pos.z - p.z) < 30);
    const mobs = Promise.all(near.map(e => requestMob(enemyModel(shapeOf(e), coatOf(e), ownName(e), e.foe)[0])));
    return Promise.all([this.world.whenReady(p.x, p.z), this.folk.loaded, Promise.race([Promise.all([mobs, this.wellKnown.whenReady(p)]), new Promise(r => setTimeout(r, 4000))]), Promise.race([critterShapes(), new Promise(r => setTimeout(r, 4000))])]).then(() => { this.fx.warm(this.renderer); this.warmer.now(); }); // (4 s at most: on a poor line he goes in, and they appear as they come)
  }

  /** What stands right round him in, or `most` ms gone by: a poor phone goes in with the last of it still coming. */
  roundIn = (s: State, most: number) => Promise.race([this.world.whenReady(s.player.pos.x, s.player.pos.z, 24), new Promise<void>(r => setTimeout(r, most))]);

  /** The world got ready while something else is on the screen (the character screen), `on` saying whether it still is: its shaders asked
   *  for all at once, which the graphics chip builds alongside, and it's drawn, unseen, only once they've had time to be. */
  async prepareBehind(s: State, on: () => boolean) {
    await this.roundIn(s, 1500);
    if (!on()) return;
    this.warmer.now();
    await new Promise(r => setTimeout(r, 1500));
    if (on()) this.render(s, s, 1, 0, 0);
  }

  /** How far you can see (1: the original view; Settings → View distance): the haze, the scenery built round you and
   *  the camera's far plane all scale with it. */
  setSight(k: number) {
    SIGHT.k = k; this.lightKey = ''; this.mist = -1;
    this.camera.far = Math.max(140, 118 * k + 30); this.camera.updateProjectionMatrix();
    const fog = this.scene.fog as THREE.Fog; fog.near = 48 * k; fog.far = 100 * k;
    this.world.refresh();
  }

  /** The camera and the haze, moved a little as you pinch: the light and all else as they are; the scenery follows a few pieces a frame. */
  pinchTo(zoom: number, k: number) {
    this.zoom = zoom; const r = k / SIGHT.k, fog = this.scene.fog as THREE.Fog; if (r === 1) return;
    SIGHT.k = k; this.haze.near *= r; this.haze.far *= r; fog.near = this.haze.near; fog.far = this.haze.far; this.mist = -1; // (past the edge in the air, put back on it as it's drawn)
    this.camera.far = Math.max(140, 118 * k + 30); this.camera.updateProjectionMatrix();
  }

  /** The models this zone's mobs are drawn with fetched ahead of meeting them, and those of zones left behind let go, this
   *  one's and the last one's kept (you may fly back). */
  private stock(s: State) {
    const seed = s.worldSeed, here = mobModels(zone(seed), s.player.pos);
    requestAhead(here); this.warmer.expect(here);
    if (this.stocked.seed !== seed) this.stocked = { seed, here, last: this.stocked.here };
    setTimeout(() => {
      if (this.worldSeed !== seed) return;
      letGo([...here, ...peopleModels(seed), ...this.stocked.last, ...this.ahead ? mobModels(zone(this.ahead.seed)) : [], ...s.enemies.map(e => enemyModel(shapeOf(e), coatOf(e), ownName(e), e.foe)[0])]);
      letGoProps(new Set([...this.world.kinds, ...this.ahead?.world?.kinds ?? [], ...this.nodes.kinds, ...THROWN, 'chest']));
    }, 3000); // (once what's on the screen has settled)
  }
  private warmer!: Warmer;
  private stocked = { seed: 0, here: [] as ModelKey[], last: [] as ModelKey[] };
  /** Into another zone (or the same one afresh). `shift`: flown over the edge without a break,
   *  this far (m): the camera moves on with him, turned as it was. */
  reset(s: State, shift?: Vec) {
    // Each zone has its own map: rebuild the world when the seed changes (or take the one built ahead).
    if (s.worldSeed !== this.worldSeed) {
      this.scene.remove(this.world.group); this.world.dispose();
      setTerrain(this.renderer, s.worldSeed, zone(s.worldSeed)); // (only the hills' map and phases change: no shader is built again)
      const ready = this.ahead?.seed === s.worldSeed ? this.ahead.world : null;
      this.world = ready ?? new WorldView(this.scene, s.worldSeed);
      if (ready) this.scene.add(ready.group);
      else this.ahead?.world?.dispose();
      this.ahead = null;
      this.worldSeed = s.worldSeed;
      this.folk.reset(zone(s.worldSeed)); this.wellKnown.reset(s.worldSeed);
    }
    for (const v of this.enemies.values()) this.removeEnemy(v);
    this.enemies.clear(); this.fx.ripples.clear(); this.prints.clear();
    for (const b of this.bodies) this.dropBody(b);
    this.bodies = [];
    this.cheer = false; this.dead = false; this.act = null; this.storm = 0;
    for (const o of this.shots.values()) this.scene.remove(o);
    this.shots.clear();
    for (const g of this.beams.values()) this.scene.remove(g);
    this.beams.clear();
    for (const c of this.comets) this.scene.remove(c.head);
    for (const g of this.glows) this.scene.remove(g.s);
    this.comets = []; this.glows = [];
    this.stock(s);
    this.buildCaveBits(s);
    this.camPos.set(s.player.pos.x, 0, s.player.pos.z);
    if (shift) { this.lastCam.x += shift.x; this.lastCam.z += shift.z; if (this.lastStep) { this.lastStep.x += shift.x; this.lastStep.z += shift.z; } return; } // (on without a break: flying on, the camera as it was)
    loop(this.player, 'Idle', 0);
    // The camera straight round behind him, the way he faces (landing in a zone: at the settlement's gate).
    if (this.cameraMode === 'behind') { this.camYaw = this.heading = s.player.facing; this.yawVel = 0; this.turning = false; this.offT = 0; }
    this.lastCam.set(s.player.pos.x, 0, s.player.pos.z);
  }

  /** Get the zone ahead ready a little at a time while you fly on or cast (its layout, its hills, its ground, then the
   *  scenery round where you'll come in, and the models along the way), so going over is only a swap. */
  private prepareAhead(seed: number, at: () => Vec[]) {
    if (this.ahead?.seed === seed || seed === this.worldSeed) return;
    if (this.ahead?.world) this.ahead.world.dispose();
    const mine = { seed, world: null as WorldView | null, at: [] as Vec[] };
    this.ahead = mine;
    const live = () => this.ahead === mine;
    const later = (fn: () => void) => setTimeout(() => { if (live()) fn(); }, 30);
    later(() => {
      const z = zone(seed); // (laid out)
      later(() => {
        prepareTerrain(seed, z); // (its hills)
        later(() => {
          mine.at = at();
          const w = withTerrain(seed, () => new WorldView(this.scene, seed, true)), steps = w.layGround();
          this.scene.remove(w.group);
          // (Its ground, on its own hills, a step at a time, a frame or two between: all at once it stopped the game for a moment.)
          const on = () => setTimeout(() => {
            if (!live()) { w.dispose(); return; }
            if (!withTerrain(seed, () => steps.next()).done) { on(); return; }
            const [first, ...rest] = mine.at;
            if (first) w.update(first.x, first.z); // (the scenery round where you'll come in)
            mine.world = w; this.warmer.later(w.group);
            later(() => {
              // (The models of what stands along the rest of the way, loaded now so it builds at once.)
              const kinds = new Set<string>();
              for (const p of rest) for (let i = -6; i <= 6; i += 2) for (let j = -6; j <= 6; j += 2) for (const q of cellProps(seed, Math.floor(p.x / CELL) + i, Math.floor(p.z / CELL) + j)) if (!q.kind.startsWith('_')) kinds.add(q.kind);
              for (const k of kinds) readyProp(k);
              { const mobs = mobModels(z, first); requestAhead(mobs); this.warmer.expect(mobs); } // (and its mobs', the nearest first)
            });
          }, 30);
          on();
        });
      });
    });
  }

  /** What's ahead, each frame: the zone the gryphon's bound for, or the one the Hearthstone's taking you to while it's
   *  cast (Steve 2026-12-24: "Players do a quest and hearth away as it's quicker"). */
  private lookAhead(s: State) {
    const f = s.player.flight;
    if (f) {
      if (f.leg !== 0) return;
      const seed = flightSeed(s, f);
      this.prepareAhead(seed, () => {
        const w = inbound(zone(seed), flightBearing(s, f)), L = Math.hypot(w.end.x - w.from.x, w.end.z - w.from.z), pts: Vec[] = [];
        for (let d = 0; d <= L; d += 40) pts.push({ x: w.from.x + (w.end.x - w.from.x) * d / L, z: w.from.z + (w.end.z - w.from.z) * d / L });
        return pts;
      });
      return;
    }
    if (s.player.hearthT > 0) { const seed = zoneSeed(s.townSeed, homeOf(s)); this.prepareAhead(seed, () => [hearthSpot(s)]); }
  }

  /** How thick the mist is: in the air out past the zone's edge, the clouds the gryphon flies through between zones. */
  private mistAt(s: State, px: number, pz: number) {
    const z = zone(s.worldSeed), smooth = (a: number, b: number, v: number) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
    if (s.player.flight) {
      const r = zoneRect(z), out = Math.max(r.x0 - px, px - r.x1, r.z0 - pz, pz - r.z1);
      return smooth(-60, FLIGHT.past * 0.6, out);
    }
    return 0;
  }

  /** A dead mob the engine is done with: only its figure stays, lying where it landed. */
  private layBody(v: EnemyView, px: number, pz: number) {
    const { fig } = v, p = fig.root.position;
    if (v.last !== 'dead' || !fig.actions[CLIPS[v.type].death] || Math.hypot(p.x - px, p.z - pz) > BODIES.far) { this.removeEnemy(v); return; }
    this.scene.remove(v.shadow, v.zone);
    if (v.nova) this.scene.remove(v.nova.ring);
    if (v.sparkle) this.scene.remove(v.sparkle);
    fig.root.remove(v.stars, v.bar);
    flash(fig, 0);
    fig.mixer.update(10); // (to the end of its fall, if that was off the screen)
    if (v.gait) fig.body.position.y = v.footing + v.gait[v.death === 'UAL_Death' ? 'lie2' : 'lie'] * fig.tall;
    p.y = ALOFT.has(v.type) ? 0 : -sunk(p.x, p.z, fig.tall * (fig.body.userData.grown as number), true); fig.root.rotation.x = 0; fig.root.visible = true;
    rest(fig.root);
    this.bodies.push({ fig, slot: v.slot, sinking: false, blaze: v.blaze });
  }

  /** The bodies lying about: the oldest over the cap sink away, and those far behind are let go. */
  private drawBodies(px: number, pz: number, dt: number) {
    let over = this.bodies.filter(b => !b.sinking).length - BODIES.most;
    this.bodies = this.bodies.filter(b => {
      const r = b.fig.root, p = r.position;
      if (!b.sinking && over > 0) { b.sinking = true; over--; }
      if (b.sinking) { p.y -= dt * BODIES.sink; THREE.Object3D.prototype.updateMatrixWorld.call(r, true); }
      if (b.blaze && r.visible) blaze({ fig: b.fig, speed: 0, blaze: b.blaze });
      if (p.y > -BODIES.gone && Math.hypot(p.x - px, p.z - pz) < BODIES.far) return true;
      this.dropBody(b); return false;
    });
  }
  private dropBody(b: Body) {
    this.scene.remove(b.fig.root);
    freeFigure(b.fig.root);
  }

  private removeEnemy(v: EnemyView) {
    this.scene.remove(v.fig.root, v.shadow, v.zone); freeFigure(v.fig.root);
    v.zone.traverse(o => (o as THREE.Mesh).geometry?.dispose());
    if (v.nova) this.scene.remove(v.nova.ring);
    if (v.sparkle) this.scene.remove(v.sparkle);
  }

  private addEnemy(e: Enemy): EnemyView {
    const shape = shapeOf(e), fig = enemyFigure(shape, coatOf(e), e.rival, e.level, ownName(e), e.foe);
    if (e.lead) fig.body.scale.multiplyScalar(LEADER.size); // (a pack's leader)
    if (e.rare) fig.body.scale.multiplyScalar(RARE.size); // (a rare elite: drawn bigger)
    if (e.named) fig.body.scale.multiplyScalar(WANTED.size); // (a named villain: a little bigger)
    const size = foeSize(e); fig.body.scale.multiplyScalar(size); // (one of a raid's fight: a champion as big as any boss of his people)
    fig.body.userData.grown = size * (e.rare ? RARE.size : e.lead ? LEADER.size : 1) * (e.named ? WANTED.size : 1);
    if (TORCHBEARERS.has(e.type) && e.id % 3 === 0) this.torchIn(fig); // (the outlaws: one in three carries a torch)
    const lit = () => { markMob(fig.materials); }; // (lit apart from the world, so it stands out from it: gfx.ts STANDOUT)
    if (fig.body.visible) lit(); else fig.redressed = lit; // (somebody still being dressed: costume.ts)
    this.scene.add(fig.root);
    const d = ENEMIES[e.type];
    // The strike zone: a faint wedge showing where the hit will land, filling up as the wind-up runs.
    const sector = (opacity: number) => {
      const g = flatDisc(d.reach + 0.45, -d.arc / 2, d.arc).rotateY(-Math.PI / 2);
      return new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: 0xff3020, opacity, ...ON_GROUND.mat }));
    };
    const zone = new THREE.Group();
    zone.add(sector(0.18));
    const zoneFill = sector(0.4);
    zone.add(zoneFill);
    zone.position.y = ON_GROUND.y; zone.visible = false;
    this.scene.add(zone);
    // Dizzy stars for stunned and staggered enemies.
    const stars = new THREE.Group();
    for (let k = 0; k < 3; k++) {
      const st = new THREE.Mesh(STAR_GEO, STAR_MAT);
      st.position.set(Math.cos(k * 2.09) * 0.32, 0, Math.sin(k * 2.09) * 0.32);
      stars.add(st);
    }
    stars.visible = false;
    fig.root.add(stars);
    stars.position.y = bossTop(e.type) ?? (isBoss(e.type) ? 3.7 : e.type === 'brute' ? 2.4 : e.type === 'giant' || e.type === 'frostgiant' ? 3.9 : 1.9);
    // A health bar, with its level to the left (coloured as WoW does by how it compares with yours; a skull for 10+
    // above), shown while it's up.
    const bar = new THREE.Group();
    // Thin and dark-framed, in a deep red.
    // (Drawn in the transparent pass, after the ground: the areas' floors fade at their edges, so they're drawn there too
    // and would cover an opaque bar.)
    const bg = new THREE.Mesh(BAR_GEO, new THREE.MeshBasicMaterial({ color: 0x080506, depthTest: false, depthWrite: false, transparent: true }));
    const barFill = new THREE.Mesh(FILL_GEO, new THREE.MeshBasicMaterial({ color: 0xb02a1c, depthTest: false, depthWrite: false, transparent: true }));
    barFill.position.set(-0.38, 0, 0.001);
    bg.renderOrder = 10; barFill.renderOrder = 11;
    const lvl = new THREE.Mesh(this.lvlGeo, new THREE.MeshBasicMaterial({ transparent: true, depthTest: false, depthWrite: false }));
    lvl.position.set(-0.4 - LEVEL_TAG / 2, 0, 0.002); lvl.renderOrder = 12;
    const quest = new THREE.Mesh(this.lvlGeo, this.questMat);
    quest.scale.setScalar(0.8); quest.position.set(-0.4 - LEVEL_TAG * 1.25, 0, 0.002); quest.renderOrder = 12; quest.visible = false;
    // The debuffs (Rend, Sunder Armor): icons in a row on the bar's top edge while they last, in the order they went on.
    const debuffs = Array.from({ length: DEBUFFS_SHOWN }, () => {
      const m = new THREE.Mesh(this.lvlGeo, this.debuffMat(ownMove(this.cls, 'rend')));
      m.scale.setScalar(0.85); m.position.set(0.3, LEVEL_TAG * 0.62, 0.003); m.renderOrder = 12; m.visible = false;
      return m;
    });
    bar.add(bg, barFill, lvl, quest, ...debuffs);
    bar.position.y = stars.position.y + 0.25;
    bar.visible = false;
    fig.root.add(bar);
    const slot = e.camp && e.slot !== undefined ? `${e.camp}|${e.slot}` : null;
    if (slot) for (const b of this.bodies) if (b.slot === slot) b.sinking = true; // (it's back: its old body goes)
    fig.root.rotation.order = 'YXZ'; // (so a thrown one leans back whichever way it faces)
    const [mk, mh] = enemyModel(shape, coatOf(e), ownName(e), e.foe), k = Math.min(2.6, Math.max(0.7, (mh ?? heightOf(mk) ?? 1.9) * (fig.body.userData.grown as number) / 1.9));
    const v: EnemyView = { id: e.id, wide: d.radius, sunk: 0, k, slot, fig, type: shape, shadow: this.blob(d.radius * 1.3), zone, zoneFill, stars, bar, barFill, flashT: 0, animDt: 0, last: '', lastPos: new THREE.Vector2(e.pos.x, e.pos.z), deadT: 0, spawnT: 0, lain: false, lvl, lvlKey: '', quest, debuffs, order: [],
      // (Half of each kind stand about in the library's idle and half in their own, and half fall its way: by id, so a
      // mob keeps its ways while in sight.)
      idle: CLIPS[shape].idle === 'Idle' && e.id % 2 ? has(fig, 'UAL_Idle', 'Idle') : CLIPS[shape].idle,
      death: (e.id >> 1) % 2 ? has(fig, 'UAL_Death', CLIPS[shape].death) : CLIPS[shape].death, blows: 0, hits: 0, atk: null, gait: gaitOf(shape), pace: 0, lift: 0, footing: fig.body.position.y, roarT: 9, blaze: burning(fig, e.rare) };
    this.enemies.set(e.id, v);
    return v;
  }

  /** Draw a frame between two ticks. `dt` is animation time (0 during hit-stop). */
  render(prev: State, cur: State, alpha: number, dt: number, realDt: number) {
    this.time += dt; this.frameN++;
    const p0 = prev.player, p1 = cur.player;
    // Through a cave mouth: no sliding across the gap, and the camera jumps with you.
    const jump = Math.hypot(p1.pos.x - p0.pos.x, p1.pos.z - p0.pos.z) > 8;
    const px = jump ? p1.pos.x : lerp(p0.pos.x, p1.pos.x, alpha), pz = jump ? p1.pos.z : lerp(p0.pos.z, p1.pos.z, alpha);
    if (jump || Math.hypot(this.camPos.x - px, this.camPos.z - pz) > 30) this.camPos.set(px, 0, pz);
    this.caveMode(lightOf(cur.worldSeed), cur.worldSeed);
    { // (The mist past the edge in the air: thicker and paler, its ends eased.)
      const m = this.mistAt(cur, px, pz);
      if (Math.abs(m - this.mist) > 0.004) {
        this.mist = m;
        const fog = this.scene.fog as THREE.Fog;
        const to = View.CLOUDS;
        fog.near = this.haze.near + (to.near - this.haze.near) * m; fog.far = this.haze.far + (to.far - this.haze.far) * m;
        fog.color.copy(this.haze.colour).lerp(View.CLOUD, 0.55 * m);
      }
    }
    this.lookAhead(cur); this.warmer.step(dt);
    // (On the gryphon: up and away from the flight master, level in the air, and down by the next.)
    { const f = p1.flight, smooth = (t: number) => { const u = Math.max(0, Math.min(1, t)); return u * u * (3 - 2 * u); };
      const goal = f ? FLIGHT.alt * smooth(f.leg === 0 ? f.d / FLIGHT.climb : Math.hypot(f.end.x - f.from.x, f.end.z - f.from.z) / FLIGHT.climb - f.d / FLIGHT.climb) : 0;
      this.alt += (goal - this.alt) * (1 - Math.exp(-realDt * 6)); if (!f && this.alt < 0.02) this.alt = 0; }
    this.drawCave(px, pz, realDt); decksNear(px, pz);
    // (Wading: down in the water, deeper in the middle; all but afloat once he's fallen.)
    const wet = this.alt < 0.5 ? wetAt(px, pz) : 0, down = wet ? sunk(px, pz, this.player.tall + (p1.mounted ? 0.8 : 0), cur.phase === 'dead') : 0;
    this.sink = cur.phase === 'dead' ? this.sink + (down - this.sink) * Math.min(1, dt * 3) : down;
    const packed = p1.action.kind === 'rocket' ? Math.sin(Math.PI * Math.min(1, p1.action.t / p1.action.dur)) : 0; // (over the drop by rocket pack, its fire under him)
    this.player.root.position.set(px, this.alt - this.sink + this.fx.dings.lift + packed * GUNSHIP.high, pz);
    if (packed) this.fx.sparksAt(new THREE.Vector3(px, packed * GUNSHIP.high + 0.7, pz), DOWN, 2, 0xffa040);
    if (wet > 0.02) this.fx.ripples.wade('you', px, pz, p1.mounted ? 0.75 : 0.42, wet, dt, inTar(px, pz));
    else if (this.alt < 0.1 && cur.phase === 'fight' && !this.ghosted && !onDeck(px, pz)) { const f = p1.mounted ? this.steed?.kind.foot ?? 'hoof' : ''; this.prints.walk('you', px, pz, f ? f === 'paw' ? PAW : HOOF : BOOT, f ? 0.42 : 0.36, f ? 0.55 : 0.3); }
    this.drawShield(p1.shield ?? 0, px, pz, realDt);
    this.player.root.rotation.y = lerpAngle(p0.facing, p1.facing, alpha);
    this.playerShadow.position.set(px, 0.06, pz);
    // Footsteps: one every 1.4 m walked (not while charging).
    if (this.lastStep) {
      const d = Math.hypot(px - this.lastStep.x, pz - this.lastStep.z);
      if (d > 3) this.lastStep = { x: px, z: pz, walked: 0 }; // a teleport or a new run
      else if (p1.action.kind !== 'charge') {
        this.lastStep.walked += d; this.lastStep.x = px; this.lastStep.z = pz;
        if (this.lastStep.walked > (p1.mounted ? 1.1 : 1.4) && cur.phase === 'fight') { this.lastStep.walked = 0; const k = zoneKind(cur.worldSeed), deck = onDeck(px, pz), g = deck ? 'town' : stepOf(k, cur.place); if (!deck) this.heelDust(g, px, pz, p1.mounted, wet); if (wet > 0.3) { sfx.wade(p1.mounted); if (!inTar(px, pz)) this.fx.drops(px, pz, p1.mounted ? 0.6 : 0.35, p1.mounted ? 7 : 4); } else if (p1.mounted) sfx.ridden(g, this.steed?.kind.foot ?? 'hoof'); else sfx.step(g, scapeOf(k, cur.place).echo); }
      } else { this.lastStep.x = px; this.lastStep.z = pz; }
    } else this.lastStep = { x: px, z: pz, walked: 0 };
    this.ghostly(cur); this.healers.update(cur.phase === 'ghost' ? healersIn(zone(cur.worldSeed), cur.worldSeed, cur.rift?.on ? cur.rift.at : undefined) : null, dt); this.playerShadow.visible = !this.ghosted && wet < SHADE_WET;
    this.lastDt = dt; this.animatePlayer(cur);
    if (this.twist?.fig !== this.player) { this.twist = new Twist(this.player); this.sheath = new Sheath(this.player); this.grip = new Grip(this.player.body); this.castHand = new CastHand(this.player.body); }
    this.twist.before(); this.grip!.before(); this.castHand!.before(); this.player.mixer.update(dt); this.twist.after(this.aside(cur), dt);
    { // (Weight, and blows given way to: on the beast's body in a form.)
      const own = this.form?.fig.body ?? this.player.body, face = this.player.root.rotation.y, up = p1.mounted || p1.flight || cur.phase === 'dead';
      if (up) { this.lean.rest(); this.gave = null; } else this.lean.step(p1.vel.x, p1.vel.z, dt);
      if (!own.rotation.y) { tip(own, this.lean.x, this.lean.z, face); if (this.gave && !give(this.gave, own, this.player.root, face, 1, dt)) this.gave = null; } else this.gave = null;
    }
    if (!this.form && cur.phase === 'fight') this.sheath!.step(!p1.mounted && !p1.flight && p1.hearthT <= 0 && (p1.auto && p1.target !== null || p1.calm < 1), p1.action.kind !== 'none' || !!this.gave || this.shotAt >= 0 && this.shotAt < 0.6 || !!this.act && this.act.t < 0.5, dt);
    if (CAPES.on) {
      if (!this.cloaks.has(this.player)) { this.cloaks.add(this.player); ownCape(this.player); }
      blowCloak(this.player, px, pz, this.player.root.rotation.y, dt, cur.phase === 'dead');
    }
    if (this.alt < 0.5 && !this.ghosted) { const go = dt > 0 ? 1 / dt : 0; tread(px, pz, p1.mounted ? 0.95 : 0.7, (px - this.trod.x) * go, (pz - this.trod.z) * go, dt); } this.trod = { x: px, z: pz };
    if (this.steed?.fig.root.visible) { this.steed.fig.mixer.update(dt); sit(this.steed, this.player, this.player.root); }
    if (this.shotAt >= 0) this.shotAt += dt;
    if (this.act) this.act.t += dt;
    this.storm = Math.max(0, this.storm - dt);
    const tr = cur.trap; this.trapMesh.visible = !!tr; if (tr) { this.trapMesh.position.set(tr.x, 0.06, tr.z); this.trapMesh.rotation.y += dt * 0.6; }
    this.grip!.after(cur.style === 'two' && !this.form && !p1.mounted && cur.phase === 'fight' && this.sheath!.drawn && BOTH.test((this.player.upper ?? this.player.current)?.getClip().name ?? ''), dt);
    this.castHand!.after((this.player.upper ?? this.player.current)?.getClip().name === 'Cast_Hand' ? cur.player.action.kind === 'channel' ? Math.min(cur.player.action.t, HELD) : this.act?.t ?? -1 : -1, dt);
    this.you.at.x = px; this.you.at.z = pz; this.you.mounted = !!p1.mounted; this.you.level = cur.level;
    this.you.rain = this.weather.raining(cur.worldSeed); this.folk.update(dt, this.you, this.time); this.wellKnown.update(dt, this.you.at);
    this.things.sync(cur, this.time);
    this.chests.sync(cur, this.time, dt);
    this.nodes.sync(cur, this.time, dt);
    this.usable.update(this.time, px, pz);
    // The swoosh follows the blade from just before the hit through the follow-through (the Warrior's sword only).
    const a = p1.action;
    const swinging = this.form || a.kind === 'swing' && a.with === 'heroic' && this.cls === 'paladin' ? false : a.kind === 'swing' ? a.t > SWING.windup * 0.4 && a.t < SWING.windup + SWING.recover * 0.5
      : a.kind === 'ability' ? a.t > STRIKE.windup * 0.4 && a.t < STRIKE.windup + STRIKE.recover * 0.5
      : a.kind === 'clap' ? a.t > THUNDERCLAP.windup * 0.4 && a.t < THUNDERCLAP.windup + 0.08 : false;
    this.trail.update(realDt, swinging, a.kind === 'ability' || a.kind === 'clap' ? 1 : a.kind === 'swing' && a.with !== 'auto' ? 0.6 : 0,
      a.kind === 'swing' && a.with !== 'auto' ? this.cls === 'paladin' ? 0xffb830 : this.cls !== 'knight' ? 0xd0dcf0 : a.with === 'heroic' ? 0xff2a18 : 0x3cff70 : null); // (Heroic Strike red, Cleave green; the Paladin's gold, the Rogue's steel)
    this.drawLoot(cur, realDt);
    this.drawHearth(px, pz, realDt);
    this.drawShots(prev, cur, alpha, realDt);
    this.playerFlash = Math.max(0, this.playerFlash - realDt);
    { const d = this.fx.dings, red = this.playerFlash > 0; flash(this.player, red ? 0.9 : d.shine, red ? 0xff2020 : d.colour); } // (hurt, red; a ding's light on them)

    if (this.act && this.cls !== 'archer' && this.player.root.visible) { const o = this.palm ??= this.player.body.getObjectByName('handslotl'); if (o) { this.looks.held = this.castHand!.out ? o.getWorldPosition(PALM) : null; this.looks.palm(this.act.id, cur.player.action.kind === 'channel' ? Math.min(this.act.t, 0.2) : this.act.t, o.getWorldPosition(PALM)); } } else this.looks.held = null;
    this.looks.begin(); this.looks.aura(cur, px, pz, realDt);
    this.drawPet(prev, cur, alpha, dt, realDt); this.drawPads(cur); this.drawDream(cur, dt);
    this.companion.update(this.companionOut, cur, px, pz, dt);
    this.rivalAhead(cur);
    if (this.gasMesh?.visible && !this.enemies.get(this.gasBy)?.ways?.now) this.gasMesh.visible = false; // (its giant gone, or set upon)
    const seen = new Set<number>(), wanted = questWanted(cur);
    setFlight(zone(cur.worldSeed).kind);
    this.diablo = !!cur.diablo;
    const before = new Map(prev.enemies.map(e => [e.id, e]));
    // (Diablo mode's crowds: past CROWD.from in sight, those with nothing to do just now are drawn afresh every second frame, or third.)
    let about = 0; if (this.diablo) for (const v of this.enemies.values()) if (v.fig.root.visible && !v.dead) about++;
    const crowd = about > CROWD.many ? 3 : about > CROWD.from ? 2 : 1;
    for (const e of cur.enemies) {
      seen.add(e.id);
      const was = this.enemies.get(e.id), shape = shapeOf(e);
      if (was && was.type !== shape && enemyReady(shape, coatOf(e), undefined, e.foe)) { this.removeEnemy(was); this.enemies.delete(e.id); this.fx.ring(new THREE.Vector3(e.pos.x, 0.06, e.pos.z), 1.4, 0xff9a40, 0.4, 0.6, 0.3); } // (a rival Druid shifting)
      const v = this.enemies.get(e.id) ?? (enemyReady(shape, coatOf(e), ownName(e), e.foe) ? this.addEnemy(e) : null);
      if (!v) continue; // (its model still on its way: drawn once it's in)
      const e0 = before.get(e.id) ?? e;
      const x = lerp(e0.pos.x, e.pos.x, alpha), z = lerp(e0.pos.z, e.pos.z, alpha);
      v.fig.root.position.set(x, 0, z);
      v.fig.root.rotation.y = lerpAngle(e0.facing, e.facing, alpha);
      v.shadow.position.set(x, 0.06, z);
      this.animateEnemy(v, e, x, z, dt);
      if (e.rival) this.drawRival(v, e, cur);
      v.dead = e.state === 'dead' || e.state === 'lying'; v.fights = !v.dead && e.state !== 'idle' && e.state !== 'home' && e.state !== 'spawn';
      if (e.thrown) this.fling(v, e.thrown, e0.state === 'dead' ? lerp(e0.t, e.t, alpha) : 0, x, z);
      this.wading(v, x, z, dt);
      if (v.jolt) this.joltOf(v, v.jolt, dt);
      if (v.gave && (v.dead || !give(v.gave, v.fig.body, v.fig.root, v.fig.root.rotation.y, v.k, dt))) v.gave = undefined;
      { const t = v.trod ??= { x, z, going: 0 }; if (dt > 0) { // (the grass bends the way it goes: tread.ts)
        const gx = (x - t.x) / dt, gz = (z - t.z) / dt; t.going = Math.hypot(gx, gz); t.x = x; t.z = z;
        if (!v.dead && t.going > 0.4 && !ALOFT.has(v.type)) tread(x, z, Math.min(1.3, 0.35 * v.k + 0.2), gx, gz, dt);
      } }
      // (Far off, a mob's animation is stepped every second or fourth frame, with the time saved up, so the many more in
      // sight since the view went further cost little: at that size nobody sees the difference.)
      v.animDt += dt;
      const far = Math.hypot(x - this.camera.position.x, z - this.camera.position.z), idler = crowd > 1 && (e.state === 'idle' || e.state === 'chase' || e.state === 'home') && v.flashT <= 0 && !v.jolt && v !== this.aimed, off = Math.max(1, this.away * 0.7) /* (zoomed out past 70%, the camera's no nearer than 47 m to anyone) */, every = Math.max(far > 75 * off ? 4 : far > 45 * off ? 2 : 1, idler ? crowd : 1);
      if (idler && !v.holds) { holds(v.fig.root); v.holds = true; }
      v.fig.root.userData.held = idler && v.fig.root.visible && (this.frameN + e.id) % every !== 0;
      if (v.fig.root.visible && (this.frameN + e.id) % every === 0) {
        if (v.graze === undefined) v.graze = grazes(v.type) && e.state === 'idle' && v.animDt > 0 ? grazing(v.fig, v.type, e.id) : undefined;
        if (v.ways) unpose(v.ways);
        if (v.graze) ungraze(v.graze);
        v.fig.mixer.update(v.animDt);
        if (v.graze) { let you = Math.atan2(px - x, pz - z) - v.fig.root.rotation.y; you -= Math.round(you / (Math.PI * 2)) * Math.PI * 2; graze(v.graze, v.animDt, e.state === 'idle' && v.trod!.going < 0.3 && !busy(v.ways), cur.phase === 'fight' ? Math.hypot(px - x, pz - z) : 99, you); }
        this.habit(v, e, cur, x, z, px, pz);
        v.animDt = 0;
      } // (off the screen, not at all: caught up as it comes on, below)
      if (v.blaze && v.fig.root.visible) blaze({ fig: v.fig, speed: e.state === 'dead' ? 0 : v.pace, blaze: v.blaze });
      v.flashT = Math.max(0, v.flashT - realDt);
      if (v.fig.root.visible) this.looks.wears(e, x, z, v.k, this.cls, realDt);
      const chilled = e.slow > 0 && e.state !== 'dead' && CHILLS.has(this.cls);
      const shine = e.state === 'dead' && v.flashT <= 0 && (!!e.loot?.length || !!e.items?.length) && v.deadT >= 0.6; // (a body with loot in it glows, pulsing)
      flash(v.fig, v.flashT > 0 ? 0.55 : shine ? 0.32 + Math.sin(this.time * 3.5) * 0.14 : e.state === 'staggered' ? 0.25 + Math.sin(this.time * 18) * 0.15 : chilled ? 0.22 : 0, shine ? this.lootColour(e) : e.state === 'staggered' && v.flashT <= 0 ? 0xffd040 : chilled && v.flashT <= 0 ? 0x3090ff : 0xffffff);
      v.tappable = !(e.rival?.cls === 'rogue' && e.state === 'idle') && e.state !== 'dead' && e.state !== 'lying' && e.state !== 'spawn';
      v.bar.visible = !(e.rival?.cls === 'rogue' && e.state === 'idle') && e.state !== 'dead' && e.state !== 'lying' && !this.plated.has(e.id) && !(this.diablo && e.hp >= e.maxHp && !e.lead && !e.rare && !e.named && !isBoss(e.type)); // (in Diablo mode's crowds, only the hurt and the great) (those with a nameplate show it instead: plateAt)
      v.barFill.scale.x = Math.max(0.001, e.hp / e.maxHp);
      // Debuffs on: added to the end of the row as they go on, dropped as they wear off.
      const left = new Map<Debuff, number>([['rend', e.poison ? 0 : e.bleed], ['sunder', e.sunderT], ['sting', e.poison ? e.bleed : 0], ['mark', e.markT ?? 0]]), had = v.had;
      for (const d of e.dots ?? []) left.set(d.id, d.n);
      v.order = v.order.filter(id => (left.get(id) ?? 0) > 0);
      for (const [id, n] of left) if (n > 0) {
        if (!v.order.includes(id)) v.order.push(id);
        // (Sunder and the mark come again with every blow, so only their first pops.)
        const was = had?.get(id) ?? 0;
        if (had && e.state !== 'dead' && (was <= 0 || (n > was && id !== 'sunder' && id !== 'mark'))) this.gone.push({ id: e.id, debuff: id });
      }
      v.had = left;
      v.debuffs.forEach((m, k) => { const id = v.order[k]; m.visible = !!id; if (id) { m.material = this.debuffMat(ownMove(this.cls, id)); m.position.x = 0.3 + k * LEVEL_TAG * 0.9; } });
      v.quest.visible = questMob(cur, e, wanted); // one the quest needs (or the Chieftain, while he's up)
      const c = con(e.level, cur.level), key = `${e.level}|${c}`;
      if (key !== v.lvlKey) { v.lvlKey = key; (v.lvl.material as THREE.MeshBasicMaterial).map = this.levelTag(e.level, c); (v.lvl.material as THREE.MeshBasicMaterial).needsUpdate = true; }
      v.bar.quaternion.copy(this.camera.quaternion);
      v.bar.quaternion.premultiply(v.fig.root.quaternion.clone().invert());
    }
    for (const [id, v] of this.enemies) if (!seen.has(id)) { v.fig.root.userData.held = false; this.layBody(v, px, pz); this.enemies.delete(id); }
    this.drawBodies(px, pz, dt);

    this.world.update(px, pz);
    this.rift.update(realDt, this.camera);
    // The sun (and its shadow map) follows the warrior; snapped to texels so shadows don't shimmer as you move.
    const snap = 40 * OUT.value / this.sun.shadow.mapSize.x, sx = Math.round(px / snap) * snap, sz = Math.round(pz / snap) * snap;
    this.sun.position.set(sx - 8, 26, sz + 6); // high, a little west: short midday shadows
    this.sun.target.position.set(sx, 0, sz - 4);
    this.fx.dings.update(this.renderer.domElement.height, Math.max(0, 1 - Math.hypot(p1.vel.x, p1.vel.z) / 2)); this.fx.update(realDt); this.fx.ripples.update(dt); this.lava.update(px, pz, dt); this.tar.update(px, pz, dt);
    this.weather.update(cur.worldSeed, px, pz, dt); this.prints.update(stepOf(zoneKind(cur.worldSeed), cur.place), dt);
    this.wildlife.update(cur.worldSeed, lightOf(cur.worldSeed), px, pz, !!p1.mounted, () => cur.enemies.filter(e => e.hp > 0).map(e => e.pos), dt); this.critters.update(cur.worldSeed, px, pz, !!p1.mounted, cur.grounds, dt); updateTread(px, pz, dt); stirTime(this.time);
    this.updateCamera(px, pz, this.player.root.rotation.y, realDt);
    updateLight(px, pz, this.lampsIn(), this.lightsMoving(), realDt, this.time);
    U.time.value = GLEAM.value = this.time; this.ambient.update(px, pz, this.camera, this.renderer.domElement.height);
    this.sky.update(this.camera, this.time, this.sunDir.subVectors(this.sun.position, this.sun.target.position));
    outlineFor(this.camera, this.box.clientHeight);
    { const fog = this.scene.fog as THREE.Fog; HAZE.colour.value.copy(this.scene.background as THREE.Color); this.sky.foot.value.copy(HAZE.colour.value); HAZE.ends.value.set(fog.near, fog.far); }
    this.cullAll(realDt);
    this.renderer.render(this.scene, this.camera);
    this.adapt(realDt);
  }

  /** What carries its own light: ground that burns, what falls from the sky, and shots that glow. */
  private lightsMoving() {
    const out = [...this.skillFx.lights()], rift = this.rift.light();
    if (rift) out.push(rift);
    for (const o of this.shots.values()) if (o.userData.glow !== undefined && !out.some(l => Math.abs(l.x - o.position.x) + Math.abs(l.z - o.position.z) < 2.5)) out.push({ x: o.position.x, z: o.position.z, r: 2 + 2.6 * ((o.userData.comet as Thrown | undefined)?.size ?? 0.9), colour: o.userData.glow as number }); // (a fan of them is one light)
    return out;
  }
  private *lampsIn(): Generator<Lamp> { yield* this.world.lamps(); yield* this.poolLamps; }

  /** Leave out what's off the screen: mobs, townsfolk and scenery (the ground's tiles and the grass by three.js itself). */
  private cullAll(dt = 0) {
    this.eye.look(this.camera, this.sun.castShadow);
    for (const v of this.enemies.values()) {
      const was = v.fig.root.visible, on = this.eye.figure(v.fig.root, v.fig.reach * v.fig.body.userData.grown);
      if (on && !was) v.fig.root.userData.held = false;
      if (on && !was && v.animDt > 0) { v.fig.mixer.update(v.animDt); v.animDt = 0; }
    }
    for (const b of this.bodies) this.eye.figure(b.fig.root, b.fig.reach * b.fig.body.userData.grown);
    this.folk.cull(this.eye); this.wellKnown.cull(this.eye);
    this.seek(dt);
  }

  /** Nobody lost behind the scenery: what hides you, a mob or one of WoW's well-known people by you, or a treasure chest turns to glass (behind.ts). */
  private seek(dt: number) {
    const seen: Seen[] = [], at = (this.form?.fig ?? this.player).root.position;
    const look = (p: THREE.Vector3, tall: number) => { const y = p.y + heightAt(p.x, p.z); for (const k of [0.15, 0.5, 0.9]) seen.push({ x: p.x, y: y + tall * k, z: p.z }); }; // (his shins, chest and head)
    if (this.alt < 1) { // (not up on the gryphon)
      look(at, 1.8);
      for (const c of this.chests.near(at, BEHIND.chest)) look(c, 0.9);
      for (const f of this.wellKnown.near(at, BEHIND.fight)) look(f.root.position, Math.min(4, f.tall));
      let looked = 0;
      for (const v of this.enemies.values()) {
        if (this.diablo && v !== this.aimed && looked >= CROWD.seek) continue;
        if (!v.fig.root.visible || v.dead || v.seen !== undefined && v.seen < 1) continue; // (nor a Rogue who's all but unseen)
        const p = v.fig.root.position;
        if (Math.hypot(p.x - at.x, p.z - at.z) < (v.fights || v === this.aimed ? BEHIND.fight : BEHIND.reach) && ++looked) look(p, Math.min(4, v.fig.tall * (v.fig.body.userData.grown as number)));
      }
    }
    this.world.cull(this.eye, seen, this.camera.position, dt);
  }

  /** Fallen and released, as WoW: your body lies where it fell (its death's last frame) and you're a pale see-through
   *  ghost; back to life, both go. */
  private ghostly(s: State) {
    const ghost = s.phase === 'ghost' && !!s.corpse;
    if (ghost && !this.corpse) {
      const f = this.form?.fig ?? this.player, src = f.body, clip = f.actions[this.form ? CLIPS[this.form.as].death : this.fall]?.getClip();
      const body = cloneSkinned(src), g = new THREE.Group();
      if (clip) { const mx = new THREE.AnimationMixer(body), a = mx.clipAction(clip); a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; a.play(); mx.setTime(clip.duration - 0.01); }
      g.add(body); g.position.set(s.corpse!.x, -sunk(s.corpse!.x, s.corpse!.z, this.player.tall, true), s.corpse!.z); g.rotation.y = this.player.root.rotation.y;
      this.scene.add(g); this.corpse = g;
    } else if (!ghost && this.corpse) { this.scene.remove(this.corpse); this.corpse = null; }
    const gone = !ghost && !!s.player.unseen; // (Vanish: the same, but dark)
    if ((ghost || gone) && !this.ghosted) {
      const kept = new Map<THREE.Mesh, THREE.Material | THREE.Material[]>();
      const pale = (m: THREE.Material) => {
        const c = m.clone() as THREE.MeshStandardMaterial;
        c.transparent = true; c.opacity = 0.45; c.depthWrite = false;
        if (c.color) c.color.lerp(new THREE.Color(gone ? 0x2a2440 : 0xd8ecff), 0.6);
        if (c.emissive && !gone) { c.emissive.setHex(0x6f9fd0); c.emissiveIntensity = 0.6; }
        return c;
      };
      this.player.root.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh || !m.material) return; kept.set(m, m.material); m.material = Array.isArray(m.material) ? m.material.map(pale) : pale(m.material); });
      this.ghosted = kept; this.playerShadow.visible = false;
    } else if (!ghost && !gone && this.ghosted) {
      for (const [m, mat] of this.ghosted) { const old = m.material; for (const x of Array.isArray(old) ? old : [old]) x.dispose(); m.material = mat; }
      this.ghosted = null; this.playerShadow.visible = true;
    }
  }

  /** Each beast he may fly on (peoples.ts, FLIERS): how big it's drawn, where he sits on it (m up and forward from where
   *  he'd stand), its clip in the air and how fast that plays. */
  private static FLIERS: Record<Beast, { height: number; y: number; z: number; clip: string; rate: number }> = {
    gryphon: { height: 3.3, y: 1.35, z: -0.05, clip: 'Run', rate: 0.55 }, hippogryph: { height: 3.5, y: 1.35, z: -0.05, clip: 'Run', rate: 0.55 },
    wyvern: { height: 3.3, y: 1.6, z: -0.05, clip: 'Run', rate: 0.55 }, bat: { height: 3.2, y: 1.35, z: -0.05, clip: 'Fly', rate: 0.8 },
    dragonhawk: { height: 3.1, y: 1.4, z: -0.05, clip: 'Run', rate: 0.8 }, scourgegryphon: { height: 3.6, y: 1.35, z: -0.05, clip: 'Run', rate: 0.55 },
  };
  /** The beast of the flight master you're flying from (after a reload in mid-air, the one you're bound for), swapped in
   *  once its model's here: the gryphon till then. */
  private saddle(s: State) {
    const f = s.player.flight;
    if (!f) { this.flying = null; return; }
    this.flying ??= zone(f.leg === 0 ? s.worldSeed : flightSeed(s, f)).flight.beast ?? 'gryphon';
    if (this.flying === this.flier) return;
    if (!ready(this.flying)) { void request([this.flying]); return; }
    const host = this.gryphon.root.parent; host?.remove(this.gryphon.root); freeFigure(this.gryphon.root);
    this.flier = this.flying; this.gryphon = makeFigure(this.flier, View.FLIERS[this.flier].height); host?.add(this.gryphon.root);
  }
  /** The gryphon's wings beating as it flies (its own clips are for the ground): each wing's bones swung up and down. */
  private flap() {
    const t = this.time * 3.2, beat = Math.sin(t), g = this.gryphon.body;
    for (const side of ['L', 'R'] as const) {
      const sgn = side === 'L' ? 1 : -1;
      [1, 2, 3].forEach((n, i) => { const b = g.getObjectByName(`wing${n}${side}`) ?? g.getObjectByName(`wing${n}.${side}`); if (b) b.rotation.z += sgn * (0.55 * beat - 0.15) * (i === 0 ? 1 : 0.45); });
    }
  }

  private animatePlayer(s: State) {
    const p = s.player, a = p.action, f = this.player;
    // A leap at someone: up as it starts, down as it reaches them, however far off they were.
    const aloft = (high: number) => { if (a.kind !== 'charge') return 0; const e = s.enemies.find(o => o.id === a.target); return high * Math.min(1, a.t * 9, e ? Math.max(0, Math.hypot(e.pos.x - p.pos.x, e.pos.z - p.pos.z) - ENEMIES[e.type].radius - 0.8) / 2.5 : 1); };
    if (s.phase !== 'dead') this.dead = false;
    // The Druid in a form: the beast in her place (back to herself on a mount).
    const want = s.cls === 'druid' && !p.mounted ? druidForm(this.figure, this.look_, s.style === 'two') : null, as = s.style === 'two' ? 'tiger' : 'bear';
    if (this.form && this.form.model !== want) { f.root.remove(this.form.fig.root); freeFigure(this.form.fig.root); this.form = null; f.body.visible = true; }
    if (want && !this.form && !ready(want)) void request([want]); // (the beast's model still on its way: herself till it's in)
    if (want && !this.form && ready(want)) {
      const fig = makeFigure(want, formTall(want));
      fig.root.position.set(0, 0, 0); f.root.add(fig.root); this.form = { fig, model: want, as }; f.body.visible = false;
      const pos = f.root.position; this.fx.ring(new THREE.Vector3(pos.x, 0.1, pos.z), 1.4, 0x8ad05a, 0.45, 0.3); this.fx.sparksAt(new THREE.Vector3(pos.x, 0.6, pos.z), new THREE.Vector3(0, 0.8, 0), 16, 0xc0f080);
    }
    if (this.form) {
      const g = this.form.fig, c = CLIPS[as], d = ENEMIES[as], speed = Math.hypot(p.vel.x, p.vel.z);
      g.root.position.y = 0; g.body.rotation.set(0, 0, 0);
      const act = this.act && beastActOf(this.act.id), u = act && this.act!.t < act.time ? this.act!.t / act.time : -1; // (the move it's in the middle of, 0 to 1)
      if (s.phase === 'dead') { if (!this.dead) { this.dead = true; once(g, c.death, 0.1); } g.mixer.update(this.lastDt); return; }
      if (speed <= 0.6 && (a.kind === 'swing' || a.kind === 'ability' || a.kind === 'clap')) { // (on the run, the beast just runs)
        const w = a.kind === 'swing' ? SWING : a.kind === 'clap' ? THUNDERCLAP : STRIKE;
        scrub(g, d.clipAttack, clipTime(a.t, w.windup, w.recover, d.clipFrom, d.clipImpact, d.clipTo), 0.05);
      } else if (speed <= 0.6 && this.storm > 0) loop(g, d.clipAttack, 0.05, 1.6);
      else if (speed <= 0.6 && act?.bites && u >= 0) scrub(g, d.clipAttack, d.clipFrom + (d.clipTo - d.clipFrom) * u, 0.05);
      else if (a.kind === 'charge' || speed > 0.6) loop(g, c.run, 0.15, c.runScale * Math.max(0.7, speed / 5));
      else loop(g, c.idle, 0.2);
      // (What its one bite can't say, its body does: round on its heel, up on its hind legs, off the ground.)
      const arc = u >= 0 ? Math.sin(Math.PI * u) : 0;
      if (this.storm > 0) g.body.rotation.y = -this.storm * STORM.rate * 0.6 * Math.PI * 2;
      else if (u >= 0 && act!.turns) g.body.rotation.y = act!.turns * Math.PI * 2 * u * u * (3 - 2 * u);
      g.body.rotation.x = -(act?.rears ?? 0) * arc;
      const up = Math.sin((act?.rears ?? 0) * arc) * g.tall * 0.3; // (its hind feet kept on the ground)
      g.root.position.y = up + (a.kind === 'charge' ? aloft(act?.springs ?? 0) : act?.bites ? (act.springs ?? 0) * arc : 0);
      g.mixer.update(this.lastDt);
      return;
    }
    f.body.rotation.set(0, 0, 0);
    this.saddle(s);
    // On the flight master's gryphon (or his people's own beast): sat on its back, its wings beating (slower and spread as it glides).
    this.gryphon.root.visible = !!p.flight;
    if (p.flight) {
      if (this.steed) this.steed.fig.root.visible = false;
      const on = View.FLIERS[this.flier];
      f.body.position.set(0, this.standY + on.y, on.z);
      this.playerShadow.scale.setScalar(2.2);
      loop(f, 'Sit_Chair_Pose', 0.08);
      loop(this.gryphon, on.clip, 0.3, on.rate);
      this.gryphon.mixer.update(this.lastDt);
      if (this.flier !== 'bat') this.flap(); // (a bat's clip is of it flying)
      return;
    }
    // Mounted: up in the saddle (sit, mounts.ts), your mount running (or standing) under you, your shadow grown to its.
    const own = riddenOf(s);
    if ((p.mounted || p.runT > 0) && this.steed?.id !== own) { // (its model asked for as you start your run-up)
      if (!mountReady(own)) void requestMount(own);
      else { if (this.steed) { f.root.remove(this.steed.fig.root); freeFigure(this.steed.fig.root); } this.steed = makeMount(own); this.steed.fig.root.visible = false; f.root.add(this.steed.fig.root); }
    }
    const up = p.mounted ? this.steed : null;
    if (this.steed) this.steed.fig.root.visible = !!up;
    f.body.position.set(0, this.standY, 0);
    this.playerShadow.scale.setScalar(up ? up.kind.shadow : 1);
    if (up) {
      loop(f, 'Sit_Chair_Pose', 0.08);
      strideMount(up, Math.hypot(p.vel.x, p.vel.z));
      return;
    }
    if (s.phase === 'dead') { if (!this.dead) { this.dead = true; this.fall = Math.random() < 0.5 ? has(f, 'UAL_Death', 'Death_A') : 'Death_A'; once(f, this.fall, 0.1); } return; }
    // The Hearthstone's cast: hands raised, a spell gathering (Steve 2026-12-18), till it's done or stopped.
    if (p.hearthT > 0 && f.actions.Spellcast_Long) { loop(f, 'Spellcast_Long', 0.2); return; }
    // Everything done with the hands is the whole body's stood still, and on the run (nothing roots him) the upper body's
    // only, his legs running on under it. (Backing off on the arrows: the run played backwards.)
    const run = Math.hypot(p.vel.x, p.vel.z), back = p.vel.x * Math.sin(p.facing) + p.vel.z * Math.cos(p.facing) < -0.3 ? -1 : 1, legs = back * Math.max(0.6, run / 5.6 * HERO_RUN), play = (clip: string, time: number, fade: number) =>
      run > 0.6 ? runAndScrub(f, 'Running_A', legs, clip, time, fade) : scrub(f, clip, time, fade);
    // A storm of blades: his weapon held out, round and round, wherever he walks.
    if (this.storm > 0 && a.kind !== 'charge') { const [clip, at] = STORM.pose[s.style]; play(clip, at, 0.08); f.body.rotation.y = -this.storm * STORM.rate * Math.PI * 2; return; }
    const act = this.act && actOf(s.cls ?? 'knight', this.act.id, s.style), at = this.act?.t ?? 0;
    const perform = (k: Act, time: number, u: number, eased = false) => { // (`u`: how far through it is, 0 to 1)
      play(k.clip, time, 0.05);
      if (k.turns) f.body.rotation.y = -k.turns * Math.PI * 2 * (eased ? u : u * u * (3 - 2 * u));
      if (k.lean) f.body.rotation.x = k.lean * Math.sin(Math.PI * Math.min(1, u * 1.6));
    };
    if (a.kind === 'channel') {
      // A channelled spell: the free hand out at the target the whole while (`CastHand`), the body pushing with each tick (Arcane Missiles: a throw for each).
      const c = CHANNELS[a.id]!, u = a.t % c.every;
      play('Cast_Hand', c.beam ? 0.3 + 0.05 * Math.sin(a.t * Math.PI * 2 / c.every) : a.t < c.every ? Math.min(0.2, a.t) : 0.2 + Math.min(0.16, Math.abs(u - 0.16)), 0.1);
      f.body.rotation.x = 0.1; return;
    }
    if (a.kind === 'swing') {
      // Auto attack's swings take turns through the style's (the off hand its own); Heroic Strike and Cleave theirs.
      if (a.with === 'heroic' && act?.clip === 'Cast_Hand') { perform(act, act.from + (act.to - act.from) * Math.min(1, at / act.time), 1, true); return; } // (Judgement: a word and a hand, no blade)
      const c = SWING_CLIPS[s.style], armed = s.kit?.styles?.[s.style], fist = a.with === 'auto' && (a.hand === 'off' ? armed?.off : armed?.weapon) === 'fist';
      const k = fist ? a.hand === 'off' ? PUNCHES.off : PUNCHES.main[a.n % PUNCHES.main.length] : a.hand === 'off' ? c.off ?? onBeat(c.main[0]) : onBeat(a.with === 'heroic' ? c.heroic : a.with === 'cleave' ? c.cleave : c.main[a.n % c.main.length]);
      play(k.clip, clipTime(a.t, SWING.windup, SWING.recover, k.from, k.impact, k.to), 0.05);
      return;
    }
    if (a.kind === 'ability' || a.kind === 'clap') {
      const w = a.kind === 'clap' ? THUNDERCLAP : STRIKE, k: Act = act ?? { ...onBeat(ABILITY_CLIPS[a.kind === 'clap' ? 'execute' : a.id][s.style]), time: 0 };
      perform(k, clipTime(a.t, w.windup, w.recover, k.from, k.impact, k.to), Math.min(1, a.t / (w.windup + w.recover)));
      return;
    }
    // A blow turned aside: ducked from, met with the blade, or taken on the shield (his body's own part in it: poise.ts).
    if (this.gave && a.kind === 'none' && !(act && at < act.time)) {
      const g = this.gave, k = g.how === 'block' ? GUARD.block : g.how === 'dodge' ? GUARD.dodge : isRanged(s.cls ?? 'knight') ? null : GUARD.parry[s.style];
      if (k) { play(k[0], k[1] + g.t * k[2], 0.06); return; }
    }
    const leaps = this.act?.id === 'heroicleap' && at < 1.2;
    if (a.kind === 'charge') {
      if (leaps) { scrub(f, '1H_Melee_Attack_Jump_Chop', Math.min(0.62, 0.3 + a.t), 0.05); f.body.position.y += aloft(1.2); } // (off the ground, coming down on them)
      else runAndScrub(f, 'Running_A', 2.2, 'Blocking', 0.4, 0.05); // (head down behind his guard, at a sprint)
      return;
    }
    if (a.kind === 'rocket') { scrub(f, '1H_Melee_Attack_Jump_Chop', 0.3, 0.1); return; } // (off over the drop between the ships)
    if (a.kind === 'dash') { scrub(f, 'Dodge_Backward', Math.min(1, a.t / a.dur) * 0.37, 0.04); return; }
    if (a.kind === 'recover' && leaps) { scrub(f, '1H_Melee_Attack_Jump_Chop', 0.72 + a.t * 1.4, 0.03); return; }
    if (a.kind === 'recover' && !['hammerjustice', 'hammerwrath', 'gravegrip'].includes(this.act?.id ?? '')) { scrub(f, 'Block_Attack', 0.35 + a.t * 2, 0.04); return; }
    // A skill the engine gives no time of its own (a bolt loosed as it's pressed, a heal, a kick at a caster).
    // (It has done its work as it's pressed: all but at its blow already, and quickest at the start.)
    if (act && at < act.time) { const go = at / act.time, from = act.slow ? act.from : Math.max(act.from, act.impact - 0.08); perform(act, from + (act.to - from) * go, 1 - (1 - go) ** 2, true); return; }
    // The Hunter: standing with a target she holds her aim, and draws again after each arrow. On the run she looses all
    // the same, and draws as she goes. (A crossbow or a gun: held to the shoulder, kicking at each shot.)
    const fights = p.auto && p.target !== null, shot = this.shotAt >= 0 ? this.shotAt : 9;
    if (s.cls === 'archer' && fights && (run < 0.6 || shot < 0.7)) {
      const kick = this.act && Math.abs(at - shot) < 0.05 ? RECOIL[this.act.id] ?? 0 : 0;
      if (kick && shot < 0.5) f.body.rotation.x = -kick * Math.sin(Math.PI * shot / 0.5);
      if (!this.bow) { if (shot < 0.75) play('2H_Ranged_Shoot', 0.12 + shot, 0.05); else loop(f, '2H_Ranged_Aiming', 0.15); }
      else if (shot < 0.28) play('Bow_Release', shot * 1.6, 0.04);
      else if (shot < 0.8) play('Bow_Draw', 0.5 + (shot - 0.28) * 1.55, 0.1);
      else loop(f, 'Bow_Aim', 0.12);
      return;
    }
    // The casters the same way: the cast from each bolt, or standing ready.
    if (isCaster(s.cls) && fights && shot < 0.6) { play('Spellcast_Shoot', 0.16 + shot * 1.1, 0.05); f.body.rotation.x = 0.08 * Math.sin(Math.PI * shot / 0.6); return; }
    if (this.cheer && Math.hypot(p.vel.x, p.vel.z) < 0.2 && p.action.kind === 'none') { this.cheer = false; once(f, 'Cheer', 0.2); return; }
    if (f.current === f.actions.Cheer && f.actions.Cheer.isRunning() && Math.hypot(p.vel.x, p.vel.z) < 0.2) return;
    const speed = Math.hypot(p.vel.x, p.vel.z);
    const both = s.style === 'two' && !(this.sheath && this.sheath.out < 0.5);
    if (speed > 0.6 && both) runAndScrub(f, 'Running_A', legs, '2H_Melee_Idle', this.time % (moveOf(f, '2H_Melee_Idle')?.getClip().duration ?? 1), 0.15); // (carried in both hands, his legs running under it)
    else if (speed > 0.6) loop(f, 'Running_A', 0.12, legs);
    else if (f.current && /^(Hit_A|UAL_Hit_)/.test(f.current.getClip().name) && f.current.isRunning()) return;
    else loop(f, both ? '2H_Melee_Idle' : 'Idle', 0.18); // (two-handed: the weapon held ready, when it's out)
  }

  /** WoW's loot glitter: a few gold glints twinkling over a body while there are quest items in it. */
  /** The colour a body with loot in it shines: an epic's purple, a blue's blue, else gold. */
  private lootColour(e: Enemy) {
    const has = (r: Rarity) => e.items?.some(i => (i.rarity ?? 'green') === r);
    return has('epic') ? 0xc070ff : has('blue') ? 0x5aa8ff : has('green') ? 0x40ff60 : e.loot?.length ? 0xffd040 : 0xd8d8d8; // (by the best in it: an epic's purple, a blue's blue, a green's green, quest items gold, only greys grey)
  }

  /** WoW's loot glitter, made plain on a phone (Steve: "needs to be more obvious"): a soft pulsing halo over the body and
   *  a dozen bright glints twinkling and drifting up off it, while there are quest items or gear in it (the body itself
   *  also glows: render). */
  private drawSparkle(v: EnemyView, e: Enemy, x: number, z: number) {
    const on = (!!e.loot?.length || !!e.items?.length) && v.deadT >= 0.6; // (once it has fallen)
    if (!on) { if (v.sparkle) v.sparkle.visible = false; return; }
    const best = this.lootColour(e);
    if (!v.sparkle) {
      v.sparkle = new THREE.Group();
      const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: best, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false }));
      halo.position.y = 0.45; halo.scale.setScalar(2.4); halo.renderOrder = 5;
      v.sparkle.add(halo);
      for (let k = 0; k < 12; k++) {
        const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: k % 3 ? best : 0xfffbe0, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false }));
        const a = k * 2.4, r = 0.2 + (k % 4) * 0.2;
        s.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); s.renderOrder = 6;
        v.sparkle.add(s);
      }
      this.scene.add(v.sparkle);
    }
    v.sparkle.visible = true;
    v.sparkle.position.set(x, 0, z);
    v.sparkle.children.forEach((s, k) => {
      const m = (s as THREE.Sprite).material as THREE.SpriteMaterial;
      if (k === 0) { m.color.setHex(best); m.opacity = 0.4 + Math.sin(this.time * 3.5) * 0.18; s.scale.setScalar(2.2 + Math.sin(this.time * 3.5) * 0.3); return; }
      if ((k - 1) % 3) m.color.setHex(best);
      const tw = Math.max(0, Math.sin(this.time * (3.1 + k * 0.37) + k * 1.7)), rise = (this.time * 0.45 + k * 0.23) % 1;
      s.scale.setScalar((0.18 + tw * 0.6) * (1 - rise * 0.5));
      s.position.y = 0.15 + rise * 1.5;
      m.opacity = Math.min(1, (1 - rise) * 1.6);
    });
  }

  /** The ground a guardian's area move will take: a circle round him in its colour, filling up as it comes. In Diablo mode, where you step out
   *  of any blow, a great blow's arc before him and the lane of a charge too. */
  private novaZone(v: EnemyView, e: Enemy, x: number, z: number, diablo: boolean) {
    const d = ENEMIES[e.type], m = e.state === 'windup' && e.move !== undefined ? movesFor(e)?.[e.move] : undefined;
    const on = m?.kind === 'nova' || diablo && !e.onPet && (m?.kind === 'blow' || m?.kind === 'charge');
    if (v.nova) v.nova.ring.visible = on;
    if (!on || !m) return;
    const move = e.move!, lane = m.kind === 'charge';
    if (v.nova?.move !== move) {
      if (v.nova) { this.scene.remove(v.nova.ring); for (const o of v.nova.ring.children) (o as THREE.Mesh).geometry.dispose(); }
      const blow = m.kind === 'blow' ? blowGround(e.type, m.reach) : null, far = m.kind === 'nova' ? m.radius : blow?.far ?? 0, from = blow ? -Math.PI / 2 - blow.half : 0, arc = blow ? blow.half * 2 : Math.PI * 2, wide = d.radius * 2 + 1;
      const strip = (w: number, at: number) => { const g = new THREE.PlaneGeometry(w, DIABLO.lane, 2, 24).rotateX(-Math.PI / 2).translate(at, 0, DIABLO.lane / 2); g.computeBoundingSphere(); g.boundingSphere!.radius += 10; return g; };
      const flat = (g: THREE.BufferGeometry, opacity: number) => new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: MOVE_COLOURS[m.look], opacity, ...ON_GROUND.mat }));
      const ring = new THREE.Group(), fill = flat(lane ? strip(wide, 0) : flatDisc(far, from, arc), 0.34);
      ring.add(flat(lane ? strip(wide, 0) : flatDisc(far, from, arc), 0.2), fill); // (and its edge, so you see where to stand)
      if (lane) ring.add(flat(strip(0.1, -wide / 2), 0.85), flat(strip(0.1, wide / 2), 0.85)); else ring.add(flat(flatDisc(far, from, arc, far - 0.1), 0.85));
      this.scene.add(ring); v.nova = { ring, fill, move, lane };
    }
    const k = Math.max(0.05, 1 - e.t / (e.windT ?? 1));
    v.nova!.ring.position.set(x, ON_GROUND.y, z); v.nova!.ring.rotation.y = m.kind === 'nova' ? 0 : e.facing;
    if (lane) v.nova!.fill.scale.set(1, 1, k); else v.nova!.fill.scale.setScalar(k);
  }

  /** A body thrown by the blow that killed it, `t` s ago: up and over, leaning back, down with a thud and a small bounce. */
  private fling(v: EnemyView, th: NonNullable<Enemy['thrown']>, t: number, x: number, z: number) {
    const r = v.fig.root, u = t / th.air, b = (t - th.air) / FLUNG.bounceT, arc = (k: number) => k > 0 && k < 1 ? 4 * k * (1 - k) : 0;
    r.position.y = th.high * (arc(u) + FLUNG.bounce * arc(b));
    r.rotation.x = -FLUNG.lean * arc(u);
    if (u < 1) { v.aloft = true; return; }
    if (!v.aloft) return;
    v.aloft = false;
    const wet = wetAt(x, z) > 0.3;
    if (wet) this.fx.splash(x, z, Math.min(1.6, ENEMIES[v.type].radius * 2), inTar(x, z)); else this.fx.ring(new THREE.Vector3(x, 0.06, z), Math.min(0.85, ENEMIES[v.type].radius * 2), 0xb8a888, 0.35, 0.4, 0.3);
    if (this.time - this.fellAt > 0.07) { this.fellAt = this.time; if (wet) sfx.wade(true); else sfx.bodyFall(); } // (a pack landing together: not all at once)
  }

  /** A mob in the water: down in it by its size, ringed with ripples; dead, all but afloat. */
  private wading(v: EnemyView, x: number, z: number, dt: number) {
    const wet = ALOFT.has(v.type) ? 0 : wetAt(x, z), to = wet && sunk(x, z, v.fig.tall * (v.fig.body.userData.grown as number), v.dead);
    v.sunk = v.dead ? v.sunk + (to - v.sunk) * Math.min(1, dt * 3) : to;
    v.fig.root.position.y -= v.sunk;
    if (wet >= SHADE_WET) { v.shadow.visible = false; v.shadeless = true; } else if (v.shadeless) { v.shadeless = false; v.shadow.visible = !v.dead && (v.seen ?? 1) === 1; }
    if (wet > 0.02 && v.fig.root.visible && !v.aloft && (v.seen ?? 1) === 1) this.fx.ripples.wade(v.id, x, z, Math.min(2.2, ENEMIES[v.type].radius * (v.fig.body.userData.grown as number)), wet * (v.dead ? 0.45 : 1), dt, inTar(x, z));
    else if (!v.dead && !v.aloft && v.fig.root.visible && !ALOFT.has(v.type) && !onDeck(x, z)) { const grown = v.fig.body.userData.grown as number, r = ENEMIES[v.type].radius * grown, boots = !!v.fig.actions.Walking_A; this.prints.walk(v.id, x, z, boots ? BOOT : HOOFED.test(v.type) ? HOOF : PAW, boots ? 0.36 * grown : Math.min(0.9, 0.18 + r * 0.3), boots ? 0.3 * grown : Math.min(1.6, r * 0.9)); }
  }

  /** What it does while it's left alone, over its clip (habits.ts): a scratch, a howl, a word with the next one. */
  private habit(v: EnemyView, e: Enemy, cur: State, x: number, z: number, px: number, pz: number) {
    if (v.ways === undefined) v.ways = e.rival ? null : waysOf(v.type, e.id); if (!v.ways) return;
    v.still = e.state === 'idle' && cur.phase === 'fight' && v.trod!.going < 0.3 && !e.thrown && v.roarT > ROAR;
    if (!v.still && !v.ways.now) { v.ways.still = 0; return; }
    const r = this.round; r.calm = v.still; r.wet = v.sunk > 0.03; r.away = Math.hypot(px - x, pz - z); r.keeps = isBoss(e.type) || e.march || !e.camp ? null : e.wander ? 0 : Math.max(0, e.t); r.fire = null; this.asking = { e, cur };
    if (v.still && !v.ways.now && v.ways.wait < 0.1) for (const c of zone(cur.worldSeed).camps) if (campFire(c)) { const dx = c.x - x, dz = c.z - z; if (Math.hypot(dx, dz) < WAYS.fire) { r.fire = Math.atan2(dx, dz); break; } }
    const f = v.fig, turn = pose(v.ways, f, v.animDt, f.root.rotation.y, r); f.root.rotation.y += turn;
    const g = gasOf(v.ways, f.tall * (f.body.userData.grown as number), v.animDt); if (g) this.gas(v, g);
  }
  private asking!: { e: Enemy; cur: State };
  private round: Round = { calm: false, wet: false, away: 0, keeps: null, fire: null, other: () => {
    const { e, cur } = this.asking; for (const o of cur.enemies) { // (another of its camp, standing near with nothing to do)
      if (o.id === e.id || o.camp !== e.camp || o.state !== 'idle' || o.wander || o.march) continue; const w = this.enemies.get(o.id), dx = o.pos.x - e.pos.x, dz = o.pos.z - e.pos.z;
      if (w?.ways && w.still && !w.ways.now && o.t > 5 && Math.hypot(dx, dz) < WAYS.beside) return { ways: w.ways, f: w.fig, way: Math.atan2(dx, dz), back: Math.atan2(-dx, -dz) };
    } return null; } };
  /** A sea giant's bubble: green, and gone with a pop. */
  private gasMesh: THREE.Mesh | null = null; private gasBy = -1;
  private gas(v: EnemyView, g: NonNullable<ReturnType<typeof gasOf>>) {
    const m = this.gasMesh ??= new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), bubbleMat()), b = g.at ?? g.popped; if (!m.parent) { this.scene.add(m); tint(m.material as THREE.ShaderMaterial, 0x70e030); (m.material as THREE.ShaderMaterial).uniforms.a.value = 1; }
    const a = v.fig.root.rotation.y, at = b && new THREE.Vector3(v.fig.root.position.x + b.x * Math.cos(a) + b.z * Math.sin(a), b.y, v.fig.root.position.z - b.x * Math.sin(a) + b.z * Math.cos(a));
    if (m.visible && this.gasBy !== v.id) return; m.visible = !!g.at; this.gasBy = g.at ? v.id : -1; if (at && g.at) { m.position.copy(at); m.scale.setScalar(g.at.r); (m.material as THREE.ShaderMaterial).uniforms.t.value = this.time; }
    if (at && g.popped) this.fx.pop(at, g.popped.r, 0x90f040);
  }

  private lean = new Lean(); private twist: Twist | null = null; private sheath: Sheath | null = null; private grip: Grip | null = null; private castHand: CastHand | null = null; private gave: Give | null = null; private gaves = 0;
  /** Your chest towards who you're striking at, when your legs are going another way (rad); null: straight ahead. */
  private aside(s: State): number | null {
    const p = s.player, a = p.action, f = this.player;
    if (!f.upper || p.mounted || p.flight || this.storm > 0 || a.kind === 'charge' || a.kind === 'dash' || f.body.rotation.y) return null;
    const id = 'target' in a && typeof a.target === 'number' ? a.target : p.target, e = id === null ? undefined : s.enemies.find(x => x.id === id && x.state !== 'dead');
    return e ? Math.atan2(e.pos.x - p.pos.x, e.pos.z - p.pos.z) - f.root.rotation.y : null;
  }
  /** Give way to a blow (poise.ts), to one side and the other by turns. */
  private yields(id: number, how: Give['how'], s: State) { const e = s.enemies.find(x => x.id === id); if (e) this.gave = giveWay(how, e.pos, s.player.pos, this.gaves++ % 2 ? 1 : -1); }
  private cloaks = new WeakSet<Figure>(); private trod = { x: 0, z: 0 };
  /** Knocked back by a blow, over whatever it's doing (Steve, 2026-12-27: "Do all 7"): its body rocks away from it and back, and is shoved a hand's breadth. Only for show. */
  private joltOf(v: EnemyView, j: NonNullable<EnemyView['jolt']>, dt: number) {
    const e = Math.exp(-j.t * JOLT.fade) * Math.cos(j.t * JOLT.rock); j.t += dt;
    if (j.t > 0.4 || v.dead) { v.jolt = undefined; return; }
    const k = e * j.k * (v.last === 'hurt' ? 0.5 : 1) / Math.max(1, v.k) ** 1.3, a = v.fig.root.rotation.y, on = j.x * Math.sin(a) + j.z * Math.cos(a), side = j.x * Math.cos(a) - j.z * Math.sin(a);
    v.fig.body.rotation.x += JOLT.lean * k * on; v.fig.body.rotation.z -= JOLT.lean * k * side;
    v.fig.root.position.x += j.x * JOLT.shove * k; v.fig.root.position.z += j.z * JOLT.shove * k;
  }
  /** What your feet, or your mount's, kick up off dry ground: dust, sand, ash or snow. */
  private heelDust(g: Ground, x: number, z: number, mounted: boolean, wet: number) {
    const c = HEELS[g]; if (c === undefined || wet > 0.05) return;
    const back = this.player.root.rotation.y, d = mounted ? 0.9 : 0.25;
    this.fx.smoke.puff(x - Math.sin(back) * d, z - Math.cos(back) * d, mounted ? 0.3 : 0.12, mounted ? 2 : 1, c || this.fx.rubble.dust(), { size: mounted ? 0.62 : 0.42, up: mounted ? 0.5 : 0.35, out: 0.35, alpha: g === 'snow' ? 0.34 : 0.27, life: 0.6, y: 0.12 });
  }

  /** Diablo mode's on (State.diablo). */
  private diablo = false;
  private animateEnemy(v: EnemyView, e: Enemy, x: number, z: number, dt: number) {
    const c = CLIPS[v.type], d = ENEMIES[e.type], f = v.fig;
    const moved = Math.hypot(x - v.lastPos.x, z - v.lastPos.y) / Math.max(dt, 1e-4);
    v.lastPos.set(x, z);
    { const a = f.root.rotation.y, by = Math.abs(Math.atan2(Math.sin(a - (v.faced ?? a)), Math.cos(a - (v.faced ?? a)))) / Math.max(dt, 1e-4); v.faced = a; if (by > PIVOT.over && dt > 0) { v.turned = PIVOT.on; v.turning = Math.min(8, by); } else v.turned = Math.max(0, (v.turned ?? 0) - dt); }
    const diablo = !!this.diablo;
    v.zone.visible = e.state === 'windup' && e.move === undefined && !(diablo && (d.ranged && !e.lockT || e.bolting)); // (Diablo mode: a shot marks no ground, it's watched for in the air)
    if (diablo && v.zone.visible) v.zone.scale.setScalar(blowGround(e.type).far / (d.reach + 0.45)); else v.zone.scale.setScalar(1);
    this.novaZone(v, e, x, z, diablo);
    v.stars.visible = e.state === 'stunned' && (!e.fear || !!e.fear.spins) || e.state === 'staggered';
    if (v.stars.visible) v.stars.rotation.y += dt * 6;
    const changed = v.last !== e.state;
    v.last = e.state;
    f.body.rotation.x = f.body.rotation.z = 0;
    switch (e.state) {
      case 'lying':
        // Lying among the bones, still as the rest of them.
        v.lain = true; f.root.scale.setScalar(1);
        if (f.actions.Skeletons_Inactive_Floor_Pose) scrub(f, 'Skeletons_Inactive_Floor_Pose', 0, 0);
        else scrub(f, c.death, f.actions[c.death].getClip().duration - 0.01, 0); // (a zombie lies as it fell)
        break;
      case 'spawn': {
        v.spawnT += dt;
        if (v.lain && f.actions.Skeletons_Awaken_Floor) {
          // Getting up off the floor: the whole clip over the time the engine gives it.
          const dur = f.actions.Skeletons_Awaken_Floor.getClip().duration;
          scrub(f, 'Skeletons_Awaken_Floor', Math.min(dur - 0.01, v.spawnT / AWAKEN.time * dur), 0.1);
          f.root.scale.setScalar(1);
          break;
        }
        if (v.lain) {
          // A zombie getting up: its death run backwards.
          const dur = f.actions[c.death].getClip().duration;
          scrub(f, c.death, Math.max(0, dur - 0.01 - v.spawnT / AWAKEN.time * dur), 0.1);
          f.root.scale.setScalar(1);
          break;
        }
        if (c.spawn) scrub(f, c.spawn, Math.min(3.5, v.spawnT / d.spawn * 2.2), 0);
        else loop(f, v.idle, 0);
        f.root.scale.setScalar(c.spawn ? 1 : Math.min(1, 0.3 + v.spawnT / d.spawn));
        break;
      }
      case 'windup': case 'strike': case 'recover': {
        f.root.scale.setScalar(1);
        const m = e.move !== undefined ? movesFor(e)?.[e.move] : undefined, own = ENEMIES[v.type].clipAttack, his = blowOf(v.type);
        if (changed && e.state === 'windup') {
          // His blows take turns: his own, the library's and the shared ones for what he holds. A guardian's great moves have ways of their own.
          const alts = [...(UAL_ATTACKS[his.clip] ?? []).filter(k => f.actions[k.clip]), ...turnsOf(v.type).filter(k => moveOf(f, k)).map(clip => onBeat({ clip, from: 0, impact: 0, to: 0 }))], n = v.blows++;
          v.atk = m ? greatBlow(f, own, m.kind) : alts.length && n % 2 ? alts[(n >> 1) % alts.length] : null;
        }
        if (m?.kind === 'charge' && e.state === 'strike' && e.t > d.active) { this.stride(v, d.speed * 2.4); break; } // (running you down)
        const k = v.atk ?? his;
        // (A long spell: hands working it, the bolt thrown as it ends.)
        const casts = k.clip === 'Spellcast_Shoot' || k.clip === 'Spellcast_Raise' || own === 'Spellcast_Shoot', last = casts ? Math.min(d.windup, k.clip === 'Throw' ? CAST_LAST * 1.5 : CAST_LAST) : d.windup;
        if (e.state === 'windup' && casts && e.t > last && moveOf(f, 'Spellcasting')) loop(f, 'Spellcasting', 0.2);
        else {
          const t = e.state === 'windup' ? (casts ? last - e.t : e.windT && m ? last * (1 - e.t / e.windT) : last - e.t) : e.state === 'strike' ? last + Math.max(0, d.active - e.t) : last + d.active + (d.recover - e.t);
          scrub(f, k.clip, clipTime(Math.max(0, t), last, d.active + d.recover, k.from, k.impact, k.to), casts ? 0.12 : 0.08);
        }
        // (His weight thrown into it: back, then down with the blow.)
        const lean = v.gait?.lean ?? 0;
        if (!m) f.body.rotation.x = e.state === 'windup' ? -lean * 0.7 * Math.min(1, Math.max(0, 1 - Math.max(0, e.t - 0.06) / Math.min(last, d.windup)) * 1.8) : lean * (e.state === 'strike' ? 1 : (e.t / d.recover) ** 2);
        else f.body.rotation.x = e.state === 'windup' ? -GREAT.back * Math.min(1, (1 - e.t / (e.windT ?? 1)) * 1.6) : GREAT.down * Math.max(0, e.state === 'strike' ? 1 : e.t / d.recover); // (leaning back into it, and down with it)
        if (e.state === 'windup') {
          v.zone.position.set(x, ON_GROUND.y, z);
          v.zone.rotation.y = e.facing;
          v.zoneFill.scale.setScalar(Math.max(0.05, 1 - e.t / d.windup));
        }
        break;
      }
      case 'hurt': if (changed) once(f, hurtClip(f, c.hurt, v.hits++), 0.04, 1.4); break;
      case 'stunned': case 'staggered':
        // Knocked back, then swaying on its feet till it comes round.
        if (e.fear && !e.fear.spins) { v.fled = true; loop(f, c.run, 0.12, c.runScale); f.body.rotation.set(0.12, f.body.rotation.y, 0); break; } // (terrified: running for its life)
        if (changed || v.fled) { v.fled = false; once(f, c.stun, 0.05, 0.9); }
        else if (f.current && !f.current.isRunning() || f.current === f.actions[v.idle]) loop(f, v.idle, 0.25, 0.6);
        f.body.rotation.z = Math.sin(this.time * 3.1) * DAZED; f.body.rotation.x = DAZED + Math.sin(this.time * 2.3) * DAZED * 0.6;
        break;
      case 'dead':
        if (changed) { once(f, v.death, 0.05, (e.type === 'goblin' ? 1.6 : 1.3) * (v.death === 'UAL_Death' ? 1.6 : 1)); v.deadT = 0; } // (the library's fall is long: quickened)
        v.deadT += dt;
        { const a = f.actions[v.death], u = a ? Math.min(1, a.time / a.getClip().duration) : 0; v.lift = (v.gait ? v.gait[v.death === 'UAL_Death' ? 'lie2' : 'lie'] : 0) * f.tall * u * u; } // (down onto the ground, not into it or above it)
        this.drawSparkle(v, e, x, z);
        if (!f.actions[c.death]) { v.shadow.visible = false; f.root.position.y = -v.deadT * 2.2; break; } // (a tentacle sinks back under the water)
        v.shadow.visible = v.deadT < 2.5; // (then it lies there: layBody)
        break;
      default:
        f.root.scale.setScalar(1);
        // (Pacing about camp at a walk: the run slowed to match, not a sprint on the spot.)
        v.roarT += dt;
        if (v.gave?.how === 'parry' && moveOf(f, '1H_Melee_Attack_Slice_Diagonal')) { // (its own blade across yours, on the move or not)
          const clip = d.clipAttack.startsWith('2H') ? '2H_Melee_Attack_Slice' : '1H_Melee_Attack_Slice_Diagonal', time = 0.24 + v.gave.t;
          if (moved > 0.5) runAndScrub(f, c.run, c.runScale, clip, time, 0.06); else scrub(f, clip, time, 0.06);
        } else if (moved > (e.march ? 0.15 : 0.5)) this.stride(v, moved, c, e.state === 'idle' && !!(e.march || e.wander)); // (slowing for one behind, a patrol still walks)
        else if (v.turned && !ALOFT.has(v.type) && (v.gait?.walk || v.gait?.run) && d.speed > 0) { v.pace = 0; loop(f, walkOf(f, c), 0.12, Math.max(PIVOT.least, Math.min(PIVOT.most, (v.turning ?? 0) * PIVOT.pace))); }
        else if (v.roarT < ROAR && moveOf(f, 'Taunt')) scrub(f, 'Taunt', v.roarT / ROAR * moveOf(f, 'Taunt')!.getClip().duration, 0.12);
        else loop(f, clipFor(v.ways) ?? v.idle, 0.2);
    }
    if (e.state !== 'dead') { const run = f.current === f.actions[c.run] ? f.current : null, up = run && v.gait?.dips ? dipAt(v.gait, run.time / run.getClip().duration) * f.tall : 0; v.lift += (up - v.lift) * Math.min(1, dt * 14); }
    f.body.position.y = v.footing + v.lift;
  }

  /** Going at `speed` m/s: its run, or its walk where that suits the pace, played so its feet hold the ground. */
  private stride(v: { fig: Figure; pace: number; gait: Gait | null; type: EnemyType }, speed: number, c = CLIPS[v.type], easy = false) {
    const f = v.fig;
    v.pace = v.pace ? v.pace + (speed - v.pace) * 0.12 : speed;
    const go = v.gait && goAt(v.gait, f.tall, v.pace, easy);
    if (!go) { loop(f, c.run, 0.15, c.runScale * Math.max(0.45, Math.min(1.6, speed / ENEMIES[v.type].speed))); return; }
    const clip = go.way === 'run' ? c.run : go.way === 'jog' ? 'Jogging' : walkOf(f, c);
    loop(f, clip, 0.2, Math.max(go.rate, go.way === 'run' ? Math.min(0.6, c.runScale) : 0)); // (never so slow a run that it floats)
  }

  /** A rival adventurer: a Rogue all but unseen till he strikes, and any of them cheering over you if you fall to them. */
  private drawRival(v: EnemyView, e: Enemy, s: State) {
    if (e.rival!.cls === 'rogue') {
      const a = e.state === 'idle' && s.phase === 'fight' ? 0.3 : 1;
      if (v.seen !== a) {
        v.seen = a; v.shadow.visible = a === 1;
        v.fig.body.traverse(o => {
          const m = o as THREE.Mesh; if (!m.isMesh || o.userData.shell) return;
          for (const x of Array.isArray(m.material) ? m.material : [m.material]) { x.userData.solid ??= !x.transparent; if (x.userData.solid) { x.transparent = a < 1; x.opacity = a; x.needsUpdate = true; } }
        });
      }
    }
    if (s.phase === 'dead' && e.state === 'idle') loop(v.fig, 'Cheer', 0.2);
  }
  /** What happens in a raid's fight of its own kind (encounters.ts): the ships' guns, the ice on them, the dragon healed. */
  private fightLook(e: Extract<GameEvent, { type: 'fight' }>, at: (x: number, z: number, y?: number) => THREE.Vector3, guns: Vec[]) {
    const to = e.to ?? e.pos, ship = e.boss === 'overlord';
    if (e.what === 'on') sfx.cue('s_shout', 0.6);
    else if (e.what === 'wave') { this.fx.ring(at(e.pos.x, e.pos.z), 3, ship ? 0xffa040 : 0x8a60ff, 0.6, 0.3); if (ship) { sfx.cue('s_leap', 0.5); this.fx.smoke.puff(e.pos.x, e.pos.z, 1.6, 10, 0x8a8078, { size: 1.3, up: 0.8, out: 1, alpha: 0.4 }); } }
    else if (e.what === 'volley') { // (your gun, and their deck under it)
      sfx.cue('s_blast', 0.7); setTimeout(() => sfx.cue('s_meteor', 0.7), 260); buzz([30, 40, 70]); this.fx.kick(0.55);
      this.fx.pop(at(e.pos.x + 1.6, e.pos.z, 1.1), 0.7, 0xffb050); this.fx.streak(at(e.pos.x + 1.6, e.pos.z, 1.1), at(to.x, to.z, 1.4), 0xffc060); this.fx.scorch(to.x, to.z, 2.6, 0xff7a20); this.fx.embers(to.x, to.z, 2.2, 16, 0xffa040);
    } else if (e.what === 'heal') { sfx.cue('s_heal', 0.45); this.fx.streak(at(e.pos.x, e.pos.z, 0.8), at(to.x, to.z, 1.6), 0x70ff90); this.fx.ring(at(to.x, to.z), 5, 0x60ff90, 0.7, 0.3); this.fx.embers(to.x, to.z, 3.4, 16, 0x90ffb0); }
    else if (e.what === 'ice') { sfx.cue('s_freeze', 0.8); buzz([60, 40, 60]); for (const q of guns) { this.fx.scorch(q.x, q.z, 2, 0x90e0ff); this.fx.ring(at(q.x, q.z), 2.4, 0xb0ecff, 0.7, 0.3); } }
    else if (e.what === 'thaw') { sfx.cue('s_wardBreak', 0.7); for (const q of guns) this.fx.embers(q.x, q.z, 1.8, 14, 0xc0f0ff); }
    else if (e.what === 'rocket') { sfx.cue('s_blast', 0.8); buzz([20, 20, 90]); this.fx.kick(0.35); this.fx.scorch(e.pos.x, e.pos.z, 1.8, 0xff8a30); this.fx.smoke.puff(e.pos.x, e.pos.z, 1.2, 14, 0xa89c90, { size: 1.6, up: 1.4, out: 1.2, alpha: 0.5 }); }
    else if (e.what === 'won' && e.boss === 'valithria') { this.fx.ring(at(e.pos.x, e.pos.z), 9, 0x70ff90, 1.4, 0.4); this.fx.embers(e.pos.x, e.pos.z, 6, 50, 0x90ffb0); }
  }
  /** The next rival's model fetched, and rounded out, before he's in sight (RIVAL.ahead). */
  private rivalAhead(s: State) {
    const n = s.rival; if (!n || n.m > 250) return;
    const key = figureOf(n.who.cls, n.who.race);
    if (this.rivalKey === key) return;
    this.rivalKey = key; requestMob(key); if (n.who.cls === 'druid') requestMob(rivalForm(n.who.race, n.who.seed));
  }
  private rivalKey = '';
  /** The gunships' two rocket packs, lit while there's one to take: yours with your guns frozen, theirs once their mage is dead. */
  private pads: THREE.Mesh[] = [];
  private drawPads(s: State) {
    const f = s.fight?.boss === 'overlord' ? s.fight : null, at = padsHere(s), lit = !f || !at || !!f.frozen === !!f.over ? -1 : f.over ? 1 : 0;
    if (lit < 0) { for (const p of this.pads) p.visible = false; return; }
    if (!this.pads.length) { this.pads = [0, 1].map(() => this.pool(2.6, 0xffa040, 0.6)); this.scene.add(...this.pads); }
    this.pads.forEach((p, k) => { p.visible = k === lit; p.position.set(at![k].x, 0.06, at![k].z); (p.material as THREE.MeshBasicMaterial).opacity = 0.55 + 0.3 * Math.sin(this.time * 4); });
  }

  /** Valithria Dreamwalker on her ring of runes: asleep till she's healed, then up on her feet. (Nobody can aim at her, so she's no enemy of the engine's.) */
  private dream: { fig: Figure; shadow: THREE.Mesh; seed: number } | null = null;
  private drawDream(s: State, dt: number) {
    if (this.dream && this.dream.seed !== s.worldSeed) { this.scene.remove(this.dream.fig.root, this.dream.shadow); freeFigure(this.dream.fig.root); this.dream = null; }
    const z = zone(s.worldSeed), i = z.kind === 'icecrowncitadel' ? z.camps.findIndex(c => c.enemies[0] === 'valithria') : -1; if (i < 0) return;
    const { x, z: y } = z.marks?.find(m => m.kind === 'dg_icc_dream') ?? z.camps[i], near = Math.hypot(s.player.pos.x - x, s.player.pos.z - y) < 60;
    if (!this.dream) {
      if (!near || !enemyReady('valithria', 0)) return;
      const fig = enemyFigure('valithria'), shadow = this.blob(4.2); markMob(fig.materials); this.scene.add(fig.root);
      fig.root.position.set(x, DAIS, y); fig.root.rotation.y = -0.75; shadow.position.set(x, 0.03, y); this.dream = { fig, shadow, seed: s.worldSeed };
    }
    const { fig, shadow } = this.dream; fig.root.visible = shadow.visible = near; if (!near) return;
    loop(fig, s.camps[z.camps[i].id]?.status === 'cleared' ? 'Idle' : 'Sleep', fig.current ? 1.2 : 0); fig.mixer.update(dt);
  }

  /** The Hunter's pet: made when it's out (again if she tames another), running, biting, lying where it fell. */
  private drawPet(prev: State, cur: State, alpha: number, dt: number, realDt: number) {
    const pt = cur.pet;
    if (this.pet && (!pt || pt.family !== this.pet.family || pt.look !== this.pet.look)) { this.scene.remove(this.pet.fig.root, this.pet.shadow); freeFigure(this.pet.fig.root); this.pet = null; }
    if (!pt) return;
    const fam = PET_FAMILIES[pt.family], as = petDrawn(pt.family, pt.look), type = as.type;
    if (!this.pet && fam.totem) { // (the Shaman's Searing Totem: the red canyons' totem, still, a fire glow at its top)
      const root = new THREE.Group(), body = new THREE.Group(); root.add(body); this.scene.add(root);
      void propGroup('lm_totem').then(m => { m.scale.setScalar(0.42); body.add(m); });
      const glow = new THREE.Mesh(new THREE.SphereGeometry(0.22, 10, 8), new THREE.MeshBasicMaterial({ color: 0xff8a2a, transparent: true, opacity: 0.8, blending: THREE.AdditiveBlending, depthWrite: false }));
      glow.position.y = 1.5; body.add(glow);
      const fig: Figure = { root, body, key: 'tentacle', tall: 2, mixer: new THREE.AnimationMixer(body), actions: {}, current: null, materials: [], reach: 3 };
      this.pet = { fig, family: pt.family, shadow: this.blob(fam.radius * 1.4), lastPos: new THREE.Vector2(pt.pos.x, pt.pos.z), biteT: 9, down: false, flashT: 0, type: fam.model, pace: 0, gait: gaitOf(fam.model), foot: fig.body.position.y };
    }
    if (this.pet && fam.totem) { const r = this.pet.fig.root; r.position.set(pt.pos.x, 0, pt.pos.z); r.rotation.y = pt.facing; this.pet.shadow.position.set(pt.pos.x, 0.06, pt.pos.z); return; }
    if (!this.pet) { void request([as.model]); if (!ready(as.model)) return; } // (kept for good; its model still on its way)
    if (!this.pet) {
      const fig = makeFigure(as.model, as.height);
      this.scene.add(fig.root);
      const shadow = this.blob(fam.radius * 1.1);
      this.pet = { fig, family: pt.family, look: pt.look, shadow, lastPos: new THREE.Vector2(pt.pos.x, pt.pos.z), biteT: 9, down: false, flashT: 0, type, pace: 0, gait: gaitOf(type), foot: fig.body.position.y };
    }
    const v = this.pet, f = v.fig, p0 = prev.pet ?? pt, jump = Math.hypot(pt.pos.x - p0.pos.x, pt.pos.z - p0.pos.z) > 8;
    const x = jump ? pt.pos.x : lerp(p0.pos.x, pt.pos.x, alpha), z = jump ? pt.pos.z : lerp(p0.pos.z, pt.pos.z, alpha);
    const wet = ALOFT.has(type) ? 0 : wetAt(x, z); if (wet > 0.02) this.fx.ripples.wade('pet', x, z, Math.min(1, fam.radius), wet, dt, inTar(x, z));
    f.root.position.set(x, wet ? -sunk(x, z, f.tall, pt.state === 'down') : 0, z); f.root.rotation.y = lerpAngle(p0.facing, pt.facing, alpha);
    v.shadow.position.set(x, 0.06, z); v.shadow.visible = wet < SHADE_WET;
    const moved = Math.hypot(x - v.lastPos.x, z - v.lastPos.y) / Math.max(dt, 1e-4);
    v.lastPos.set(x, z);
    const c = CLIPS[type];
    v.biteT += dt;
    if (pt.state === 'down') { if (!v.down) once(f, c.death, 0.05, 1.3); v.down = true; f.body.position.y += (v.foot + (v.gait?.lie ?? 0) * f.tall - f.body.position.y) * Math.min(1, dt * 5); }
    else {
      v.down = false; f.body.position.y = v.foot;
      const k = blowOf(type), from = Math.max(k.from, k.impact - 0.08); // (it has bitten already: all but at its teeth)
      if (v.biteT < Math.max(0.3, k.to - from)) scrub(f, k.clip, from + v.biteT, 0.06);
      else if (moved > 0.5) this.stride(v, moved, c);
      else { v.pace = 0; loop(f, c.idle, 0.2); }
    }
    f.mixer.update(dt);
    v.flashT = Math.max(0, v.flashT - realDt);
    flash(f, v.flashT > 0 ? 0.5 : pt.boost ? 0.26 + 0.08 * Math.sin(this.time * 6) : 0, 0xff3020); // (Bestial Wrath: red with it)
  }

  /** 'behind': WoW's third person, the camera following behind him as he turns; 'top': the original high Diablo
   *  Immortal view, always looking north. A setting (Settings → Camera), so it's one tap back. */
  cameraMode: 'behind' | 'top' = 'top';
  /** Take up a view (Settings → Camera); the one behind him starts squarely behind the way he faces. */
  setCamera(mode: 'behind' | 'top') {
    if (mode === this.cameraMode) return;
    this.cameraMode = mode; this.camYaw = this.heading = this.player.root.rotation.y; this.yawVel = 0; this.turning = false; this.offT = 0; this.looked = false;
    HAZE.on.value = mode === 'behind' ? 1 : 0; this.lightKey = ''; this.eye.small = mode === 'behind';
    this.eye.again();
  }
  /** How far out the camera sits: 1 as designed, less is closer (1 / Settings → Zoom). */
  get zoom() { return this.away; }
  set zoom(z: number) { if (z === this.away) return; this.away = z; OUT.value = Math.max(1, z); this.castAs(); this.eye.again(); }
  private away = 1;
  /** The sun's shadows fall as far as the screen shows. */
  private castAs() { const c = this.sun.shadow.camera, k = OUT.value; Object.assign(c, { left: -20 * k, right: 20 * k, top: 26 * k, bottom: -14 * k, near: 1, far: 70 }); c.updateProjectionMatrix(); }
  /** The way the camera looks (radians, as the engine's facing: 0 = +z), eased round behind him. */
  camYaw = Math.PI;
  private lastCam = new THREE.Vector3();
  private camH = 0;
  private heading = Math.PI; private yawVel = 0; private offT = 0; private turning = false; private stillT = 0; private looked = false;
  /** The arrow keys are held (and no drag is turning the camera): it stays squarely behind the way he faces, as WoW's
   *  does when the keyboard turns him (easing round at `follow`), whichever way he's going (backing off too). */
  follow = false;
  /** A drag is turning the camera (the arrows' look): it stays where the thumb puts it, as WoW's under the mouse. */
  hold = false;
  /** How far the camera looks down (radians; the arrows' drag tilts it, CAM_BEHIND's own angle till then). */
  private pitch = Math.atan2(CAM_BEHIND.up, CAM_BEHIND.back);
  /** Tilt the camera by hand (the arrows' drag up or down: up the screen looks up, so the camera sinks). */
  tilt(d: number) { if (this.cameraMode === 'behind') this.pitch = Math.max(CAM_BEHIND.pitchMin, Math.min(CAM_BEHIND.pitchMax, this.pitch - d)); }
  /** Turn the camera round him by hand (a swipe above him): it stays there till he runs off another way (it doesn't
   *  settle back behind him while he stands). */
  look(dYaw: number) {
    if (this.cameraMode !== 'behind') return;
    const wrapA = (a: number) => Math.atan2(Math.sin(a), Math.cos(a));
    this.camYaw = wrapA(this.camYaw + dYaw); this.heading = this.camYaw; this.yawVel = 0; this.turning = false; this.offT = 0; this.looked = true;
  }
  private updateCamera(px: number, pz: number, facing: number, dt: number) {
    // Follow the warrior exactly, with no lag as he sets off (Steve, 2026-12-17: it used to ease after him); only the
    // height still eases, so it rides over the ground smoothly.
    const k = 1 - Math.exp(-dt * 7);
    this.camPos.x = px;
    this.camPos.z = pz;
    const s = this.fx.shake;
    if (this.cameraMode === 'behind') {
      // Swing round behind the way he's running, or once he's stood a moment the way he faces (CAM_BEHIND above),
      // then sit back and up, looking at a point just ahead of him.
      const C = CAM_BEHIND, mx = px - this.lastCam.x, mz = pz - this.lastCam.z, moving = dt > 0 && Math.hypot(mx, mz) > dt * 1.5;
      this.lastCam.set(px, 0, pz);
      const wrapA = (a: number) => Math.atan2(Math.sin(a), Math.cos(a));
      if (this.hold) { this.heading = this.camYaw; this.yawVel = 0; this.turning = false; this.offT = 0; this.stillT = 0; }
      else if (this.follow) {
        this.camYaw = wrapA(this.camYaw + wrapA(facing - this.camYaw) * (1 - Math.exp(-dt * C.follow)));
        this.heading = this.camYaw; this.yawVel = 0; this.turning = false; this.offT = 0; this.looked = false; this.stillT = 0;
      } else if (moving) { const h = Math.atan2(mx, mz); this.heading += wrapA(h - this.heading) * (1 - Math.exp(-dt * C.heading)); this.stillT = 0; this.looked = false; }
      else { this.heading = this.camYaw; this.stillT += dt; } // (so setting off again starts from where it looks)
      let goal = 0;
      if (this.follow || this.hold) { /* (squarely behind him, or where the thumb holds it: above) */ } else if (moving) {
        const off = wrapA(this.heading - this.camYaw);
        if (Math.abs(off) > C.start) this.offT += dt; else if (!this.turning) this.offT = 0;
        if (this.offT >= C.wait) this.turning = true;
        if (this.turning && Math.abs(off) < C.stop) this.turning = false;
        goal = this.turning ? off : 0;
      } else {
        this.offT = 0; this.turning = false;
        const off = wrapA(facing - this.camYaw);
        if (!this.looked && this.stillT >= C.settle && Math.abs(off) > C.stop) goal = off;
      }
      if (!this.follow && !this.hold) {
        this.yawVel += (C.spring * C.spring * goal - 2 * C.spring * this.yawVel) * dt;
        this.yawVel = Math.max(-C.most, Math.min(C.most, this.yawVel));
        this.camYaw = wrapA(this.camYaw + this.yawVel * dt);
      }
      if (this.camera.fov !== C.fov) { this.camera.fov = C.fov; this.camera.updateProjectionMatrix(); }
      const fx = Math.sin(this.camYaw), fz = Math.cos(this.camYaw);
      const z = this.zoom * (1 + 0.5 * this.alt / FLIGHT.alt), gh = this.camH = this.camH + (heightAt(this.camPos.x, this.camPos.z) + this.alt - this.camH) * k; // (rising and falling with the ground, eased; up with the gryphon, and further back)
      const far = Math.hypot(CAM_BEHIND.back, CAM_BEHIND.up), back = far * Math.cos(this.pitch), up = far * Math.sin(this.pitch);
      const cx = this.camPos.x - fx * back * z, cz = this.camPos.z - fz * back * z;
      this.camera.position.set(cx + s.x, Math.max(gh + up * z, heightAt(cx, cz) + CAM_BEHIND.over) + s.y, cz + s.z); // (never in the hill behind him)
      this.camera.lookAt(this.camPos.x + fx * CAM_BEHIND.ahead, gh + CAM_BEHIND.lookY, this.camPos.z + fz * CAM_BEHIND.ahead);
      return;
    }
    this.camYaw = Math.PI; // (looking north)
    if (this.camera.fov !== TOP_FOV) { this.camera.fov = TOP_FOV; this.camera.updateProjectionMatrix(); }
    // About 50° down and far back, so characters are small on screen as in Diablo Immortal.
    const gh = this.camH = this.camH + (heightAt(this.camPos.x, this.camPos.z) + this.alt - this.camH) * k;
    const zoom = this.zoom * (1 - 0.09 * this.fx.dings.punch); // (in a little as a level lands)
    this.camera.position.set(this.camPos.x + s.x, gh + TOP.up * zoom + s.y, this.camPos.z + TOP.back * zoom + s.z);
    this.camera.lookAt(this.camPos.x + s.x * 0.5, gh, this.camPos.z + TOP.look);
  }

  /** Turn events into feel: sound, buzz, sparks, flashes, shake, numbers. Returns hit-stop seconds wanted. */
  /** Show the weapon he has on in his hand. */
  /** What's worn, on the warrior, holding the weapons of the style he's fighting in. */
  dress(worn: Partial<Record<GearSlot, Item>>, style: Style) { const shoots = worn.ranged?.weapon; this.gun = this.cls === 'archer' && shoots === 'gun'; this.bow = shoots !== 'crossbow' && !this.gun; sfx.armed(this.gun); dress(this.player, worn, style, this.cls); }
  /** The weapon's trail (it still tracks the hand when another weapon is shown). */
  private trailOf(cls: ClassId) { return new SwordTrail(this.player.body.getObjectByName(figureOf(cls).startsWith('rogue') ? 'Knife' : figureOf(cls).startsWith('mage') ? '2H_Staff' : '1H_Sword')!); }

  /** Camps that have called out at you (cleared once all of them are back at rest, so a camp that leashes home calls
   *  again next time). */
  private called = new Set<number>();
  /** A camp turning on you: the nearest of it calls out (its family's voice). */
  /** An ability used: its own sound (skillSounds.ts), or his pet's cry. The eight whose sound comes with what they set
   *  off (Charge, Thunder Clap, the traps) wait for that. */
  private abilitySound(id: AbilityId, s: State) {
    if (SKILL_SOUNDS[id as SkillId]?.pet && s.pet) sfx.voice(petDrawn(s.pet.family, s.pet.look).type, 'a');
    if (id === 'charge' || id === 'thunderclap' || id === 'trap') return;
    const own = MOVE_SOUNDS[ownMove(this.cls, id)];
    if (own) sfx.cue(own, id === 'heroic' || id === 'cleave' ? 0.35 : 0.6, { delay: id === 'heroic' || id === 'cleave' ? 0 : 0.1 }); // (as the blow lands, near enough)
  }
  private campCalls(s: State) {
    const busy = new Map<number, Enemy>();
    for (const e of s.enemies) {
      if (e.state === 'dead' || e.state === 'lying' || e.state === 'spawn' || e.state === 'idle' || e.state === 'home') continue;
      const o = busy.get(e.camp), d = (x: Enemy) => Math.hypot(x.pos.x - s.player.pos.x, x.pos.z - s.player.pos.z);
      if (!o || d(e) < d(o)) busy.set(e.camp, e);
    }
    for (const c of this.called) if (!busy.has(c)) this.called.delete(c);
    for (const [c, e] of busy) if (!this.called.has(c)) { this.called.add(c); sfx.voice(voiceOf(e), 'a'); }
  }

  /** What a quest has paid, floating up a moment after it's handed in: over you or, the board's card still up, off its top edge (`above` it, px). */
  private reward(pos: THREE.Vector3, label: string, cls: string, above: number) {
    setTimeout(() => {
      const card = document.querySelector('#questcard:not([hidden]) .card.board');
      if (card) this.fx.textOver(card.getBoundingClientRect().top - above, label, cls); else this.fx.text(pos, label, cls);
    }, 350);
  }

  private where = () => this.player.root.position;
  /** The lesser dings: an achievement, a new standing with a faction (each as its banner comes up, main.ts). */
  ding(kind: 'achieve' | 'standing') {
    if (kind === 'achieve') { sfx.achievement(); buzz([15, 255, 60, 40, 80]); } else { sfx.standing(); buzz([10, 260, 50]); }
    this.fx.dings.play(kind, this.where); this.companion.cheer();
  }

  handle(events: GameEvent[], s: State): { hitstop: number; slowmo: boolean } {
    let hitstop = 0, slowmo = false;
    const at = (x: number, z: number, y = 1) => new THREE.Vector3(x, y, z);
    const p = s.player, under = events.some(e => e.type === 'levelUp') ? 1.6 : 0; // (what a quest paid, m lower: clear of a new level's banner)
    for (const e of events) {
      switch (e.type) {
        case 'swing': sfx.swing(e.with === 'auto' ? (e.hand === 'off' ? 1 : 0) : 2); break;
        case 'hit': {
          const v = this.enemies.get(e.id);
          if (v) v.flashT = e.heavy ? 0.1 : 0.07;
          if (v && e.kind !== 'bleed' && e.kind !== 'thorns') { const d = Math.hypot(e.pos.x - p.pos.x, e.pos.z - p.pos.z) || 1, k = Math.min(JOLT.most, (e.kind === 'pet' ? 0.35 : e.heavy ? JOLT.heavy : e.kind === 'strike' ? 0.5 : 0.75) * (e.crit ? 1.4 : 1)); v.jolt = { x: (e.pos.x - p.pos.x) / d, z: (e.pos.z - p.pos.z) / d, k: v.jolt && v.jolt.t < 0.05 ? Math.max(k, v.jolt.k) : k, t: 0 }; }
          if (e.kind === 'pet') {
            // Her pet's bite: smaller, softer than her own hits (no shake or buzz), its number in a pet's colour.
            const w = at(e.pos.x, e.pos.z, 1);
            this.fx.sparksAt(w, new THREE.Vector3(0, 0.4, 0), 5, 0xffd8a0);
            this.fx.text(w, String(shownHit(e.damage, e.level)), e.crit ? 'pet crit' : 'pet', v?.bar);
            sfx.hit(false, 0.4);
            break;
          }
          const dir = new THREE.Vector3(e.pos.x - p.pos.x, 0, e.pos.z - p.pos.z).normalize();
          const where = at(e.pos.x, e.pos.z, 1);
          this.fx.sparksAt(where, dir, e.heavy ? 14 : 7, e.kind === 'overpower' ? 0xffd27a : 0xfff0c0);
          // WoW's numbers over the target: white for a plain auto attack (swing or shot), yellow for an ability or spell,
          // smaller for a bleed's tick; a crit the same colour, much bigger, slammed in then held before it rises.
          const auto = (e.kind === 'strike' && !isCaster(this.cls)) || e.kind === 'thorns';
          this.fx.text(where, String(shownHit(e.damage, e.level)), `dmg${auto ? '' : ' yel'}${e.kind === 'bleed' ? ' dot' : ''}${e.crit ? ' crit' : ''}`, v?.bar);
          if (e.kind === 'charge') { this.looks.land(ownMove(this.cls, 'charge'), this.spot(e.pos)); if (this.cls !== 'paladin') { this.fx.smoke.puff(p.pos.x, p.pos.z, 0.8, 5, this.fx.rubble.dust(), { size: 0.85, out: 1.4, alpha: 0.45 }); this.fx.rubble.chips(p.pos.x, p.pos.z, 0.7, 6); if (this.cls === 'knight') sfx.chargeHit(); else sfx.cue(this.cls === 'druid' ? 's_bleed' : 's_stun'); } } // (Hammer of Justice: its landing is the hammer's own sound)
          else if (e.kind !== 'strike' || !isCaster(this.cls)) sfx.hit(e.heavy, e.kind === 'strike' && this.cls === 'archer' ? 0.6 : 1); // (a spell's landing is its own sound; an arrow's bites softer)
          this.fx.kick(e.kind === 'overpower' ? 0.75 : e.heavy ? 0.4 : 0.18);
          buzz(e.kind === 'overpower' ? 45 : e.heavy ? 22 : 10);
          hitstop = Math.max(hitstop, e.hitstop);
          break;
        }
        case 'petBite': sfx.cue('s_bite', 0.45); if (this.pet) this.pet.biteT = 0; break;
        case 'petHurt': if (this.pet) this.pet.flashT = 0.08; break;
        case 'petDown': this.fx.text(at(s.pet?.pos.x ?? p.pos.x, s.pet?.pos.z ?? p.pos.z, 1.4), 'Your pet has fallen', ''); if (s.pet) sfx.voice(petDrawn(s.pet.family, s.pet.look).type, 'd'); break;
        case 'kill': { sfx.kill(); const k = s.enemies.find(x => x.id === e.id); if (k) sfx.voice(voiceOf(k), 'd'); break; }
        case 'grip': this.fx.smoke.puff(e.from.x, e.from.z, 0.5, 5, this.fx.rubble.dust(), { size: 0.7, alpha: 0.5 }); break;
        case 'charge': if (this.cls === 'knight') sfx.charge(); else sfx.cue(MOVE_SOUNDS[ownMove(this.cls, 'charge')] ?? 's_leap'); this.fx.smoke.puff(p.pos.x, p.pos.z, 0.5, 4, this.fx.rubble.dust(), { size: 0.8, alpha: 0.42 }); this.fx.ring(at(p.pos.x, p.pos.z), 0.9, 0xffffff, 0.25, 0.1, 0.5); break;
        case 'shot': if (e.mine && e.kind !== 'arrow' && e.kind !== 'spell' && e.kind !== 'hammer') break; sfx.cast(missileOf(e.kind, e.ability, this.cls)); if (this.gun && e.mine && e.kind === 'arrow') this.muzzle(p); break; // (a reflected shot makes no new sound)
        case 'shoot': if (!(this.act?.t === 0 && isCaster(this.cls))) this.shotAt = 0; break; // (a spell's cast from the hand: the wand looses nothing)
        case 'shotHit': sfx.land(missileOf(e.kind, e.ability, this.cls));
          if (e.ability && skillOf(e.ability)) break; // (its 'skill' shows it)
          if (this.cls === 'warlock' && e.ability === 'multishot') { this.fx.sparksAt(at(e.pos.x, e.pos.z, 0.5), new THREE.Vector3(0, 0.9, 0), 12, 0xff5a10); this.fx.ring(at(e.pos.x, e.pos.z), 1.1, 0xff3a08, 0.35, 0.45); this.fx.scorch(e.pos.x, e.pos.z, 1.2, 0xff6a18); break; } // (a fireball bursting on it)
          if (e.ability && this.looks.land(ownMove(this.cls, e.ability), this.spot(e.pos))) break;
          this.fx.sparksAt(at(e.pos.x, e.pos.z, 1.1), new THREE.Vector3(0, 0.5, 0), 8, e.kind === 'spell' ? thrownLook(this.cls, undefined).colour : e.kind === 'fireball' ? 0xff8a30 : e.kind === 'waterbolt' ? 0x70e0ff : e.kind === 'lightning' ? 0xc8f4ff : e.kind === 'rock' ? 0xb0a070 : e.kind === 'hex' ? 0x80ff60 : e.kind === 'shadow' ? 0xb070ff : e.kind === 'moonfire' ? 0xffb0f0 : 0xfff0c0); break;
        case 'miss': {
          // Your blow missed, resisted, dodged or parried: the word over it, and a clink for a parry.
          const v = this.enemies.get(e.id);
          if (e.how === 'parry') sfx.blocked();
          this.fx.text(at(e.pos.x, e.pos.z, 0.3), e.how === 'dodge' ? 'Dodge' : e.how === 'parry' ? 'Parry' : e.how === 'resist' ? 'Resist' : 'Miss', 'miss');
          // (It gives way: aside from a blow dodged, its own weapon knocking yours off, a flinch as one goes wide. A spell resisted only glints.)
          if (v && e.how === 'resist') v.flashT = 0.04;
          else if (v) { v.gave = giveWay(e.how as Give['how'], p.pos, e.pos, Math.random() < 0.5 ? 1 : -1); if (e.how === 'parry') this.fx.sparksAt(at((p.pos.x + e.pos.x) / 2, (p.pos.z + e.pos.z) / 2, 1.2), new THREE.Vector3(0, 1, 0), 8, 0xfff6c0); }
          break;
        }
        case 'dodge': this.yields(e.id, 'dodge', s); this.fx.text(at(p.pos.x, p.pos.z), 'Dodge', 'miss'); sfx.swing(1); break;
        case 'venom': { // a poisoned blade bites: green drops flung off it
          const v = this.enemies.get(e.id); if (!v) break;
          const o = v.fig.root.position; for (let k = 0; k < 3; k++) this.fx.marks.add('drop', o.x + (Math.random() - 0.5) * 0.7, 0.8 + Math.random() * 0.5, o.z + (Math.random() - 0.5) * 0.7, 0.1 + Math.random() * 0.07, 0x70d828, { core: 0xf4ffd0, life: 0.5, vy: 1.1 });
          break;
        }
        case 'sunder': { // its armour cracks: a clank, a flash and the word over it
          const v = this.enemies.get(e.id);
          sfx.blocked(); if (v && e.n > (v.stk ?? 0) && e.n === ABILITIES.sunder.stacks) this.fx.text(at(e.pos.x, e.pos.z, 0.3), `${e.n} stacks`, 'parry'); this.fx.ring(at(e.pos.x, e.pos.z, -0.9), 1.2, 0x9ab0c8, 0.3, 0.14); buzz(8);
          if (v) { v.flashT = 0.06; v.stk = e.n; }
          break;
        }
        case 'overpowerReady': this.fx.text(at(p.pos.x, p.pos.z, 0.4), CLASS_UI[this.cls].proc, 'parry'); buzz(10); break;
        case 'daze': { sfx.cue('s_stun', 0.35); const v = this.enemies.get(e.id); this.fx.text(at(e.pos.x, e.pos.z, 0.3), CLASS_UI[this.cls].daze, 'parry'); if (v) v.flashT = 0.06; break; }
        case 'trap': // Frost Trap springs: a cold ring out to its reach and a flurry of frost
          sfx.cue(MOVE_SOUNDS[ownMove(this.cls, 'trap')] ?? 's_freeze', 0.8, { wet: 0.2 }); buzz(20); this.trapMesh.visible = false;
          if (this.looks.land(ownMove(this.cls, 'trap'), { x: e.pos.x, z: e.pos.z, k: 1 }, e.radius)) break;
          this.fx.ring(at(e.pos.x, e.pos.z), e.radius, CLASS_UI[this.cls].spell && this.cls !== 'mage' ? CLASS_UI[this.cls].spell! : 0x8ad8ff, 0.5, 0.35);
          if (this.cls === 'mage' || this.cls === 'archer') this.fx.rubble.ring(e.pos.x, e.pos.z, e.radius * 0.6, 0.9, true);
          this.fx.sparksAt(at(e.pos.x, e.pos.z, 0.4), new THREE.Vector3(0, 0.8, 0), 22, CLASS_UI[this.cls].spell && this.cls !== 'mage' ? CLASS_UI[this.cls].spell! : 0xc8f0ff);
          break;
        case 'shieldUp': { const q = this.player.root.position; this.fx.ring(new THREE.Vector3(q.x, 0.1, q.z), 1.3, this.cls === 'mage' ? 0xa070ff : 0xffe890, 0.4, 0.3); sfx.cue('s_ward', 0.55); break; }
        case 'shieldHit': sfx.cue(e.left <= 0 ? 's_wardBreak' : 's_wardHit', e.left <= 0 ? 0.7 : 0.4); this.bubble.material.uniforms.hit.value = 1; if (e.left <= 0) { const q = this.player.root.position; this.fx.text(new THREE.Vector3(q.x, 2.2, q.z), 'Shield broken', 'miss'); } else { const q = this.player.root.position; this.fx.text(new THREE.Vector3(q.x, 2.0, q.z), 'Absorbed', 'miss'); } break;
        case 'throw': sfx.swing(1); break;
        case 'channel': // (a tick of it; a skill's shows itself, as do missiles as they land)
          if (!CHANNELS[e.id]?.beam) break;
          if (!skillOf(e.id)) this.looks.land(e.id, this.spot(e.pos));
          sfx.cue('land_shadow', 0.4, { rate: 0.9 + e.n * 0.06 });
          break;
        case 'skill': case 'falling': case 'ground': case 'setBonus': this.skillFx.event(e, p.pos); break;
        case 'ability':
          this.act = { id: ownMove(this.cls, e.id), t: 0 };
          if (CHANNELS[this.act.id]) this.looks.channel = ++this.channels;
          if (this.cls === 'archer' && (e.id === 'volley' || e.id === 'scatter')) this.shotAt = 0; // (loosed all the same, though no arrow of hers is followed)
          this.storm = Math.max(this.storm, stormOf(e.id));
          this.skillFx.event(e, p.pos);
          { const id = ownMove(this.cls, e.id), base = TWIN[id] ?? id, flying = s.shots.filter(sh => sh.mine && sh.ability === base && (sh.direct || Math.hypot(sh.pos.x - p.pos.x, sh.pos.z - p.pos.z) < 2)).map(sh => s.enemies.find(x => x.id === sh.target)).filter(x => !!x).map(x => this.spot(x.pos)); // (whom it's on its way to)
            const t = s.enemies.find(x => x.id === p.target); this.looks.cast(id, t ? this.spot(t.pos) : flying[0] ?? null, flying); }
          if (this.cls === 'warlock' && ownMove(this.cls, e.id) === 'rainoffire') { // (and on the ground between them)
            const falling = s.shots.filter(sh => sh.fall !== undefined), c = falling.find(sh => sh.target === p.target) ?? falling[0];
            if (c) this.meteors.rain(c.pos, ARPG.area, falling.length);
          }
          this.abilitySound(e.id, s); break;
        case 'shock': {
          // (the Mage's: Shatter's burst in frost)
          const c = CLASS_UI[this.cls].spell ?? 0xffe0a0;
          if (this.cls === 'mage') sfx.cue('s_freeze'); else if (this.cls === 'paladin') sfx.cue('s_light', 0.55); else sfx.blast();
          buzz(35); this.fx.kick(0.5);
          if (this.cls === 'paladin') { this.fx.ring(at(e.pos.x, e.pos.z), e.radius * 0.42, 0xffa226, 0.5, 0.35); break; } // (Consecration: the hallowed ground shows it)
          this.fx.ring(at(e.pos.x, e.pos.z), e.radius, c, 0.5, 0.35); this.fx.scorch(e.pos.x, e.pos.z, e.radius * 0.7, c);
          this.fx.sparksAt(at(e.pos.x, e.pos.z, 0.4), new THREE.Vector3(0, 0.8, 0), 18, c);
          break;
        }
        case 'mount': {
          // Up onto your mount (or down): a puff of dust and the creak of the saddle.
          const pos = this.player.root.position;
          this.fx.ring(new THREE.Vector3(pos.x, 0.05, pos.z), e.on ? 1.6 : 1.1, 0xd8c8a0, 0.45, 0.25, 0.6);
          this.fx.sparksAt(new THREE.Vector3(pos.x, 0.3, pos.z), new THREE.Vector3(0, 0.6, 0), e.on ? 14 : 8, 0xc8b890);
          if (e.on) sfx.mount(); else sfx.dismount();
          buzz(e.on ? 18 : 10);
          break;
        }
        case 'chest': {
          // A treasure chest opened: its lid back, a burst of the item's colour, a chime.
          const c = LOOT_COLOURS[e.item.rarity ?? 'green'], at0 = this.chests.opened(c.beam) ?? at(e.pos.x, e.pos.z, 0);
          if (e.item.rarity === 'blue' || e.item.rarity === 'epic') sfx.epicDrop(); else sfx.drop();
          sfx.chest(); buzz([15, 25, 30]);
          this.fx.ring(at0.clone().setY(at0.y + 0.05), 1.8, c.trail, 0.6, 0.3);
          this.fx.sparksAt(at0.clone().setY(at0.y + 0.7), new THREE.Vector3(0, 2.2, 0), 26, c.trail);
          this.fx.sparksAt(at0.clone().setY(at0.y + 0.7), new THREE.Vector3(0, 1.6, 0), 14, 0xffd860);
          break;
        }
        case 'mats': {
          // A vein, herb or pool picked as you pass: a burst in its colour, and what came of it over your head.
          if (e.from === 'quest' || e.from === 'mob') break;
          const o = at(e.pos.x, e.pos.z, 0), c = GatherNodes.shine(e.from, tierHere(zoneKind(s.worldSeed), s.level));
          sfx.gathered(e.from); buzz([12, 30, 18]);
          this.fx.ring(o.clone().setY(o.y + 0.06), e.from === 'fish' ? 2 : 1.4, c, 0.5, 0.22, 0.7);
          this.fx.sparksAt(o.clone().setY(o.y + 0.7), new THREE.Vector3(0, 1.8, 0), 18, c);
          break;
        }
        case 'proc': {
          // A talent's (a move free, or ready, or saved from death) or an enchantment going off: fire off the blow, life drawn to you, or a gold light as your blows quicken.
          const o = at(e.pos.x, e.pos.z, 0), [c, r] = e.what === 'burn' ? [0xff8a30, 0.9] : e.what === 'drain' ? [0x60e070, 1.1] : e.what === 'free' ? [0x80c8ff, 1.2] : e.what === 'ready' ? [0xffd860, 1.2] : [0xffd860, 1.7];
          this.fx.sparksAt(o.clone().setY(o.y + 1), new THREE.Vector3(0, 1.4, 0), e.what === 'rally' || e.what === 'saved' ? 22 : 10, c);
          this.fx.ring(o.clone().setY(o.y + 0.06), r, c, 0.4, 0.2, 0.6);
          if (e.what === 'rally' || e.what === 'saved') sfx.holy();
          break;
        }
        case 'bodyDrop': if (e.item.rarity === 'epic') sfx.epicDrop(); else sfx.drop(); break; // (into the body: its glitter shows it)
        case 'drop': if (e.item.rarity === 'epic') sfx.epicDrop(); else sfx.drop(); this.launch(e.id, e.from.x, e.from.z, e.pos.x, e.pos.z, e.item.rarity); break;
        case 'pickup': {
          sfx.pickup(); buzz(15);
          const g = this.beams.get(e.id);
          if (g && s.phase === 'fight') { this.fx.sparksAt(g.position.clone().setY(0.6), new THREE.Vector3(0, 1, 0), 12, LOOT_COLOURS[e.item.rarity ?? 'green'].trail); this.scene.remove(g); this.beams.delete(e.id); }
          // Its name over your head in its rarity's colour (WoW's: grey, green, blue, purple); several looted at once stack up.
          // (Grey junk only in the loot feed by the bag: its name sat over the quest's own, Steve 2026-12-30.)
          if (e.item.rarity === 'poor') break;
          const n = events.slice(0, events.indexOf(e)).filter(x => x.type === 'pickup' && x.item.rarity !== 'poor').length;
          this.fx.text(at(p.pos.x, p.pos.z, 1.6 + n * 0.45), e.item.name, `loot ${{ poor: 'poor', green: '', blue: 'rare', epic: 'epic' }[e.item.rarity ?? 'green']}`.trim());
          break;
        }
        case 'coin': { // copper off the bodies (MONEY.coin): a clink, and how much over your head
          sfx.coin(); const c = e.amount, g = Math.floor(c / 10000), sv = Math.floor(c / 100) % 100, k = c % 100;
          this.fx.text(at(p.pos.x, p.pos.z, 1.2), [g && `${g}g`, sv && `${sv}s`, k && `${k}c`].filter(Boolean).join(' '), 'coin');
          break;
        }
        case 'token': sfx.coin(); this.fx.text(at(p.pos.x, p.pos.z, 2.1), '+1 token', 'loot epic'); break;
        case 'questAccept': sfx.questAccept(); buzz(12); break;
        case 'questReady': sfx.questReady(); buzz([15, 30, 15]); break;
        case 'questNode': {
          // A quest's thing picked up or used: a torch's flames, holy water's golden light, a banner or snare set down,
          // a proclamation torn; a crate or herb taken, a puff of gold.
          const q = QUESTS.find(x => x.id === e.quest), p0 = at(e.pos.x, e.pos.z, 0.4);
          if (q?.fx === 'fire') { sfx.cast('ignite'); this.fx.sparksAt(p0, new THREE.Vector3(0, 2.2, 0), 26, 0xff7a20); this.fx.ring(at(e.pos.x, e.pos.z, 0.05), 2.4, 0xff8a30, 0.6, 0.3); this.fx.kick(0.25); }
          else if (q?.fx === 'holy') { sfx.holy(); this.fx.ding(at(e.pos.x, e.pos.z, 0), 0xfff0a0); this.fx.sparksAt(p0, new THREE.Vector3(0, 1.6, 0), 18, 0xfff4c0); }
          else if (q?.fx === 'tear') { sfx.pickup(); this.fx.sparksAt(p0, new THREE.Vector3(0, 1.0, 0), 12, 0xe8d8a8); }
          else if (q?.fx === 'plant') { sfx.pickup(); this.fx.ring(at(e.pos.x, e.pos.z, 0.05), 1.6, 0xffd060, 0.5, 0.2); this.fx.sparksAt(p0, new THREE.Vector3(0, 0.8, 0), 10, 0xb8a080); }
          else { sfx.pickup(); this.fx.sparksAt(p0, new THREE.Vector3(0, 1.2, 0), 12, 0xffd860); }
          buzz(14);
          break;
        }
        case 'questDone': sfx.questDone(); buzz([20, 30, 40]); if (!events.some(x => x.type === 'levelUp')) this.fx.ding(at(p.pos.x, p.pos.z, 0)); this.companion.cheer(); break; // (a level gained by it has a light of its own)
        case 'hearth': sfx.hearth(e.on); this.hearthGlow = e.on ? 0.001 : 0; break;
        case 'hearthed': sfx.hearthed(); buzz([20, 40, 20]); this.hearthGlow = 0; this.fx.ding(at(e.to.x, e.to.z, 0), 0x7fb8ff); this.fx.ring(at(e.to.x, e.to.z, 0.05), 2.2, 0x7fb8ff, 0.7, 0.3); break;
        case 'looted': {
          // Loot (AoE): a rustle of the pouch, and a puff of gold off every body it came from.
          sfx.pickup(); buzz(12);
          for (const id of e.ids) { const v = this.enemies.get(id); if (v) this.fx.sparksAt(v.fig.root.position.clone().setY(0.3), new THREE.Vector3(0, 1.2, 0), 10, 0xffd860); }
          break;
        }
        case 'questItem': {
          // One of the quest's items (or a slay quest's kill, "Bat slain"): its name and a large count over your head on a soft
          // dark ground (Steve 2026-12-30: he often missed it), with a chime and a buzz. One a quest, always its newest count.
          const q = questDef(s, e.id), later = events.slice(events.indexOf(e) + 1);
          if (later.some(x => x.type === 'questItem' && x.id === e.id)) break;
          this.fx.quest(at(p.pos.x, p.pos.z, 2.6), e.id, q.item, `${e.have}/${e.need}`);
          sfx.questItem(e.have >= e.need); if (!later.some(x => x.type === 'questReady')) buzz([30, 40, 30]);
          break;
        }
        case 'awaken': {
          // A skeleton stirs: a rattle and a puff of dust off the floor.
          const v = this.enemies.get(e.id);
          if (v) { sfx.awaken(); this.fx.sparksAt(v.fig.root.position.clone().setY(0.2), new THREE.Vector3(0, 0.5, 0), 8, 0xb8b0a0); }
          break;
        }
        case 'thunderclap': {
          // The slam: a crack of thunder, a bright shockwave out to its full reach, dust and sparks, a big shake.
          if (this.cls === 'knight') sfx.thunderclap(); else sfx.cue(MOVE_SOUNDS[ownMove(this.cls, 'thunderclap')] ?? 's_blast', 0.85, { wet: 0.25 });
          buzz([40, 30, 60]); this.fx.kick(0.85); flatten(e.pos.x, e.pos.z, e.radius); strikeCritters(e.pos.x, e.pos.z, e.radius); // (and the grass laid flat round him)
          const c = at(e.pos.x, e.pos.z, 0);
          if (this.looks.land(ownMove(this.cls, 'thunderclap'), { x: e.pos.x, z: e.pos.z, k: 1 }, e.radius)) break;
          this.fx.ring(c, e.radius, 0xbfe0ff, 0.5, 0.45);
          this.fx.ring(c, e.radius * 0.65, 0xffffff, 0.4, 0.3);
          this.fx.ring(c, 1.2, 0xfff2c0, 0.3, 0.25);
          this.fx.sparksAt(at(e.pos.x, e.pos.z, 0.3), new THREE.Vector3(0, 0.6, 0), 30, 0xd8ecff);
          this.fx.scorch(e.pos.x, e.pos.z, e.radius * 0.75, 0x9fc8ff); this.fx.rubble.ring(e.pos.x, e.pos.z, e.radius * 0.7, 1.05); // (Steve, 2026-12-23: the ground breaks round him)
          for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; this.fx.bolt(at(e.pos.x, e.pos.z, 2.2), at(e.pos.x + Math.sin(a) * e.radius * 0.8, e.pos.z + Math.cos(a) * e.radius * 0.8, 0.1)); }
          break;
        }
        case 'noRage': sfx.noRage(); break;
        case 'interrupted': {
          // Your interrupt broke its spell off: a crack, sparks and a word over it (broken off any other way, its cast bar says so).
          const k = s.enemies.find(x => x.id === e.id);
          if (!k || !e.by) break;
          if (isRanged(this.cls)) sfx.cue('s_wardBreak'); else sfx.parry();
          buzz(25); this.fx.kick(0.25);
          this.looks.land(e.by, this.spot(k.pos)); this.fx.sparksAt(at(k.pos.x, k.pos.z, 1.6), new THREE.Vector3(0, 0.5, 0), 14, 0xd8c8ff);
          this.fx.text(at(k.pos.x, k.pos.z, 0.3), 'Interrupted', 'miss');
          break;
        }
        case 'overpower': sfx.overpower(); break;
        case 'swapStyle': sfx.equip(); break;
        case 'windup': {
          const k = s.enemies.find(x => x.id === e.id);
          if (k?.type === 'brute') sfx.windup();
          if (k && Math.random() < 0.35) sfx.voice(voiceOf(k), 'x'); // (a grunt on some blows, not all)
          break;
        }
        case 'hurt': sfx.hurt(); buzz(e.crush ? [30, 20, 60] : 40); this.playerFlash = e.crush ? 0.25 : 0.15; this.fx.kick(e.crush ? 0.6 : 0.35); this.fx.text(at(p.pos.x, p.pos.z), `-${shownHit(e.damage, s.level, 'you')}${e.crush ? ' (Crushing)' : ''}`, 'hurt');
          if (p.action.kind === 'none') once(this.player, hurtClip(this.player, 'Hit_A', this.hits++), 0.05, 1.5);
          break;
        case 'blocked': sfx.blocked(); buzz(12); this.fx.kick(0.15); this.fx.sparksAt(at(p.pos.x, p.pos.z, 1.1), new THREE.Vector3(0, 0, -1), 5, 0xc8d8ff);
          this.yields(e.id, 'block', s); break;
        case 'parry':
          sfx.parry(); buzz([15, 30, 25]); this.yields(e.id, 'parry', s);
          this.fx.ring(at(p.pos.x, p.pos.z), 1.2, 0xfff2a0, 0.45, 0.16);
          this.fx.ring(at(e.pos.x, e.pos.z), 0.9, 0xffd040, 0.5, 0.12);
          this.fx.sparksAt(at((p.pos.x + e.pos.x) / 2, (p.pos.z + e.pos.z) / 2, 1.2), new THREE.Vector3(0, 1, 0), 18, 0xfff6c0);
          this.fx.text(at(p.pos.x, p.pos.z), 'PARRY!', 'parry');
          this.fx.kick(0.3);
          hitstop = Math.max(hitstop, 0.08); slowmo = true;
          break;
        case 'rare': sfx.rare(); break;
        case 'explored': setTimeout(() => sfx.discover(true), 2200); break; // (with its banner)
        case 'bagFull': sfx.bagFull(); break;
        case 'takeoff': sfx.takeoff(); break;
        case 'landed': sfx.landed(); break;
        case 'campCleared': if (!events.some(x => x.type === 'bossDown')) sfx.clear(); /* (a boss's own horns) */ this.cheer = true; break;
        // (Its own class names: a pop classed 'xp' picked up the XP bar's 3 px height and vanished.)
        // A kill's XP comes up a little below the other pops over the mob (a quest item, say); a quest's over you, higher,
        // a moment later, so the two don't land on each other.
        // (Several quests handed in at once are told as one, their reputation under their XP.)
        case 'xp': if (!e.quest) { this.fx.text(at(e.pos.x, e.pos.z, -0.5), `+${e.amount} XP`, 'xpgain'); break; } {
          const all = events.flatMap(x => x.type === 'xp' && x.quest ? [x] : []);
          if (all[0] === e) this.reward(at(e.pos.x, e.pos.z, 1.6 - under), `+${all.reduce((n, x) => n + x.amount, 0).toLocaleString('en-GB')} XP`, 'xpquest', 40);
          break;
        }
        case 'rep': {
          const quests = events.flatMap(x => x.type === 'rep' && (x.quest || x.boss) ? [x] : []), all = quests.filter(x => x.id === e.id), line = [...new Set(quests.map(x => x.id))].indexOf(e.id); // (a line for each faction it was for)
          if (all[0] === e) this.reward(at(p.pos.x, p.pos.z, 0.9 - 0.45 * line - under), `+${all.reduce((n, x) => n + x.points, 0).toLocaleString('en-GB')} ${REPS[e.id].name}`, 'repquest', 12);
          break;
        }
        case 'companion': this.fx.ring(at(e.pos.x, e.pos.z, 0.1), 1.6, 0xffe08a, 0.5, 0.35); this.fx.sparksAt(at(e.pos.x, e.pos.z, 0.7), new THREE.Vector3(0, 1, 0), 24, 0xffe9a8); this.companion.cheer(); break;
        case 'levelUp': sfx.ding(); buzz([10, 60, 15, 50, 25, 110, 110, 50, 50, 50, 160]); this.fx.dings.play('level', this.where); this.cheer = true; this.companion.cheer(); break; // (the buzz building, then landing with the light)
        case 'dazed': sfx.cue('s_stun', 0.45); buzz([20, 30, 60]); this.fx.text(at(p.pos.x, p.pos.z, 0.5), 'Dazed', 'hurt'); break;
        case 'riftClear': this.rift.opening = true; setTimeout(() => sfx.portal(), 1800); /* (after the boss's horns) */ this.fx.ring(at(e.pos.x, e.pos.z), 4, 0x60b0ff, 1, 0.35); this.fx.embers(e.pos.x, e.pos.z, 2.4, 24, 0x60b0ff); break;
        case 'bossRises': sfx.bossRises(); buzz([80, 60, 120]); this.fx.kick(0.6); this.fx.ring(at(e.pos.x, e.pos.z), 3, 0x8a2aff, 1, 0.3); break;
        case 'move': {
          // A guardian's signature move: its name over him as it begins (a cast's is on its cast bar), and what it does as it lands.
          const k = s.enemies.find(x => x.id === e.id), m = k && movesFor(k)?.[e.move];
          if (!k || !m) break;
          const c = MOVE_COLOURS[m.look], here = at(k.pos.x, k.pos.z);
          if (e.at === 'start') {
            sfx.voice(voiceOf(k), 'x');
            if (m.kind === 'nova' || m.kind === 'blow' || m.kind === 'charge') this.fx.text(here, m.name, 'miss');
            break;
          }
          if (m.kind === 'nova') {
            sfx.cue(NOVA_SOUNDS[m.look], 0.85, { wet: 0.2 }); buzz(45); this.fx.kick(0.5);
            this.fx.ring(at(k.pos.x, k.pos.z, 0), m.radius, c, 0.55, 0.4); this.fx.scorch(k.pos.x, k.pos.z, m.radius * 0.75, c); this.fx.rubble.ring(k.pos.x, k.pos.z, m.radius * 0.7, 1.1);
            if (m.look === 'storm') for (let n = 0; n < 6; n++) { const a = n / 6 * Math.PI * 2; this.fx.bolt(at(k.pos.x, k.pos.z, 2.6), at(k.pos.x + Math.sin(a) * m.radius * 0.8, k.pos.z + Math.cos(a) * m.radius * 0.8, 0.1)); }
          } else if (m.kind === 'charge' || m.kind === 'blow') { sfx.blast(); this.fx.kick(0.5); this.fx.ring(at(k.pos.x, k.pos.z, 0), 2.2, c, 0.35, 0.3); }
          else if (m.kind === 'heal') { sfx.cue('s_heal', 0.5); this.fx.ring(at(k.pos.x, k.pos.z, 0), 2, 0x80ff70, 0.6, 0.2); this.fx.embers(k.pos.x, k.pos.z, 1.6, 18, 0x80ff70); }
          else if (m.kind === 'call' || m.kind === 'enrage') { const v = this.enemies.get(k.id); if (v) v.roarT = 0; sfx.bossRises(); buzz([40, 40, 60]); this.fx.kick(0.4); this.fx.ring(at(k.pos.x, k.pos.z, 0), 3, c, 0.7, 0.3); this.fx.text(here, m.name, 'miss'); }
          break;
        }
        case 'bossDown': sfx.victory(); this.fx.kick(0.8); this.fx.ring(at(e.pos.x, e.pos.z), 3.5, 0xffd040, 0.9, 0.35); break;
        case 'die': sfx.die(); buzz([60, 40, 120]); break;
        case 'fight': this.fightLook(e, at, zone(s.worldSeed).gunship?.guns ?? []); break;
      }
    }
    this.campCalls(s);
    return { hitstop, slowmo };
  }

  /** Projectiles: crossbow bolts (the arrow model) and fireballs, each with a little trail. */
  private drawShots(prev: State, cur: State, alpha: number, dt: number) {
    const seen = new Set<number>();
    if (cur.player.action.kind !== 'channel') this.looks.channel = 0;
    this.meteors.update(cur.shots, dt); this.skillFx.update(cur, dt);
    for (const sh of cur.shots) {
      if (sh.fall !== undefined) continue; // (Rain of Fire's: meteors.ts)
      seen.add(sh.id);
      let o = this.shots.get(sh.id);
      if (!o) { o = this.makeShot(sh); this.shots.set(sh.id, o); this.scene.add(o); }
      const p0 = prev.shots.find(x => x.id === sh.id) ?? sh;
      o.position.set(p0.pos.x + (sh.pos.x - p0.pos.x) * alpha, this.gun && sh.mine && sh.kind === 'arrow' ? 0.85 : 1.1, p0.pos.z + (sh.pos.z - p0.pos.z) * alpha);
      if (sh.mine && sh.kind === 'spell' && sh.ability) { const age = o.userData.age = (o.userData.age ?? 0) + dt, k = 1 - THREE.MathUtils.smoothstep(age, 0, 0.16); if (k > 0 && this.looks.held) o.position.lerp(this.looks.held, k); } // (off the hand it's cast from)
      o.rotation.y = Math.atan2(sh.vel.x, sh.vel.z);
      if (sh.kind === 'axe' || sh.kind === 'hammer') o.children[0].rotation.x += dt * 16; // (a thrown axe tumbles end over end)
      else if (sh.kind !== 'spear') o.rotation.z += dt * 8; // (a thrown spear flies point first)
      const comet = o.userData.comet as Thrown | undefined;
      if (comet) this.fx.comets.put(o.position, new THREE.Vector3(sh.vel.x, 0, sh.vel.z), comet.size, comet.colour, comet.core, comet.tail, comet.made); // (a burning head and its tail: burst.ts)
      if (Math.random() < (comet ? comet.made === 'arrow' ? 0.2 : 0.35 : 0.6)) this.fx.sparksAt(o.position.clone(), new THREE.Vector3(-sh.vel.x, 0, -sh.vel.z).normalize().multiplyScalar(0.2), 1,
        comet ? comet.colour : sh.kind === 'hammer' ? 0xffe080 : sh.kind === 'fireball' ? 0xffa040 : sh.kind === 'waterbolt' ? 0x90ecff : sh.kind === 'lightning' ? 0xd8f8ff : sh.kind === 'rock' ? 0xa8e070 : sh.kind === 'hex' ? 0x90ff70 : sh.kind === 'shadow' ? 0xc080ff : sh.kind === 'moonfire' ? 0xffc0f4 : sh.kind === 'axe' ? 0xd0d0d0 : sh.kind === 'spear' ? 0xc8e070 : 0xfff0c0);
    }
    for (const [id, o] of this.shots) if (!seen.has(id)) { this.scene.remove(o); this.shots.delete(id); }
  }

  /** A gun going off: fire at its mouth, sparks, and smoke that hangs where it was. */
  private muzzle(p: { pos: { x: number; z: number }; facing: number }) {
    const fx = Math.sin(p.facing), fz = Math.cos(p.facing), held = this.player.root.getObjectByName('wielded-ranged-xbow');
    let x = p.pos.x + fx, y = 1, z = p.pos.z + fz;
    if (held) { // (its mouth: the far end of the gun, the way he faces)
      const box = GUN_BOX.setFromObject(held), long = (Math.abs(fx) * (box.max.x - box.min.x) + Math.abs(fz) * (box.max.z - box.min.z)) / 2;
      x = (box.min.x + box.max.x) / 2 + fx * long; y = (box.min.y + box.max.y) / 2; z = (box.min.z + box.max.z) / 2 + fz * long;
    }
    this.fx.sparksAt(new THREE.Vector3(x, y, z), new THREE.Vector3(fx * 2.2, 0, fz * 2.2), 7, 0xffc050);
    this.fx.comets.put(new THREE.Vector3(x + fx * 0.2, y, z + fz * 0.2), new THREE.Vector3(fx, 0, fz), 0.4, 0xff9a28, 0xfff4d0, 1.4, 'fire');
    this.fx.smoke.puff(x + fx * 0.2, z + fz * 0.2, 0.16, 3, 0xd8d4cc, { size: 0.45, up: 0.9, alpha: 0.42 });
    flashLight(x, z, 4.5, 0xffb040, 0.14);
  }
  /** What's thrown that has a model of its own (scripts/blender/lm_quest.py), put into `into` at `size` (lit from within in `glow`); fetched at the start, so the first isn't late. */
  private thrown(kind: typeof THROWN[number], into: THREE.Object3D, size: number, glow?: number, bright = 0) {
    void propGroup(kind).then(m => { m.scale.setScalar(size); if (glow !== undefined) for (const mat of ownGlow(m, glow)) mat.emissiveIntensity = bright; into.add(m); }, () => { /* (no model: its glow alone) */ });
  }
  private halo(colour: number, size: number, opacity: number) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: colour, transparent: true, opacity, blending: THREE.AdditiveBlending, depthWrite: false })); s.scale.setScalar(size); return s;
  }
  private makeShot(sh: Shot): THREE.Object3D {
    if (sh.kind === 'spell') { // (a caster's: the wand's bolt, or a spell's own look: skillLooks.ts)
      const g = new THREE.Group(), look = thrownLook(this.cls, sh.ability && ownMove(this.cls, sh.ability)); g.userData.glow = look.colour; g.userData.comet = look;
      return g;
    }
    if (sh.kind === 'bolt' || sh.kind === 'arrow') {
      const g = new THREE.Group(), arrow = sh.mine && sh.kind === 'arrow' && this.gun ? new THREE.Mesh(BULLET, LEAD) : makeProp('arrow');
      arrow.scale.setScalar(1.6); arrow.rotation.x = Math.PI / 2; g.add(arrow);
      if (sh.mine && sh.kind === 'arrow') { const look = thrownLook('archer', sh.ability); g.userData.comet = look; if (sh.ability) g.userData.glow = look.colour; } // (its streak)
      if (sh.mine && sh.kind === 'bolt') g.add(new THREE.Mesh(new THREE.SphereGeometry(0.22, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffd040, transparent: true, opacity: 0.6, blending: THREE.AdditiveBlending, depthWrite: false })));
      return g;
    }
    if (sh.kind === 'hammer') { // (the Paladin's Hammer of Justice: a golden hammer of light, tumbling end over end)
      const g = new THREE.Group(), spin = new THREE.Group(); g.userData.glow = 0xffc040;
      this.thrown('lm_q_hammer', spin, 1.2, 0xffa820, 0.1); g.add(this.halo(0xffb030, 1.9, 0.3));
      g.add(spin);
      return g;
    }
    if (sh.kind === 'axe') { // (a troll axe thrower's: the axe model, tumbling end over end)
      const g = new THREE.Group(), spin = new THREE.Group(), axe = makeProp('axe');
      axe.scale.setScalar(0.85); axe.position.y = -0.2; spin.add(axe); g.add(spin);
      return g;
    }
    if (sh.kind === 'spear') { // (a dryad spearmaiden's: a red shaft and a gold leaf blade, point first)
      const g = new THREE.Group(), shaft = new THREE.Group(); shaft.rotation.x = Math.PI / 2; g.add(shaft); this.thrown('lm_q_spear', shaft, 1);
      return g;
    }
    if (sh.kind === 'rock') { // (a kobold rockcaller's: a lump of stone in a green glow)
      const g = new THREE.Group(); this.thrown('lm_q_rock', g, 1.15); g.add(this.halo(0x70d040, 1.5, 0.5));
      return g;
    }
    const [colour, core] = sh.kind === 'waterbolt' ? [0x1a78e0, 0x8fe0ff] : sh.kind === 'hex' ? [0x40c020, 0xd0ff90] : sh.kind === 'shadow' ? [0x6a20d0, 0xe0b0ff] : sh.kind === 'moonfire' ? [0xd040c0, 0xfff0ff] : sh.kind === 'lightning' ? [0x7a6cff, 0xf0fcff] : [0xff7a20, 0xffe080]; // (seawater, a troll witch doctor's green hex, an orc doomcaller's violet shadow bolt, a harpy stormcaller's lightning, or fire)
    const g = new THREE.Group(); g.userData.glow = colour; g.userData.comet = { made: sh.kind === 'shadow' ? 'shadow' : sh.kind === 'lightning' ? 'spark' : 'fire', size: 0.62, colour, core, tail: 5 } satisfies Thrown;
    return g;
  }

  /** The light and haze where you are: the forest's midday, or an area's own (lit like WoW's caves and dungeons rather
   *  than Diablo's: bright, coloured ambient light so every room reads, a tinted haze at the edges instead of black, the
   *  torches as warm accents), blending from one to the other over the first 10 m you walk into an area. (The camera
   *  sits about 29 m away.) */
  private static LIGHT: Record<'forest' | DungeonKind, [fog: number, near: number, far: number, hemi: number, hemiColour: number, sun: number, sunColour: number]> = {
    forest: [0x5e7c52, 44, 96, 1.3, 0xe4efd0, 2.9, 0xffd898], // Feralas (Feralas): a golden afternoon sun through the great trees, a warm green-gold haze
    cave: [0x2a2018, 46, 100, 1.8, 0xe0c49c, 2.2, 0xffd8a8], // warm amber
    crypt: [0x1c2830, 46, 100, 1.9, 0x9cc4d4, 2.0, 0xc8e4f0], // cool blue-green
    swamp: [0x1f2c22, 42, 92, 1.25, 0xc8d4b8, 1.6, 0xf0ecd0], // a green murk under a dull sky
    desert: [0xc0844c, 50, 110, 1.2, 0xffd8a8, 2.3, 0xffcc90], // Silithus: a hot gold sun through an orange dust haze
    snow: [0xa8b8c8, 48, 104, 1.35, 0xd8e4f4, 1.9, 0xeef4ff], // a cold, pale light and a blue-grey haze
    peaks: [0x3a2420, 46, 100, 1.5, 0xf0b890, 2.2, 0xffc890], // a smoky red haze, lit from below by the lava
    haunted: [0x302a42, 42, 94, 1.75, 0xc4bce8, 1.8, 0xd8d0ff], // a violet dusk under a pale moon
    plains: [0xb4c8b0, 54, 118, 1.5, 0xf0f4ff, 3.0, 0xfff0c8], // wide open, a bright sun and a soft haze
    jungle: [0x24382a, 42, 94, 1.5, 0xd0ecc0, 2.0, 0xf8f0c8], // a green, steamy shade
    cove: [0xa8d4e0, 54, 118, 1.6, 0xf0f8ff, 3.0, 0xfff2d8], // a bright tropical sun, a pale sea haze
    hinterlands: [0xa8c4c0, 54, 118, 1.5, 0xeef6ff, 2.9, 0xfff2d4], // sunny open highlands, a cool blue-green hill haze
    moonwood: [0x2c3058, 44, 98, 1.8, 0xc8c4ff, 1.9, 0xd8e0ff], // night under a big moon: a blue-violet haze, silver moonlight
    felwood: [0x22361a, 40, 90, 1.35, 0xb4dc90, 1.15, 0xc8e890], // Felwood: a sickly jade haze, a dim green-gold light over black trees
    canyons: [0xc89068, 54, 118, 1.45, 0xffe8d0, 3.0, 0xffd0a0], // a hot, low sun and a dusty red haze
    crater: [0x9aa874, 50, 110, 1.8, 0xf4f4d8, 3.0, 0xfff0c0], // a warm, steamy haze, yellow-green, a high hot sun
    plague: [0x9c9a58, 40, 92, 1.5, 0xe8e4c0, 2.2, 0xf4eca0], // daylight through a sickly yellow-green plague fog
    barrens: [0xd2bc88, 54, 120, 1.5, 0xfff0d0, 3.1, 0xffe0a8], // the savanna: a high, hot sun through a pale golden haze
  };
  private static lightOf(look: DungeonKind, seed: number) { return FAR_LOOK[sceneKind(seed)]?.light ?? View.LIGHT[look]; }
  private lightKey = '';
  /** The colour of the clouds between zones (the mist turns toward it). */
  private static CLOUD = new THREE.Color(0xdde4ea);
  /** The haze at its thickest (m), where it starts and where nothing more is seen: thin enough that he and his gryphon stay clear of it in the clouds. */
  private static CLOUDS = { near: 10, far: 52 };
  private readonly sunDir = new THREE.Vector3();
  /** The light, haze, grade and sky of the zone you're in. */
  private caveMode(look: DungeonKind, seed: number) {
    const key = `${this.cameraMode}:${look}:${seed}`;
    if (key === this.lightKey) return;
    this.lightKey = key; this.under = null;
    const kind = sceneKind(seed), l = View.lightOf(look, seed), dark = this.cameraMode === 'behind' ? darkOf(kind, l[0]) : null; // (under a roof: no sky)
    const fog = this.scene.fog as THREE.Fog, back = this.scene.background as THREE.Color;
    applyLook(look); applyTone(kind);
    { const f = new THREE.Color(l[0]); this.sky.set(kind, look, f, gradeColour(f.clone())); }
    this.ambient.setKind(look);
    fog.color.setHex(l[0]); gradeColour(back.setHex(l[0])); fog.near = l[1] * SIGHT.k; fog.far = l[2] * SIGHT.k;
    this.sky.group.visible = !dark;
    if (dark) { fog.color.copy(dark); gradeColour(back.copy(dark)); fog.near = DARK.near; fog.far = DARK.far; }
    this.haze.near = fog.near; this.haze.far = fog.far; this.haze.colour.copy(fog.color); this.mist = -1; // (the mist's put back on it below)
    this.hemi.intensity = l[3]; this.hemi.color.setHex(l[4]); this.sun.intensity = l[5]; this.sun.color.setHex(l[6]);
    if (this.lantern) this.lantern.visible = false;
  }

  /** The zone's own bits: every torch gets a flickering flame and a warm pool of light on the floor round it
   *  (drawn, not real lights: they'd cost too much on a phone), its water and lava, and underground a soft lantern glow
   *  follows you so you can always see. */
  private buildCaveBits(s: State) {
    this.scene.remove(this.caveBits); this.caveBits.traverse(o => (o as THREE.Mesh).geometry?.dispose());
    this.caveBits = new THREE.Group(); this.fires = []; this.fireGlow = []; this.poolLamps = []; this.lava.clear(); this.tar.clear();
    this.scene.add(this.caveBits);
    for (const c of zone(s.worldSeed).dungeons) this.buildDungeonBits(c);
    { const c = zone(s.worldSeed).dungeons[0]; this.fx.rubble.ground(c?.kind, c?.hall); } // (what a blow breaks up out of the ground here)
    // The camps' fires (campFire): a flickering flame over each fire pit and a warm pool of light round it.
    for (const c of zone(s.worldSeed).camps) {
      if (!campFire(c)) continue;
      this.fires.push({ x: c.x, y: 0.62, z: c.z, size: 0.95, colour: 0xff9034, flame: true }); this.fireGlow.push({ x: c.x, z: c.z, r: 4.5, colour: 0xff9a40, k: 0.42 });
    }
    for (const m of fireMeshes(this.fires, this.fireGlow, this.glowTex)) this.caveBits.add(m);
    { const smoke = smokeAt(zone(s.worldSeed).camps.filter(campFire)); if (smoke) this.caveBits.add(smoke); }
    this.lantern = this.pool(5.5, 0xffc890, 0.18); this.lantern.visible = this.under === 'cave' || this.under === 'crypt'; this.caveBits.add(this.lantern);
  }

  private pool(r: number, colour: number, opacity: number) {
    const m = new THREE.Mesh(flatDisc(r), new THREE.MeshBasicMaterial({ map: this.glowTex, color: colour, transparent: true, opacity, blending: THREE.AdditiveBlending, depthWrite: false }));
    return m;
  }

  /** The swamp's own bits: a soft glow round each glowing toadstool. */
  private buildSwamp(c: Cave) {
    for (const t of c.torches) {
      this.fires.push({ x: t.x, y: 0.9, z: t.z, size: 0.6, colour: 0x9affd0, flame: false }); this.fireGlow.push({ x: t.x, z: t.z, r: 3.6, colour: 0x6affb0, k: 0.4 });
    }
  }

  /** Each look's water: its shallows, its deeps, their own faint light, the wet ground round them; then, if not the
   *  usual, how much it glints, foams along the shore and hides its bottom. */
  private static WATER: Partial<Record<DungeonKind, [shallow: number, deep: number, glow: number, bank: number, glint?: number, foam?: number, murk?: number]>> & { other: [number, number, number, number, number?, number?, number?] } = {
    other: [0x3f8c98, 0x14506a, 0x02080c, 0x3e3a26],
    cove: [0x52bcb4, 0x0f6480, 0x020c10, 0xa08c5c, 1.3, 1, 0.5], desert: [0x4ab4a8, 0x12667c, 0x020c10, 0x846a3c, 1.1, 0.5, 0.55], jungle: [0x3a9084, 0x12545e, 0x020a0c, 0x2e341c],
    swamp: [0x2c4a40, 0x18332e, 0x04090a, 0x18180e, 0.5, 0.15, 0.85], haunted: [0x2c4a5c, 0x182c40, 0x04080c, 0x181612, 0.7, 0.25, 0.8], felwood: [0x3c7a30, 0x22501a, 0x081c04, 0x10160c, 0.6, 0.3, 0.85], plague: [0x626c34, 0x3e4c22, 0x080a02, 0x26231a, 0.5, 0.25, 0.85],
    snow: [0x7ab4cc, 0x2f7098, 0x040c12, 0x98a4b2, 1, 0.7, 0.65], moonwood: [0x3e6c88, 0x1c3a52, 0x04080e, 0x1c2630, 0.9, 0.35, 0.75], cave: [0x2c5a66, 0x143a46, 0x04101a, 0x241e18, 0.6, 0.2, 0.75], crypt: [0x2c5a4e, 0x16382f, 0x04100c, 0x161c18, 0.6, 0.2, 0.75],
  };
  /** A zone's water: the shallows you wade through, the deeps you can't, the wet ground round both (water.ts), and where
   *  its edge is sea, the open sea on out to the horizon. */
  private buildWater(c: Cave, tar: Set<string>) {
    const all = new Set([...c.water, ...c.deep].filter(k => !tar.has(k)));
    if (!all.size) return;
    const [shallow, deep, glow, bank, glint = 1, foam = 0.6, murk = 0.65] = (c.hall ? View.WATER.cave : FAR_LOOK[c.zone]?.water ?? View.WATER[c.kind]) ?? View.WATER.other; // (a hall's: dark, whatever its look)
    const look = { shallow, deep, glow, bank, glint, foam, murk };
    // (Where the sea runs on past the zone's edge, a strip of it is told of, so no shore shows along the seam.)
    const beyond = new Set<string>(), { cx0, cx1, cz0, cz1 } = c.box, strip = (x: number, z: number, i: number, j: number) => { if (c.deep.has(`${x},${z}`)) for (let k = 1; k <= 4; k++) beyond.add(`${x + i * k},${z + j * k}`); };
    for (const s of c.sea ?? []) if (s === 'n' || s === 's') for (let x = cx0; x <= cx1; x++) strip(x, s === 'n' ? cz0 : cz1, 0, s === 'n' ? -1 : 1); else for (let z = cz0; z <= cz1; z++) strip(s === 'w' ? cx0 : cx1, z, s === 'w' ? -1 : 1, 0);
    this.caveBits.add(wetSheet('water', all, c.deep, look, 0.05, 1, beyond.size ? beyond : undefined)); // (drawn after the zone's floor, whatever their distance)
    if (!c.sea?.length) return;
    const b = c.box, X0 = b.cx0 * CELL, X1 = (b.cx1 + 1) * CELL, Z0 = b.cz0 * CELL, Z1 = (b.cz1 + 1) * CELL, far = 400, round = 120, near = 40, mat = seaMat(look);
    // (Cut into 8 m squares near the shore, for the light round you; one long strip past that.)
    const plane = (x0: number, x1: number, z0: number, z1: number, cut = false) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0, cut ? Math.ceil((x1 - x0) / 8) : 1, cut ? Math.ceil((z1 - z0) / 8) : 1).rotateX(-Math.PI / 2), mat); m.position.set((x0 + x1) / 2, 0.05, (z0 + z1) / 2); this.caveBits.add(m); };
    for (const side of c.sea) {
      if (side === 'n') { plane(X0 - round, X1 + round, Z0 - near, Z0, true); plane(X0 - round, X1 + round, Z0 - far, Z0 - near); }
      if (side === 's') { plane(X0 - round, X1 + round, Z1, Z1 + near, true); plane(X0 - round, X1 + round, Z1 + near, Z1 + far); }
      if (side === 'w') { plane(X0 - near, X0, Z0 - round, Z1 + round, true); plane(X0 - far, X0 - near, Z0 - round, Z1 + round); }
      if (side === 'e') { plane(X1, X1 + near, Z0 - round, Z1 + round, true); plane(X1 + near, X1 + far, Z0 - round, Z1 + round); }
    }
  }

  /** A zone's lava (its solid pools that aren't deep water): dark crust on a glowing melt (water.ts), lighting the ground
   *  round it (light.ts); Felwood's is jadefire, the same in fel green. */
  private buildLava(c: Cave) {
    const molten = new Set([...c.lava, ...(c.overLava ?? [])].filter(k => !c.deep.has(k) && !c.gully?.has(k)));
    if (!molten.size) return;
    const fel = c.kind === 'felwood' || c.zone === 'shadowmoon' || c.zone === 'naxxramas'; // (and Shadowmoon's, and Naxxramas's river of slime)
    this.caveBits.add(wetSheet('lava', molten, new Set(), { shallow: fel ? 0x34d014 : 0xff4a08, deep: fel ? 0xc0ff50 : 0xffb838, glow: 0, bank: fel ? 0x0a140a : 0x1a0e0c, glint: 0, foam: 0, murk: 1 }, 0.05, 2));
    this.lava.lay(molten, fel ? 0x34d014 : 0xff4a08, fel ? 0xc0ff50 : 0xffc040, fel ? 0x50ff30 : 0xff7a28);
    for (const cell of molten) { const [cx, cz] = cell.split(',').map(Number); if (cx % 3 || cz % 3) continue; this.poolLamps.push({ x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL, r: 11, colour: fel ? 0x50ff30 : 0xff6a28, kind: 'fire' }); }
  }
  /** The light the zone's lava throws. */
  private poolLamps: Lamp[] = [];

  /** The crater's tar pits (`tarOf`): black and glossy, a band of dark tarry mud round them. */
  private buildTar(pits: Set<string>) {
    this.caveBits.add(wetSheet('water', pits, pits, { shallow: 0x14100e, deep: 0x080606, glow: 0, bank: 0x140e0a, glint: 0.9, foam: 0, murk: 1, still: 0.25 }, 0.05, 2));
    this.tar.lay(pits, 0x2e2622, 0x5c5048, 0);
  }

  private buildDungeonBits(c: Cave) {
    const ghost = c.kind === 'crypt' && (!c.hall || c.hall === 'scourge' || c.hall === 'sunk'), own = dressOf(c.zone), lit = own && DG_MODEL[`dg_${own.code}_torch`].l?.[0][3], flame = lit ?? (ghost ? 0x7af0c0 : 0xff9034), glow = lit ?? (ghost ? 0x6ad0b0 : 0xff9a40); // the crypt's torches burn a ghostly green, a dungeon with its own torches in their own colour
    const torch = (x: number, z: number) => { this.fires.push({ x, y: 1.6, z, size: 0.55, colour: flame, flame: true }); this.fireGlow.push({ x, z, r: c.hall ? 2.6 : 4.2, colour: glow, k: 0.42 }); }; // (a hall's torches are by its walls, with a drop behind)
    const tar = tarOf(c); if (tar.size) this.buildTar(tar); this.buildWater(c, tar);
    this.buildLava(c);
    if (own?.code === 'mar' || own?.code === 'wc') for (const t of c.torches) this.fireGlow.push({ x: t.x, z: t.z, r: 3.6, colour: glow, k: 0.4 }); // (crystals and toadstools, not flames)
    else if (c.kind === 'swamp') this.buildSwamp(c);
    else if (c.kind === 'haunted' && !c.hall && !own) for (const t of c.torches) this.fireGlow.push({ x: t.x, z: t.z, r: 3.6, colour: 0xa890ff, k: 0.35 });
    else for (const t of c.torches) torch(t.x, t.z);
    if (c.kind !== 'cave' && c.kind !== 'crypt' && !c.dungeon) return;
    // Out of the sun: the camp where you land lit, a soft glow over its yard and a torch inside each corner.
    { const d = this.pool(15, 0xffd8a8, 0.16); d.position.set(c.start.x, 0.05, c.start.z); this.caveBits.add(d); }
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) torch(c.start.x + sx * (SETTLEMENT.wide / 2 - 3), c.start.z + sz * (SETTLEMENT.deep / 2 - 3));
  }

  /** A lit torch in a figure's off hand (Steve 2026-12-18, from a WoW clip's outlaw): a stave, a pitch-black
   *  head and a flickering glow. */
  private torchIn(fig: Figure) {
    const g = new THREE.Group();
    const stave = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.025, 0.55, 6), new THREE.MeshStandardMaterial({ color: 0x5a3a1e, roughness: 0.9 }));
    const head = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.04, 0.12, 7), new THREE.MeshStandardMaterial({ color: 0x2a1a10, emissive: 0x6a2a08, roughness: 0.8 }));
    head.position.y = 0.3;
    const flame = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: 0xffa040, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    flame.position.y = 0.42; flame.scale.setScalar(0.5);
    g.add(stave, head, flame);
    attach(fig, 'handslot.l', g);
    // (The bone's scale undone, so the torch is the same size on every model.)
    fig.body.updateMatrixWorld(true);
    const ws = new THREE.Vector3(); g.parent?.getWorldScale(ws); const rs = new THREE.Vector3(); fig.root.getWorldScale(rs);
    if (ws.x > 0) g.scale.setScalar(1.7 * rs.x / ws.x);
    this.torchFlames.push({ s: flame, k: Math.random() * 10, root: fig.root });
  }
  private torchFlames: { s: THREE.Sprite; k: number; root: THREE.Object3D }[] = [];

  private drawCave(px: number, pz: number, dt: number) {
    this.torchFlames = this.torchFlames.filter(f => { f.k += dt * 11; f.s.scale.setScalar(0.5 * (0.85 + Math.sin(f.k) * 0.1 + Math.sin(f.k * 2.7) * 0.07)); return !!f.root.parent; });
    if (this.lantern) this.lantern.position.set(px, 0.04, pz);
  }

  /** A green item on the ground: a tall beam of green light you can see from afar, and a spinning gem. */
  private addBeam(id: number, x: number, z: number, rarity: Rarity = 'green') {
    const lc = LOOT_COLOURS[rarity];
    const g = new THREE.Group();
    const big = rarity === 'epic' ? 1.8 : 1; // (an epic's beam: wider and brighter, seen from right across the zone)
    const beam = new THREE.Mesh(new THREE.CylinderGeometry(0.22 * big, 0.3 * big, 9, 16, 1, true), new THREE.ShaderMaterial({
      uniforms: { c: { value: new THREE.Color(lc.beam) }, t: { value: 0 } },
      vertexShader: LIFTED,
      fragmentShader: 'uniform vec3 c; uniform float t; varying vec2 vUv; void main() { float a = pow(clamp(1.0 - vUv.y, 0.0, 1.0), 1.6) * (0.75 + 0.25 * sin(t * 4.0)); gl_FragColor = vec4(c * a, a); }',
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    }));
    beam.position.y = 4.5; beam.name = 'beam';
    const gem = new THREE.Mesh(new THREE.OctahedronGeometry(0.22), new THREE.MeshBasicMaterial({ color: lc.gem }));
    gem.position.y = 0.55; gem.name = 'gem';
    const pool = new THREE.Mesh(new THREE.CircleGeometry(0.7, 24), new THREE.MeshBasicMaterial({ color: lc.beam, transparent: true, opacity: 0.35, blending: THREE.AdditiveBlending, depthWrite: false }));
    pool.rotation.x = -Math.PI / 2; pool.position.y = 0.03;
    g.add(beam, gem, pool);
    if (big > 1) { beam.scale.y = 1.6; beam.position.y = 4.5 * 1.6; pool.scale.setScalar(1.8); gem.scale.setScalar(1.5); }
    g.position.set(x, 0, z);
    g.scale.set(1, 0.01, 1); // grows up out of the ground
    this.scene.add(g);
    this.beams.set(id, g);
  }

  /** A green flies up out of the camp (or the fallen Chieftain), arcs high through the sky leaving a trail of green
   *  light, and comes down where it lands; its beam rises there. As Diablo does for legendaries. */
  launch(id: number, fx: number, fz: number, tx: number, tz: number, rarity: Rarity = 'green') {
    const c = LOOT_COLOURS[rarity];
    const head = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: c.head, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    head.scale.setScalar(rarity === 'epic' ? 2.4 : rarity === 'blue' ? 1.7 : 1.3);
    this.scene.add(head);
    this.comets.push({ id, from: new THREE.Vector3(fx, 1, fz), to: new THREE.Vector3(tx, 0.3, tz), t: 0, head, c });
  }

  private flyComets(s: State, dt: number) {
    const DUR = 1.25, APEX = 7;
    const at = (c: typeof this.comets[number], k: number) => {
      const p = c.from.clone().lerp(c.to, k);
      p.y = c.from.y + (c.to.y - c.from.y) * k + Math.sin(k * Math.PI) * APEX;
      return p;
    };
    for (const c of this.comets) {
      const k0 = c.t;
      c.t = Math.min(1, c.t + dt / DUR);
      c.head.position.copy(at(c, c.t));
      // The trail: soft green glows laid evenly along the arc it just flew (however slow the frame), fading out.
      const steps = Math.max(1, Math.ceil((c.t - k0) * 90));
      for (let n = 1; n <= steps; n++) {
        const g = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: c.c.trail, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
        g.position.copy(at(c, k0 + (c.t - k0) * n / steps));
        this.scene.add(g);
        const life = 1.1 + Math.random() * 0.3;
        this.glows.push({ s: g, life, max: life, size: 0.8 });
      }
      if (c.t >= 1) {
        this.scene.remove(c.head);
        // Landed: a burst, and the beam (unless it was picked up mid-flight).
        this.fx.ring(c.to.clone().setY(0.05), 1.1, c.c.trail, 0.45, 0.2);
        this.fx.sparksAt(c.to.clone().setY(0.5), new THREE.Vector3(0, 1, 0), 14, c.c.gem);
        sfx.pickup();
        if (s.loot.some(l => l.id === c.id) || s.phase !== 'fight') this.addBeam(c.id, c.to.x, c.to.z, (Object.keys(LOOT_COLOURS) as Rarity[]).find(k => LOOT_COLOURS[k] === c.c) ?? 'green');
      }
    }
    this.comets = this.comets.filter(c => c.t < 1);
    for (const g of this.glows) {
      g.life -= dt;
      const k = g.life / g.max;
      g.s.scale.setScalar(g.size * (0.4 + 0.6 * k));
      g.s.material.opacity = k * k;
      if (g.life <= 0) { this.scene.remove(g.s); g.s.material.dispose(); }
    }
    this.glows = this.glows.filter(g => g.life > 0);
  }

  private drawLoot(s: State, dt: number) {
    this.flyComets(s, dt);
    for (const l of s.loot) if (!this.beams.has(l.id) && !this.comets.some(c => c.id === l.id)) this.addBeam(l.id, l.pos.x, l.pos.z, l.item.rarity);
    for (const [id, g] of this.beams) {
      if (!s.loot.some(l => l.id === id) && s.phase === 'fight') { this.scene.remove(g); this.beams.delete(id); continue; }
      g.scale.y = Math.min(1, g.scale.y + dt * 3);
      const gem = g.getObjectByName('gem')!; gem.rotation.y += dt * 2.5; gem.position.y = 0.55 + Math.sin(this.time * 3 + id) * 0.08;
      ((g.getObjectByName('beam') as THREE.Mesh).material as THREE.ShaderMaterial).uniforms.t.value += dt;
    }
  }

  private drawHearth(px: number, pz: number, dt: number) {
    // The Hearthstone's cast: a blue light gathering round him, motes rising.
    if (this.hearthGlow > 0) {
      this.hearthGlow += dt;
      if (Math.random() < dt * 14) { const a = Math.random() * 6.28, r = 0.4 + Math.random() * 0.5; this.fx.sparksAt(new THREE.Vector3(px + Math.sin(a) * r, 0.2, pz + Math.cos(a) * r), new THREE.Vector3(0, 1.6, 0), 1, 0x8cc4ff); }
      if (Math.random() < dt * 1.6) this.fx.ring(new THREE.Vector3(px, 0.05, pz), 1.1, 0x7fb8ff, 0.6, 0.1, 0.5);
    }
  }

  /** A melee class's own blows, the moment they land (the later skills' are their 'skill' events; the sword trail covers every swing). */
  impacts(prev: State, cur: State) {
    const a = cur.player.action, b = prev.player.action, p = cur.player, who = (id: number | null) => cur.enemies.find(e => e.id === id);
    if (a.kind === 'ability' && !a.skill && a.hit && !(b.kind === 'ability' && b.hit)) { const t = who(a.target); if (t) this.looks.land(ownMove(this.cls, a.id), this.spot(t.pos)); }
    // Heroic Strike's twins on whom they're aimed at; Cleave's a wide sweep across, in its own colour and shape.
    if (a.kind === 'swing' && a.with !== 'auto' && a.hit && !(b.kind === 'swing' && b.hit && b.t <= a.t)) {
      const f = p.facing, pos = new THREE.Vector3(p.pos.x, 0, p.pos.z), t = who(p.target), ahead = { x: p.pos.x + Math.sin(f) * 1.5, z: p.pos.z + Math.cos(f) * 1.5 };
      if (a.with === 'heroic') this.looks.land(ownMove(this.cls, 'heroic'), this.spot(t && Math.hypot(t.pos.x - p.pos.x, t.pos.z - p.pos.z) < 5 ? t.pos : ahead));
      else this.looks.sweep(ownMove(this.cls, 'cleave'), pos, f, cur.enemies.filter(e => e.state !== 'dead' && Math.hypot(e.pos.x - p.pos.x, e.pos.z - p.pos.z) < 3.6 && Math.cos(Math.atan2(e.pos.x - p.pos.x, e.pos.z - p.pos.z) - f) > 0).slice(0, 5).map(e => this.spot(e.pos)));
    }
  }
}

/** Whose slows are frost: what they slow is tinged blue. */
/** What a gun fires. */
const GUN_BOX = new THREE.Box3();
const BULLET = new THREE.SphereGeometry(0.07, 8, 6), LEAD = new THREE.MeshBasicMaterial({ color: 0xffe0a0 });
const CHILLS = new Set<ClassId>(['mage', 'shaman', 'archer']);

/** The quests you have on here that ask for mobs (none while the Chieftain's up: he alone). */
export const questWanted = (s: State): QuestDef[] => s.boss === null ? s.givers.filter(g => g.status === 'taken' && g.where === zone(s.worldSeed).kind).map(g => questDef(s, g.quest)).filter(q => killQuest(q) || q.kind === 'boss') : []; // (only quests whose mobs you kill or loot: not the camp mobs by a gather or use quest's things, Steve 2026-12-18)
/** A mob you need to defeat for a quest: marked with the quest sword by its health bar and on its target portrait. */
export const questMob = (s: State, e: Enemy, wanted = questWanted(s)) => wanted.some(q => askedBy(s, q, e)) || e.id === s.boss || !!e.named && wanted.some(q => q.named === e.named);
