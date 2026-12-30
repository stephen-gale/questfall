import * as THREE from 'three';
import { asset } from './ui/asset';
import { heightAt } from './ui/terrain';
// Fonts (bundled, so it works offline), as WoW's: Marcellus for all the text (for Friz Quadrata), Metamorphous for
// quest titles and the logo (for Morpheus), Spectral's figures (style.css), Alegreya Sans for the numbers flying off hits.
import '@fontsource/marcellus/latin-400.css';
import '@fontsource/metamorphous/latin-400.css';
import '@fontsource/cinzel/latin-700.css';
import '@fontsource/alegreya-sans/latin-700.css';
import '@fontsource/alegreya-sans/latin-800.css';
// The loop: a fixed 60 Hz simulation with rendering interpolated between ticks (smooth on 90/120 Hz screens too),
// plus hit-stop (the world freezes for a beat on a big hit) and slow motion after a parry.
import { MAX_LEVEL, TALENT_LEVEL, abilityFigure, moreOf, withRank, rankGain, con, type Con, type QuestDef, type QuestId, CLASS_TALENTS, allFx, canLearn, defence, mods, pointsAt, spent, talentLock, tierOpen, xpToNext } from './engine/talents';
import { BONUSES, setCount } from './engine/sets';
import { ARMOUR_KINDS, hasSet, pieceKey, TIER_NAMES, tiersOf, type ItemKind, SETS, setOf, setTier, sellPrice, ARMOUR_SLOTS, EPIC, epicItem, CLASS_NAMES, CLASS_STATS, QUIVER_LEVEL, CLASSES, OPEN_CLASSES, isRanged, isCaster, styleIn, styleLevel, styleName, STYLES_OF, KIND_NAMES, SLOT_NAMES, STAT_NAMES, armourType, baseLine, baseStat, gearFxOf, handsOf, kitOf, onlyFor, statLine, statText, stylesOf, usable, type ClassId, type GearSlot, type Item, type SetTier, type Stat, type Style } from './engine/loot';
import { chestSpots } from './engine/chests';
import { mightOf, heldRift, debuffTime, allDone, campsOf, capitals, questMats, wayToBoard, wayToTrainer, rareSeen, villainsSeen, bossesUp, zoneLevelOf, boardCalls, chargesLeft, cooling, newMove, fitCamps, fixCounts, boardAt, stoneAt, bountiesReady, isErrand, bountyZones, tidyBounties, castName, casting, finishable, questLevelIn, questsOn, awayAt, chestNear, nodeNear, atQuests, giverHere, giverXp, canLoot, canRevive, byHealer, cycleTargets, exploredIn, flights, hereKind, homeOf, homeTown, knowsPath, zoneOpen, zoneLock, giverAt, inRangeFor, opensNow, setStyle, newGame, carryOver, objective, objectives, questSpots, questWay, questDef, step, townOf } from './engine/sim';
import { DebuffRow, runningOut, type Debuffed } from './ui/debuffRow';
import { placeAt, placesOf } from './engine/explore';
import { WORLD_SEED, campFire, cellProps, sceneKind, zone, zoneKind, zoneSeed, type ZoneKind } from './engine/world';
import { CITIES, CITY_LABEL, cityName, cityOf, cityless, homeSide, otherSide, seedFor, sideOf, type City } from './engine/sides';
import { isRift } from './engine/maps';
import { scapeOf } from './ui/soundscape';
import { BIOME_LABEL, settlementName } from './engine/names';
import { markName } from './engine/landmarks';
import { WAKING, barred } from './engine/risen';
import { offLimits } from './engine/maps/pact';
import { contactOf, giverOf, inWordsOf, questStory, riserOf, slayLine, wardenOf, type Person } from './engine/story';
import type { Giver } from './engine/types';
import type { WildKind } from './engine/world';
import { SHIPS, fightName, isFight } from './engine/encounters';
import { GUARDIANS, guardianIn } from './engine/guardians';
import { shownHealth, shownWeapon, XP_LIT, SHARED, PROFESSIONS, REPUTATION, RIVAL, RIFT, ZONE_TOP, RIFT_LOOT, RANK, BAG, BOUNTY, SAVING, CORPSE, MOUNT, ZONE_LEVEL, ABILITIES, CHANNELS, CHARGE, RANGED, SPRUNG, CLASS_ABILITIES, TWIN, rankLevels, ownMove, PASSIVE, PASSIVES, TRAINED, ENEMY_NAMES, gcdOf, OFF_GCD, HEARTH, USE, HINT, QUEST, isBoss, MONEY, PET_FAMILIES, PET_IDS, DEMON_IDS, demonLevel, STYLE_LEVEL, TICK, ARROWS, type AbilityId, type EnemyType, type PetFamily, type Weapon } from './engine/tuning';
import { TREE_BACK, talentIcon } from './ui/talentIcons';
import { COMPANIONS, COMPANION_IDS, type CompanionId } from './engine/companions';
import { companionIcon } from './ui/companion';
import { KIND_ORDER, soldAt, soldIn, repFor, wouldSell, RACE_MOUNTS, classMount, isClassMount, ridingLevel, ridingPrice, mountsFor, RARE_MOUNT, mountDef, mountPace, mountPrice, type MountId } from './engine/mounts';
import { mountIcon } from './ui/mounts';
import { armKey, bossItem } from './engine/bossLoot';
import { leaversOf } from './engine/setDrops';
import { rareId, ZONE_RARES } from './engine/rares';
import { ownMounts, ownPets, addCompanion, openStacks, addMount, buyMount, buyRiding, canLearnRiding, mounted, canRide, bagSize, nextBag, skillsFor, skillsToBuy, canTrain, skillPrice, buySkill, toTrain, trainPrice, rankOf, trainable, trainNext, sell, spend, NAME_MAX, absorb, addItem, buildOf, startsIn, bagNews, wornNews, cleanName, compare, discard, equip, loadProfile, nameOf, parseProfile, saveProfile, sellJunk, junkOf, against, hasLook, shownWorn, type Profile } from './ui/profile';
import { money } from './ui/money';
import { itemIcon as iconOf, slotIcon } from './ui/itemIcons';
import { ICON_AUTHORS, gameIcon } from './ui/gameIcons';
import { CREST_AUTHORS, crest, repCard, repRows, standingName } from './ui/reputation';
import { EXALTED, REPS, STANDINGS, inWords, repAt, repsOf, standingWith, type RepId } from './engine/reputation';
import { BuildingPortrait, Face, Faces, Portrait, TargetFace } from './ui/portrait';
import { GearIcons } from './ui/gearIcons';
import { BannerTurns, TURN } from './ui/bannerTurns';
import { checkAchievements, freezeStats, getAccountStats, getStats, noteClass, progress, saveStats, track, trackDeath, trackRunStart, trackTime } from './ui/stats';
import { CHANGE_LOG, dayName } from './ui/changeLog';
import { bossesIn, bossLore, loreOpen, placeLore } from './ui/lore';
import { sharedFinds } from './ui/sharedPool';
import { hasTitle, titleBy, titleFor, titleShare, titlesFor, withTitle } from './ui/titles';
import { ACHIEVEMENTS, achievementsOf, CATEGORIES, REGIONS, pointsIn, pointsOf, progressOf, tally, worth, type Achievement, type CategoryId } from './ui/achievements';
import { completed, doneOf, dropsAt, tallies, zoneTallies, type Found, type Tally } from './ui/dungeonLeft';
import { roadOf, riftSpot, stepOf, stepTier, gearFor, stepOpen, stepsOpen, type Step } from './engine/rifts';
import type { Input, Rift, State } from './engine/types';
import { fetchPicture, hideLoading, keepPlace, loadBar, loadingUp, showLoading } from './ui/loading';
import { buzz, hushAudio, isMuted, MUSIC_LEVELS, musicSetting, setMuted, setAmbience, setMusic, setMusicSetting, sfx, unlockAudio } from './ui/audio';
import { Controls, HOLD_MS } from './ui/input';
import { matsLine, professionsScreen, readyCount } from './ui/professions';
import { loadStore, takeIn } from './ui/materials';
import { disenchant, type MatId, type Mats } from './engine/professions';
import { gatherSpots } from './engine/gather';
import { FlipPad, flipModeOf, flipWanted, nextPress, PAD_HOLD, padsIn, type FlipMode, type Pad } from './ui/flipPad';
import { EDGE, ABILITY_ICON, ARCHER_GLYPH, NAMES, iconFor, petIcon, FRAMES_CLEAR, PROCS, CORNER, CLUSTER_AT, procSpots, SLOT_SIZE, STRIKE, REACH, STYLE_BTN, TARGET_BTNS, fan, PAD, PAD_PHONE, padArc, isTablet, FLIP, FLIP_PAD, flipCover, flipSpots, setCovered, screenH, ARROW_KEYS, ARROW_KEYS_TABLET, arrowSpots } from './ui/layout';
import { CLASS_COLOUR, CLASS_UI, arcOf, barOf, bigsOf, hallOf, popsOf, slotSkillsOf } from './ui/classes';
import { hintDue, keepHints, loadHints, runOn, type HintId, type Straight } from './ui/hints';
import { SLOTS_HELD, loadoutOf, setFor, withSkill, type Loadout } from './ui/loadout';
import { LOCAL_NAMES } from './ui/localNames';
import { FRESH_OVER, IDENTITY, lastFew, SYNERGY, ownBleed, SKILLS, skillOf, type GroundDef, type Skill } from './engine/skills';
import { setsWorn } from './ui/gearLook';
import { biteOf, drawBite } from './ui/bite';
import { fetchWorn } from './ui/tierSets';
import { heroOf } from './ui/physique';
import { figureFor, loadModels, request, requestAhead, type ModelKey } from './ui/models';
import { randomName } from './ui/famousNames';
import { FACTIONS, RACE_CITY, homeSeed, HORDE_OPEN, RACE_BLURB, RACE_HOME, RACE_NAMES, SEX_NAMES, bornAs, factionOf, raceOf, racesFor, sexOf, shotOf, type Faction, type RaceId, type Sex } from './ui/races';
import { guardName, isGarrison } from './engine/garrison';
import { rankName, rivalName, RIVALS, typeOfRival, type Rival } from './engine/rivals';
import { View, shapeOf, LOOT_COLOURS, coatOf, enemyFigure, enemyModel, enemyReady, idleClip, mobModels, ownName, questMob, setFlight } from './ui/view';
import { LIGHT, setNight } from './ui/light';
import { loadClothes } from './ui/clothes';
import { loadGround } from './ui/tiles';
import { GFX, GFX_CHOICES, GFX_DEFAULT, LOOKS, STANDOUT, U, applyLook, applyStandout, saveGfx, type Gfx } from './ui/gfx';
import { fetchRound } from './ui/world';
import { MiniMap, SUB_BOSS, VILLAIN, type Goal, type Mark } from './ui/minimap';
import { ZoneMap, QUEST_COLOURS, type PinKind } from './ui/zoneMap';
import { mapIcons, pinOf } from './ui/mapPins';
import { FLIGHT_NEW, MARK, markScale, markTexture, type GiverMark } from './ui/folk';
import { GIVER_SPOTS, inTown, offWalls } from './engine/town';
import { applyBundle, isNewer, lastPushedAt, onSync, pullBundle, pushNow, type SyncResult } from './ui/cloud';
import { checkToken, getToken, setToken } from './ui/github';
import { RUN_VERSION, loadRun, saveRun, staleRun, type RunSave } from './ui/runSave';
import { heroLine, hhmm, losses, parseStats, purse } from './ui/dashboard';
import { CharStage, RACE_SCENE, stageAhead } from './ui/charStage';
import { FACE_WORD, choicesOf, fitting, randomLook, tidy, whoOf, type Look } from './ui/groom';
import { HORN_COLOURS } from './ui/hairdo';
import { activeId, canMake, characters, changeLook, changeRace, changeSex, deleteCharacter, dropTestCharacter, isStale, newborn, newCharacter, newcomer, renameCharacter, selectCharacter, untouched } from './ui/roster';

/** A zone's level in words: the range it rises through with you, so it reads the same whatever level you are (Steve 2026-12-27). */
const levelWords = (k: ZoneKind) => { const from = ZONE_LEVEL[k as WildKind], to = ZONE_TOP[k as WildKind] ?? from; return `Level ${to > from ? `${from}–${to}` : from}`; };

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
/** An element's words, set only when they change: set every frame, even to the same, they have the whole page laid out again. */
const write = (el: HTMLElement, to: string) => { if (el.textContent !== to) el.textContent = to; };
const canvas = $<HTMLCanvasElement>('game');
const overlay = $('overlay'), banner = $('banner');
const buttonsEl = $('buttons'), frames = $('frames'), rageFill = $('ragefill'), hpFill = $('hpfill'), hpBite = $('hpbite'), tgtBite = $('tgtbite'), hpText = $('hptext'), lvl = $('lvl'), xpFill = $('xpfill');
/** The time of day under the minimap (the phone's own clock), each minute. */
{ const el = $('clock'), tick = () => { const d = new Date(); el.textContent = `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`; }; tick(); setInterval(tick, 10000); }
const questsEl = $('quests'), hearthBtn = $('hearth'), bagBtn = $('bagbtn'), autoRunBtn = $('autorun'), lootBtn = $('loot'), targetEl = $('target'), tgtFill = $('tgtfill'), tgtHp = $('tgthp'), tgtName = $('tgtname'), tgtLvl = $('tgtlvl'), castbar = $('castbar'), errEl = $('err'), questCard = $('questcard'), deathBox = $('deathbox');
const bStyle = $('b-style'), bStrike = $('b-charge'), bPrev = $('b-tprev'), bNext = $('b-tnext'), tcycle = $('tcycle'); // (the big button: Charge)
const procs = $('procs');
/** The view: Diablo 3's, high and far back (the default), or behind him, WoW's third person (Steve's backlog, 2026-12-21);
 *  kept in the browser (Settings → Camera). (A new key: a browser may still hold the old setting's, from before the high view.) */
const CAMERA_KEY = 'laststand-view';
/** The view from behind, as an option in Settings: off for now (Steve 2026-12-23), may come back. */
const BEHIND_VIEW: boolean = false;
const cameraMode = (): 'behind' | 'top' => (BEHIND_VIEW && localStorage.getItem(CAMERA_KEY) === 'behind' ? 'behind' : 'top');
/** Camera zoom, 70–160% (more is closer: the camera's distance is divided by it), in steps of 10; kept in the browser. */
/** The mini map keeps north up, unless set to turn with the view (Settings → Mini map). */
const MAP_KEY = 'laststand-mapnorth';
/** The waypoint arrow at the screen's edge pointing to the quest: off unless switched on (Settings → Waypoint arrow). */
const GUIDE_KEY = 'laststand-guide';
/** Below this level with no quest taken, the waypoint arrow shows whatever Settings say, to a giver (Steve's kids missed the givers, 2026-12-19). */
const GUIDE_UNTIL = 3;
/** How he's moved (Settings → Gameplay → Movement): dragging anywhere (a phone's own), the tablet's fixed joystick ('1';
 *  a tablet's own), or the arrow keys ('arrows', Steve 2026-12-19: WoW's WASD, the camera turned by dragging). */
const PAD_KEY = 'laststand-joystick';
type MoveMode = 'drag' | 'pad' | 'arrows';
const moveMode = (): MoveMode => (isTablet(innerWidth, innerHeight) ? 'pad' : 'drag'); // (Last Stand, Steve 2026-12-19: one-handed as Questfall: drag anywhere, or drag the big button, to move)
/** FlipPad mode (`src/ui/flipPad.ts`): by itself, on or off, how much of the screen the pad hides (a share of its width) and whether A and B are swapped. */
const FLIP_KEY = 'laststand-flippad', FLIP_COVER_KEY = 'laststand-flippad-cover', FLIP_SWAP_KEY = 'laststand-flippad-swap';
let padIn = padsIn().length > 0, folded = false; // (`folded`: still plugged in, but folded away from the screen)
const flipMode = (): FlipMode => flipModeOf(localStorage.getItem(FLIP_KEY));
const flipOn = () => flipWanted(flipMode(), padIn) && !folded && !isTablet(innerWidth, innerHeight), flipSwap = () => localStorage.getItem(FLIP_SWAP_KEY) === '1';
const flipShare = () => { const v = Number(localStorage.getItem(FLIP_COVER_KEY) ?? FLIP.cover); return Number.isFinite(v) ? Math.min(FLIP.max, Math.max(FLIP.min, v)) : FLIP.cover; };
/** The page stopped above the pad, before anything asks how big it is. */
const fitFlip = () => { const px = flipOn() ? flipCover(innerWidth, innerHeight, flipShare()) : 0; setCovered(px); document.documentElement.style.setProperty('--cover', `${px}px`); document.documentElement.classList.toggle('flip', flipOn()); };
fitFlip(); addEventListener('resize', fitFlip);
const guideOn = () => localStorage.getItem(GUIDE_KEY) === '1';
/** The quest arrow head round him (Settings, on unless switched off: Steve 2026-12-19). */
const QARROW_KEY = 'laststand-quest-arrow';
const qArrowOn = () => localStorage.getItem(QARROW_KEY) !== '0';
/** Helper tips (Steve 2026-12-20, Settings): the bag-full reminder and the red line for an ability short of its resource. */
const TIPS_KEY = 'laststand-tips';
const tipsOn = () => localStorage.getItem(TIPS_KEY) !== '0';
/** The global cooldown, on trial (Steve 2026-12-30): off unless switched on. */
const GCD_KEY = 'laststand-gcd';
const gcdOn = () => localStorage.getItem(GCD_KEY) === '1';
/** How it's shown, to be picked from (Steve 2026-12-30: every button swept by a bright hand made him "a bit dizzy"): a thin ring round the big button, a faint sweep or a fading shade on them all, or nothing. */
const GCD_LOOKS = { ring: 'Ring', sweep: 'Soft sweep', fade: 'Fade', none: 'Hidden' } as const, GCD_LOOK_KEY = 'laststand-gcd-look';
type GcdLook = keyof typeof GCD_LOOKS;
const gcdLook = (): GcdLook => { const v = localStorage.getItem(GCD_LOOK_KEY); return v && v in GCD_LOOKS ? v as GcdLook : 'ring'; };
/** Every dungeon and raid open, for trying them out (Settings → Gameplay). */
const RIFTS_KEY = 'laststand-rifts-any';
const riftsAny = () => localStorage.getItem(RIFTS_KEY) === '1';
const mapNorth = () => localStorage.getItem(MAP_KEY) !== '0';
const ZOOM_KEY = 'laststand-zoom', ZOOM = { min: 0.7, max: 1.6, step: 0.1 };
const zoomKey = () => (cameraMode() === 'behind' ? `${ZOOM_KEY}-behind` : ZOOM_KEY); // (each view keeps its own)
const zoomLevel = () => { const z = Number(localStorage.getItem(zoomKey())); return z >= ZOOM.min && z <= ZOOM.max ? z : 1; };
/** How far you can see (Settings → View distance): Normal (the original 100 m haze), Far (1.5×, the default) or
 *  Farthest (2×); and the frame-rate counter (Settings → Frame rate), to see what the distance costs on a phone. */
/** Last Stand: the high camera sees only a patch round you, so the world is built and drawn only that far (no view-distance setting). */
const TOP_SIGHT = 0.9;
/** From behind you look out over the country, so more of it is built, and camps are already standing further off (m; the engine's `State.wake`). */
const BEHIND = { sight: 1.2, wake: 80 };
const FPS_KEY = 'laststand-fps', fpsEl = $('fps');
/** Nameplates on every enemy nearby (the default) or only your target's (Settings → Interface → Nameplates). */
const PLATES_KEY = 'laststand-plates', PLATES = { range: 24, most: 10, named: 4, broken: 1, wide: 136, above: 17, bare: 4, below: 7, cast: 22, debuffs: 18 }; // (wide: a plate, its level and the quest's sword on its left; named: with more plates than this up, only your target and the rares and villains keep their names, the rest stacked close as bare bars, so a big pack doesn't fill the screen (`bare`: its reach above); px: a plate's width with its level box, and how far its name reaches above the bar's middle and the bar (or the cast bar) below, and its row of debuffs under that)
/** A debuff's pop over the mob it takes (px and ms): its size, smaller when more than `crowd` go on at once, how far over
 *  the health bar, each `step` after the last, and no more than `most` at a time. */
const DEBUFF_POP = { size: 46, small: 36, crowd: 4, up: 42, time: 850, step: 40, most: 14 };
/** Names over loot on the ground: the most shown at once, how far apart they stack (px), and how quickly one slides to its place (a second). */
const LOOT_NAMES = { most: 12, row: 21, slide: 10 };
const platesAll = () => localStorage.getItem(PLATES_KEY) !== 'target';
const fpsOn = () => localStorage.getItem(FPS_KEY) === '1';
// Professions tried out before they're switched on, by the checks only: #autotest-professions.
if (location.hash.includes('autotest-professions')) PROFESSIONS.on = true;
/** The class being played (fixed for the page: switching characters reloads). */
const PLAYS = loadProfile(), CLS = PLAYS.cls;
/** Their town's seed: once a game's up, its own. */
let townNow = (): number => seedFor(PLAYS.townSeed ?? 0, homeSide(PLAYS.race));
/** Whose side you're on, and where a class learns in the city you're of. */
const SIDE = homeSide(PLAYS.race), ROAD = roadOf(SIDE), side = () => SIDE, hall = (cls = CLS) => hallOf(cls, cityOf(townNow()));
/** Its moves, and its big button's: Charge, the Archer's Concussive Shot or the Mage's Frostbolt (on the same big button). */
const MY_IDS: readonly AbilityId[] = CLASS_ABILITIES[CLS], BIGS: readonly AbilityId[] = bigsOf(CLS);
/** The one on the big button now (its loadout's: src/ui/loadout.ts). */
let BIG: AbilityId = BIGS[0];
// (the newer classes' buttons are made here, not in index.html: their arc in the cluster, their pop-ups in the second arc)
for (const id of MY_IDS) if (!BIGS.includes(id) && !document.getElementById(`b-${id}`)) {
  const b = document.createElement('button'), pop = popsOf(CLS).includes(id);
  b.id = `b-${id}`; b.className = `btn ab${pop ? ' pop hidden' : ''}`; b.innerHTML = '<b class="cd"></b>';
  if (pop) $('procs').append(b); else $('b-style').before(b);
}
const cdEl: Partial<Record<AbilityId, HTMLElement>> = {}; // (each button's sweep, with its number)
const abilityBtn = Object.fromEntries(MY_IDS.map(id => [id, $(BIGS.includes(id) ? 'b-charge' : `b-${id}`)])) as Record<AbilityId, HTMLElement>;
// (the other class's buttons stay hidden)
for (const el of document.querySelectorAll<HTMLElement>('#buttons .ab, #procs .ab')) if (!Object.values(abilityBtn).includes(el)) el.classList.add('hidden', 'other');
/** The style button's glyph (the Druid's: her forms, a bear's head and a cat's). */
const styleIcon = (st: Style) => (CLS === 'druid' ? (st === 'two' ? 'style_cat' : 'style_bear') : `style_${st}`);
/** What's on the buttons round the big one (its loadout's). */
let MY_ARC: readonly AbilityId[] = arcOf(CLS);
const MY_POPS: readonly AbilityId[] = popsOf(CLS);
/** A moment of slow motion (on a parry). */
const SLOWMO = { time: 0.25, scale: 0.4 };
/** How long a new level's ding is left clear of any card (ms). */
const DING_SEEN = 2600;

/** Menu icons (game-icons.net, credited). */
const SETTINGS_ICON = gameIcon('settings');
const SPEAKER = (off: boolean) => gameIcon(off ? 'muted' : 'sound');

/** HTML-safe text (names are typed in). */
const esc = (t: string) => t.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!);
/** Something threw while the game was starting, or the world was being put back or played (Steve 2026-12-21: a saved
 *  world that wouldn't load left a black screen). A card says what went wrong; Back to Stormwind keeps the character but
 *  sets the world in progress aside (kept under laststand-run-broken, given back once by the next build) and starts afresh in the city. */
let fatalShown = false;
function fatal(err: unknown) {
  console.error(err);
  if (fatalShown) return;
  fatalShown = true;
  const e = err instanceof Error ? err : new Error(String(err));
  const where = (e.stack ?? '').split('\n').filter(l => /\d:\d/.test(l)).slice(0, 3).map(l => l.trim()).join('\n');
  try { localStorage.setItem('laststand-crash', JSON.stringify({ at: new Date().toISOString(), build: __BUILT_AT__, message: e.message, stack: e.stack ?? '' })); } catch { /* storage unavailable */ }
  document.body.classList.add('menu');
  overlay.innerHTML = `<h1>Something went wrong</h1><pre class="crash">${esc(e.message)}\n${esc(where)}</pre>
    <button id="crhome" class="alt">Back to the city</button><button id="crretry">Try again</button>`;
  overlay.classList.add('on'); overlay.classList.remove('page'); hideLoading();
  $('crretry').addEventListener('click', () => location.reload());
  $('crhome').addEventListener('click', () => {
    try { const run = localStorage.getItem('laststand-run'); if (run !== null) localStorage.setItem('laststand-run-broken', run); localStorage.removeItem('laststand-run'); } catch { /* storage unavailable */ }
    location.reload();
  });
}
/** A die (roll another name). */
const DICE_ICON = `<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="3.5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="8.5" cy="8.5" r="1.6"/><circle cx="15.5" cy="8.5" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="8.5" cy="15.5" r="1.6"/><circle cx="15.5" cy="15.5" r="1.6"/></svg>`;
/** A close cross (top right of a screen). */
const BACK_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15.6 3.6 17 5l-7 7 7 7-1.4 1.4L7.2 12z"/></svg>';
const CLOSE_ICON = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.6 4.2 12 10.6l6.4-6.4 1.4 1.4-6.4 6.4 6.4 6.4-1.4 1.4-6.4-6.4-6.4 6.4-1.4-1.4 6.4-6.4-6.4-6.4z"/></svg>`;
/** The Hearthstone: a smooth grey-blue stone with a glowing rune on it (our own drawing). */
/** Loot's pouch: a painted drawstring purse of worn, stitched leather tied with a gold cord, empty and slumped (Steve:
 * you may have little or nothing in it; scripts/blender/loot_icon.py, like the ability icons). */
/** The bag you carry, painted (scripts/icons/bags.py): tier 0 the pouch you start with, then each bag the
 *  merchant sells (BAG.bags), each one of WoW's own (docs/bags.md). The inventory button above the Hearthstone, Loot and the merchant's
 *  Buy row all show it (Steve, 2026-12-18). */
// The target portrait's dragon frames (an elite's gold, a rare's silver), from public/ by their hashed addresses.
for (const k of ['pad', 'floor'] as const) document.documentElement.style.setProperty(`--${k}`, `${EDGE[k]}px`); // (the padding round the screen)
for (const k of ['elite', 'rare']) document.documentElement.style.setProperty(`--dragon-${k}`, `url(${new URL(asset(`frames/${k}.webp`), location.href).href})`); // (whole: a var() url is read against the stylesheet)
const bagImg = (tier: number) => `<img src="${asset(`bags/bag${Math.max(0, Math.min(BAG.bags.length, tier))}.webp`)}" alt="" draggable="false">`;
const HEARTH_ICON = `<img class="paint" src="${asset('items/hearthstone.webp')}" alt="" draggable="false">`;


// Fill the buttons with their icons, and put them in their places (src/ui/layout.ts).
let iconWeapon: Weapon | undefined;
/** Every ability's button glows in its own colour for a moment as it's used (PRESS_SHOW_MS), throwing out rings. */
const PRESS_SHOW_MS = 450;
const RING: Partial<Record<AbilityId, string>> = {
  heroic: '#ff4a2a', charge: '#f0c86a', cleave: '#3ad06a', rend: '#e0302a', thunderclap: '#5aa8ff', overpower: '#f0c86a', execute: '#f0c86a',
  concussive: '#f0c86a', arcane: '#b478ff', multishot: '#3ad06a', sting: '#8ad040', trap: '#7fd8ff', rapidfire: '#ff9a3a', killshot: '#ff4a2a',
  fireblast: '#ff8a2a', frostbolt: '#7ad0ff', missiles: '#c890ff', ignite: '#ff5a1a', nova: '#a8ecff', icelance: '#9ae4ff', pyroblast: '#ff4a2a', // (the Mage's)
  cheapshot: '#f0c86a', sinister: '#e8e8f0', bladeflurry: '#e0e070', garrote: '#a8b8e0', fanofknives: '#9ad8c0', riposte: '#f0e0a0', eviscerate: '#ff4a4a', // (the Rogue's)
};
for (const [id, [c]] of Object.entries(ARCHER_GLYPH) as [AbilityId, [string, string]][]) RING[id] ??= c; // (the newer classes': their glyph's colour)
const pressedUntil: Partial<Record<AbilityId, number>> = {};
function dressButtons(weapon?: Weapon) {
  for (const id of MY_IDS) {
    if (BIGS.includes(id) && id !== BIG) continue;
    const el = abilityBtn[id];
    el.querySelectorAll(':scope > svg, :scope > img, :scope > .paint').forEach(n => n.remove());
    el.insertAdjacentHTML('beforeend', iconFor(id, weapon));
    el.setAttribute('aria-label', NAMES[id]);
  }
}
dressButtons();
// Sound starts on the first touch anywhere (browsers need one), so the menus have sound too.
addEventListener('pointerdown', () => unlockAudio(), { once: true, capture: true });
/** Left-handed (Settings → Gameplay, Last Stand): the cluster on the left, mirrored (its box is BUTTONS_W wide), the bag and Hearthstone on the right. */
/** The quest board (where: boardAt in the engine): how near a tap counts (px), its ! `mark` high (m). */
const BOARD_AT = { tap: 46, mark: 4.6 };
/** How long a trainer's row is held for its tooltip (ms). */
const TRAIN_HOLD = 420;
const LEFTY_KEY = 'laststand-lefty', BUTTONS_W = 300, lefty = () => localStorage.getItem(LEFTY_KEY) === '1';
const at = (el: HTMLElement, x: number, y: number) => { el.style.left = `${lefty() && !flipOn() ? BUTTONS_W - x : x}px`; el.style.bottom = `${y}px`; };
/** The abilities you have, fanned out evenly round the Charge button (redone when you learn one). Until Charge is
 *  learned, Heroic Strike takes the big button's place and size; when Charge comes, it glides out to its place in the
 *  fan (the buttons ease between places: `#buttons.anim`). */
let arcKey = '';
/** The moves known when last drawn (null before the first frame: those aren't new), and those learned but not yet shown
 *  popping in. */
/** The global cooldown's ring, round the big button. */
const gcdRing = document.createElement('i'); gcdRing.id = 'gcdring'; let ringWas = 0;
let knownBefore: Set<AbilityId> | null = null, rankBefore = new Map<AbilityId, number>();
const freshQueue = new Map<AbilityId, 'fresh' | 'rankup'>(); // (a new move pops in; a new rank of one swells where it is)
/** How high the cluster's buttons reach (px over its bottom, their rims included): the frames keep above it. */
let fanTop = STRIKE.y + STRIKE.size / 2 + 5;
/** The top of the joystick's (or arrow keys') arc of buttons, px over the screen's bottom; 0 with neither. */
let arcTop = 0;
/** FlipPad mode: the moves' places over the pad, in the cluster's own px. */
const flipNow = () => { const f = flipSpots(innerWidth), left = innerWidth - CLUSTER_AT.right - BUTTONS_W, inBox = (p: { x: number; y: number }) => ({ x: p.x - left, y: p.y - CLUSTER_AT.bottom }); return { ...f, inBox }; };
const put = (el: HTMLElement, p: { x: number; y: number }) => { el.style.left = `${p.x}px`; el.style.bottom = `${p.y}px`; };
function placeArc(known: AbilityId[], heroicBig = false) {
  if (flipOn()) {
    const k = `flip|${known.join()}|${innerWidth}`; if (k === arcKey) return; arcKey = k;
    const f = flipNow(); fanTop = f.top - CLUSTER_AT.bottom; put(bStrike, f.inBox(f.big));
    [['A', f.big, FLIP_PAD.big], ...['B', 'X', 'Y', 'R1'].map((key, i) => [key, f.slots[i], FLIP_PAD.slot]), ['R2', f.pops[0], FLIP_PAD.pop]].forEach(([key, spot, size], i) => {
      const id = `pk${i}`, el = document.getElementById(id) ?? procs.appendChild(Object.assign(document.createElement('i'), { id, className: 'padkey', textContent: key as string })), p = f.inBox(spot as { x: number; y: number });
      put(el, { x: p.x, y: p.y + (size as number) / 2 * f.k }); el.hidden = key === 'R2' || i > known.length; // (R2's while there's a pop-up: `placeLoot`)
    });
    popsKey = '';
    known.slice(0, f.slots.length).forEach((id, i) => { put(abilityBtn[id], f.inBox(f.slots[i])); abilityBtn[id].classList.remove('big'); });
    return;
  }
  const k = `${known.join()}|${heroicBig}`; if (k === arcKey) return; arcKey = k;
  const inFan = heroicBig ? known.filter(id => id !== 'heroic') : known, pos = fan(inFan);
  fanTop = Math.max(STRIKE.y + STRIKE.size / 2, ...inFan.map(id => pos[id]!.y + SLOT_SIZE / 2)) + 5;
  for (const id of inFan) { at(abilityBtn[id], pos[id]!.x, pos[id]!.y); abilityBtn[id].classList.remove('big'); }
  if (heroicBig) { at(abilityBtn.heroic, STRIKE.x, STRIKE.y); abilityBtn.heroic.classList.add('big'); }
}
// A new move's (or rank's) glow fades by itself; then it's an ordinary button again.
document.addEventListener('animationend', e => { if (e.animationName === 'newfade') (e.target as HTMLElement).classList.remove('fresh', 'rankup'); });
setTimeout(() => $('buttons').classList.add('anim'), 2500); // (no gliding as the game first lays them out)
/** The pop-ups' places in the second arc: each move always comes up in its own, and Loot takes the first that's free. */
let procAt: { x: number; y: number }[] = [], cornerBtns: { x: number; y: number }[] = Object.values(CORNER), lootAt = -1;
/** FlipPad mode: which pop-ups were up when last placed (the first is always R2's). */
let popsKey = '';
function placeProcs() {
  const f = flipOn() ? flipNow() : null; lootAt = -1; popsKey = '';
  procAt = f ? Array.from({ length: MY_POPS.length + 1 }, (_, i) => f.inBox(f.pops[Math.min(i, f.pops.length - 1)])) : procSpots(innerWidth, cornerBtns, MY_POPS.length + 1);
  procs.style.setProperty('--pop', `${f ? FLIP_PAD.pop * f.k : PROCS.size}px`);
  MY_POPS.forEach((id, i) => at(abilityBtn[id], procAt[i].x, procAt[i].y));
}
/** Loot's: it stays put unless a move comes up where it is. */
function placeLoot(btn: HTMLElement) {
  if (flipOn()) {
    const up = MY_POPS.filter(id => !abilityBtn[id].classList.contains('hidden')), key = `|${up.join()}`; if (key === popsKey) return; popsKey = key;
    up.forEach((id, i) => at(abilityBtn[id], procAt[i].x, procAt[i].y)); at(btn, procAt[up.length].x, procAt[up.length].y);
    const r2 = document.getElementById('pk5'); if (r2) r2.hidden = !up.length;
    return;
  }
  const free = (i: number) => i >= MY_POPS.length || abilityBtn[MY_POPS[i]].classList.contains('hidden');
  if (lootAt >= 0 && free(lootAt)) return;
  lootAt = procAt.findIndex((_, i) => free(i)); at(btn, procAt[lootAt].x, procAt[lootAt].y);
}
function placeButtons() {
  document.body.classList.toggle('lefty', lefty() && !flipOn()); arcKey = '';
  at(bStrike, STRIKE.x, STRIKE.y);
  if (flipOn()) document.documentElement.style.setProperty('--flipk', String(flipNow().k));
  placeArc([...MY_ARC]);
  placeProcs();
  at(bStyle, STYLE_BTN.x, STYLE_BTN.y);
}
placeButtons();

document.addEventListener('contextmenu', e => e.preventDefault());
document.addEventListener('gesturestart', e => e.preventDefault());

declare global { interface Window { __game?: () => State; __set?: (fn: (s: State) => void) => void; __tp?: (x: number, z: number) => void; __zone?: () => unknown; __drop?: () => void; __doll?: (k: string) => void } }

/** A zone as the loading screen knows it: its picture's name and what it's called (a city's by which it is). */
const placeOf = (k: ZoneKind, townSeed: number): [string, string] => k === 'town' ? [cityOf(townSeed), cityName(townSeed)] : [k, BIOME_LABEL[k]];
/** Where a character will wake: the place they were last in, or where they set out from if they've not been anywhere. */
const wakesIn = (run: RunSave | null, me: Pick<Profile, 'townSeed' | 'race' | 'level' | 'asleep'>): [string, string] => {
  const own = homeSide(me.race);
  return run && sideOf(run.state.worldSeed) === own ? placeOf(zoneKind(run.state.worldSeed), run.state.townSeed) : placeOf(startsIn(me), seedFor(me.townSeed ?? 0, own));
};

async function start() {
  overlay.classList.add('on'); overlay.innerHTML = ''; // (under the loading screen, up since the page opened: index.html, loading.ts)
  // (Enter world as another character: the page has just been loaded again for them, and their drum and roar play over it.)
  try { if (sessionStorage.getItem('laststand-enter') === '1') { unlockAudio(); sfx.enterWorldSoon(); } } catch { /* storage unavailable */ }
  // Progress saved to GitHub from another device: if it's newer than this one's, take it and start again with it.
  if (getToken()) {
    const remote = await Promise.race([pullBundle().catch(() => null), new Promise<null>(r => setTimeout(() => r(null), 5000))]);
    if (remote && isNewer(remote)) { applyBundle(remote); location.reload(); return; }
  }
  dropTestCharacter(); // (the old test character, if this browser still has it: roster.ts)
  const me = loadProfile(), hero = figureFor(me);
  const heroes = [hero, ...characters().map(r => figureFor(r))]; // (every character's, for the character select's dais)
  // Only what's needed to start is waited for: the heroes, and the mobs about him where he left off (and the Druid's
  // beasts, the pet); the rest of the zone's mobs come once he's in (View.stock).
  const run = loadRun(), wakeAt = run && sideOf(run.state.worldSeed) === SIDE ? run.state.worldSeed : me.townSeed ? zoneSeed(seedFor(me.townSeed, homeSide(me.race)), startsIn(me)) : WORLD_SEED;
  showLoading(...wakesIn(run, me), false);
  if (run) setFlight(zoneKind(wakeAt)); // (the coats his zone's mobs wear)
  const need = run ? run.state.enemies.map(e => enemyModel(shapeOf(e), coatOf(e), ownName(e), e.foe)[0]) : [];
  if (me.cls === 'druid') need.push('bear', 'tiger');
  if (run?.state.pet) need.push(PET_FAMILIES[run.state.pet.family].model as ModelKey);
  void loadGround(); void loadClothes(); // (the ground's tiles and the plain clothes' cloth come alongside: waited for below)
  if (run) fetchRound(run.state.worldSeed, run.state.player.pos.x, run.state.player.pos.z);
  await loadModels(import.meta.env.BASE_URL, (d, t) => loadBar(0.12 + 0.55 * d / t, 0.5), [...new Set(heroes)], need); // (the heroes' races' models, if not Human's)

  { const on = setsWorn(shownWorn(me), me.cls), race = raceOf(me); await fetchWorn(on.shared, on.tiers, race === 'human' ? undefined : race, !!heroOf(hero)?.other); } // (what he has on: any other character's comes in as the home screen shows them)
  if (run) requestAhead(mobModels(zone(wakeAt)));
  await loadGround(); await loadClothes();
  const view = new View(canvas, $('pops'), wakeAt, me.cls, hero, me.look); // (the zone he'll wake in, so it's built only once)
  const minimap = new MiniMap($('minimap') as HTMLCanvasElement), subzone = $('subzone');
  /** "Auto saving" under the place name, for SAVING.shown ms after each save that's shown (a save itself is instant). */
  let savingTimer = 0;
  const savingNote = () => { const el = $('saving'); el.hidden = false; clearTimeout(savingTimer); savingTimer = window.setTimeout(() => { el.hidden = true; }, SAVING.shown); };
  /** On the maps: loot lying about to pick up (not a quest's reward, which comes to you). */
  const hex = (n: number) => `#${n.toString(16).padStart(6, '0')}`;
  const mapMarks = (): Mark[] => {
    const z = zone(state.worldSeed);
    return [
      ...[rareSeen(state)].flatMap(r => r ? [{ x: r.x, z: r.z, kind: 'rare' as const, colour: '#e6edf6', name: r.name }] : []), // (the rare elite, once you've been near him or he's all that's left: a silver star, Steve 2026-12-24 and 30; its name when it's tapped on the zone's map)
      ...villainsSeen(state, villainsSlain()).filter(v => !state.givers.some(g => g.status === 'taken' && questDef(state, g.quest).named === v.name)).map(v => ({ x: v.x, z: v.z, kind: 'boss' as const, colour: VILLAIN, name: v.name })), // (the named villains found and never slain, a silver skull: Steve 2026-12-30; one whose quest you're on has its own mark)
      ...bossesUp(state).map(b => ({ x: b.x, z: b.z, kind: 'boss' as const, colour: SUB_BOSS, name: isFight(b.type) ? fightName(b.type, otherSide(sideOf(state.townSeed))) : ENEMY_NAMES[b.type] })), // (a dungeon's bosses besides its last, till they're down: Steve 2026-12-29)
      ...state.loot.filter(l => l.reward === undefined).map(l => ({ x: l.pos.x, z: l.pos.z, kind: 'loot' as const, colour: hex(LOOT_COLOURS[l.item.rarity ?? 'green'].beam) })),
      // Veins, herbs and schools of fish near enough to turn aside for, as WoW's tracking (professions).
      ...(PROFESSIONS.on ? gatherSpots(state.worldSeed).filter((o, n) => state.picked?.[zoneKind(state.worldSeed)]?.[n] === undefined && Math.hypot(o.x - state.player.pos.x, o.z - state.player.pos.z) < 60).map(o => ({ x: o.x, z: o.z, kind: 'gather' as const, colour: '#f0c040' })) : []),
      // The quest givers, as one mark (they stand close together): a gold ? if one has a quest done, else a gold ! if one
      // has a quest you can take, else a grey ? (yours, not yet done).
      ...(giverGlyph() && atQuests(state) ? [{ ...giversAt(), kind: 'giver' as const, ...giverGlyph()! }] : []),
      // Someone out by a landmark with a quest for you, or yours to hand in: their own mark.
      ...state.givers.flatMap((g, k) => awayAt(g) && giverHere(state, k) && g.status !== 'turned' ? [{ ...giverAt(state, k), kind: 'giver' as const, glyph: g.status === 'offer' ? '!' : '?', colour: g.status === 'taken' ? '#a8a8a8' : '#ffd200' }] : []),
      // (In the city, with a talent point to spend: the barracks or archery range, in orange, where they're learnt.)
      ...(trainer() && freePoints() > 0 ? [{ x: trainer()!.x, z: trainer()!.z, name: hall().name, kind: 'giver' as const, colour: '#ff9a2a', glyph: '+' }] : []),
      ...(stoneInUse() ? [{ ...stoneInUse()!, name: 'Meeting Stone', kind: 'giver' as const, colour: '#5cb8ff', glyph: '◆' }] : []), // (the Meeting Stone)
      ...(state.rift?.on && state.rift.home ? [{ ...state.rift.home, kind: 'giver' as const, colour: '#7fc4ff', glyph: '◆' }] : []), // (in one, done: the portal home)
      ...(boardFirst() ? [] : [{ ...z.flight.at, name: 'Flight master', kind: 'flight' as const, colour: knowsPath(state, hereKind(state)) ? '#ffd200' : FLIGHT_NEW[1] }]), // (the flight master: green till you've learnt his flight path)
      ...(handInAt() ? [{ ...handInAt()!, name: 'Bounty board', kind: 'board' as const, colour: '#ffd200', glyph: '?' }] : []), // (a quest to hand in: the ? that's over the board, Steve 2026-12-28)
    ];
  };
  /** Where the bounty board stands, if there's a quest to hand in at it. */
  const handInAt = () => bountiesReady(state) ? boardAt(state) : null;
  /** Where to go: the quest's objectives; a giver's shows their ! or ? (so it's clear it's them). */
  const mapGoals = (): Goal[] => {
    if (state.phase !== 'fight' && state.corpse) return [{ ...state.corpse, glyph: '\u2620\ufe0e' }]; // (a ghost: its corpse, a skull)
    const town = zone(state.worldSeed).town, hand = handInAt();
    if (state.rift?.on && state.rift.home) return []; // (its last boss down: no skull till it's reset; the portal home has a mark of its own)
    if (state.rift?.on && state.boss !== null) return objectives(state, false).map(o => ({ ...o, name: ENEMY_NAMES[guardianIn(state.rift!.zone)!] })); // (a dungeon's last boss)
    const goals = objectives(state, false).filter(o => o.x !== hand?.x || o.z !== hand.z); // (the board has its own ?)
    const mine = goals.filter(o => !atQuests(state) || !town?.givers.some(g => g.x === o.x && g.z === o.z));
    const g = giverGlyph();
    return mine.length < goals.length && g ? [...mine, { ...giversAt(), glyph: g.glyph }] : mine;
  };
  /** Where the givers stand (their middle), and the mark they share on the maps. */
  const giversAt = () => { const gs = state.givers.map((_, k) => k).filter(k => giverHere(state, k) && !awayAt(state.givers[k])).map(k => giverAt(state, k)); return { x: gs.reduce((a, g) => a + g.x, 0) / gs.length, z: gs.reduce((a, g) => a + g.z, 0) / gs.length }; };
  /** The city's building where this class learns its talents (the Warrior's barracks, the Hunter's archery range, the
   *  Mage's Wizard's Sanctum, the Rogue's tavern), if you're in the city. */
  const trainer = () => {
    const z = zone(state.worldSeed);
    if (z.kind !== 'town' || !z.town) return null;
    const k = hall().piece;
    return z.town.pieces.find(q => q.kind.startsWith(k)) ?? null;
  };
  const giverGlyph = (): { glyph: string; colour: string } | null => {
    const here = state.givers.filter((g, k) => giverHere(state, k) && !awayAt(g) && !isErrand(g.quest));
    return here.some(g => g.status === 'done') ? { glyph: '?', colour: '#ffd200' }
      : here.some(g => g.status === 'offer') ? { glyph: '!', colour: '#ffd200' }
      : here.some(g => g.status === 'taken') ? { glyph: '?', colour: '#a8a8a8' } : null;
  };
  /** The places of a zone not yet found (kept for good, as WoW's map: explore.ts, `Recent.places`); a dungeon's are all shown. */
  const fogOf = (k: ZoneKind = hereKind(state), z = zone(state.worldSeed)) => {
    const all = placesOf(z), known = exploredIn(state, k);
    return { all, hidden: k !== 'town' && isRift(k) ? [] : all.filter((_, i) => !known.includes(i)) };
  };
  // Tap the mini map: the zone's map takes over the screen (the game carries on behind it, so auto run keeps going; no
  // world map: Steve 2026-12-20). Close under it (or ×) closes it.
  const worldmap = $('worldmap'), wmCanvas = worldmap.querySelector('canvas')!, wmTitle = worldmap.querySelector('.ttl')!;
  let mapZone: ZoneKind | null = null, mapDrawn = 0;
  /** While the map's open the game runs on: the zone you're in is redrawn as you move (and flying on, the map
   *  follows you into the next zone); anything else that stops the game (a menu, a trainer, a level's new move) closes it. */
  const keepMap = (now: number) => {
    if (worldmap.hidden) return;
    if (paused && !loadingUp()) { closeMap(); return; }
    const k = hereKind(state);
    if (k !== mapZone || now - mapDrawn >= 100) { mapDrawn = now; showZoneMap(k); }
  };
  // Its quests (Steve 2026-12-26: "see how Questie does it"; zoneMap.ts): those you're on here, each its own colour, one picked or none.
  const zoneMap = new ZoneMap(wmCanvas, minimap), wmView = worldmap.querySelector<HTMLElement>('.view')!, wmSay = worldmap.querySelector<HTMLElement>('.say')!, wmGoals = worldmap.querySelector<HTMLElement>('.goals')!;
  let mapPick: number | null = null, mapGoalsKey = '';
  const PIN_OF: Partial<Record<QuestDef['kind'], PinKind>> = { slay: 'slay', collect: 'loot', gather: 'loot', use: 'use', explore: 'find', wanted: 'boss', boss: 'boss' };
  const mapQuests = () => state.givers.map((g, k) => ({ g, k })).filter(x => (x.g.status === 'taken' || x.g.status === 'done') && x.g.where === hereKind(state) && !isErrand(x.g.quest))
    .map(({ g, k }, n) => ({ g, k, q: questDef(state, g.quest), kind: PIN_OF[questDef(state, g.quest).kind] ?? 'find', colour: QUEST_COLOURS[n % QUEST_COLOURS.length], spots: questSpots(state, k) }));
  /** The map as wide as the screen allows and never so tall that the quests under it don't fit. */
  const fitMap = () => { const shape = zoneMap.shape(), w = Math.min(innerWidth - 2 * EDGE.pad - 8, (screenH() - 160 - mapQuests().length * 52) * shape); wmView.style.width = `${w}px`; wmView.style.aspectRatio = String(shape); };
  const listGoals = (quests: ReturnType<typeof mapQuests>) => {
    const key = `${mapPick}|${zoneMap.shape()}|${quests.map(x => `${x.k}:${x.g.quest}:${x.g.have}:${x.g.status}`).join()}`;
    if (key === mapGoalsKey) return;
    mapGoalsKey = key; fitMap();
    wmGoals.innerHTML = quests.map(({ g, k, q, kind, colour }) => {
      const line = goalLine(q, g.have, g), cut = line.lastIndexOf(': '), done = g.status === 'done';
      return `<button data-k="${k}" class="${mapPick === k ? 'on' : ''}" style="--c:${colour}"><img src="${pinOf(kind, colour, 64).toDataURL()}" alt=""><span${done ? ' class="done"' : ''}>${line.slice(0, cut)}</span><b class="ct${done ? ' done' : ''}">${line.slice(cut + 2)}</b></button>`;
    }).join('');
  };
  void mapIcons().then(() => { mapGoalsKey = ''; }); // (opened before they'd come: the list drawn again)
  const pickOnMap = (k: number | null) => { mapPick = k; sfx.pick(); if (mapZone) showZoneMap(mapZone); };
  wmGoals.addEventListener('click', e => { const b = (e.target as HTMLElement).closest<HTMLElement>('[data-k]'); if (!b) return; wmSay.hidden = true; const k = Number(b.dataset.k); pickOnMap(mapPick === k ? null : k); });
  wmCanvas.addEventListener('click', e => {
    const at = wmCanvas.getBoundingClientRect(), found = zoneMap.at(e.clientX - at.left, e.clientY - at.top), ks = [...new Set(found.flatMap(f => f.k ?? []))], said = [...new Set(found.flatMap(f => f.mark?.name ?? []))];
    const x = e.clientX - at.left, y = e.clientY - at.top, near = found.find(f => f.k !== undefined || f.mark?.name) ?? { x, y };
    // (On open land: the place it is.)
    if (!ks.length && !said.length) { const place = zoneMap.placeUnder(x, y, fogOf()); if (!place) { wmSay.hidden = true; return; } said.push(place.name); }
    wmSay.innerHTML = [...said.map(n => `<p><b>${esc(n)}</b></p>`), ...ks.map(k => { const g = state.givers[k], q = questDef(state, g.quest); return `<p><b>${esc(q.name)}</b>${goalLine(q, g.have, g)}</p>`; })].join('');
    wmSay.hidden = false;
    // (Over the picture, or under it near the top; never past the map's sides.)
    const w = wmSay.offsetWidth, h = wmSay.offsetHeight, up = near.y - h - 18 > 0;
    wmSay.style.left = `${Math.max(2, Math.min(at.width - w - 2, near.x - w / 2))}px`; wmSay.style.top = `${up ? near.y - h - 18 : near.y + 18}px`;
  });
  const showZoneMap = (k: ZoneKind) => {
    if (k !== mapZone) { mapPick = null; wmSay.hidden = true; }
    mapZone = k;
    wmTitle.textContent = k === 'town' ? townOf(state).name : BIOME_LABEL[k];
    const quests = mapQuests(), flight = zone(state.worldSeed).flight.at, same = (a: Goal, b: Goal) => a.x === b.x && a.z === b.z;
    listGoals(quests);
    // (The rest there is to go to: what the quests' own pictures and the flight master's wing don't show.)
    zoneMap.draw(state.worldSeed, zone(state.worldSeed), state.player.pos, state.player.facing, mapGoals().filter(o => o.glyph || !same(o, flight) && !quests.some(q => q.spots.some(p => same(p, o)))), mapMarks(), quests, mapPick, fogOf());
  };
  const openMap = () => {
    if (paused || state.phase !== 'fight' || !worldmap.hidden) return;
    worldmap.hidden = false; mapZone = hereKind(state); mapPick = null; mapGoalsKey = ''; wmSay.hidden = true; if (state.givers.some(g => g.status === 'taken')) usedBuilding('map');
    showZoneMap(mapZone);
  };
  $('minimap').addEventListener('click', openMap);
  const closeMap = () => { worldmap.hidden = true; };
  worldmap.querySelector('.x')!.addEventListener('click', closeMap);
  worldmap.querySelector('.close')!.addEventListener('click', closeMap);
  /** What a level brings that you didn't have: an ability, a fighting style or riding. */
  const LEARN_LINE: Record<string, string> = {
    ...Object.fromEntries(Object.entries(SKILLS).map(([id, k]) => [id, k.line])),
    heroic: 'Strikes instantly for heavy damage', charge: 'Rushes to an enemy and stuns it. Generates Rage', cleave: 'Strikes up to four enemies',
    rend: 'Makes your target bleed. May ready Overpower', thunderclap: 'Damages and slows all nearby enemies', overpower: 'Deals heavy damage. Usable after a dodge or parry, or when Rend readies it',
    arcane: 'Deals heavy damage instantly', concussive: 'Damages and slows your target. Generates Focus', multishot: 'Shoots your target and four enemies near it', sting: 'Poisons your target',
    mark: 'Arcane Shot increases the damage your target takes', rapidfire: 'Shoots your target. Usable after a critical strike', pet: 'Summons a beast to fight for you. Tamed at the archery range', sunder: 'Heroic Strike increases the damage your target takes', killshot: 'Deals heavy damage. Usable on enemies under 20% health', trap: 'Places a trap that slows enemies\' attacks', quiver: 'Allows you to wear a quiver',
    ...Object.fromEntries((['pummel', 'scatter', 'kick', 'rebuke', 'bash', 'counterspell', 'silence', 'spelllock', 'windshear', 'throttle'] as const).map(id => [id, 'Interrupts your target\'s spell'])),
    execute: 'Deals heavy damage. Usable on enemies under 20% health', two: 'Allows you to use two-handed weapons', dual: 'Allows you to use a weapon in each hand', riding: 'Allows you to ride a mount',
    // The Mage's
    fireblast: 'Deals Fire damage instantly', frostbolt: 'Damages and slows your target. Generates Mana', missiles: 'Fires a stream of missiles at your target', ignite: 'Burns your target',
    weakness: 'Fire Blast increases all damage your target takes', wandspec: 'Increases the damage of Shoot', nova: 'Slows the attacks of all nearby enemies', icelance: 'Deals Frost damage, increased against slowed enemies. Usable after a critical strike',
    pyroblast: 'Deals heavy Fire damage. Usable on enemies under 20% health', orb: 'Allows you to hold an orb in your off hand',
    // The Rogue's
    cheapshot: 'Rushes to an enemy and stuns it. Generates Focus', sinister: 'Strikes instantly for heavy damage', bladeflurry: 'Strikes up to four enemies',
    garrote: 'Makes your target bleed', expose: 'Sinister Strike increases the damage your target takes', riposte: 'Deals heavy damage. Usable after a dodge or parry',
    fanofknives: 'Damages and slows all nearby enemies', eviscerate: 'Deals heavy damage. Usable on enemies under 20% health', duals: 'Allows you to use a weapon in each hand',
    // The Priest's
    smite: 'Damages and slows your target. Generates Mana', mindblast: 'Deals Shadow damage instantly, increased against enemies suffering Shadow Word: Pain', holynova: 'Damages your target and enemies near it', swpain: 'Deals Shadow damage over time to your target',
    weaving: 'Mind Blast increases all damage your target takes', pwshield: 'Shields you from damage. Restored between fights', psychicscream: 'Slows the attacks of all nearby enemies',
    mindflay: 'Damages and slows your target. Usable after a critical strike', holyfire: 'Deals heavy Holy damage. Usable on enemies under 20% health',
    // The Warlock's
    deathcoil: 'Damages and slows your target. Generates Mana', shadowbolt: 'Deals Shadow damage instantly', rainoffire: 'Rains fire on your target and enemies near it', corruption: 'Corrupts your target, dealing damage over time',
    shadowvuln: 'Shadow Bolt increases all damage your target takes', demon: 'Summons a demon to fight for you: Imp, Voidwalker (level 10), Succubus (20) or Felhunter (30). Chosen at the Slaughtered Lamb', howl: 'Slows the attacks of all nearby enemies',
    shadowburn: 'Deals Shadow damage. Usable after a critical strike', drainsoul: 'Drains the soul of your target. Usable on enemies under 20% health',
    // The Paladin's
    hammerjustice: 'Throws a hammer that stuns an enemy. Generates Mana', judgement: 'Deals Holy damage instantly, increased against stunned enemies', sealcommand: 'Strikes up to four enemies', consecration: 'Burns enemies on the ground around you and heals you',
    crusader: 'Judgement increases the damage your target takes', reckoning: 'Deals heavy damage. Usable after a dodge or parry', holywrath: 'Damages and slows all nearby enemies', hammerwrath: 'Deals heavy damage. Usable on enemies under 20% health',
    // The Death Knight's
    gravegrip: 'Pulls an enemy to you and stuns it. Generates Runic Power', rimestrike: 'Deals Frost damage instantly', marrowcleave: 'Strikes up to four enemies', blightstrike: 'Infects your target, dealing damage over time',
    gravechill: 'Damages and slows all nearby enemies', grimanswer: 'Deals heavy damage. Usable after a dodge or parry', reap: 'Deals heavy damage. Usable on enemies under 20% health',
    creepingrot: 'Frost Strike increases the damage your target takes', thrall: 'Summons a ghoul to fight for you',
    // The Shaman's
    frostshock: 'Damages and slows your target. Generates Mana', lightningbolt: 'Deals Nature damage instantly', chainlightning: 'Strikes your target and enemies near it', flameshock: 'Burns your target',
    stormstrike: 'Lightning Bolt increases all damage your target takes', searing: 'Summons a totem that attacks your target', earthbind: 'Summons a totem that slows the attacks of nearby enemies',
    earthshock: 'Deals Nature damage. Usable after a critical strike', elemastery: 'Deals heavy damage and always crits. Usable on enemies under 20% health',
    // The Druid's
    pounce: 'Leaps to an enemy and stuns it. Generates Rage or Focus', claw: 'Strikes instantly for heavy damage', swipe: 'Strikes up to four enemies, or six in Bear Form', rake: 'Makes your target bleed',
    faeriefire: 'Claw increases the damage your target takes', shred: 'Deals heavy damage. Usable after a dodge or parry', roar: 'Damages and slows all nearby enemies', bite: 'Deals heavy damage. Usable on enemies under 20% health',
    cat: 'Allows you to fight in Cat Form, using Focus',
  };
  /** The styles, slot and demons bought at the trainer (Steve 2026-12-21). */
  const sk = () => profile.skills ?? [];
  /** A style's, slot's or demon's trainer row: its icon, name and line. */
  const skillLook = (id: string) => id === 'quiver' ? (CLS === 'archer' ? { icon: gameIcon('quiver'), name: 'Quiver', line: LEARN_LINE.quiver } : { icon: gameIcon('orb'), name: 'Off-hand orb', line: LEARN_LINE.orb })
    : id in PET_FAMILIES ? { icon: petIcon(id as PetFamily), name: PET_FAMILIES[id as PetFamily].name, line: PET_FAMILIES[id as PetFamily].trait }
    : { icon: gameIcon(styleIcon(id as Style)), name: styleName(CLS, id as Style), line: LEARN_LINE[CLS === 'rogue' ? 'duals' : CLS === 'druid' ? 'cat' : id] };
  const demonHeld = (p: Profile, f: PetFamily) => p.level >= demonLevel(f) && (demonLevel(f) <= 1 || !!p.skills?.includes(f));
  const learnedAt = (_level: number): { icon: string; name: string; kind: string; line?: string }[] => [
    // (No card for an ability, passive, fighting style, slot, demon or Riding to train (Steve, 2026-12-18, 2026-12-21): a new character's second quest sends them to the trainer.)
  ];
  /** The next thing a level will bring after `level`: its level and name. */
  /** A riding's name at the trainer: a Paladin's and a Warlock's is the mount it comes with. */
  const ridingName = (swift: boolean) => { const own = classMount(profile, swift); return own ? mountDef(own).name : `${swift ? 'Journeyman' : 'Apprentice'} Riding`; };
  const nextLearned = (level: number) => {
    const all = [...[...MY_IDS, ...PASSIVES[CLS]].map(id => ({ level: ABILITIES[id].level, name: NAMES[id] })),
      ...(isRanged(CLS) ? [{ level: QUIVER_LEVEL, name: CLS === 'archer' ? 'Quiver' : 'Off-hand orb' }] : (STYLES_OF[CLS] ?? []).filter(st => st !== 'shield').map(st => ({ level: styleLevel(CLS, st), name: styleName(CLS, st) }))), ...[false, true].map(swift => ({ level: ridingLevel(swift), name: ridingName(swift) })),
      ...(CLS === 'warlock' ? DEMON_IDS.map(f => ({ level: demonLevel(f), name: PET_FAMILIES[f].name })) : [])];
    return all.filter(a => a.level > level).sort((a, b) => a.level - b.level)[0];
  };
  /** Hold a button: its tooltip, as WoW's (Steve): the icon and name, what it costs, its range, cast and cooldown, and
   *  what it does (the learned card's line, then its numbers as they stand with your talents). */
  const RES = { rage: 'Rage', focus: 'Focus', mana: 'Mana', dread: 'Runic Power' } as const;
  const pc = (x: number) => `${Math.round(x * 100)}%`;
  const secs = (x: number) => `${+x.toFixed(1)}`;
  /** How many times over what a move leaves on an enemy builds up (Steve 2026-12-27: a badge on its tooltip), 1 if it doesn't: each class's Sunder Armor or Hunter's Mark, and the move that lays it once that's learnt. */
  const markOf = CLS && (PASSIVES[CLS] as readonly AbilityId[]).find(id => ['sunder', 'mark'].includes(TWIN[id] ?? id))!;
  const buildsMark = (id: AbilityId) => ['heroic', 'arcane'].includes(TWIN[id] ?? id);
  const stacksOf = (id: AbilityId) => id === markOf || buildsMark(id) && mods(state).knows(TWIN[markOf] ?? markOf) ? ABILITIES.sunder.stacks : 1;
  const stacksBadge = (id: string) => (n => n > 1 ? `<span class="stacks">Stacks to ${n}</span>` : '')(stacksOf(id as AbilityId));
  /** `at`: the trainer's (the rank it would teach, none of the "train it" lines, and what that rank adds to the one before). */
  const abilityTip = (id: AbilityId, at?: { rank: number }) => {
    const a = ABILITIES[id], base = TWIN[id] ?? id, m = mods(withRank(state, id, at?.rank)), res = RES[barOf(CLS, state.style)];
    const unit = isRanged(CLS) ? 'a shot' : 'a swing', cost = m.cost(id);
    const own = skillOf(id);
    const costLine = a.rage < 0 ? `Generates ${own ? -a.rage + RANK.extra.gain * (m.rankN(id) - 1) : base === 'charge' ? m.chargeGain : base === 'concussive' ? m.concGain : -a.rage} ${res}` : cost > 0 ? `${cost} ${res}` : 'No cost';
    const sprung = SPRUNG.includes(CLS);
    const range = own ? own.aim === 'self' ? own.radius || own.ground ? 'Around you' : 'On you' : own.range ? `${own.range} m range` : isRanged(CLS) ? `${RANGED.range} m range` : 'Melee range' : base === 'rend' && CLS === 'paladin' ? 'At your feet' : base === 'charge' ? `${CHARGE.range} m range` : base === 'thunderclap' || (base === 'trap' && sprung) ? 'Around you'
      : base === 'trap' ? 'At your feet' : isRanged(CLS) ? `${RANGED.range} m range` : 'Melee range';
    const cd = m.cooldown(id), held = m.charges(id);
    const A = ABILITIES;
    const detail: Partial<Record<AbilityId, string>> = {
      charge: id === 'hammerjustice' ? `Thrown at an enemy up to ${CHARGE.range} m away: a ${secs(m.chargeStun)} sec stun.` : `Rushes an enemy up to ${CHARGE.range} m away: a ${secs(m.chargeStun)} sec stun, and starts your attacks.`,
      heroic: `An extra ${pc(A.heroic.bonus)} of ${unit}'s damage.`,
      cleave: `Hits ${m.cleaveTargets} enemies, each for an extra ${pc(A.cleave.bonus * moreOf(id))} of ${unit}.`,
      rend: (d => `${d.ticks} hits over ${d.ticks * d.every} sec, each ${pc(d.damage)} of ${unit}.`)(ownBleed(CLS) ?? A.rend),
      overpower: `${pc(m.overpower)} of ${unit}, with ${pc(A.overpower.crit)} more chance to crit. Only after your target dodges or parries.`,
      thunderclap: `${pc(A.thunderclap.damage * moreOf(id))} of ${unit} to everything within ${A.thunderclap.radius} m, their attacks slowed for ${secs(m.clapSlow)} sec.`,
      execute: `${pc(A.execute.damage)} of ${unit}. Only on a target under ${pc(A.execute.below)} health.`,
      arcane: `An extra ${pc(A.arcane.bonus)} of a shot's damage.`,
      concussive: `${pc(m.concDamage)} of a shot, and your target slowed for ${secs(m.concDaze)} sec.`,
      multishot: `Also hits up to ${m.multiTargets - 1} enemies near your target, each for ${pc(A.multishot.share * moreOf(id))} of a shot.`,
      sting: `${A.sting.ticks} hits over ${A.sting.ticks * A.sting.every} sec, each ${pc(A.sting.damage)} of a shot.`,
      trap: sprung ? `Goes off at once: everything within ${A.trap.radius} m has its attacks slowed for ${A.trap.slow} sec.`
        : `Springs when an enemy comes within ${A.trap.trigger} m: everything within ${A.trap.radius} m has its attacks slowed for ${A.trap.slow} sec.`,
      rapidfire: `${pc(m.rapidfire)} of a shot. Only after a critical strike.`,
      killshot: `${pc(A.killshot.damage)} of a shot. Only on a target under ${pc(A.killshot.below)} health.`,
      pummel: `Interrupts a spell. Its caster can't cast again for ${A.pummel.lock} sec.`,
      scatter: `Interrupts a spell. Its caster can't cast again for ${A.scatter.lock} sec.`,
    };
    // Its rank (Steve 2026-12-18), and a word when the next is out and waiting at the trainer.
    const rank = at?.rank ?? rankOf(profile, id), ranked = rankLevels(id).length > 1, nextAt = rankLevels(id)[rank];
    const learned = at ? rankUp(id, rank) : !m.knows(id) ? state.level >= a.level ? `<p class="need">Train it at the ${hall().name}</p>` : `<p class="need">Learned at level ${a.level}</p>`
      : nextAt !== undefined && nextAt <= state.level ? `<p class="need">Rank ${rank + 1} waiting at the ${hall().name}</p>` : '';
    return `<div class="head"><div class="ic">${iconFor(id, m.weapon)}</div><div><h3>${NAMES[id]}</h3><small>${MY_POPS.includes(id) ? 'Ability · pops up when usable' : 'Ability'}${ranked && rank ? ` · Rank ${rank}` : ''}</small></div>${stacksBadge(id)}</div>`
      + `<div class="row"><span>${costLine}</span><span>${range}</span></div>`
      + `<div class="row"><span>${held > 1 ? `${held} charges` : CHANNELS[id] ? `Channelled, ${secs(CHANNELS[id]!.ticks * CHANNELS[id]!.every)} sec` : 'Instant'}</span><span>${cd ? `${+cd.toFixed(1)} sec cooldown` : ''}</span></div>`
      + `<p class="what">${LEARN_LINE[id] ?? ''}.</p>${(d => d || pairLine(id) ? `<p class="num">${[d, pairLine(id)].filter(Boolean).join(' ')}</p>` : '')(CHANNELS[id] ? channelDetail(id, own, unit) : own ? skillDetail(own, unit) : id === 'consecration' ? groundText(IDENTITY.ground, unit) : id === markOf || buildsMark(id) && stacksOf(id) > 1 ? [detail[base], `${id === markOf ? 'Each stack' : `Adds a stack of ${NAMES[markOf]}`}: ${pc(ABILITIES.sunder.bonus)} more damage taken. Lasts ${ABILITIES.sunder.time} sec.`].filter(Boolean).join(' ') : detail[base])}${dmgLine(id, at?.rank)}${learned}`;
  };
  /** What a move gains from another of its class's (SYNERGY, IDENTITY.taste), in numbers. */
  const pairLine = (id: AbilityId) => {
    const y = SYNERGY[CLS], base = TWIN[id] ?? id;
    return y?.move === base ? `${pc(y.more)} more damage to ${y.on === 'slow' ? 'slowed enemies' : y.on === 'stun' ? 'stunned enemies' : `enemies with ${NAMES[ownMove(CLS, isRanged(CLS) ? 'sting' : 'rend') as AbilityId]}`}.` : CLS === 'knight' && id === 'rend' ? `Each hit has a ${pc(IDENTITY.taste)} chance to ready Overpower.` : '';
  };
  const channelDetail = (id: AbilityId, own: Skill | undefined, unit: string) => {
    const c = CHANNELS[id]!, m = mods(state), base = TWIN[id] ?? id, one = own ? own.damage! : base === 'multishot' ? ABILITIES.multishot.share : base === 'rapidfire' ? m.rapidfire : ABILITIES.killshot.damage;
    return `${c.ticks} ${c.beam ? 'pulls' : 'missiles'}, each ${pc(one * c.each)} of ${unit}${own?.heal ? ` and ${pc(own.heal * c.each)} of your health back` : ''}.${c.slow ? ` Slows for ${secs(c.slow)} sec.` : ''}${base === 'rapidfire' ? ' Only after a critical strike.' : base === 'killshot' ? ` Only on a target under ${pc(ABILITIES.killshot.below)} health.` : ''} Walking stops it.`;
  };
  const groundText = (g: GroundDef, unit: string) => [g.damage ? `${pc(g.damage)} of ${unit} to everything within ${g.radius} m, ${g.ticks} times over ${secs(g.ticks * g.every)} sec` : '', g.heal ? `${pc(g.heal)} of your health back each time you're within ${g.radius} m${g.damage ? '' : `, ${g.ticks} times over ${secs(g.ticks * g.every)} sec`}` : '', g.slow ? 'slowing them' : ''].filter(Boolean).join(', ').replace(/^./, c => c.toUpperCase()) + '.';
  /** What a later skill does, in numbers, from its makings (skills.ts). */
  const skillDetail = (k: Skill, unit: string) => {
    const out: string[] = [], who = k.radius ? k.targets ? `up to ${k.targets} enemies within ${k.radius} m` : `everything within ${k.radius} m` : 'your target';
    if (k.damage) out.push(`${pc(k.damage)} of ${unit}${k.radius ? ` to ${who}` : ''}${k.perDot ? `, and ${pc(k.perDot)} more ${CLS === 'rogue' ? 'if Garrote is on it' : `for each of your ${CLS === 'druid' ? 'bleeds' : CLS === 'dreadknight' ? 'sicknesses' : 'burns and curses'} on it`}` : ''}${k.fresh ? `, ${secs(1 + k.fresh)} times that above ${pc(FRESH_OVER)} health or from Vanish` : ''}.`);
    if (k.dot) out.push(`${k.dot.ticks} hits over ${secs(k.dot.ticks * k.dot.every)} sec, each ${pc(k.dot.damage)} of ${unit}${k.dot.leech ? `, ${pc(k.dot.leech)} of it back as health` : ''}.`);
    if (k.ground) out.push(groundText(k.ground, unit));
    if (k.stun) out.push(`Stuns ${k.damage && k.radius ? 'them' : who} for ${secs(k.stun)} sec.`);
    if (k.slow) out.push(`Slows ${k.damage && k.radius ? 'them' : who} for ${secs(k.slow)} sec.`);
    if (k.heal) out.push(`${pc(k.heal)} of your health back.`);
    if (k.guard) out.push(`Takes up to ${pc(k.guard)} of your health in damage. Lasts until broken.`);
    if (k.quick) out.push(`Your next ${k.quick.n} auto attacks come ${pc(k.quick.haste)} faster. Lasts until used.`);
    if (k.poison) out.push(`Your next ${k.poison.n} auto attacks deal ${pc(k.poison.bonus)} more damage. Lasts until used.`);
    if (k.vanish) out.push(`Lasts ${secs(k.vanish)} sec. Ambush is ready at once.`);
    if (k.next) out.push(`Your next ${k.next.n} auto attacks deal ${pc(k.next.bonus)} more damage. Lasts until used.`);
    if (k.petNext) out.push(`Your pet's next ${k.petNext.n} bites deal ${pc(k.petNext.bonus)} more damage.`);
    if (k.renew) out.push('Refreshes your poisons on it.');
    return out.join(' ');
  };
  /** A rank's own figure, as WoW's tooltips (Steve 2026-12-18): "44 damage", "+44 damage" (on top of a swing or shot),
   *  "… to each", "… over 9 sec". */
  const dmgText = (d: NonNullable<ReturnType<typeof abilityFigure>>, id?: AbilityId) => `${id && ['heroic', 'cleave', 'arcane'].includes(TWIN[id] ?? id) ? '+' : ''}${d.amount} damage${d.each ? ' to each' : d.over ? ` over ${d.over} sec` : ''}`;
  const dmgLine = (id: AbilityId, rank?: number) => { const d = abilityFigure(state, id, rank); return d ? `<p class="dmg">${dmgText(d, id)}</p>` : ''; };
  /** What a rank adds over the one before, as the bag's gear comparison: "vs Rank 2", then the gain in green, in
   *  damage with your gear as it stands (and the share it is). */
  const rankUp = (id: AbilityId, rank: number) => {
    if (rank < 2) return '';
    const a = abilityFigure(state, id, rank - 1), b = abilityFigure(state, id, rank);
    const plus = a && b ? `+${b.amount - a.amount} damage` : `+${Math.round(rankGain(id, rank) * 100)}% damage`;
    return `<div class="vs"><div class="diff">${[plus, ...rankExtras(id, rank)].map(x => `<span class="plus">${x}</span>`).join('')}</div></div>`;
  };
  /** What a rank adds besides damage (RANK.extra), against the one before: a longer stun or slow, more rage. */
  const rankExtras = (id: AbilityId, rank: number) => {
    const a = mods(withRank(state, id, rank - 1)), b = mods(withRank(state, id, rank)), base = TWIN[id] ?? id, res = RES[barOf(CLS, state.style)], out: string[] = [];
    const add = (d: number, what: string) => { if (d > 1e-6) out.push(`+${secs(d)} ${what}`); };
    if (skillOf(id) && ABILITIES[id].rage < 0) add(RANK.extra.gain, res);
    if (base === 'charge') { add(b.chargeStun - a.chargeStun, 'sec stun'); add(b.chargeGain - a.chargeGain, res); }
    if (base === 'thunderclap') add(b.clapSlow - a.clapSlow, 'sec slow');
    if (base === 'concussive') { add(b.concDaze - a.concDaze, 'sec slow'); add(b.concGain - a.concGain, res); }
    return out;
  };
  const hearthTip = () => {
    const where = homeTown(state).name;
    return `<div class="head"><div class="ic">${HEARTH_ICON}</div><div><h3>Hearthstone</h3><small>Item</small></div></div>`
      + `<div class="row"><span>${HEARTH.cast} sec cast</span><span>No cooldown</span></div>`
      + (state.bounty ? `<p class="what">Returns you to ${homeOf(state) === 'town' ? esc(cityName(state.townSeed)) : `the bounty board in ${esc(where)}`}.</p>` : `<p class="what">Returns you to the inn at ${esc(where)}.</p>`) + `<p class="num">Being hit sets the cast back ${HEARTH.pushback} sec.</p>`;
  };
  const tipEl = $('tip');
  /** Show a tooltip above the button held (clear of the thumb), kept on screen. */
  const showTip = (html: string, el: HTMLElement) => {
    tipEl.innerHTML = html; tipEl.hidden = false;
    const r = el.getBoundingClientRect(), w = tipEl.offsetWidth;
    tipEl.style.left = `${Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2))}px`;
    tipEl.style.bottom = `${Math.min(screenH() - tipEl.offsetHeight - 8, screenH() - r.top + 14)}px`;
  };
  const hideTip = () => { tipEl.hidden = true; };
  /** The buttons bottom left (Hearthstone, bag, Auto-run): a tap does what it does; held, its tooltip shows instead, as
   *  the abilities' (Steve, 2026-12-18), and lifting then doesn't tap. */
  const holdTip = (btn: HTMLElement, html: () => string, tap: () => void) => {
    let hold = 0, tipped = false;
    btn.addEventListener('pointerdown', () => { tipped = false; clearTimeout(hold); hold = window.setTimeout(() => { if (state.phase !== 'fight' || paused) return; tipped = true; showTip(html(), btn); buzz(8); }, HOLD_MS); });
    for (const ev of ['pointerup', 'pointercancel', 'pointerleave'] as const) btn.addEventListener(ev, () => { clearTimeout(hold); if (tipped) hideTip(); });
    btn.addEventListener('contextmenu', e => e.preventDefault()); // (no long-press menu over it)
    btn.addEventListener('click', () => { if (tipped) { tipped = false; return; } tap(); });
  };
  /** What a ding brings, shown one card at a time; the first talent point brings a card explaining talents too, with the
   *  building where this class learns them (`building`). */
  type Learned = ReturnType<typeof learnedAt>[number] & { building?: { kind: string; scale: number; sy?: number }; seen?: () => void; body?: string };
  const learnQueue: Learned[] = [];
  let learnArt: BuildingPortrait | null = null;
  /** The card that explains talents (Steve, 2026-12-16): once per character, with their first talent point (level 10). */
  const talentsCard = (): Learned | null => {
    const b = townOf(state).pieces.find(q => q.kind.startsWith(hall().piece));
    const where = hall().name;
    return { icon: '', name: 'Talents', kind: 'Talent point', building: b, seen: () => { profile.talentCard = true; },
      line: `Every level from now on brings a talent point. Talents make your abilities stronger or change how they work.<br><br>When you go back to your city, spend them at the <b>${where}</b>: fly there from any flight master.` };
  };
  /** The card that explains class sets and transmog (Steve, 2026-12-23): once per character, with the first piece of
   *  one of their class's sets. Its bonuses are the piece's own set's. */
  const setCard = (it: Item): Learned => {
    const tier = setTier(it)!;
    return { icon: '', name: esc(SETS[tier][CLS].name), kind: 'Class set', building: townOf(state).pieces.find(q => q.kind.startsWith('t_blacksmith_')), seen: () => { profile.setCard = true; },
      line: `You've found your first set piece. Wear enough of one set and your skills change:<br>${BONUSES[tier][CLS].map(b => `<span class="setbonus on">(${b.at}) ${b.line}</span>`).join('')}<br>${ARMOUR_SLOTS.includes(it.kind as GearSlot) ? 'Its look is yours to keep, as is that of all set armour you find.' : 'Find a piece of set armour and its look is yours to keep.'} Visit the <b>Blacksmith</b> in ${esc(cityName(state.townSeed))} to transmog: show it over whatever armour you wear.` };
  };
  /** Walking out of a wild zone's settlement with no quest taken while its folk have some to give (Steve, 2026-12-19):
   *  a reminder, once per character. */
  const questNudge = (): Learned => ({ icon: '', name: 'No quest yet', kind: '', seen: () => { profile.questNudged = true; }, line: '',
    body: `<div class="wtip"><div class="tic"><span class="bang">!</span></div><div><p>Tap people with a <b class="gold">!</b> over their head in ${esc(zone(state.worldSeed).town!.name)} to take their quests. Quests give most of your experience and gear.</p></div></div>` });
  /** The class sets' card, if it's due: with the piece just found, or one held as the character comes into the world. */
  const setCardDue = (found?: Item) => {
    const it = [found, ...Object.values(profile.worn), ...profile.bag].find(x => setOf(x) === CLS);
    if (profile.setCard || !it || learnQueue.some(c => c.kind === 'Class set')) return;
    learnQueue.push(setCard(it));
    if (!learnOpen && !learnSoon) { learnSoon = true; setTimeout(() => { learnSoon = false; showLearned(); }, 1200); } // (once its name's floated up, or the loading screen's gone)
  };
  let learnOpen = false, learnSoon = false;
  const learnEl = $('learned');
  /** Pause and show the next thing learned; × or OK carries on (or shows the next). */
  function showLearned() {
    const n = learnQueue.shift();
    if (!n || state.phase !== 'fight') { learnQueue.length = 0; return; }
    if (paused && !learnOpen) { learnQueue.unshift(n); setTimeout(showLearned, 500); return; } // (a menu's open: wait)
    learnOpen = true; paused = true;
    const nx = nextLearned(state.level);
    learnEl.innerHTML = n.body ? `<div class="card welcome"><button class="x" aria-label="Close">×</button><h2>${n.name}</h2>${n.body}<button class="ok">OK</button></div>`
      : `<div class="card${n.building ? ' talents' : ''}"><button class="x" aria-label="Close">×</button><p class="kind">${n.kind}</p>${n.building ? '<canvas class="hall"></canvas>' : `<div class="ic">${n.icon}</div>`}<h2>${n.name}</h2><p>${n.line}</p>${nx && !n.building ? `<p class="next">Next move learned at level ${nx.level}: ${nx.name}</p>` : ''}<button class="ok">OK</button></div>`;
    learnEl.hidden = false;
    if (n.building) learnArt = new BuildingPortrait(learnEl.querySelector('canvas')!, n.building);
    if (n.seen) { n.seen(); saveProfile(profile); }
    const close = () => { learnEl.hidden = true; learnArt?.dispose(); learnArt = null; if (learnQueue.length) { learnOpen = false; paused = false; showLearned(); return; } learnOpen = false; paused = false; last = performance.now(); };
    learnEl.querySelector('.x')!.addEventListener('click', close); learnEl.querySelector('.ok')!.addEventListener('click', close);
  }
  /** The view chosen in Settings, put into effect. */
  const setView = () => {
    const behind = cameraMode() === 'behind';
    view.setCamera(cameraMode()); view.zoom = 1 / zoomLevel(); view.setSight(behind ? BEHIND.sight : TOP_SIGHT);
  };
  setView(); fpsEl.hidden = !fpsOn();
  /** The stick pushes relative to the camera: up the screen is the way it looks (north, top-down). The camera's way is
   *  taken when the push starts and kept till you let go, so as the camera swings round behind him a held push keeps
   *  him running straight, never chasing the camera round in circles. */
  let frameYaw: number | null = null;
  const toWorld = (i: Input): Input => {
    // The arrows (Settings → Movement: Arrows): ↑ the way he faces, ↓ backing off, ← → turning him; held through
    // auto-run, ← → steer it. (Dragging the big button still runs the stick's way.)
    const st = controls.steer();
    if (controls.arrowMode && (st.fwd || st.turn) && (!(i.move.x || i.move.z) || controls.autoMoving)) {
      if (st.fwd) controls.setAutoRun(false);
      const fwd = st.fwd || (controls.autoRun ? 1 : 0), face = state.player.facing - st.turn * ARROWS.turn * TICK, k = fwd > 0 ? 1 : -ARROWS.back;
      frameYaw = null;
      return { ...i, face, move: fwd ? { x: Math.sin(face) * k, z: Math.cos(face) * k } : { x: 0, z: 0 } };
    }
    // (The big button the only stick: auto-run goes the way he faces, a drag turning him (Steve 2026-12-20).)
    if (controls.autoMoving && controls.bigOnly) { frameYaw = null; return { ...i, move: { x: Math.sin(state.player.facing), z: Math.cos(state.player.facing) } }; }
    // (Auto-run goes the way the camera looks now, so a swipe above him steers it, as turning the camera does in WoW.)
    const pushing = (i.move.x !== 0 || i.move.z !== 0) && !controls.autoMoving;
    if (!pushing) frameYaw = null; else frameYaw ??= view.camYaw;
    const yaw = frameYaw ?? view.camYaw;
    const fx = Math.sin(yaw), fz = Math.cos(yaw), { x, z } = i.move;
    return { ...i, move: { x: -fz * x - fx * z, z: fx * x - fz * z } };
  };
  const taps = Object.fromEntries(MY_IDS.filter(id => !BIGS.includes(id)).map(id => [id, abilityBtn[id]]));
  const controls = new Controls($('stickzone'), $('stick'), $('knob'), { big: bStrike, style: bStyle, prev: bPrev, next: bNext, ...taps });
  /** The loadout for the style you're in, from what you know, on the buttons (and the number keys). */
  const loadSet = () => setFor(CLS, state.style);
  const knowsNow = () => { const m = mods(state); return (id: AbilityId) => m.knows(id); };
  const loadNow = () => loadoutOf(CLS, profile.loadouts, loadSet(), knowsNow());
  const fitLoadout = () => {
    const l = loadNow(), big = BIG, set = loadSet();
    // (Every slot taken: kept as they are from now on, so a skill bought later never pushes one off by itself.)
    if (state.trained && l.slots.length === SLOTS_HELD && profile.loadouts?.[set]?.slots?.length !== SLOTS_HELD) { profile.loadouts = { ...profile.loadouts, [set]: { big: l.big, slots: l.slots } }; saveProfile(profile); }
    MY_ARC = l.slots; BIG = l.big;
    controls.keyIds = [...l.slots, BIG, ...MY_POPS]; controls.big = BIG;
    if (big !== BIG) dressButtons(iconWeapon);
  };
  // A tablet: the joystick in the bottom-left corner, the bag, Hearthstone and Auto-run in an arc round it (PAD in
  // layout.ts); back to the phone's places if the screen turns out not to be one.
  const padEl = $('pad'), padKnob = $('padknob');
  const arrowBtn = { up: $('a-up'), down: $('a-down'), left: $('a-left'), right: $('a-right') };
  controls.attachArrows(arrowBtn);
  const padNow = () => (isTablet(innerWidth, innerHeight) ? PAD : PAD_PHONE); // (a phone's, if switched on in Settings)
  controls.attachPad(padEl, padKnob, () => padNow().travel);
  const fitPad = () => {
    const mode = moveMode(), on = mode === 'pad', bottom = (y: number) => `calc(env(safe-area-inset-bottom) + ${y}px)`, P = padNow();
    document.body.classList.toggle('tablet', on); document.body.classList.toggle('arrows', mode === 'arrows'); controls.arrowMode = mode === 'arrows';
    Object.assign(padEl.style, { width: `${P.size}px`, height: `${P.size}px`, left: `${P.x - P.size / 2}px`, bottom: bottom(P.y - P.size / 2) });
    Object.assign(padKnob.style, { width: `${P.knob}px`, height: `${P.knob}px`, marginLeft: `${-P.knob / 2}px`, marginTop: `${-P.knob / 2}px` });
    // The arrows: the keys' places, the Hearthstone and Auto-run in the T's top corners, the bag over the Hearthstone.
    const A = isTablet(innerWidth, innerHeight) ? ARROW_KEYS_TABLET : ARROW_KEYS, keys = arrowSpots(A);
    for (const k of ['up', 'down', 'left', 'right'] as const) Object.assign(arrowBtn[k].style, { width: `${A.key}px`, height: `${A.key}px`, left: `${keys[k].x - A.key / 2}px`, bottom: bottom(keys[k].y - A.key / 2) });
    const flip = flipOn(), row = flipSpots(innerWidth), size = FLIP_PAD.round;
    const arc: Record<string, { x: number; y: number }> = flip ? { hearth: row.hearth, bagbtn: row.bagbtn, pause: row.pause } : mode === 'arrows' ? { hearth: keys.hearth, autorun: keys.autorun, bagbtn: keys.bagbtn } : padArc(P), feed = $('lootfeed'), placed = on || mode === 'arrows' || flip;
    for (const id of ['hearth', 'bagbtn', 'pause']) Object.assign($(id).style, { width: flip ? `${size}px` : '', height: flip ? `${size}px` : '', left: '', bottom: '' });
    for (const [k, c] of Object.entries(arc)) {
      const el = $(k), w = flip ? size : k === 'autorun' ? 52 : 54;
      el.style.left = placed ? `${c.x - w / 2}px` : ''; el.style.bottom = placed ? bottom(c.y - w / 2) : '';
    }
    arcTop = flip ? 0 : placed ? Math.max(...Object.values(arc).map(c => c.y)) + 27 : 0;
    feed.style.bottom = flip ? bottom(row.bagbtn.y + size / 2 + 14) : placed ? bottom(arcTop + 18) : '';
    cornerBtns = Object.values(placed ? arc : CORNER); placeButtons();
  };
  addEventListener('resize', fitPad); fitPad();
  controls.onFirstTouch = unlockAudio;
  controls.onHold = (name, el) => { if (state.phase === 'fight' && !paused) showTip(abilityTip(name === 'big' ? BIG : name as AbilityId), el); };
  controls.onHoldEnd = hideTip;
  controls.fighting = () => state.phase === 'fight' && !paused && (state.player.auto || state.enemies.some(e => e.state === 'chase' || e.state === 'windup'));
  // (Held, a button goes again once the move before is done, HOLD_MS in, input.ts.)
  controls.canGo = id => controls.fighting() && !whyNot(id) && !state.player.press && (state.player.gcd <= 0 || OFF_GCD.includes(TWIN[id] ?? id));
  controls.enemyAt = (x, y) => view.enemyAt(x, y);
  /** The tap that opened a building's screen (the trainer, the market) also fires a click once it's lifted, on whatever
   *  the screen put under the finger: that click dropped, so nothing on it opens by itself (Steve 2026-12-20). */
  const dropTapClick = () => {
    const eat = (e: Event) => { e.stopPropagation(); e.preventDefault(); };
    document.addEventListener('click', eat, { capture: true, once: true });
    setTimeout(() => document.removeEventListener('click', eat, { capture: true }), 400);
  };
  controls.npcAt = (x, y) => { const hit = npcHit(x, y); if (hit) dropTapClick(); return hit; };
  const npcHit = (x: number, y: number): boolean => {
    if (paused || state.phase !== 'fight') return false;
    // The quest board: its card, if you're by it.
    const bd = boardSpot();
    if (bd) { const v = new THREE.Vector3(bd.x, heightAt(bd.x, bd.z) + 1.6, bd.z).project(view.camera), sx = (v.x + 1) / 2 * innerWidth, sy = (1 - v.y) / 2 * screenH();
      if (Math.hypot(sx - x, sy - y) < BOARD_AT.tap) { if (Math.hypot(bd.x - state.player.pos.x, bd.z - state.player.pos.z) > BOUNTY.reach) showErr('You are too far away!'); else openBoard(); return true; } }
    // The Meeting Stone: the dungeons.
    const st = stoneInUse();
    if (st && view.buildingAt(x, y, { ...st, r: 1.2 })) { if (Math.hypot(st.x - state.player.pos.x, st.z - state.player.pos.z) > RIFT.tap) showErr('You are too far away!'); else openStone(); return true; }
    // A body with quest items in it (sparkling): looted, with every such body near, if you're by one.
    if (view.corpseAt(x, y)) { if (canLoot(state)) pendingLoot = true; else showErr('You are too far away!'); return true; }
    // A treasure chest: opened, if you're by it.
    if (view.chestAt(x, y)) { if (chestNear(state)) pendingLoot = true; else showErr('You are too far away!'); return true; }
    // A quest's thing in the world (a crate, a herb, their tent): picked up or used, if you're by it.
    const node = view.nodeAt(x, y);
    if (node !== null) { if (nodeNear(state)?.id === node) pendingLoot = true; else showErr('You are too far away!'); return true; }
    // Someone out in the zone by a landmark: their quest, or the errand you brought them.
    const out = view.contactAt(x, y);
    if (out !== null && state.givers[out]) {
      const at = giverAt(state, out), p = state.player.pos;
      if (Math.hypot(at.x - p.x, at.z - p.z) > HEARTH.talk) showErr('You are too far away!');
      else if (state.givers[out].status !== 'turned') openQuest(out, true);
      return true;
    }
    const spot = view.giverAt(x, y), k = state.givers.findIndex((g, j) => giverHere(state, j) && !awayAt(g) && (g.at ?? j) === spot && g.status !== 'turned');
    if (spot === 'flight') {
      if (boardFirst()) return true;
      const at = zone(state.worldSeed).flight.at, p = state.player.pos;
      if (Math.hypot(at.x - p.x, at.z - p.z) > HEARTH.talk) showErr('You are too far away!');
      else if (state.rift?.on) showErr('No flights from here');
      else openFlight();
      return true;
    }
    if (spot === null || k < 0) {
      // The barracks (the Knight's) or the archery range (the Archer's), in the city: its talents.
      const t = trainer();
      if (spot === null && t && view.buildingAt(x, y, t)) { useTrainer(); return true; }
      // The blacksmith, in the city: the wardrobe (transmog).
      const sm = smithy();
      if (spot === null && sm && view.buildingAt(x, y, sm)) { useSmithy(); return true; }
      // The merchant (the city's market, a settlement's): sell what's in your bag.
      const mk = merchant();
      if (spot === null && mk && view.buildingAt(x, y, mk)) { useMarket(); return true; }
      const lib = library();
      if (spot === null && lib && view.buildingAt(x, y, lib)) { useLibrary(); return true; }
      return false; // (a giver with nothing more to give)
    }
    const at = giverAt(state, k), p = state.player.pos;
    if (Math.hypot(at.x - p.x, at.z - p.z) > HEARTH.talk) showErr('You are too far away!');
    else openQuest(k, true);
    return true;
  };
  /** The blacksmith glows from the first set look collected till it's been used with one (Steve 2026-12-23); kept with the character. */
  /** A new character who hasn't opened their first bounty board, there to be opened: till they do, the flight master's off, his wing hidden
   *  (Steve 2026-12-26: "the gold wings may draw new players"). */
  const boardFirst = () => boardCalls(state) && !getStats().quests && !profile.hints?.includes('board') && !state.givers.some(g => g.status === 'taken' || g.status === 'done');
  const usedBuilding = (id: 'wardrobe' | 'map' | 'move' | 'board' | 'cool' | 'short' | 'run') => { if (!profile.hints?.includes(id)) { profile.hints = [...profile.hints ?? [], id]; saveProfile(profile); } };
  // What a building does when it's used (tapped, or the big button pressed beside it).
  const useTrainer = () => {
    // (Sent here by Goldshire's Marshal: the quest handed in first, then the trainer's screen.)
    const tq = state.givers.findIndex(g => g.quest === 'trainer' && g.status === 'done');
    if (state.bounty) pendingVisit = 'trainer'; // (Last Stand: the errand here done on opening it)
    else if (tq >= 0) { openQuest(tq, true); return; }
    paused = true; sfx.talk(); inRun = true; trainerScreen();
  };
  const useSmithy = () => { if (profile.looks?.length) usedBuilding('wardrobe'); paused = true; sfx.talk(); wardrobeScreen(); };
  const useMarket = () => { if (state.bounty) pendingVisit = 'market'; paused = true; sfx.talk(); shopScreen(); };
  const useLibrary = () => { newLore = new Set(profile.loreSeen ? freshLore() : []); profile.loreSeen = readable(); libraryNew = false; saveProfile(profile); paused = true; sfx.talk(); loreScreen(); }; // (the first look in: all of it's new, so none of it's marked)
  /** The big button pressed out of a fight beside a building, the board or the flight master (Steve 2026-12-21): the
   *  nearest one used, as tapping it would be, instead of a Charge. */
  controls.onBigUse = () => {
    if (paused || state.phase !== 'fight') return false;
    const p = state.player;
    if (state.enemies.some(e => e.id === p.target && e.state !== 'dead')) return false; // (a target: the big button's own move)
    const near: [number, () => void][] = [], d = (q: { x: number; z: number }) => Math.hypot(q.x - p.pos.x, q.z - p.pos.z);
    const pieces = zone(state.worldSeed).town?.pieces ?? [], off = (b: typeof pieces[number]) => offWalls(pieces, b, p.pos);
    const bd = boardSpot(); if (bd && d(bd) <= BOUNTY.reach) near.push([d(bd), () => openBoard()]);
    const st = stoneInUse(); if (st && d(st) <= RIFT.tap) near.push([d(st), openStone]);
    const fl = zone(state.worldSeed).flight?.at; if (fl && !boardFirst() && !state.rift?.on && d(fl) <= HEARTH.talk) near.push([d(fl), openFlight]);
    for (const [b, use] of [[trainer(), useTrainer], [smithy(), useSmithy], [merchant(), useMarket], [library(), useLibrary]] as const)
      if (b && off(b) <= USE.reach) near.push([off(b), use]);
    if (!near.length) return false;
    near.sort((a, b) => a[0] - b[0]); controls.setAutoRun(false); dropTapClick(); near[0][1]();
    return true;
  };
  /** FlipPad mode: A by itself, out of a fight: what's lying here, what's beside you, someone out here with an errand; else the big button's move. */
  const padUse = () => {
    const p = state.player;
    if (state.enemies.some(e => e.id === p.target && e.state !== 'dead')) return false;
    if (!lootBtn.classList.contains('hidden')) { pendingLoot = true; return true; }
    if (controls.onBigUse()) return true;
    const k = state.givers.findIndex((g, i) => { if (g.status === 'turned' || !awayAt(g)) return false; const q = giverAt(state, i); return zoneKind(state.worldSeed) === g.where && Math.hypot(q.x - p.pos.x, q.z - p.pos.z) <= HEARTH.talk; });
    if (k < 0) return false;
    openQuest(k, true); return true;
  };
  const popUp = () => MY_POPS.find(id => !abilityBtn[id].classList.contains('hidden'));
  const padMove = (b: Pad): AbilityId | undefined => (b === 'a' ? BIG : b === 'r2' ? popUp() : MY_ARC[(['b', 'x', 'y', 'r1'] as Pad[]).indexOf(b)]);
  const padHeld = new Map<Pad, AbilityId>();
  const card = (id: string) => { const e = $(id); return e.hidden ? null : e; };
  // Start and Select each do two things: one let go at once, the other held `PAD_HOLD`.
  let holding: { b: Pad; t: number; quick: () => void } | null = null;
  const orHold = (b: Pad, quick: () => void, held: () => void) => { if (holding) clearTimeout(holding.t); holding = { b, quick, t: window.setTimeout(() => { holding = null; held(); }, PAD_HOLD) }; };
  const flipPadMenu = () => overlay.querySelector<HTMLElement>('.confirm') ?? card('learned') ?? card('questcard') ?? card('worldmap') ?? (overlay.classList.contains('on') ? overlay : null) ?? card('deathbox');
  // The map, the inventory and the character, side by side: L1 and R1 go between them (Steve 2026-12-29), and a strip above the pad says which.
  const TABS = ['map', 'bag', 'char'] as const;
  let tabWas = '';
  const tabOf = (m: HTMLElement | null): typeof TABS[number] | null => (!m || !live || state.phase !== 'fight' || state.player.flight ? null : m === worldmap ? 'map'
    : m !== overlay || charFrom !== 'pause' ? null : m.querySelector('#bagclose') ? 'bag' : m.querySelector('#chclose') ? 'char' : null);
  const flipPad = new FlipPad({
    menu: () => { const m = flipPadMenu(), t = tabOf(m) ?? ''; if (t !== tabWas) { tabWas = t; if (t) document.body.dataset.tab = t; else delete document.body.dataset.tab; } return m; },
    turn: by => {
      const m = flipPadMenu(), at = tabOf(m); if (!at) return;
      const to = TABS[(TABS.indexOf(at) + by + TABS.length) % TABS.length]; sfx.pick();
      if (at === 'map') { closeMap(); paused = true; keepRun(); void pushNow(); } else if (at === 'bag') seenBag(); else seenWorn();
      if (to === 'bag') bagScreen('pause'); else if (to === 'char') characterScreen('pause'); else { portrait?.dispose(); portrait = null; resumeGame(); openMap(); }
    },
    run: way => { controls.flipMove = way; },
    down: b => {
      unlockAudio();
      if (b === 'start' && state.phase !== 'fight') { pauseBtn.click(); return; }
      if (paused || state.phase !== 'fight') return;
      if (b === 'start') { orHold(b, () => pauseBtn.click(), () => { if (!state.player.flight) useHearth(); }); return; }
      if (b === 'select') { orHold(b, openMap, () => { if (!state.player.flight) openBag(); }); return; }
      if (b === 'l1') { controls.padCycle(1); return; }
      if (b === 'l2') { controls.setAutoRun(!controls.autoRun); return; }
      if (b === 'a' && padUse()) return;
      const id = padMove(b); if (id) { padHeld.set(b, id); controls.padPress(id); }
    },
    up: b => {
      if (holding?.b === b) { const { t, quick } = holding; clearTimeout(t); holding = null; if (flipOn() && !flipPadMenu()) quick(); return; }
      const id = padHeld.get(b); if (id) { padHeld.delete(b); controls.padLift(id); } },
    swapped: flipSwap,
    found: there => document.documentElement.classList.toggle('padded', there), // (no pause button while there's one: Start is it)
  });
  flipPad.set(flipOn());
  const fitPads = () => { fitFlip(); flipPad.set(flipOn()); dispatchEvent(new Event('resize')); };
  // (Plugged in, once a button's pressed, or pulled out: the mode comes and goes by itself.)
  let settingsAgain = () => {};
  const padFits = (change: () => void) => {
    const was = flipOn(); change(); if (flipOn() === was) return;
    fitPads(); if (!overlay.classList.contains('on')) return; // (a closed screen's words stay on the page)
    if (document.getElementById('sflip')) settingsAgain(); else if (document.getElementById('resume')) pauseMenu();
  };
  // Folded away while it's plugged in, which nothing tells us (Steve 2026-12-29): a tap where it was, on words it hides while it's there, brings
  // the whole screen back, and a press on it FlipPad mode.
  let unwatch = () => {};
  const fold = (away: boolean) => { unwatch(); padFits(() => { folded = away; }); if (away) unwatch = nextPress(() => fold(false)); };
  document.documentElement.append($('unfold')); // (out of the page, which ends above it)
  $('unfold').addEventListener('click', () => fold(true));
  const padChanged = () => {
    const was = flipOn(), had = padIn, there = padsIn().length > 0;
    if (!there) unwatch();
    padFits(() => { padIn = there; if (!there) folded = false; });
    if (had && !there && was && live && !paused && state.phase === 'fight' && fighting()) pauseBtn.click(); // (come loose in a fight: Steve 2026-12-29)
  };
  addEventListener('gamepadconnected', padChanged); addEventListener('gamepaddisconnected', padChanged);
  controls.lookAbove = () => (view.cameraMode === 'behind' ? Infinity : -1); // (from behind, a drag anywhere off the button, or a tablet's joystick, turns the camera; the high view doesn't turn)
  controls.bigOnly = moveMode() === 'drag'; document.body.classList.toggle('bigonly', controls.bigOnly); // (Last Stand: the big button is the only stick)
  controls.lookAboveAuto = () => Infinity; // (auto-running: a drag anywhere steers, Steve 2026-12-19)
  controls.onLook = d => view.look(d);
  controls.onPitch = d => view.tilt(d);
  const resize = () => view.resize(innerWidth, screenH());
  addEventListener('resize', resize); resize();

  let seed = (Date.now() % 100000) + 1;
  let state = newGame(seed), prev = state; townNow = () => state.townSeed;
  /** The XP bar's light, up as XP comes in and gone again (Steve 2026-12-27). */
  let xpLit: Animation | null = null;
  let acc = 0, hitstop = 0, slowmo = 0, paused = true;
  /** The last boss slain, and a boss's name with its article. */
  let lastBoss: EnemyType = 'hogger';
  const bossName = (b: EnemyType) => (ENEMY_NAMES[b].startsWith('The ') || b in GUARDIANS ? ENEMY_NAMES[b] : `The ${ENEMY_NAMES[b]}`);
  view.reset(state);
  /** For the ambience: how far the nearest camp fire and church are. */
  let soundSpots: { seed: number; fires: { x: number; z: number }[]; churches: { x: number; z: number }[] } | null = null;
  const nearSounds = () => {
    if (soundSpots?.seed !== state.worldSeed) {
      const z = zone(state.worldSeed);
      soundSpots = { seed: state.worldSeed, fires: z.camps.filter(campFire).map(c => ({ x: c.x, z: c.z })),
        churches: [...z.townCells.values()].flat().filter(q => /^t_church_(?!org|h)/.test(q.kind)).map(q => ({ x: q.x, z: q.z })) };
    }
    const p = state.player.pos, d = (q: { x: number; z: number }) => Math.hypot(q.x - p.x, q.z - p.z);
    let fire = Infinity, church = Infinity;
    for (const f of soundSpots.fires) fire = Math.min(fire, d(f));
    for (const c of soundSpots.churches) church = Math.min(church, d(c));
    return { fire, church };
  };
  if (location.hash.includes('autotest')) { window.__game = () => state; (window as unknown as { __view: unknown; __THREE: unknown }).__view = view; (window as unknown as { __THREE: unknown }).__THREE = THREE; (window as unknown as { __skills: unknown }).__skills = SKILLS; window.__set = fn => { fn(state); prev = state; }; window.__tp = (x, z) => { state.player.pos = { x, z }; prev = state; view.reset(state); }; window.__zone = () => zone(state.worldSeed); (window as unknown as { __gfx: unknown }).__gfx = { U, applyLook, LOOKS, STANDOUT, applyStandout, LIGHT, setNight }; (window as unknown as { __fly: unknown }).__fly = (k: ZoneKind | City) => { if ((CITIES[SIDE] as readonly string[]).includes(k)) { pendingCity = k as City; k = 'town'; } k = k as ZoneKind; if (isRift(k)) { /* (a dungeon: by way of the city) */ state.worldSeed = zoneSeed(state.townSeed, 'town'); const sp = riftSpot(zone(zoneSeed(state.townSeed, k))); state.rift = { id: k, zone: k, at: sp.at, face: sp.face }; state.player.pos = { ...stoneAt(state)! }; prev = state; pendingRift = 'in'; return; } state.player.pos = { ...zone(state.worldSeed).flight.at }; if (k !== 'town' && !knowsPath(state, k)) (state.recent.paths ??= []).push(k as never); if (!zoneOpen(state, k)) { state.level = Math.max(state.level, ZONE_LEVEL[k as keyof typeof ZONE_LEVEL]); (state.recent.been ??= []).push(k as never); } /* (a zone not open yet: up to its level, and counted as been in) */ prev = state; pendingFly = k; skipFlight = !location.hash.includes('fly'); }; /* (#autotest: straight there, as before the gryphon flew in real time; #autotest-fly to ride it) */ (window as unknown as { __h: unknown }).__h = heightAt; (window as unknown as { __props: unknown }).__props = (cx: number, cz: number) => cellProps(state.worldSeed, cx, cz);
    // A move of your class's used at once, learnt or not, with its bar full and its cooldowns clear (and the list of them), to see how each looks.
    (window as unknown as { __cast: unknown }).__cast = (id: AbilityId) => {
      if (state.trained && !state.trained.includes(id)) state.trained.push(id);
      const p = state.player; p.rage = 100; p.gcd = p.chargeCd = p.clapCd = p.trapCd = 0; p.cds = {}; p.overpowerT = p.rapidT = 5; p.action = { kind: 'none' }; prev = state;
      (controls as unknown as { ability: AbilityId }).ability = id;
    };
    (window as unknown as { __moves: unknown }).__moves = MY_IDS;
    // A green dropping 6 m ahead of the warrior, to see its flight.
    window.__doll = (k: string) => { dollKey = k as ModelKey; characterScreen(); };
    (window as unknown as { __char: unknown }).__char = () => characterScreen(); // (the home screen has no Character button now)
    (window as unknown as { __trainer: unknown }).__trainer = () => trainerScreen();
    (window as unknown as { __bags: unknown }).__bags = () => bagScreen(); (window as unknown as { __ach: unknown }).__ach = (i: number | string = 0) => achieved(typeof i === 'string' ? ACHIEVEMENTS.find(a => a.id === i)! : ACHIEVEMENTS[i]); // (an achievement banner, for checking it)
    (window as unknown as { __professions: unknown }).__professions = () => openProfessions('pause'); (window as unknown as { __mats: unknown }).__mats = (m: Mats) => takeIn(stores, m); (window as unknown as { __nodes: unknown }).__nodes = () => gatherSpots(state.worldSeed);
    (window as unknown as { __profile: unknown }).__profile = () => profile; // (to fill the bag, buy bags, for checks)
    (window as unknown as { __chests: unknown }).__chests = () => chestSpots(state.worldSeed); // (the zone's chest spots, for checks)
    (window as unknown as { __stone: unknown }).__stone = () => { state.player.pos = { ...stoneAt(state)! }; state.player.pos.z += 2.5; openStone(); }; // (the Meeting Stone's card, stood by it)
    Object.assign(window, { __board: () => { const b = boardAt(state); if (b) state.player.pos = { x: b.x, z: b.z + 2.5 }; openBoard(); }, __flight: () => openFlight(), __smithy: () => useSmithy(), __library: () => useLibrary() }); // (the quest board's card, the flight master's and the wardrobe)
    (window as unknown as { __shop: unknown }).__shop = () => shopScreen(); // (the merchant's screen, without walking to the market)
    (window as unknown as { __trainer: unknown }).__trainer = () => { inRun = true; trainerScreen(); }; // (the class trainer's, likewise)
    window.__drop = () => { const p = state.player.pos, to = { x: p.x + 2, z: p.z - 3 }; state.loot.push({ id: 990, pos: to, item: { id: 990, kind: 'feet', name: 'Recruit\'s Sabatons of the Wolf', level: 3, armour: 4, suffixes: ['of the Wolf'], stats: { agi: 1, spi: 1 } } }); prev = state; view.launch(990, p.x - 2, p.z - 7, to.x, to.z); }; }

  if (location.hash.includes('autotest')) (window as unknown as { __ding: unknown }).__ding = (kind: 'achieve' | 'standing') => { if (kind === 'achieve') achieved(achievementsOf(CLS, mySide())[0]); else newStanding(Object.keys(REPS)[0] as RepId, 2); }; // (the lesser dings, to look at)
  /** A line in the loot feed above the bag (#lootfeed): the last few kept, each fading by itself. */
  const feed = (html: string) => {
    const box = $('lootfeed'), el = document.createElement('div');
    el.innerHTML = html; box.appendChild(el);
    el.addEventListener('animationend', () => el.remove());
    while (box.children.length > 4) box.firstElementChild!.remove();
  };
  let levelUntil = 0; // (till when a new level has the banner)
  const turns = new BannerTurns(() => paused);
  /** A line in the banner, in its turn (bannerTurns.ts). `ding`: a level's or a new standing's, its light and sound with it (ding.ts); a level's `text` is its number. */
  const showBanner = (text: string, sub = '', ach?: Achievement, ding?: 'level' | 'standing') => {
    turns.say(ach ? 'achieve' : ding ?? 'plain', () => { drawBanner(text, sub, ach, ding); if (ach) view.ding('achieve'); else if (ding === 'standing') view.ding('standing'); }, ach || ding ? undefined : sub ? 2600 : 1800);
  };
  const drawBanner = (text: string, sub: string, ach?: Achievement, ding?: 'level' | 'standing') => {
    banner.innerHTML = ach
      ? `<i class="emb">${gameIcon('trophy')}</i><small class="kind">Achievement earned</small><span class="t">${ach.name}</span><span class="what">${ach.line}</span>${titleFor(ach.id, profile.cls) ? `<span class="wtitle">Title: ${titleFor(ach.id, profile.cls)!.text}</span>` : ''}`
      : ding === 'level' ? `<i class="rays"></i><span class="t lv">Level</span><span class="num"><span class="t">${text}</span><b>${text}</b></span>${sub ? `<small>${sub}</small>` : ''}`
      : `<span class="t">${text}</span>${sub ? `<small>${sub}</small>` : ''}`;
    banner.classList.toggle('levelup', !!sub && !ach && !ding); banner.classList.toggle('ach', !!ach);
    banner.classList.toggle('ding', ding === 'level'); banner.classList.toggle('standing', ding === 'standing');
    banner.classList.remove('show'); void banner.offsetWidth; banner.classList.add('show');
  };

  /** The bag full (a helper tip, Steve 2026-12-20): a reminder to sell at the market, not more than once a minute. */
  let bagTipAt = -Infinity;
  const bagFullTip = () => { const n = performance.now(); if (!tipsOn() || n - bagTipAt < 60000) return; bagTipAt = n; showBanner('Bag full', 'Sell at the market'); };
  /** A red line at the top, as WoW's errors ("You are too far away!"), fading after a moment. */
  const showErr = (text: string) => { errEl.textContent = text; errEl.classList.remove('show'); void errEl.offsetWidth; errEl.classList.add('show'); };
  /** A move still cooling: never said (Steve 2026-12-27), its button shows it. */
  const COOLING = 'cooling';
  /** Why a pressed ability didn't go, in WoW's words (red at the top, as `showErr`), or `COOLING`; nothing for a move that simply
   *  isn't up (Overpower without a dodge). */
  const whyNot = (id: AbilityId): string => {
    const p = state.player, m = mods(state), base = TWIN[id] ?? id, tgt = state.enemies.find(e => e.id === p.target && e.state !== 'dead');
    const sk = skillOf(id);
    if (sk?.pet || sk?.petNext) if (!state.pet || state.pet.state === 'down') return 'You have no pet.';
    if (sk?.aim === 'self' && !sk.damage && !sk.next && !(p.cds?.[id])) { if (sk.heal && p.hp >= p.maxHp) return 'You are at full health.'; if (sk.guard && (p.shield ?? 0) >= Math.round(p.maxHp * sk.guard)) return 'Your shield still holds.'; }
    if (!chargesLeft(p, m, id)) return COOLING;
    if (p.rage < m.cost(id)) return `Not enough ${RES[barOf(CLS, state.style)].toLowerCase()}`;
    if (base === 'charge' && CLS !== 'paladin' && tgt && Math.hypot(tgt.pos.x - p.pos.x, tgt.pos.z - p.pos.z) < CHARGE.min) return 'Target too close.';
    if (!inRangeFor(state, id)) return tgt ? 'Out of range.' : 'You have no target.';
    return '';
  };
  /** Said once to each new character, for `HINT.told` s, in the hint line: why a press did nothing, and what to do about it (Steve 2026-12-26). The big
   *  button is always one of the class's builders (`bigsOf`), so it always brings some of whatever the class spends. */
  let told: { words: string; left: number; run?: boolean } | null = null;
  /** Running one way by their own thumb, for how long: long enough, once a character, and they're told of auto-run (Steve 2026-12-27). */
  let straight: Straight | null = null;
  const teachRun = () => {
    if (!straight || straight.time < HINT.straight || state.level >= HINT.veteran || profile.hints?.includes('run') || (said && saidFor < HINT.told)) return; // (another hint is left up long enough to read first)
    usedBuilding('run'); told = { left: HINT.told, words: 'Double tap Primary button to auto run', run: true };
  };
  const teach = (id: AbilityId, why: string) => {
    const which = why.startsWith('Not enough') ? 'short' : id === BIG && why === COOLING ? 'cool' : null;
    if (!which || !tipsOn() || state.level >= HINT.veteran || profile.hints?.includes(which)) return false;
    const res = RES[barOf(CLS, state.style)];
    usedBuilding(which); told = { left: HINT.told, words: which === 'cool' ? `${NAMES[BIG]} has a cooldown` : `Not enough ${res}\nUse ${NAMES[BIG]} to generate` };
    return true;
  };
  /** Pressed too soon: the reason. */
  const notReady = (id: AbilityId) => {
    const why = whyNot(id);
    if (why && teach(id, why) || why === COOLING) return;
    const tip = why.startsWith('Not enough'); // (helper tips: off in Settings)
    if (why && !(tip && !tipsOn()) && !(id === BIG && (why === 'Out of range.' || why === 'You have no target.'))) showErr(why); // (the big button's a double tap for auto-run too: no red line for that)
  };
  /** Every new character's first hint is how to move (Steve 2026-12-26: "It should be the movement controls"), gone at their first step; the next waits till `HINT.moved` s
   *  after it, or they've left the settlement or reached the board. */
  const ghosting = () => tipsOn() && (!done.has('move') || !getStats().quests && !profile.hints?.includes('move')), ghostEl = $('ghost');
  /** The ghost stick (Steve 2026-12-20): a knob nudging off the big button, while the hint says to drag it. */
  const placeGhost = () => {
    const r = document.querySelector('.btn.strike')?.getBoundingClientRect();
    if (r) Object.assign(ghostEl.style, { left: `${r.left}px`, top: `${r.top}px`, width: `${r.width}px`, height: `${r.height}px` });
  };
  /** How long since they first moved (s). */
  let movedFor = 0;
  /** The hint line over the frames: the next thing a new
   *  player hasn't done yet, there till they do it (`guide`, src/ui/hints.ts). */
  const hintEl = $('hint');
  const sayHint = (text: string, more = '') => {
    const f = $('face').getBoundingClientRect(); // (off the top as a ghost on a tablet: then where the last one was, or the stylesheet's place)
    hintEl.textContent = text; if (more) hintEl.append(Object.assign(document.createElement('small'), { textContent: more })); if (f.top > screenH() / 3) hintEl.style.bottom = `${screenH() - f.top + HINT.above}px`;
    hintEl.classList.remove('on'); void hintEl.offsetWidth; hintEl.classList.add('on');
  };
  /** A step done, shown or not: its hint never comes up again, on any character (till Reset hints). */
  const did = (id: HintId) => { if (!done.has(id)) { done.add(id); keepHints(done); } };
  /** (Led there first: a tap from further off only says you're too far away.) */
  const near = (at: { x: number; z: number } | null | undefined, reach: number) => !!at && Math.hypot(at.x - state.player.pos.x, at.z - state.player.pos.z) <= reach;
  const byBoard = () => near(boardSpot(), BOUNTY.reach);
  /** One short instruction each, a line of about 30 letters (Steve 2026-12-26: "Use brevity"). */
  const HINT_SAYS: Partial<Record<HintId, () => string>> = {
    move: () => (moveMode() === 'arrows' ? 'Use the arrows to move' : moveMode() === 'drag' ? 'Drag Primary button to move' : 'Use the joystick to move'), big: () => 'Press Primary button when lit',
    board: () => byBoard() ? 'Press Primary button to use the board' : 'Check the bounty board', map: () => 'Check your map for quests', arrow: () => 'Follow the gold arrow',
    back: () => 'Quest complete!\nUse your Hearthstone to return to town', handIn: () => 'Hand in at the bounty board', home: () => 'New skill! Use your Hearthstone',
    train: () => near(trainer(), HINT.sight) ? `Tap the ${hall().name} to train` : `Go to the ${hall().name}`, gear: () => 'Equip better gear from your bag', body: () => 'Follow the arrow to your body' };
  /** A smaller line under it. */
  const HINT_MORE: Partial<Record<HintId, () => string>> = { move: () => moveMode() === 'drag' && !lefty() ? 'Enable Left hand mode in Settings' : '' };
  /** The hint due and for how long (s), and the one on screen. */
  let due: HintId | null = null, dueFor = 0, saying: HintId | null = null, said = '', saidFor = 0;
  let skillAt = 0, skillWayNow: ReturnType<typeof wayToTrainer> = null;
  const skillWay = () => { const t = performance.now(); if (t - skillAt > 250) { skillAt = t; skillWayNow = saying === 'board' || saying === 'handIn' ? wayToBoard(state) : wayToTrainer(state); } return skillWayNow; };
  const guide = (dt: number) => {
    const here = hereKind(state), town = here === 'town', p = state.player, taken = state.givers.filter(g => g.status === 'taken');
    if (due === 'home' && town) did('home');
    if (due === 'train' && town && !firstSkill()) did('train');
    if (!town && taken.some(g => g.where === here && g.have > 0)) did('arrow');
    const quiet = !tipsOn() || paused || loadingUp() || learnOpen || !!p.flight || state.phase === 'dead' || (state.phase === 'ghost' && canRevive(state));
    // (A character who's never opened a board is sent to the board once they've moved, however many characters came before: Steve 2026-12-26.)
    const first = boardFirst();
    // (Then to the map for where they lead, till it's opened or they're under way.)
    const map = !town && !getStats().quests && taken.some(g => g.where === here) && !state.givers.some(g => g.have > 0 || g.status === 'done') && !profile.hints?.includes('map');
    // (One done: the Hearthstone back, then the board, till they've handed one in.)
    const fresh = !getStats().quests, square = zone(state.worldSeed).town, away = !square || !inTown(square, p.pos);
    if (movedFor > 0 && ghosting() && (movedFor >= HINT.moved || fresh && (away || byBoard()))) { did('move'); usedBuilding('move'); }
    const was = due;
    due = quiet ? null : hintDue({ town, ghost: state.phase === 'ghost', moving: movedFor > 0, fighting: fighting(), bigReady: !whyNot(BIG),
      offers: boardCalls(state), handIn: bountiesReady(state), arrow: qArrowOn() && !state.rift?.on && !!arrowWay && taken.some(g => g.where === here), skill: firstSkill(), gear: !!profile.upgrade, first, map, away, fresh, unmoved: ghosting() }, done);
    dueFor = due === was ? dueFor + dt : 0;
    const say = !(told && !quiet) && due && dueFor >= (due === 'big' ? HINT.fight : due === 'move' ? HINT.first : due === 'board' && first || due === 'map' || fresh && (due === 'back' || due === 'handIn') ? 0 : HINT.wait) ? due : null;
    if (told && !quiet && (told.left -= dt) <= 0) told = null;
    saidFor += dt; if (!quiet && !told && !fighting()) teachRun();
    const once = quiet ? null : told, words = once ? once.words : say ? HINT_SAYS[say]!() : '';
    // (Whatever a hint names lights up and pulses, as a rule: Steve 2026-12-26.)
    const stick = say === 'move' && moveMode() === 'drag';
    document.body.classList.toggle('hintbig', !!once || stick || say === 'big' || (say === 'board' || say === 'handIn') && byBoard());
    if (say === saying && words === said) return;
    saying = say; said = words; saidFor = 0;
    if (stick) placeGhost();
    if (words) sayHint(words, say ? HINT_MORE[say]?.() : ''); else hintEl.classList.remove('on');
    document.body.classList.toggle('hinthome', say === 'home' || say === 'back'); document.body.classList.toggle('hintmap', say === 'map');
    document.body.classList.toggle('firstmove', stick); document.body.classList.toggle('hintpad', say === 'move' && !stick); document.body.classList.toggle('hintbag', say === 'gear');
    document.body.classList.toggle('hintarrow', say === 'arrow' || say === 'body' || say === 'train' || (say === 'board' || say === 'handIn') && !byBoard());
  };

  // Quests: three givers in town, each with a quest on offer (!); taken ones are listed on the right (a grey ? over the
  // giver till done, then a gold ? to hand it in). Tap a giver to see theirs: Accept, or Complete Quest.
  /** What a quest asks, and how far along it is. */
  const askLine = (q: QuestDef, g?: Giver) => q.id === 'trainer' ? `Visit your trainer at the ${hall().name} in ${cityName(state.townSeed)}` : q.kind === 'collect' || q.kind === 'gather' ? `Collect ${q.need} ${q.items.toLowerCase()}` : q.kind === 'slay' ? slayLine(q)
    : q.kind === 'use' ? `${(q.ask ?? q.name).replace('{n}', String(q.need))}${q.tool ? ` with the ${q.tool.toLowerCase()}` : ''}`
    : q.kind === 'deliver' ? `Take the ${q.item.toLowerCase()} to ${deliverTo(g)}` : q.kind === 'explore' ? `Scout ${scoutOf(q)}` : q.named && q.item !== q.named ? `Bring ${q.item}` : `Defeat ${q.items.replace(/^The /, 'the ')}`;
  /** The landmark an Explore quest sends you to (once taken: its spot is by it), or "the place marked on your map". */
  const scoutOf = (q: QuestDef) => {
    const n = state.nodes?.seed === state.worldSeed ? state.nodes.list.find(o => o.quest === q.id) : undefined, z = n && zone(state.worldSeed);
    const m = z?.marks?.reduce((a, b) => Math.hypot(b.x - n!.pos.x, b.z - n!.pos.z) < Math.hypot(a.x - n!.pos.x, a.z - n!.pos.z) ? b : a);
    return m ? markName(m.kind).replace(/^The /, 'the ') : 'the place marked on your map';
  };
  /** Who a giver is (as they stand now: one of their settlement's three, or someone out at a landmark). */
  const personOf = (g: Giver, k: number): Person => { const m = awayAt(g); return g.risen ? { ...riserOf(g.quest), look: '' } : g.where === 'town' ? wardenOf(side()) : m ? contactOf(g.where, m, side()) : giverOf(g.where as WildKind, g.at ?? k, side()); };
  /** The zone a quest is about: its giver's (the city gate warden's letter: the zone it's for, the quests'). */
  const aboutZone = (g?: Giver): ZoneKind => !g ? state.questZone : g.quest === 'trainer' ? 'town' : g.where === 'town' ? state.questZone : g.where; // (the trainer's visit: the city)
  /** Where an errand goes: whoever's at its landmark (once taken), or "someone out in the zone" (on offer). */
  const deliverTo = (g?: Giver) => g?.where === 'town' ? `${settlementName(state.questZone, side()) ?? 'the settlement'} in ${BIOME_LABEL[state.questZone].replace(/^The /, 'the ')}` : g?.dest ? `${contactOf(g.where, g.dest, side()).name} at ${markName(g.dest).replace(/^The /, 'the ')}` : `someone out in ${BIOME_LABEL[g?.where ?? state.questZone].replace(/^The /, 'the ')}`;
  /** What a quest's giver says (offering it, waiting on it, or taking it back done). */
  const storyOf = (g: Giver) => {
    const q = questDef(state, g.quest), w = aboutZone(g) as WildKind;
    const said = questStory(q, { name: nameOf(profile), cls: CLASS_NAMES[profile.cls] ?? 'adventurer', zone: BIOME_LABEL[w], settlement: settlementName(w, side()) ?? 'the settlement',
      to: g.dest ? contactOf(g.where, g.dest, side()).name : 'our scout', mark: g.dest ? markName(g.dest).replace(/^The /, 'the ') : 'the landmark', city: cityName(state.townSeed) }, g.step ?? 1, !!g.risen), own = (t: string) => inWordsOf(t, side());
    return { tell: own(said.tell), wait: own(said.wait), done: own(said.done) };
  };
  // (The count is its own span, so the quest log can make it pop as it ticks up.)
  const goalLine = (q: QuestDef, have: number, g?: Giver) => q.id === 'trainer' ? `Visit ${hall().name}` : q.id === 'market' ? 'Visit market' : q.kind === 'deliver' ? `Deliver to ${g?.dest ? contactOf(g.where, g.dest, side()).name : 'them'}` : q.kind === 'boss' || q.named === q.item ? `${q.item} slain: <i class="n">${have}</i>/1` : `${q.items}: <i class="n">${Math.min(have, q.need)}</i>/${q.need}`;
  /** Inputs from the HUD, handed to the next tick: a giver spoken to, the Hearthstone used, a zone to fly to. */
  let riftHop: string | null = null; // (just stepped through a portal: what to call where it leads, till it's shown)
  let pendingRift: Input['rift'] = null, pendingTrade: Input['trade'] = null;
  let pendingTalk: number | null = null, pendingAbandon: number | null = null, pendingHearth = false, pendingFly: ZoneKind | null = null, pendingCity: City | null = null, pendingTame: PetFamily | null = null, pendingRelease = false, pendingRevive = false, pendingLoot = false, pendingBoard: ZoneKind | null = null, pendingBoardQuest: QuestId | null = null, pendingVisit: 'trainer' | 'market' | null = null;
  const whereLine = (k: ZoneKind) => k === 'town' ? cityName(state.townSeed) : BIOME_LABEL[k];
  /** Who gave you a quest you have on (in the log: the one you took it from, though an errand's out with someone else now). */
  const giverName = (g: Giver, k: number) => g.status === 'done' && g.dest ? giverOf(g.where as WildKind, g.at ?? k, side()).name : personOf(g, k).name;
  /** A zone's painted icon on the flight master's list (public/zones, scripts/blender/zone_icons.py; Steve 2026-12-16:
   *  to know them at a glance); the city's, the Alliance's lion. */
  const cityIcon = (c: City) => `<i class="zi"><img src="${asset(`zones/${c}.webp`)}" alt=""></i>`;
  const zoneIcon = (k: ZoneKind) => k === 'town' ? `<i class="zi city">${gameIcon('faction_alliance')}</i>` : `<i class="zi"><img src="${asset(`zones/${k}.webp`)}" alt=""></i>`; // (painted a zone to each look: a zone without its own has its look's)
  /** A zone's level, in its colour for you, and `more` after it. */
  const levelLine = (k: ZoneKind, more = '') => { const l = zoneLevelOf(state, k); return `<span class="zl"><i class="con ${con(l, state.level)}">${levelWords(k)}</i>${more && ` · ${more}`}</span>`; };
  /** The flight master's filters (Steve 2026-12-26), named after WoW's quest difficulties: the zones of a colour shown, only
   *  Normal till you tick more; kept on this device. */
  const HARDNESS: [Con, string][] = [['skull', 'Impossible'], ['red', 'Difficult'], ['white', 'Normal'], ['green', 'Easy'], ['grey', 'Trivial']];
  const flyShown = new Set<Con>((() => { try { const v = JSON.parse(localStorage.getItem('laststand-flight-filter') ?? ''); return Array.isArray(v) ? v : ['white']; } catch { return ['white']; } })());
  /** The flight master's list: every zone you can fly to, your race's capital on top, then the zones you have quests
   *  in, whatever the filters say, and the rest highest level first. */
  const openFlight = () => {
    // (Where the quests are, marked and first; the city too, with a visit there on. What's to be learnt at your trainer is under your capital: Steve 2026-12-27.)
    const need = new Set<ZoneKind>(state.bounty ? bountyZones(state) : [state.questZone, ...state.givers.filter(g => g.status === 'taken' || g.status === 'done').map(g => g.where)]); // (Last Stand: the zones of the bounties you hold, first)
    const qz = (k: ZoneKind) => !state.bounty && k === state.questZone;
    if (state.givers.some(g => isErrand(g.quest))) need.add('town');
    const cleared = (k: ZoneKind) => state.bounty && need.has(k) && k !== 'town' && allDone(state, k); // (its quests done: edged green, below those still to do (Steve 2026-12-20))
    const level = (k: ZoneKind) => zoneLevelOf(state, k), top = (k: ZoneKind) => ZONE_TOP[k as WildKind] ?? level(k), home = RACE_HOME[raceOf(profile)];
    const goal = '<span class="goal">Quest objective</span>'; // (under the name of wherever a quest you hold sends you, the city too: Steve 2026-12-27)
    const rank = (k: ZoneKind) => (qz(k) ? 3 : cleared(k) ? 1 : need.has(k) ? 2 : 0); // (the quests' zone on top, a row to itself)
    paused = true;
    const own = RACE_CITY[raceOf(profile)], cities = capitals(state).sort((a, b) => Number(b === own) - Number(a === own)), errandAt = need.has('town') && hereKind(state) !== 'town' ? cities[0] : null; let allCities = false;
    // (A new character's first visit to their trainer is only a quest; after it, what's to be learnt there is said in its place, and a visit to the market beside it.)
    const errand = (q: QuestId) => state.givers.some(g => g.quest === q), first = errand('trainer') && !profile.trained?.length;
    const learn = first || hereKind(state) === 'town' ? '' : learnLine(), cityLines = `${errandAt && (!learn || errand('market')) ? goal : ''}${learn && `<span class="learn">${learn}</span>`}`;
    const cityRow = (c: City) => `<button class="zone${c === errandAt ? ' need' : ''}" data-city="${c}">${cityIcon(c)}<span class="zt"><b>${CITY_LABEL[c]}</b>${c === cities[0] ? cityLines : ''}</span></button>`;
    // (What's left to do and find in a zone, as the Meeting Stone has it for a dungeon: how much is done at the end of its row, tapped open for the rest. The row itself still flies you there.)
    const found = foundNow(); let leftAt: ZoneKind | null = null;
    const leftOf = (k: ZoneKind) => { const all = zoneTallies(k as WildKind, side(), found), done = doneOf(all), on = k === leftAt;
      return `<button class="zleft${done === 100 ? ' full' : ''}" data-left="${k}" aria-expanded="${on}" aria-label="${done}% complete">${done}% <span class="caret">▾</span></button>${on ? `<div class="left">${leftLines(all)}</div>` : ''}`; };
    const rows = () =>
      // (Your race's own capital, and your side's others when they're asked for: Steve 2026-12-26.)
      cities.filter(c => c === own).map(cityRow).join('')
      + (cities.some(c => c !== own) ? `<button class="more" aria-expanded="${allCities}">All cities <span class="caret">▾</span></button>` : '')
      + (allCities ? cities.filter(c => c !== own).map(cityRow).join('') : '')
      // (One to a row, full width; those a taken quest needs, or the city with one to hand in, first and edged gold.)
      + [...flights(state)].filter(k => k !== 'town' && (rank(k) || flyShown.has(con(level(k), state.level))))
        .sort((a, b) => rank(b) - rank(a) || level(b) - level(a) || top(b) - top(a) || Number(b === home) - Number(a === home)).map(k => `<div class="zrow"><button class="zone${cleared(k) ? ' cleared' : need.has(k) ? ' need' : ''}${qz(k) ? ' quest' : ''}${zoneLock(state, k) ? ' low' : ''}" data-zone="${k}">${zoneIcon(k)}<span class="zt"><b>${BIOME_LABEL[k]}</b>${need.has(k) && !cleared(k) ? goal : ''}${levelLine(k, cleared(k) ? 'Quests complete' : '')}${zoneLock(state, k) ? `<span class="unlock">Quests from level ${zoneLock(state, k)!.level}</span>` : ''}</span></button>${leftOf(k)}</div>`).join('');
    questCard.innerHTML = `<div class="card flight"><button class="x" aria-label="Close">×</button><p class="kind">Flight master</p><h2>Where to?</h2>`
      + `<div class="sfilter"><button class="alt" aria-expanded="false">Filters <span class="caret">▾</span></button><div class="menu" hidden>${HARDNESS.map(([c, name]) => `<label><input type="checkbox" data-con="${c}" ${flyShown.has(c) ? 'checked' : ''}><span class="con ${c}">${name}</span></label>`).join('')}</div></div>`
      + `<div class="zones">${rows()}</div></div>`; // (no "New town": the city is one, hand-built, Steve 2026-12-16)
    questCard.hidden = false; cardAt = performance.now();
    questCard.querySelector('.x')!.addEventListener('click', closeQuest);
    questCard.querySelector('.decline')?.addEventListener('click', () => { sfx.pick(); closeQuest(); });
    const list = questCard.querySelector<HTMLElement>('.zones')!, filters = questCard.querySelector('.sfilter button')!, menu = questCard.querySelector<HTMLElement>('.sfilter .menu')!;
    const fold = (shut: boolean) => { menu.hidden = shut; filters.setAttribute('aria-expanded', `${!shut}`); };
    filters.addEventListener('click', () => { sfx.pick(); fold(!menu.hidden); });
    questCard.querySelector('.flight')!.addEventListener('click', e => { if (!menu.hidden && !(e.target as HTMLElement).closest('.sfilter')) { fold(true); e.stopPropagation(); } }, true); // (a tap outside only shuts it, never flies you off)
    for (const i of menu.querySelectorAll<HTMLInputElement>('[data-con]')) i.addEventListener('change', () => {
      flyShown[i.checked ? 'add' : 'delete'](i.dataset.con as Con); localStorage.setItem('laststand-flight-filter', JSON.stringify([...flyShown]));
      sfx.pick(); list.innerHTML = rows(); list.scrollTop = 0;
    });
    list.addEventListener('click', e => {
      if ((e.target as HTMLElement).closest('.more')) { allCities = !allCities; sfx.pick(); list.innerHTML = rows(); return; }
      const left = (e.target as HTMLElement).closest<HTMLElement>('.zleft');
      if (left) {
        const k = left.dataset.left as ZoneKind; leftAt = leftAt === k ? null : k; sfx.pick(); list.innerHTML = rows();
        list.querySelector(`[data-left="${k}"]`)?.parentElement?.scrollIntoView({ block: 'nearest' }); return;
      }
      const b = (e.target as HTMLElement).closest<HTMLElement>('.zone'); if (!b) return;
      if (b.dataset.city) { pendingFly = 'town'; pendingCity = b.dataset.city as City; } else pendingFly = b.dataset.zone as ZoneKind;
      sfx.fly(); closeQuest();
    });
    sfx.talk();
  };
  // The tap that opens a card ends on its pointerup, and the browser's click comes just after, onto whatever button the
  // card has put under the finger (a zone on the flight master's list, flying you off unasked): swallow clicks for a moment.
  let cardAt = 0;
  questCard.addEventListener('click', e => { if (performance.now() - cardAt < 450) { e.stopPropagation(); e.preventDefault(); } }, true);
  let questArt: BuildingPortrait | null = null;
  const closeQuest = () => { questCard.hidden = true; questArt?.dispose(); questArt = null; paused = false; last = performance.now(); };
  /** The next words to a Death Knight (risen.ts), once nothing's fighting them and no screen's up. */
  const nextOrder = () => { if (!state.givers[0]?.risen) return; if (paused || fighting() || state.phase !== 'fight') setTimeout(nextOrder, 700); else openQuest(0, false, true); };
  /** A quest's card: what it asks (and how far along, if taken) and its rewards, a choice of items shown from the start
   *  under "Reward options:", none picked (tap one to see it); handing it in, "Choose your reward:", tap the one you
   *  want first, WoW-style; by its giver, Accept or Complete Quest. */
  let pendingPick = 0;
  const openQuest = (k: number, byGiver: boolean, told = false) => { // (told: a Death Knight's next orders, brought up by themselves)
    const g = state.givers[k], q = questDef(state, g.quest), rewards = g.rewards ?? [];
    const act = byGiver && g.status === 'offer' ? 'Accept' : byGiver && g.status === 'done' ? 'Complete Quest' : '';
    const choose = act === 'Complete Quest' && rewards.length > 1;
    let picked = choose ? -1 : 0;
    paused = true;
    // Handing it in looks unlike taking it (Steve 2026-12-18), as WoW's reward panel does its detail panel: "Quest
    // Complete" on a gold band, no objectives, the giver's thanks, then the rewards big and glowing to be picked.
    const turnin = act === 'Complete Quest';
    const label = rewards.length > 1 ? (turnin ? 'Choose your reward:' : 'Reward options:') : 'You will receive:';
    const tiles = rewards.map((it, j) => { const c = compare(profile, it); return `<button class="rw" data-rw="${j}" aria-label="${esc(it.name)}">${itemIcon(it, turnin ? 58 : g.status === 'offer' ? 40 : 48)}${c === 'same' ? '' : `<i class="${c}">${c === 'up' ? '▲' : c === 'no' ? '✕' : '▼'}</i>`}</button>`; }).join('');
    // (WoW's: who's speaking, what they say (offering it, waiting on it, or taking it back), then its objectives.)
    const who = personOf(g, k), said = storyOf(g), words = byGiver && g.status === 'done' ? said.done : byGiver && g.status === 'taken' ? said.wait || said.tell : said.tell;
    const errandDone = q.kind === 'deliver' && g.status === 'done';
    const kind = turnin ? '<p class="kind band">✔ Quest Complete</p>' : `<p class="kind">${g.status === 'offer' ? 'New Quest' : g.status === 'done' && !errandDone ? 'Quest complete' : told ? 'New Quest' : 'Quest'}${(g.step ?? 1) > 1 ? ` · part ${g.step}` : ''}</p>`;
    questCard.innerHTML = `<div class="card quest ${turnin ? `turnin${choose ? '' : ' picked'}` : g.status === 'offer' ? 'offer' : 'log'}"><button class="x" aria-label="Close">×</button>${kind}<h2>${q.name}</h2>${q.named && !turnin ? `<div class="wanted"><b>Wanted</b><span>${esc(q.named)}</span></div>` : ''}`
      + `<p class="who">${esc(byGiver || g.status === 'offer' ? who.name : giverName(g, k))}</p><p class="story">${esc(words)}</p>${q.id === 'trainer' ? '<canvas class="hall"></canvas>' : ''}`
      + (turnin ? '' : `<h3>Quest Objectives</h3><p class="ask">${askLine(q, g)}</p><p class="where">${whereLine(aboutZone(g))}</p>${g.status !== 'offer' && !errandDone ? `<p class="prog${g.status === 'done' ? ' done' : ''}">${goalLine(q, g.have, g)}</p>` : ''}`)
      + `<h3>Rewards</h3>`
      + (rewards.length ? `<p class="rwlabel">${label}</p><div class="rewards">${tiles}</div><div class="rwinfo">${choose ? '<p class="hint">Tap the reward you want</p>' : ''}</div>` : '')
      + `<p class="reward">${rewards.length ? 'You will also receive' : 'You will receive'}: <b>${giverXp(state, g)} XP</b>${rewards.length || g.quest === 'letter' ? '' : ' and an item'}${g.where === state.questZone ? ` <span class="bonus">(${QUEST.bonus}× bonus zone)</span>` : ''}</p>${paysMats(g)}`
      + (act === 'Accept' ? `<div class="acts"><button class="ok">Accept</button><button class="decline">Decline</button></div>` : `<button class="ok"${choose ? ' disabled' : ''}>${act || 'OK'}</button>`)
      + (!byGiver && !g.risen && (g.status === 'taken' || g.status === 'done') ? '<button class="abandon">Abandon Quest</button>' : '') + '</div>';
    questCard.hidden = false; cardAt = performance.now();
    // (The visit to your trainer: their building drawn, so you know it when you see it.)
    questArt?.dispose(); questArt = null;
    const tb = q.id === 'trainer' ? townOf(state).pieces.find(p => p.kind.startsWith(hall().piece)) : undefined;
    if (tb) questArt = new BuildingPortrait(questCard.querySelector<HTMLCanvasElement>('canvas.hall')!, tb);
    const ok = questCard.querySelector<HTMLButtonElement>('.ok')!, info = questCard.querySelector('.rwinfo');
    // Tap a reward to see it (again to close it, unless it's the one you're choosing).
    let open = -1;
    const show = (j: number) => { open = j; questCard.querySelectorAll('.rw').forEach((b, i) => b.classList.toggle('sel', i === j)); if (info) info.innerHTML = j < 0 ? (choose ? '<p class="hint">Tap the reward you want</p>' : '') : itemCard(rewards[j]) + versus(rewards[j]); };
    for (const b of questCard.querySelectorAll<HTMLElement>('[data-rw]')) b.addEventListener('click', () => { const j = Number(b.dataset.rw); sfx.pick(); if (choose) { show(j); picked = j; ok.disabled = false; questCard.querySelector('.card')?.classList.add('picked'); } else show(open === j ? -1 : j); });
    questCard.querySelector('.x')!.addEventListener('click', closeQuest);
    ok.addEventListener('click', () => { if (act) { pendingTalk = k; pendingPick = Math.max(0, picked); } else sfx.pick(); closeQuest(); });
    // Abandon Quest (from the log, WoW's): asked once more, then given up; its giver offers it again.
    const ab = questCard.querySelector<HTMLButtonElement>('.abandon');
    ab?.addEventListener('click', () => {
      if (!ab.classList.contains('sure')) { ab.classList.add('sure'); ab.textContent = `Abandon "${q.name}"? Tap again`; sfx.pick(); return; }
      pendingAbandon = k; sfx.pick(); closeQuest();
    });
    sfx.talk();
  };
  /** The quest log, right side: each taken quest's name and how it's going (redrawn only when that changes). */
  // A count going up (a goblin slain, an ear picked up) pops (Steve): the old number swells bright, turns to the new one
  // at its biggest and shrinks back; the last one shows its full count popping before the line reads Complete.
  const QUEST_TICK_MS = 1000; // (how long a count's pop lasts)
  const QUEST_GAP = 14; // px kept between the quest list and the buttons under it
  let questsKey = '';
  const questHad = new Map<string, number>(), countUntil = new Map<string, number>();
  // In a dungeon: which, and its boss (in a raid, how many of its bosses are down), in the quests' place.
  const bossesDown = (r: Rift) => {
    const last = guardianIn(r.zone)!, rooms = zone(zoneSeed(state.townSeed, r.zone)).camps.filter(c => c.boss && c.enemies[0] !== last);
    const down = rooms.filter(c => r.slain?.[c.id]?.[0] !== undefined).length + +!!r.home;
    return rooms.length ? `Bosses: ${down}/${rooms.length + 1}` : `${bossName(last)}: ${down}/1`;
  };
  const drawRift = (r: Rift) => {
    const key = `rift:${r.id}:${bossesDown(r)}`;
    if (key === questsKey) return;
    if (!questsKey.startsWith('rift:')) qList.innerHTML = '<div class="riftbar"><b></b><span></span></div>';
    questsKey = key;
    qList.querySelector('b')!.textContent = BIOME_LABEL[r.zone];
    qList.querySelector('span')!.innerHTML = (r.id.endsWith('+') ? `<em>${stepTier(stepOf(r.id)!, profile.cls)}</em>&nbsp;· ` : '') + bossesDown(r);
    qList.firstElementChild!.classList.toggle('done', !!r.home);
  };
  const drawQuests = () => {
    if (state.rift?.on) { drawRift(state.rift); return; }
    const list = state.givers.map((g, k) => ({ g, k })).filter(x => x.g.status === 'taken' || x.g.status === 'done');
    const now = performance.now();
    const counting = (id: string) => (countUntil.get(id) ?? 0) > now;
    const key = list.map(x => `${x.k}:${x.g.quest}:${x.g.have}:${x.g.status}:${counting(`${x.k}:${x.g.quest}`)}`).join('|') + `|${state.crumb ?? ''}|${hereKind(state)}`;
    if (key === questsKey) return;
    questsKey = key;
    const ticks: [HTMLElement, number][] = [];
    // (The quests moved: a breadcrumb to the zone they're in, paid on getting there.)
    // Only each quest's objective, under its zone's name: no quest names, levels or count (Steve 2026-12-21). The label
    // is cut short with an ellipsis, the count never.
    const track = (q: QuestDef, have: number, g: Giver) => {
      const line = goalLine(q, have, g), cut = line.lastIndexOf(': <i class="n">');
      return cut < 0 ? `<span class="lb">${line}</span>` : `<span class="lb">${line.slice(0, cut)}:</span><span class="ct">${line.slice(cut + 2)}</span>`;
    };
    const lines = new Map<ZoneKind, [number, string][]>();
    const put = (k: ZoneKind, html: string) => { if (!lines.has(k)) lines.set(k, []); lines.get(k)!.push([questLevelIn(state, k), html]); };
    if (state.crumb) put(state.crumb, `<button class="q crumb"><span class="lb">Letter for ${settlementName(state.crumb, side()) ?? BIOME_LABEL[state.crumb]}</span></button>`);
    for (const { g, k } of list) {
      const q = questDef(state, g.quest), id = `${k}:${g.quest}`, had = questHad.get(id);
      const up = had !== undefined && g.have > had && q.kind !== 'boss';
      if (up && g.status === 'done') countUntil.set(id, now + QUEST_TICK_MS + 500);
      // (Done: the objective at its full count, in green; with every bounty done, where to hand them in.)
      const all = !!state.bounty && !isErrand(g.quest) && !g.risen && allDone(state, g.where) && !counting(id);
      if (all && lines.has(g.where)) continue; // (a zone's three done: one line for them all)
      put(g.where, `<button class="q${g.status === 'done' ? ' done' : ''}" data-giver="${k}"${up ? ` data-tick="${Math.min(had, q.need)}"` : ''}>${all ? '<span class="lb">Hand in at the board</span>' : track(q, g.have, g)}</button>`);
    }
    const zl = (k: ZoneKind) => ZONE_LEVEL[k as keyof typeof ZONE_LEVEL] ?? 0;
    const doneIn = (k: ZoneKind) => list.filter(x => x.g.where === k).every(x => x.g.status === 'done') ? 1 : 0; // (Steve 2026-12-20: completed ones at the bottom)
    const hereFirst = (k: ZoneKind) => k === hereKind(state) ? 0 : 1; // (with nine on, the list may scroll: where you are on top)
    qList.innerHTML = [...lines].sort(([a], [b]) => doneIn(a) - doneIn(b) || hereFirst(a) - hereFirst(b) || zl(a) - zl(b)).map(([z, l]) => `<div class="qzone${qFolds.has(z) ? ' folded' : ''}" data-zone="${z}"><button class="zhead" data-fold="${z}"><b>${whereLine(z)}</b></button><div class="zq">${l.sort((a, b) => a[0] - b[0]).map(x => x[1]).join('')}</div></div>`).join('');
    questHad.clear();
    for (const { g, k } of list) questHad.set(`${k}:${g.quest}`, g.have);
    qFade();
    for (const b of qList.querySelectorAll<HTMLElement>('[data-tick]')) {
      const n = b.querySelector<HTMLElement>('.n');
      if (!n) continue;
      ticks.push([n, Number(n.textContent)]);
      n.textContent = b.dataset.tick!; n.style.animationDuration = `${QUEST_TICK_MS}ms`; n.classList.add('tick'); // (the old number first, swelling…)
    }
    if (ticks.length) setTimeout(() => { for (const [n, v] of ticks) n.textContent = String(v); }, QUEST_TICK_MS * 0.2); // (…turning at its biggest)
  };
  // Tapping a zone's name hides its quests to see more of the world, and brings them back, as a new quest there does; kept on this device. Too
  // many to fit: the list scrolls, its cut edges fading out.
  const qList = $('qlist');
  const qFolds = new Set<ZoneKind>((() => { try { const v = JSON.parse(localStorage.getItem('laststand-quests-folded') ?? '[]'); return Array.isArray(v) ? v : []; } catch { return []; } })());
  const keepFolds = () => localStorage.setItem('laststand-quests-folded', JSON.stringify([...qFolds]));
  /** A quest taken in a zone folded away: opened again, so its objective is seen. */
  const unfold = (z: ZoneKind) => { if (qFolds.delete(z)) { keepFolds(); questsKey = ''; } };
  qList.addEventListener('click', e => {
    const h = (e.target as HTMLElement).closest<HTMLElement>('[data-fold]');
    if (!h) return;
    const z = h.dataset.fold as ZoneKind, on = !qFolds.has(z);
    if (on) qFolds.add(z); else qFolds.delete(z);
    keepFolds();
    h.parentElement!.classList.toggle('folded', on);
    qFade();
  });
  const qFade = () => {
    const more = qList.scrollHeight - qList.clientHeight > 2;
    qList.classList.toggle('up', more && qList.scrollTop > 2);
    qList.classList.toggle('down', more && qList.scrollTop < qList.scrollHeight - qList.clientHeight - 2);
  };
  qList.addEventListener('scroll', qFade, { passive: true });
  // As tall as there's room for: down to just above the highest button under it (more abilities learnt, it shrinks back).
  const qFit = () => {
    const box = qList.getBoundingClientRect();
    let floor = screenH();
    for (const b of document.querySelectorAll<HTMLElement>('#buttons .btn, #loot')) {
      if (!b.offsetParent) continue;
      const r = b.getBoundingClientRect();
      if (r.width && r.right > box.left && r.left < box.right && r.top > box.top) floor = Math.min(floor, r.top);
    }
    const h = `${Math.max(60, Math.floor(floor - box.top - QUEST_GAP))}px`;
    if (qList.style.maxHeight !== h) { qList.style.maxHeight = h; qFade(); }
  };
  addEventListener('resize', () => { qFit(); qFade(); });
  setInterval(qFit, 500); // (abilities come and go with levels, styles and forms)
  questsEl.addEventListener('click', e => { const b = (e.target as HTMLElement).closest<HTMLElement>('[data-giver]'); if (b && !paused && state.phase === 'fight') openQuest(Number(b.dataset.giver), false); });
  hearthBtn.innerHTML = HEARTH_ICON;
  // Auto-run: tap on, tap off (lit while on); pushing to move, the Hearthstone or a menu turns it off.
  // (its icon is his own boots, and Use's his own gloves: drawn from what he wears, by refreshFace below)
  const autoRunCv = document.createElement('canvas'), useCv = document.createElement('canvas'); useCv.className = 'gearcv'; autoRunCv.className = 'gearcv';
  autoRunBtn.append(autoRunCv);
  if (location.hash.includes('autotest')) (window as unknown as { __gearCv: unknown }).__gearCv = { feet: autoRunCv, hands: useCv }; // (for checks)
  let autoRunSeed = state.worldSeed;
  // Double-tap the big button: auto-run on or off (Steve 2026-12-19), unless you're fighting (then it's Charge, twice).
  controls.mayDouble = () => {
    const p = state.player, fighting = p.auto && state.enemies.some(e => e.id === p.target && e.state !== 'dead');
    return !fighting && state.phase === 'fight' && !paused;
  };
  controls.onDoubleBig = () => controls.setAutoRun(!controls.autoRun);
  controls.onAutoRun = on => { if (on) { usedBuilding('run'); if (told?.run) told = null; } autoRunBtn.classList.toggle('on', on); autoRunBtn.setAttribute('aria-pressed', String(on)); };
  autoRunBtn.addEventListener('pointerdown', e => e.preventDefault());
  holdTip(autoRunBtn, () => `<div class="head"><div class="ic bagic"><img src="${autoRunCv.toDataURL()}" alt=""></div><div><h3>Auto-run</h3><small>${controls.autoRun ? 'On' : 'Off'}</small></div></div>`
    + '<p class="what">Run on by yourself the way the camera faces. Swipe over your character to steer; tap again, or move yourself, to stop.</p>',
    () => { unlockAudio(); if (!paused && state.phase !== 'dead') controls.setAutoRun(!controls.autoRun); });
  /** The bag's picture on the bag button and Loot, kept to the biggest bag bought. */
  let bagShown = -1;
  const showBag = () => {
    const t = profile.bags ?? 0;
    if (t !== bagShown) { bagShown = t; bagBtn.querySelector('i')!.innerHTML = bagImg(t); if (lootBtn.dataset.use !== 'true') lootBtn.innerHTML = bagImg(t); }
    const free = bagSize(profile) - profile.bag.length, f = bagBtn.querySelector('b')!, n = `${profile.bag.length}/${bagSize(profile)}`; // (what's in it out of what it holds: Steve 2026-12-18)
    if (f.textContent !== n) f.textContent = n;
    bagBtn.classList.toggle('full', free <= 0); bagBtn.classList.toggle('low', free > 0 && free <= BAG.low);
  };
  bagBtn.innerHTML = '<i></i><b></b>';
  procs.append(lootBtn); // (in the pop-ups' arc: placeLoot)
  lootBtn.addEventListener('click', () => { if (!paused && state.phase === 'fight') pendingLoot = true; });
  deathBox.addEventListener('click', e => { if (!(e.target as HTMLElement).closest('button') || paused) return; if (state.phase === 'dead') pendingRelease = true; else if (canRevive(state)) pendingRevive = true; });
  const useHearth = () => { if (!paused && state.phase === 'fight') { pendingHearth = true; controls.setAutoRun(false); } };
  holdTip(hearthBtn, hearthTip, useHearth);

  const pauseBtn = $('pause'), statsBtn = $('statsbtn');
  // Stats: a bar-chart button in the top right of the home screen.
  // Settings: the gear top right of the home screen (and the pause menu), holding Stats and Credits.
  statsBtn.innerHTML = SETTINGS_ICON; statsBtn.setAttribute('aria-label', 'Settings');
  statsBtn.addEventListener('click', () => settingsScreen());
  let runTime = 0;
  const profile = loadProfile();
  /** An item's icon, as this character would see it on. */
  const itemIcon = (it: Item, size?: number) => iconOf(it, size, profile.cls);
  /** The hints this device's player is past (src/ui/hints.ts). */
  const mine = characters().map(r => (r.active ? profile : parseProfile(r.character))), done = loadHints(mine.some(p => p.level >= HINT.veteran), mine.flatMap(p => p.hints ?? []));
  fitLoadout(); // (the buttons, by what this character has chosen)
  /** Talent points to spend. */
  const freePoints = () => pointsAt(profile.level) - spent(profile.talents);
  /** Show a screen in the overlay; `page` screens scroll from the top (Character, Talents). */
  /** Mute or unmute, swapping just the button's icon. */
  const toggleMute = () => {
    setMuted(!isMuted());
    for (const id of ['mute', 'gmute']) { const b = document.getElementById(id); if (b) { b.innerHTML = SPEAKER(isMuted()); b.setAttribute('aria-label', isMuted() ? 'Unmute' : 'Mute'); } }
  };
  // (The one in a run, beside pause.)
  { const g = $('gmute'); g.innerHTML = SPEAKER(isMuted()); g.setAttribute('aria-label', isMuted() ? 'Unmute' : 'Mute'); g.addEventListener('click', toggleMute); }
  /** The pet a character has out, shown at their side on the character select (as the engine's petOut and familyOf):
   *  the Hunter's tamed beast once she can have it out, the Warlock's demon (his Imp till he's summoned another he's old enough for). */
  const petShown = (p: Profile): PetFamily | null => {
    const f = p.pet && PET_FAMILIES[p.pet] ? p.pet : null;
    if (p.cls === 'archer') return f && !PET_FAMILIES[f].demon && p.level >= ABILITIES.pet.level && !!p.trained?.includes('pet') ? f : null;
    if (p.cls === 'warlock') return p.level < ABILITIES.demon.level ? null : f && PET_FAMILIES[f].demon && demonHeld(p, f) ? f : 'imp';
    return null;
  };
  let stage: CharStage | null = null; // the character on their dais, while they're looked at from the home screen
  let faces: Faces | null = null; // the home screen's portraits, while it's up
  let portrait: Portrait | null = null; // the paper doll's 3D knight, while the Character screen is up
  /** `refresh`: the same screen updated (a talent picked, an item equipped): no entrance animation, and it stays
   *  scrolled where it was. */
  const show = (html: string, page = false, refresh = false) => {
    if (html) hideLoading();
    portrait?.dispose(); portrait = null; stage?.dispose(); stage = null; faces?.dispose(); faces = null;
    const scroll = overlay.scrollTop, listScroll = overlay.querySelector(':scope > .scroll')?.scrollTop ?? 0;
    overlay.innerHTML = html; overlay.classList.add('on'); overlay.classList.toggle('page', page);
    // (a title held at the top with the options scrolling under it: a screen whose options are in a .scroll)
    const list = overlay.querySelector<HTMLElement>(':scope > .scroll'); overlay.classList.toggle('sheet', !!list);
    overlay.scrollTop = refresh ? scroll : 0;
    if (list && refresh) list.scrollTop = listScroll;
    overlay.classList.remove('enter');
    if (!refresh) { void overlay.offsetWidth; overlay.classList.add('enter'); } // ease in
  };
  // The run in progress is kept in the browser (and with it on GitHub) so you carry on where you left off.
  let live = false; // a run is under way
  // Another copy of the game open on this phone (an old tab, or the app from before the move to /farstead/, /laststand/ and then /questfall/: they share
  // this browser's saves) that changed character: this one is stale, so it reloads rather than writing its old run or
  // level over the other character's (an Archer once came back level 17 with the Knight's run that way).
  const stale = () => { if (isStale()) { location.reload(); return true; } return false; };
  window.addEventListener('storage', e => { if (e.key === 'laststand-roster') stale(); });
  /** Saves the world; `shown` puts "Auto saving" with its spinner under the place name by the minimap (the quiet
   *  ten-second saves leave it off). */
  const keepRun = (shown = true) => { if (live && !stale()) { saveRun({ state, runTime, runLost, where: placeNow() }); keepPlace(...hereNow()); if (shown === true) savingNote(); } };
  /** Something threw while the world was being put back or played: stopped there, on `fatal`'s card. */
  let crashed = false;
  const crash = (err: unknown) => { if (crashed) return; crashed = true; paused = true; live = false; fatal(err); }; // (nothing saved over the world as it was)
  /** Where he is, for the character select: his city by name (learnt for the profile, for when there's no run to go back
   *  to), or the zone out in the wild. */
  const placeNow = () => {
    const k = zoneKind(state.worldSeed);
    if (k !== 'town') return BIOME_LABEL[k];
    const n = townOf(state).name;
    if (profile.city !== n) { profile.city = n; saveProfile(profile); }
    return n;
  };
  /** The world's in: drawn once under the loading screen (the slow first time, nothing of it seen or drawn till now), which then dissolves. */
  const reveal = () => { view.render(state, state, 1, 0, 0); hideLoading(); };
  /** Where he is, for the loading screen. */
  const hereNow = () => placeOf(zoneKind(state.worldSeed), state.townSeed);
  // If the phone takes the graphics away (WebGL context lost: low memory, or the app left in the background), the scene
  // goes black. Keep the run, and reload once the graphics come back, carrying on where you were.
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); keepRun(false); });
  canvas.addEventListener('webglcontextrestored', () => { keepRun(); location.reload(); });
  /** A run saved by an older version (an update changed the engine's State since): the zone it was in laid out as the
   *  game lays it out now, with the character's place, health, resource and quests carried onto it (`carryOver`), so
   *  coming back after an update is still straight back where you were. */
  const fitRun = (r: RunSave | null): RunSave | null => {
    if (!r || (!staleRun(r) && cityless(r.state.townSeed) === cityless(townSeedOf()))) return r; // (a race of the other side now: that side's world)
    try {
      const k = zoneKind(r.state.worldSeed), sd = typeof r.state.seed === 'number' ? r.state.seed : (Math.floor(Math.random() * 1e9) % 1000000) + 1;
      const laid = (k: ZoneKind, old: Partial<State>) => carryOver(newGame(sd, zoneSeed(townSeedOf(), k), { ...buildOf(profile), city: cityOf(townSeedOf()) }), old);
      let st = laid(k, r.state);
      if (isRift(k) && !st.rift?.on) st = laid('town', { ...r.state, phase: 'fight', player: { ...r.state.player, pos: { x: NaN, z: NaN } } }); // (in a dungeon with no rift to it any more: the city)
      return { ...r, v: RUN_VERSION, state: st, runTime: r.runTime || 0, runLost: r.runLost || 0 };
    } catch { return null; } // (nothing to carry: a new run from the town)
  };
  /** Auto attack on: the weapon's disc on the portrait, pulsing (as WoW's Attack button). */
  const showAttack = () => {
    const w = profile.worn.ranged?.weapon;
    $('atk').innerHTML = gameIcon(!isRanged(profile.cls) ? 'strike' : profile.cls === 'archer' ? `ranged_${w === 'bow' || w === 'crossbow' || w === 'gun' ? w : shotOf(profile)}` : 'ranged_wand');
  };
  /** Carry on a saved run: just as it was, paused, with the character's talents and gear as they are now (they may have
   *  changed on another device). */
  const resumeRun = (r: RunSave) => {
    statsBtn.classList.add('hidden');
    live = true; runLost = r.runLost; runTime = r.runTime;
    state = r.state; seed = state.seed; knownBefore = null; // (what he knows on coming back isn't new)
    if (profile.cls === 'archer') state.shot = shotOf(profile);
    showAttack();
    state.bounty = true; // (Last Stand: bounties, whatever the save)
    fixCounts(state); tidyBounties(state); // (an old save's Questfall quests gone: three bounties, one a zone)
    fitCamps(state); // (camps from an older layout started afresh)
    { const { rifts, tokens, arms } = profile.recent!; Object.assign(state.recent, { rifts: [...(rifts ?? [])], tokens: { ...tokens }, arms: [...(arms ?? [])] }); } // (the character's own, whatever the save)
    state.looks = [...(profile.looks ?? [])]; state.talents = { ...profile.talents }; state.rageAbility = profile.rageAbility ?? state.rageAbility;
    state.cls = profile.cls; state.trained = [...(profile.trained ?? [])]; state.ranks = { ...profile.ranks }; state.rides = mounted(profile); state.mount = profile.mount; state.pets = [...(profile.pets ?? [])]; state.mounts = [...(profile.mounts ?? [])]; state.player.shotT ??= 0;
    state.skills = [...(profile.skills ?? [])]; state.kit = kitOf(profile.worn, profile.cls, profile.level, state.skills); state.style = styleIn(state.kit, state.style, state.level, state.skills);
    if (PROFESSIONS.on) state.works = structuredClone(profile.works);
    state.gear = gearFxOf(state.kit, state.style); state.fx = allFx(state);
    const max = mods(state).maxHp; state.player.maxHp = max; state.player.hp = Math.min(max, state.player.hp);
    prev = state; if (warmed !== r) view.reset(state); warmed = null; laid = false; view.dress(shownWorn(profile), state.style);
    document.body.classList.remove('menu'); pauseBtn.classList.remove('hidden');
    // Straight back in (as WoW's logging back in), unless something's fighting him: then the pause menu, to choose when.
    // (Once what's round him is in, so little pops in as the picture dissolves; not `prepare`, which takes twice as long.)
    paused = true;
    void view.roundIn(state, 1200).then(() => {
      if (overlay.childElementCount) return; // (left for another app meanwhile: the pause menu's up)
      if (fighting()) pauseMenu(); else { paused = false; overlay.classList.remove('on', 'page'); reveal(); }
      last = performance.now(); setCardDue();
    }).catch(crash);
  };
  /** The world got ready behind the character screen (Steve 2026-12-25: a shorter wait at Enter world): the save laid out, its shaders
   *  built and a frame drawn, a piece at a time so the screen still answers. `warmed` is the save that's ready. */
  let warmed: RunSave | null = null, warming = 0, laid = false;
  const getReady = () => {
    const mine = ++warming, on = (fn: () => void, ms = 60) => setTimeout(() => { if (mine === warming && document.body.classList.contains('menu') && !starting) try { fn(); } catch (err) { console.warn(err); } }, ms);
    if (warmed || laid) return;
    on(() => {
      const r = fitRun(loadRun()), st = r?.state ?? setOut();
      zone(st.worldSeed);
      on(() => {
        fitCamps(st); state = st; prev = st; view.reset(st); view.dress(shownWorn(profile), st.style); warmed = r; laid = true;
        on(() => { void view.prepareBehind(st, () => mine === warming && !live && !starting); });
      });
    }, 700);
  };
  /** Whether anything's fighting him (not just standing about at its camp, or walking home). */
  const fighting = () => state.enemies.some(e => !['lying', 'spawn', 'idle', 'home', 'dead'].includes(e.state));
  /** Paused by going to the background (not by him): back in, it carries on by itself if he's safe. */
  let autoPaused = false;
  /** A newer version deployed while he's in a run: it's loaded at the home screen, never mid-run. */
  let updateReady = false;
  /** The character's town: its seed, made the first time, on their own side (sides.ts). */
  const newTownSeed = () => (Math.floor(Math.random() * 1e9) % 1000000) + 1;
  const townSeedOf = () => { if (!profile.townSeed) { profile.townSeed = homeSeed(newTownSeed(), raceOf(profile)); saveProfile(profile); } return seedFor(profile.townSeed, homeSide(profile.race)); };
  /** A character with no world yet, where they set out from. */
  const setOut = () => { const k = startsIn(profile); return newGame(seed, zoneSeed(townSeedOf(), k), { ...buildOf(profile), city: cityOf(townSeedOf()), ...(k === 'town' ? {} : { lands: true }) }); };
  /** Start Run: a loading card first (the place takes a moment to lay out), painted before the work begins. */
  let starting = false;
  const startRun = () => {
    if (starting) return;
    starting = true; unlockAudio(); atHome(false);
    // (Then the place is laid out and its scenery and folk load; its name comes once you're there.)
    show(''); showLoading(...placeOf(startsIn(profile), townSeedOf()));
    requestAnimationFrame(() => setTimeout(() => {
      seed = (Math.floor(Math.random() * 1e9) % 1000000) + 1;
      zone(zoneSeed(townSeedOf(), startsIn(profile))); // (lays it out)
      requestAnimationFrame(() => setTimeout(() => { void beginRun().finally(() => { starting = false; }); }, 0));
    }, 0));
  };
  const beginRun = async () => {
    live = true; warmed = null; laid = false;
    statsBtn.classList.add('hidden');
    runLost = 0;
    state = setOut(); prev = state; knownBefore = null; view.reset(state); view.dress(shownWorn(profile), state.style); showAttack(); runTime = 0;
    paused = true;
    await view.prepare(state); // (the town's scenery and folk, so nothing pops in)
    trackRunStart();
    overlay.classList.remove('on', 'page'); reveal(); document.body.classList.remove('menu'); pauseBtn.classList.remove('hidden'); paused = false;
    // The town you're setting out from.
    if (profile.asleep) { delete profile.asleep; saveProfile(profile); keepRun(false); openQuest(0, false, true); }
    else showBanner(placeNow(), hereKind(state) === 'town' ? 'Town' : settlementName(hereKind(state), side()) ?? '');
    setCardDue();
  };
  let runLost = 0; // greens left behind this run because the bag was full
  const xpBar = () => profile.level >= MAX_LEVEL ? '' : `<div class="bar lvlbar"><i style="width:${profile.xp / xpToNext(profile.level) * 100}%"></i></div>`;
  /** An item's name in its rarity's colour (green, or blue for the Chieftain's rares). */
  const green = (it: Item) => `<b class="${it.rarity ?? 'green'}">${it.name}</b>`;
  /** The style a character stands in (the one they last fought in, if their weapons still make it). */
  const restStyle = (p: typeof profile): Style => { const k = kitOf(p.worn, p.cls, p.level, p.skills ?? []); return styleIn(k, p.style, p.level, p.skills ?? []); };
  /** The character picked on the character select (kept for the session; the one in play till another's tapped). */
  const PICK_KEY = 'laststand-pick', ENTER_KEY = 'laststand-enter';
  const session = (k: string, v?: string | null) => { try { if (v === undefined) return sessionStorage.getItem(k); if (v === null) sessionStorage.removeItem(k); else sessionStorage.setItem(k, v); } catch { /* storage unavailable */ } return null; };
  // Home: a dashboard (Steve 2026-12-24): a row for each character (tap to pick; their portrait opens them on their dais,
  // the cog renames, changes race or deletes), the time played in all under them, and Enter world at the bottom. Mute top
  // left, Settings top right.
  type Row = ReturnType<typeof characters>[number];
  const profileOf = (r: Row, shared = sharedFinds()) => (r.active ? profile : parseProfile(r.character, shared));
  const reloadHome = () => { freezeStats(); location.reload(); };
  const title = (swap = false) => {
    atHome(true); // (so a reload from here, a new character or a newer version, stays on this screen)
    if (updateReady) { location.reload(); return; } // (a newer version: loaded now, between runs)
    paused = true; questCard.hidden = true;
    pauseBtn.classList.add('hidden');
    if (untouched()) { classScreen(); return; } // (nobody made yet: nothing to show but a nameless level 1 and rows of noughts)
    saveStats(); // (so the one in play shows their time so far)
    const rows = characters(), shared = sharedFinds(), heroes = rows.map(r => ({ profile: profileOf(r, shared), stats: r.active ? getStats() : parseStats(r.stats) }));
    let picked = rows.find(r => r.id === session(PICK_KEY)) ?? rows[0];
    const n = (v: number) => v.toLocaleString('en-GB');
    const fig = (name: string, value: string) => `<span><small>${name}</small><b>${value}</b></span>`, of = ([have, all]: number[]) => `${n(have)}<i>/${n(all)}</i>`;
    const row = (r: Row, k: number) => {
      const p = heroes[k].profile, l = heroLine(heroes[k]);
      return `<div class="dashrow" data-id="${r.id}" role="button" aria-label="${esc(nameOf(p))}" style="--cc:${CLASS_COLOUR[p.cls]}">
        <button class="dashface" aria-label="View ${esc(nameOf(p))}"><canvas></canvas><em>${p.level}</em></button>
        <div class="dashwho">${gameIcon(`cls_${p.cls}`, 'clsicon')}<b>${esc(nameOf(p))}</b></div>
        <button class="dashedit" aria-label="Edit ${esc(nameOf(p))}">${gameIcon('edit')}</button>
        <div class="dashfigs">${fig('Achievements', of(l.achievements))}${fig('Coins', money(purse(p.gold ?? 0)))}${fig('Played', hhmm(l.played))}</div></div>`;
    };
    show(`<div class="dash">
      <button id="mute" class="corner" aria-label="${isMuted() ? 'Unmute' : 'Mute'}">${SPEAKER(isMuted())}</button>
      <button id="hset" class="corner right" aria-label="Settings">${SETTINGS_ICON}</button>
      <h1 class="dashtitle">Questfall</h1>
      <div class="dashlist">${rows.map(row).join('')}<button class="dashnew alt" id="cnew">+ New character</button>
        <p class="dashtotal">Total time played: <b>${hhmm(getAccountStats().timePlayed)}</b></p></div>
      <button id="go" class="start">Enter world</button></div>`, false, swap);
    const els = [...overlay.querySelectorAll<HTMLElement>('.dashrow')];
    const pick = (r: Row) => { picked = r; session(PICK_KEY, r.id); els.forEach(el => el.classList.toggle('on', el.dataset.id === r.id)); };
    pick(picked);
    els.find(el => el.classList.contains('on'))?.scrollIntoView({ block: 'nearest' });
    faces = new Faces(Math.round(64 * Math.min(devicePixelRatio, 3)));
    els.forEach((el, k) => {
      const r = rows[k], p = heroes[k].profile;
      faces!.add(el.querySelector('canvas')!, shownWorn(p), restStyle(p), figureFor(p), p.cls, p.look);
      el.addEventListener('click', () => { if (r !== picked) { pick(r); sfx.select(); } });
      el.querySelector('.dashface')!.addEventListener('click', () => { sfx.select(); stageScreen(r); });
      el.querySelector('.dashedit')!.addEventListener('click', e => { e.stopPropagation(); editCharacter(r, rows.length, reloadHome); });
    });
    $('cnew').addEventListener('click', () => classScreen());
    $('hset').addEventListener('click', () => settingsScreen());
    document.body.classList.add('menu'); controls.setAutoRun(false); // (logged out: he doesn't run on)
    $('mute').addEventListener('click', toggleMute);
    enterButton(() => picked); getReady(); stageAhead(heroes.map(h => raceOf(h.profile)));
  };
  /** A character on their dais (tapped by their portrait on the home screen; swipe to spin them), in front of their
   *  race's homeland, their pet and companion with them. */
  const stageScreen = (r: Row) => {
    const p = profileOf(r), race = raceOf(p), sc = RACE_SCENE[race];
    session(PICK_KEY, r.id);
    show(`<div class="charsel" style="--cc:${CLASS_COLOUR[p.cls]};--sky:${sc.sky[0]};--hz:${sc.sky[1]}">
      <button id="back" class="corner right" aria-label="Close">${CLOSE_ICON}</button>
      <div class="selstage"><canvas id="selcv"></canvas>
        <div class="selwho">${withTitle(`<b class="cname" style="color:${CLASS_COLOUR[p.cls]}">${esc(nameOf(p))}</b>`, p.title, p.cls)}<span>Level ${p.level} ${RACE_NAMES[race]} ${CLASS_NAMES[p.cls]}</span></div></div>
      <button id="go" class="start">Enter world</button></div>`);
    stage = new CharStage($('selcv') as HTMLCanvasElement);
    const fam = petShown(p), pet = fam ? { model: PET_FAMILIES[fam].model as ModelKey, height: PET_FAMILIES[fam].height, idle: idleClip(PET_FAMILIES[fam].model) } : undefined;
    stage.show(figureFor(p), shownWorn(p), restStyle(p), CLASS_COLOUR[p.cls], race, p.cls, pet, p.petOut ?? undefined, p.look);
    $('back').addEventListener('click', () => title());
    enterButton(() => r);
  };
  /** Enter world as the one picked: straight in if they're in play, else swapped in first (the page reloads, then goes in).
   *  (Their drum and roar play once it has: `enterWorldSoon`. The page used to wait for them, 2.2 s of nothing else done.) */
  const enterButton = (who: () => Row) => {
    let going = false;
    $('go').addEventListener('click', () => {
      if (going) return;
      going = true; unlockAudio();
      const r = who();
      if (r.active) { sfx.enterWorld(); enterWorld(); return; }
      saveStats(); selectCharacter(r.id); session(ENTER_KEY, '1'); freezeStats();
      show(''); showLoading(...wakesIn(loadRun(), parseProfile(r.character)));
      requestAnimationFrame(() => setTimeout(() => location.reload(), 0)); // (once it's painted)
    });
  };
  /** Enter world: back into the run left with Change character, just where he was (as WoW's logging back in), or, with
   *  none, a new one from his town. */
  const enterWorld = () => {
    if (starting) return;
    const r = warmed ?? fitRun(loadRun());
    if (!r) { startRun(); return; }
    starting = true; unlockAudio(); atHome(false);
    show(''); showLoading(...wakesIn(r, profile));
    requestAnimationFrame(() => setTimeout(() => {
      zone(r.state.worldSeed); // (lays the zone out)
      try { resumeRun(r); } catch (err) { crash(err); } last = performance.now(); starting = false;
    }, 0));
  };
  /** On the character select (shown, or left for with Change character): kept for this session, so a reload (a new
   *  version, a character made or swapped) comes back to it rather than straight into the world. */
  const atHome = (on: boolean) => { try { if (on) sessionStorage.setItem('laststand-home', '1'); else sessionStorage.removeItem('laststand-home'); } catch { /* storage unavailable */ } };

  // Character (home screen and pause menu): a paper doll with the eight armour slots round the warrior, stats under it. The
  // inventory has a screen of its own (bagScreen, Steve 2026-12-18).
  let charFrom: 'home' | 'pause' = 'home';
  let dollKey: ModelKey = 'knight'; // (autotest can show another model here, to check proportions)
  /** Gear changed mid-run: the run picks it up straight away. */
  const applyGear = (live = charFrom === 'pause') => {
    if (!live) return;
    state.kit = kitOf(profile.worn, profile.cls, profile.level, profile.skills ?? []);
    state.style = styleIn(state.kit, state.style, state.level, profile.skills ?? []);
    state.gear = gearFxOf(state.kit, state.style);
    view.dress(shownWorn(profile), state.style);
    showAttack();
    state.fx = allFx(state);
    const max = mods(state).maxHp;
    state.player.hp = Math.min(max, Math.max(1, state.player.hp + max - state.player.maxHp)); state.player.maxHp = max;
    prev = state;
  };
  const LEFT: GearSlot[] = ['head', 'shoulders', 'chest', 'wrists'], RIGHT: GearSlot[] = ['waist', 'hands', 'legs', 'feet']; // (Steve 2026-12-24: "wrists at the bottom left and waist at the top right")
  /** The weapon slots under the doll (the main hand serves both sword and shield and dual wield); those of the style in
   *  use are lit. */
  const WEAPON_ROW: Record<ClassId, GearSlot[]> = Object.fromEntries(CLASSES.map(c => [c, CLASS_UI[c].weapons])) as Record<ClassId, GearSlot[]>;
  /** The Knight's styles, by the slot whose Equip button picks it (shield first: known from level 1). */
  const STYLE_OF: Partial<Record<GearSlot, Style>> = { shield: 'shield', two: 'two', off: 'dual' };
  const STYLE_USES: Record<ClassId, Record<Style, GearSlot[]>> = Object.fromEntries(CLASSES.map(c => [c, CLASS_UI[c].uses])) as Record<ClassId, Record<Style, GearSlot[]>>;
  /** "Orc Warrior", for a rival. */
  const rivalKind = (r: Rival) => `${RACE_NAMES[r.race]} ${RIVALS[typeOfRival(r)].label}`;
  /** Your rank, by your Honourable Kills. */
  const honours = () => RIVAL.on ? profile.recent?.honour ?? 0 : 0, honourRank = () => rankName(honours(), side());
  /** The character's reputations: the world's own while in it, else as last kept. */
  const recentNow = () => (charFrom === 'pause' ? state.recent : profile.recent), mySide = side;
  /** The name and the title worn (which stands in for a rank by Honourable Kills), tapped to pick one, once there's one to pick. */
  const nameBlock = () => {
    const worn = titleFor(profile.title, profile.cls), earned = getStats().earned, any = titlesFor(profile.cls, mySide()).some(t => hasTitle(t, earned, recentNow() ?? {}));
    const name = `<b class="cname">${!worn && honourRank() ? `${honourRank()} ` : ''}${esc(nameOf(profile))}</b>`;
    return any ? `<button id="titlebtn">${worn ? withTitle(name, profile.title, profile.cls) : `${name}<b class="ctitle none">Choose a title</b>`}</button>` : name;
  };
  /** Leaving the Character screen: what's new on the character has been seen (what's new in the bag waits for the bag). */
  const seenWorn = () => { if (profile.fresh?.some(id => !profile.bag.some(i => i.id === id))) { profile.fresh = profile.fresh.filter(id => profile.bag.some(i => i.id === id)); saveProfile(profile); } };
  /** Leaving the bag: whatever was new in it has been seen, so the dot goes. */
  const seenBag = () => { if (bagNews(profile)) { profile.upgrade = false; profile.fresh = profile.fresh?.filter(id => !profile.bag.some(i => i.id === id)); saveProfile(profile); } };
  const characterScreen = (from: 'home' | 'pause' = charFrom, refresh = false) => {
    charFrom = from;
    statsBtn.classList.add('hidden');
    const b = buildOf(profile), style = from === 'pause' ? state.style : restStyle(profile);
    const s = { cls: profile.cls, fx: allFx({ cls: profile.cls, talents: from === 'pause' ? state.talents : b.talents ?? {}, gear: gearFxOf(b.kit!, style), works: b.works }), kit: b.kit, style, level: from === 'pause' ? state.level : b.level } as unknown as State, m = mods(s);
    // Gear's attributes, from what's worn (armour, and the weapons of the style in use).
    const tot: Record<Stat, number> = { str: 0, sta: 0, agi: 0, spi: 0, int: 0 };
    const counted = [...ARMOUR_SLOTS, ...STYLE_USES[profile.cls][style]];
    for (const sl of counted) { const it = profile.worn[sl]; if (it && usable(profile.cls, it)) for (const [k, v] of Object.entries(it.stats)) tot[k as Stat] += v as number; }
    const slot = (sl: GearSlot, size = 60) => { const it = profile.worn[sl]; return `<button class="slot${it && profile.fresh?.includes(it.id) ? ' dot' : ''}" ${it ? `data-worn="${sl}"` : 'disabled'} aria-label="${SLOT_NAMES[sl]}">${it ? itemIcon(it, size) : slotIcon(sl, size, isCaster(profile.cls))}</button>`; };
    // Armour against a mob of your own level, as the share of a hit it takes off.
    const armourCut = Math.round((1 - defence(s, s.level) * m.taken) * 100);
    show(`<button id="chclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Character</h1>
      <div class="doll"><div class="col">${LEFT.map(sl => slot(sl)).join('')}</div>
        <div class="figure"><canvas class="knight" id="doll3d"></canvas>${nameBlock()}<b class="lvlline">Level ${s.level} ${RACE_NAMES[raceOf(profile)]} ${CLASS_NAMES[profile.cls]}</b>${honours() ? `<b class="lvlline honour">${honours()} Honourable Kill${honours() === 1 ? '' : 's'}</b>` : ''}${xpBar()}</div>
        <div class="col">${RIGHT.map(sl => slot(sl)).join('')}</div></div>
      <div class="wslots">${WEAPON_ROW[profile.cls].filter(sl => (sl !== 'two' || profile.level >= STYLE_LEVEL.two && sk().includes('two')) && (sl !== 'off' || profile.level >= styleLevel(profile.cls, 'dual') && sk().includes('dual')) && (sl !== 'quiver' || profile.level >= QUIVER_LEVEL && sk().includes('quiver')) || profile.worn[sl]).map(sl => { const st = isRanged(profile.cls) || profile.cls === 'rogue' ? undefined : profile.cls === 'druid' && sl === 'main' ? 'shield' : profile.cls === 'paladin' && sl === 'main' ? undefined : STYLE_OF[sl], can = !!st && stylesOf(s.kit, s.level, sk()).includes(st);
        return `<div class="wstyle${STYLE_USES[profile.cls][style].includes(sl) ? ' on' : ''}"><small>${sl === 'quiver' ? CLASS_UI[profile.cls].quiver ?? SLOT_NAMES[sl] : profile.cls === 'druid' && (sl === 'main' || sl === 'two') ? styleName('druid', sl === 'main' ? 'shield' : 'two') : SLOT_NAMES[sl]}</small><div>${slot(sl, 52)}</div>${st ? `<button class="equip${st === style ? ' using' : ''}" data-style="${st}" ${can && st !== style ? '' : 'disabled'}>${st === style ? 'Equipped' : 'Equip'}</button>` : ''}</div>`; }).join('')}</div>
      <div class="pdstats">
        <div class="pdbox"><h3>Attributes</h3>${CLASS_STATS[profile.cls].map(k => { const v = Math.round(baseStat(k, s.level, profile.cls)) + tot[k]; return `<div><span>${STAT_NAMES[k]}</span><b${tot[k] ? ' class="up"' : ''}>${v}</b></div>`; }).join('')}
          <div><span>Armour</span><b>${Math.round(m.armour)}</b></div></div>
        <div class="pdbox"><h3>${isCaster(profile.cls) ? 'Spell' : isRanged(profile.cls) ? 'Ranged' : 'Melee'}</h3><div><span>Health</span><b>${shownHealth(m.maxHp, m.maxHp, s.level, 'you')[1]}</b></div><div><span>Damage</span><b>+${Math.round((m.out - 1) * 100)}%</b></div>
          <div><span>Crit</span><b>${Math.round(m.crit * 100)}%</b></div><div><span>Dodge</span><b>${(m.dodge * 100).toFixed(1)}%</b></div>${m.parry ? `<div><span>Parry</span><b>${(m.parry * 100).toFixed(1)}%</b></div>` : ''}${m.blockChance ? `<div><span>Block</span><b>${(m.blockChance * 100).toFixed(0)}%</b></div>` : ''}
          <div><span>Damage taken</span><b>${armourCut < 0 ? '+' : '−'}${Math.abs(armourCut)}%</b></div></div>
      </div>
      <button id="invbtn" class="alt pdwide">Inventory</button>
      ${from === 'pause' && canArrange() ? '<button id="skbtn" class="alt pdwide">Skill loadout</button>' : ''}
      <div class="pdbtns"><button id="achbtn" class="${unseenAch.size ? 'spend' : 'alt'}">Achievements <small>${tally(getStats().earned, undefined, profile.cls, mySide()).earned} / ${achievementsOf(profile.cls, mySide()).length}</small></button><button id="colbtn" class="alt">Collections <small>${collections().reduce((t, c) => t + c.have, 0)} / ${collections().reduce((t, c) => t + c.all, 0)}</small></button>${REPUTATION.on ? `<button id="repbtn" class="alt">Reputation <small>${repsOf(mySide()).filter(id => standingWith(recentNow(), id) === EXALTED).length} / ${repsOf(mySide()).length} Exalted</small></button>` : ''}${PROFESSIONS.on ? `<button id="profbtn" class="alt">Professions${readyCount(profile, stores) ? ` <small>${readyCount(profile, stores)} ready</small>` : ''}</button>` : ''}</div>
      <button id="back" class="pdwide">Back</button>`, true, refresh);
    $('invbtn').addEventListener('click', () => bagScreen(from, false, true));
    $('skbtn')?.addEventListener('click', () => skillsScreen('character'));
    $('achbtn').addEventListener('click', () => achievementScreen(from));
    $('colbtn').addEventListener('click', () => collectionsScreen(from));
    $('titlebtn')?.addEventListener('click', () => { colTab = 'titles'; collectionsScreen(from); });
    $('profbtn')?.addEventListener('click', () => openProfessions(from));
    $('repbtn')?.addEventListener('click', () => reputationScreen(from));
    portrait = new Portrait($('doll3d') as HTMLCanvasElement, dollKey === 'knight' ? figureFor(profile) : dollKey, shownWorn(profile), style, profile.cls, profile.look);
    overlay.querySelectorAll<HTMLElement>('[data-worn]').forEach(el => el.addEventListener('click', () => wornTip(el, el.dataset.worn as GearSlot)));
    // Equip under a weapon: fight in its style (weapon and shield, two-handed, dual wield), now and in runs to come.
    overlay.querySelectorAll<HTMLElement>('[data-style]').forEach(el => el.addEventListener('click', () => {
      const st = el.dataset.style as Style;
      profile.style = st; saveProfile(profile); sfx.equip();
      if (from === 'pause') {
        setStyle(state, st); const p = state.player;
        if (p.action.kind === 'swing' || p.action.kind === 'recover') p.action = { kind: 'none' };
        p.swingT = mods(state).swingTime * 0.5; p.offT = mods(state).offTime; prev = state;
        view.dress(shownWorn(profile), st);
      }
      characterScreen(from, true);
    }));
    $('chclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => {
      seenWorn();
      // Opened in the game (by the portrait): back to the game, not the pause menu (Steve 2026-12-18).
      if (from === 'pause') { portrait?.dispose(); portrait = null; resumeGame(); } else title();
    });
  };
  // The bag (Steve, 2026-12-18: inventory apart from the Character screen, opened by the bag above the Hearthstone):
  // the bag you carry, painted, with its name and how full it is, your money, then its slots as a grid (empty ones dark),
  // each with a green up or red down arrow for a higher or lower item level than what's worn. Tap an item to compare it
  // and put it on (or discard it). Selling is done at a merchant (shopScreen).
  const spare = () => junkOf(profile).filter(it => disenchant(it));
  let bagFromChar = false; // (opened from the Character screen: Back goes there)
  const bagScreen = (from: 'home' | 'pause' = charFrom, refresh = false, fromChar = false) => {
    if (!refresh) bagFromChar = fromChar;
    charFrom = from; if (profile.upgrade) did('gear');
    statsBtn.classList.add('hidden');
    const t = profile.bags ?? 0, name = t ? BAG.bags[t - 1].name : BAG.start;
    show(`<button id="bagclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Inventory</h1>
      <div class="baghead"><span class="bagpic">${bagImg(t)}</span><span><b>${name}</b><small>${profile.bag.length} / ${bagSize(profile)} slots</small></span><div class="purse">${money(profile.gold ?? 0)}</div></div>
      <label class="ftick junk"><input type="checkbox" id="autojunk" ${profile.leaveTrash ? '' : 'checked'}><span>Auto loot junk</span></label>
      <div class="grid">${profile.bag.map(it => { const c = compare(profile, it);
        return `<button class="cell${profile.fresh?.includes(it.id) ? ' dot' : ''}" data-item="${it.id}" aria-label="${it.name}">${itemIcon(it, 52)}${stackNo(it)}${c === 'same' ? '' : `<i class="${c}">${c === 'up' ? '▲' : c === 'no' ? '✕' : '▼'}</i>`}</button>`; }).join('')}${'<span class="cell empty"></span>'.repeat(Math.max(0, bagSize(profile) - profile.bag.length))}</div>
      ${PROFESSIONS.on ? `<button id="dustall" class="alt wide" ${spare().length ? '' : 'disabled'}>Disenchant spare gear${spare().length ? ` <small>${spare().length}</small>` : ''}</button>` : ''}
      ${nextBag(profile) ? `<small class="hint">Bigger bags are sold at city markets.</small>` : ''}
      <button id="back">Back</button>`, true, refresh);
    overlay.querySelectorAll<HTMLElement>('[data-item]').forEach(el => el.addEventListener('click', () => itemTip(el, Number(el.dataset.item), () => bagScreen(from, true))));
    $('autojunk').addEventListener('change', e => { profile.leaveTrash = !(e.target as HTMLInputElement).checked; saveProfile(profile); sfx.pick(); });
    // Everything but the upgrades (as Sell junk) broken down at once.
    $('dustall')?.addEventListener('click', () => {
      const got: Mats = {};
      for (const it of spare()) { for (const [k, n] of Object.entries(disenchant(it)!) as [MatId, number][]) got[k] = (got[k] ?? 0) + n; discard(profile, it.id); }
      takeIn(stores, got); sfx.learn(); bagScreen(from, true); tip($('dustall')!, `<p class="pays">${matsLine(got)}</p>`);
    });
    $('bagclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => {
      seenBag();
      if (bagFromChar) characterScreen(from); else if (from === 'pause') resumeGame(); else title();
    });
  };
  // Achievements (Character → Achievements, under the inventory): the character's own, by category, each category with how
  // many are earned; time played at the top. Tap one not yet earned for a bar of how far along it is.
  const openCats = new Set<CategoryId>();
  /** Achievements earned but not yet looked at (Steve, 2026-12-21): they and their category glow gold the next time
   *  Achievements is opened (the category opened), and the Character screen's Achievements button glows till then. */
  const unseenAch = new Set<string>();
  /** A class set's armour piece, as its look is drawn. */
  const setLook = (sl: GearSlot, tier: SetTier) => epicItem(profile.cls, sl as Item['kind'], 0, tier);
  /** Collections (Steve, 2026-12-18), beside Achievements: a tab a kind (a new kind is another entry here), what you've
   *  collected in colour, the rest dark. */
  interface Collection { id: string; name: string; have: number; all: number; body: () => string; wire?: () => void }
  /** Collections' tick (Steve 2026-12-26: "a checkbox to show all account or character only"): the companions and mounts this character came by itself. */
  let mineOnly = false;
  const petsNow = () => mineOnly ? ownPets(profile) : profile.pets ?? [], mountsNow = () => mineOnly ? ownMounts(profile) : profile.mounts ?? [];
  const collections = (): Collection[] => {
    const petsShown = petsNow(), mountsShown = mountsNow();
    const titles = titlesFor(profile.cls, mySide()), earned = getStats().earned, mine = titles.filter(t => hasTitle(t, earned, recentNow() ?? {})).map(t => t.id);
    return [
      // Every transmog look there is for your class: its sets' armour.
      { id: 'looks', name: 'Appearances', have: (profile.looks ?? []).length, all: ARMOUR_SLOTS.length * tiersOf(profile.cls).length, body: () => `<small class="hint">Looks are kept, even once the piece is sold. Wear them at the blacksmith in your city.</small>
        <div class="cols">${tiersOf(profile.cls).map(tier => { const s = SETS[tier], got = ARMOUR_SLOTS.filter(sl => hasLook(profile, sl, tier));
          return `<div class="colrow"><small>${esc(s[profile.cls].name)} <b>${got.length} / ${ARMOUR_SLOTS.length}</b></small><div>${ARMOUR_SLOTS.map(sl => { const it = setLook(sl, tier); return `<span class="slot colitem${got.includes(sl) ? '' : ' missing'}" aria-label="${esc(it.name)}${got.includes(sl) ? '' : ' (not collected)'}">${itemIcon(it, 44)}</span>`; }).join('')}</div></div>`; }).join('')}</div>` },
      { id: 'companions', name: 'Companions', have: petsShown.length, all: COMPANION_IDS.length,
        body: () => ownedOrNot(COMPANION_IDS, petsShown, ids => `<div class="comps">${ids.map(id => { const got = petsShown.includes(id);
          return `<button class="comp${got ? '' : ' missing'}${got && profile.petOut === id ? ' out' : ''}" data-comp="${id}" aria-label="${esc(COMPANIONS[id].name)}${got ? '' : ' (not collected)'}">${companionIcon(id)}</button>`; }).join('')}</div>`),
        wire: () => overlay.querySelectorAll<HTMLElement>('[data-comp]').forEach(el => el.addEventListener('click', () => {
          const id = el.dataset.comp as CompanionId, got = petsShown.includes(id), out = profile.petOut === id;
          const box = tip(el, `<div class="comptip${got ? '' : ' missing'}"><span class="pic">${companionIcon(id)}</span><h3>${esc(COMPANIONS[id].name)}</h3></div>${got ? '' : `<p class="what compfrom">${companionFrom(id)}</p>`}${got ? `<button class="cgo${out ? ' alt' : ''}">${out ? 'Dismiss' : 'Summon'}</button>` : ''}`);
          sfx.pick();
          box.querySelector('.cgo')?.addEventListener('click', () => { sendOut(out ? null : id); sfx.pick(); collectionsScreen(charFrom, true); });
        })) },
      { id: 'mounts', name: 'Mounts', have: mountsShown.length, all: theirs().length, body: () => ownedOrNot(inSorts(theirs()), mountsShown, (ids, mine) => mine ? `<div class="comps">${ids.map(mountTile).join('')}</div>` : mountGrids(ids)), wire: () => wireMounts(() => collectionsScreen(charFrom, true)) },
      // Titles (Steve 2026-12-24), each from an achievement or a faction: tap one earned to wear it, or the one worn to take it off.
      { id: 'titles', name: 'Titles', have: mine.length, all: titles.length,
        body: () => {
          const p = { ...progress(charFrom === 'pause' ? state.level : profile.level, profile), reps: recentNow()?.reps };
          return ownedOrNot(titles.map(t => t.id), mine, ids => `<div class="achlist titles">${ids.map(id => {
            const t = titleFor(id, profile.cls)!, got = mine.includes(id), on = got && profile.title === id;
            return `<button class="ach${got ? ' got' : ''}${on ? ' worn' : ''}" ${got ? `data-title="${id}" aria-pressed="${on}"` : 'disabled'}><span><b>${t.text}</b><small>${titleBy(t, profile.cls)}</small></span><i>${on ? 'Worn' : got ? '' : `${Math.floor(titleShare(t, p) * 100)}%`}</i></button>`; }).join('')}</div>`, ['Earned', 'Not earned']);
        },
        wire: () => overlay.querySelectorAll<HTMLElement>('[data-title]').forEach(el => el.addEventListener('click', () => {
          const id = el.dataset.title!;
          if (profile.title === id) delete profile.title; else profile.title = id;
          saveProfile(profile); sfx.equip(); collectionsScreen(charFrom, true);
        })) },
    ];
  };
  /** What you own, then what you don't, a section each to open or shut (Steve 2026-12-24), in the order given; an empty one isn't shown. */
  const ownOpen: Record<string, boolean> = {}; // (as left, a tab each, till the game's next loaded; Not owned starts shut)
  const ownedOrNot = <T extends string>(ids: readonly T[], have: readonly string[] = [], grid: (ids: T[], mine: boolean) => string, called = ['Owned', 'Not owned']) => [true, false].map(mine => {
    const list = ids.filter(id => have.includes(id) === mine);
    const key = `${colTab}-${mine ? 'owned' : 'not'}`;
    return list.length ? `<details class="own" data-own="${key}"${ownOpen[key] ?? mine ? ' open' : ''}><summary><b>${called[mine ? 0 : 1]}</b><span>${list.length}</span></summary>${grid(list, mine)}</details>` : '';
  }).join('');
  /** Mounts by sort (the ordinary ones, the swift, then the rare ones, never sold), and in each kind by kind. */
  const MOUNT_SORTS = ['Ordinary', 'Swift', 'Reputation', 'Rare'], sortOf = (id: MountId) => mountDef(id).from ? 'Rare' : mountDef(id).rep ? 'Reputation' : mountDef(id).swift ? 'Swift' : 'Ordinary';
  const inSorts = (ids: readonly MountId[]) => [...ids].sort((a, b) => MOUNT_SORTS.indexOf(sortOf(a)) - MOUNT_SORTS.indexOf(sortOf(b)) || KIND_ORDER.indexOf(mountDef(a).kind) - KIND_ORDER.indexOf(mountDef(b).kind));
  /** The mounts a character may have, and any of the other side's they had before those were kept to it. */
  const theirs = () => { const may = mountsFor(profile); return [...may, ...mountsNow().filter(id => !may.includes(id))]; };
  /** The standing one takes, if they haven't it. */
  const standingFor = (id: MountId, recent = recentNow()) => { const need = repFor(profile, id); return need && standingWith(recent, need.rep) < need.at ? `Requires ${STANDINGS[need.at]} with ${inWords(need.rep)}` : ''; };
  const mountTile = (id: MountId) => { const got = mountsNow().includes(id);
    return `<button class="comp${got ? '' : ' missing'}${got && profile.mount === id ? ' out' : ''}" data-mount="${id}" aria-label="${esc(mountDef(id).name)}${got ? '' : ' (not collected)'}">${mountIcon(id)}</button>`; };
  /** Mounts to get (Collections, the market), each sort under how fast it goes. */
  const mountGrids = (ids: MountId[], head = (_swift: boolean) => '') => MOUNT_SORTS.map(sort => {
    const list = inSorts(ids.filter(id => sortOf(id) === sort));
    return list.length ? `<h3 class="mounthead"><b>${sort}</b> <small>${sort === 'Rare' ? `Found at level ${RARE_MOUNT.level}` : `+${pc(mountPace(list[0]))} speed${head(sort !== 'Ordinary')}`}</small></h3><div class="comps">${list.map(mountTile).join('')}</div>` : '';
  }).join('');
  /** The riding a mount needs, if you haven't it. */
  const ridingFor = (id: MountId) => canRide(profile, id) ? '' : `<p class="what compfrom needs">${isClassMount(profile, id) ? `Learned at the ${hall().name} from level ${ridingLevel(mountDef(id).swift)}` : `Requires ${ridingName(!!mountDef(id).swift)}`}</p>`;
  /** Tap one: its picture close to, then Ride it if it's yours, or (at the market) Buy it. */
  const wireMounts = (again: () => void, shop = false) => overlay.querySelectorAll<HTMLElement>('[data-mount]').forEach(el => el.addEventListener('click', () => {
    const id = el.dataset.mount as MountId, got = mountsNow().includes(id), on = profile.mount === id, price = mountPrice(id), gold = profile.gold ?? 0, from = mountDef(id).from;
    const lack = standingFor(id, shop ? state.recent : undefined), owed = lack && `<p class="what compfrom needs">${esc(lack)}</p>`;
    const box = tip(el, `<div class="comptip${got || shop ? '' : ' missing'}"><span class="pic">${mountIcon(id)}</span><h3>${esc(mountDef(id).name)}</h3>${from || got ? `<small>+${pc(mountPace(id))} speed</small>` : ''}</div>${
      got ? `${ridingFor(id)}<button class="cgo" ${on || !canRide(profile, id) ? 'disabled' : ''}>${on ? 'Riding' : 'Ride'}</button>`
      : shop ? `${owed}<button class="cbuy" ${gold >= price && !owed ? '' : 'disabled'}>Buy · ${money(price, gold)}</button>`
      : `${isClassMount(profile, id) ? '' : `<p class="what compfrom">${from ? dropsFrom(from) : `Sold in ${soldAt(id).map(c => CITY_LABEL[c]).join(' and ')} for ${money(price)}`}</p>`}${owed}${ridingFor(id)}`}`);
    sfx.pick();
    box.querySelector('.cgo')?.addEventListener('click', () => { profile.mount = id; saveProfile(profile); state.mount = id; sfx.equip(); again(); });
    box.querySelector('.cbuy')?.addEventListener('click', () => { const first = noMount(); if (!buyMount(profile, id, state.recent)) return; state.mount = id; state.mounts = [...profile.mounts!]; state.rides = true; sfx.sell(); showBanner(mountDef(id).name, first ? 'Run a moment to mount up' : 'New mount'); again(); });
  }));
  /** How a companion's come by, in a few words. */
  const dropsFrom = (c: { who: string; zones?: ZoneKind[] }) => `Drops from ${c.who}${c.zones ? ` in ${c.zones.map(z => BIOME_LABEL[z]).join(' and ')}` : ''}`;
  const companionFrom = (id: CompanionId): string => dropsFrom(COMPANIONS[id]);
  /** One found joins you: out at once if none is. */
  const newCompanion = (id: CompanionId) => {
    if (!addCompanion(profile, id)) return;
    state.pets = [...profile.pets!]; view.companionOut = profile.petOut ?? null;
    sfx.found(); showBanner(COMPANIONS[id].name, 'New companion');
    setTimeout(keepRun, 0);
  };
  /** A rare mount found: ridden at once only if you'd none. */
  const newMount = (id: MountId) => {
    if (!addMount(profile, id)) return;
    state.mounts = [...profile.mounts!]; state.mount = profile.mount; state.rides = mounted(profile);
    sfx.found(); showBanner(mountDef(id).name, 'New mount');
    setTimeout(keepRun, 0);
  };
  const sendOut = (id: CompanionId | null) => { profile.petOut = id; saveProfile(profile); view.companionOut = id; };
  let colTab = 'looks';
  const collectionsScreen = (from: 'home' | 'pause' = charFrom, refresh = false) => {
    statsBtn.classList.add('hidden');
    const all = collections(), c = all.find(x => x.id === colTab) ?? all[0], both = (c.id === 'companions' || c.id === 'mounts') && SHARED.on && characters().length > 1;
    show(`<button id="colclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Collections</h1>
      ${all.length > 1 ? `<div class="tabs shoptabs${all.length > 3 ? ' four' : ''}" style="grid-template-columns: repeat(${all.length}, 1fr)">${all.map(x => `<button class="${x === c ? 'on' : 'alt'}" data-col="${x.id}">${x.name}<small>${x.have} / ${x.all}</small></button>`).join('')}</div>` : ''}
      ${both ? `<label class="ftick junk"><input type="checkbox" id="mineonly" ${mineOnly ? 'checked' : ''}><span>This character only</span></label>` : ''}
      ${c.body()}
      <button id="back">Back</button>`, true, refresh);
    $('mineonly')?.addEventListener('change', e => { mineOnly = (e.target as HTMLInputElement).checked; sfx.pick(); collectionsScreen(from, true); });
    overlay.querySelectorAll<HTMLElement>('[data-col]').forEach(el => el.addEventListener('click', () => { colTab = el.dataset.col!; collectionsScreen(from, true); }));
    overlay.querySelectorAll<HTMLDetailsElement>('.own').forEach(d => d.addEventListener('toggle', () => { ownOpen[d.dataset.own!] = d.open; }));
    c.wire?.();
    $('colclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => { mineOnly = false; characterScreen(from); });
  };
  /** Professions (Steve 2026-12-24: built, "but don't enable in game yet"): there once PROFESSIONS.on (tuning.ts). */
  const stores = loadStore();
  const openProfessions = (from: 'home' | 'pause' = charFrom) => {
    statsBtn.classList.add('hidden');
    professionsScreen({
      profile, store: stores, show: (html, refresh) => show(html, true, refresh), tip, itemIcon, itemCard, bagIcon: bagImg(1), closeIcon: CLOSE_ICON,
      abilityIcon: id => iconFor(id, mods(state).weapon), abilityName: id => NAMES[id], resource: RES[barOf(CLS, state.style)],
      changed: () => { if (from !== 'pause') return; state.works = structuredClone(profile.works); applyGear(true); },
      close: () => characterScreen(from),
    });
  };
  /** Reputation (Character → Reputation, while REPUTATION.on): those met, then those not, each with its bar; tap one for what earns it. */
  let repsNotMet = false;
  const reputationScreen = (from: 'home' | 'pause' = charFrom) => {
    statsBtn.classList.add('hidden');
    const r = recentNow(), side = mySide(), met = repRows(r, side, true), not = repRows(r, side, false);
    show(`<button id="repclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Reputation</h1>
      ${met.n ? `<div class="reps">${met.html}</div>` : ''}
      ${not.n ? `<details class="own" id="repnot"${repsNotMet || !met.n ? ' open' : ''}><summary><b>Not yet met</b><span>${not.n}</span></summary><div class="reps">${not.html}</div></details>` : ''}
      <button id="back">Back</button>`, true);
    $('repnot')?.addEventListener('toggle', e => { repsNotMet = (e.target as HTMLDetailsElement).open; });
    overlay.querySelectorAll<HTMLElement>('[data-rep]').forEach(el => el.addEventListener('click', () => {
      tip(el, repCard(r, el.dataset.rep as RepId, side, raceOf(profile))); sfx.pick();
    }));
    $('repclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => characterScreen(from));
  };
  /** A new standing, once whatever earned it has been said. */
  const newStanding = (id: RepId, n: 0 | 1 | 2 | 3 | 4) => showBanner(`${crest(id, 44)}<br>${esc(REPS[id].name)}`, `${standingName(n)}`, undefined, 'standing');
  const achievementScreen = (from: 'home' | 'pause' = charFrom, refresh = false) => {
    statsBtn.classList.add('hidden');
    const level = from === 'pause' ? state.level : profile.level;
    checkAchievements(level, profile); // (anything already reached, such as gear just put on)
    const st = getStats(), earned = getStats().earned, p = progress(level, profile), all = tally(earned, undefined, profile.cls, mySide()), mine = achievementsOf(profile.cls, mySide());
    const fresh = new Set(mine.filter(a => unseenAch.has(a.id)).map(a => a.cat));
    fresh.forEach(c => openCats.add(c));
    const date = (ms: number) => new Date(ms).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
    const row = (a: Achievement) => {
      const got = earned[a.id], n = progressOf(a, p);
      return `<button class="ach${got ? ' got' : ''}${unseenAch.has(a.id) ? ' glow' : ''}" data-ach="${a.id}"><span><b>${a.name}</b><small>${a.line}</small>${titleFor(a.id, profile.cls) ? `<small class="ttl">Title: ${titleFor(a.id, profile.cls)!.text}</small>` : ''}</span><i><em>${worth(a)}</em>${got ? date(got) : n ? Math.floor((n / a.goal) * 100) + '%' : ''}</i>
        ${got ? '' : `<div class="achbar"><div><i style="width:${(n / a.goal) * 100}%"></i></div><span>${n.toLocaleString('en-GB')} / ${a.goal.toLocaleString('en-GB')}</span></div>${a.parts ? '<ul class="achparts"></ul>' : ''}`}</button>`;
    };
    show(`<button id="achclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1 class="achh">Achievements</h1>
      <div class="played"><small>Time played</small><b>${hhmm(st.timePlayed)}</b></div>
      <p class="achall"><b>${pointsOf(earned).toLocaleString('en-GB')}</b> / ${pointsIn(profile.cls, mySide()).toLocaleString('en-GB')} points · ${all.earned} / ${all.total} earned</p>
      ${CATEGORIES.map(c => { const t = tally(earned, c.id, profile.cls, mySide());
        return `<details class="achcat${fresh.has(c.id) ? ' glow' : ''}" data-cat="${c.id}"${openCats.has(c.id) ? ' open' : ''}><summary>${gameIcon(c.icon)}<b>${c.name}</b><span class="${t.earned === t.total ? 'all' : ''}">${t.earned} / ${t.total}</span></summary>
          <div class="achlist">${mine.filter(a => a.cat === c.id).sort((a, b) => +!!earned[b.id] - +!!earned[a.id]).map(row).join('')}</div></details>`; }).join('')}
      <button id="back">Back</button>`, true, refresh);
    unseenAch.clear(); // (seen now: they glow while this screen's up, not next time)
    overlay.querySelector('.ach.glow')?.scrollIntoView({ block: 'center' });
    overlay.querySelectorAll<HTMLDetailsElement>('.achcat').forEach(d => d.addEventListener('toggle', () => { const c = d.dataset.cat as CategoryId; if (d.open) openCats.add(c); else openCats.delete(c); }));
    // Tapping one not yet earned shows (or hides) its progress bar, and what it asks for all of: what's left first.
    overlay.querySelectorAll<HTMLElement>('.ach:not(.got)').forEach(el => el.addEventListener('click', () => {
      const list = el.querySelector('.achparts'), a = mine.find(a => a.id === el.dataset.ach);
      if (list && !list.firstChild) list.innerHTML = a!.parts!(p).sort((x, y) => +x.done - +y.done).map(x => `<li${x.done ? ' class="done"' : ''}>${esc(x.name)}</li>`).join('');
      el.classList.toggle('open'); sfx.pick();
    }));
    $('achclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => characterScreen(from));
  };
  /** A place's lore, then its bosses', each with his picture (the Lore Library's page for it, and the Meeting Stone's). */
  const loreOf = (k: WildKind) => `<p class="lore">${esc(placeLore(k))}</p>${bossesIn(k, SIDE).map(b => `<div class="loreboss"><img src="${asset(`bosses/${b}.webp`)}" alt="" loading="lazy"><h3>${esc(ENEMY_NAMES[b])}</h3><p>${esc(bossLore(b))}</p></div>`).join('')}`;
  /** Whether his lore's open yet, and if not what opens it. */
  const canRead = (k: WildKind) => (isRift(k) && riftsAny()) || loreOpen(state.level, state.recent, k, SIDE);
  const stepLock = (at: number) => `Level ${ROAD[at].level}`;
  /** A region's places in the library: those your side can go to, and any you've been to all the same. */
  const lorePlaces = (r: { zones: readonly string[] }) => (r.zones as WildKind[]).filter(k => !offLimits(k, SIDE) && !barred(k, profile.cls) || !!state.recent.places?.[k]?.length);
  const loreLock = (k: WildKind) => isRift(k) ? stepLock(ROAD.findIndex(st => st.zone === k)) : 'Not visited';
  /** The Lore Library (Steve 2026-12-24: "info about each zone, dungeon, boss"; read at its building in every capital, Steve 2026-12-27): every place by region, in
   *  the order you come to them; tap one to read about it, once it's unlocked (`loreOpen`). `at`: the place just read, to go back to where it's listed. */
  const openLore = new Set<string>();
  /** What's new since the last look in, marked till it's read or you leave. */
  let newLore = new Set<WildKind>();
  /** A title with Back beside it (the Lore Library's pages, Settings'), both held there while the rest scrolls (Steve 2026-12-24: "Add back buttons at the top of lore library pages"). */
  const topBar = (title: string) => `<button id="topback" class="corner" aria-label="Back">${BACK_ICON}</button><h1 class="barh">${esc(title)}</h1>`;
  const wireBack = (go: () => void) => { for (const id of ['topback', 'back']) $(id).addEventListener('click', go); };
  const loreScreen = (at?: WildKind) => {
    statsBtn.classList.add('hidden');
    show(`${topBar('Lore Library')}<div class="scroll">${REGIONS.map(r => `<details class="achcat lorecat${lorePlaces(r).some(k => newLore.has(k)) ? ' glow' : ''}" data-region="${r.id}"${openLore.has(r.id) ? ' open' : ''}><summary><b>${esc(r.of.replace(/^the /, ''))}</b><span>${lorePlaces(r).filter(canRead).length} / ${lorePlaces(r).length}</span></summary>
      <div class="achlist">${lorePlaces(r).map(k => canRead(k) ? `<button class="loreplace${newLore.has(k) ? ' glow' : ''}" data-lore="${k}">${zoneIcon(k)}<b>${esc(BIOME_LABEL[k])}</b><span>${levelWords(k)}</span></button>`
        : `<button class="loreplace shut" disabled>${zoneIcon(k)}<b>${esc(BIOME_LABEL[k])}<small>${esc(loreLock(k))}</small></b><i class="lock" aria-label="Locked"></i></button>`).join('')}</div></details>`).join('')}
      <button id="back">Back</button></div>`);
    overlay.querySelectorAll<HTMLDetailsElement>('.lorecat').forEach(d => d.addEventListener('toggle', () => { if (d.open) openLore.add(d.dataset.region!); else openLore.delete(d.dataset.region!); }));
    overlay.querySelectorAll<HTMLElement>('[data-lore]').forEach(el => el.addEventListener('click', () => { sfx.pick(); lorePage(el.dataset.lore as WildKind); }));
    if (at) overlay.querySelector(`[data-lore="${at}"]`)?.scrollIntoView({ block: 'center' });
    wireBack(resumeGame);
  };
  const lorePage = (k: WildKind) => {
    newLore.delete(k);
    show(`${topBar(BIOME_LABEL[k])}<div class="scroll"><div class="lorepage">${zoneIcon(k)}${loreOf(k)}</div><button id="back">Back</button></div>`);
    wireBack(() => loreScreen(k));
  };
  /** An achievement earned mid-run: "Achievement earned", its name and what it was for in the banner (one after another if several come at once). */
  let achDue = false; // something's happened since they were last checked
  const achieved = (a: Achievement) => { unseenAch.add(a.id); showBanner(a.name, '', a); };
  /** A tooltip over the Character screen, by the item tapped (above it if there's room, else below): tap outside to
   *  close it. The page itself stays put. */
  const tip = (anchor: HTMLElement, html: string) => {
    closeTip();
    const cover = document.createElement('div'); cover.className = 'tipcover';
    const box = document.createElement('div'); box.className = 'tip'; box.innerHTML = html;
    overlay.append(cover, box);
    anchor.classList.add('sel');
    const a = anchor.getBoundingClientRect(), o = overlay.getBoundingClientRect(), b = box.getBoundingClientRect();
    const above = a.top - b.height - 10 > 8;
    const top = (above ? a.top - b.height - 10 : a.bottom + 10) - o.top + overlay.scrollTop;
    const left = Math.max(8, Math.min(o.width - b.width - 8, a.left + a.width / 2 - b.width / 2 - o.left));
    box.style.top = `${top}px`; box.style.left = `${left}px`;
    box.classList.add(above ? 'up' : 'down');
    cover.addEventListener('click', closeTip);
    return box;
  };
  const closeTip = () => { overlay.querySelectorAll('.tip, .tipcover').forEach(n => n.remove()); overlay.querySelectorAll('.sel').forEach(n => n.classList.remove('sel')); };
  const WEAPON_NAMES: Record<string, string> = { sword: 'Sword', axe: 'Axe', mace: 'Mace', spear: 'Polearm', dagger: 'Dagger', fist: 'Fist Weapon', bow: 'Bow', crossbow: 'Crossbow', gun: 'Gun', staff: 'Staff', wand: 'Wand' };
  const ARMOUR_NAMES = { plate: 'Plate', leather: 'Leather', cloth: 'Cloth', mail: 'Mail' } as const;
  /** How many are in a stack, in its slot's corner. */
  const stackNo = (it: Item) => (it.count ?? 1) > 1 ? `<b class="stack">${it.count}</b>` : '';
  /** What an item is: "Leather Helm", "One-handed Axe", "Ranged Crossbow". */
  const kindLine = (it: Item) => { const a = armourType(it); return a ? `${ARMOUR_NAMES[a]} ${KIND_NAMES[it.kind]}` : `${KIND_NAMES[it.kind]}${it.weapon ? ` ${WEAPON_NAMES[it.weapon]}` : ''}`; };
  /** The other class's: in red, whose it is. */
  const notMine = (it: Item) => it.kind === 'junk' ? '' : usable(profile.cls, it, profile.level, sk()) ? '' : usable(profile.cls, it) ? `<span class="nouse">${profile.level < QUIVER_LEVEL ? `Requires level ${QUIVER_LEVEL}` : `Train it at the ${hall().name}`}</span>` : `<span class="nouse">${CLASSES.filter(c => usable(c, it)).map(c => CLASS_NAMES[c]).join(' or ') || CLASS_NAMES[onlyFor(it) ?? 'knight']} only</span>`;
  /** A set piece's set, as WoW's tooltips: its name, how many you wear, and what wearing enough of it does (lit once you've enough on). */
  const setLines = (it: Item) => {
    const cls = setOf(it), tier = setTier(it);
    if (!cls || tier === undefined) return '';
    const mine = cls === profile.cls, n = mine ? setCount(kitOf(profile.worn, cls, profile.level, sk()), tier) : 0;
    return `<span class="setname">${esc(SETS[tier][cls].name)}${mine ? ` (${n})` : ''}</span>${BONUSES[tier][cls].map(b => `<span class="setbonus${n >= b.at ? ' on' : ''}">(${b.at}) ${b.line}</span>`).join('')}`;
  };
  /** An item's card; `price`: its sell price under it (as WoW's), in the bag and at the merchant. */
  const itemCard = (it: Item, price = false) => it.kind === 'junk'
    ? `<div class="itemcard poor">${itemIcon(it, 56)}<div>${green(it)}<span>Junk</span>${price ? `<span class="sellp">Sell price ${money(sellPrice(it))}</span>` : ''}</div></div>`
    : `<div class="itemcard ${it.rarity ?? 'green'}">${itemIcon(it, 56)}<div>${green(it)}<span>${kindLine(it)} · item level ${it.level}</span>${notMine(it)}${baseLine(it) ? `<span class="base">${baseLine(it)}</span>` : ''}<span>${statLine(it)}</span>${setLines(it)}${price ? `<span class="sellp">Sell price ${money(sellPrice(it))}</span>` : ''}</div></div>`;
  const wornTip = (el: HTMLElement, sl: GearSlot) => {
    const it = profile.worn[sl];
    if (it) tip(el, `<small class="hint">Equipped · ${SLOT_NAMES[sl]}</small>${itemCard(it)}`);
  };
  /** How a bag item changes your stats against one worn item (or none). */
  const diffLines = (it: Item, cur: Item | null | undefined) => {
    const lines: string[] = [];
    const base = (it.armour ?? 0) - (cur?.armour ?? 0), dmg = shownWeapon(it.damage ?? 0) - shownWeapon(cur?.damage ?? 0);
    if ((it.armour !== undefined || cur?.armour !== undefined) && base) lines.push(`<span class="${base > 0 ? 'plus' : 'minus'}">${base > 0 ? '+' : '−'}${Math.abs(base)} Armour</span>`);
    if ((it.damage !== undefined || cur?.damage !== undefined) && dmg) lines.push(`<span class="${dmg > 0 ? 'plus' : 'minus'}">${dmg > 0 ? '+' : '−'}${Math.abs(dmg)} Damage</span>`);
    for (const k of Object.keys(STAT_NAMES) as Stat[]) {
      const d = (it.stats[k] ?? 0) - (cur?.stats[k] ?? 0);
      if (d) lines.push(`<span class="${d > 0 ? 'plus' : 'minus'}">${d > 0 ? statText(k, d) : `−${-d} ${STAT_NAMES[k]}`}</span>`);
    }
    return lines.length ? lines.join('') : '<span class="same">No change</span>';
  };
  /** How an item would change your stats against what's worn in its slot ("vs" the worn one), as the bag shows it: a
   *  one-handed weapon gets a column for each hand. Nothing for junk or what you can't wear. (The quest card's rewards.) */
  const versus = (it: Item) => {
    if (it.kind === 'junk' || !usable(profile.cls, it, profile.level, sk())) return '';
    const hands = handsOf(profile.cls, it.kind, profile.level, sk());
    const vs = (h: GearSlot) => esc(profile.worn[h]?.name ?? `empty ${SLOT_NAMES[h].toLowerCase()}`);
    if (hands.length > 1) return `<div class="vs hands">${hands.map(h => `<div class="hand"><small class="hint">vs ${vs(h)}</small><div class="diff">${diffLines(it, profile.worn[h])}</div></div>`).join('')}</div>`;
    return `<div class="vs"><small class="hint">vs ${vs(hands[0])}</small><div class="diff">${diffLines(it, profile.worn[hands[0]])}</div></div>`;
  };
  /** A bag item: its card, how it changes your stats against what's worn, and Equip / Discard. A one-handed weapon gets
   *  a column for each hand, its change against what that hand holds over that hand's button. */
  const itemTip = (el: HTMLElement, id: number, redo: () => void) => {
    const it = profile.bag.find(i => i.id === id);
    if (!it) return;
    const hands = handsOf(profile.cls, it.kind, profile.level, sk()); // (no off hand till Dual Wield's learnt)
    const body = !usable(profile.cls, it, profile.level, sk()) ? '<button class="tdiscard alt slim">Discard</button>' : hands.length > 1
      ? `<div class="hands">${hands.map(h => `<div class="hand"><small class="hint">vs ${profile.worn[h]?.name ?? `empty ${SLOT_NAMES[h].toLowerCase()}`}</small><div class="diff">${diffLines(it, profile.worn[h])}</div><button class="tequip" data-hand="${h}">${SLOT_NAMES[h]}</button></div>`).join('')}</div>
        <button class="tdiscard alt slim">Discard</button>`
      : `<div class="diff">${diffLines(it, against(profile, it))}</div><div class="row"><button class="tequip half">Equip</button><button class="tdiscard alt half">Discard</button></div>`;
    const box = tip(el, `${itemCard(it, true)}${body}`);
    box.querySelectorAll<HTMLElement>('.tequip').forEach(bt => bt.addEventListener('click', () => { equip(profile, id, bt.dataset.hand as GearSlot | undefined); applyGear(); sfx.equip(); redo(); }));
    box.querySelector('.tdiscard')!.addEventListener('click', () => { discard(profile, id); redo(); });
    // Broken down for its dust (professions).
    const dust = PROFESSIONS.on ? disenchant(it) : null;
    if (!dust) return;
    box.insertAdjacentHTML('beforeend', `<button class="tdust alt slim">Disenchant ${matsLine(dust)}</button>`);
    box.querySelector('.tdust')!.addEventListener('click', () => { discard(profile, id); takeIn(stores, dust); sfx.learn(); redo(); });
  };

  // Talents: a point a level from TALENT_LEVEL, spent in any of the class's three trees, a tab each. Tap a talent to see it, then Learn.
  const TREE = CLASS_TALENTS[CLS]; // (this character's)
  let picked: string | null = null;
  /** Talents are learnt (and reset) in the city, at the barracks (the Knight) or the archery range (the Archer): they take
   *  effect straight away. Nowhere else shows them. */
  let inRun = false;
  const applyTalents = () => {
    if (!inRun) return;
    state.talents = { ...profile.talents };
    state.fx = allFx(state);
    const max = mods(state).maxHp;
    state.player.hp = Math.min(max, Math.max(1, state.player.hp + max - state.player.maxHp)); state.player.maxHp = max;
    prev = state;
  };
  const talentScreen = (from: 'home' | 'pause' | 'trainer' = 'home', refresh = false) => {
    inRun = from !== 'home';
    const spend = from === 'trainer';
    statsBtn.classList.add('hidden');
    const t = profile.talents, free = pointsAt(profile.level) - spent(t);
    const had = refresh && !!overlay.querySelector('.talinfo');
    if (!refresh) picked = null;
    const d = TREE.find(x => x.id === picked), r = d ? t[d.id] ?? 0 : 0, lock = d && talentLock(t, d.id, CLS), can = spend && !!d && canLearn(t, profile.level, d.id, CLS);
    show(`<button id="talclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Talents</h1>
      <small class="hint">${profile.level < TALENT_LEVEL ? `First point at level ${TALENT_LEVEL}` : `${free} point${free === 1 ? '' : 's'} to spend${spend || !free ? '' : ` at the ${hall(profile.cls).name} in your city`}`}</small>
      <div class="scroll tree${d ? ' picked' : ''}" style="background-image: linear-gradient(#0b0a0c99, #0b0a0cbb), url(${asset(`vistas/${TREE_BACK[CLS]}.webp`)})">${[...new Set(TREE.map(x => x.tier))].map(tier => `<div class="tier${tierOpen(t, tier, CLS) ? '' : ' locked'}">${TREE.filter(x => x.tier === tier).map(x => {
        const n = t[x.id] ?? 0;
        return `<button class="tal${n ? ' has' : ''}${n === x.max ? ' max' : ''}${x === d ? ' sel' : ''}${spend && canLearn(t, profile.level, x.id, CLS) ? ' can' : ''}" data-tal="${x.id}" aria-label="${x.name}">${talentIcon(CLS, x.id, 48, mods(state).weapon)}<i>${n}/${x.max}</i></button>`;
      }).join('')}</div>`).join('')}</div>
      <div class="talfoot">${d ? `<div class="talinfo${had ? ' swap' : ' rise'}"><div><b>${d.name}</b><span>${d.text(Math.max(1, r))}</span>${r && r < d.max ? `<small>Next rank: ${d.text(r + 1)}</small>` : lock ? `<small class="lock">${lock}</small>` : ''}</div>${spend ? `<button id="learn" ${can ? '' : 'disabled'}>Learn</button>` : ''}</div>` : ''}
      ${spend ? `<div class="row"><button id="reset" class="alt half" ${spent(t) ? '' : 'disabled'}>Reset</button><button id="back" class="half">Back</button></div>` : '<button id="back">Back</button>'}</div>`, false, refresh);
    const box = overlay.querySelector<HTMLElement>('.tree')!, more = () => { box.classList.toggle('up', box.scrollTop > 2); box.classList.toggle('down', box.scrollTop < box.scrollHeight - box.clientHeight - 2); };
    // (what's picked is brought clear of the edges; opened to spend, it's at the lowest row with something to learn)
    [...box.querySelectorAll(refresh ? '.tal.sel' : '.tal.can')].pop()?.scrollIntoView({ block: 'nearest' });
    box.addEventListener('scroll', more, { passive: true }); more();
    overlay.querySelectorAll<HTMLElement>('[data-tal]').forEach(b => b.addEventListener('click', () => { picked = picked === b.dataset.tal ? null : b.dataset.tal!; talentScreen(from, true); }));
    box.addEventListener('click', e => { if (picked && !(e.target as HTMLElement).closest('[data-tal]')) { picked = null; talentScreen(from, true); } }); // (tapped again, or beside it: put away)
    $('learn')?.addEventListener('click', () => {
      if (!d || !canLearn(profile.talents, profile.level, d.id, CLS)) return;
      profile.talents[d.id] = (profile.talents[d.id] ?? 0) + 1; saveProfile(profile); applyTalents(); sfx.learn(); talentScreen(from, true);
    });
    $('reset')?.addEventListener('click', () => { profile.talents = {}; saveProfile(profile); applyTalents(); talentScreen(from, true); });
    $('talclose').addEventListener('click', () => $('back').click());
    // (Back to the Character screen it opens from; at the barracks, back to the game.)
    $('back').addEventListener('click', () => { if (from === 'trainer') trainerScreen(); else characterScreen(from); });
  };
  /** The quest board, in each zone's settlement by the flight master (Steve 2026-12-25): where it stands, if there's one for you here. */
  const boardSpot = () => boardAt(state);
  /** The gold ! over it while there's work, or ? once yours is done (the board itself stands with the town's scenery: `t_quest_board`). */
  const boardMark = (() => {
    const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: markTexture('!'), depthWrite: false, transparent: true })); markScale(m, '!'); m.renderOrder = 5; m.visible = false; view.scene.add(m); return m;
  })();
  const placeBoard = () => {
    const at = boardSpot(), hand = !!at && bountiesReady(state);
    boardMark.visible = hand || !!at && state.givers.some(g => g.status === 'offer' && g.where === hereKind(state));
    if (!at || !boardMark.visible) return;
    const tex = markTexture(hand ? '?' : '!'); if (boardMark.material.map !== tex) { boardMark.material.map = tex; markScale(boardMark, hand ? '?' : '!'); }
    boardMark.position.set(at.x, BOARD_AT.mark + Math.sin(performance.now() / 1000 * MARK.speed) * MARK.bob, at.z);
  };
  /** The board's card: the zone's three quests, to accept, those done to hand in, and how near the item is that comes with the third. */
  /** What a quest pays for professions. */
  const paysMats = (g: Giver) => { const m = questMats(state, g); return m ? `<p class="pays">${matsLine(m)}</p>` : ''; };
  const repLine = (k: ZoneKind) => { const id = REPUTATION.on && repAt(k, sideOf(state.townSeed)); return id ? `<p class="where">${esc(REPS[id].name)}</p>` : ''; }; // (whose quests they are)
  /** (`again`: the card still up after one was handed in, now without it.) */
  const openBoard = (again = false) => {
    paused = true; did('board'); usedBuilding('board');
    const here = hereKind(state), its = state.givers.filter(g => g.where === here && g.status !== 'turned'), offers = its.some(g => g.status === 'offer');
    const all = state.givers.filter(g => g.where === here).length;
    const row = (g: Giver) => { const q = questDef(state, g.quest); return `<div class="bounty"><h3>${esc(q.name)}</h3><p class="held${g.status === 'done' ? '' : ' open'}">${g.status === 'done' ? `Complete · ${giverXp(state, g).toLocaleString('en-GB')} XP · ${money(MONEY.quest(questLevelIn(state, here)))}` : g.status === 'offer' ? askLine(q, g) : goalLine(q, g.have, g)}</p>${paysMats(g)}${g.status === 'offer' ? '' : `<button class="ok hand" data-quest="${g.quest}"${g.status === 'done' ? '' : ' disabled'}>Hand in</button>`}</div>`; };
    questCard.innerHTML = `<div class="card quest board"><button class="x" aria-label="Close">×</button><h2>${esc(BIOME_LABEL[here])}</h2>${levelLine(here)}${repLine(here)}`
      + (its.length ? its.map(row).join('') : `<p class="none">Quests from level ${zoneLock(state, here)?.level ?? state.level}</p>`) + (its.length ? `<p class="after">Item reward: ${all - its.length} / ${all} handed in</p>` : '') + (offers ? '<button class="ok take">Accept</button>' : its.length ? `<button class="ok take"${allDone(state, here) ? '' : ' disabled'}>Hand all in</button>` : '') + '</div>';
    questCard.hidden = false; if (!again) cardAt = performance.now(); // (the next can be handed in straight away)
    questCard.querySelector('.x')!.addEventListener('click', closeQuest);
    questCard.querySelector('.take')?.addEventListener('click', () => { pendingBoard = here; closeQuest(); });
    for (const b of questCard.querySelectorAll<HTMLElement>('.hand')) b.addEventListener('click', () => { pendingBoard = here; pendingBoardQuest = b.dataset.quest as QuestId; for (const o of questCard.querySelectorAll('button')) o.disabled = true; paused = false; last = performance.now(); }); // (the card stays up while the game takes it: `handedOne`)
    if (!again) sfx.talk();
  };
  /** One handed in by its own button: the card stays up while another's ready to hand in, else it goes (Steve 2026-12-27). */
  const handedOne = (k: ZoneKind, levelled: boolean) => {
    // (A level gained by it: the card out of the way while it's seen, then back if you're still there.)
    if (levelled) { closeQuest(); setTimeout(() => { if (!paused && questCard.hidden && byBoard()) handedOne(k, false); }, DING_SEEN); return; }
    if (state.phase === 'fight' && hereKind(state) === k && bountiesReady(state)) openBoard(true); else closeQuest();
  };
  /** Whether a piece of a set of yours has been found (a weapon: whether you hold it, or better). */
  const gotPiece = (k: ItemKind, set: SetTier) => ARMOUR_KINDS.includes(k) ? !!state.looks?.includes(pieceKey(k, set)) : (state.have[k] ?? -1) >= EPIC.bracket[set];
  /** A class set of yours: its name, and how many of its pieces you've found. */
  const setGot = (set: SetTier) => {
    const def = SETS[set][profile.cls], all = Object.keys(def.pieces) as ItemKind[];
    return { name: esc(def.name), n: `${all.filter(k => gotPiece(k, set)).length} / ${all.length}` };
  };
  /** A boss's token: a gold coin with the stone's curl on it. */
  const TOKEN = '<svg class="token" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5" fill="#8a5a14"/><circle cx="12" cy="12" r="9" fill="#f0c860"/><circle cx="12" cy="12" r="7" fill="#c98f2c"/><path d="M8.2 9.6a4.6 4.6 0 1 0 7.4 0c-.2 2.6-1.7 3.9-3.5 3.9s-2.6-1.2-2.3-2.7" fill="none" stroke="#fff0b8" stroke-width="1.7" stroke-linecap="round"/></svg>';
  /** The Meeting Stone, once it has a dungeon open to you or yours to go on with: only scenery till then (Steve 2026-12-27: "Meeting
   *  stone shouldn't do anything until the first dungeon is available"). */
  const stoneInUse = () => riftsAny() || state.rift || stepsOpen(state.level, SIDE) ? stoneAt(state) : null;
  /** What can be read at the Lore Library now, and what's come since it was last looked in: it lights up for that (Steve 2026-12-27). */
  const readable = () => REGIONS.flatMap(lorePlaces).filter(canRead);
  const freshLore = () => { const seen = new Set(profile.loreSeen); return readable().filter(k => !seen.has(k)); };
  let libraryAt = 0, libraryNew = false;
  /** Whether the library's lit (worked out once a second: there's a lot to look through). */
  const libraryLit = () => { if (performance.now() > libraryAt) { libraryAt = performance.now() + 1000; libraryNew = freshLore().length > 0; } return libraryNew; };
  /** Whether something's opened at the Meeting Stone since you last looked. */
  const stoneFresh = () => stepsOpen(state.level, SIDE) > (profile.stoneOpen ?? 0);
  /** The rare elites slain: by this character, or by any while finds are shared. */
  const raresSlain = () => (SHARED.on ? getAccountStats() : getStats()).rares, villainsSlain = () => (SHARED.on ? getAccountStats() : getStats()).villains;
  /** What's been done and found, for what's left in a dungeon. */
  const foundNow = (): Found => ({ cls: profile.cls, side: sideOf(state.townSeed), recent: state.recent, kills: getStats().kills, rares: raresSlain(), villains: villainsSlain(), pets: profile.pets, mounts: profile.mounts, piece: gotPiece });
  const LEFT_NAMES = { bosses: ['Boss', 'Bosses'], places: ['Place', 'Places'], villains: ['Villain', 'Villains'], rares: ['Rare elite', 'Rare elites'], pets: ['Companion', 'Companions'], mounts: ['Mount', 'Mounts'] };
  /** What's left somewhere, a line a kind (a set has a line of its own). */
  const leftLines = (all: Tally[]) => all.map(t => t.kind === 'set' ? '' : `<p${t.got >= t.of ? ' class="full"' : ''}>${LEFT_NAMES[t.kind][t.of === 1 ? 0 : 1]}<b>${t.got} / ${t.of}</b></p>`).join('');
  /** The Meeting Stone's filters (Steve 2026-12-24: "a filters button. In there are 2 checkboxes - show unavailable and show completed"): what's
   *  open to you with something left to do is always listed. Kept while the game's open. */
  const stoneFilter = { unavail: false, done: false };
  /** The Meeting Stone's card (Steve 2026-12-24: "a Meeting Stone in the city to open the dungeon selection screen"): the list of dungeons
   *  and raids ("default on the dungeon list"), filtered, at the last you ran or the furthest you've reached; tap one for what's left there, its set and
   *  tokens, and Enter, the arrows stepping along those listed. Its other faces: its lore, and that set's pieces to trade for. */
  const openStone = () => {
    /** Who leaves a piece of a set, by place: those of the place you're looking at first. */
    const leftBy = (set: SetTier, kind: ItemKind) => {
      const by = new Map<string, string[]>();
      for (const d of leaversOf(set, kind, profile.cls)) {
        const at = d.at, name = d.who.startsWith('trash:') ? 'Other enemies' : d.who.startsWith('rare:') ? (ZONE_RARES[at] ?? []).find(r => rareId(r.name) === d.who)?.name ?? '' : ENEMY_NAMES[d.who as EnemyType];
        const l = by.get(at) ?? []; if (!l.includes(name)) l.push(name); by.set(at, l);
      }
      const here = ROAD[at].zone;
      return `<p class="leftby">${[...by].sort(([a], [b]) => +(b === here) - +(a === here)).map(([k, who]) => `${who.map(esc).join(', ')} (${esc(BIOME_LABEL[k as WildKind])})`).join('<br>')}</p>`;
    };
    if (stepsOpen(state.level, SIDE) !== (profile.stoneOpen ?? 0)) { profile.stoneOpen = stepsOpen(state.level, SIDE); saveProfile(profile); }
    const r = state.rift, open = (st: Step) => riftsAny() || stepOpen(state.level, st.id, SIDE);
    const furthest = ROAD.reduce((at, st, i) => st.hard <= 1 && stepOpen(state.level, st.id, SIDE) ? i : at, 0); // (nowhere that wants a set first)
    let face: 'dungeon' | 'pieces' | 'arms' | 'lore' | 'all' = 'all', at = ROAD.findIndex(st => st.id === (r && !r.home ? r.id : profile.stoneLast)); // (Steve: "default selected on the previous one ran")
    if (at < 0) at = furthest;
    const under = (st: Step) => stepTier(st, profile.cls) ?? `Level ${st.level}`;
    const found = foundNow(), full = new Set(ROAD.filter(st => completed(st, found)).map(st => st.id)); // (nothing's found while the card's up)
    const listed = () => ROAD.map((_, i) => i).filter(i => (stoneFilter.unavail || open(ROAD[i])) && (stoneFilter.done || !full.has(ROAD[i].id)));
    /** The one listed before or after this. */
    const beside = (by: number) => by < 0 ? listed().filter(i => i < at).pop() : listed().find(i => i > at);
    paused = true;
    questCard.innerHTML = `<div class="card quest rift stone"><button class="x" aria-label="Close">×</button><h2>Meeting Stone</h2>`
      + (r && !r.home ? `<p class="deep"><b>${esc(BIOME_LABEL[r.zone])}</b><span>${r.id.endsWith('+') ? `${stepTier(stepOf(r.id)!, profile.cls)} · ` : ''}${bossesDown(r)}</span></p><button class="ok in">Continue</button>` : '')
      + '<div class="tens"><button data-page="-1" aria-label="Earlier">‹</button><div class="which"><b></b><span></span></div><button data-page="1" aria-label="Later">›</button></div>'
      + `<div class="sfilter"><button class="alt" aria-expanded="false">Filters <span class="caret">▾</span></button><div class="menu" hidden>${([['unavail', 'Show unavailable'], ['done', 'Show completed']] as const).map(([k, name]) => `<label><input type="checkbox" data-filt="${k}" ${stoneFilter[k] ? 'checked' : ''}><span>${name}</span></label>`).join('')}</div></div>`
      + '<div class="top"><div class="art"></div><button class="tolore"><span></span><b>Read more</b></button></div><div class="left"></div><button class="alt toarms">Drops</button><h3 class="setline"></h3><div class="tokens"><span></span><button class="alt"></button></div><div class="list"></div><button class="ok go"></button><button class="all again">Reset instance</button><button class="all back">Back</button></div>';
    const q = <T extends HTMLElement>(sel: string) => questCard.querySelector<T>(sel)!;
    const show = () => {
      const st = ROAD[at], set = st.set !== null && hasSet(profile.cls, st.set) ? st.set : null, ok = open(st), one = face === 'dungeon', list = q('.list');
      if (one) fetchPicture(st.zone); // (its loading screen's)
      q('.tens').hidden = face === 'all'; q('.which b').textContent = BIOME_LABEL[st.zone]; q('.which span').textContent = under(st);
      questCard.querySelectorAll<HTMLButtonElement>('[data-page]').forEach(b => { b.disabled = beside(+b.dataset.page!) === undefined; });
      q('.sfilter').hidden = face !== 'all'; q('.left').hidden = !one;
      q('.art').hidden = !one; q('.tolore').hidden = !one || !canRead(st.zone); q('.art').classList.toggle('low', !ok);
      q('.art').innerHTML = `<span class="zone">${zoneIcon(st.zone)}</span>`;
      q('.tolore span').textContent = placeLore(st.zone); // (how its story starts, beside its picture; tapped, all of it and its bosses')
      // What's left there (its set has a line of its own, below).
      const gear = gearFor(st, profile.cls); q('.left').innerHTML = (gear ? `<p>Suggested gear<b>${gear}</b></p>` : '') + leftLines(tallies(st, found));
      const rep = REPUTATION.on ? repAt(st.zone, sideOf(state.townSeed)) : null; if (rep) q('.left').innerHTML += `<p>${esc(REPS[rep].name)}<b>${STANDINGS[standingWith(state.recent, rep)]}</b></p>`;
      q('.toarms').hidden = !one;
      const got = set === null ? null : setGot(set);
      q('.setline').hidden = !got || face === 'all' || face === 'lore' || face === 'arms'; q('.setline').innerHTML = got ? `${got.name}<span>${got.n}</span>` : '';
      // His tokens of the set, and what they buy (Steve 2026-12-24: "Trade X tokens for a set piece. So always progressing").
      const has = state.recent.tokens?.[set ?? -1] ?? 0, price = RIFT_LOOT.price, go = q<HTMLButtonElement>('.go');
      q('.tokens').hidden = set === null || face === 'all' || face === 'lore' || face === 'arms'; q('.tokens span').innerHTML = `${TOKEN}Tokens <b>${has} / ${price}</b>`; q('.tokens button').textContent = one ? 'Set pieces' : 'Back';
      const mine = heldRift(state, st.id); go.hidden = !one; go.disabled = !ok && !mine; go.textContent = mine ? 'Continue' : ok ? 'Enter' : stepLock(at);
      q('.back').hidden = face === 'pieces' || face === 'all'; q('.again').hidden = !one || !mine;
      if (r && !r.home) q('.deep').hidden = q('.in').hidden = face !== 'all'; // (on its own page, Enter goes on with it)
      list.hidden = one; list.classList.toggle('road', face === 'all'); list.scrollTop = 0; list.innerHTML = '';
      if (face === 'all') {
        const is = listed(), near = is.find(i => i >= at) ?? is[is.length - 1];
        list.innerHTML = is.length ? `<div class="zones">${is.map(i => { const o = ROAD[i]; return `<button class="zone${open(o) ? '' : ' low'}" data-at="${i}">${zoneIcon(o.zone)}<span class="zt"><b>${esc(BIOME_LABEL[o.zone])}</b><span>${under(o)}${full.has(o.id) ? ' · Completed' : ''}</span></span></button>`; }).join('')}</div>` : '<p class="none">Nothing left to do.</p>';
        for (const b of list.querySelectorAll<HTMLElement>('[data-at]')) b.addEventListener('click', () => { at = +b.dataset.at!; face = 'dungeon'; sfx.pick(); show(); });
        requestAnimationFrame(() => list.querySelector(`[data-at="${near}"]`)?.scrollIntoView({ block: 'center' }));
      } else if (face === 'lore') list.innerHTML = canRead(st.zone) ? loreOf(st.zone) : `<p class="loreshut"><i class="lock" aria-label="Locked"></i>${esc(stepLock(at))}</p>`;
      else if (face === 'arms') {
        // Boss by boss, the last one's too (Steve 2026-12-29: "show sub boss loot as well as main boss loot"): their own gear your class can use, only to
        // look at (never counted, nor part of Completed, Steve 2026-12-28). What you tap opens under its own boss.
        // (The rare elites who roam it and its ordinary mobs after them; set pieces first, by who leaves them: Steve 2026-12-29, setDrops.ts.)
        const last = guardianIn(st.zone), items: Item[] = [], all = dropsAt(st, profile.cls, sideOf(state.townSeed), shotOf(profile));
        const cell = (it: Item, had: boolean) => { items.push(it); return `<button class="rw" data-arm="${it.id}" aria-label="${esc(it.name)}">${itemIcon(it, 38)}${had ? '<i class="up">✓</i>' : ''}</button>`; };
        const group = (who: string, html: string) => `<section class="drops"><h3>${who}</h3>${html}</section>`, any = st.set === null ? 'A random rare or epic' : 'A random epic';
        const others = all.filter(l => l.as === 'boss' && l.who !== last && !l.arms.length && !l.pieces.length);
        list.innerHTML = all.filter(l => !others.includes(l)).map(l => {
          const cells = [...l.pieces.map(d => cell(epicItem(profile.cls, d.kind, items.length, d.set), gotPiece(d.kind, d.set))), ...l.arms.map(a => cell(bossItem(a, profile.cls, items.length, st), !!state.recent.arms?.includes(armKey(a))))].join('');
          return group(esc(l.as === 'boss' ? ENEMY_NAMES[l.who as EnemyType] : l.as === 'rare' ? l.who : 'Other enemies'), (cells ? `<div class="rewards">${cells}</div>` : '')
            + (l.as === 'boss' && !l.arms.length ? `<p>${any}</p>` : '') + (l.who === last && got ? `<p>${got.name} token</p>` : ''));
        }).join('') + (others.length ? group(any, `<p>${others.map(l => esc(ENEMY_NAMES[l.who as EnemyType])).join(', ')}</p>`) : '');
        const info = document.createElement('div'); info.className = 'rwinfo';
        for (const b of list.querySelectorAll<HTMLElement>('[data-arm]')) b.addEventListener('click', () => {
          const it = items[+b.dataset.arm!]; sfx.pick();
          list.querySelectorAll('.rw').forEach(o => o.classList.toggle('sel', o === b));
          info.innerHTML = itemCard(it) + versus(it); b.parentElement!.after(info); info.scrollIntoView({ block: 'nearest' });
        });
      } else if (face === 'pieces' && set !== null) {
        const kinds = Object.keys(SETS[set][profile.cls].pieces) as ItemKind[], full = profile.bag.length >= bagSize(profile);
        list.innerHTML = `<div class="rewards">${kinds.map(k => { const it = epicItem(profile.cls, k, 0, set); return `<button class="rw" data-piece="${k}" aria-label="${esc(it.name)}">${itemIcon(it, 38)}${gotPiece(k, set) ? '<i class="up">✓</i>' : ''}</button>`; }).join('')}</div><div class="rwinfo"></div><div class="foot"><button class="ok trade" disabled>${full ? 'Bag full' : `Trade ${price} tokens`}</button></div>`;
        let kind: ItemKind | null = null;
        for (const b of list.querySelectorAll<HTMLElement>('[data-piece]')) b.addEventListener('click', () => {
          kind = b.dataset.piece as ItemKind; const it = epicItem(profile.cls, kind, 0, set); sfx.pick();
          list.querySelectorAll('.rw').forEach(o => o.classList.toggle('sel', o === b)); list.querySelector('.rwinfo')!.innerHTML = leftBy(set, kind) + itemCard(it) + versus(it);
          list.querySelector<HTMLButtonElement>('.trade')!.disabled = full || has < price;
        });
        list.querySelector('.trade')!.addEventListener('click', () => { if (kind) { pendingTrade = { set, kind }; closeQuest(); } });
      }
    };
    show();
    questCard.hidden = false; cardAt = performance.now();
    q('.x').addEventListener('click', closeQuest);
    questCard.querySelector('.in')?.addEventListener('click', () => { pendingRift = 'in'; closeQuest(); });
    const go = (how: { id: string; reset?: true }) => { profile.stoneLast = ROAD[at].id; saveProfile(profile); pendingRift = how; closeQuest(); };
    q('.go').addEventListener('click', () => go({ id: ROAD[at].id }));
    q('.again').addEventListener('click', () => go({ id: ROAD[at].id, reset: true }));
    q('.tokens button').addEventListener('click', () => { face = face === 'pieces' ? 'dungeon' : 'pieces'; show(); });
    q('.toarms').addEventListener('click', () => { face = 'arms'; sfx.pick(); show(); });
    q('.tolore').addEventListener('click', () => { face = 'lore'; sfx.pick(); show(); });
    q('.back').addEventListener('click', () => { face = face === 'dungeon' ? 'all' : 'dungeon'; show(); });
    const filters = q('.sfilter button'), menu = q('.sfilter .menu'), fold = (shut: boolean) => { menu.hidden = shut; filters.setAttribute('aria-expanded', `${!shut}`); };
    filters.addEventListener('click', () => fold(!menu.hidden));
    q('.stone').addEventListener('click', e => { if (!menu.hidden && !(e.target as HTMLElement).closest('.sfilter')) { fold(true); e.stopPropagation(); } }, true); // (a tap outside only shuts it)
    questCard.querySelectorAll<HTMLInputElement>('[data-filt]').forEach(c => c.addEventListener('change', () => { stoneFilter[c.dataset.filt as keyof typeof stoneFilter] = c.checked; sfx.pick(); show(); }));
    questCard.querySelectorAll<HTMLElement>('[data-page]').forEach(b => b.addEventListener('click', () => { at = beside(+b.dataset.page!) ?? at; if (face === 'arms' || ROAD[at].set === null && face === 'pieces') face = 'dungeon'; show(); }));
    sfx.talk();
  };
  /** The portal home, in a dungeon once its boss is down. */
  const placeRift = () => { const r = state.rift; view.rift.set(r?.on && r.home ? r.home : null); };
  /** Quit: logging out, as WoW's, to the character select (the pause menu's). */
  const logOut = () => { inRun = false; turns.clear(); charFrom = 'home'; keepRun(); absorb(profile, state); void pushNow(); live = false; atHome(true); title(); };
  /** The city's blacksmith (transmog), if you're in the city. */
  const smithy = () => { const z = zone(state.worldSeed); return z.kind === 'town' && z.town ? z.town.pieces.find(q => q.kind.startsWith('t_blacksmith_')) ?? null : null; };
  /** Where you can sell (Steve, 2026-12-17: items are sold at a shop, not from the menu): the market, the only place
   *  (Steve 2026-12-18; the city and every settlement has one). */
  const stone = () => zone(state.worldSeed).town?.pieces.find(q => q.kind === 't_meeting_stone') ?? null;
  const library = () => zone(state.worldSeed).town?.pieces.find(q => q.kind.startsWith('t_library_')) ?? null;
  const merchant = () => zone(state.worldSeed).town?.pieces.find(q => q.kind.startsWith('t_market_')) ?? null;
  /** Whether the merchant has anything for you: something in your bag to sell, and in a city the next bag, affordable at your level, or a first mount, then a first swift one, once you can ride it. */
  const noMount = () => !!profile.rides && !profile.mounts?.some(id => canRide(profile, id));
  const inCity = () => hereKind(state) === 'town'; // (only a city's market sells anything: Steve 2026-12-28, "Settlement markets are only to sell to")
  /** Where your own people's mounts are sold. */
  const ownStall = () => Object.values(RACE_MOUNTS).find(m => m.race === raceOf(profile))!.city;
  const shopWorthIt = () => { const nb = nextBag(profile); return profile.bag.length > 0 || inCity() && ((!!nb && profile.level >= nb.level && (profile.gold ?? 0) >= nb.price)
    || cityOf(state.townSeed) === ownStall() && ((noMount() && (profile.gold ?? 0) >= MONEY.mount) || (!!profile.swiftRides && !profile.mounts?.some(id => mountDef(id).swift) && (profile.gold ?? 0) >= MONEY.swiftMount))); };
  /** The merchant (Steve, 2026-12-18): your money, then, in a city, its tabs, Sell (opened first: by far the more used; Mounts while you've riding and no mount), Bags and,
   *  once you've learnt riding, Mounts, with only those you've the riding for (Steve 2026-12-24).
   *  Sell: your bag, tap an item to see it and what it fetches, then Sell; Sell junk (full width, no "Are you sure?",
   *  it shows what it all fetches: everything that isn't an upgrade). Buy: the next bag for sale (BAG), once your level's up to it. */
  let shopTab: 'sell' | 'buy' | 'mounts' = 'sell';
  const shopScreen = (refresh = false) => {
    statsBtn.classList.add('hidden');
    const city = inCity(); if (!refresh) shopTab = city && noMount() ? 'mounts' : 'sell';
    const nb = nextBag(profile), junk = junkOf(profile), all = junk.reduce((t, it) => t + sellPrice(it), 0);
    const tab = (k: typeof shopTab, n: string) => `<button class="${shopTab === k ? 'on' : 'alt'}" data-tab="${k}">${n}</button>`;
    const sellTab = `<h2>Inventory <small>${profile.bag.length} / ${bagSize(profile)}</small></h2>${profile.bag.length ? '<small class="hint">Tap an item to sell it.</small>' : ''}
      ${profile.bag.length ? `<div class="grid">${profile.bag.map(it => { const c = compare(profile, it);
        return `<button class="cell" data-sell="${it.id}" aria-label="${esc(it.name)}">${itemIcon(it, 52)}${stackNo(it)}${c === 'same' ? '' : `<i class="${c}">${c === 'up' ? '▲' : c === 'no' ? '✕' : '▼'}</i>`}</button>`; }).join('')}</div>`
        : '<small class="hint">Your bag is empty.</small>'}
      <button id="sellall" class="alt wide" ${junk.length ? '' : 'disabled'}>Sell junk${junk.length ? ` <small>${money(all)}</small>` : ''}</button>`;
    const buyTab = `${nb ? `<div class="buyrow${profile.level < nb.level ? ' dim' : ''}"><span class="bi">${bagImg((profile.bags ?? 0) + 1)}</span><span class="bt"><b>${nb.name}</b><small>${bagSize(profile) + nb.slots} slots, up from ${bagSize(profile)} · ${profile.level < nb.level ? `from level ${nb.level}` : money(nb.price, profile.gold ?? 0)}</small></span><button id="buybag" ${profile.level >= nb.level && (profile.gold ?? 0) >= nb.price ? '' : 'disabled'}>Buy</button></div>` : '<small class="hint">You have every bag.</small>'}`;
    const stall = soldIn(cityOf(state.townSeed), profile).filter(id => canRide(profile, id) && !profile.mounts?.includes(id)), forSale = stall.filter(id => wouldSell(profile, id, state.recent));
    const later = [...new Set(stall.filter(id => !forSale.includes(id)).map(id => standingFor(id, state.recent)))].map(need => `<h3 class="mounthead"><small>${esc(need)}</small></h3><div class="comps">${inSorts(stall.filter(id => !forSale.includes(id) && standingFor(id, state.recent) === need)).map(mountTile).join('')}</div>`).join('');
    const mountsTab = `<div class="stall">${forSale.length ? mountGrids(forSale, swift => ` · ${money(swift ? MONEY.swiftMount : MONEY.mount, profile.gold ?? 0)} each`) : later ? '' : `<small class="hint">${noMount() ? `Your people\u2019s mounts are sold in ${CITY_LABEL[ownStall()]}.` : 'None sold here that you haven\u2019t.'}</small>`}${later}</div>`;
    show(`<button id="shclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Merchant</h1>
      <div class="purse">${money(profile.gold ?? 0)}</div>
      ${city ? `<div class="tabs shoptabs" style="grid-template-columns: repeat(${profile.rides ? 3 : 2}, 1fr)">${tab('sell', 'Sell')}${tab('buy', 'Bags')}${profile.rides ? tab('mounts', 'Mounts') : ''}</div>` : ''}
      ${shopTab === 'sell' ? sellTab : shopTab === 'buy' ? buyTab : mountsTab}
      <button id="back">Back</button>`, true, refresh);
    overlay.querySelectorAll<HTMLElement>('[data-tab]').forEach(el => el.addEventListener('click', () => { shopTab = el.dataset.tab as typeof shopTab; shopScreen(true); }));
    overlay.querySelectorAll<HTMLElement>('[data-sell]').forEach(el => el.addEventListener('click', () => {
      const id = Number(el.dataset.sell), it = profile.bag.find(i => i.id === id);
      if (!it) return;
      const box = tip(el, `${itemCard(it, true)}<button class="tsell">Sell</button>`);
      box.querySelector('.tsell')!.addEventListener('click', () => { if (sell(profile, id)) sfx.sell(); shopScreen(true); });
    }));
    $('buybag')?.addEventListener('click', () => {
      if (!nb || profile.level < nb.level || !spend(profile, nb.price)) return;
      profile.bags = (profile.bags ?? 0) + 1; saveProfile(profile); sfx.sell();
      // Each bag is an achievement of its own (Steve, 2026-12-18), its banner in place of the bag's.
      const got = checkAchievements(profile.level, profile);
      if (got.length) { got.forEach(achieved); saveStats(); } else showBanner(nb.name, `${bagSize(profile)} slots, up from ${bagSize(profile) - nb.slots}`);
      shopScreen(true);
    });
    wireMounts(() => shopScreen(true), true);
    // Sell junk (Steve, 2026-12-20): everything but the upgrades goes, straight away (Steve, 2026-12-18: no "Are you sure?").
    $('sellall')?.addEventListener('click', () => { if (sellJunk(profile)) sfx.sell(); shopScreen(true); });
    $('shclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => { overlay.classList.remove('on', 'page'); paused = false; last = performance.now(); setTimeout(keepRun, 0); });
  };
  /** Training (Steve, 2026-12-17): the class's trainer teaches each ability past level 1 once your level's up to it, for
   *  coins (MONEY.train), and riding: Apprentice's from MOUNT_LEVEL, Journeyman's, for the swift mounts, from SWIFT_LEVEL (ridingPrice; a class's with a mount of its own, priced as an ability); talents are learnt here too. */
  const applyTraining = () => { state.trained = [...(profile.trained ?? [])]; state.skills = [...(profile.skills ?? [])]; state.ranks = { ...profile.ranks }; state.rides = mounted(profile); state.mount = profile.mount; state.mounts = [...(profile.mounts ?? [])]; prev = state; };
  /** The trainer's filter (Steve, 2026-12-18), as WoW's: a drop-down of three ticks, what's ready to train (on at
   *  first), what's still above your level (red) and what you know already (grey). Kept while the game's open. */
  const trainFilter = { avail: true, unavail: true, known: false };
  let trainFilterOpen = false;
  /** Whether the trainer has anything for you: an ability (or riding) your level's up to and you can afford, or a talent point to spend. */
  /** One of a new character's first skills (to level 6) is waiting, and there's the money for it: the Hearthstone glows till it's bought (Steve
   *  2026-12-23: a third move within minutes). */
  const firstSkill = () => !!state.bounty && newMove(state) && toTrain({ ...profile, level: state.level }).some(id => !profile.trained?.includes(id) && trainPrice(id) <= (profile.gold ?? 0));
  const trainWorthIt = () => freePoints() > 0 || canTrain(profile);
  /** What your trainer has for you, as the flight master's list says it under your capital (Steve 2026-12-27); nothing, ''. */
  const learnLine = () => {
    const moves = canTrain(profile), points = freePoints() > 0;
    return moves && points ? 'Abilities and talent points available' : moves ? 'Abilities available' : points ? 'Talent points available' : '';
  };
  /** Press and hold `el` (TRAIN_HOLD ms, hardly moving): `fn`. */
  const holdRow = (el: HTMLElement, fn: (e: PointerEvent) => void) => {
    let timer = 0, x = 0, y = 0;
    const stop = () => { clearTimeout(timer); timer = 0; };
    el.addEventListener('pointerdown', e => { stop(); x = e.clientX; y = e.clientY; timer = window.setTimeout(() => { timer = 0; try { navigator.vibrate?.(8); } catch { /* none */ } fn(e); }, TRAIN_HOLD); });
    el.addEventListener('pointermove', e => { if (Math.hypot(e.clientX - x, e.clientY - y) > 10) stop(); });
    for (const k of ['pointerup', 'pointercancel', 'pointerleave'] as const) el.addEventListener(k, stop);
    el.addEventListener('contextmenu', e => e.preventDefault());
  };
  const trainerScreen = (refresh = false) => {
    statsBtn.classList.add('hidden');
    const gold = profile.gold ?? 0, f = trainFilter, fresh = profile.level < TALENT_LEVEL; // (no talents yet: what there is to learn comes first)
    const all = TRAINED(profile.cls).sort((a, b) => ABILITIES[a].level - ABILITIES[b].level);
    // Each ability: its next rank (a new one: rank 1), ready or above your level, and the rank you have, as WoW's (Steve 2026-12-18).
    type Row = { icon: string; name: string; rank?: string; n: number; level: number; price: number; id: string; st: 'avail' | 'unavail' | 'known' };
    const weapon = mods(state).weapon, rows: Row[] = [];
    for (const id of all) {
      const have = rankOf(profile, id), levels = rankLevels(id), many = levels.length > 1, at = levels[have], icon = iconFor(id, weapon);
      if (at !== undefined) rows.push({ icon, name: NAMES[id], rank: many ? `Rank ${have + 1}` : undefined, n: have + 1, level: at, price: trainPrice(id, have + 1), id, st: at <= profile.level ? 'avail' : 'unavail' });
      if (have) rows.push({ icon, name: NAMES[id], rank: many ? `Rank ${have}` : undefined, n: have, level: levels[have - 1], price: 0, id, st: 'known' });
    }
    // The fighting styles, slot and demons (Steve 2026-12-21: "nothing auto acquired"), as Riding: one rank each.
    for (const k of skillsFor(profile.cls)) rows.push({ ...skillLook(k.id), n: 1, level: k.level, price: skillPrice(k.level), id: `sk-${k.id}`, st: profile.skills?.includes(k.id) ? 'known' : k.level <= profile.level ? 'avail' : 'unavail' });
    for (const swift of profile.rides ? [false, true] : [false]) {
      const own = classMount(profile, swift), level = ridingLevel(swift);
      rows.push({ icon: own ? mountIcon(own) : gameIcon('riding'), name: ridingName(swift), n: 1, level, price: ridingPrice(profile, swift), id: swift ? 'swiftriding' : 'riding', st: (swift ? profile.swiftRides : profile.rides) ? 'known' : profile.level >= level ? 'avail' : 'unavail' });
    }
    const order = { avail: 0, unavail: 1, known: 2 };
    const shown = rows.filter(r => f[r.st]).sort((a, b) => order[a.st] - order[b.st] || a.level - b.level);
    const ready = trainable(profile), buys = skillsToBuy(profile), rides = [false, true].filter(swift => classMount(profile, swift) && canLearnRiding(profile, swift)), readyCost = rides.reduce((t, swift) => t + ridingPrice(profile, swift), 0) + ready.reduce((t, r) => t + trainPrice(r.id, r.rank), 0) + buys.reduce((t, k) => t + skillPrice(k.level), 0);
    // What each does (Steve 2026-12-18: "when purchasing an ability it needs to say what it does, and for an upgrade
    // show what extra it does compared to the previous rank, like gear comparisons do"): a new one's line, a new rank's
    // gain over the one before in green; tap the row for the whole tooltip.
    const classRide = (id: string) => id === 'riding' || id === 'swiftriding' ? classMount(profile, id === 'swiftriding') : undefined;
    const does = (r: Row) => classRide(r.id) ? `+${pc(r.id === 'swiftriding' ? MOUNT.swift : MOUNT.speed)} speed` : r.id === 'riding' ? `Mounts, +${pc(MOUNT.speed)} speed: sold in the cities` : r.id === 'swiftriding' ? `Swift mounts, +${pc(MOUNT.swift)} speed: sold in the cities` : r.id.startsWith('sk-') ? skillLook(r.id.slice(3)).line
      : r.st !== 'known' && r.n > 1 ? upLine(r.id as AbilityId, r.n)
      : `${LEARN_LINE[r.id] ?? ''}${(d => d ? ` · ${dmgText(d, r.id as AbilityId)}` : '')(abilityFigure(state, r.id as AbilityId, r.n))}`;
    const upLine = (id: AbilityId, n: number) => {
      const a = abilityFigure(state, id, n - 1), b = abilityFigure(state, id, n);
      const more = [a && b ? `+${b.amount - a.amount} damage` : `+${Math.round(rankGain(id, n) * 100)}% damage`, ...rankExtras(id, n)].join(', ');
      return `<span class="plus">${more}</span>${a && b ? ` <span class="nb">(${a.amount} → ${b.amount})</span>` : ''}`;
    };
    const row = (r: Row) => `<div class="buyrow ${r.st}" data-row="${r.id}:${r.n}:${r.st}"><span class="bi">${r.icon}</span><span class="bt"><b>${r.name}${stacksBadge(r.id)}</b><small>${r.rank ? `${r.rank} · ` : ''}${`Level ${r.level}`}${r.st === 'known' ? '' : ` · ${money(r.price, gold)}`}</small>${r.st === 'unavail' ? '' : `<small class="does">${does(r)}</small>`}</span>${
      r.st === 'known' ? '<i class="knownmark">Known</i>' : `<button data-train="${r.id}" ${r.st === 'avail' && gold >= r.price ? '' : 'disabled'}>Train</button>`}</div>`;
    const tick = (k: keyof typeof trainFilter, label: string) => `<label class="ftick ${k}"><input type="checkbox" data-filt="${k}" ${f[k] ? 'checked' : ''}><span>${label}</span></label>`;
    show(`<button id="trclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>${esc(hall(profile.cls).name.replace(/^\w/, c => c.toUpperCase()))}</h1>
      ${!fresh && (CLS === 'archer' || CLS === 'warlock') ? `<button id="stable" class="wide alt">${CLS === 'archer' ? 'Stable master' : 'Summon demon'}</button>` : ''}
      ${fresh ? '' : `${canArrange() ? '<button id="skills" class="wide alt">Skill loadout</button>' : ''}
      <button id="talents" class="wide ${freePoints() > 0 ? 'spend' : 'alt'}">Talents${freePoints() > 0 ? ` <small>${freePoints()} point${freePoints() === 1 ? '' : 's'} to spend</small>` : ''}</button>`}
      <div class="purse">${money(gold)}</div>
      <div class="tfilter${trainFilterOpen ? ' open' : ''}"><button id="tfilt" class="alt" aria-expanded="${trainFilterOpen}">Filters <span class="caret">▾</span></button>
        <div class="tfmenu">${tick('avail', 'Available')}${tick('unavail', 'Unavailable')}${tick('known', 'Already known')}</div></div>
      ${ready.length + buys.length + rides.length > 1 ? `<button id="trainall" class="wide" ${ready.some(r => gold >= trainPrice(r.id, r.rank)) || buys.some(k => gold >= skillPrice(k.level)) || rides.some(swift => gold >= ridingPrice(profile, swift)) ? '' : 'disabled'}>Train all <small>${money(readyCost, gold)}</small></button>` : ''}
      ${shown.length ? shown.map(row).join('') : `<p class="hint">${f.avail && !f.unavail && !f.known ? 'Nothing new to learn just now.' : 'Nothing to show.'}</p>`}
      ${fresh && canArrange() ? '<button id="skills" class="wide alt">Skill loadout</button>' : ''}<button id="back">Back</button>`, true, refresh);
    $('tfilt').addEventListener('click', () => { trainFilterOpen = !trainFilterOpen; trainerScreen(true); });
    overlay.querySelectorAll<HTMLInputElement>('[data-filt]').forEach(c => c.addEventListener('change', () => { trainFilter[c.dataset.filt as keyof typeof trainFilter] = c.checked; trainerScreen(true); }));
    const learnt = (id: AbilityId) => { const r = rankOf(profile, id); return rankLevels(id).length > 1 && r > 1 ? `Rank ${r}` : 'Learned'; };
    // Press and hold a row (Steve 2026-12-20: not a tap, so the tap that opened the trainer can't open one): its tooltip,
    // as a held button's, for the rank on the row (a new rank's against the one before), with Train.
    overlay.querySelectorAll<HTMLElement>('[data-row]').forEach(el => holdRow(el, e => {
      if ((e.target as HTMLElement).closest('button')) return;
      const [id, n, st] = el.dataset.row!.split(':'), r = rows.find(x => x.id === id && x.n === +n && x.st === st)!;
      const body = id.startsWith('sk-') ? (l => `<div class="head"><div class="ic">${l.icon}</div><div><h3>${l.name}</h3></div></div><p class="what">${l.line}.</p>`)(skillLook(id.slice(3)))
        : id === 'riding' || id === 'swiftriding'
        ? `<div class="head"><div class="ic">${r.icon}</div><div><h3>${r.name}</h3><small>${classRide(id) ? 'Mount' : 'Skill'}</small></div></div><p class="what">${classRide(id) ? `${pc(id === 'swiftriding' ? MOUNT.swift : MOUNT.speed)} faster than on foot. Run a moment to mount up; fighting or being hurt puts you back on foot.` : id === 'riding' ? `Lets you buy and ride mounts, ${pc(MOUNT.speed)} faster than on foot. Run a moment to mount up; fighting or being hurt puts you back on foot.` : `Lets you buy and ride swift mounts, ${pc(MOUNT.swift)} faster than on foot.`}</p>`
        : abilityTip(id as AbilityId, { rank: +n });
      const box = tip(el, `<div class="abtip">${body}</div>${st === 'known' ? '' : `<button class="ttrain" ${st === 'avail' && gold >= r.price ? '' : 'disabled'}>${st === 'unavail' ? `Requires level ${r.level}` : `Train · ${money(r.price, gold)}`}</button>`}`);
      box.querySelector('.ttrain')?.addEventListener('click', () => { closeTip(); overlay.querySelector<HTMLElement>(`[data-train="${id}"]`)?.click(); });
    }));
    overlay.querySelectorAll<HTMLElement>('[data-train]').forEach(b => b.addEventListener('click', () => {
      const id = b.dataset.train!;
      if (id === 'riding' || id === 'swiftriding') { if (!buyRiding(profile, id === 'swiftriding')) return; showBanner(rows.find(x => x.id === id)!.name, classRide(id) ? 'Run a moment to mount up' : id === 'riding' ? noMount() ? `Mounts are sold in ${CITY_LABEL[ownStall()]}` : 'Run a moment to mount up' : `Swift mounts are sold in ${CITY_LABEL[ownStall()]}`); }
      else if (id.startsWith('sk-')) { if (!buySkill(profile, id.slice(3))) return; showBanner(skillLook(id.slice(3)).name, 'Learned'); }
      else { if (!trainNext(profile, id as AbilityId)) return; showBanner(NAMES[id as AbilityId], learnt(id as AbilityId)); }
      saveProfile(profile); applyTraining(); sfx.learn(); trainerScreen(true);
    }));
    // Train all: every rank ready, lowest level first, as far as the money goes.
    $('trainall')?.addEventListener('click', () => {
      const got: AbilityId[] = [];
      for (let r = trainable(profile)[0]; r && trainNext(profile, r.id); r = trainable(profile)[0]) got.push(r.id);
      const bought: string[] = [];
      for (const k of skillsToBuy(profile)) if (buySkill(profile, k.id)) bought.push(k.id);
      const mounts = [false, true].filter(swift => classMount(profile, swift) && buyRiding(profile, swift)).map(ridingName); // (a class's own: priced as an ability)
      const n = got.length + bought.length + mounts.length;
      if (!n) return;
      showBanner(n > 1 ? 'Training' : got.length ? NAMES[got[0]] : bought.length ? skillLook(bought[0]).name : mounts[0], n > 1 ? `${n} learned` : got.length ? learnt(got[0]) : 'Learned');
      saveProfile(profile); applyTraining(); sfx.learn(); trainerScreen(true);
    });
    $('skills')?.addEventListener('click', () => skillsScreen('trainer'));
    $('stable')?.addEventListener('click', () => stableScreen());
    if (!fresh) $('talents').addEventListener('click', () => talentScreen('trainer'));
    $('trclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => {
      if (unplaced().length) { skillsScreen('leave'); return; } // (a skill learnt with every button taken: offered a place, once)
      overlay.classList.remove('on', 'page'); inRun = false; paused = false; last = performance.now(); setTimeout(keepRun, 0);
    });
  };
  /** Whether the Skill loadout has a use yet: two skills for the slots, to change places (Steve 2026-12-27). */
  const canArrange = () => slotSkillsOf(CLS).filter(knowsNow()).length >= 2;
  /** Learnt, but with every button taken, and not yet offered a place. */
  const unplaced = () => { const l = loadNow(), k = knowsNow(), seen = profile.seenSkills ?? []; return [...slotSkillsOf(CLS), ...BIGS].filter(id => k(id) && id !== l.big && !l.slots.includes(id) && !seen.includes(id)); };
  /** The skills on your buttons (Steve 2026-12-23): the buttons at the top in the game's own arc (Steve 2026-12-27), everything you've
   *  learnt below (Steve 2026-12-25: only what's learnt). Tap two on the arc to change them round, or one there and a skill for it (either first); a builder
   *  goes on the big button. Free, any time you're not fighting. */
  let slotPick = -1, skillPick: AbilityId | null = null;
  const skillsScreen = (from: 'trainer' | 'character' | 'leave', refresh = false) => {
    statsBtn.classList.add('hidden');
    const m = mods(state), knows = knowsNow(), l = loadNow(), set = loadSet(), fresh = unplaced();
    if (!refresh) { slotPick = -1; skillPick = fresh[fresh.length - 1] ?? null; }
    const busy = state.phase === 'fight' && state.enemies.some(e => e.state !== 'idle' && e.state !== 'home' && e.state !== 'dead' && e.state !== 'lying' && e.state !== 'spawn');
    const keep = (n: Loadout) => { profile.seenSkills = [...new Set([...(profile.seenSkills ?? []), l.big, ...l.slots])]; profile.loadouts = { ...profile.loadouts, [set]: { big: n.big, slots: n.slots } }; saveProfile(profile); fitLoadout(); sfx.equip(); slotPick = -1; skillPick = null; skillsScreen(from, true); };
    // (Where the game has them, by `fan`: a box just big enough for the arc and the big button, their rims included, turned round for the left hand.)
    const spots = fan(l.slots), held = [{ ...STRIKE, id: l.big, k: -2 }, ...l.slots.map((id, k) => ({ ...spots[id]!, size: SLOT_SIZE, id, k }))];
    const low = (c: 'x' | 'y') => Math.min(...held.map(h => h[c] - REACH(h.size))), high = (c: 'x' | 'y') => Math.max(...held.map(h => h[c] + REACH(h.size)));
    const asks = (k: number) => k !== slotPick && (k === -2 ? !!skillPick && BIGS.includes(skillPick) : slotPick >= 0 || !!skillPick && !BIGS.includes(skillPick));
    const slot = ({ x, y, size, id, k }: typeof held[number]) => `<button class="skslot${slotPick === k ? ' pick' : ''}${asks(k) ? ' ask' : ''}" data-slot="${k}" style="width:${size}px;height:${size}px;left:${(lefty() ? high('x') - x : x - low('x')) - size / 2}px;top:${high('y') - y - size / 2}px" ${busy ? 'disabled' : ''} aria-label="${NAMES[id]}">${iconFor(id, m.weapon)}</button>`;
    const row = (id: AbilityId) => {
      const on = id === l.big || l.slots.includes(id);
      return `<button class="skrow${on ? ' on' : ''}${skillPick === id ? ' pick' : ''}" data-skill="${id}"><span class="bi">${iconFor(id, m.weapon)}</span><span class="bt"><b>${NAMES[id]}${stacksBadge(id)}</b><small>${LEARN_LINE[id]}</small></span></button>`;
    };
    const byLevel = (a: AbilityId, b: AbilityId) => ABILITIES[a].level - ABILITIES[b].level;
    const bigs = BIGS.filter(knows), list = slotSkillsOf(CLS).filter(knows).sort(byLevel), pops = MY_POPS.filter(knows);
    const part = (name: string, ids: readonly AbilityId[]) => (ids.length ? `<h3 class="skhead">${name}</h3>${ids.map(row).join('')}` : '');
    show(`<button id="skclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>${CLS === 'druid' ? `${styleName('druid', state.style)} loadout` : 'Skill loadout'}</h1>
      <div class="skbar"><div class="skarc" style="width:${high('x') - low('x')}px;height:${high('y') - low('y')}px">${held.map(slot).join('')}</div>
      <p class="hint">${busy ? 'Finish the fight first.' : skillPick ? BIGS.includes(skillPick) ? 'Tap the primary button to put it there.' : `Tap a slot for ${NAMES[skillPick]}.` : slotPick >= 0 ? `Swap ${NAMES[l.slots[slotPick]]} with which?` : 'Tap two to swap. Hold one to read about it.'}</p></div>
      ${part('Primary', bigs)}
      ${part('Secondaries', list)}
      ${part('Procs', pops)}
      <button id="back">Back</button>`, true, refresh);
    if (fresh.length) { profile.seenSkills = [...(profile.seenSkills ?? []), ...fresh]; saveProfile(profile); }
    const put = (id: AbilityId, k: number) => keep(withSkill(l, CLS, id, k));
    overlay.querySelectorAll<HTMLElement>('[data-slot]').forEach(el => { const k = +el.dataset.slot!; let read = false; holdRow(el, () => { read = true; tip(el, `<div class="abtip">${abilityTip(k < 0 ? l.big : l.slots[k])}</div>`); }); el.addEventListener('click', () => {
      if (read) { read = false; return; }
      if (k === -2) { if (skillPick && BIGS.includes(skillPick)) put(skillPick, 0); return; }
      if (skillPick && !BIGS.includes(skillPick)) { put(skillPick, k); return; }
      if (slotPick >= 0 && slotPick !== k) { put(l.slots[slotPick], k); return; }
      skillPick = null; slotPick = slotPick === k ? -1 : k; skillsScreen(from, true);
    }); });
    overlay.querySelectorAll<HTMLElement>('[data-skill]').forEach(el => {
      const id = el.dataset.skill as AbilityId; let held = false;
      holdRow(el, () => { held = true; tip(el, `<div class="abtip">${abilityTip(id)}</div>`); });
      el.addEventListener('click', () => {
        if (held) { held = false; return; }
        if (busy || MY_POPS.includes(id)) return;
        if (slotPick >= 0 && !BIGS.includes(id)) { put(id, slotPick); return; }
        if (BIGS.includes(id) && id !== l.big) { put(id, 0); return; }
        skillPick = skillPick === id ? null : id; slotPick = -1; skillsScreen(from, true);
      });
    });
    $('skclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => { if (from === 'trainer') trainerScreen(); else if (from === 'character') characterScreen('pause'); else { overlay.classList.remove('on', 'page'); inRun = false; paused = false; last = performance.now(); setTimeout(keepRun, 0); } });
  };
  /** Transmog at the blacksmith (Steve, 2026-12-15; class sets only, 2026-12-23): the look of every piece of your sets'
   *  armour you've picked up is kept for good (sold or not); show any of a slot's over what's worn there, or its own.
   *  A row a set, a column a slot. Changes show at once, on the doll and in the game. */
  const wardrobeScreen = (refresh = false) => {
    statsBtn.classList.add('hidden');
    const have = profile.looks?.length ?? 0;
    const pick = (sl: GearSlot, b: SetTier | 'own', it: Item | undefined) => { const on = !!it && !!profile.worn[sl]; // (as WoW, only over something worn)
      return `<button class="slot mogpick${on && (profile.mog?.[sl] ?? 'own') === b ? ' sel' : ''}" data-mog="${sl}" data-b="${b}" ${on ? '' : 'disabled'} aria-label="${it ? esc(it.name) : SLOT_NAMES[sl]}">${it ? itemIcon(it, 44) : slotIcon(sl, 44, isCaster(profile.cls))}</button>`; };
    const row = (name: string, cells: string[]) => `<div class="mogrow"><small>${name}</small><div>${cells.join('')}</div></div>`;
    show(`<button id="waclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>Wardrobe</h1><small class="hint">${have ? "Tap a look to wear it over your gear. Looks are kept, even once the piece is sold." : `Set armour you find can be shown over what you wear. It drops from level ${hasSet(profile.cls, 0) ? EPIC.from : EPIC.level}.`}</small>
      <div class="figure"><canvas class="knight" id="doll3d"></canvas></div>${have ? `<small class="hint">Looks collected: ${have} / ${ARMOUR_SLOTS.length * tiersOf(profile.cls).length}</small>
      <div class="mog">${row('Your gear', ARMOUR_SLOTS.map(sl => pick(sl, 'own', profile.worn[sl])))}${tiersOf(profile.cls).map(tier => { const s = SETS[tier];
        return ARMOUR_SLOTS.some(sl => hasLook(profile, sl, tier)) ? row(esc(s[profile.cls].name), ARMOUR_SLOTS.map(sl => pick(sl, tier, hasLook(profile, sl, tier) ? setLook(sl, tier) : undefined))) : ''; }).join('')}</div>` : ''}
      <button id="back">Back</button>`, true, refresh);
    portrait = new Portrait($('doll3d') as HTMLCanvasElement, figureFor(profile), shownWorn(profile), state.style, profile.cls, profile.look);
    overlay.querySelectorAll<HTMLElement>('[data-mog]').forEach(el => el.addEventListener('click', () => {
      const sl = el.dataset.mog as GearSlot, b = el.dataset.b!;
      profile.mog ??= {};
      if (b === 'own') delete profile.mog[sl]; else profile.mog[sl] = Number(b) as SetTier;
      saveProfile(profile); sfx.equip(); view.dress(shownWorn(profile), state.style); wardrobeScreen(true);
    }));
    $('waclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => { overlay.classList.remove('on', 'page'); paused = false; last = performance.now(); setTimeout(keepRun, 0); });
  };
  /** The stable master (by the archery range, the Hunter's): tame a beast of any family she has slain one of, from
   *  level 10 (Tame Beast). The Warlock's lists only the demons he's unlocked (Steve 2026-12-23). Both open from the
   *  trainer, over Talents. Picking one goes back to the game, where it comes to her side. */
  const stableScreen = () => {
    const demons = profile.cls === 'warlock', lvl = ABILITIES.pet.level;
    const kills = getStats().kills, ready = demons || (profile.level >= lvl && rankOf(profile, 'pet') > 0), untrained = profile.level >= lvl && !ready;
    const slain = (f: PetFamily) => demons || PET_FAMILIES[f].from.some(t => (kills[t] ?? 0) > 0); // (his list has only the demons he holds)
    const mineOf = (f: PetFamily) => profile.pet === f || (demons && f === 'imp' && !(profile.pet && PET_FAMILIES[profile.pet]?.demon && demonHeld(profile, profile.pet))); // (the Warlock's Imp till he summons another)
    show(`<button id="stclose" class="corner right" aria-label="Close">${CLOSE_ICON}</button><h1>${demons ? 'Summon demon' : 'Stable master'}</h1>
      ${demons ? '' : `<small class="hint">${ready ? "Tame any beast you've slain" : untrained ? `Train Tame Beast at the ${hall().name}` : `Tame a beast from level ${lvl}`}</small>`}
      <div class="stable">${(demons ? DEMON_IDS.filter(f => demonHeld(profile, f)) : PET_IDS).map(f => { const d = PET_FAMILIES[f], ok = ready && slain(f), mine = mineOf(f);
        return `<button class="petpick alt${mine ? ' mine' : ''}" data-pet="${f}" ${ok && !mine ? '' : 'disabled'}>${petIcon(f)}<b>${d.name}${mine ? ' <small class="gold">Yours</small>' : ''}</b><small>${ok || mine ? d.trait : `Slay a ${ENEMY_NAMES[d.from[0]]} first`}</small></button>`; }).join('')}</div>
      <button id="back">Back</button>`, true);
    for (const b of overlay.querySelectorAll<HTMLElement>('[data-pet]')) b.addEventListener('click', () => {
      pendingTame = b.dataset.pet as PetFamily; overlay.classList.remove('on', 'page'); inRun = false; paused = false; last = performance.now(); setTimeout(keepRun, 0);
    });
    $('stclose').addEventListener('click', () => $('back').click());
    $('back').addEventListener('click', () => trainerScreen());
  };
  /** Settings' "Load latest version" (Steve 2026-12-19): the world saved, the service worker and its shell cache
   *  dropped, then a reload from the network. The hashed models stay cached (a changed one is a new address anyway). */
  const loadLatest = async () => {
    const b = document.getElementById('supdate'); if (b) b.textContent = 'Loading…';
    keepRun(); void pushNow();
    try {
      for (const r of await navigator.serviceWorker?.getRegistrations() ?? []) await r.unregister();
      for (const k of await caches.keys()) if (k.startsWith('laststand-') && k !== 'laststand-assets') await caches.delete(k);
    } catch { /* (nothing to clear) */ }
    location.replace(`${location.pathname}?fresh=${Date.now()}${location.hash}`); // (a new address: no cached copy of the page can answer it)
  };
  /** Settings: a page for each kind (as WoW's options), each a list of buttons that go round their choices. */
  const settingsScreen = (from: 'home' | 'pause' = 'home') => {
    statsBtn.classList.add('hidden');
    const PAGES: [string, string][] = [['game', 'Gameplay'], ['camera', 'Camera'], ['ui', 'Interface'], ['sound', 'Sound']];
    show(`${topBar('Settings')}<div class="scroll">${PAGES.map(([k, n]) => `<button class="alt" data-page="${k}">${n}</button>`).join('')}<button id="sgfx" class="alt">Graphics</button><button id="sgit" class="alt">Cloud save</button><button id="slog" class="alt">Change log</button><button id="scredits" class="alt">Credits</button><button id="supdate" class="alt">Load latest version</button><button id="back">Back</button><div class="build">Questfall · ${new Date(__BUILT_AT__).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })}</div></div>`);
    for (const el of overlay.querySelectorAll<HTMLElement>('[data-page]')) el.addEventListener('click', () => settingsPage(el.dataset.page as SettingsPage, from));
    $('sgit').addEventListener('click', () => githubScreen(from));
    $('sgfx').addEventListener('click', () => graphicsScreen(from));
    $('slog').addEventListener('click', () => changeLogScreen(from));
    $('scredits').addEventListener('click', () => creditsScreen(from));
    $('supdate').addEventListener('click', () => void loadLatest());
    wireBack(() => (from === 'pause' ? pauseMenu() : title()));
  };
  type SettingsPage = 'game' | 'camera' | 'ui' | 'sound';
  const PAD_KEYS = [['D-pad', 'Move'], ['A', 'Primary, use, loot'], ['B X Y R1', 'Your four slots'], ['R2', 'Pop-up ability'], ['L1', 'Next target'], ['L2', 'Auto-run'], ['Start', 'Pause; hold for the Hearthstone'], ['Select', 'Map; hold for the inventory']];
  const settingsPage = (page: SettingsPage, from: 'home' | 'pause', again = false) => {
    const again_ = () => settingsPage(page, from, true); settingsAgain = again_;
    const TITLE: Record<SettingsPage, string> = { game: 'Gameplay', camera: 'Camera', ui: 'Interface', sound: 'Sound' };
    const body: Record<SettingsPage, string> = {
      game: `<button id="sguide" class="alt">Waypoint arrow: ${guideOn() ? 'On' : 'Off'}</button><button id="sqarrow" class="alt">Quest arrow: ${qArrowOn() ? 'On' : 'Off'}</button><button id="stips" class="alt">Helper tips: ${tipsOn() ? 'On' : 'Off'}</button><button id="shints" class="alt"${tipsOn() && !done.size ? ' disabled' : ''}>${tipsOn() && !done.size ? 'Hints reset' : 'Reset hints'}</button><button id="slefty" class="alt">Left hand mode: ${lefty() ? 'On' : 'Off'}</button>${isTablet(innerWidth, innerHeight) ? '' : `<button id="sflip" class="alt">FlipPad mode: ${{ auto: 'Auto', on: 'On', off: 'Off' }[flipMode()]}</button>`}${flipOn() ? `<div class="row zoom"><button id="fless" class="alt" aria-label="Less room for the pad">−</button><span>Pad height ${Math.round(flipShare() / FLIP.cover * 100)}%</span><button id="fmore" class="alt" aria-label="More room for the pad">+</button></div><button id="sswap" class="alt">A and B: ${flipSwap() ? 'Swapped' : 'Normal'}</button><div class="padkeys">${PAD_KEYS.map(([k, does]) => `<b>${k}</b><span>${does}</span>`).join('')}</div>` : ''}<button id="sgcd" class="alt">Global cooldown: ${gcdOn() ? 'On' : 'Off'}</button>${gcdOn() ? `<button id="sgcdlook" class="alt">Cooldown display: ${GCD_LOOKS[gcdLook()]}</button>` : ''}<button id="srifts" class="alt">Dungeons: ${riftsAny() ? 'All open' : 'As you reach them'}</button>`,
      camera: `${BEHIND_VIEW ? `<button id="scam" class="alt">View: ${cameraMode() === 'behind' ? 'Behind you' : 'From above'}</button>` : ''}<div class="row zoom"><button id="zout" class="alt" aria-label="Zoom out">−</button><span>Zoom ${Math.round(zoomLevel() * 100)}%</span><button id="zin" class="alt" aria-label="Zoom in">+</button></div>`,
      ui: `<button id="smap" class="alt">Mini map: ${mapNorth() ? 'North up' : 'Turns'}</button><button id="sfps" class="alt">Frame rate: ${fpsOn() ? 'Shown' : 'Hidden'}</button><button id="splates" class="alt">Nameplates: ${platesAll() ? 'All enemies' : 'Target only'}</button>`,
      sound: `<button id="ssound" class="alt">Sound: ${isMuted() ? 'Off' : 'On'}</button><button id="smusic" class="alt">Music: ${MUSIC_LEVELS[musicSetting()].name}</button>`,
    };
    show(`${topBar(TITLE[page])}<div class="scroll">${body[page]}<button id="back">Back</button></div>`, false, again);
    const on = (id: string, f: () => void) => document.getElementById(id)?.addEventListener('click', () => { f(); again_(); });
    const zoomBy = (d: number) => { const z = Math.round(Math.min(ZOOM.max, Math.max(ZOOM.min, zoomLevel() + d)) * 10) / 10; localStorage.setItem(zoomKey(), String(z)); view.zoom = 1 / z; };
    on('zin', () => zoomBy(ZOOM.step)); on('zout', () => zoomBy(-ZOOM.step));
    on('smusic', () => setMusicSetting((musicSetting() + 1) % MUSIC_LEVELS.length));
    on('ssound', toggleMute);
    on('sfps', () => { localStorage.setItem(FPS_KEY, fpsOn() ? '0' : '1'); fpsEl.hidden = !fpsOn(); });
    on('splates', () => localStorage.setItem(PLATES_KEY, platesAll() ? 'target' : 'all'));
    on('sguide', () => localStorage.setItem(GUIDE_KEY, guideOn() ? '0' : '1'));
    on('sqarrow', () => localStorage.setItem(QARROW_KEY, qArrowOn() ? '0' : '1'));
    on('sgcd', () => localStorage.setItem(GCD_KEY, gcdOn() ? '0' : '1'));
    on('sgcdlook', () => { const all = Object.keys(GCD_LOOKS) as GcdLook[]; localStorage.setItem(GCD_LOOK_KEY, all[(all.indexOf(gcdLook()) + 1) % all.length]); });
    on('srifts', () => localStorage.setItem(RIFTS_KEY, riftsAny() ? '0' : '1'));
    on('stips', () => localStorage.setItem(TIPS_KEY, tipsOn() ? '0' : '1'));
    on('shints', () => { done.clear(); keepHints(done); movedFor = 0; profile.hints = profile.hints?.filter(h => h !== 'cool' && h !== 'short' && h !== 'run'); saveProfile(profile); localStorage.setItem(TIPS_KEY, '1'); }); // (each shown again as it's next needed, helper tips back on for them)
    on('slefty', () => { localStorage.setItem(LEFTY_KEY, lefty() ? '0' : '1'); placeButtons(); });
    const flipTo = (key: string, v: string) => { localStorage.setItem(key, v); if (folded) fold(false); fitPads(); };
    const coverBy = (d: number) => flipTo(FLIP_COVER_KEY, String(Math.round(Math.min(FLIP.max, Math.max(FLIP.min, flipShare() + d)) * 100) / 100));
    on('sflip', () => flipTo(FLIP_KEY, { auto: 'on', on: 'off', off: 'auto' }[flipMode()])); on('fless', () => coverBy(-FLIP.step)); on('fmore', () => coverBy(FLIP.step)); on('sswap', () => flipTo(FLIP_SWAP_KEY, flipSwap() ? '0' : '1'));
    on('spad', () => { // (Drag → Joystick → Arrows; a tablet has no Drag)
      const m = moveMode(), next: MoveMode = m === 'drag' ? 'pad' : m === 'pad' ? 'arrows' : isTablet(innerWidth, innerHeight) ? 'pad' : 'drag';
      localStorage.setItem(PAD_KEY, next === 'arrows' ? 'arrows' : next === 'pad' ? '1' : '0'); fitPad();
    });
    on('smap', () => localStorage.setItem(MAP_KEY, mapNorth() ? '0' : '1'));
    if (BEHIND_VIEW) on('scam', () => { localStorage.setItem(CAMERA_KEY, cameraMode() === 'behind' ? 'top' : 'behind'); setView(); });
    wireBack(() => settingsScreen(from));
  };
  /** Graphics (gfx.ts): each setting a button that goes round its choices, in effect at once (anti-aliasing from the
   *  next launch); Reset puts them all back. */
  const graphicsScreen = (from: 'home' | 'pause', again = false) => {
    statsBtn.classList.add('hidden');
    const NAMES: Record<keyof Gfx, string> = { shadows: 'Shadows', shadowDist: 'Shadow distance', res: 'Resolution', fps: 'Frame rate cap', cover: 'Ground cover', particles: 'Particles', outline: 'Mob outlines', aa: 'Anti-aliasing' };
    const keys = Object.keys(NAMES) as (keyof Gfx)[];
    const now = (k: keyof Gfx) => (GFX_CHOICES[k] as readonly (readonly [unknown, string])[]).find(c => c[0] === GFX[k])?.[1] ?? '';
    show(`${topBar('Graphics')}<div class="scroll">${keys.map(k => `<button id="g_${k}" class="alt"><span>${NAMES[k]}: ${now(k)}</span></button>`).join('')}
      <small class="hint">Lower settings run cooler and last longer on a phone. Anti-aliasing changes the next time the game starts.</small>
      <button id="greset" class="alt">Reset to defaults</button><button id="back">Back</button></div>`, false, again);
    for (const k of keys) $(`g_${k}`).addEventListener('click', () => {
      const cs = GFX_CHOICES[k] as readonly (readonly [unknown, string])[], i = cs.findIndex(c => c[0] === GFX[k]);
      (GFX as unknown as Record<string, unknown>)[k] = cs[(i + 1) % cs.length][0];
      saveGfx(); view.applyGfx(); graphicsScreen(from, true);
    });
    $('greset').addEventListener('click', () => { Object.assign(GFX, GFX_DEFAULT); saveGfx(); view.applyGfx(); graphicsScreen(from, true); });
    wireBack(() => settingsScreen(from));
  };
  /** Credits: everyone whose work is in the game. */
  const changeLogScreen = (from: 'home' | 'pause') => {
    show(`${topBar('Change log')}<div class="scroll"><div class="changelog">${CHANGE_LOG.map(d => `<h2>${dayName(d.day)}</h2><ul>${d.lines.map(l => `<li>${esc(l)}</li>`).join('')}</ul>`).join('')}</div><button id="back">Back</button></div>`);
    wireBack(() => settingsScreen(from));
  };
  const creditsScreen = (from: 'home' | 'pause') => {
    const who = (title: string, lines: string[]) => `<div class="credit"><h2>${title}</h2>${lines.map(l => `<p>${l}</p>`).join('')}</div>`;
    show(`${topBar('Credits')}<div class="scroll">
      ${who('Models', ['KayKit by Kay Lousberg: Adventurers, Skeletons, Character Animations, Dungeon Remastered, Medieval Hexagon, Forest Nature, Resource Bits, Halloween Bits (CC0)', 'Quaternius: Ultimate Animated Animals, Easy Animated Enemy Pack, Animated Dinosaurs, Universal Animation Library, Pirate Kit, Ultimate Nature Pack, Nature Crops Pack, Fantasy Props MegaKit (CC0)'])}
      ${who('Sound', ['Kenney: Impact Sounds, RPG Audio', 'MedicineStorm: Medieval Weapon Sounds', 'StarNinjas, Almitory, EZduzziteh, qubodup, TinyWorlds, IgnasD, HaelDB, untamedpixels (OpenGameArt, CC0)'])}
      ${who('Music', ['Tsorthan Grove: Shades of a Forest, Moonlit Lullaby for the Lost, Moonlit Clouds, The Forest of No Memory, Lanterns in the Hollowed Forest, Pale Season, Mevalian Winter, Kingdom of Icereach, Sleep & Snow, Shores of Imagination, The Winged Forest, Somber Temple, Temple of Harmony, Crystal Caverns, Eyes in the Shadows, Dark Ambient Drone, Dark Ambient Drone #2, Wastelands, Endless Void, The Chamber of Celestial Peace, Iridescent Deep, Eyes of the Ocean', 'Umplix: Ambience of a Fallen Age, Haunted Memories, Cathedral, Ancient Temple, The Seeing Pool, Dark Castle', 'congusbongus: Cathedral in the Forest, Ancient Caverns', 'SpringySpringo: Ambient/Loading Screen Music Pack', 'Spring Spring: Spring\'s Pastorales, Within the Abandoned Castle', 'The Oracle: Mists in the Elven Lands, Tell us Green Man', 'Wolfgang_: At Home (Orchestral)', 'Holizna: Quiet Village', 'Sen: A Dreamy Forest', '1khaled_khalil1: Among Mountains', 'Eldritch Grim: Lost in the Desert, Hidden Temple', 'NBJDLukasAbsolute: Merchants and Sea Salt', 'A_Thor: Mysterious Winds', 'TAD: Unexplored (Orchestra)', 'SkyleTheFrench: Forbidden Space', 'Synth-thetic: Beyond the Frozen Veil', 'HaelDB: Lost in the Meadows, Evil Temple Ambiance', 'christislord: Chant', 'qubodup: Dark Shrine', 'yd: Factory Ambiance', 'isaiah658: Village Ruins', 'Indieteur: The Plague', 'vitalezzz: The Ancient Legend (OpenGameArt, CC0)'])}
      ${who('Icons', [`game-icons.net by ${[...new Set([...ICON_AUTHORS, ...CREST_AUTHORS])].sort().map(a => a.split('-').map(w => w[0].toUpperCase() + w.slice(1)).join(' ')).join(', ')}, adapted (CC BY 3.0)`])}
      ${who('Fonts', ['Marcellus by Astigmatic, Metamorphous by Sorkin Type, Cinzel by Natanael Gama, Spectral by Production Type, Alegreya Sans by Huerta Tipográfica (SIL Open Font License)'])}
      <button id="back">Back</button></div>`);
    wireBack(() => settingsScreen(from));
  };
  /** Saving to GitHub: link a token (this device only), save now, or load GitHub's copy. */
  const githubScreen = (from: 'home' | 'pause', note = '') => {
    statsBtn.classList.add('hidden');
    const at = lastPushedAt(), when = at ? new Date(at).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) : '';
    const linked = !!getToken();
    show(`${topBar('Cloud save')}<div class="scroll">${linked
      ? `<div class="statlist"><span>Last saved</span><b>${when || '—'}</b></div><button id="gsave">Save now</button><button id="gload" class="alt">Load from GitHub</button><button id="gunlink" class="alt">Unlink</button>`
      : `<input id="gtoken" type="password" placeholder="GitHub token" autocomplete="off"><button id="glink">Link</button>`}
      ${note ? `<small class="hint">${note}</small>` : ''}<button id="back">Back</button></div>`);
    wireBack(() => settingsScreen(from));
    const said: Record<SyncResult, string> = { saved: 'Saved', 'no-token': 'No token', 'bad-token': 'Token refused', failed: 'Couldn\'t reach GitHub' };
    if (!linked) {
      $('glink').addEventListener('click', async () => {
        const tok = ($('gtoken') as HTMLInputElement).value.trim();
        if (!tok) return;
        const ok = await checkToken(tok);
        if (ok !== 'ok') { githubScreen(from, ok === 'bad-token' ? 'Token refused' : ok === 'no-access' ? 'No write access to the repo' : 'Couldn\'t reach GitHub'); return; }
        setToken(tok);
        // GitHub already has a newer save (from another device): offer it rather than overwrite it.
        const remote = await pullBundle().catch(() => null);
        if (remote && isNewer(remote)) { githubScreen(from, 'GitHub has a newer save: Load from GitHub to use it'); return; }
        const r = await pushNow(true); githubScreen(from, said[r]);
      });
      return;
    }
    $('gsave').addEventListener('click', async () => { keepRun(); const r = await pushNow(true); githubScreen(from, said[r]); });
    $('gload').addEventListener('click', async () => {
      if (!confirmLoad) { confirmLoad = true; githubScreen(from, 'Tap again to replace this device\'s save'); return; }
      confirmLoad = false;
      const remote = await pullBundle().catch(() => null);
      if (!remote) { githubScreen(from, 'Nothing saved on GitHub yet'); return; }
      live = false; freezeStats(); applyBundle(remote); location.reload();
    });
    $('gunlink').addEventListener('click', () => { setToken(null); githubScreen(from); });
  };
  let confirmLoad = false;
  /** A character's cog: change their name, race or sex, or delete them (asked again first). */
  const editCharacter = (r: ReturnType<typeof characters>[number], count: number, reload: () => void) => {
    const box = document.createElement('div'); box.className = 'confirm';
    const other: Sex = sexOf(r) === 'he' ? 'she' : 'he';
    const menu = () => {
      box.innerHTML = `<div><h2>${esc(nameOf(r))}</h2><button id="ename" class="alt">Change name</button><button id="erace" class="alt">Change race</button><button id="elook" class="alt">Change appearance</button><button id="esex" class="alt">Change gender</button>${count > 1 ? '<button id="edel" class="danger">Delete character</button>' : ''}<button id="eno" class="alt">Cancel</button></div>`;
      box.querySelector('#eno')!.addEventListener('click', () => box.remove());
      box.querySelector('#ename')!.addEventListener('click', () => { box.remove(); askName(nameOf(r), r.cls, raceOf(r), sexOf(r), name => { if (r.active) { profile.name = name; saveProfile(profile); } else renameCharacter(r.id, name); title(true); }); });
      box.querySelector('#erace')!.addEventListener('click', () => { box.remove(); raceScreen(r.cls, r.race, race => {
        if (race !== r.race) { saveStats(); if (r.active) { if (race === 'human') delete profile.race; else profile.race = race; saveProfile(profile); } else changeRace(r.id, race); freezeStats(); location.reload(); } // (a reload, to load the new race's figure)
        else title(true);
      }); });
      box.querySelector('#elook')!.addEventListener('click', () => { box.remove(); lookScreen(r, look => { saveStats(); if (r.active) { profile.look = look; saveProfile(profile); } else changeLook(r.id, look); reload(); }); });
      box.querySelector('#esex')!.addEventListener('click', () => { saveStats(); if (r.active) { profile.sex = other; saveProfile(profile); } else changeSex(r.id, other); reload(); });
      box.querySelector('#edel')?.addEventListener('click', () => {
        saveStats(); const rows = characters(), gone = losses(rows.map(x => ({ profile: parseProfile(x.character), stats: parseStats(x.stats) })), rows.findIndex(x => x.id === r.id));
        box.innerHTML = `<div><h2>Delete ${esc(nameOf(r))}?</h2>${gone ? `<p>${gone} will go too.</p>` : ''}<button id="cyes" class="danger">Delete</button><button id="cno" class="alt">Cancel</button></div>`;
        box.querySelector('#cno')!.addEventListener('click', menu);
        box.querySelector('#cyes')!.addEventListener('click', () => { saveStats(); deleteCharacter(r.id); reload(); }); // (a reload whoever it was: what they'd found goes from the rest)
      });
    };
    menu(); overlay.appendChild(box);
  };
  /** New character: pick a class (in alphabetical order, Steve 2026-12-15). */
  const classScreen = () => {
    const BLURB: Record<ClassId, string> = Object.fromEntries(CLASSES.map(c => [c, CLASS_UI[c].blurb])) as Record<ClassId, string>;
    const first = untouched(); // (a first-time player: the first screen there is)
    if (first) { document.body.classList.add('menu'); controls.setAutoRun(false); }
    show(`${first ? `<button id="hset" class="corner right" aria-label="Settings">${SETTINGS_ICON}</button><h1 class="dashtitle">Questfall</h1><h2>Choose a class</h2>` : '<h1>New character</h1>'}<div class="classes">${OPEN_CLASSES.filter(c => racesFor(c).length && (!first || canMake(c))).sort((a, b) => CLASS_NAMES[a].localeCompare(CLASS_NAMES[b])).map(c => `<button class="classpick alt${canMake(c) ? '' : ' no'}" data-cls="${c}"${canMake(c) ? '' : ' disabled'}>${gameIcon(`cls_${c}`)}<b>${CLASS_NAMES[c]}</b><small>${canMake(c) ? BLURB[c] : `Reach level ${WAKING.level} with any character`}</small></button>`).join('')}</div>${first ? '' : '<button id="back">Back</button>'}`, !first);
    $(first ? 'hset' : 'back').addEventListener('click', () => first ? settingsScreen() : title());
    for (const el of overlay.querySelectorAll<HTMLElement>('.classpick')) el.addEventListener('click', () => raceScreen(el.dataset.cls as ClassId));
  };
  /** New character, then: a race (looks only). Also a character's cog's Change race: `now` their race, `pick` what to do
   *  with the new one. */
  const raceScreen = (cls: ClassId, now?: RaceId, pick?: (race: RaceId) => void) => {
    const tile = (r: RaceId) => {
      const ok = racesFor(cls).includes(r) || r === now, f = factionOf(r);
      return `<button class="racepick alt ${f}${ok ? '' : ' no'}${r === now ? ' now' : ''}" data-race="${r}"${ok ? '' : ' disabled'}><b>${RACE_NAMES[r]}</b><small>${ok ? RACE_BLURB[r] : `Can't be a ${CLASS_NAMES[cls]}`}</small></button>`;
    };
    const side = (f: Faction) => `<div class="side ${f}"><h2>${gameIcon(`faction_${f}`)}${FACTIONS[f].name}</h2>${FACTIONS[f].races.map(tile).join('')}</div>`;
    // (a column a side; with `HORDE_OPEN` off no sides at all: the open races, two to a row)
    show(`<h1>Choose a race</h1>${HORDE_OPEN ? `<div class="races">${side('alliance')}${side('horde')}</div>` : `<div class="races one">${FACTIONS.alliance.races.map(tile).join('')}</div>`}<button id="back">Back</button>`, true);
    $('back').addEventListener('click', () => pick ? title(true) : classScreen());
    for (const el of overlay.querySelectorAll<HTMLButtonElement>('.racepick:not(.no)')) el.addEventListener('click', () => pick ? pick(el.dataset.race as RaceId) : nameScreen(cls, el.dataset.race as RaceId));
  };
  /** The choices of a look, a row each (what it's called, what's chosen, and an arrow either side), wired up: each press changes `look` and tells `then`. */
  const lookRows = (into: HTMLElement, who: string, look: Look, then: () => void) => {
    const c = choicesOf(who), css = (n: number) => `#${n.toString(16).padStart(6, '0')}`, swatch = (n: number | undefined) => (n === undefined ? '' : `<i style="background:${css(n)}"></i>`);
    const rows: { key: keyof Look; word: string; of: readonly (string | number)[]; shown: (v: string | number) => string }[] = [
      { key: 'skin', word: /^tauren/.test(who) ? 'Fur' : 'Skin', of: c.skins.map((_, i) => i), shown: v => swatch(c.skins[v as number]) },
      { key: 'hair', word: 'Hair', of: c.hairs, shown: v => String(v) },
      { key: 'dye', word: 'Hair colour', of: c.dyes.map((_, i) => i), shown: v => swatch(c.dyes[v as number]) },
      { key: 'face', word: FACE_WORD[who] ?? 'Beard', of: c.faces, shown: v => String(v) },
      { key: 'horns', word: 'Horns', of: c.horns, shown: v => String(v) },
      { key: 'horn', word: 'Horn colour', of: Array.from({ length: c.horn }, (_, i) => i), shown: v => swatch(HORN_COLOURS[v as number][1]) },
    ];
    const live = rows.filter(r => r.of.length), said = (r: typeof rows[number]) => { const v = look[r.key]; return v === undefined ? 'As now' : r.shown(v); };
    into.innerHTML = live.map(r => `<div class="lookrow" data-key="${r.key}"><button class="alt" data-by="-1" aria-label="${r.word}: last">${BACK_ICON}</button><span>${r.word}</span><b>${said(r)}</b><button class="alt" data-by="1" aria-label="${r.word}: next">${BACK_ICON}</button></div>`).join('');
    for (const r of live) { const row = into.querySelector<HTMLElement>(`[data-key="${r.key}"]`)!; for (const b of row.querySelectorAll<HTMLElement>('button')) b.addEventListener('click', () => {
      const i = r.of.indexOf(look[r.key] as never), by = +b.dataset.by!; (look as Record<string, string | number>)[r.key] = r.of[i < 0 ? (by > 0 ? 0 : r.of.length - 1) : (i + by + r.of.length) % r.of.length]; row.querySelector('b')!.innerHTML = said(r); sfx.select(); then();
    }); }
  };
  /** A character's looks changed (their cog): close to, bareheaded, in what they wear. */
  const lookScreen = (r: Row, done: (look: Look) => void) => {
    const p = profileOf(r), race = raceOf(p), sc = RACE_SCENE[race], who = whoOf(race, sexOf(p) === 'she'), look: Look = { ...fitting(p.look, who) }, worn = { ...shownWorn(p), head: undefined };
    show(`<div class="charsel making" style="--cc:${CLASS_COLOUR[p.cls]};--sky:${sc.sky[0]};--hz:${sc.sky[1]}">
      <button id="back" class="corner" aria-label="Back">${BACK_ICON}</button>
      <div class="selstage"><canvas id="selcv"></canvas></div>
      <div class="looks" id="looks"></div>
      <button id="cmake">Save</button></div>`);
    const dais = stage = new CharStage($('selcv') as HTMLCanvasElement, 10), draw = () => dais.show(figureFor(p), worn, restStyle(p), CLASS_COLOUR[p.cls], race, p.cls, undefined, undefined, look);
    dais.setRace(race); lookRows($('looks'), who, look, draw); draw(); dais.close(true);
    $('back').addEventListener('click', () => title(true));
    $('cmake').addEventListener('click', () => done(tidy(look)));
  };
  /** New character, then: man or woman, seen as they'll start out, how they look, and a name (a random one to start from; edit it, or roll another). */
  const nameScreen = (cls: ClassId, race: RaceId) => {
    const sc = RACE_SCENE[race];
    let sex = bornAs(cls), rolled = randomName(cls, race, sex), look: Look = {};
    show(`<div class="charsel making" style="--cc:${CLASS_COLOUR[cls]};--sky:${sc.sky[0]};--hz:${sc.sky[1]}">
      <button id="back" class="corner" aria-label="Back">${BACK_ICON}</button>
      <div class="selstage"><canvas id="selcv"></canvas><div class="selwho"><span>${RACE_NAMES[race]} ${CLASS_NAMES[cls]}</span></div></div>
      <div class="tabs sexes">${(['he', 'she'] as const).map(x => `<button class="alt" data-sex="${x}">${SEX_NAMES[x]}</button>`).join('')}<button id="clook" class="alt" aria-label="Another look">${DICE_ICON}</button></div>
      <div class="looks" id="looks"></div>
      <div class="namerow"><input id="cname" maxlength="${NAME_MAX}" value="${esc(rolled)}" autocomplete="off" spellcheck="false" aria-label="Name"><button id="croll" class="alt" aria-label="Another name">${DICE_ICON}</button></div>
      <button id="cmake">Create</button></div>`);
    const input = $('cname') as HTMLInputElement, dais = stage = new CharStage($('selcv') as HTMLCanvasElement, 40);
    dais.setRace(race);
    const draw = () => { const p = parseProfile(newborn(cls, race, sex)), was = sex; void request([figureFor(p)]).then(() => { if (stage === dais && sex === was) dais.show(figureFor(p), shownWorn(p), restStyle(p), CLASS_COLOUR[cls], race, cls, undefined, undefined, look); }).catch(() => { /* (offline and never fetched: the name can still be given) */ }); };
    const relook = () => { const who = whoOf(race, sex === 'she'); look = randomLook(who, Math.random); lookRows($('looks'), who, look, () => { dais.close(true); draw(); }); draw(); };
    const pick = (to: Sex) => {
      sex = to;
      for (const b of overlay.querySelectorAll<HTMLElement>('[data-sex]')) { const on = b.dataset.sex === sex; b.classList.toggle('on', on); b.classList.toggle('alt', !on); }
      relook();
    };
    const roll = () => { input.value = rolled = randomName(cls, race, sex, input.value); };
    for (const b of overlay.querySelectorAll<HTMLElement>('[data-sex]')) b.addEventListener('click', () => { const own = input.value !== rolled; pick(b.dataset.sex as Sex); if (!own) roll(); }); // (a name typed is kept)
    pick(sex);
    $('clook').addEventListener('click', () => { sfx.select(); dais.close(true); relook(); });
    let from = 0; $('selcv').addEventListener('pointerdown', e => { from = e.clientX; }); $('selcv').addEventListener('click', e => { if (Math.abs(e.clientX - from) < 8) dais.close(!dais.closer); }); // (tapped: close to, or whole)
    $('croll').addEventListener('click', roll);
    $('back').addEventListener('click', () => raceScreen(cls));
    $('cmake').addEventListener('click', () => { /* (Straight into the world: Steve 2026-12-26.) */ session(ENTER_KEY, '1'); show(''); showLoading(...placeOf(cls === 'dreadknight' ? WAKING.zone : RACE_HOME[race], seedFor(0, homeSide(race)))); saveStats(); newCharacter(cls, cleanName(input.value) || randomName(cls, race, sex), race, sex, look); session(PICK_KEY, null); freezeStats(); location.reload(); });
  };
  /** Change a name: a box over the screen, Save or Cancel. */
  const askName = (now: string, cls: ClassId, race: RaceId, sex: Sex, done: (name: string) => void) => {
    const box = document.createElement('div'); box.className = 'confirm';
    box.innerHTML = `<div><h2>Name</h2><div class="namerow"><input id="rname" maxlength="${NAME_MAX}" value="${esc(now)}" autocomplete="off" spellcheck="false" aria-label="Name"><button id="rroll" class="alt" aria-label="Another name">${DICE_ICON}</button></div><button id="rsave">Save</button><button id="rno" class="alt">Cancel</button></div>`;
    overlay.appendChild(box);
    const input = box.querySelector('input')!;
    box.querySelector('#rroll')!.addEventListener('click', () => { input.value = randomName(cls, race, sex, input.value); });
    box.querySelector('#rno')!.addEventListener('click', () => box.remove());
    box.querySelector('#rsave')!.addEventListener('click', () => { const n = cleanName(input.value); box.remove(); if (n) done(n); });
  };
  onSync(() => {});
  for (const c of characters()) noteClass(c.cls, c.level);
  checkAchievements(profile.level, profile, true); // (those already reached by what was counted before: earned quietly)
  const wornTitle = titleFor(profile.title, profile.cls);
  if (wornTitle && !wornTitle.rep && !hasTitle(wornTitle, getStats().earned, {})) delete profile.title; // (one earned by another character, when some were shared)
  view.companionOut = profile.petOut ?? null;
  // A world set aside by the error card's Back to Stormwind is given back once, on the next build (which may have fixed it).
  try {
    const broken = localStorage.getItem('laststand-run-broken'), was = JSON.parse(localStorage.getItem('laststand-crash') ?? 'null') as { build?: string } | null;
    if (broken !== null && was?.build !== __BUILT_AT__) { if (localStorage.getItem('laststand-run') === null) localStorage.setItem('laststand-run', broken); localStorage.removeItem('laststand-run-broken'); }
  } catch { /* storage unavailable */ }
  const saved = fitRun(loadRun());
  let home = false; try { home = sessionStorage.getItem('laststand-home') === '1'; } catch { /* storage unavailable */ }
  // (Enter world as another character: swapped in, the page reloaded, and in they go.)
  const enter = session(ENTER_KEY) === '1'; session(ENTER_KEY, null);
  // Opening the game takes you straight into the world as the character last played (Steve 2026-12-17): back into
  // their run, or a new one from their town. The character select only for a first-time player, or when this session
  // went to it (Change character on the pause menu).
  const played = (!newcomer && activeId() !== null) || profile.level > 1 || profile.xp > 0;
  try { if (enter) enterWorld(); else if (home || !played) title(); else if (saved) resumeRun(saved); else enterWorld(); } catch (err) { crash(err); }
  // The HUD's portrait: redrawn when what he wears or his style changes; tapping it opens the Character screen.
  let faceKey = '';
  const face = new Face($('facecv') as HTMLCanvasElement), gearIcons = new GearIcons({ feet: autoRunCv, hands: useCv });
  if (location.hash.includes('autotest')) (window as unknown as { __gearIcons: unknown }).__gearIcons = gearIcons;
  const refreshFace = () => {
    const k = `${state.style}|${Object.values(profile.worn).map(i => i?.id).join(',')}|${JSON.stringify(profile.mog ?? {})}`;
    if (k !== faceKey) { faceKey = k; face.dressAs(shownWorn(profile), state.style, figureFor(profile), profile.cls, profile.look); gearIcons.dressAs(shownWorn(profile), state.style, figureFor(profile), profile.cls); }
    face.tick(); gearIcons.tick();
  };
  // The target frame, top middle: what you've targeted (its portrait, level coloured by how it compares with yours,
  // its name and health); an elite's framed by a gold dragon, as WoW's (isElite).
  const tface = new TargetFace($('tgtcv') as HTMLCanvasElement);
  const tgtQuest = $('tgtquest'); tgtQuest.innerHTML = gameIcon('strike');
  let tgtKey = '';
  /** Whether it wears an elite's frame: a rare elite, a boss or a named villain anywhere; a boss's escort and a pack's leader
   *  in a dungeon or raid only (Steve 2026-12-24: "The only elites in open zones (not dungeons) should be the rare elites";
   *  "Yes the name quest bosses can be elites"). */
  const isElite = (e: State['enemies'][number]) => !!e.rare || !!e.named || !!e.foe || e.id === state.boss || isBoss(e.type) || isRift(hereKind(state)) && (e.camp === 0 || !!e.lead);
  /** One of the other side's garrison, called after the place he holds. */
  const garrisoned = (e: State['enemies'][number]) => { if (!isGarrison(e.type)) return; const c = campsOf(zone(state.worldSeed)).get(e.camp); return c?.held && guardName(e.type, c.held); };
  const foeName = (e: State['enemies'][number]) => e.rival ? rivalName(e.rival) : e.foe ?? e.rare ?? e.named ?? e.as ?? LOCAL_NAMES[hereKind(state)]?.[e.type] ?? garrisoned(e) ?? ENEMY_NAMES[e.type];
  const drawTarget = (e: State['enemies'][number] | undefined) => {
    targetEl.hidden = !e || state.phase !== 'fight';
    if (targetEl.hidden) tgtDebuffs.clear();
    if (!e) return;
    const shape = shapeOf(e), k = `${e.id}|${shape}`;
    if (k !== tgtKey && enemyReady(shape, coatOf(e), ownName(e), e.foe)) { // (its portrait once its model's in)
      tgtKey = k;
      tface.show(`${shape}|${coatOf(e)}|${e.rival?.seed ?? ''}|${e.foe ?? ownName(e) ?? ''}`, () => enemyFigure(shape, coatOf(e), e.rival, e.level, ownName(e), e.foe), idleClip(shape));
      tgtName.textContent = foeName(e);
      targetEl.classList.toggle('elite', isElite(e));
      targetEl.classList.toggle('rare', !!e.rare || !!e.named); // (a rare elite or a named villain: the dragon in silver, Steve 2026-12-28)
    }
    tgtQuest.hidden = !questMob(state, e); // (one you need for a quest: the quest sword over its portrait's top left, as by its health bar)
    const c = con(e.level, state.level);
    write(tgtLvl, c === 'skull' ? '??' : String(e.level)); tgtLvl.className = `con ${c}`;
    tgtName.className = `${PASSIVE.includes(e.type) ? 'neutral' : e.rival ? 'rival' : `con ${c}`}${foeName(e).length > 13 ? ' long' : ''}`; // (its name in its level's colour, as the level: white in range, green below, red above; yellow for those that leave you be, as WoW's; a rival's always red)
    tgtFill.style.width = `${Math.max(0, e.hp / e.maxHp) * 100}%`; drawBite(tgtBite, biteOf(`${e.id} target`, Math.max(0, e.hp / e.maxHp), performance.now() / 1000));
    write(tgtHp, shownHealth(e.hp, e.maxHp, mightOf(e)).join(' / '));
    // Its debuffs under its health, as over its bar (Rend, Sunder Armor; the Archer's Serpent Sting, Hunter's Mark).
    if (!targetEl.hidden) tgtDebuffs.show(e.id, debuffsOn(e));
    tface.tick();
  };
  /** A raid's fight that isn't one boss (encounters.ts): its bar, once it's begun. */
  const encEl = $('encounter'), encName = encEl.querySelector('b')!, encFill = encEl.querySelector('i')!, encPart = encEl.querySelector('span')!, encSay = encEl.querySelector('small')!;
  const drawEncounter = () => {
    const f = state.fight, on = !!f?.on && state.phase === 'fight';
    if (encEl.hidden === on) encEl.hidden = !on;
    if (!on) return;
    encEl.classList.toggle('heal', f!.boss === 'valithria');
    write(encName, fightName(f!.boss, otherSide(sideOf(state.townSeed)))); write(encPart, `${Math.ceil(f!.hp * 100 - 0.01)}%`);
    write(encSay, f!.frozen && !f!.over ? 'Cannons frozen: take a rocket pack' : f!.over ? (f!.frozen ? `Slay the ${SHIPS[otherSide(sideOf(state.townSeed))].mage}` : 'Take a rocket pack back') : '');
    const to = `scaleX(${f!.hp.toFixed(3)})`; if (encFill.style.transform !== to) encFill.style.transform = to;
  };
  const tgtDebuffs = new DebuffRow($('tdebuffs'), 1.3);
  /** An enemy's debuffs for its row: how many times over each is on (Sunder Armor and its twins), and how long it has left. */
  const debuffsOn = (e: State['enemies'][number]): Debuffed[] => view.debuffsOf(e.id).map(id =>
    ({ id, src: debuffSrc(id), deep: id === 'sunder' || id === 'mark' ? e.stacks ?? 1 : 1, ...debuffTime(state, e, id) }));
  /** A debuff's icon: its move's. */
  const debuffSrc = (base: string) => ABILITY_ICON(ownMove(CLS, base as AbilityId) as AbilityId, mods(state).weapon);
  const debuffIcon = (base: string) => `<img src="${debuffSrc(base)}" alt="">`;
  // A debuff going on (Steve 2026-12-23: "pop up bigger over the affected mob, and do a shake before shrinking and
  // animating down into them"): its icon springs up big over the mob, shakes, then shrinks down into it, and only then
  // takes its place under the plate. Kept cheap for a whole pack: a few elements used again, moved by transforms only.
  type DebuffPop = { el: HTMLElement; ic: HTMLElement; id: number; debuff: string; key: string; on: boolean; dx: number };
  const debuffPops: DebuffPop[] = [];
  const popping = (id: number, debuff: string) => debuffPops.some(o => o.on && o.id === id && o.debuff === debuff);
  const drawDebuffPops = () => {
    const fresh = view.freshDebuffs().filter(f => !popping(f.id, f.debuff)), size = fresh.length > DEBUFF_POP.crowd ? DEBUFF_POP.small : DEBUFF_POP.size;
    let k = 0;
    for (const { id, debuff } of fresh) {
      const at = view.plateAt(id), mid = view.plateAt(id, 0.5);
      if (!at || !mid) continue;
      let o = debuffPops.find(x => !x.on);
      if (!o) {
        if (debuffPops.length >= DEBUFF_POP.most) break;
        const el = document.createElement('div'); el.className = 'dbpop'; el.innerHTML = '<span></span>'; platesEl.append(el);
        debuffPops.push(o = { el, ic: el.firstElementChild as HTMLElement, id, debuff, key: '', on: false, dx: 0 });
      }
      const pop = o, key = `${debuff}|${mods(state).weapon}`;
      pop.dx = debuffPops.filter(x => x.on && x.id === id).length * size; // (two at once on the same mob: side by side)
      pop.id = id; pop.debuff = debuff; pop.on = true;
      if (pop.key !== key) { pop.key = key; pop.ic.innerHTML = debuffIcon(debuff); }
      pop.el.style.setProperty('--s', `${size}px`); pop.el.hidden = false;
      const down = Math.round(mid.y - at.y + DEBUFF_POP.up), to = (y: number, scale: number, turn = 0) => `translateY(${y}px) rotate(${turn}deg) scale(${scale})`;
      const a = pop.ic.animate([
        { transform: to(10, 0.2), opacity: 0, offset: 0, easing: 'ease-out' }, { transform: to(0, 1.25), opacity: 1, offset: 0.14 }, { transform: to(0, 1), offset: 0.22 },
        ...[-13, 12, -10, 8, -5].map((turn, i) => ({ transform: to(0, 1, turn), offset: 0.28 + i * 0.065 })),
        { transform: to(0, 1.1), opacity: 1, offset: 0.62, easing: 'ease-in' }, { transform: to(down, 0.15), opacity: 0.5, offset: 1 },
      ], { duration: DEBUFF_POP.time, delay: DEBUFF_POP.step * k++, fill: 'both' });
      a.onfinish = () => { pop.on = false; pop.el.hidden = true; a.cancel(); };
    }
    for (const o of debuffPops) if (o.on) {
      const at = view.plateAt(o.id);
      o.el.style.visibility = at ? '' : 'hidden';
      if (at) o.el.style.transform = `translate(${Math.round(at.x + o.dx)}px, ${Math.round(at.y - DEBUFF_POP.up)}px)`;
    }
  };
  // Nameplates over enemies' heads, as Classic WoW's (Steve 2026-12-18: "the health plate of the enemies you're
  // targeting, just like WoW"; then, from a WoW clip, every enemy nearby, unless Settings → Interface → Nameplates says
  // target only): its name, a red health bar (yellow for those that leave you be) and its level in a box on the right,
  // where its own little bar was; the quest's sword on a medal on the left for one the quest wants; a
  // caster's spell winding up in a cast bar under it; and its debuffs under that (Steve 2026-12-19). Your target's is lit (gold name, full strength), the others' bars dimmed.
  type Plate = { el: HTMLElement; nm: HTMLElement; fill: HTMLElement; bite: HTMLElement; lv: HTMLElement; q: HTMLElement; cb: HTMLElement; cbFill: HTMLElement; cbName: HTMLElement; db: DebuffRow; who: number; key: string; cast: string };
  const platesEl = $('plates'), plates: Plate[] = [];
  const newPlate = (): Plate => {
    const el = document.createElement('div');
    el.className = 'plate';
    el.innerHTML = `<span class="db"></span><span class="nm"></span><div class="pb"><u class="bite"></u><i></i></div><b class="lv"></b><i class="q">${gameIcon('strike')}</i><div class="cb"><i></i><span></span></div>`;
    platesEl.append(el);
    const q = <T extends HTMLElement>(sel: string) => el.querySelector<T>(sel)!;
    return { el, nm: q('.nm'), fill: q('.pb i'), bite: q('.pb .bite'), lv: q('.lv'), q: q('.q'), cb: q('.cb'), cbFill: q('.cb i'), cbName: q('.cb span'), db: new DebuffRow(q('.db'), 1.4), who: 0, key: '', cast: '' };
  };
  /** Casters whose spell was broken off (the 'interrupted' event), and when (the tick): their cast bar shows
   *  "Interrupted" a moment (PLATES.broken s of game time). */
  const broken = new Map<number, number>();
  let platesAt: { x: number; w: number; t: number; b: number }[] = []; // (where the plates stand on the screen: loot's names keep clear)
  const drawPlates = (tgt: State['enemies'][number] | undefined) => {
    const me = state.player.pos;
    for (const [id, t] of broken) if ((state.tick - t) * TICK > PLATES.broken) broken.delete(id);
    const up = (e: State['enemies'][number]) => e.state !== 'dead' && e.state !== 'lying' && e.state !== 'spawn';
    const near = state.phase !== 'fight' ? [] : state.enemies
      .filter(e => up(e) && !(e.rival?.cls === 'rogue' && e.state === 'idle') && (e === tgt || (platesAll() && Math.hypot(e.pos.x - me.x, e.pos.z - me.z) < PLATES.range)))
      .map(e => ({ e, d: e === tgt ? -1 : Math.hypot(e.pos.x - me.x, e.pos.z - me.z) })).sort((x, y) => x.d - y.d).slice(0, PLATES.most);
    const bare = (e: State['enemies'][number]) => near.length > PLATES.named && e !== tgt && !e.rare && !e.named && !e.lead && !e.rival;
    const shown: { e: State['enemies'][number]; at: { x: number; y: number } }[] = [];
    // Stacked as WoW's: nearest (your target first) where it stands, each further one lifted clear of those placed.
    const placed: { x: number; t: number; b: number }[] = [];
    for (const { e } of near) {
      const at = view.plateAt(e.id);
      if (!at) continue;
      const above = bare(e) ? PLATES.bare : PLATES.above;
      const tall = above + (casting(e) || broken.has(e.id) ? PLATES.cast : PLATES.below) + (view.debuffsOf(e.id).length ? PLATES.debuffs : 0);
      for (let moved = true; moved;) {
        moved = false;
        for (const r of placed) if (Math.abs(r.x - at.x) < PLATES.wide && at.y + tall - above > r.t && at.y - above < r.b) { at.y = r.t - tall + above - 1; moved = true; }
      }
      placed.push({ x: at.x, t: at.y - above, b: at.y + tall - above });
      shown.push({ e, at });
    }
    platesAt = placed.map(r => ({ ...r, w: PLATES.wide }));
    view.setPlated(shown.map(o => o.e.id));
    // (each keeps the plate it had, so its debuffs' shaking and dropping aren't cut short as others come nearer)
    for (const pl of plates) if (!shown.some(o => o.e.id === pl.who)) { pl.who = 0; pl.el.hidden = true; pl.db.clear(); }
    for (const o of shown) {
      let pl = plates.find(p => p.who === o.e.id) ?? plates.find(p => !p.who);
      if (!pl) plates.push(pl = newPlate());
      pl.who = o.e.id; pl.el.hidden = false;
      const { e, at } = o, c = con(e.level, state.level), name = foeName(e), k = `${e.id}|${name}|${e.level}|${c}|${e === tgt}`;
      if (k !== pl.key) {
        pl.key = k; pl.nm.textContent = name;
        pl.lv.className = `lv ${c}`; pl.lv.innerHTML = c === 'skull' ? gameIcon('skull') : String(e.level);
        pl.el.classList.toggle('neutral', PASSIVE.includes(e.type)); pl.el.classList.toggle('rival', !!e.rival);
        pl.el.classList.toggle('elite', !e.rare && !e.named && isElite(e)); pl.el.classList.toggle('rare', !!e.rare || !!e.named);
        pl.el.classList.toggle('tgt', e === tgt);
      }
      pl.nm.hidden = bare(e);
      pl.q.hidden = !questMob(state, e);
      pl.fill.style.width = `${Math.max(0, e.hp / e.maxHp) * 100}%`; drawBite(pl.bite, biteOf(`${e.id}`, Math.max(0, e.hp / e.maxHp), performance.now() / 1000)); // (what a blow took, pale a moment: bite.ts)
      // Its debuffs under it (under its cast bar while it casts), your target's too.
      pl.db.show(e.id, debuffsOn(e).filter(d => !popping(e.id, d.id))); // (one still popping up over it joins them as it lands)
      // Its cast bar: the spell filling as it winds up; "Interrupted" in red when it's broken off.
      const spell = castName(e), cast = casting(e) ? 'on' : broken.has(e.id) ? 'off' : '';
      if (cast !== pl.cast) { pl.cast = cast; pl.cb.className = `cb ${cast}`; pl.el.classList.toggle('casting', !!cast); pl.cbName.textContent = cast === 'off' ? 'Interrupted' : spell ?? ''; }
      if (cast === 'on') pl.cbFill.style.width = `${Math.min(1, Math.max(0, 1 - e.t / e.castT!)) * 100}%`;
      pl.el.style.zIndex = pl.db.ending ? '5' : e === tgt ? '3' : '2'; // (one with a debuff ending over them all)
      pl.el.style.transform = `translate(${Math.round(at.x - 46)}px, ${Math.round(at.y - 4)}px)`;
    }
  };
  // Names over the loot on the ground, in its rarity's colour (Steve 2026-12-23, from an Immortal clip), once it's
  // landed: each lifted clear of the nameplates and of nearer loot's names, sliding there so none jump as mobs move.
  const lootNames = new Map<number, { el: HTMLElement; w: number; lift: number }>();
  const drawLootNames = (dt: number) => {
    const me = state.player.pos, placed = [...platesAt];
    const near = state.phase !== 'fight' || !state.loot.length ? [] : state.loot
      .map(l => ({ l, at: view.lootAt(l.id), d: Math.hypot(l.pos.x - me.x, l.pos.z - me.z) }))
      .filter(o => o.at).sort((a, b) => a.d - b.d).slice(0, LOOT_NAMES.most);
    for (const [id, n] of lootNames) if (!near.some(o => o.l.id === id)) { n.el.remove(); lootNames.delete(id); }
    for (const { l, at } of near) {
      let n = lootNames.get(l.id);
      const fresh = !n;
      if (!n) {
        const el = document.createElement('div');
        el.className = `lootname ${l.item.rarity ?? 'green'}`; el.textContent = l.item.name; platesEl.append(el);
        lootNames.set(l.id, n = { el, w: el.offsetWidth, lift: 0 });
      }
      const x = Math.max(n.w / 2 + 4, Math.min(innerWidth - n.w / 2 - 4, at!.x)); // (all of it on the screen)
      let y = at!.y;
      for (let moved = true; moved;) {
        moved = false;
        for (const r of placed) if (Math.abs(r.x - x) < (r.w + n.w) / 2 + 2 && y > r.t && y - LOOT_NAMES.row < r.b) { y = r.t; moved = true; }
      }
      placed.push({ x, w: n.w, t: y - LOOT_NAMES.row, b: y });
      n.lift = fresh ? at!.y - y : n.lift + (at!.y - y - n.lift) * Math.min(1, dt * LOOT_NAMES.slide);
      n.el.style.transform = `translate(${Math.round(x - n.w / 2)}px, ${Math.round(at!.y - n.lift)}px) translateY(-100%)`;
    }
  };
  $('face').addEventListener('click', () => {
    if (paused || state.phase !== 'fight') return;
    paused = true; keepRun(); void pushNow();
    characterScreen('pause');
  });
  // The bag, above the Hearthstone (Steve, 2026-12-18): the inventory, on a screen of its own.
  const openBag = () => { if (paused || state.phase !== 'fight') return; unlockAudio(); paused = true; keepRun(); void pushNow(); sfx.pick(); bagScreen('pause'); };
  bagBtn.addEventListener('pointerdown', e => e.preventDefault());
  holdTip(bagBtn, () => { const t = profile.bags ?? 0, free = bagSize(profile) - profile.bag.length;
    return `<div class="head"><div class="ic bagic">${bagImg(t)}</div><div><h3>${t ? BAG.bags[t - 1].name : BAG.start}</h3><small>${bagSize(profile)} slot bag</small></div></div>`
      + `<div class="row"><span>${profile.bag.length} / ${bagSize(profile)} used</span><span${free <= 0 ? ' class="nouse"' : ''}>${free} free</span></div>`
      + (nextBag(profile) ? '<p class="what">Bigger bags are sold at city markets.</p>' : ''); },
    openBag);
  pauseBtn.addEventListener('click', () => {
    if (paused) return;
    paused = true;
    keepRun(); void pushNow();
    pauseMenu();
  });
  function resumeGame() { overlay.classList.remove('on', 'page'); inRun = false; charFrom = 'home'; paused = false; last = performance.now(); setTimeout(keepRun, 0); }
  function pauseMenu() {
    const flip = flipOn(), hush = () => `${SPEAKER(isMuted())}${isMuted() ? 'Unmute' : 'Mute'}`; // (FlipPad mode: a button like the rest, at the top, for the D-pad to come to)
    show(`${flip ? '' : `<button id="mute" class="corner" aria-label="${isMuted() ? 'Unmute' : 'Mute'}">${SPEAKER(isMuted())}</button>`}<h1>Paused</h1>
      ${flip ? `<button id="pmute" class="alt">${hush()}</button>` : ''}
      <button id="pstats" class="alt">Settings</button>
      <button id="quit" class="alt">Log out</button>
      <button id="resume">Close</button>`); // (Close at the foot, back to the game, as WoW's Return to Game; Steve 2026-12-17)
    if (flip) $('pmute').addEventListener('click', () => { toggleMute(); $('pmute').innerHTML = hush(); }); else $('mute').addEventListener('click', toggleMute);
    $('pstats').addEventListener('click', () => settingsScreen('pause'));
    $('resume').addEventListener('click', resumeGame);
    // Quit: logging out, as WoW's. Nothing ends: the world's kept just as it is (where he is, his quests) and it's to
    // the character select; Enter world carries on from there (Steve 2026-12-17: no runs).
    $('quit').addEventListener('click', logOut);
  }
  // Pause by itself when the app goes to the background.
  // Leaving the app: everything's saved here and sent to GitHub.
  document.addEventListener('visibilitychange', () => {
    saveStats();
    hushAudio(document.hidden); // (no music playing on in the background)
    if (!document.hidden) {
      void checkVersion();
      if (autoPaused && live && !fighting()) { overlay.classList.remove('on', 'page'); document.body.classList.remove('menu'); inRun = false; charFrom = 'home'; paused = false; last = performance.now(); setTimeout(keepRun, 0); }
      autoPaused = false;
      return;
    }
    if (!paused) { paused = true; autoPaused = true; pauseMenu(); }
    keepRun(); void pushNow();
  });
  /** Back from the background (a phone keeps the old page alive, so it never reloads by itself): if a newer version
   *  has been deployed since, reload into it. The run was saved on the way out and carries on, paused. */
  const checkVersion = async () => {
    if (!import.meta.env.PROD || !location.protocol.startsWith('http')) return;
    try {
      const res = await fetch(`version.txt?t=${Date.now()}`, { cache: 'no-store' });
      const v = res.ok ? (await res.text()).trim() : '';
      if (v && v !== __BUILT_AT__) { if (live) updateReady = true; else { keepRun(); location.reload(); } }
    } catch { /* offline: carry on */ }
  };
  setInterval(() => { if (paused && !document.hidden) void checkVersion(); }, 120000); // (and now and then on a menu)
  setInterval(saveStats, 5000);
  setInterval(() => { if (!paused) keepRun(false); }, 10000);

  // Fallen, as WoW: the run goes on. Release Spirit (a ghost at the nearest graveyard), run back to the corpse and
  // Resurrect by it (the box over the screen's middle, driven by the state each frame).
  const died = () => {
    questCard.hidden = true;
    trackDeath();
    setTimeout(keepRun, 0);
  };

  // Quit: the character's progress is kept (their level, gear and quests handed in), the zone they were in isn't;
  // straight to the character select, no summary (there's no run to sum up).

  let last = performance.now();
  let skipFlight = false;
  let goal: ReturnType<typeof objective> = null, goalAt = 0, goalQuest = '';
  let arrowWay: ReturnType<typeof questWay> = null, arrowAt = 0, arrowKey = '';
  // The frame-rate counter (Settings → Frame rate): frames a second over each half second, and the resolution the
  // adaptive scaling has settled on (a slow phone drops resolution before it drops frames).
  let fpsN = 0, fpsT = performance.now();
  let budget = 0, lastNow = performance.now();
  let mapAt = 0; const MAP_EVERY = 66; // (ms between paintings of the minimap: 15 a second)
  // Where the buttons' foot is, less how tall his frame is (px): asked of the page only when either has changed size (and
  // twice a second, should anything else have moved them), not every frame, which laid the whole page out each time.
  let foot = 0, footAt = -1e9;
  const footSeen = new ResizeObserver(() => { footAt = -1e9; }); footSeen.observe(buttonsEl); footSeen.observe(frames); addEventListener('resize', () => { footAt = -1e9; });
  const framesFoot = () => { const t = performance.now(); if (t - footAt > 500) { footAt = t; foot = buttonsEl.getBoundingClientRect().bottom - frames.offsetHeight; } return foot; };
  const frame = (now: number) => { if (!crashed) try { play(now); } catch (err) { crash(err); } };
  const play = (now: number) => {
    // The frame-rate cap (Settings → Graphics): skip screen refreshes until a frame's worth of time has gone by.
    const gap = 1000 / GFX.fps; budget = Math.min(budget + now - lastNow, gap * 2); lastNow = now;
    if (budget < gap - 2) { requestAnimationFrame(frame); return; }
    budget = Math.max(0, budget - gap);
    if (fpsOn() && ++fpsN && now - fpsT >= 500) { fpsEl.textContent = `${Math.round(fpsN * 1000 / (now - fpsT))} fps · ${view.renderer.getPixelRatio().toFixed(2)}×`; fpsN = 0; fpsT = now; }
    const realDt = Math.min(0.05, (now - last) / 1000);
    last = now;
    let animDt = 0;
    if (!paused) {
      if (hitstop > 0) hitstop -= realDt;
      else {
        const scale = slowmo > 0 ? SLOWMO.scale : 1;
        slowmo = Math.max(0, slowmo - realDt);
        acc += realDt * scale; animDt = realDt * scale;
        if (state.phase === 'fight') { runTime += realDt; trackTime(realDt); }
        while (acc >= TICK) {
          prev = state;
          const inp = toWorld(controls.read());
          if (ghosting() && (movedFor > 0 || inp.move.x || inp.move.z) && movedFor < HINT.moved) movedFor += TICK; // (from their first step: guide)
          inp.bagFull = profile.bag.length >= bagSize(profile); inp.bagRoom = Math.max(0, bagSize(profile) - profile.bag.length); inp.stacks = openStacks(profile); inp.noJunk = profile.leaveTrash; inp.raresGot = raresSlain(); inp.villainsGot = villainsSlain(); inp.slain = getStats().kills; // (gear looted past it stays in the body) // (a quest's reward then lands at your feet, and loot stays on the ground)
          if (pendingAbandon !== null) { inp.abandon = pendingAbandon; pendingAbandon = null; }
          if (pendingTalk !== null) { inp.talk = pendingTalk; inp.pick = pendingPick; pendingTalk = null; pendingPick = 0; }
          if (pendingHearth) { inp.hearth = true; pendingHearth = false; }
          if (pendingRift) { inp.rift = pendingRift; inp.riftAny = riftsAny(); pendingRift = null; }
          if (pendingTrade) { inp.trade = pendingTrade; pendingTrade = null; }
          if (pendingBoard) { inp.board = pendingBoard; inp.boardQuest = pendingBoardQuest; pendingBoard = pendingBoardQuest = null; }
          if (pendingVisit) { inp.visit = pendingVisit; pendingVisit = null; }
          if (pendingFly) { inp.fly = pendingFly; inp.city = pendingCity; pendingFly = pendingCity = null; }
          if (skipFlight && state.player.flight) state.player.flight.d = 1e9; else if (skipFlight && !inp.fly) skipFlight = false; // (#autotest's __fly: each leg done at once)
          if (pendingTame) { inp.tame = pendingTame; pendingTame = null; }
          if (pendingRelease) { inp.release = true; pendingRelease = false; }
          if (pendingRevive) { inp.revive = true; pendingRevive = false; }
          if (pendingLoot) { inp.loot = true; pendingLoot = false; }
          state.wake = cameraMode() === 'behind' ? BEHIND.wake : undefined;
          if (gcdOn()) inp.paced = true;
          const r = step(state, inp);
          state = r.state;
          const by = state.player.pos, was = prev.player.pos;
          straight = state.phase === 'fight' && (inp.move.x || inp.move.z) && !controls.autoMoving ? runOn(straight, inp.move, Math.hypot(by.x - was.x, by.z - was.z) > TICK ? TICK : 0, HINT.sway) : null;
          acc -= TICK;
          if (inp.board && inp.boardQuest) { handedOne(inp.board, r.events.some(e => e.type === 'levelUp')); acc = 0; } // (nothing more goes on behind the card)
          view.impacts(prev, state);
          track(r.events, prev);
          if (r.events.length) achDue = true;
          if (achDue && state.tick % 15 === 0) { achDue = false; for (const a of checkAchievements(state.level, profile)) achieved(a); } // (a long list: gone through four times a second at most)
          // An attack made (an ability, or a swing of auto attack) ends auto-run (Steve 2026-12-18), as stopping to fight does.
          if (controls.autoRun && r.events.some(e => e.type === 'ability' || e.type === 'swing' || (e.type === 'shot' && e.mine))) controls.setAutoRun(false); // (a ranged class's shots too)
          const fx = view.handle(r.events, state);
          if (fx.slowmo) slowmo = SLOWMO.time;
          for (const e of r.events) {
            if (e.type === 'die') died();
            if (e.type === 'xp') { xpLit?.cancel(); xpLit = xpFill.firstElementChild!.animate({ opacity: [1, 1, 0], offset: [0, XP_LIT.hold / (XP_LIT.hold + XP_LIT.fade), 1] }, XP_LIT.hold + XP_LIT.fade); }
            // (Under way with a quest, whatever its kill left: no need of the map's hint, Steve 2026-12-26.)
            if (e.type === 'questItem' || e.type === 'questNode' || e.type === 'kill' && state.enemies.some(m => m.id === e.id && questMob(state, m))) usedBuilding('map');
            if (e.type === 'interrupted') broken.set(e.id, state.tick);
            if (e.type === 'token' || e.type === 'traded') { profile.recent = structuredClone(state.recent); saveProfile(profile); if (e.type === 'token') feed(`<span class="epic">Tier ${TIER_NAMES[e.set]} token</span> ${e.n}`); setTimeout(keepRun, 0); }
            if (e.type === 'coin') { profile.gold = (profile.gold ?? 0) + e.amount; saveProfile(profile); feed(money(e.amount)); }
            if (e.type === 'mats') { feed(matsLine(takeIn(stores, e.got))); if (e.from !== 'quest' && e.from !== 'mob') setTimeout(keepRun, 0); }
            if (e.type === 'pickup') feed(`<span class="${e.item.rarity ?? 'green'}">[${esc(e.item.name)}]</span>`);
            if (e.type === 'ability' && e.id === BIG) did('big');
            if (e.type === 'ability') { pressedUntil[e.id] = performance.now() + PRESS_SHOW_MS; abilityBtn[e.id]?.classList.remove('fresh', 'rankup'); } // (used before its glow has faded: it goes at once)
            if (e.type === 'hurt') { document.body.classList.remove('hurt'); void document.body.offsetWidth; document.body.classList.add('hurt'); }
            if (e.type === 'levelUp') {
              // The ding (ding.ts): its number struck as the light lands, a golden flash over the screen and a moment of slow motion.
              const point = pointsAt(e.level) > pointsAt(e.level - 1); // (a point every level from TALENT_LEVEL)
              showBanner(String(e.level), point ? 'Talent point gained' : firstSkill() ? `New skill at the ${hall().name}` : '', undefined, 'level'); levelUntil = performance.now() + TURN.level;
              document.body.classList.remove('ding', 'landing'); void document.body.offsetWidth; document.body.classList.add('ding', 'landing');
              slowmo = Math.max(slowmo, 0.75); profile.level = state.level; profile.xp = state.xp; saveProfile(profile);
              learnQueue.push(...learnedAt(e.level));
              if (!profile.talentCard && pointsAt(e.level) > 0) { const c = talentsCard(); if (c) learnQueue.push(c); } }
            if (e.type === 'chest') showBanner('Treasure chest', e.item.rarity === 'blue' || e.item.rarity === 'epic' ? `<span class="${e.item.rarity}">${esc(e.item.name)}</span>` : `<span style="color:#3ee03a">${esc(e.item.name)}</span>`);
            if (e.type === 'mountFound') { newMount(e.id); feed(`<span class="epic">[${esc(mountDef(e.id).name)}]</span>`); }
            if (e.type === 'companion') { newCompanion(e.id); feed(`<span class="blue">[${esc(COMPANIONS[e.id].name)}]</span>`); }
            if (e.type === 'rival') { showBanner(esc(rivalName(e.who)), `<span class="nw">Level ${e.level} ${rivalKind(e.who)}<br>${FACTIONS[factionOf(e.who.race)].name}</span>`); sfx.voice(`rival_${e.who.race}`, 'a'); }
            if (e.type === 'honour') { profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(keepRun, 0); if (e.rank) showBanner(e.rank, `<span class="nw">Rank gained<br>${e.kills} Honourable Kill${e.kills === 1 ? '' : 's'}</span>`); else showBanner('Honourable Kill', esc(rivalName(e.who))); sfx.learn(); }
            if (e.type === 'rep') { feed(`<span class="repline">+${e.points.toLocaleString('en-GB')} ${esc(REPS[e.id].name)}</span>`); profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(keepRun, 0); }
            if (e.type === 'standing') { newStanding(e.id, e.standing); profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(keepRun, 0); }
            if (e.type === 'gloat') feed(`${esc(e.who.name)} laughs at you.`);
            if (e.type === 'tamed') { profile.pet = e.family; saveProfile(profile); sfx.voice(PET_FAMILIES[e.family].model, 'a'); showBanner(`${PET_FAMILIES[e.family].name} ${PET_FAMILIES[e.family].demon ? 'bound' : 'tamed'}`, PET_FAMILIES[e.family].trait); setTimeout(keepRun, 0); }
            if (e.type === 'release') { sfx.release(); setTimeout(keepRun, 0); }
            if (e.type === 'revive') { did('body'); sfx.revive(); showBanner('Resurrected'); setTimeout(keepRun, 0); }
            if (e.type === 'petDown') showBanner('Your pet has fallen', 'It gets up once the fight is over');
            if (e.type === 'questDone' && e.id === 'trainer') setTimeout(() => { if (!paused) { paused = true; sfx.talk(); inRun = true; trainerScreen(); } }, 900); // (then straight on to training)
            if (e.type === 'questDone') {
              did('handIn'); did('back');
              profile.recent = structuredClone(state.recent); saveProfile(profile); // (the quests handed in per zone, kept with the character)
              setTimeout(() => { keepRun(); void pushNow(); }, 0); // (once this tick's state is in)
              if (e.coin) { profile.gold = (profile.gold ?? 0) + e.coin; saveProfile(profile); } // (its coins: MONEY.quest)
              if (!state.bounty) showBanner('Quest complete', `+${e.xp} XP${e.coin ? ` · ${money(e.coin)}` : ''}`);
              else { const paid = r.events.filter(x => x.type === 'questDone'); if (paid[paid.length - 1] === e && !r.events.some(x => x.type === 'levelUp')) showBanner(paid.length > 1 ? `${paid.length} quests complete` : 'Quest complete', `+${paid.reduce((n, x) => n + (x.type === 'questDone' ? x.xp : 0), 0).toLocaleString('en-GB')} XP · ${money(paid.reduce((n, x) => n + (x.type === 'questDone' ? x.coin ?? 0 : 0), 0))}`); }
              // (A follow-up from them straight away: their ! is back.)
              const g = state.givers[e.giver];
              if (g?.status === 'offer' && !state.bounty) setTimeout(() => showBanner('More work', `${questDef(state, g.quest).name} · from the same giver`), 2200);
            }
            // (All three handed in: the quests have moved on; the flight master knows where.)
            if (e.type === 'risen') setTimeout(nextOrder, 2600);
            if (e.type === 'bountiesTaken') { showBanner('Quests taken'); for (const g of state.givers) if (g.status === 'taken' && g.where === e.zone) unfold(g.where); profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(keepRun, 0); }
            if (e.type === 'bountiesDone') { setTimeout(() => { showBanner('Quests complete', state.givers.some(g => g.status === 'offer') ? 'New ones on the board' : ''); document.body.classList.remove('ding', 'landing'); void document.body.offsetWidth; document.body.classList.add('ding'); }, 1800); }
            if (e.type === 'questsMoved' && !state.bounty) setTimeout(() => showBanner(`A letter for ${settlementName(e.to, side()) ?? BIOME_LABEL[e.to]}`, `${BIOME_LABEL[e.to]} · take it there for +${e.xp} XP`), 2200);
            if (e.type === 'crumb') { setTimeout(() => showBanner(`Letter delivered: ${e.name}`, `+${e.xp} XP · ${QUEST.bonus}× quest XP in ${BIOME_LABEL[e.to]}`), 2600); setTimeout(keepRun, 0); }
            if ((e.type === 'drop' || e.type === 'bodyDrop') && e.item.rarity === 'epic') { showBanner(`<span class="epic">${esc(e.item.name)}</span>`, 'Epic!'); document.body.classList.remove('ding', 'landing'); void document.body.offsetWidth; document.body.classList.add('ding'); }
            if (e.type === 'flightPath') { showBanner(`${e.name} flight path discovered`); sfx.discover(); profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(keepRun, 0); }
            if (e.type === 'discover') { showBanner(`Discovered: ${e.name}`, e.xp ? `+${e.xp} XP` : undefined); sfx.discover(); profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(keepRun, 0); }
            if (e.type === 'explored') setTimeout(() => showBanner(`${BIOME_LABEL[e.zone]} explored`, 'Every place found'), 2200);
            if (e.type === 'questAccept') { const q = questDef(state, e.id), g = state.givers[e.giver]; unfold(g.where); profile.recent = structuredClone(state.recent); saveProfile(profile); showBanner(q.name, `${askLine(q, g)} · ${BIOME_LABEL[aboutZone(g)]}`); setTimeout(keepRun, 0); }
            if (e.type === 'questLogFull') showErr(`Your quest log is full (${QUEST.log})`);
            if (e.type === 'questAbandon') { showBanner('Quest abandoned', questDef(state, e.id).name); setTimeout(keepRun, 0); }
            if (e.type === 'questReady') { const q = questDef(state, e.id); showBanner(q.kind === 'boss' ? `${bossName(lastBoss)} slain!` : q.name, 'Objectives complete'); }
            if (e.type === 'hearth' && e.on) fetchPicture(placeOf(homeOf(state), state.townSeed)[0]);
            if (e.type === 'hearth' && !e.on) { castbar.classList.add('stopped'); castbar.querySelector('span')!.textContent = 'Interrupted'; setTimeout(() => { castbar.classList.remove('stopped'); castbar.querySelector('span')!.textContent = 'Hearthstone'; }, 900); }
            if (e.type === 'flew') {
              profile.townSeed = state.townSeed; profile.recent = structuredClone(state.recent); saveProfile(profile); // (a new town kept from now on; the zone flown to remembered)
              if (e.shift) {
                // Over the edge on the gryphon: the next zone was got ready on the way, so it's
                // only swapped in, and you go on without a break (Steve 2026-12-17: "remove loading screens between
                // zones"); its name comes up as WoW's does.
                view.reset(state, e.shift); prev = state; acc = Math.min(acc, TICK);
                showBanner(esc(placeNow()), 'Flying over');
                setTimeout(keepRun, 0);
                break;
              }
              if (riftHop !== null) {
                // Into a dungeon or home from it: its picture while it's laid out.
                const where = riftHop; riftHop = null; showLoading(...hereNow()); paused = true; prev = state; acc = 0; sfx.release();
                setTimeout(() => { view.reset(state); void view.prepare(state).then(() => { reveal(); paused = false; last = performance.now(); if (where) showBanner(esc(placeNow()), where); else setCardDue(); setTimeout(keepRun, 0); }); }, 320);
                break;
              }
              // Another zone: its loading screen while it's laid out and its scenery comes in round you.
              showLoading(...hereNow()); paused = true; prev = state;
              acc = 0; setTimeout(() => { view.reset(state); void Promise.all([view.prepare(state), new Promise(r => setTimeout(r, 400))]).then(() => { reveal(); paused = false; last = performance.now(); setTimeout(keepRun, 0); setCardDue(); }); }, 250);
              break;
            }
            if (e.type === 'hearthed') {
              // Home: its loading screen a moment while the town comes in round you.
              showLoading(...hereNow()); paused = true;
              void Promise.all([view.prepare(state), new Promise(r => setTimeout(r, 350))]).then(() => { reveal(); paused = false; last = performance.now(); setTimeout(keepRun, 0); });
            }
            if (e.type === 'cave') {
              // Walked into somewhere new: its name, and what kind of place it is.
              showBanner(e.name, e.label);
              const k = hereKind(state);
              if (e.left && !state.bounty && !profile.questNudged && k !== 'town' && !questsOn(state) && state.givers.some(g => g.status === 'offer' && g.where === k)) learnQueue.push(questNudge());
            }
            if (learnQueue.length && !learnOpen && !learnSoon) { learnSoon = true; setTimeout(() => { learnSoon = false; showLearned(); }, performance.now() < levelUntil ? DING_SEEN : 700); } // (after the ding's moment)
            if (e.type === 'noRage') { notReady(e.id); const b = abilityBtn[e.id]; b.classList.remove('nope'); void b.offsetWidth; b.classList.add('nope'); setTimeout(() => b.classList.remove('nope'), 300); } // (taken off after its shake: left on, it overrode the glow's pulse for good)
            if (e.type === 'bagFull') bagFullTip();
            if (e.type === 'pickup') {
              setTimeout(keepRun, 0); // (so a closed app can't hand the same item over twice)
              const had = profile.bag.length, where = addItem(profile, e.item);
              if (where === 'lost') { runLost++; bagFullTip(); }
              else if (profile.bag.length > had && profile.bag.length >= bagSize(profile)) bagFullTip(); // (just filled)
              setCardDue(e.item);
              if (where === 'worn') applyGear(true); // an empty slot: on it goes, working at once
            }
            if (e.type === 'swapStyle') { profile.style = e.style; saveProfile(profile); view.dress(shownWorn(profile), e.style); }
            if (e.type === 'bossDown') lastBoss = e.boss;
            if (e.type === 'riftIn') riftHop = e.id.endsWith('+') ? stepTier(stepOf(e.id)!, profile.cls)! : 'Dungeon';
            if (e.type === 'riftHome') riftHop = '';
            if (e.type === 'riftClear') { profile.recent = structuredClone(state.recent); saveProfile(profile); setTimeout(() => showBanner(`${esc(BIOME_LABEL[e.zone])} complete`), 1600); setTimeout(keepRun, 0); }
            if (e.type === 'bossRises') showBanner(`${bossName(state.enemies.find(x => x.id === e.id)?.type ?? 'hogger')} rises!`);
          }
          if (fx.hitstop > 0) { hitstop = fx.hitstop; acc = Math.min(acc, TICK * 0.5); break; }
        }
      }
    }
    keepMap(now);
    // Nothing to draw behind the menu screens (they're opaque).
    { const st = controls.steer(), on = controls.arrowMode; view.hold = on && controls.lookingNow; view.follow = on && !view.hold && !!(st.fwd || st.turn); } // (the arrows: the camera behind him, or held by the thumb)
    if (!(paused && (document.body.classList.contains('menu') || loadingUp()))) view.render(prev, state, Math.min(1, acc / TICK), animDt, realDt);
    // The music of the zone you're in, its settlement included (a cave or crypt inside it has its own; none on the home
    // screen; quieter while paused or fallen).
    const home = document.body.classList.contains('menu');
    const scape = home ? null : scapeOf(sceneKind(state.worldSeed), state.place);
    setMusic(scape?.music ?? null, paused || state.phase !== 'fight');
    setAmbience(scape, state.place === 'town', home ? { fire: Infinity, church: Infinity } : nearSounds(), home ? false : paused || state.phase !== 'fight', home); // (on the home screens, only a fire crackling softly)
    view.weather.sound(paused || state.phase !== 'fight', home);
    // HUD.
    const p = state.player, hp = Math.max(0, p.hp);
    hpFill.style.width = `${hp / p.maxHp * 100}%`; drawBite(hpBite, biteOf('you', hp / p.maxHp, performance.now() / 1000)); write(hpText, shownHealth(hp, p.maxHp, state.level, 'you').join(' / '));
    hpFill.parentElement!.classList.toggle('low', hp < p.maxHp * 0.3);
    // The Hunter's pet: its family's icon and its health under hers (greyed while it's fallen).
    const pet = state.pet, pf = $('petframe');
    pf.hidden = !pet;
    if (pet) {
      if (pf.dataset.fam !== pet.family) { pf.dataset.fam = pet.family; pf.querySelector('.pi')!.innerHTML = petIcon(pet.family); }
      $('petfill').style.width = `${Math.max(0, pet.hp) / pet.maxHp * 100}%`; pf.classList.toggle('down', pet.state === 'down');
    }
    write(lvl, String(state.level)); refreshFace(); write($('pname'), nameOf(profile));
    bagBtn.classList.toggle('dot', bagNews(profile)); $('face').classList.toggle('dot', wornNews(profile)); showBag(); // (something new in the bag: a dot on the bag; something gone on by itself: a dot on the portrait, Steve 2026-12-21)
    xpFill.style.width = `${state.xp / xpToNext(state.level) * 100}%`; xpFill.style.display = state.xp > 0 ? '' : 'none';
    // The quest log, and what each giver has over their head.
    drawQuests();
    const marks: GiverMark[] = Array(GIVER_SPOTS).fill(null);
    const glyphOf = (g: Giver): GiverMark => isErrand(g.quest) ? null : g.status === 'offer' ? '!' : g.status === 'done' ? '?' : g.status === 'taken' ? 'grey?' : null;
    state.givers.forEach((g, k) => { if (giverHere(state, k) && !awayAt(g)) marks[g.at ?? k] = glyphOf(g); });
    view.giverMarks(marks);
    view.flightNew(!knowsPath(state, hereKind(state)), boardFirst()); // (a flight master with a path to teach you: his wing green, as WoW's)
    // The buildings you can use here glow softly (your trainer; the merchant: only with something in your bag
    // to sell, or a bag you can buy now; the trainer only with something to train that you can afford, or a talent point
    // to spend; Steve, 2026-12-18).
    // The blacksmith from your first set look till you've been to it (Steve 2026-12-23). The library while there's lore you haven't looked in for.
    placeBoard(); placeRift();
    view.usableBuildings([...new Set([trainWorthIt() ? trainer() : null, profile.looks?.length && !profile.hints?.includes('wardrobe') ? smithy() : null, shopWorthIt() ? merchant() : null, stoneFresh() ? stone() : null, library() && libraryLit() ? library() : null])].filter(b => !!b));
    // Those out in the zone by its landmarks (a delivery's someone, and the quests they give), their marks over them.
    view.contacts(state.givers.flatMap((g, k) => { const m = awayAt(g); return m && giverHere(state, k) ? [{ giver: k, at: giverAt(state, k), look: contactOf(g.where, m, side()).look, mark: glyphOf(g) }] : []; }));
    // The Hearthstone: out of town; its cast bar while casting.
    hearthBtn.classList.toggle('hidden', !!p.flight); // (shown everywhere, its home town too; not on the gryphon)
    if (state.phase !== 'fight') hearthBtn.classList.add('hidden'); // (not as a ghost)
    bagBtn.classList.toggle('hidden', !!p.flight || state.phase !== 'fight'); // (the bags, above it: likewise)
    lootBtn.classList.toggle('hidden', !!state.bounty || !canLoot(state)); // (by a body with quest items in it, or a quest's thing; never with bounties: bodies loot themselves, Steve 2026-12-20)
    { const n = nodeNear(state), use = !!n && questDef(state, n.quest).kind === 'use' && !state.enemies.some(e => e.state === 'dead' && (e.loot?.length || e.items?.length) && Math.hypot(e.pos.x - p.pos.x, e.pos.z - p.pos.z) <= CORPSE.reach);
      if (lootBtn.dataset.use !== String(use)) { lootBtn.dataset.use = String(use); if (use) lootBtn.replaceChildren(useCv); else lootBtn.innerHTML = bagImg(profile.bags ?? 0); lootBtn.classList.toggle('use', use); lootBtn.setAttribute('aria-label', use ? 'Use' : 'Loot'); } }
    hearthBtn.classList.toggle('casting', p.hearthT > 0);
    hearthBtn.classList.toggle('call', p.hearthT <= 0 && hereKind(state) !== 'town' && firstSkill() && !state.enemies.some(e => e.state === 'chase' || e.state === 'windup'));
    // Auto-run stops on falling, and on landing somewhere new (a flight, the Hearthstone).
    if (controls.autoRun && (state.phase === 'dead' || state.worldSeed !== autoRunSeed)) controls.setAutoRun(false);
    autoRunSeed = state.worldSeed;
    autoRunBtn.classList.toggle('hidden', state.phase === 'dead');
    // Fallen: Release Spirit; a ghost (the world grey, as WoW's) by its corpse or a dungeon's Spirit Healer: Resurrect.
    { const dead = state.phase === 'dead', ghost = state.phase === 'ghost', near = ghost && canRevive(state), low = near && byHealer(state); // (by a Spirit Healer, below you: she hovers where it'd be)
      document.body.classList.toggle('fallen', dead); document.body.classList.toggle('ghost', ghost);
      const want = dead ? 'release' : low ? 'healer' : near ? 'revive' : '';
      if (deathBox.dataset.kind !== want) {
        deathBox.dataset.kind = want; deathBox.hidden = !want;
        deathBox.innerHTML = dead ? '<p>You died.</p><button>Release Spirit</button>' : near ? '<p>Resurrect now?</p><button>Resurrect</button>' : '';
      } }
    { const dazed = (p.dazeT ?? 0) > 0, box = $('pdebuffs'); if (dazed !== box.hasChildNodes()) box.innerHTML = dazed ? `<img src="${ABILITY_ICON('concussive')}" alt="Dazed">` : ''; }
    const chan = p.action.kind === 'channel' ? p.action : null; // (a channelled spell's: running down from full, as WoW's, a notch for each tick)
    castbar.classList.toggle('on', p.hearthT > 0 || !!chan || castbar.classList.contains('stopped'));
    castbar.classList.toggle('chan', !!chan);
    if (chan) {
      const c = CHANNELS[chan.id]!;
      if (castbar.dataset.of !== chan.id) { castbar.dataset.of = chan.id; castbar.querySelector('span')!.textContent = NAMES[chan.id]; castbar.style.setProperty('--ticks', String(c.ticks)); castbar.style.setProperty('--tone', RING[chan.id] ?? '#c890ff'); }
      (castbar.firstElementChild as HTMLElement).style.transform = `scaleX(${Math.max(0, 1 - chan.t / (c.ticks * c.every))})`;
    } else if (castbar.dataset.of) { delete castbar.dataset.of; (castbar.firstElementChild as HTMLElement).style.transform = ''; castbar.querySelector('span')!.textContent = 'Hearthstone'; }
    if (p.hearthT > 0) {
      (castbar.firstElementChild as HTMLElement).style.width = `${(1 - p.hearthT / HEARTH.cast) * 100}%`;
      const to = castbar.querySelector('b')!, where = homeTown(state).name; // (where it'll take you, under the bar)
      if (to.textContent !== where) to.textContent = where;
    }
    // The abilities: learned ones shown (by level), greyed without the rage or on the global cooldown, Charge's and
    // Thunder Clap's cooldowns sweeping round; Overpower and Execute only while they can be used; dim out of range.
    const m0 = mods(state), tgt = state.enemies.find(e => e.id === p.target && e.state !== 'dead');
    fitLoadout();
    placeArc([...MY_ARC], (CLS === 'knight' && !m0.knows('charge'))); // (the fan widens as you learn more; Heroic Strike big till Charge)
    if (m0.weapon !== iconWeapon) { iconWeapon = m0.weapon; dressButtons(iconWeapon); view.rendIcon(iconWeapon); } // (icons for the weapon in hand)
    // A move just learned pops into the arc with a gold burst, then keeps a soft glow till it's first used (Steve,
    // 2026-12-18: so you see it's been added). Held back while a card or menu covers the buttons, so it's seen.
    // A new rank of a move already known (Steve, 2026-12-18: "have it glow also"): it swells with the same gold ring
    // where it stands, and glows the same till used.
    const knownNow = [BIG, ...MY_ARC, ...MY_POPS].filter(id => m0.knows(id)), rankNow = new Map(knownNow.map(id => [id, state.ranks?.[ownMove(CLS, id)] ?? 1]));
    if (knownBefore) for (const id of knownNow) {
      if (!knownBefore.has(id)) freshQueue.set(id, 'fresh');
      else if (rankNow.get(id)! > (rankBefore.get(id) ?? 1) && !freshQueue.has(id)) freshQueue.set(id, 'rankup');
    }
    knownBefore = new Set(knownNow); rankBefore = rankNow;
    if (freshQueue.size && !paused && state.phase === 'fight' && !document.body.classList.contains('menu')) {
      for (const [id, how] of freshQueue) { const b = abilityBtn[id]; b.classList.remove('fresh', 'rankup'); void b.offsetWidth; b.classList.add(how); }
      sfx.learn(); buzz([10, 30, 20]); freshQueue.clear();
    }
    const pause = gcdOf(CLS, state.style, state.paced), look = gcdLook(), shaded = look === 'sweep' || look === 'fade';
    if (gcdRing.parentElement !== abilityBtn[BIG]) abilityBtn[BIG].append(gcdRing);
    const ringAt = pause && look === 'ring' ? Math.ceil(p.gcd / pause * 90) / 90 : 0;
    if (ringAt !== ringWas) { ringWas = ringAt; gcdRing.style.setProperty('--left', String(ringAt)); gcdRing.classList.toggle('on', ringAt > 0); }
    for (const id of MY_IDS) {
      if (BIGS.includes(id) && id !== BIG) continue;
      const b = abilityBtn[id], known = m0.knows(id) && (id === BIG || MY_ARC.includes(id) || MY_POPS.includes(id));
      const base = TWIN[id] ?? id; // (a twin class's move: its Warrior's or Hunter's rules)
      const usable = base === 'overpower' ? p.overpowerT > 0 : base === 'rapidfire' ? p.rapidT > 0 : base === 'execute' || base === 'killshot' ? !!tgt && finishable(p, tgt) : base === 'pummel' || base === 'scatter' ? !!tgt && casting(tgt) : true;
      b.classList.toggle('hidden', !known || (MY_POPS.includes(id) && !usable));
      if (!known) continue;
      const sk = skillOf(id);
      const full = m0.cooldown(id), left = chargesLeft(p, m0, id), most = m0.charges(id);
      const cd = left || !full ? 0 : cooling(p, id) / full - (most - 1); // (with a charge left it's ready)
      if (most > 1) b.dataset.n = String(left);
      else if (sk?.poison || sk?.quick || sk?.next || sk?.petNext) { // (blows left of it; its last few shake it, one by one)
        const n = (sk.poison ? p.poison : sk.quick ? p.quick?.n : sk.next ? p.boost?.id === id ? p.boost.n : 0 : state.pet?.boost?.n) ?? 0, had = Number(b.dataset.n || 0);
        if (n !== had) { b.dataset.n = String(n || ''); if (n < had && n < lastFew((sk.poison ?? sk.quick ?? sk.next ?? sk.petNext)!.n)) runningOut(b); }
      }
      // (The global cooldown: calm, no hand and no glint, so a move with a cooldown of its own still to run stands out.)
      const gcd = OFF_GCD.includes(base) || !pause || !shaded ? 0 : p.gcd / pause, own = cd > 0 && cd * full > (OFF_GCD.includes(base) ? 0 : p.gcd);
      b.style.setProperty('--cd', String(Math.ceil((own ? cd : gcd) * 180) / 180)); // (in steps of 2°: painted afresh each time it moves)
      // (And its own cooldown in seconds, as OmniCC's: Steve 2026-12-26.)
      const secs = own ? Math.ceil(cd * full) : 0, num = cdEl[id] ??= b.querySelector<HTMLElement>('.cd')!, says = !secs ? '' : secs > 90 ? `${Math.ceil(secs / 60)}m` : String(secs);
      if ((num.dataset.s ?? '') !== says) num.dataset.s = says;
      const was = b.classList.contains('cooling'), waits = own || gcd > 0;
      if (waits) b.classList.remove('glint', 'full'); else if (was) b.classList.add('glint', 'full'); // (ready: its rim glints)
      b.classList.toggle('cooling', own); b.classList.toggle('pausing', !own && gcd > 0); b.classList.toggle('fades', look === 'fade');
      b.classList.toggle('next', p.press?.id === id); // (pressed during it: goes off as it ends)
      // Lit only with the rage and an enemy in range. Else (Steve 2026-12-18): grey with nothing in range; red when what
      // you're targeting is in range but you're short of rage (Focus, Mana).
      const inRange = inRangeFor(state, id), short = p.rage < m0.cost(id);
      b.classList.toggle('short', inRange && short && !!tgt);
      b.classList.toggle('opens', !!sk?.fresh && !own && !short && opensNow(state, id)); // (Ambush, while it would hit at full strength)
      b.classList.toggle('poor', !inRange || (short && !tgt));
      b.classList.toggle('pressed', (pressedUntil[id] ?? 0) > performance.now());
      b.style.setProperty('--q', RING[id] ?? '#f0c86a');
    }
    document.body.classList.toggle('fighting', p.auto && !!tgt && state.phase === 'fight'); // (and a glow round the screen's edge)
    rageFill.style.width = `${p.rage / m0.rageMax * 100}%`;
    rageFill.parentElement!.classList.toggle('hidden', !m0.knows(MY_IDS[0])); // (no rage shown until he has something to spend it on)
    const bar = barOf(CLS, state.style); // (Focus orange, Mana blue)
    for (const k of ['focus', 'mana', 'dread'] as const) rageFill.parentElement!.classList.toggle(k, bar === k);
    // Health and rage over his head.
    // (his frame and his target's: just above the ability fan's top button, Steve 2026-12-20)
    const oh = view.overHead(), clear = flipOn() ? 0 : framesFoot() - Math.max(fanTop, arcTop) - FRAMES_CLEAR; // (and over the joystick's arc on a tablet; FlipPad mode has them along the top, style.css)
    frames.style.transform = `translateY(${Math.round(clear)}px)`;
    castbar.style.transform = `translate(${Math.round(oh.x - 70)}px, ${Math.round(oh.y - 30)}px)`; // (over his head)
    drawTarget(tgt); drawEncounter(); drawDebuffPops(); drawPlates(tgt); drawLootNames(realDt);
    placeLoot(lootBtn);
    // The style button: once there's a second style to switch to; it shows the style in use.
    const styles = stylesOf(state.kit, state.level, state.skills);
    bStyle.classList.add('hidden'); void styles; // (no style button in the game view: styles are picked on the Character screen)
    if (bStyle.dataset.style !== state.style) { bStyle.dataset.style = state.style; bStyle.innerHTML = gameIcon(styleIcon(state.style)); bStyle.setAttribute('aria-label', styleName(CLS, state.style)); }
    // The previous and next target buttons: while there's someone to go round to (one other than yours, at least).
    const ring = state.phase === 'fight' ? cycleTargets(state) : [], cycling = ring.some(e => e.id !== p.target);
    bPrev.classList.toggle('hidden', !cycling); bNext.classList.toggle('hidden', !cycling);
    if (cycling) { // (either side of the screen's middle, over his head)
      tcycle.style.transform = `translateY(${Math.round(oh.y - TARGET_BTNS.above)}px)`;
      bPrev.style.left = `${Math.round(innerWidth / 2 - TARGET_BTNS.apart)}px`; bNext.style.left = `${Math.round(innerWidth / 2 + TARGET_BTNS.apart)}px`;
    }
    view.marker(p.auto ? p.target : null, false); view.aim(tgt?.id ?? null); // (your target, marked and outlined)
    minimap.setWorld(state.worldSeed, zone(state.worldSeed)); if (now - mapAt >= MAP_EVERY) { mapAt = now; minimap.draw(p.pos, p.facing, mapNorth() ? Math.PI : view.camYaw, mapGoals(), mapMarks()); } // (its soft shadows are slow to paint, and he crosses about a pixel of it in that time)
    // (The place he's in under the map, as WoW's subzone.)
    { const z = zone(state.worldSeed), k = placeAt(z, p.pos);
      const name = z.kind === 'town' ? z.name : k >= 0 ? placesOf(z)[k].name : BIOME_LABEL[z.kind];
      if (subzone.textContent !== name) subzone.textContent = name; }
    // The way to the quest's mobs, worked out four times a second (routing over the paths is too much for every frame).
    const gk = `${state.worldSeed}:${state.givers.map(g => `${g.quest}:${g.status}`).join(',')}:${state.boss}:${state.phase}`;
    if (now - goalAt > 250 || goalQuest !== gk) { goal = objective(state); goalAt = now; goalQuest = gk; }
    view.pointTo(guideOn() || state.phase === 'ghost' || (state.level < GUIDE_UNTIL && !questsOn(state)) ? goal : null, state.phase === 'dead'); // (the waypoint arrow, if switched on in Settings; a ghost's always, to its corpse; a new character's below level 3 with no quest, to a giver)
    // The golden arrow head round him, to the nearest quest objective, worked out as often (and at once when the quests change).
    const tk = `${state.rift?.zone}:${!!state.rift?.home}:${gk}`;
    if (now - arrowAt > 250 || arrowKey !== tk) { arrowWay = questWay(state); arrowAt = now; arrowKey = tk; }
    guide(realDt);
    view.questArrow(!qArrowOn() ? null : saying === 'train' || saying === 'board' || saying === 'handIn' ? skillWay() : arrowWay); // (unless switched off in Settings; a new character's way to the board, or to their first skill, while its hint is up)
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
}

if (location.search.includes('fresh=')) history.replaceState(null, '', location.pathname + location.hash); // (Load latest version's address tidied away)
void start().catch(fatal);

// Installable and playable offline (production builds only).
if ('serviceWorker' in navigator && location.protocol.startsWith('http') && import.meta.env.PROD) {
  // Check for a new service worker on every launch. No reload when one takes over (Steve 2026-12-18: the loading screen
  // came twice): the page was fetched fresh anyway, and every file it asks for is by its hash (sw.js).
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => r.update()).catch(() => {});
}
