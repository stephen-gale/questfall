// The whole fight, as pure functions: step(state, input) advances one fixed tick and returns the new state plus what
// happened, for the UI to turn into animation, sound and screen effects. No DOM, no timing, no Math.random.
import { mild } from './temper';
import { barred, WAKING } from './risen';
import { earn, repAt, repsAt, repsFrom, type RepId } from './reputation';
import { mountDrop, mountPace } from './mounts';
import { outdoors } from './outdoors';
import { companionDrop, type CompanionId } from './companions';
import { clone } from './clone';
import { greyFor } from './junk';
import { rand } from './rng';
import {
  SWIM, SWIMS, PATROL, strollOf, RAGE, ABILITIES, CHANNELS, DIRECT, AIM_RANGE, LOOK_RANGE, ALONE, ARMED, ARPG, DEEP, THROW, OPENING, PACK_MIX, VARIANTS, BOUNTY, LEVEL_GAP, PASSIVE, WANDER, RESTS, SPREAD, ATTACKERS, SHOOTERS, AWAKEN, CAMP, CORPSE, CHARGE, CIRCLE_DIST, FAN, ENEMIES, GCD, gcdOf, OFF_GCD, DIABLO, blowGround, TOUGH, FIELD, LAIR, tough, between, lives, HEARTH, LEADER, bossHp, CLASS_ABILITIES, PRESS, PARRY, PLAYER, RAGE_ABILITIES, RANGED, bossIn, isBoss, SHOT, STRIKE, SWING, WEAPON_TYPES, SLOWED, THUNDERCLAP, TICK, type EnemyType, type AbilityId,
  CHEST, FRESH, CAST, spellOf, MONEY, COIN_FOLK, WANTED, ZONE_LEVEL, FLIGHT, QUEST, CHAIN, NODE, DISCOVER, RARE, TWIN, HAMMER, GRIP, GHOST, PET, PET_FAMILIES, demonLevel, type PetFamily, STEALTH, SPRUNG, ownMove, RANK,
  RAMP, ZONE_TOP,
 FLIGHT_BOLT, flightOf, RIFT, RIFT_LOOT, HUNT, DAZE, RIVAL, REPUTATION,
  BOSS_CLASS,
  PROFESSIONS, TRAINER_CALL, PROC_STUN, PET_STUN, ENRAGE, FLURRY, WOUND } from './tuning';
import { GUARDIANS, type GuardianId, guardianIn, metBy, movesFor } from './guardians';
import { DREAM, FIGHTS, FOES, foeOf, GUNSHIP, isFight, SHIPS, teamOf, WORK, type Fight, type FightId } from './encounters';
import { villainsIn } from './villains';
import { petLook } from './petLooks';
import { ZONE_RARES, rareId, rareNamed, rareType, type ZoneRare } from './rares';
import { rankAt, rankName, rollRival, typeOfRival } from './rivals';
import { unholy } from './creatures';
import { FEAR, FRESH_OVER, IDENTITY, SYNERGY, ownBleed, SKILL_FALL, SKILLS, skillOf, type GroundDef, type Skill, type SkillId } from './skills';
import type { CampState, Rift, RareRoll, Flight, Giver, Enemy, GameEvent, HitKind, Input, Pet, Player, QuestNode, Shot, Recent, State, Vec } from './types';
import { contactAt, destFor, layNodes } from './errands';
import { markMobs, type MarkKind } from './landmarks';
import { gatherSpots } from './gather';
import { leavings, mat, tierHere, type Mats } from './professions';
import { allFx, freed, readies, talentBonuses, EASY, crushing, glancing, hitTable, outgrownXp, MOB, MAX_LEVEL, QUESTS, XP, killPay, killQuest, type QuestDef, type QuestId, bossLevel, campLevel, dealtBy, defence, mobScale, questLevel, takenFrom, xpFor, mods, validTalents, xpToNext, type Build } from './talents';
import { SET_PULL, setBonusesOf, type SetBonus } from './sets';
import { holds, BASE_OF, EPIC, LOOT, isCaster, heldBracket, heldOf, plainOf, SETS, pieceKey, setTier, type Item, type SetTier, gearFxOf, isRanged, kitOf, rollItem, styleIn, stylesOf, usable } from './loot';
import { along, detour, route, townWay, wayRound } from './nav';
import { GIVER_SPOTS, doorOf, inTown, overlook, trainerPiece } from './town';
import { CITIES, cityOf, closedTo, otherSide, sideOf, withCity, type City } from './sides';
import { BIOME_LABEL } from './names';
import { FAR } from './maps/continents';
import { armKey, armOf, armsFrom, bossItem, standIns, tierItem } from './bossLoot';
import { piecesFrom } from './setDrops';
import { hasQuests, isRaid, mapOf, isRift, lookOf, MAPS, WORLD_AT } from './maps';
import { questsFor } from './maps/pact';
import { assaultAt, assaultIn } from './assaults';
import { landingPlace, placeAt, placesOf } from './explore';
import { chestSpots } from './chests';
import { BLOW_EASE, BOSS_EASE } from './bossEase';
import { healersIn } from './packs';
import { riftBlow, riftHealth, riftLootTier, riftSpot, sparePacks, standDown, riftWorth, bossRoom, stepOf, stepOpen, stepReached } from './rifts';
import { fanOut, type Fanned } from './fan';
import { patrolOf, placeOn, roundOf, type Patrol } from './patrols';
import { afloat, watchFacing, campMates, CELL, CHUNKS, WORLD, WORLD_SEED, ZONES, runSeed, zoneAreas, zoneMobs, zoneTiers, woodAt, collide, depthIn, dungeonAt, roadFree, standable, zone, zoneKind, zoneSeed, type WildKind, type ZoneKind, type CampDef, type Zone } from './world';

/** The zone you're in, and your city. */
export const hereKind = (s: State): ZoneKind => zoneKind(s.worldSeed);
export const townOf = (s: State) => zone(zoneSeed(s.townSeed, 'town')).town!;
/** The zone whose board the Hearthstone goes to: the one you're in if a quest of its is done, else one whose are all done, else any
 *  with one done, else the one you last took quests at (Steve 2026-12-26). None from a dungeon, nor from the settlement of a zone you hold quests in: on
 *  from there it's your capital. */
const hearthBoard = (s: State): ZoneKind | null => {
  if (!s.bounty || isRift(hereKind(s))) return null;
  const here = hereKind(s), t = zone(s.worldSeed).town, l = bountyZones(s).filter(k => k !== 'town' && s.givers.some(g => g.where === k && !g.risen && g.status !== 'offer'));
  if (l.includes(here) && t && inTown(t, s.player.pos)) return null;
  const done = l.filter(k => anyDone(s, k));
  return done.includes(here) ? here : done.find(k => allDone(s, k)) ?? done[0] ?? (s.took && l.includes(s.took) ? s.took : l[l.length - 1]) ?? null;
};
/** A new character who's never taken a quest: the Hearthstone brings them to the board of the zone they start in, not to a city, where the flight master would be the first
 *  thing they met (Steve 2026-12-26: his wings hidden till they've been to a board). */
const firstBoard = (s: State): ZoneKind | null => { const k = boardZone(s); return k && ZONE_LEVEL[k as WildKind] === 1 && s.took === undefined && !s.givers.some(g => g.status !== 'offer') ? k : null; };
/** Where the Hearthstone brings you: to a board while you hold quests (`hearthBoard`), else home, your city
 *  (before bounties, Steve 2026-12-18: the inn you last made your home at a tavern, in the city or any
 *  settlement; Goldshire's, Elwynn Forest's settlement, until you do). */
export const HOME: ZoneKind = 'plains';
export const homeOf = (s: State): ZoneKind => hearthBoard(s) ?? firstBoard(s) ?? s.recent.home ?? (s.bounty ? 'town' : HOME); // (Last Stand: Stormwind, but for an old save's inn)
/** The spot it sets you down at: before that board, or by the city's flight master (Steve 2026-12-20). */
export function hearthSpot(s: State): Vec {
  const k = homeOf(s), z = zone(zoneSeed(s.townSeed, k)), b = z.town?.board, land = { ...z.flight.land };
  if (!s.bounty) return { ...homeTown(s).hearth };
  if (k === 'town' || !b) return land;
  const to = angleOf(sub(land, b)); // (on the side you'd walk up to it from, or as near that as there's room)
  for (const r of [2.4, 3.2]) for (const a of [0, 0.5, -0.5, 1, -1, 1.6, -1.6, 2.3, -2.3, Math.PI]) {
    const p = { x: b.x + Math.sin(to + a) * r, z: b.z + Math.cos(to + a) * r }; if (r < BOUNTY.reach && standable(z, p)) return p;
  }
  return land;
}
/** The town it'll bring you to (its `hearth`: outside the tavern's door). */
export const homeTown = (s: State) => zone(zoneSeed(s.townSeed, homeOf(s))).town!;
/** Where the flight master flies: the town, and every zone out in the wild (not the one you're in). */
const levelOf = (k: ZoneKind) => ZONE_LEVEL[k as WildKind] ?? 1;
/** Quests handed in in a zone by this character. */
export const questsIn = (s: State, k: ZoneKind) => s.recent.done?.[k] ?? 0;
/** What keeps a zone's quests from you (nothing: they're offered): your level, below its ZONE_LEVEL, as WoW's are (Steve
 *  2026-12-17: every zone can be walked or flown to at any level; quests simply aren't offered until you meet the level,
 *  and the old "3 quests in the zone before" chain is gone). The city is always open, and so is the quests' zone and any
 *  you hold quests from. */
export const zoneLock = (s: State, k: ZoneKind): { level: number } | null => {
  if (s.bounty) { // (a zone whose mobs would be certain death has no quests for you yet; Outland and Northrend have theirs from 60)
    const at = k === 'town' || s.givers.some(g => g.where === k && g.status !== 'offer') ? 0 : k in FAR ? levelOf(k) : levelOf(k) - MOB.skull + 1;
    return s.level < at ? { level: at } : null;
  }
  if (k === 'town' || s.givers.some(g => g.where === k && (k === s.questZone || g.status === 'taken' || g.status === 'done'))) return null;
  const at = levelOf(k);
  return s.level < at ? { level: at } : null;
};
/** Whether a zone offers you quests yet: `zoneLock`. */
export const zoneOpen = (s: State, k: ZoneKind) => !zoneLock(s, k);
/** Where the flight master will fly you: the city and every zone whose flight master you've found, whatever your level
 *  (Steve 2026-12-17: "players need to talk to flight masters first to unlock them"), but not where you are. As it's played now:
 *  every zone your side has quests in, from the start, but Outland and Northrend from 60. */
export const flights = (s: State): ZoneKind[] => (['town', ...ZONES] as ZoneKind[]).filter(k => k !== hereKind(s) && !barred(k, s.cls) && (k === 'town' || hasQuests(k) && (s.bounty ? questsFor(k, sideOf(s.townSeed)) && !(k in FAR && s.level < levelOf(k)) : knowsPath(s, k))));
/** Whether you've found a zone's flight master (the city's you know from the start). */
export const knowsPath = (s: State, k: ZoneKind) => k === 'town' || !!s.bounty || !!s.recent.paths?.includes(k); // (Questfall's bounties: every flight path open from the start, Steve 2026-12-20)
/** Where to head when there's nothing more to do here: the flight master. */
const onward = (z: Zone): Vec => ({ ...z.flight.at });
/** Walking up to a zone's flight master finds him: you can fly there from then on. */
function findPath(s: State, ev: GameEvent[]) {
  if (s.tick % 6 || s.phase !== 'fight') return;
  const here = hereKind(s);
  if (knowsPath(s, here)) return;
  const z = zone(s.worldSeed);
  if (len(sub(z.flight.at, s.player.pos)) > HEARTH.talk) return;
  (s.recent.paths ??= []).push(here);
  ev.push({ type: 'flightPath', zone: here, name: z.town?.name ?? BIOME_LABEL[here] });
}

const len = (v: Vec) => Math.hypot(v.x, v.z);
const sub = (a: Vec, b: Vec): Vec => ({ x: a.x - b.x, z: a.z - b.z });
const angleOf = (v: Vec) => Math.atan2(v.x, v.z);
const wrap = (a: number) => Math.atan2(Math.sin(a), Math.cos(a));
const turnTo = (from: number, to: number, max: number) => { const d = wrap(to - from); return from + Math.max(-max, Math.min(max, d)); };
const alive = (e: Enemy) => e.state !== 'dead';
/** A body with quest items or gear still in it (it lies till looted). */
export const lootable = (e: Enemy) => e.state === 'dead' && (!!e.loot?.length || !!e.items?.length || !!e.coin);
/** A body done with: nothing in it, and it has lain a little while (CORPSE.fade). */
const gone = (e: Enemy) => e.state === 'dead' && !lootable(e) && e.t > CORPSE.fade;
const targetable = (e: Enemy) => alive(e) && e.state !== 'spawn' && e.state !== 'lying';

/** The way you face on landing in a zone: out in the wild, at the settlement's gate you start by (its way out into
 *  the zone; the camera swings round behind you); in your city, whose gates are shut, north into the town. */
export function landFacing(z: { kind: string; town: { gates: { at: Vec }[] } | null; start: Vec }): number {
  return z.kind !== 'town' && z.town?.gates.length ? angleOf(sub(z.town.gates[0].at, z.start)) : Math.PI;
}

export function newPlayer(at: Vec): Player {
  return { pos: { ...at }, vel: { x: 0, z: 0 }, facing: Math.PI, hp: PLAYER.hp, maxHp: PLAYER.hp, calm: 99, action: { kind: 'none' },
    auto: false, target: null, swingT: 0, offT: 0, swings: 0, next: null, shotT: 0, trapCd: 0, gcd: 0, chargeCd: 0, clapCd: 0, overpowerT: 0, invuln: 0, rage: 0, mounted: false, runT: 0, hearthT: 0 };
}

/** A new run: the character (its level, talents and gear from `build`) at the start of a zone laid out from
 *  `worldSeed` (a new character's race's starting zone, with `build.lands`; else your town, `zoneSeed(townSeed, 'town')`), every camp asleep. The town's seed is
 *  that seed's own part. */
export function newGame(seed: number, worldSeed = WORLD_SEED, build: Build = { level: 1, xp: 0 }): State {
  const cls = build.cls ?? build.kit?.cls ?? 'knight';
  const level = Math.max(1, Math.min(MAX_LEVEL, build.level)), z = zone(worldSeed), kit = build.kit ?? kitOf({}, cls), style = styleIn(kit, build.style, level, build.skills), gear = gearFxOf(kit, style);
  const talents = validTalents(build.talents, level, cls);
  const s: State = { tick: 0, seed, worldSeed, townSeed: build.city ? withCity(runSeed(worldSeed), build.city) : runSeed(worldSeed), shots: [], phase: 'fight', player: { ...newPlayer(z.start), facing: landFacing(z) }, enemies: [], nextId: 1,
    camps: freshCamps(z),
    level, xp: build.xp, xpRun: 0, rageAbility: RAGE_ABILITIES.includes(build.rageAbility ?? 'whirlwind') ? build.rageAbility ?? 'whirlwind' : RAGE_ABILITIES[0], talents, gear, fx: allFx({ talents, cls, gear, works: PROFESSIONS.on ? build.works : undefined }), kit, style, cls, ...(build.shot ? { shot: build.shot } : {}), ...(PROFESSIONS.on && build.works ? { works: structuredClone(build.works) } : {}), ...(build.trained ? { trained: [...build.trained] } : {}), ...(build.ranks ? { ranks: { ...build.ranks } } : {}), ...(build.rides !== undefined ? { rides: build.rides } : {}), ...(build.mount ? { mount: build.mount } : {}), ...(build.skills ? { skills: [...build.skills] } : {}), ...(build.pets ? { pets: [...build.pets] } : {}), ...(build.mounts ? { mounts: [...build.mounts] } : {}), petFamily: build.pet ?? null, petLook: build.petLook ?? null, pet: null, loot: [], found: [], looks: [...(build.looks ?? [])], have: { ...build.have }, held: [...(build.held ?? [])],
    kills: 0, killsBy: {}, givers: [], questZone: 'forest', quests: 0, boss: null, recent: { ...(build.recent?.honour ? { honour: build.recent.honour } : {}), ...(build.recent?.reps ? { reps: repsFrom(build.recent.reps, sideOf(worldSeed)) } : {}), zones: (build.recent?.zones ?? []).filter(k => (ZONES as string[]).includes(k)).slice(0, FRESH.zones), quests: (build.recent?.quests ?? []).filter(id => QUESTS.some(q => q.id === id)).slice(0, FRESH.quests), rifts: (build.recent?.rifts ?? []).filter(id => stepOf(id)), ...(build.recent?.tokens ? { tokens: { ...build.recent.tokens } } : {}), ...(build.recent?.arms ? { arms: [...build.recent.arms] } : {}), been: (build.recent?.been ?? build.recent?.zones ?? []).filter(k => (ZONES as string[]).includes(k)), done: Object.fromEntries(Object.entries(build.recent?.done ?? {}).filter(([k]) => (ZONES as string[]).includes(k))), paths: (build.recent?.paths ?? Object.keys(build.recent?.done ?? {}) as ZoneKind[]).filter(k => (ZONES as string[]).includes(k)), places: Object.fromEntries(Object.entries(build.recent?.places ?? {}).filter(([k]) => (ZONES as string[]).includes(k)).map(([k, v]) => [k, [...(v ?? [])]])), ...(build.recent?.home === 'town' || (ZONES as string[]).includes(build.recent?.home ?? '') ? { home: build.recent!.home } : {}) }, // (home: where the Hearthstone's set, kept with the character) // (paths: a character from before flight masters were found keeps the zones it's handed quests in) // (been: a character from before it was kept starts with the zones flown to lately)
    place: z.kind === 'town' ? 'town' : null, ...(build.bounty ? { bounty: true, boards: true as const } : {}) };
  s.player.hp = s.player.maxHp = mods(s).maxHp;
  updatePet(s, []); // (her pet at her side from the start)
  // (The first quests from numbers of their own, so the run's own come out as they would.)
  const keep = s.seed; s.seed = (seed ^ 0x5bd1e995) | 0;
  newQuests(s, true);
  [, s.seed] = rand(keep); // (as the one quest drawn at the start used to)
  if (build.intro && level === 1 && !build.xp && !knowsPath(s, s.questZone)) intro(s);
  if (s.bounty) { s.givers = []; tidyBounties(s); }
  if (build.risen) wake(s);
  else if (build.lands) travel(s, hereKind(s), []);
  return s;
}

/** Logging back in after an update changed the game's shape (Steve 2026-12-18: "it should feel like I can instantly
 *  jump back in"): `fresh` is a new game of the zone the old save was in (laid out as the game lays it out now), and
 *  the character's own part of the old state is carried onto it: where they stood, their health and resource, their
 *  quests (each giver's and how far along), the quest zone, a breadcrumb, this run's tallies, the chests' timers, the
 *  pet, and a fall (the corpse). The camps start afresh. Anything in the old state that no longer makes sense (a quest
 *  or zone that's gone, a spot that's now inside a wall) is left at the fresh game's. */
export function carryOver(fresh: State, old: Partial<State>): State {
  const s = fresh, z = zone(s.worldSeed);
  const num = (v: unknown, d: number) => (typeof v === 'number' && Number.isFinite(v) ? v : d);
  const isZone = (k: unknown): k is ZoneKind => k === 'town' || (ZONES as string[]).includes(k as string);
  const isQuest = (id: unknown) => QUESTS.some(q => q.id === id);
  const keep = (f: () => void) => { try { f(); } catch { /* left at the fresh game's */ } };
  const p = old.player;
  keep(() => { if (old.diablo && Array.isArray(old.givers)) firstTimes(old.givers, old.rift ?? undefined); });
  keep(() => {
    if (!p || p.flight || sideOf(old.townSeed ?? 0) !== sideOf(s.townSeed)) return; // (the other side's world: set down afresh)
    // (mid-flight: landed at the zone's flight point, as the fresh game is)
    const at = { x: num(p.pos?.x, NaN), z: num(p.pos?.z, NaN) };
    if (Number.isNaN(at.x) || Number.isNaN(at.z)) return;
    collide(s.worldSeed, at, PLAYER.radius);
    if (!standable(z, at)) return;
    s.player.pos = at; s.player.facing = num(p.facing, s.player.facing);
  });
  keep(() => { if (p) { s.player.hp = Math.max(1, Math.min(s.player.maxHp, num(p.hp, s.player.hp))); s.player.rage = Math.max(0, num(p.rage, s.player.rage)); s.player.calm = num(p.calm, s.player.calm); if (p.shield !== undefined) s.player.shield = num(p.shield, 0); } });
  keep(() => {
    if (!Array.isArray(old.givers)) return;
    const gs = old.givers.filter(g => g && isQuest(g.quest) && isZone(g.where) && ['offer', 'taken', 'done', 'turned'].includes(g.status)).map(({ out: _, ...g }: Giver & { out?: unknown }) => ({ ...g, have: Math.max(0, num(g.have, 0)) })); // (out: once someone out at a landmark gave the quests after an errand; now they're all back in the settlement)
    // (A quest whose mobs or things its zone no longer has, the zones laid out afresh since: moved to one that has them,
    // how far along kept, or dropped if none does.)
    const has = (k: ZoneKind, id: QuestId) => zoneQuests(s, k).some(q => q.id === id);
    const fit = gs.filter(g => {
      if (g.where === 'town' || g.status === 'done' || g.status === 'turned' || has(g.where, g.quest)) return true;
      if (g.status === 'offer' && !questsFor(g.where, sideOf(s.townSeed))) return false; // (not taken, in a zone his side has none in: off the board)
      const to = ZONES.find(k => !gs.some(o => o.where === k) && has(k, g.quest));
      if (to) g.where = to;
      return !!to;
    });
    if (fit.length) s.givers = fit;
    // (From before each zone had its board: what was done for the city's is paid, the rest let go; next, a zone of your choosing.)
    if (s.bounty && !old.boards && !fit.some(g => g.risen)) {
      const set = fit.filter(g => !isErrand(g.quest) && g.where !== 'town'), done = set.filter(g => g.status === 'done').length;
      s.givers = fit.filter(g => isErrand(g.quest));
      if (done) s.owed = { quests: done, ...(set.every(g => g.status === 'done') ? { set: true as const } : {}) };
    }
    if (s.bounty && old.owed) s.owed = { quests: num(old.owed.quests, 0), ...(old.owed.set ? { set: true as const } : {}) };
  });
  keep(() => { if (isZone(old.questZone)) s.questZone = old.questZone; });
  keep(() => { if (Array.isArray(old.zoneQuests)) s.zoneQuests = old.zoneQuests.filter(isQuest); });
  keep(() => { if (Array.isArray(old.hereQuests)) s.hereQuests = old.hereQuests.filter(isQuest); });
  keep(() => { if (old.crumb === null || isZone(old.crumb)) s.crumb = old.crumb; });
  keep(() => { s.quests = num(old.quests, s.quests); s.kills = num(old.kills, s.kills); s.xpRun = num(old.xpRun, s.xpRun); if (old.killsBy && typeof old.killsBy === 'object') s.killsBy = { ...old.killsBy }; });
  // (Woken at 55, till 2026-12-30, and still on those first quests: past them, on to the board.)
  const past = typeof old.risen === 'number' && s.level > ZONE_TOP[WAKING.zone]!;
  keep(() => { if (past) { s.givers = s.givers.filter(g => !g.risen); s.sets = 1; stockHere(s); } });
  keep(() => { if (!past && typeof old.risen === 'number' && old.risen >= 0 && old.risen < WAKING.quests.length) s.risen = Math.floor(old.risen); });
  keep(() => { if (s.risen !== undefined && s.givers[0]?.quest !== WAKING.quests[s.risen]) risenQuest(s); });
  keep(() => { if (old.sets) s.sets = num(old.sets, 0); if (old.trainerAt) s.trainerAt = num(old.trainerAt, s.level); if (old.opened) s.opened = true; if (old.took && (ZONES as string[]).includes(old.took)) s.took = old.took; });
  keep(() => {
    const r = old.rift, got = r && soundRift(s, r); if (!got) return;
    if (!r.slain) { // (from before they were counted: what its camps say)
      const rz = zone(zoneSeed(s.townSeed, r.zone)), was: CampState[] = (r.on ? old.camps : (r as { camps?: CampState[] }).camps) ?? [];
      if (!r.on || was.length === rz.camps.length) for (const c of was) for (const k of Object.keys(c.down ?? {})) if (campsOf(rz).get(c.id)?.enemies[+k]) ((got.slain ??= {})[c.id] ??= {})[+k] = -1;
    }
    s.rift = got;
    if (r.on && hereKind(s) === r.zone) { got.on = true; stillSlain(s, zone(s.worldSeed)); }
  });
  keep(() => { if (old.kept && typeof old.kept === 'object') s.kept = Object.fromEntries(Object.entries(old.kept).filter(([id, v]) => typeof v === 'string' && stepOf(id))); });
  keep(() => { if (Array.isArray(old.found)) s.found = [...old.found]; });
  keep(() => { if (hereKind(s) === zoneKind(old.worldSeed!) && (old.hunt === 'villains' || old.hunt === 'rares')) s.hunt = old.hunt; });
  keep(() => { if (Array.isArray(old.told)) s.told = old.told.filter(n => typeof n === 'string'); });
  keep(() => { if (Array.isArray(old.met)) s.met = old.met.filter(n => typeof n === 'string'); });
  keep(() => { if (PROFESSIONS.on && old.picked && typeof old.picked === 'object') s.picked = Object.fromEntries(Object.entries(old.picked).filter(([k]) => isZone(k))); });
  keep(() => { if (old.chests && typeof old.chests === 'object') s.chests = Object.fromEntries(Object.entries(old.chests).filter(([k]) => isZone(k))); });
  // (Its rare elites as they were: one who was up still is, and the rest settled no sooner. Its ticks start again.)
  keep(() => {
    if (!old.rares || typeof old.rares !== 'object') return;
    for (const c of s.camps) delete c.rare;
    s.rares = Object.fromEntries(Object.entries(old.rares).filter(([k, r]) => isZone(k) && r).map(([k, r]) => [k, { ...r, tick: s.tick - Math.max(0, num(old.tick, 0) - num(r.tick, 0)) }]));
    rareStill(s, z);
  });
  keep(() => { if (old.place === null || typeof old.place === 'string') s.place = old.place; });
  keep(() => { if (old.pet && s.pet && old.pet.family === s.pet.family) s.pet.hp = Math.max(1, Math.min(s.pet.maxHp, num(old.pet.hp, s.pet.hp))); });
  keep(() => {
    if (old.phase !== 'dead' && old.phase !== 'ghost') return;
    const c = old.corpse;
    if (!c || !Number.isFinite(c.x) || !Number.isFinite(c.z)) return;
    s.phase = old.phase; s.corpse = { x: c.x, z: c.z };
    if (s.phase === 'dead') { s.player.hp = 0; s.player.pos = { ...s.corpse }; }
  });
  keep(() => layOut(s)); // (the things for gather and use quests, laid out for this layout)
  return s;
}

/** A new character's start (Steve 2026-12-18, as new humans in WoW start at the abbey): in Goldshire, its flight path
 *  known, at the back of the settlement facing its three givers, the first (the Marshal) whose first quest is a simple one on the boars about it; handed in, he
 *  sends you to your class trainer in the city (`trainer`, handed in by tapping the trainer's building), and back there
 *  the gate warden sends you on to Goldshire again (`letter`). */
function intro(s: State) {
  travel(s, 'plains', []);
  (s.recent.paths ??= []).push('plains');
  const g = s.givers.find(g => g.where === 'plains' && g.at === 0);
  if (!g) return;
  // (Only the Marshal to start (Steve 2026-12-19: one quest, then the trainer, then back; three from then on): the other
  // two givers come back once you're back in Goldshire from the city, `held`.)
  const others = s.givers.filter(o => o !== g && o.where === 'plains').map(o => o.quest);
  s.givers = s.givers.filter(o => o === g || o.where !== 'plains');
  s.zoneQuests = (s.zoneQuests ?? []).filter(q => !others.includes(q) && q !== g.quest);
  if (!s.zoneQuests.includes('chiefBoars')) s.zoneQuests.push('chiefBoars');
  Object.assign(g, { quest: 'chiefBoars', intro: true });
  const at = giverAt(s, s.givers.indexOf(g)), z = zone(s.worldSeed), c = z.town ? { x: z.town.x, z: z.town.z } : z.flight.at;
  // (At the back of the settlement, all three givers in view (Steve 2026-12-19: not straight out into the wild with
  // nothing to do); failing that, a few steps from him, between him and the square, facing him.)
  const view = z.town && overlook(z.town);
  const d = sub(c, at), l = len(d) || 1, p = view ? { ...view.at } : { x: at.x + d.x / l * 3, z: at.z + d.z / l * 3 };
  collide(s.worldSeed, p, PLAYER.radius);
  s.player.pos = p; s.player.facing = view ? view.face : angleOf(sub(at, p));
}

/** The Death Knight's start (risen.ts): at the gates of Acherus, the first of their quests in hand. */
function wake(s: State) {
  s.risen = 0; s.givers = [];
  travel(s, WAKING.zone, []);
  const m = zone(s.worldSeed).marks?.find(o => o.kind === WAKING.mark);
  if (m) {
    const p = { x: m.x + Math.sin(m.rot) * WAKING.door, z: m.z + Math.cos(m.rot) * WAKING.door };
    collide(s.worldSeed, p, PLAYER.radius); s.player.pos = p; s.player.facing = m.rot;
  }
  risenQuest(s); layOut(s);
  if (opening(s)) swarm(s);
}
/** The visit to the trainer, as the Death Knight's first quests ask it. */
const risenVisit = (step: number): Giver => ({ quest: 'trainer', have: 1, status: 'done', at: 0, where: 'town', step, risen: true });
/** The quest of the Death Knight's first that `risen` says, taken; past the last, the visit to the trainer. */
function risenQuest(s: State) {
  if (WAKING.quests[s.risen!] === 'trainer') { if (s.trainerAt === undefined || newMove(s)) { s.givers = [risenVisit(s.risen! + 1)]; return; } s.risen!++; } // (been already, and nothing new to learn: on to the next)
  const quest = WAKING.quests[s.risen!];
  if (!quest) { delete s.risen; s.sets = Math.max(1, s.sets ?? 0); s.givers = [risenVisit(1)]; return; }
  s.givers = [{ quest, have: 0, status: 'taken', at: 0, where: WAKING.zone, step: s.risen! + 1, risen: true }];
  takeQuest(s, s.givers[0]);
}
/** One of them done: its pay there and then, something for them at their feet, and the next. */
function riseOn(s: State, ev: GameEvent[], bagFull = false) {
  if (s.givers[0]?.status !== 'done' || s.givers[0].quest === 'trainer') return; // (the visit's done there: visited)
  handIn(s, ev, 0, 0, bagFull);
  dropItem(s, { ...s.player.pos }, ev, BOUNTY.blue, false, false, undefined, true); Object.assign(s.loot[s.loot.length - 1], { lie: BOUNTY.lie, near: true });
  risenNext(s, ev);
}
function risenNext(s: State, ev: GameEvent[]) {
  s.risen!++; const step = s.risen!;
  risenQuest(s); layOut(s);
  ev.push({ type: 'risen', step });
}

/** Whether a quest's mobs stand alone, not in packs (most of its kinds: packSize). */
const loneQuest = (q: QuestDef) => q.from.filter(t => packSize(t, 1) === 1).length > q.from.length / 2;
/** How many a quest asks at your level: slay and loot by QUEST.ramp (never more than its own count, times BOUNTY.more on
 *  the board), and QUEST.lone of that where the mobs stand alone (Steve 2026-12-23); the rest eased below EASY.below. */
function needNow(s: State, q: QuestDef) {
  if (crowded(s, q)) return Math.max(10, Math.round(between(DIABLO.quest, s.level) * (q.kind === 'collect' ? q.chance : 1) / 10) * 10);
  const more = s.bounty ? BOUNTY.more[q.kind] ?? 1 : 1, full = Math.ceil(q.need * more), ramp = QUEST.ramp[q.kind];
  if (!ramp) return Math.ceil(full * (s.level < EASY.below ? QUEST.easy : 1));
  return Math.ceil(Math.min(full, ramp.filter(([l]) => s.level >= l).at(-1)![1]) * (loneQuest(q) ? QUEST.lone : 1));
}
/** Whether a quest asks for a crowd: in Diablo mode, any to slay mobs or loot them (DIABLO.quest: Steve 2026-12-31, "Quests should need 200-500 mobs to slay"). */
const crowded = (s: State, q: QuestDef) => !!s.diablo && killQuest(q);
/** A quest, with how many it needs: what it asked when you took it (Giver.need), or asks now; an assault, with its place in the zone it's given in. */
export const questDef = (s: State, id: QuestId) => {
  const plain = QUESTS.find(q => q.id === id)!, at = plain.assault && (s.givers.find(g => g.quest === id && g.status !== 'turned') ?? s.givers.find(g => g.quest === id)), q = at ? assaultIn(plain, at.where, sideOf(s.townSeed)) : plain, held = s.givers.find(g => g.quest === id && (g.status === 'taken' || g.status === 'done') && g.need !== undefined);
  const need = held?.need ?? needNow(s, q);
  return need === q.need ? q : { ...q, need };
};
/** A giver's quest taken: its count fixed from here on. */
function takeQuest(s: State, g: Giver) {
  const q = QUESTS.find(q => q.id === g.quest)!; g.need = needNow(s, q); markPlain(s, g, q);
  g.status = 'taken'; g.have = 0;
}
/** A quest that asks for a crowd keeps what it would ask without (Giver.plain). */
function markPlain(s: State, g: Giver, q: QuestDef) { if (crowded(s, q)) g.plain = needNow({ ...s, diablo: undefined }, q); else delete g.plain; }
/** What's counted by the mobs' numbers turned to match them as Diablo mode comes and goes, as far along as it was: the quests held, and what's slain in the
 *  dungeon you're in. Each says how it's counted (Giver.plain, Rift.times), so one kept in a save or put by is never turned twice. */
function matchCounts(s: State) {
  for (const g of s.givers) {
    if (g.status !== 'taken' || g.need === undefined) continue;
    const q = QUESTS.find(q => q.id === g.quest), on = !!q && crowded(s, q), was = g.need; if (!q || on === (g.plain !== undefined) && !g.times) continue;
    const plain = g.plain ?? Math.max(1, Math.round(was / (g.times ?? 1)));
    g.need = on ? needNow(s, q) : plain; g.have = Math.min(g.need - 1, on ? Math.ceil(g.have * g.need / was) : Math.floor(g.have * g.need / was));
    delete g.times; if (on) g.plain = plain; else delete g.plain;
  }
  const r = s.rift, was = r?.times ?? 1, now = s.diablo ? DIABLO.pack : 1; if (!r || was === now) return;
  const defs = r.slain && campsOf(zone(zoneSeed(s.townSeed, r.zone)));
  for (const [id, of] of Object.entries(r.slain ?? {})) for (const k of Object.keys(of)) if (of[+k] > 0) { const def = defs!.get(+id); of[+k] = def?.enemies[+k] ? Math.floor(of[+k] * standing(def, +k, s.level, true, now) / standing(def, +k, s.level, true, was)) : 0; }
  if (now > 1) r.times = now; else delete r.times;
}
/** A save from Diablo mode's first build, which didn't say: three times as many to slay then, four times the slain. */
function firstTimes(givers: Giver[], rift?: Rift) {
  if ([...givers, ...(rift ? [rift] : [])].some(o => o.times !== undefined)) return;
  for (const g of givers) if (g.status === 'taken' && QUESTS.find(q => q.id === g.quest)?.kind === 'slay') g.times = 3;
  if (rift) rift.times = 4;
}
/** Quests held in a save from before counts were fixed: fixed at what they ask now, and done if that's already met. */
export function fixCounts(s: State) {
  if (s.diablo) firstTimes(s.givers, s.rift ?? undefined);
  for (const g of s.givers) {
    if (g.need !== undefined || (g.status !== 'taken' && g.status !== 'done') || isErrand(g.quest)) continue;
    const q = QUESTS.find(q => q.id === g.quest); if (!q) continue;
    g.need = g.status === 'done' ? Math.max(1, g.have) : needNow(s, q); if (g.status === 'taken') markPlain(s, g, q);
    if (g.have >= g.need) { g.have = g.need; g.status = 'done'; }
  }
}
/** How near a camp wakes, and how far off it goes back to sleep (m): further for a view that sees further (`State.wake`). */
const wakeOf = (s: State) => s.wake ?? (s.diablo ? DIABLO.wake : CAMP.wake), sleepOf = (s: State) => wakeOf(s) + CAMP.sleep - CAMP.wake;
/** A zone's level just now: yours, held inside its range (ZONE_LEVEL to ZONE_TOP). */
export const zoneLevelOf = (s: State, k: ZoneKind) => s.bounty ? Math.max(levelOf(k), Math.min(ZONE_TOP[k as WildKind] ?? 0, s.level)) : levelOf(k);
/** The level of the mobs where you are: the zone's; in the city and the old world's dungeons yours, another continent's always FAR_LEVEL. */
export const baseOf = (s: State) => { const k = hereKind(s); return s.bounty && !(k in FAR) && (k === 'town' || isRift(k)) ? s.level : zoneLevelOf(s, k); };
/** The level of a quest handed in here: the zone's. (The first Questfall's: yours, within the zone's band.) */
export const questLevelOf = (s: State) => s.bounty ? baseOf(s) : questLevel(baseOf(s), s.level);
/** The level of a quest from zone `k`. */
export const questLevelIn = (s: State, k: ZoneKind) => s.bounty ? zoneLevelOf(s, k) : questLevel(levelOf(k), s.level);
/** Whether you're out in a zone, all of one level (Steve 2026-12-25: "green or red for the whole zone, not that some mobs will be hard"). */
const oneLevel = (s: State) => !!s.bounty && !isRift(hereKind(s));
/** A mob who fights as one of level `as`: that level, but out in the zones the zone's, with the rest of it his `lift`. */
const ranked = (s: State, as: number): { level: number; lift?: number } => { const level = baseOf(s); return oneLevel(s) && as !== level ? { level, lift: as - level } : { level: as }; };
/** The level a mob fights as. */
export const mightOf = (e: Enemy) => e.level + (e.lift ?? 0);

/** The level gear is rolled from (quest rewards, drops): two below the quest level, as when the mobs kept up with you. */
const gearBase = (s: State) => Math.max(1, questLevelOf(s) - 2);

/** Whether a mob is one a quest asks for: an assault's, only those who stand in its place. */
export const askedBy = (s: State, q: QuestDef, e: Enemy) => q.from.includes(e.type) && (!q.assault || !!q.held && campsOf(zone(s.worldSeed)).get(e.camp)?.held === q.held);

/** The quests a zone could offer: those whose mobs it holds enough of in one area to do it there, on average (Steve,
 *  2026-12-18: "enough mobs for a quest in 1 area"; spreadCamps sizes the areas for them), and bosses whose ground it is
 *  (not those set aside, `off`). */
export function zoneQuests(s: State, k: ZoneKind, seed = zoneSeed(s.townSeed, k)): readonly QuestDef[] {
  if (!hasQuests(k) && k !== 'town') return []; // (a dungeon is a rift: no quests)
  const side = sideOf(seed); if (!questsFor(k, side)) return [];
  const cache = questsCache[side], hit = cache.get(k); // (the same for every seed: a zone's one fixed map, a side)
  if (hit) return hit;
  const mobs = zoneMobs(seed), areas = zoneAreas(seed), look = lookOf(k);
  // (A quest's `zones` are looks: Westfall's and Redridge's things are Elwynn's.)
  const has = (q: QuestDef) => ((q.zones as string[]).includes(look) || (q.zones as string[]).includes(k)) && !(q.not as string[] | undefined)?.includes(k);
  const out = QUESTS.filter(q => q.off ? false : q.kind === 'boss' ? q.in === k // (a zone's own guardian)
    : q.kind === 'wanted' ? q.in === k && (!q.side || q.side === side)
    : q.assault ? !!assaultAt(k, side, q.assault)
    : killQuest(q) ? !(q.zones && !has(q)) && !(q.not as string[] | undefined)?.includes(k) && areas.some(a => a.filter(e => q.from.includes(e)).length >= q.need / q.chance)
    // (Things in the world: in the zones they're found in, round the camps of their mobs if they lie by camps.)
    : (!q.zones || has(q)) && (q.lie !== 'camps' || mobs.filter(e => q.from.includes(e)).length >= NODE.camps));
  cache.set(k, out);
  return out;
}
const questsCache = { alliance: new Map<ZoneKind, QuestDef[]>(), horde: new Map<ZoneKind, QuestDef[]>() };

/** How hard a quest in a zone is: the lowest camp tier you could do it at (its kills all from camps of that tier or
 *  below in one area, on average; things lying by camps, by that many of its mobs), a boss the top, a villain RAMP.wanted,
 *  anything else (errands, things in the open or at landmarks) the easiest. */
export function questTier(q: QuestDef, seed: number) {
  const top = RAMP.tiers - 1;
  if (q.kind === 'boss') return top;
  if (q.kind === 'wanted') return RAMP.wanted;
  if (q.assault) return assaultAt(zoneKind(seed), sideOf(seed), q.assault)?.tier ?? top;
  const enough = killQuest(q) ? q.need / q.chance : q.lie === 'camps' ? NODE.camps : 0;
  if (!enough) return 0;
  const areas = killQuest(q) ? zoneTiers(seed) : [zoneTiers(seed).flat()];
  for (let t = 0; t < top; t++) if (areas.some(a => a.filter(e => e.tier <= t && q.from.includes(e.type)).length >= enough)) return t;
  return top;
}

/** The quests move: to a zone open at your level (ZONE_LEVEL) they've never been in, if there is one (the one opened
 *  earliest: a zone newly opened is where they go next, WoW's way on); else one picked at random, leaning hard away from
 *  those flown to lately (FRESH), never the one they were just in while another is open; and three quests from its
 *  settlement's three givers (`freshQuest`). A new character, never flown anywhere yet, starts in the starting zone
 *  (code name plains: Elwynn and Westfall's, Steve 2026-12-15). */
function newQuests(s: State, first = false) {
  const can = (k: ZoneKind) => zoneQuests(s, k).filter(q => !first || q.kind !== 'boss');
  const was = first ? null : s.questZone, open = ZONES.filter(k => zoneOpen(s, k));
  let zones = open.filter(k => k !== was && can(k).length >= GIVER_SPOTS);
  if (!zones.length) zones = open.filter(k => k !== was && can(k).length);
  if (!zones.length) zones = open.filter(k => can(k).length); // (only one open: the quests stay)
  const been = s.recent.been ??= [], fresh = zones.filter(k => !been.includes(k)).sort((a, b) => ZONE_LEVEL[a as WildKind] - ZONE_LEVEL[b as WildKind]);
  const zw = (k: ZoneKind) => freshness(s.recent.zones.indexOf(k as Recent['zones'][number]), FRESH.zoneFloor);
  let r: number; [r, s.seed] = rand(s.seed);
  const to = first && !s.recent.zones.length ? 'plains' : fresh[0] ?? zones[pickWeighted(zones.map(zw), r)] ?? 'plains';
  if (!been.includes(to)) been.push(to);
  // (Kept: the quests you have on, wherever they're from, and the givers of the zone you're in if it wasn't the quest zone.)
  const here = hereKind(s);
  // (Moved on by a level gained, standing in the zone they were in: its givers' offers stay, as WoW's.)
  s.givers = s.givers.filter(g => g.status === 'taken' || g.status === 'done' || (g.where === here && here !== to && (here !== was || g.status === 'offer')));
  if (here === was && here !== to) s.hereQuests = [...(s.zoneQuests ?? [])];
  s.questZone = to; s.zoneQuests = [];
  stock(s, to, to === here ? s.worldSeed : undefined);
}

/** A zone's three givers each offer a quest (those not already holding one of yours, or done for the quest zone):
 *  judged on the layout you're in (`seed`), or the town-seed layout for the quest zone from afar. */
function stock(s: State, k: ZoneKind, seed?: number) {
  if (held(s, k)) return;
  for (let at = 0; at < GIVER_SPOTS; at++) {
    if (s.givers.some(g => g.where === k && g.at === at)) continue;
    const quest = freshQuest(s, k, seed);
    if (!quest) break;
    usedIn(s, k).push(quest);
    s.givers.push({ quest, have: 0, status: 'offer', at, where: k, step: 1, rewards: rollRewards(s) });
  }
}

/** A new character's Goldshire: only the Marshal till his boars and the visit to your trainer are done (his part 3 on)
 *  and you're back (Steve 2026-12-19); the other two givers offer theirs on your return. */
const held = (s: State, k: ZoneKind) => s.givers.some(g => (g.intro && g.where === k && (g.step ?? 1) < 3) || (g.quest === 'trainer' && g.status !== 'turned')); // (and nowhere else while the visit to your trainer is out: the one quest then (Steve 2026-12-19))

/** The quests a zone's givers have given: the quest zone's since the quests came there, any other's this visit. */
const usedIn = (s: State, k: ZoneKind) => k === s.questZone && !s.bounty ? (s.zoneQuests ??= []) : (s.hereQuests ??= []);

/** Landing in a wild zone (every zone has quests, Steve 2026-12-17): offers elsewhere are dropped (but the quest
 *  zone's, kept till it moves) and this zone's givers each offer a fresh one, judged on this layout; the quest zone's
 *  keep where they were. */
function arrive(s: State) {
  const here = hereKind(s);
  if (!s.bounty) s.givers = s.givers.filter(g => g.status === 'taken' || g.status === 'done' || g.where === s.questZone); // (Last Stand: the board's kept)
  if (here === 'town') return;
  if (here !== s.questZone) s.hereQuests = [];
  if (!s.bounty) stock(s, here, here === s.questZone ? undefined : s.worldSeed);
  else { s.questZone = here; stockHere(s); } // (the zone you're questing in, till you land in another: what its board has had up counts all the while)
  layOut(s);
  if (opening(s) && !s.rift?.on) swarm(s);
}
/** Whether this is a new character still on their first quest (OPENING). */
const opening = (s: State) => !!s.bounty && s.level === 1 && !s.sets && !s.opened;
/** The nearest camp of the quest's here is the opening's easy one: the one the quest arrow leads to. (A Death Knight's first is to gather: the nearest of any.) */
function swarm(s: State) {
  for (const c of s.camps) delete c.swarm;
  const z = zone(s.worldSeed), from = s.risen !== undefined ? z.camps.flatMap(d => d.enemies) : s.givers.filter(g => (g.status === 'taken' || g.status === 'offer') && g.where === hereKind(s)).flatMap(g => { const q = questDef(s, g.quest); return killQuest(q) ? q.from : []; });
  const all = z.camps.filter(d => !d.boss && !d.who && d.enemies.length === 1 && from.includes(d.enemies[0]) && grows(d.enemies[0]));
  const close = all.filter(d => !ENEMIES[d.enemies[0]].ranged), near = close.length ? close : all; // (those who come to you, if there are any: not a ring of casters)
  if (!near.length) return;
  const by = route(z, s.player.pos, near), to = by?.target ?? near[0], def = near.find(d => d.x === to.x && d.z === to.z) ?? near[0];
  const c = s.camps.find(c => c.id === def.id);
  if (!c) return;
  c.swarm = true; delete c.rare;
}

/** The zone you're in, if it has a quest board for you: a settlement's, where your side has quests (questsFor). */
const boardZone = (s: State): ZoneKind | null => { const k = hereKind(s); return s.bounty && k !== 'town' && hasQuests(k) && questsFor(k, sideOf(s.townSeed)) ? k : null; };
/** Three quests up on the board of the zone you're in, if it's bare, you hold none of its and it has any for your level. */
function stockHere(s: State) {
  const k = boardZone(s);
  if (!k || s.risen !== undefined) return;
  // (Its three up but none taken, and its boss now all there is to do: he's put up in place of the last.)
  const up = s.givers.filter(g => g.where === k), boss = up.length && up.every(g => g.status === 'offer') ? bossNext(s, k) : null;
  if (boss && zoneOpen(s, k)) { usedIn(s, k).push(boss); up[up.length - 1].quest = boss; }
  if (!up.some(g => g.status !== 'turned') && zoneOpen(s, k)) { s.givers = s.givers.filter(g => g.where !== k); stockBoard(s, k); if (opening(s)) swarm(s); }
}
/** Every place in the zone you're in found (a dungeon has none to find). */
const allFound = (s: State, z: Zone) => isRift(z.kind) || placesOf(z).every((_, i) => exploredIn(s, z.kind).includes(i));
/** The boss quest of the zone you're in, if it's next on the board whatever the dice (Steve 2026-12-28: "if that quest hasn't come up and
 *  the player has everything else, have that quest come up next"): him never slain, every place found. Neither the rare elites (who wait
 *  for him in turn: raresOwed) nor companions and mounts, which are for farming, hold him back. */
function bossNext(s: State, k: ZoneKind): QuestId | null {
  if (!slain || !s.bounty || k !== hereKind(s) || s.quests < GIVER_SPOTS || !allFound(s, zone(s.worldSeed))) return null;
  const q = zoneQuests(s, k).find(q => q.kind === 'boss');
  return q && !slain[q.from[0]] && !s.givers.some(g => g.quest === q.id) ? q.id : null;
}
/** A zone's board filled (Steve 2026-12-25: "Each zones settlement will have a bounty board, giving players 3 quests for that
 *  zone"): BOUNTY.board quests to fight for (BOUNTY.kinds), never two on the same mobs, nor on those of the set before
 *  (Steve 2026-12-19: "slay kobolds then next loot candle sticks from them") while there are others. */
export function stockBoard(s: State, k: ZoneKind) {
  const seed = zoneSeed(s.townSeed, k), first = opening(s), used = usedIn(s, k), passed: QuestId[] = [], def = (id: QuestId) => QUESTS.find(q => q.id === id)!;
  const fits = (q: QuestDef, strict: boolean) => BOUNTY.kinds.includes(q.kind) && (!first || killQuest(q) && !q.assault && (!strict || q.from.every(t => grows(t))));
  const boss = bossNext(s, k);
  if (boss) { used.push(boss); s.givers.push({ quest: boss, have: 0, status: 'offer', at: 0, where: k, step: 1 }); }
  const lately = new Set(s.recent.quests.slice(0, BOUNTY.board).flatMap(id => def(id)?.from ?? []));
  for (let tries = 0; tries < BOUNTY.tries; tries++) {
    const up = s.givers.filter(g => g.where === k && g.status !== 'turned');
    if (up.length >= BOUNTY.board) break;
    const id = freshQuest(s, k, seed); if (!id) break;
    const q = def(id), mobs = new Set(up.flatMap(g => def(g.quest).from));
    used.push(id);
    if (!fits(q, tries < BOUNTY.fresh) || up.some(g => g.quest === id) || q.from.some(e => mobs.has(e)) || tries < BOUNTY.fresh && q.from.some(e => lately.has(e))) { passed.push(id); continue; }
    s.givers.push({ quest: id, have: 0, status: 'offer', at: up.length, where: k, step: 1 });
  }
  for (const id of passed) used.splice(used.lastIndexOf(id), 1); // (passed over this time: still to come)
}
/** The quests of a save as they should be: errands in the city, and up to three fighting ones a zone that has any for
 *  your side (Steve 2026-12-25); the board where you are filled if it's bare. */
export function tidyBounties(s: State) {
  slain = undefined; // (whoever's world this is, their kills come with the first step)
  const n = new Map<ZoneKind, number>(), side = sideOf(s.townSeed);
  if (s.sets) s.trainerAt ??= s.level; // (a save from before it was kept: counted from now)
  s.givers = s.givers.filter(g => {
    if (g.risen || isErrand(g.quest) && g.where === 'town') return true;
    if (g.where === 'town' || !hasQuests(g.where) || !questsFor(g.where, side) || !QUESTS.some(q => q.id === g.quest && BOUNTY.kinds.includes(q.kind))) return false;
    n.set(g.where, (n.get(g.where) ?? 0) + 1); return n.get(g.where)! <= BOUNTY.board;
  });
  stockHere(s);
}
/** Whether any of the quests from a zone is done, and whether all those not handed in yet are. */
const anyDone = (s: State, k: ZoneKind | null) => s.givers.some(g => g.where === k && !g.risen && g.status === 'done');
export const allDone = (s: State, k: ZoneKind | null) => anyDone(s, k) && s.givers.every(g => g.where !== k || g.risen || g.status === 'done' || g.status === 'turned');
/** Whether one from the zone you're in is done, to hand in at its board (Steve 2026-12-26: one at a time if you like). */
export const bountiesReady = (s: State) => anyDone(s, boardZone(s));
/** Whether the board where you are is the next thing to do: nothing left but to hand in, or new ones and none under way here. */
export const boardCalls = (s: State) => { const k = boardZone(s); return !!k && (allDone(s, k) || s.givers.some(g => g.where === k && g.status === 'offer') && !s.givers.some(g => g.where === k && g.status === 'taken')); };
/** The zones whose quests you hold. */
export const bountyZones = (s: State): ZoneKind[] => [...new Set(s.givers.filter(g => (g.status === 'taken' || g.status === 'done') && !isErrand(g.quest)).map(g => g.where))];

/** Where the quest board stands: in a zone's settlement, by its flight master. */
export function boardAt(s: State): Vec | null {
  const at = boardZone(s) && zone(s.worldSeed).town?.board; return at ? { ...at } : null;
}
/** A new character's next moves waiting at the trainer (to level 6): worth the visit (Steve 2026-12-23). */
export const newMove = (s: Pick<State, 'cls' | 'level' | 'trained'>) => s.level <= 6 && !!s.trained && CLASS_ABILITIES[s.cls ?? 'knight'].some(id => ABILITIES[id].level > 1 && ABILITIES[id].level <= s.level && !s.trained!.includes(id));
/** The zone's quests that are done, handed in at its board (Steve 2026-12-26: "Allow players to turn in 1 quest at a time"; "Quests only give
 *  xp but after 3 it also drops an item"; then "Also give coins for quests"): their XP and coin, and with the last of the three ONE item falling out of the board onto the ground
 *  beside it, a green or (rarer) a blue, its light the colour of it; no rewards to pick. Then the next three. (`only`: just that quest.) */
function handInBounties(s: State, ev: GameEvent[], bagFull = false, only?: QuestId | null) {
  const at = boardAt(s);
  if (!at || !bountiesReady(s)) return;
  const k = hereKind(s);
  s.givers.forEach((g, i) => { if (g.where === k && g.status === 'done' && (!only || g.quest === only)) handIn(s, ev, i, 0); });
  if (s.givers.some(g => g.where === k && g.status !== 'turned')) return;
  for (let n = 0; n < BOUNTY.cache; n++) { dropItem(s, { x: at.x + BOUNTY.drop, z: at.z + 1 }, ev, BOUNTY.blue, false, false, undefined, true); Object.assign(s.loot[s.loot.length - 1], { lie: BOUNTY.lie, near: true }); } // (near: yours once its moment's up, wherever you've gone: the arrow leads off the other way)
  s.givers = s.givers.filter(g => g.where !== k);
  // Something to do in the city, kept in the log till you're next there (Steve 2026-12-20): after the first set, a visit to
  // your trainer, then only once you've gone TRAINER_CALL levels without one (Steve 2026-12-28); the bag full, to the market.
  const errands: QuestId[] = [...(!s.sets || s.level - (s.trainerAt ?? s.level) >= TRAINER_CALL ? ['trainer' as const] : []), ...(bagFull ? ['market' as const] : [])];
  s.sets = (s.sets ?? 0) + 1;
  for (const quest of errands) if (!s.givers.some(g => g.quest === quest)) s.givers.push({ quest, have: 1, status: 'done', at: 0, where: 'town', step: 1 });
  s.hereQuests = s.hereQuests?.slice(-2 * BOUNTY.board); // (all but the last two sets may come up again)
  stockHere(s);
  ev.push({ type: 'bountiesDone', zone: k });
}
/** Quests done for the city's board before each zone had its own (carryOver): paid, with the item if all three were. */
function settle(s: State, ev: GameEvent[]) {
  const o = s.owed!; delete s.owed;
  gainXp(s, Math.round(QUEST.xp * mobScale(s.level).xp * (o.quests * QUEST.pays + (o.set ? BOUNTY.xp : 0))), s.player.pos, ev, true);
  if (o.set) { dropItem(s, { ...s.player.pos }, ev, BOUNTY.blue, false, false, undefined, true); Object.assign(s.loot[s.loot.length - 1], { lie: BOUNTY.lie, near: true }); }
}
/** Last Stand's errands in the city (`trainer`: learn what's new; `market`: sell, the bag full), done on opening the building. */
export const isErrand = (q: QuestId) => q === 'trainer' || q === 'market';
/** You opened your trainer's building or the market: the errand there done. */
function visited(s: State, where: 'trainer' | 'market', ev: GameEvent[]) {
  if (where === 'trainer') s.trainerAt = s.level;
  s.givers = s.givers.filter(g => g.quest !== where);
  if (where === 'trainer' && s.risen !== undefined && WAKING.quests[s.risen] === 'trainer') risenNext(s, ev);
}

/** A quest for one of a zone's givers: one it holds the mobs for that the givers haven't given since the quests came
 *  here (so none twice), at random leaning away from those taken lately; one boss at most, and none in a run's first
 *  three (a run starts on ordinary quests). Null: the zone has no fresh ones left. */
export function freshQuest(s: State, k: ZoneKind, seed?: number, chain: { prev?: QuestDef; before?: QuestDef; near?: EnemyType[]; deliver?: boolean } = {}): QuestId | null {
  const used = [...usedIn(s, k), ...s.givers.filter(g => g.status !== 'turned').map(g => g.quest)], kindOf = (id: QuestId) => QUESTS.find(q => q.id === id)!.kind, isBoss = (id: QuestId) => kindOf(id) === 'boss';
  // (One named enemy a set, the boss or a villain; none in the first three, as with bosses.)
  const oneUp = s.quests < GIVER_SPOTS || s.givers.some(g => g.where === k && (isBoss(g.quest) || kindOf(g.quest) === 'wanted'));
  const few = !!s.bounty && zoneQuests(s, k, seed).filter(q => BOUNTY.kinds.includes(q.kind)).length < BOUNTY.board; // (Moonglade: Omen and his Minions are all it has)
  const bossOk = few || !oneUp && !(s.bounty ? [...s.givers.filter(g => g.where === k).map(g => g.quest), ...s.recent.quests.slice(0, BOUNTY.board)] : used).some(isBoss); // (on a board: none in the set before)
  const all = zoneQuests(s, k, seed).filter(q => !(q.kind === 'wanted' && oneUp)).filter(q => q.kind === 'boss' && bossOk && s.bounty && !s.givers.some(g => g.quest === q.id) || !used.includes(q.id) && (q.kind !== 'boss' || bossOk));
  // A follow-up (CHAIN): now and then an errand to someone out at a landmark; else the story goes on: likelier on the
  // same mobs as the quest before, or (after an errand) on the mobs round the landmark it went to.
  const errands = chain.deliver ? all.filter(q => q.kind === 'deliver') : [];
  let r: number;
  if (errands.length) { [r, s.seed] = rand(s.seed); if (r < CHAIN.deliver) { [r, s.seed] = rand(s.seed); return errands[Math.floor(r * errands.length)].id; } }
  // (One gather quest on at a time (Steve 2026-12-18: not two "retrieve the stolen goods" side by side): while a giver
  // has one on offer or under way, the others' are slaying or looting from the slain.)
  const gathering = s.givers.some(g => g.status !== 'turned' && QUESTS.find(q => q.id === g.quest)?.kind === 'gather');
  let left = all.filter(q => q.kind !== 'deliver' && !(gathering && q.kind === 'gather'));
  // (A zone's fresh quests run out before its givers do (CHAIN.steps): then more of the same work, as WoW's "more of
  // them" follow-ups, never one a giver has on now.)
  if (!left.length) left = zoneQuests(s, k, seed).filter(q => q.kind !== 'deliver' && q.kind !== 'boss' && !(q.kind === 'wanted' && oneUp) && !(gathering && q.kind === 'gather') && !s.givers.some(g => g.status !== 'turned' && g.quest === q.id));
  if (!left.length) return null;
  // At your level (RAMP, Steve 2026-12-18: "based on my current level"): the hardest tier whose mobs are no higher than
  // you, those at or below it, if any (else the easiest left); the other sort (fights or things) if only it has any.
  // A settlement's board draws on all of its zone's quests alike: every mob there is of one level (Steve 2026-12-25).
  const every = !!s.bounty;
  const tierOf = new Map(left.map(q => [q.id, every ? 0 : questTier(q, seed ?? zoneSeed(s.townSeed, k))]));
  const base = levelOf(k), aim = every ? 0 : Array.from({ length: RAMP.tiers }, (_, t) => t).filter(t => campLevel(base, t) <= s.level).pop() ?? 0;
  const easy = (l: QuestDef[]) => l.some(q => tierOf.get(q.id)! <= aim);
  // Never two quests on the same mobs in a row (Steve 2026-12-19: "slay kobolds then next loot candle sticks from them
  // ... feels like you're re doing the same quest"): not on the mobs of the giver's quest before (or, after an errand,
  // the one before that), while anything else is left; and, where there's still a choice, not on the mobs another
  // giver has on offer or under way, so the board doesn't hand out the same mobs twice at once.
  // (Mobs that share a camp count as the same: skeleton mages after skeletons is the same graveyard again.)
  const mobsOf = (l: (QuestDef | undefined)[]) => new Set(l.flatMap(q => campMates(q?.from ?? [])));
  const prior = mobsOf([chain.prev, chain.prev?.kind === 'deliver' ? chain.before : undefined]);
  const busy = mobsOf(s.givers.filter(g => g.status !== 'turned' && g.where === k).map(g => QUESTS.find(q => q.id === g.quest)));
  for (const fl of [prior, busy]) { const other = left.filter(q => !q.from.some(e => fl.has(e))); if (other.length && (easy(other) || !easy(left))) left = other; } // (never at the cost of quests at your level)
  // Most quests are to slay mobs or loot their bodies (Steve, 2026-12-17: 3 in 4): objects in the world now and then.
  const fights = left.filter(q => killQuest(q) || q.kind === 'boss' || q.kind === 'wanted'), things = left.filter(q => !killQuest(q) && q.kind !== 'boss' && q.kind !== 'wanted');
  if (fights.length && things.length) { [r, s.seed] = rand(s.seed); left = r < CHAIN.fight ? fights : things; if (!easy(left)) left = left === fights ? (easy(things) ? things : fights) : (easy(fights) ? fights : things); }
  const cap = Math.max(aim, Math.min(...left.map(q => tierOf.get(q.id)!)));
  left = left.filter(q => tierOf.get(q.id)! <= cap);
  if (left.some(q => tierOf.get(q.id)! >= aim)) left = left.filter(q => tierOf.get(q.id)! >= aim); // (none of the camps you've outgrown while there's work at yours)
  const villains = left.filter(q => q.kind === 'wanted').length;
  const ramp = (q: QuestDef) => every && q.kind === 'boss' ? RAMP.boss : every && q.kind === 'wanted' ? RAMP.villains / villains : (q.assault ? RAMP.assault : 1) * RAMP.below ** (cap - tierOf.get(q.id)!);
  const kin = (q: QuestDef) => chain.near && q.from.some(e => chain.near!.includes(e)) ? CHAIN.local : 1;
  [r, s.seed] = rand(s.seed);
  return left[pickWeighted(left.map(q => freshness(s.recent.quests.indexOf(q.id), FRESH.questFloor) * kin(q) * ramp(q)), r)].id;
}

/** A quest's rewards to choose from (CHAIN.rewards, shown on its card from the start): items of your own class, each a
 *  different kind of piece where it can be (pieces you're missing likelier, as drops), all greens (Steve 2026-12-18:
 *  blues come only from mobs). */
function rollRewards(s: State): Item[] {
  const out: Item[] = [];
  for (let n = 0; n < CHAIN.rewards; n++) {
    let item!: Item;
    for (let t = 0; t < 8; t++) {
      [item, s.seed] = rollItem(s.seed, gearBase(s), s.nextId, 'green', s.level, s.cls ?? 'knight', s.have, s.level < LOOT.starterBelow, s.shot, undefined, s.held); // (below level 6: Recruit's pieces you're missing, the first set)
      if (!out.some(o => o.kind === item.kind)) break;
    }
    s.nextId++; out.push(item);
  }
  return out;
}

/** Grey junk (Steve, 2026-12-17: "have some mobs drop greys. These will sell for money and clog up bags"): a kill's
 *  chance (MONEY.junkChance, junkDungeon in a dungeon or raid; a boss or rare elite always) of a piece into its body, one of what WoW's own leaves there (greysOf). Drawn
 *  from a number of the kill's own, so the run's other rolls come out as they did. */
function rollJunk(s: State, e: Enemy, ev: GameEvent[]) {
  const big = isBoss(e.type) || !!e.rare || !!e.named;
  let r: number, seed = (s.seed ^ Math.imul(e.id + 1, 0x9e3779b1)) | 0;
  [r, seed] = rand(seed);
  const chance = isRift(hereKind(s)) ? MONEY.junkDungeon : MONEY.junkChance;
  if (!big && r >= chance) return;
  [r, seed] = rand(seed); const { name, icon } = greyFor(hereKind(s), e.type, r);
  [r, seed] = rand(seed); const value = Math.max(1, Math.round(MONEY.junk(e.level) * (1 + (r * 2 - 1) * MONEY.spread) * (big ? MONEY.junkBoss : MONEY.junkPer / chance)));
  intoBody(s, e, { id: s.nextId++, kind: 'junk', name, level: e.level, rarity: 'poor', value, icon, suffixes: [], stats: {} }, ev);
}

/** A companion found (companions.ts): yours at once, never again. */
function foundPet(s: State, id: CompanionId | null, pos: Vec, ev: GameEvent[]) {
  if (!id || s.pets?.includes(id)) return;
  (s.pets ??= []).push(id); ev.push({ type: 'companion', id, pos: { ...pos } });
}

/** A rare mount found (mounts.ts), the same way. */
function foundMount(s: State, id: ReturnType<typeof mountDrop>, pos: Vec, ev: GameEvent[]) {
  if (!id || s.mounts?.includes(id)) return;
  (s.mounts ??= []).push(id); ev.push({ type: 'mountFound', id, pos: { ...pos } });
}

/** Loose copper (MONEY.coin) into the body of one of the folk who carry it (COIN_FOLK), from a number of the kill's
 *  own (as rollJunk's). */
function rollCoin(s: State, e: Enemy, ev: GameEvent[]) {
  if (!COIN_FOLK.has(e.type)) return;
  const big = isBoss(e.type) || !!e.rare || !!e.named;
  let r: number, seed = (s.seed ^ Math.imul(e.id + 7, 0x85ebca6b) ^ 0x5bd1e995) | 0;
  [r, seed] = rand(seed);
  if (!big && r >= MONEY.coinChance) return;
  [r, seed] = rand(seed);
  const coin = Math.max(1, Math.round(MONEY.coin(e.level) * (1 + (r * 2 - 1) * MONEY.coinSpread) * (big ? MONEY.junkBoss : 1) * (1 + RIFT_LOOT.coin * (riftLootTier(hardIn(s)) - 1))));
  if (s.bounty) ev.push({ type: 'coin', amount: coin, pos: { ...e.pos } }); else e.coin = coin; // (Questfall: straight into your purse)
}

/** Room left in your bag this tick (from Input.bagRoom; set by step, used up by what goes straight in). */
let bagRoom = Infinity;
/** The greys with room in a stack, and whether greys are left behind, this tick (Input.stacks, noJunk). */
let stacks: string[] = [], noJunk = false;
/** The rare elites slain by any of the player's characters, by name (Input.raresGot). */
let raresGot: Record<string, number> = {};
/** The named villains slain, by name (Input.villainsGot). */
let villainsGot: Record<string, number> = {};
/** What the character has slain, by kind (Input.slain); not known till the first step. */
let slain: Record<string, number> | undefined;
const stacksUp = (item: Item) => (item.count ?? 1) === 1 && item.kind === 'junk' && stacks.includes(item.name);
const leftBehind = (item: Item) => noJunk && item.kind === 'junk';
/** Make room in the bag for an item, if there is any (a grey with a stack to go on needs none). */
function stow(item: Item) {
  if (stacksUp(item)) return true;
  if (bagRoom <= 0) return false;
  bagRoom--; return true;
}

/** Gear a mob drops goes into its body, to be looted with the rest (Steve, 2026-12-17: looted, not dropped on the ground).
 *  Questfall (Steve, 2026-12-20): grey junk goes straight into your bag (into the body only with the bag full); a green or
 *  better lands on the ground in its light, to be walked over. */
function intoBody(s: State, body: Enemy, item: Item, ev: GameEvent[]) {
  if (leftBehind(item)) return;
  if (s.bounty) {
    if (item.rarity !== 'poor') { dropItem(s, body.pos, ev, 0, false, false, item); s.loot[s.loot.length - 1].lie = ARPG.lie; return; }
    if (stow(item)) take(s, item, ev);
    else { dropItem(s, body.pos, ev, 0, false, false, item); s.loot[s.loot.length - 1].lie = ARPG.lie; } // (the bag full: on the ground, there till you leave the zone (Steve 2026-12-20))
    return;
  }
  (body.items ??= []).push(item);
  ev.push({ type: 'bodyDrop', id: body.id, pos: { ...body.pos }, item });
}

/** An ordinary quest's XP (`base` of it: QUEST.xp for a whole one) at the quests' level just now; below QUEST.early, half a level's at most. */
export const questXpOf = (s: State, base: number, cut = true) => { const ql = questLevelOf(s), xp = Math.round(base * mobScale(ql).xp * xpFor(ql, s.level, true, oneLevel(s)) * (cut ? outgrownCut(s) : 1)); return s.level < QUEST.early ? Math.min(xp, Math.round(xpToNext(s.level) * QUEST.earlyMost)) : xp; }; // (the first levels: half a level a quest at most, QUEST.early)
/** (The first Questfall's:) XP from mobs and quests where you are, in a zone you've outgrown: `MOB.outgrown` of it. As it's played, the colour says it all (`xpFor`). */
export const outgrownCut = (s: State) => s.bounty || hereKind(s) === 'town' ? 1 : outgrownXp(baseOf(s), s.level);
/** A giver's quest's XP handed in: QUEST.pays of the table's, the same in every zone, and a board quest's share of its set's (BOUNTY.xp). */
export const giverXp = (s: State, g: Giver) => (g.plain !== undefined || g.status !== 'done' && crowded(s, questDef(s, g.quest)) ? DIABLO.pay : 1) * questPay(s, g);
const questPay = (s: State, g: Giver) => g.quest === 'letter' ? questXpOf(s, QUEST.xp * CHAIN.crumb, false) : questXpOf(s, questDef(s, g.quest).xp * QUEST.pays + (s.bounty && !g.risen ? QUEST.xp * BOUNTY.xp / BOUNTY.board : 0)); // (the gate warden's letter: the breadcrumb's)
/** How many quests you have on (taken, or done and not yet handed in): at most QUEST.log. */
export const questsOn = (s: State) => s.givers.filter(g => g.status === 'taken' || g.status === 'done').length;

/** The weight of something `rank` places back among the recent (−1: not among them): FRESH. */
const freshness = (rank: number, floor: number) => rank < 0 ? 1 : 1 - (1 - floor) * FRESH.regrow ** rank;

/** Which of some weights a roll `r` (0..1) lands on. */
function pickWeighted(w: number[], r: number) {
  let t = r * w.reduce((a, b) => a + b, 0);
  for (let k = 0; k < w.length; k++) if ((t -= w[k]) < 0) return k;
  return w.length - 1;
}

/** Something just done goes to the front of its recent list (once), the list kept to `max`. */
const remember = <T>(l: T[], x: T, max: number) => { const k = l.indexOf(x); if (k >= 0) l.splice(k, 1); l.unshift(x); l.length = Math.min(l.length, max); };

/** Your class's trainer's building in the city (trainerPiece). */
export const trainerOf = (s: State) => townOf(s).pieces.find(q => q.kind.startsWith(trainerPiece(s.cls, cityOf(s.townSeed)))) ?? null;

/** Where a quest giver stands: in their zone's settlement (only there, so only while you're in that zone). */
export const giverAt = (s: State, k: number): Vec => { const g = s.givers[k], m = g && awayAt(g); return m ? contactAt(s.worldSeed, m) : zone(s.worldSeed).town?.givers[g?.at ?? k] ?? zone(s.worldSeed).flight.at; };
/** Whether a giver stands in the zone you're in. */
export const giverHere = (s: State, k: number) => !s.bounty && !!s.givers[k] && s.givers[k].where === hereKind(s) && !!zone(s.worldSeed).town; // (the board's quests have no one out in the zones (Steve 2026-12-20))
/** Whether you're in a zone with quest givers (any wild zone's settlement). */
export const atQuests = (s: State) => s.givers.some((_, k) => giverHere(s, k));

/** Speak to a quest giver (within reach): take the quest they offer, or hand in the one that's done (with the reward
 *  picked: `pick`). */
function talk(s: State, k: number, ev: GameEvent[], pick = 0, bagFull = false) {
  const g = s.givers[k];
  // (The visit to your class trainer: handed in at the trainer's building in the city, tapped there.)
  if (g?.quest === 'trainer' && g.status === 'done') {
    if (hereKind(s) === 'town') { handIn(s, ev, k, pick, bagFull); if (!s.givers.some(o => o.quest === 'letter')) s.givers.push({ quest: 'letter', have: 0, status: 'offer', at: 0, where: 'town', step: 1 }); layOut(s); }
    return;
  }
  const at = g && giverHere(s, k) && giverAt(s, k);
  if (!g || !at || len(sub(at, s.player.pos)) > HEARTH.talk) return;
  if (g.quest === 'trainer' && g.status === 'offer') {
    if (questsOn(s) >= QUEST.log) { ev.push({ type: 'questLogFull' }); return; }
    g.status = 'done'; g.have = 1; remember(s.recent.quests, g.quest, FRESH.quests);
    ev.push({ type: 'questAccept', id: g.quest, giver: k });
    return;
  }
  // (The gate warden's letter: carried as the breadcrumb is, delivered walking into the settlement it's for. It takes
  // no room in the log.)
  if (g.quest === 'letter') {
    if (g.status !== 'offer') return;
    g.status = 'turned'; s.crumb = 'plains'; // (Goldshire's)
    ev.push({ type: 'questAccept', id: g.quest, giver: k });
    return;
  }
  if (g.status === 'offer' && questsOn(s) >= QUEST.log) { ev.push({ type: 'questLogFull' }); return; }
  if (g.status === 'offer') {
    takeQuest(s, g); remember(s.recent.quests, g.quest, FRESH.quests);
    // An errand: carried to whoever's out at a landmark well away, handed in to them (who then has quests of their own).
    if (questDef(s, g.quest).kind === 'deliver') {
      if (!g.dest) { let r: number; [r, s.seed] = rand(s.seed); g.dest = destFor(s.worldSeed, at, r) ?? undefined; }
      if (g.dest) { g.have = 1; g.status = 'done'; }
    }
    ev.push({ type: 'questAccept', id: g.quest, giver: k });
    layOut(s);
  }
  else if (g.status === 'done') handIn(s, ev, k, pick, bagFull);
}

/** Whoever a giver is now: someone out at a landmark (an errand's, taken to them to hand in), or null: one of the
 *  settlement's. Every quest is offered in the settlement (Steve 2026-12-18); only errands are handed in out there. */
export const awayAt = (g: Giver): MarkKind | null => (g.status === 'done' && g.dest) || null;

/** The things in the world for the gather and use quests you have on in the zone you're in: laid out afresh in a new
 *  layout, as many as each still wants (a gather quest's a few spare); those of quests done or given up go. */
function layOut(s: State) {
  const here = hereKind(s);
  if (s.nodes?.seed !== s.worldSeed) s.nodes = { seed: s.worldSeed, list: [] };
  const want = s.givers.filter(g => g.status === 'taken' && g.where === here && g.have < questDef(s, g.quest).need);
  // (What you plant (waymarkers, snares) stays standing while you're in the zone; the rest go once used.)
  s.nodes.list = s.nodes.list.filter(n => n.done ? questDef(s, n.quest).fx === 'plant' : want.some(g => g.quest === n.quest));
  if (here === 'town') return;
  for (const g of want) {
    const q = questDef(s, g.quest);
    if (q.kind !== 'gather' && q.kind !== 'use' && q.kind !== 'explore') continue;
    const has = s.nodes.list.filter(n => n.quest === q.id && !n.done).length, n = q.need - g.have + (q.kind === 'gather' ? NODE.spare : 0) - has;
    if (n <= 0) continue;
    let ps: Vec[]; [ps, s.seed] = layNodes(s.worldSeed, q, n, s.nodes.list.map(o => o.pos), s.seed);
    for (const pos of ps) s.nodes.list.push({ id: s.nextId++, quest: q.id, pos });
  }
}

/** The quest thing within reach of you (the nearest), if any. */
export function nodeNear(s: State): QuestNode | null {
  if (s.nodes?.seed !== s.worldSeed) return null;
  const p = s.player.pos;
  let best: QuestNode | null = null, bd = NODE.reach;
  for (const n of s.nodes.list) { const d = Math.hypot(n.pos.x - p.x, n.pos.z - p.z); if (!n.done && d <= bd && questDef(s, n.quest).kind !== 'explore') { bd = d; best = n; } }
  return best;
}

/** A landmark to scout (an Explore quest, as WoW's): reached (within NODE.scout m of its spot), it's done. */
function scout(s: State, ev: GameEvent[]) {
  if (s.nodes?.seed !== s.worldSeed) return;
  const p = s.player.pos;
  for (const n of s.nodes.list) if (!n.done && Math.hypot(n.pos.x - p.x, n.pos.z - p.z) < NODE.scout && questDef(s, n.quest).kind === 'explore') useNode(s, n, ev);
}

/** A quest's thing picked up or used (Loot by it, or it tapped): one more for its count. Using one on their things (a
 *  tent fired, a cauldron cleansed) brings the camps near down on you. */
function useNode(s: State, n: QuestNode, ev: GameEvent[]) {
  const g = s.givers.find(g => g.quest === n.quest && g.status === 'taken');
  if (!g) return;
  const q = questDef(s, n.quest);
  n.done = true; g.have++;
  ev.push({ type: 'questNode', id: n.id, quest: q.id, pos: { ...n.pos } });
  ev.push({ type: 'questItem', id: q.id, pos: { ...n.pos }, have: Math.min(g.have, q.need), need: q.need });
  if (q.kind === 'use') {
    const near = new Set(s.enemies.filter(e => alive(e) && e.camp && Math.hypot(e.pos.x - n.pos.x, e.pos.z - n.pos.z) < NODE.alarm).map(e => e.camp));
    for (const c of near) aggroCamp(s, c);
  }
  if (g.have >= q.need) { questReady(s, g, ev); layOut(s); }
}

/** A quest handed in: its XP, and the reward you picked, straight into your bag (or, the bag full, dropped at your
 *  feet to pick up once there's room). The giver then offers a follow-up at once (CHAIN), while the zone has fresh quests; once every giver
 *  has none left, the quests move to another zone, with a breadcrumb paid on reaching it. */
function handIn(s: State, ev: GameEvent[], k: number, pick = 0, bagFull = false) {
  const g = s.givers[k], q = questDef(s, g.quest), xp = giverXp(s, g), last = g.where === s.questZone;
  s.quests++;
  ev.push({ type: 'questDone', id: q.id, xp, coin: MONEY.quest(questLevelOf(s)), giver: k, where: g.where });
  const mats = questMats(s, g); if (mats) ev.push({ type: 'mats', got: mats, from: 'quest', pos: { ...s.player.pos } });
  // (Counted to the zone it was from: questsIn.)
  const done = s.recent.done ??= {};
  done[g.where] = (done[g.where] ?? 0) + 1;
  gainXp(s, xp, s.player.pos, ev, true);
  if (!isErrand(g.quest)) quested(s, g.where, ev);
  const reward = g.rewards?.[pick] ?? g.rewards?.[0];
  const give = (item?: Item) => bagFull ? dropItem(s, s.player.pos, ev, 0, false, s.level < LOOT.starterBelow, item, true) : take(s, item ?? rollDrop(s, 0, s.level < LOOT.starterBelow), ev);
  if (s.bounty) { /* (Last Stand: the item out of the board is its reward: handInBounty) */ } else if (reward) give(reward);
  else for (let n = 0; n < LOOT.quest; n++) give();
  const was = g.dest; delete g.dest; // (a delivery handed in out at a landmark: the giver's next quest is still offered back in the settlement (Steve 2026-12-18: every quest starts in the zone's hub), likelier on the mobs round where it went)
  followUp(s, g, was);
  layOut(s);
  if (!s.bounty && last && g.where === s.questZone && s.givers.filter(x => x.where === g.where).every(x => x.status === 'turned')) { // (not if a level gained with it has already sent them on: moveOn)
    newQuests(s); s.crumb = s.questZone;
    ev.push({ type: 'questsMoved', to: s.questZone, xp: questXpOf(s, QUEST.xp * CHAIN.crumb, false) });
  }
}

/** Reputation (reputation.ts), while it's in the game: `points` with a faction, and any new standing told. */
function repute(s: State, id: RepId, points: number, ev: GameEvent[]) {
  for (const standing of earn(s.recent, id, points)) ev.push({ type: 'standing', id, standing });
}
/** A quest for a zone handed in. */
function quested(s: State, where: ZoneKind, ev: GameEvent[]) {
  for (const id of REPUTATION.on ? repsAt(where, sideOf(s.townSeed)) : []) {
    ev.push({ type: 'rep', id, points: REPUTATION.quest, quest: true });
    repute(s, id, REPUTATION.quest, ev);
  }
}
/** A dungeon's boss down: his told as he falls (Steve 2026-12-30), one left till after the last too, and counted in what's told of the whole. */
function reputeBoss(s: State, type: EnemyType, ev: GameEvent[]) {
  const r = s.rift, id = REPUTATION.on && r?.on ? repAt(r.zone, sideOf(s.townSeed)) : null;
  if (!id) return;
  const points = riftWorth(type, 1, false, r!.zone) * REPUTATION.kill;
  if (!r!.home) r!.rep = (r!.rep ?? 0) + points;
  ev.push({ type: 'rep', id, points, boss: true });
  repute(s, id, points, ev);
}
/** Any other kill in a dungeon: earned as it falls, told all together once the dungeon's done (`endRift`). */
function reputeKill(s: State, e: Enemy, ev: GameEvent[]) {
  const r = s.rift, id = REPUTATION.on && r?.on && !r.home && e.camp > 0 && !isBoss(e.type) ? repAt(r.zone, sideOf(s.townSeed)) : null;
  if (!id) return;
  const points = riftWorth(e.type, packSize(e.type, s.level, isRift(hereKind(s))), !!e.rare, r!.zone) * REPUTATION.kill;
  r!.rep = (r!.rep ?? 0) + points;
  repute(s, id, points, ev);
}

/** A giver's next quest, straight after one's handed in (up to CHAIN.steps from them), or nothing more ('turned'). */
function followUp(s: State, g: Giver, was?: MarkKind) {
  if (s.bounty) { g.status = 'turned'; return; } // (a bounty: one each)
  const step = g.step ?? 1, prev = questDef(s, g.quest);
  // (After an errand out to a landmark: likelier on the mobs round it. A giver's second step: maybe an errand.)
  const at = was && hereKind(s) === g.where ? contactAt(s.worldSeed, was) : null;
  const near = was ? [...markMobs(was), ...(at ? zone(s.worldSeed).camps.filter(c => Math.hypot(c.x - at.x, c.z - at.z) < CHAIN.localR).flatMap(c => c.enemies) : [])] : undefined;
  // (A new character's first giver: after the boars, off to their class trainer in the city.)
  if (g.intro && step === 1) { Object.assign(g, { quest: 'trainer', have: 0, status: 'offer', step: 2, rewards: rollRewards(s), prev: prev.id }); return; }
  const next = step < CHAIN.steps ? freshQuest(s, g.where, g.where === s.questZone ? undefined : s.worldSeed, { prev, before: g.prev ? questDef(s, g.prev) : undefined, near, deliver: step === 1 && prev.kind !== 'deliver' }) : null;
  if (!next) { g.status = 'turned'; return; }
  usedIn(s, g.where).push(next);
  Object.assign(g, { quest: next, have: 0, status: 'offer', step: step + 1, rewards: rollRewards(s), prev: prev.id });
  // (An errand: whom it's for is known from the offer, so its giver can say.)
  if (questDef(s, next).kind === 'deliver' && hereKind(s) === g.where) { let r: number; [r, s.seed] = rand(s.seed); g.dest = destFor(s.worldSeed, giverAt(s, s.givers.indexOf(g)), r) ?? undefined; }
}

/** Giving up a quest (from the quest log, anywhere): its count gone, its giver offers it again. */
function abandon(s: State, k: number, ev: GameEvent[]) {
  const g = s.givers[k];
  if (!g || (g.status !== 'taken' && g.status !== 'done')) return;
  if (questDef(s, g.quest).kind === 'boss' && s.boss !== null && g.where === hereKind(s)) { s.enemies = s.enemies.filter(e => e.camp !== 0 || lootable(e)); s.boss = null; } // (his lair empties)
  unclaimed(s, g.quest);
  g.status = 'offer'; g.have = 0; // (an errand's someone stays the same: offered again, it goes to them)
  ev.push({ type: 'questAbandon', id: g.quest, giver: k });
  layOut(s);
}

/** The breadcrumb (Steve 2026-12-17, as WoW's letters from one zone to the next): a letter for the settlement of the
 *  zone the quests moved to, delivered walking in through its walls: its XP, and its flight master found. */
function updateCrumb(s: State, ev: GameEvent[]) {
  if (!s.crumb || hereKind(s) !== s.crumb || s.tick % 6) return;
  const z = zone(s.worldSeed);
  if (!z.town || !inTown(z.town, s.player.pos, 1)) return;
  const xp = questXpOf(s, QUEST.xp * CHAIN.crumb, false);
  ev.push({ type: 'crumb', to: s.crumb, xp, name: z.town.name });
  s.crumb = null;
  gainXp(s, xp, s.player.pos, ev, true);
  if (!knowsPath(s, hereKind(s))) { (s.recent.paths ??= []).push(hereKind(s)); ev.push({ type: 'flightPath', zone: hereKind(s), name: z.town.name }); }
}

/** The places of a zone you've found, kept for good (the zone's map grey elsewhere till then). */
export const exploredIn = (s: State, k: ZoneKind): number[] => s.recent.places?.[k] ?? [];

/** Exploring (explore.ts): walking into a place of the zone not yet found shows it on the map for good (Steve
 *  2026-12-17: "Zone map stays grey until you've explored parts of it like in wow") and brings up "Discovered: [its
 *  name]" with some XP. Every place found: the zone explored. Looked at four times a second.
 *  Never in a dungeon or raid: its whole map shows from the start (Steve 2026-12-28). */
function updateDiscover(s: State, ev: GameEvent[]) {
  if (s.tick % 15) return;
  const z = zone(s.worldSeed);
  if (z.kind === 'town' || isRift(z.kind)) return;
  const places = placesOf(z);
  if (!places.length) return;
  const all = s.recent.places ??= {}, areas = all[z.kind] ??= [];
  const p = s.player.pos, k = placeAt(z, p);
  if (k < 0 || areas.includes(k)) return;
  areas.push(k);
  const xp = s.level >= MAX_LEVEL || k === landingPlace(z) ? 0 : Math.max(1, Math.round(xpToNext(s.level) * DISCOVER.xp)); // (none for where you land: a new character's first reward was "+1 XP")
  ev.push({ type: 'discover', name: places[k].name, xp, pos: { ...p } });
  if (xp) gainXp(s, xp, p, ev, true);
  if (areas.length === places.length) ev.push({ type: 'explored', zone: z.kind });
}

/** A taken quest's done: back to its giver to hand it in. */
function questReady(s: State, g: State['givers'][number], ev: GameEvent[]) {
  g.status = 'done';
  unclaimed(s, g.quest);
  ev.push({ type: 'questReady', id: g.quest });
}

/** A quest done or given up: its items left in bodies go, so those bodies sink away and free their camp slots. */
function unclaimed(s: State, id: QuestId) {
  for (const e of s.enemies) if (e.loot?.includes(id)) { e.loot = e.loot.filter(q => q !== id); if (!lootable(e)) e.t = 0; }
}

/** XP goes to the character; each level (the ding) makes it a little stronger and heals it fully. */
function gainXp(s: State, amount: number, at: Vec, ev: GameEvent[], quest = false) {
  s.xpRun += amount; const was = s.level;
  ev.push({ type: 'xp', amount, pos: { ...at }, ...(quest ? { quest: true as const } : {}) });
  if (s.level >= MAX_LEVEL) return;
  s.xp += amount;
  while (s.level < MAX_LEVEL && s.xp >= xpToNext(s.level)) {
    s.xp -= xpToNext(s.level); s.level++;
    s.player.hp = s.player.maxHp = mods(s).maxHp;
    ev.push({ type: 'levelUp', level: s.level });
  }
  if (s.level >= MAX_LEVEL) s.xp = 0;
  if (s.level > was) moveOn(s, ev);
}

/** The breadcrumb to the next zone (Steve 2026-12-18: "when the player is the same level as the lowest level of the zone
 *  in the guide"): reaching the level a zone the quests have never been in opens at (`guideLevel`), the quests move
 *  there with a letter for its settlement, whatever's left where they were (still offered there). */
function moveOn(s: State, ev: GameEvent[]) {
  if (s.bounty) return; // (Last Stand: no letters, no quest zone)
  const been = s.recent.been ?? [];
  if (!ZONES.some(k => k !== s.questZone && !been.includes(k) && zoneOpen(s, k) && zoneQuests(s, k).length)) return;
  const was = s.questZone;
  newQuests(s);
  if (s.questZone === was) return;
  s.crumb = s.questZone;
  ev.push({ type: 'questsMoved', to: s.questZone, xp: questXpOf(s, QUEST.xp * CHAIN.crumb, false) });
}

/** Walking into an area or back out to the forest: its name comes up (nothing moves you: the areas are joined to the
 *  forest by their passages). */
function updateCave(s: State, ev: GameEvent[]) {
  const z = zone(s.worldSeed), here: string = z.town && inTown(z.town, s.player.pos) ? 'town' : dungeonAt(z, s.player.pos)?.kind ?? (z.woods?.length || !z.dungeons.length ? `forest:${woodAt(z, s.player.pos)}` : z.dungeons[0].kind); // (pushed past a wild zone's edge: still its ground)
  if (here === s.place) return;
  // Named once you're a few steps in (or out), so wavering at the edge doesn't flash it back and forth.
  const p = s.player.pos, inside = here !== 'town' && dungeonAt(z, p);
  if (inside && depthIn(inside, p) < 3) return;
  if (here !== 'town' && z.town && inTown(z.town, p, 2.5)) return; // (just out of the gate: a few steps more)
  // (Between two stretches of forest: named once you're a few steps into the new one's chunk.)
  if (here.startsWith('forest:') && s.place?.startsWith('forest:')) { const C = CHUNKS.size, fx = (((p.x + WORLD.hw) % C) + C) % C, fz = (((p.z + WORLD.hh) % C) + C) % C; if (Math.min(fx, C - fx, fz, C - fz) < 3) return; }
  const forest = here.startsWith('forest:');
  const wasForest = s.place?.startsWith('forest:'), left = s.place === 'town';
  s.place = here;
  if (forest && wasForest) return; // (every stretch of forest goes by the zone's one name: nothing new to show)
  const name = forest ? (z.woods[woodAt(z, p)]?.name ?? z.name) : here === 'town' ? z.town!.name : z.dungeons.find(g => g.kind === here)!.name;
  ev.push({ type: 'cave', enter: !forest && here !== 'town', at: { ...s.player.pos }, name, label: here === 'town' ? (z.kind === 'town' ? BIOME_LABEL.town : BIOME_LABEL[z.kind]) : '', ...(left && { left }) });
}
/** Drop an item on the ground near `at`: a green, or (the Chieftain's, sometimes) a blue. */
function dropItem(s: State, at: Vec, ev: GameEvent[], blueChance = 0, clear = false, starter = false, given?: Item, near = false) {
  let a: number, b: number;
  [b, s.seed] = rand(s.seed);
  const item = given ?? rollDrop(s, blueChance, starter, b);
  [a, s.seed] = rand(s.seed);
  // (`near`: by your feet, a quest's reward that wouldn't fit in your bag.)
  let pos = near ? { x: at.x + Math.sin(a * 6.283) * 1.2, z: at.z + Math.cos(a * 6.283) * 1.2 } : { x: at.x + Math.sin(a * 6.283) * 2.5, z: at.z + Math.cos(a * 6.283) * 2.5 };
  // `clear`: land it out of your reach (on the far side of the mob from you), so it's picked up by walking over it, not
  // the moment it drops.
  const p = s.player.pos;
  if (clear && Math.hypot(pos.x - p.x, pos.z - p.z) < LOOT.reach + 1.2) {
    // (From a quest giver you're standing by: off to one side.)
    const l = Math.hypot(at.x - p.x, at.z - p.z), dx = l > 0.5 ? (at.x - p.x) / l : Math.sin(a * 6.283), dz = l > 0.5 ? (at.z - p.z) / l : Math.cos(a * 6.283), far = LOOT.reach + 1.6;
    pos = { x: p.x + dx * far + (a - 0.5) * 1.5, z: p.z + dz * far + (b - 0.5) * 1.5 };
  }
  collide(s.worldSeed, pos, 0.3);
  s.loot.push({ id: item.id, pos, item, ...(clear ? { reward: LOOT.rewardAfter } : {}) });
  ev.push({ type: 'drop', id: item.id, from: { x: at.x, z: at.z }, pos: { ...pos }, item });
}

/** A fresh item for you: a green, or (by `blueChance`) a blue, LOOT.epicShare of those an epic instead; `b` a roll already made for it. */
function rollDrop(s: State, blueChance = 0, starter = false, b?: number, hands?: boolean): Item {
  let item: Item;
  if (b === undefined) [b, s.seed] = rand(s.seed);
  if (s.rift?.on && blueChance < 1) blueChance *= 1 + RIFT_LOOT.blue * (riftLootTier(hardIn(s)) - 1);
  const have = { ...s.have }; // (a set piece on the ground is as good as held)
  for (const { item: i } of [...s.loot, ...(s.lying?.loot ?? [])]) { const t = setTier(i); if (t !== undefined) have[i.kind] = Math.max(have[i.kind] ?? -1, heldBracket(i)); }
  [item, s.seed] = rollItem(s.seed, gearBase(s), s.nextId++, b < blueChance * LOOT.epicShare ? 'epic' : b < blueChance ? 'blue' : 'green', s.level, s.cls ?? 'knight', have, starter, s.shot, hands, [...(s.held ?? []), ...heldOf([...s.loot, ...(s.lying?.loot ?? [])].map(l => l.item))]);
  return item;
}

/** An item yours: found this run, filling in what you have, and into the bag (the UI's pickup). */
function take(s: State, item: Item, ev: GameEvent[], id = item.id, again = false) {
  s.found.push(item);
  if (item.kind !== 'junk' && !(s.held ??= []).includes(plainOf(item))) s.held.push(plainOf(item));
  if (usable(s.cls ?? 'knight', item)) s.have[item.kind] = Math.max(s.have[item.kind] ?? -1, heldBracket(item));
  const tier = setTier(item); if (tier !== undefined) (s.looks ??= []).push(pieceKey(item.kind, tier));
  const arm = armOf(item), arms = s.recent.arms ??= []; if (arm && !arms.includes(armKey(arm))) arms.push(armKey(arm));
  ev.push({ type: 'pickup', id, item, ...(again ? { again } : {}) });
}

/** An item out of your bag put on the ground by your feet (Steve 2026-12-30: Drop, in place of Discard). It's there till you
 *  leave the zone, and only walking back over it, once you've been LOOT.away from it, picks it up. */
export function layDown(s: State, item: Item) {
  const p = s.player, n = s.loot.filter(l => l.dropped && len(sub(l.pos, p.pos)) < LOOT.away).length, a = p.facing + n * 2.4; // (several: spread round you)
  const pos = { x: p.pos.x + Math.sin(a) * 1.3, z: p.pos.z + Math.cos(a) * 1.3 };
  collide(s.worldSeed, pos, 0.3);
  s.loot.push({ id: s.nextId++, pos, item, dropped: 'by' });
}

/** Walk over an item to pick it up. A quest's reward comes to you by itself a moment after it lands, so it's never
 *  left behind. */
function updateLoot(s: State, ev: GameEvent[], all = false, bagFull = false) {
  s.loot = s.loot.filter(l => {
    if (l.dropped === 'by') { if (len(sub(l.pos, s.player.pos)) > LOOT.away) l.dropped = 'away'; return true; }
    if (l.reward !== undefined) l.reward -= TICK;
    const by = len(sub(l.pos, s.player.pos)) <= LOOT.reach;
    // Been by it while it lay: it's yours once its moment's up, wherever you've gone, so you never wait for it (Steve 2026-12-23).
    if (l.lie !== undefined && (l.lie -= TICK) > 0) { if (by) l.near = true; return true; }
    if (leftBehind(l.item)) { delete l.near; return true; }
    if (!all && !by && !l.near && !(l.reward !== undefined && l.reward <= 0)) { l.full = false; return true; }
    // The bag full: it stays where it lies (told once, as you reach it).
    if (!all && !(bagFull ? stacksUp(l.item) : stow(l.item))) { if (!l.full) ev.push({ type: 'bagFull' }); l.full = true; delete l.near; return true; }
    take(s, l.item, ev, l.id, !!l.dropped);
    return false;
  });
}

/** Whether something of radius `r` can stand at `c` (its middle and its edges all on open ground). */
const fits = (z: ReturnType<typeof zone>, c: Vec, r: number) =>
  standable(z, c) && [[r, 0], [-r, 0], [0, r], [0, -r]].every(([dx, dz]) => standable(z, { x: c.x + dx, z: c.z + dz }));

/** The bosses who climb up out of the ground: the skeletons (whose clips in view.ts have a `spawn`). Nobody else is said to rise (Steve 2026-12-29). */
const CLIMBS: EnemyType[] = ['lich', 'minion', 'skelmage', 'brute'];
export const climbsOut = (boss: EnemyType) => CLIMBS.includes(boss in GUARDIANS ? GUARDIANS[boss as GuardianId].base : boss);

/** A boss quest's boss, in his lair as you come near it, an escort either side, waiting there for you like a camp: already
 *  standing, unless he climbs out of the ground. (`waiting`: a dungeon's, there from the start.) */
function spawnBoss(s: State, ev: GameEvent[], { boss, escort }: { boss: EnemyType; escort: EnemyType }, lair: Vec, waiting = !climbsOut(boss)) {
  const z = zone(s.worldSeed);
  let at = { ...lair };
  for (let k = 0; k < 24 && !fits(z, at, ENEMIES[boss].radius); k++) at = { x: lair.x + Math.sin(k * 2.4) * (1 + k * 0.4), z: lair.z + Math.cos(k * 2.4) * (1 + k * 0.4) };
  const d = ENEMIES[boss], as = bossLevel(questLevelOf(s)), hp = Math.round(d.hp * mobScale(as).hp * bossHp(as) * riftHp(s) * raidEase(s, true) * bossPace(s) * eased(s, as, true));
  const id = s.nextId++;
  s.enemies.push({ id, type: boss, ...ranked(s, as), camp: 0, home: { ...at }, pos: { ...at }, knock: { x: 0, z: 0 }, facing: watchFacing(z, at), hp, maxHp: hp,
    state: waiting ? 'idle' : 'spawn', t: d.spawn, cd: 1, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 });
  s.boss = id;
  if (!waiting) ev.push({ type: 'spawn', id }, { type: 'bossRises', id, pos: { ...at } });
  // His escort, either side of him: two of his ground's toughest, never softer than 480.
  const g = ENEMIES[escort], glevel = bossLevel(questLevelOf(s), true), ghp = Math.round(Math.max(g.hp, 480) * mobScale(glevel).hp * tough(glevel, escort) * between(TOUGH.aid, hardIn(s)) * riftHp(s) * easeOf(s) * eased(s, glevel));
  for (const side of [-1, 1]) {
    if (s.rift?.on && s.rift.slain?.[0]?.[side < 0 ? 0 : 1]) continue; // (killed already, and he left standing)
    // Either side of him if there's room; in a narrow tunnel, in front of or behind him instead; never inside a wall.
    const tries = [[side * 2.6, 0.8], [side * 1.6, 0.6], [0, side * 2.4], [side * 1.2, side * 1.6], [0, side * 1.4]];
    const off = tries.find(([dx, dz]) => fits(z, { x: at.x + dx, z: at.z + dz }, g.radius)) ?? [0, 0];
    const pos = { x: at.x + off[0], z: at.z + off[1] };
    collide(s.worldSeed, pos, g.radius);
    const gid = s.nextId++;
    s.enemies.push({ id: gid, type: escort, ...ranked(s, glevel), camp: 0, home: { ...pos }, pos, knock: { x: 0, z: 0 }, facing: Math.PI, hp: ghp, maxHp: ghp,
      state: waiting ? 'idle' : 'spawn', t: g.spawn, cd: 1.5, token: false, orbit: side, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0, ...(s.rift?.on ? { slot: side < 0 ? 0 : 1 } : {}) });
    if (!waiting) ev.push({ type: 'spawn', id: gid });
  }
}

/** Whether you're in a raid: its bosses each stand in their own room, quest or no, till they fall. */
const raidHere = (s: State) => hereKind(s) !== 'town' && !!MAPS[hereKind(s) as WildKind].bosses;

/** A boss quest: its boss is in his lair as you come within sight of it, and (if you leave him be) gone once you're
 *  well away, to be there again when you return, whole. */
function updateLair(s: State, ev: GameEvent[]) {
  const g = s.givers.find(g => g.status === 'taken' && g.where === hereKind(s) && questDef(s, g.quest).kind === 'boss');
  if (!g || s.phase !== 'fight' || s.rift?.on || raidHere(s)) return; // (a raid's bosses are always in)
  const q = questDef(s, g.quest), lair = zone(s.worldSeed).lairs[hereKind(s)];
  if (!lair) return; // (his ground is another zone)
  const dist = len(sub(lair, s.player.pos));
  if (s.boss === null) { if (dist < wakeOf(s)) spawnBoss(s, ev, bossIn(q.in!), lair); return; }
  const mine = s.enemies.filter(e => e.camp === 0);
  if (dist > sleepOf(s) && mine.some(e => e.id === s.boss) && mine.every(e => e.state === 'idle' || e.state === 'spawn' || e.state === 'home' || e.state === 'dead')) {
    s.enemies = s.enemies.filter(e => e.camp !== 0 || lootable(e)); // (bodies with something in them stay for you)
    s.boss = null;
  }
}

// ---------------------------------------------------------------------------------------------------------- dungeons and raids

/** Where the Meeting Stone stands in the city (null out in the wild). */
export function stoneAt(s: State): Vec | null {
  const z = zone(s.worldSeed), q = z.kind === 'town' ? z.town?.pieces.find(q => q.kind === 't_meeting_stone') : undefined;
  return q ? { x: q.x, z: q.z } : null;
}
/** How hard the dungeon you're in is (1 outside one), and what that does to its mobs' health and blows. */
const hardIn = (s: State) => s.rift?.on ? stepOf(s.rift.id)?.hard ?? 1 : 1;
const riftHp = (s: State) => riftHealth(hardIn(s)), riftHit = (s: State) => riftBlow(hardIn(s));
/** A raid's bosses in a rift: made to be beaten alone, its last (`last`) nearer a dungeon's boss at the same number, those on the way less still. */
const easeOf = (s: State) => s.rift?.on ? BOSS_EASE[s.rift.id] ?? 1 : 1;
const raidEase = (s: State, last: boolean) => !s.rift?.on ? 1 : last ? (isRaid(s.rift.zone) ? RIFT.last : 1) * easeOf(s) : isRaid(s.rift.zone) ? RIFT.side : between(RIFT.other, hardIn(s));
/** A dungeon's or raid's boss's health beside what it was before there was a global cooldown (TOUGH.boss). */
const bossPace = (s: State) => s.rift?.on ? between(TOUGH.boss, hardIn(s)) : 1;
/** How much harder its bosses hit than its numbers say (RIFT.blow). */
const bossBlow = (s: State) => s.rift?.on ? between(RIFT.blow, hardIn(s)) : between(LAIR.blow, s.level) * (LAIR.soft[s.cls ?? 'knight'] ?? 1) * (s.paced && s.cls === 'mage' ? LAIR.paced : 1);
/** A new one, from its way in. */
function openRift(s: State, id: string, k: WildKind) {
  const sp = riftSpot(zone(zoneSeed(s.townSeed, k)));
  putBy(s, id); s.rift = { id, zone: k, at: sp.at, face: sp.face };
}
/** The one you were last in kept by as you left it, for another (`id`), whose own is taken out. */
function putBy(s: State, id: string) {
  const r = s.rift; if (r && r.id !== id && (r.slain || r.home)) (s.kept ??= {})[r.id] = JSON.stringify(r);
  if (s.kept) delete s.kept[id];
}
/** One as it was saved, made good: where you stepped out is found afresh if it's laid out otherwise now (undefined: it's not on your road). */
function soundRift(s: State, r: Rift): Rift | undefined {
  // (One from before the road, by a rift's number, is the step it's at.)
  const st = stepOf(r.id ?? r.zone); if (!st || st.zone !== r.zone || closedTo(r.zone, sideOf(s.townSeed))) return undefined;
  const rz = zone(zoneSeed(s.townSeed, r.zone)), fine = (v?: Vec) => !!v && Number.isFinite(v.x) && Number.isFinite(v.z) && standable(rz, v), sp = fine(r.at) ? r : riftSpot(rz), points = Number.isFinite(r.rep) ? r.rep : 0;
  return { id: st.id, zone: r.zone, at: { ...sp.at }, face: Number.isFinite(sp.face) ? sp.face : 0, ...(r.fell ? { fell: true as const } : {}), ...(points ? { rep: points } : {}), ...(r.home ? { home: { ...(fine(r.home) ? r.home : sp.at) } } : {}),
    ...(r.slain ? { slain: r.slain } : {}), ...(r.lay !== undefined ? { lay: r.lay } : {}), ...(r.times ? { times: r.times } : {}), ...(r.rare ? { rare: true as const } : {}) };
}
/** Whether you've one of this step under way or done, kept till you reset it. */
export const heldRift = (s: State, id: string) => s.rift?.id === id || !!s.kept?.[id];
/** Killed in a dungeon or raid: one of a camp's slot, or the `whole` of it. */
function slay(s: State, camp: number, slot: number, whole: boolean) {
  const r = s.rift; if (!r?.on) return;
  const of = (r.slain ??= {})[camp] ??= {}; of[slot] = whole ? -1 : (of[slot] ?? 0) + 1;
  r.lay ??= layOf(zone(s.worldSeed));
}
/** How a place's camps are laid out, as one number. */
const lays = new WeakMap<Zone, number>();
function layOf(z: Zone) {
  let h = lays.get(z);
  if (h === undefined) { h = 7; for (const ch of z.camps.map(c => `${c.id}:${Math.round(c.x)},${Math.round(c.z)}:${c.enemies}`).join()) h = (Math.imul(h, 31) + ch.charCodeAt(0)) | 0; lays.set(z, h); }
  return h;
}
/** What you've killed in the dungeon or raid you're in stays dead, its camps fresh as you come (or all back, if it's laid out otherwise now). */
function stillSlain(s: State, z: Zone) {
  const r = s.rift; if (!r?.on || r.zone !== z.kind || !r.slain) return;
  if ((r.lay ??= layOf(z)) !== layOf(z)) { delete r.slain; delete r.lay; return; }
  const defs = campsOf(z);
  for (const c of s.camps) {
    const dead = r.slain[c.id], def = defs.get(c.id); if (!dead || !def) continue;
    for (const k of Object.keys(dead)) if (dead[+k] < 0) (c.down ??= {})[+k] = RIFT.gone;
    if (c.down && def.enemies.every((_, k) => c.down![k] !== undefined)) { c.status = 'cleared'; c.timer = RIFT.gone; }
  }
}
/** Through the portal into it. */
function stepIn(s: State, ev: GameEvent[]) {
  const r = s.rift!;
  r.on = true; delete r.armed;
  ev.push({ type: 'riftIn', id: r.id, zone: r.zone });
  travel(s, r.zone, ev);
  s.player.pos = { ...r.at }; s.player.facing = r.face; // (at its way in)
  if (s.pet) { s.pet.pos = followSpot(s.player); s.pet.target = null; }
}
/** In from the city, by the Meeting Stone: on with yours where you left it, or the one picked: as you left it, else (or `reset`) a new one, if it's open to you. */
function enterRift(s: State, how: NonNullable<Input['rift']>, any: boolean, ev: GameEvent[]) {
  const at = stoneAt(s), st = stepOf(how === 'in' ? s.rift?.id : how.id);
  if (!st || !at || closedTo(st.zone, sideOf(s.townSeed)) || len(sub(at, s.player.pos)) > RIFT.tap + 1) return;
  if (how !== 'in' && !how.reset && heldRift(s, st.id)) {
    if (s.rift?.id !== st.id) { let r: Rift | undefined; try { r = soundRift(s, JSON.parse(s.kept![st.id])); } catch { /* a new one, below */ } if (r) { putBy(s, st.id); s.rift = r; } else openRift(s, st.id, st.zone); }
  } else if (how !== 'in') { if (!any && !stepOpen(s.level, st.id, sideOf(s.townSeed))) return; openRift(s, st.id, st.zone); }
  stepIn(s, ev);
}
/** Open ground near you for something of radius `r` to come out on, with nothing between: out in front of you if it can be. */
function spotBy(s: State, r: number): Vec {
  const z = zone(s.worldSeed), p = s.player;
  for (const d of RIFT.near) for (let k = 0; k < 16; k++) {
    const a = p.facing + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * Math.PI / 8, at = (m: number) => ({ x: p.pos.x + Math.sin(a) * m, z: p.pos.z + Math.cos(a) * m });
    if (fits(z, at(d), r) && Array.from({ length: Math.ceil(d) }, (_, m) => at(m)).every(q => standable(z, q))) return at(d);
  }
  return { ...p.pos };
}
/** In a dungeon: its boss in his own room from the start (Steve 2026-12-25), and he's down, the portal home. */
function updateRift(s: State, ev: GameEvent[]) {
  const r = s.rift;
  if (!r?.on || s.phase !== 'fight' || s.player.hp <= 0) return;
  if (r.home) {
    const dist = len(sub(s.player.pos, r.home));
    if (dist > RIFT.away) r.armed = true;
    else if (r.armed && dist < RIFT.step) leaveRift(s, ev);
    return;
  }
  const z = zone(s.worldSeed), g = guardianIn(r.zone), p = s.player.pos;
  if (s.boss === null && g) spawnBoss(s, ev, { boss: g, escort: GUARDIANS[g].escort }, bossRoom(z), true);
  if (s.tick % 30 === 0) for (const c of z.camps) if (c.boss) {
    const d = Math.hypot(c.x - p.x, c.z - p.z);
    if (d < PASSED.near) { if (!r.met?.includes(c.id)) (r.met ??= []).push(c.id); r.left = r.left?.filter(id => id !== c.id); }
    else if (d > PASSED.gone && r.met?.includes(c.id) && !r.left?.includes(c.id)) (r.left ??= []).push(c.id);
  }
  const t = s.trail ??= [], last = t[t.length - 1];
  if (!last || Math.hypot(last.x - p.x, last.z - p.z) >= HUNT.step) { t.push({ ...p }); if (t.length > HUNT.trail) t.shift(); }
}
/** A raid's other boss come within `near` m of, then left `gone` m behind, is one you're leaving be. */
const PASSED = { near: 22, gone: 45 };
/** The small pieces, never harder come by than the rest. */
const SMALL: readonly import('./loot').ItemKind[] = ['wrists', 'waist', 'feet'];
/** One of the set pieces that are `who`'s to leave here (setDrops.ts), had already or not (null: not this time, or he has none for your class): a rare elite `always`, the `last` boss and the others as often as RIFT_LOOT
 *  says, by its kind; ordinary mobs `packs` to a full clear, each a share of that. */
function setPiece(s: State, who: string, how?: 'always' | 'last', packs = 0): Item | null {
  const st = stepOf(s.rift?.id), cls = s.cls ?? 'knight'; if (!st || leaves(s) === null) return null;
  const all = piecesFrom(st, who, cls).filter(d => !d.needs || stepReached(s.recent.rifts, d.needs, sideOf(s.townSeed))); if (!all.length) return null;
  const d = all[Math.floor(rnd(s) * all.length)], chance = Math.max(how === 'last' ? RIFT_LOOT.end : 0, SMALL.includes(d.kind) ? RIFT_LOOT.small : RIFT_LOOT.piece) * d.share * (packs ? all.length / packs : 1);
  if (how !== 'always' && rnd(s) >= chance) return null;
  return tierItem(cls, d.kind, s.nextId++, d.set);
}
/** What a boss who isn't the last leaves: something of no set, and now and then his piece of one. */
const bossLeaves = (s: State, body: Pick<Enemy, 'type'>): Item[] => {
  const set = leaves(s), piece = setPiece(s, body.type), own = ownArm(s, body, RIFT_LOOT.own) ?? (set !== null ? loneEpic(s, set) : rareOrEpic(s));
  return piece ? [piece, own] : [own];
};
/** An epic of no set: something for the hands, which no set has, as good as the set. */
function loneEpic(s: State, set: SetTier): Item {
  const it = rollDrop(s, 1, false, 0, true), up = Math.max(1, EPIC.budget[set] / LOOT.epic);
  return { ...it, stats: Object.fromEntries(Object.entries(it.stats).map(([k, v]) => [k, Math.round(v! * up)])) };
}
/** Where there's no set, what any boss leaves: a rare, now and then an epic. */
const rareOrEpic = (s: State) => rollDrop(s, 1, false, rnd(s) < RIFT_LOOT.epic ? 0 : 0.999);
/** One of a boss's own pieces, for your class, `chance` of the time (null: not this time, or he has none for you). */
function ownArm(s: State, body: { type: string }, chance: number): Item | null {
  const cls = s.cls ?? 'knight', st = stepOf(s.rift?.id), tier = leaves(s), stand = tier === null ? [] : standIns(cls, tier).map(([, a]) => a), arms = armsFrom(body.type, cls, s.level, s.shot).filter(a => !stand.includes(a)); // (what stands in for a set piece is left as one: setPiece)
  if (!arms.length || !st || rnd(s) >= chance) return null;
  return bossItem(arms[Math.floor(rnd(s) * arms.length)], cls, s.nextId++, leaves(s) === null ? { ...st, set: null } : st);
}
/** And his token of it, straight to you. */
function giveToken(s: State, body: Enemy, set: SetTier, ev: GameEvent[]) {
  const t = s.recent.tokens ??= {}, n = t[set] = (t[set] ?? 0) + 1;
  ev.push({ type: 'token', set, n, pos: { ...body.pos } });
}
/** Tokens for a piece you choose, at the Meeting Stone. */
function trade(s: State, { set, kind }: NonNullable<Input['trade']>, ev: GameEvent[]) {
  const at = stoneAt(s), t = s.recent.tokens ?? {}, cls = s.cls ?? 'knight';
  if (!at || len(sub(at, s.player.pos)) > RIFT.tap + 1 || (t[set] ?? 0) < RIFT_LOOT.price || bagRoom <= 0 || !SETS[set]) return;
  const it = tierItem(cls, kind, s.nextId, set); if (!it) return;
  s.nextId++; t[set] -= RIFT_LOOT.price; bagRoom--;
  ev.push({ type: 'traded', set }); take(s, it, ev);
}
/** The set whose pieces the step of the road you're on leaves, if any (Tier 0's only from EPIC.from). */
const leaves = (s: State): SetTier | null => s.level >= EPIC.from ? stepOf(s.rift?.id)?.set ?? null : null;
/** Its guardian down: what he leaves (RIFT_LOOT), and the portal home. */
function endRift(s: State, body: Enemy, ev: GameEvent[]) {
  const r = s.rift!, set = leaves(s);
  if (set !== null) {
    const piece = setPiece(s, body.type, 'last'); if (piece) intoBody(s, body, piece, ev); giveToken(s, body, set, ev);
    intoBody(s, body, ownArm(s, body, RIFT_LOOT.own) ?? loneEpic(s, set), ev); // (Steve 2026-12-24: "bosses should drop a set piece and a non set piece")
  } else intoBody(s, body, ownArm(s, body, RIFT_LOOT.own) ?? rareOrEpic(s), ev);
  r.home = spotBy(s, 1.2);
  const been = s.recent.rifts ??= [];
  if (!been.includes(r.id)) been.push(r.id);
  const rep = REPUTATION.on ? repAt(r.zone, sideOf(s.townSeed)) : null;
  if (rep) { ev.push({ type: 'rep', id: rep, points: Math.round((r.rep ?? 0) + REPUTATION.clear) }); delete r.rep; repute(s, rep, REPUTATION.clear, ev); }
  ev.push({ type: 'riftClear', pos: { ...r.home }, id: r.id, zone: r.zone, ...(r.fell ? {} : { clean: true }) });
}
/** Home through the portal, the rift done: what's on the ground comes with you as far as your bag has room. */
function leaveRift(s: State, ev: GameEvent[]) {
  s.loot = s.loot.filter(l => { if (l.dropped || leftBehind(l.item) || !stow(l.item)) return true; take(s, l.item, ev, l.id); return false; });
  ev.push({ type: 'riftHome' });
  travel(s, 'town', ev);
  const by = stoneAt(s), at = by && { x: by.x, z: by.z + 3.8 };
  if (at) { s.player.pos = { ...at }; if (s.pet) { s.pet.pos = followSpot(s.player); s.pet.target = null; } }
}

// ------------------------------------------------------------------------------------- the raids' fights of their own kind

/** Who in his team is worst off, those within a heal's reach: himself, if no one's worse. */
const neediest = (s: State, e: Enemy) => s.enemies.filter(o => o.camp === e.camp && o.foe && alive(o) && !o.owner && len(sub(o.pos, e.pos)) < 18).reduce((a, b) => (share(b) < share(a) ? b : a), e);
const share = (e: Enemy) => e.hp / e.maxHp;
/** Whose the fight's foes are: the other side's to you. */
const foeSide = (s: State) => otherSide(sideOf(s.townSeed));
/** The two rocket packs of the ships, yours and theirs (null anywhere else). */
export function padsHere(s: State): [Vec, Vec] | null { const g = zone(s.worldSeed).gunship; return g ? [g.pads[0], g.pads[1]] : null; }

/** One of a fight's own, `at` a spot: as many levels up as a boss, his health and blow a share of the boss's there. */
function addFoe(s: State, f: Fight, name: string, at: Vec, ev: GameEvent[], o: { idle?: true; owner?: number; face?: number } = {}): Enemy {
  const foe = FOES[name], d = ENEMIES[foe.type], b = ENEMIES[f.boss], z = zone(s.worldSeed), as = bossLevel(questLevelOf(s));
  const hp = Math.max(1, Math.round(b.hp * mobScale(as).hp * bossHp(as) * raidEase(s, false) * bossPace(s) * riftHp(s) * WORK[f.boss].hp * foe.hp * eased(s, as, true))), id = s.nextId++;
  let pos = { ...at };
  for (let k = 0; k < 16 && !fits(z, pos, d.radius); k++) pos = { x: at.x + Math.sin(k * 2.4) * (0.8 + k * 0.3), z: at.z + Math.cos(k * 2.4) * (0.8 + k * 0.3) };
  collide(s.worldSeed, pos, d.radius);
  const e: Enemy = { id, type: foe.type, ...ranked(s, as), camp: f.camp, foe: name, blow: b.damage * foe.hit * WORK[f.boss].hit / d.damage * (isBoss(foe.type) ? 1 : raidEase(s, false)), ...(o.owner ? { owner: o.owner } : {}), home: { ...pos }, pos, knock: { x: 0, z: 0 }, facing: o.face ?? angleOf(sub(s.player.pos, pos)), hp, maxHp: hp,
    state: o.idle ? 'idle' : 'chase', t: 0, cd: 0.6 + rnd(s) * 0.8, token: false, orbit: id % 2 ? 1 : -1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 };
  s.enemies.push(e);
  if (!o.idle) ev.push({ type: 'spawn', id });
  return e;
}
/** Those of a fight still up. */
const foesUp = (s: State, f: Fight) => s.enemies.filter(e => e.foe && e.camp === f.camp && alive(e));
/** All of it cleared away, to start afresh (or never again: `for good`, its bodies left lying). */
function clearFight(s: State, f: Fight) { s.enemies = s.enemies.filter(e => e.camp !== f.camp); delete s.fight; }

/** A raid's fight of its own kind (encounters.ts), from your coming near it till it's won, or you fall or get clear of it. */
function updateFight(s: State, ev: GameEvent[]) {
  const p = s.player;
  if (!s.rift?.on || s.phase !== 'fight') { if (s.fight && !s.rift?.on) delete s.fight; return; }
  const z = zone(s.worldSeed);
  if (s.fight) {
    const f = s.fight, d = Math.hypot(p.pos.x - f.at.x, p.pos.z - f.at.z);
    if (f.lost || d > FIGHTS[f.boss].leave || !z.camps.some(c => c.id === f.camp)) { clearFight(s, f); return; }
    if (f.boss === 'gorgrim') teamFight(s, f, ev); else if (f.boss === 'valithria') dreamFight(s, f, ev); else shipFight(s, f, ev);
    return;
  }
  if (s.tick % 10) return;
  const def = z.camps.find(c => isFight(c.enemies[0]) && Math.hypot(c.x - p.pos.x, c.z - p.pos.z) < FIGHTS[c.enemies[0]].near), c = def && s.camps.find(o => o.id === def.id);
  if (!def || !c || c.status === 'cleared') return;
  const boss = def.enemies[0] as FightId, f: Fight = s.fight = { boss, camp: c.id, at: { x: def.x, z: def.z }, hp: boss === 'valithria' ? DREAM.start : 1, wave: 0 };
  s.enemies = s.enemies.filter(e => e.camp !== c.id);
  if (boss === 'gorgrim') {
    let team: string[]; [team, s.seed] = teamOf(foeSide(s), s.seed);
    const face = watchFacing(z, f.at), out = (n: number, back: number) => ({ x: f.at.x + Math.cos(face) * n - Math.sin(face) * back, z: f.at.z - Math.sin(face) * n - Math.cos(face) * back });
    // (In a line across their stand, those who heal and shoot a pace behind.)
    team.sort((a, b) => +!!ENEMIES[FOES[a].type].ranged - +!!ENEMIES[FOES[b].type].ranged).forEach((name, k) => {
      const e = addFoe(s, f, name, out((k % 3 - 1) * 3.2 + (k > 2 ? 0.8 : 0), k > 2 ? 2.6 : 0), ev, { idle: true, face }), pet = FOES[name].pet;
      if (pet) addFoe(s, f, pet, { x: e.pos.x + 1.4, z: e.pos.z + 0.6 }, ev, { idle: true, owner: e.id, face });
    });
  }
  if (boss === 'overlord') { const g = z.gunship; if (g) addFoe(s, f, SHIPS[foeSide(s)].captain, g.captain, ev, { idle: true }); }
}
/** It's begun: told once. */
function fightOn(f: Fight, ev: GameEvent[]) { if (!f.on) { f.on = true; ev.push({ type: 'fight', what: 'on', boss: f.boss, pos: { ...f.at } }); } }

/** The Faction Champions: till all of them are down; got away from, those left are whole again and the fallen back with them. */
function teamFight(s: State, f: Fight, ev: GameEvent[]) {
  const up = foesUp(s, f).filter(e => !e.owner), busy = up.some(e => e.state !== 'idle' && e.state !== 'home');
  f.hp = up.reduce((n, e) => n + share(e), 0) / 6;
  if (!up.length) wonFight(s, f, ev);
  else if (busy) fightOn(f, ev);
  else if (f.on) clearFight(s, f);
}
/** Valithria: they come for her a wave after another till she's whole. */
function dreamFight(s: State, f: Fight, ev: GameEvent[]) {
  if (f.hp >= 1) { wonFight(s, f, ev); return; }
  if (foesUp(s, f).length > DREAM.few) return;
  fightOn(f, ev);
  const z = zone(s.worldSeed), wave = DREAM.waves[f.wave++ % DREAM.waves.length];
  const from = rnd(s) * 6.283;
  wave.forEach((name, k) => {
    // (In from the room's edge, wherever there's floor.)
    let at = { ...f.at };
    for (let j = 0; j < 12; j++) { const a = from + k * 1.1 + j * 0.9; at = { x: f.at.x + Math.sin(a) * DREAM.ring, z: f.at.z + Math.cos(a) * DREAM.ring }; if (fits(z, at, 0.8) && clearRun(s, at, s.player.pos)) break; }
    addFoe(s, f, name, at, ev);
  });
  ev.push({ type: 'fight', what: 'wave', boss: f.boss, pos: { ...f.at } });
}
/** The Gunship Battle: boarders on your deck, or your guns frozen and their mage on his own. */
function shipFight(s: State, f: Fight, ev: GameEvent[]) {
  const g = zone(s.worldSeed).gunship, p = s.player, crew = SHIPS[foeSide(s)];
  if (!g) return;
  if (f.hp <= 0.001) { wonFight(s, f, ev); return; }
  const near = (a: Vec) => Math.hypot(p.pos.x - a.x, p.pos.z - a.z) < GUNSHIP.pad, fly = (from: Vec, to: Vec) => {
    p.action = { kind: 'rocket', t: 0, dur: GUNSHIP.flight, from: { ...p.pos }, to: { ...to } }; p.auto = false; p.target = null;
    if (s.pet) { s.pet.target = null; s.pet.pos = { ...to }; }
    ev.push({ type: 'fight', what: 'rocket', boss: f.boss, pos: { ...from }, to: { ...to } });
  };
  const up = foesUp(s, f), theirs = up.filter(e => e.foe !== crew.boarders[0] && e.foe !== crew.boarders[2]), boarders = up.length - theirs.length;
  if (p.action.kind === 'rocket') return;
  if (f.over && !f.frozen && near(g.pads[1])) { // (home again: whoever's left over there lets you go)
    f.over = undefined; fly(g.pads[1], g.out[0]);
    s.enemies = s.enemies.filter(e => !(e.camp === f.camp && e.foe === crew.shooter));
    for (const e of theirs) if (e.foe === crew.captain) { evade(e); e.pos = { ...e.home }; e.hp = e.maxHp; }
    return;
  }
  if (f.over) return;
  if (f.frozen) { if (near(g.pads[0])) { f.over = true; fly(g.pads[0], g.out[1]); } return; }
  if (boarders) return;
  if (f.on && f.hp <= (GUNSHIP.ice[f.iced ?? 0] ?? -1) + 0.001) {
    f.iced = (f.iced ?? 0) + 1; f.frozen = true;
    addFoe(s, f, crew.mage, g.mage, ev, { idle: true }); for (const at of g.shooters) addFoe(s, f, crew.shooter, at, ev, { idle: true });
    ev.push({ type: 'fight', what: 'ice', boss: f.boss, pos: { ...g.mage }, to: { ...g.pads[0] } });
    return;
  }
  if (Math.hypot(p.pos.x - f.at.x, p.pos.z - f.at.z) > 16 && !f.on) return;
  fightOn(f, ev); f.wave++;
  crew.boarders.forEach((name, k) => addFoe(s, f, name, g.board[k % g.board.length], ev));
  ev.push({ type: 'fight', what: 'wave', boss: f.boss, pos: { ...g.board[0] } });
}
/** One of a fight's own slain: what that does. */
function foeFell(s: State, e: Enemy, ev: GameEvent[]) {
  const f = s.fight, foe = FOES[e.foe!];
  if (!f || f.camp !== e.camp || !foe) return;
  for (const o of s.enemies) if (o.owner === e.id && alive(o)) { o.hp = 0; o.state = 'dead'; o.t = 0; o.token = false; } // (his beast or demon goes with him)
  if (foe.leaves) for (let k = 0; k < foe.leaves[1]; k++) addFoe(s, f, foe.leaves[0], { x: e.pos.x + (k ? 0.8 : -0.8), z: e.pos.z + 0.3 }, ev);
  if (f.boss === 'valithria' && foe.gives) {
    const held = foesUp(s, f).some(o => o.foe === 'Suppresser');
    f.hp = Math.min(1, f.hp + foe.gives * (held ? DREAM.held : 1)); if (f.hp > 0.995) f.hp = 1;
    ev.push({ type: 'fight', what: 'heal', boss: f.boss, pos: { ...e.pos }, to: { ...f.at } });
  }
  if (f.boss === 'overlord') {
    const g = zone(s.worldSeed).gunship, crew = SHIPS[foeSide(s)]; if (!g) return;
    if (e.foe === crew.mage) { f.frozen = undefined; ev.push({ type: 'fight', what: 'thaw', boss: f.boss, pos: { ...e.pos }, to: { ...g.pads[1] } }); }
    else if (crew.boarders.includes(e.foe!)) { f.hp = Math.max(0, f.hp - 1 / GUNSHIP.boarders); ev.push({ type: 'fight', what: 'volley', boss: f.boss, pos: { ...g.guns[f.wave % g.guns.length] }, to: { ...g.captain } }); }
  }
}
/** Won: whoever's left gives up, it counts as its boss's defeat, and what it leaves lies in the open before you. */
function wonFight(s: State, f: Fight, ev: GameEvent[]) {
  const c = s.camps.find(o => o.id === f.camp)!, as = bossLevel(questLevelOf(s)), g = zone(s.worldSeed).gunship;
  for (const e of foesUp(s, f)) { if (foeOf(e)?.spared) continue; e.hp = 0; e.state = 'dead'; e.t = 0; e.token = false; }
  s.enemies = s.enemies.filter(e => !(e.camp === f.camp && foeOf(e)?.spared));
  c.status = 'cleared'; c.timer = RIFT.gone; c.down = { 0: RIFT.gone }; slay(s, c.id, 0, true);
  delete s.fight;
  s.killsBy[f.boss] = (s.killsBy[f.boss] ?? 0) + 1;
  const at = f.boss === 'overlord' && g ? g.out[0] : f.boss === 'valithria' ? { x: f.at.x + (s.player.pos.x - f.at.x) * 0.7, z: f.at.z + (s.player.pos.z - f.at.z) * 0.7 } : f.at;
  const xp = Math.round(XP[f.boss] * killPay(s.level) * (ARPG.boss / ARPG.kill) * mobScale(as).xp * xpFor(s.level, s.level) * outgrownCut(s)); if (xp > 0) gainXp(s, xp, at, ev);
  ev.push({ type: 'fight', what: 'won', boss: f.boss, pos: { ...at } });
  bossFell(s, { type: f.boss, pos: at }, ev);
  bossLeaves(s, { type: f.boss }).forEach((item, k) => { dropItem(s, k ? { x: at.x + 0.9, z: at.z } : at, ev, 0, false, false, item); s.loot[s.loot.length - 1].lie = ARPG.lie; });
}

/** The camp a rival adventurer and his pet belong to (none of the zone's). */
const RIVAL_CAMP = -3;
/** Whether rivals are about where you are: from RIVAL.level, out in the open wild. */
const rivalsHere = (s: State) => { const z = zone(s.worldSeed); return s.level >= RIVAL.level && z.kind !== 'town' && !MAPS[z.kind]?.dungeon && !s.rift?.on; };
/** Rival adventurers (RIVAL, rivals.ts): how far till the next, his coming, and his going once you've got away from him. */
function updateRival(s: State, ev: GameEvent[]) {
  const p = s.player, mine = s.enemies.filter(e => e.camp === RIVAL_CAMP && alive(e)), him = mine.find(e => e.rival);
  const go = () => { s.enemies = s.enemies.filter(e => e.camp !== RIVAL_CAMP || !alive(e)); };
  if (!RIVAL.on) { if (mine.length) go(); delete s.rival; return; } // (out of the game for now: one left in a save goes)
  if (him) { // (given up on you, or never found a way to you)
    if (him.state === 'home') him.left = true;
    if (him.left && (him.state === 'idle' || len(sub(him.pos, p.pos)) > RIVAL.gone)) go();
    return;
  }
  if (mine.length) go(); // (his pet goes with him)
  if (!rivalsHere(s) || s.phase !== 'fight') return;
  if (!s.rival) s.rival = { m: s.recent.honour === undefined ? RIVAL.first : RIVAL.every[0], who: rollRival(s.seed ^ 0x5bd1e995, s.level, undefined, sideOf(s.townSeed))[0] }; // (his own numbers: he shifts nothing else's)
  if (s.enemies.some(e => alive(e) && hostile(e))) return;
  s.rival.m -= len(p.vel) * TICK;
  if (s.rival.m > 0 || s.tick % 30 || p.hp < p.maxHp * RIVAL.hp || sheltered(s) || s.boss !== null || s.enemies.some(e => alive(e) && !mild(s, e) && len(sub(e.pos, p.pos)) < RIVAL.clear)) return;
  // From out of sight, with a clear run at you: ahead of you rather than behind.
  const z = zone(s.worldSeed), who = s.rival.who, type = typeOfRival(who), d = ENEMIES[type], way = len(p.vel) > 0.5 ? angleOf(p.vel) : p.facing;
  const at = [0, 0.4, -0.4, 0.8, -0.8, 1.3, -1.3, 2, -2, 2.7, -2.7, Math.PI].map(a => ({ x: p.pos.x + Math.sin(way + a) * RIVAL.ahead, z: p.pos.z + Math.cos(way + a) * RIVAL.ahead }))
    .find(o => fits(z, o, d.radius) && !(z.town && inTown(z.town, o)) && clearRun(s, o, p.pos));
  if (!at) return;
  const level = s.level /* (a match for you, whatever the zone's) */, hp = Math.round(d.hp * mobScale(level).hp * bossHp(level) * (1 + RIVAL.early * Math.max(0, 40 - level) / 30) * eased(s, level, true)), id = s.nextId++;
  s.enemies.push({ id, type, level, camp: RIVAL_CAMP, home: { ...at }, pos: { ...at }, knock: { x: 0, z: 0 }, facing: angleOf(sub(p.pos, at)), hp, maxHp: hp,
    state: 'idle', t: RIVAL.patience, cd: 0, token: false, orbit: id % 2 ? 1 : -1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0, rival: who });
  if (who.cls !== 'rogue') ev.push({ type: 'rival', id, who, level }); // (a Rogue isn't announced till he strikes: hunt)
  const [next, seed] = rollRival(who.seed ^ s.tick, s.level, who, sideOf(s.townSeed)), [r] = rand(seed);
  s.rival = { m: RIVAL.every[0] + r * (RIVAL.every[1] - RIVAL.every[0]), who: next };
}
/** A rival on his way to you: at a run, till he's near enough to start on you (his ground from there: run far enough from it and he gives up). */
function hunt(s: State, e: Enemy, to: Vec, dist: number, face: number, pace: number, ev: GameEvent[]) {
  const busy = s.enemies.some(o => o.camp !== RIVAL_CAMP && alive(o) && hostile(o));
  if (s.phase !== 'fight' || e.left) return;
  if (busy) { e.t += TICK * pace; if (dist < RIVAL.wait) { e.facing = turnTo(e.facing, face, 6 * TICK); return; } } // (he waits his turn)
  else if (dist < (ENEMIES[e.type].ranged ? RIVAL.far : RIVAL.near)) { e.home = { ...e.pos }; if (e.rival!.cls === 'rogue') ev.push({ type: 'rival', id: e.id, who: e.rival!, level: e.level }); aggroCamp(s, e.camp, false); return; }
  if (e.t <= 0 || sheltered(s)) { e.state = 'home'; return; }
  const m = ENEMIES[e.type].speed * pace * TICK;
  e.pos = { x: e.pos.x + to.x / dist * m, z: e.pos.z + to.z / dist * m }; e.facing = turnTo(e.facing, face, 8 * TICK);
}
/** A rival slain: an Honourable Kill, what he had on him, and a blue with a rank gained. */
function honour(s: State, e: Enemy, ev: GameEvent[]) {
  const was = s.recent.honour ?? 0, kills = s.recent.honour = was + 1, up = rankAt(kills) > rankAt(was);
  intoBody(s, e, rollDrop(s, RIVAL.blue), ev);
  if (up) intoBody(s, e, rollDrop(s, 1), ev);
  ev.push({ type: 'honour', kills, who: e.rival!, ...(up ? { rank: rankName(kills, sideOf(s.townSeed))! } : {}) });
}

/** The Hearthstone's cast: a hit sets it back a little; when it's done, you're where it brings you (`homeOf`, `hearthSpot`), wherever you were. */
function updateHearth(s: State, hp0: number, ev: GameEvent[]) {
  const p = s.player;
  if (p.hearthT <= 0) return;
  if (p.hp < hp0) p.hearthT = Math.min(HEARTH.cast, p.hearthT + HEARTH.pushback);
  p.hearthT -= TICK;
  if (p.hearthT > 0) return;
  p.hearthT = 0;
  const from = { ...p.pos };
  const home = homeOf(s), to = hearthSpot(s);
  if (hereKind(s) !== home) travel(s, home, ev);
  collide(s.worldSeed, to, 0.4);
  ev.push({ type: 'hearthed', from, to: { ...to } });
  p.pos = to; p.vel = { x: 0, z: 0 }; p.auto = false; p.target = null; p.next = null;
}

/** Off to another zone (flown from a flight master, or hearthed home to the city; never on foot: Steve 2026-12-24, "We
 *  don't need to allow players to walk between zones"): its camps asleep, whatever was about here is left behind (loot
 *  lying about comes with you), and you land by its flight master. Every zone is one fixed map (maps/). */
function travel(s: State, to: ZoneKind, ev: GameEvent[], city?: City) {
  s.player.dazeT = 0;
  s.loot = s.loot.filter(l => !l.dropped); // (what you dropped yourself is gone for good)
  // Questfall (Steve 2026-12-20): what's on the ground waits there while you go to town (to sell and come back); off to
  // another wild zone, it comes with you as far as your bag has room.
  const here = hereKind(s);
  if (s.bounty && to === 'town' && here !== 'town') { if (s.loot.length) s.lying = { at: here, loot: s.loot }; else delete s.lying; s.loot = []; }
  else if (s.bounty) {
    if (here === 'town' && s.lying && s.lying.at !== to) { s.loot = [...s.lying.loot, ...s.loot]; delete s.lying; } // (not going back for it)
    s.loot = s.loot.filter(l => { if (leftBehind(l.item) || !stow(l.item)) return false; take(s, l.item, ev, l.id); return false; });
  }
  else updateLoot(s, ev, true);
  // (Every wild zone is one fixed map, its map's ( Steve 2026-12-17): the seed only names it.)
  if (to === 'town' && city) s.townSeed = withCity(s.townSeed, city); // (that capital's their city from now on: its board, its stone, the Hearthstone's way home)
  s.worldSeed = zoneSeed(s.townSeed, to);
  if (s.rift?.on && s.rift.zone !== to) delete s.rift.on; // (out of the rift: it waits as it is, its boss down or not, till it's reset)
  delete s.trail;
  if (to !== 'town') remember(s.recent.zones, to, FRESH.zones);
  const z = zone(s.worldSeed), p = s.player;
  s.hunt = huntOf(s, z); s.camps = freshCamps(z); stillSlain(s, z); updateRare(s, z);
  s.enemies = []; s.shots = []; s.boss = null; s.trap = null; s.grounds = undefined; s.place = null;
  if (s.bounty && s.lying?.at === to) { s.loot = s.lying.loot; delete s.lying; } // (back for what you left)
  p.pos = { ...z.flight.land }; p.facing = landFacing(z);
  p.vel = { x: 0, z: 0 }; p.auto = false; p.target = null; p.next = null; p.hearthT = 0; p.action = { kind: 'none' };
  arrive(s);
  ev.push({ type: 'flew', to, name: z.name });
}

/** A zone's ground as a box (m): the city's bounds, a wild zone's area. */
export function zoneRect(z: Zone) {
  if (z.bounds) return z.bounds;
  const b = z.dungeons[0]?.box;
  return b ? { x0: b.cx0 * CELL, z0: b.cz0 * CELL, x1: (b.cx1 + 1) * CELL, z1: (b.cz1 + 1) * CELL } : { x0: -WORLD.hw, z0: -WORLD.hh, x1: WORLD.hw, z1: WORLD.hh };
}
/** How far (m) from a point inside a box along a direction to its edge. */
function toEdge(r: { x0: number; z0: number; x1: number; z1: number }, p: Vec, d: Vec) {
  const ax = d.x > 1e-6 ? (r.x1 - p.x) / d.x : d.x < -1e-6 ? (r.x0 - p.x) / d.x : Infinity;
  const az = d.z > 1e-6 ? (r.z1 - p.z) / d.z : d.z < -1e-6 ? (r.z0 - p.z) / d.z : Infinity;
  return Math.max(0, Math.min(ax, az));
}
/** Whose country each capital's in (WORLD_AT), and how far off it there. */
const CITY_AT: Record<City, [near: ZoneKind, x: number, z: number]> = {
  kingsreach: ['town', 0, 0], ironforge: ['dunmorogh', 0.2, -0.3], darnassus: ['teldrassil', -0.3, 0], exodar: ['azuremyst', -0.2, 0], orgrimar: ['durotar', 0, 0], thunderbluff: ['mulgore', 0, -0.2],
  undercity: ['tirisfal', 0, 0.2], silvermoon: ['eversong', 0, -0.2], shattrath: ['terokkar', -0.2, -0.3], dalaran: ['crystalsong', 0, 0.2],
};
/** Where a zone lies on the world map; the town, by which capital it is. */
const mapAt = (k: ZoneKind, city: City): [number, number] => { if (k !== 'town') return WORLD_AT[k]; const [near, x, z] = CITY_AT[city], a = WORLD_AT[near]; return [a[0] + x, a[1] + z]; };
/** Which way a zone lies from another on the world map (north is −z), either of them the capital given. */
export function bearing(from: ZoneKind, to: ZoneKind, fromCity: City = 'kingsreach', toCity: City = fromCity): Vec {
  const a = mapAt(from, fromCity), b = mapAt(to, toCity), d = { x: b[0] - a[0], z: b[1] - a[1] }, l = len(d);
  return l ? { x: d.x / l, z: d.z / l } : { x: 0, z: -1 };
}
/** The way you're flying, and the zone it ends in. */
export const flightBearing = (s: State, f: { to: ZoneKind; city?: City }): Vec => { const c = cityOf(s.townSeed); return bearing(hereKind(s), f.to, c, f.city ?? c); };
export const flightSeed = (s: State, f: { to: ZoneKind; city?: City }): number => zoneSeed(f.to === 'town' && f.city ? withCity(s.townSeed, f.city) : s.townSeed, f.to);
/** The capitals the flight master will take you to: every one of your side's but the one you're in. */
export const capitals = (s: State): City[] => CITIES[sideOf(s.townSeed)].filter(c => hereKind(s) !== 'town' || c !== cityOf(s.townSeed));

/** Fly from a flight master (within reach of him) to another zone: up on his gryphon, out over the zone the way the
 *  other lies on the map (Steve 2026-12-17: "have gryphons fly you there in real time, not just a loading screen"). */
function fly(s: State, to: ZoneKind, ev: GameEvent[], city?: City | null) {
  const z = zone(s.worldSeed), p = s.player;
  if (s.rift?.on || !(to === 'town' ? capitals(s).includes(city ?? cityOf(s.townSeed)) : flights(s).includes(to)) || len(sub(z.flight.at, p.pos)) > HEARTH.talk + 1 || s.phase !== 'fight' || p.flight) return;
  const goal = { to, ...(to === 'town' && city && { city }) }, d = flightBearing(s, goal), from = { ...p.pos }, far = toEdge(zoneRect(z), from, d) + FLIGHT.past;
  p.flight = { ...goal, leg: 0, from, end: { x: from.x + d.x * far, z: from.z + d.z * far }, d: 0 };
  p.vel = { x: 0, z: 0 }; p.auto = false; p.target = null; p.next = null; p.hearthT = 0; p.action = { kind: 'none' }; p.mounted = false; p.facing = angleOf(d);
  ev.push({ type: 'takeoff', to });
}

/** The gryphon's way in over a zone, flying `dir`: from out past its edge (in the clouds) to its flight master. */
export function inbound(z: Zone, dir: Vec) {
  const end = { ...z.flight.land }, far = toEdge(zoneRect(z), end, { x: -dir.x, z: -dir.z }) + FLIGHT.past;
  return { from: { x: end.x - dir.x * far, z: end.z - dir.z * far }, end };
}

/** On the gryphon: along the leg at its speed, nothing about you stirring; out past the zone's edge (in the clouds) the
 *  zone you're bound for comes in under you, without a break, and it flies on in over it to its flight master. */
function flyOn(s: State, f: Flight, ev: GameEvent[]) {
  const p = s.player, L = len(sub(f.end, f.from)) || 1, dir = { x: (f.end.x - f.from.x) / L, z: (f.end.z - f.from.z) / L };
  f.d = Math.min(L, f.d + FLIGHT.speed * TICK);
  p.pos = { x: f.from.x + dir.x * f.d, z: f.from.z + dir.z * f.d }; p.vel = { x: dir.x * FLIGHT.speed, z: dir.z * FLIGHT.speed }; p.facing = angleOf(dir);
  if (f.d < L) return;
  if (f.leg === 0) {
    const was = { ...p.pos };
    travel(s, f.to, ev, f.city);
    const { from, end: land } = inbound(zone(s.worldSeed), dir);
    p.pos = { ...from }; p.facing = angleOf(dir); p.vel = { x: dir.x * FLIGHT.speed, z: dir.z * FLIGHT.speed };
    p.flight = { to: f.to, leg: 1, from, end: land, d: 0 };
    const e = ev.find(x => x.type === 'flew'); if (e && e.type === 'flew') e.shift = sub(from, was); // (over in the clouds: on without a break)
    return;
  }
  p.flight = undefined; p.vel = { x: 0, z: 0 }; p.pos = { ...f.end };
  ev.push({ type: 'landed', to: f.to });
}

/** Whether an ability has an enemy in range to use it on (its button lit, rage or Focus permitting): in reach for the
 *  Knight's blows, Thunder Clap's radius for it, Charge's range (not too close) for it, bow range for the Archer's
 *  shots; Frost Trap any time. */
/** Whether a blow of `k`'s would land on `e` at its opener's strength (Skill.fresh: Ambush). */
const opensOn = (p: Player, k: Skill, e: Enemy) => !!k.fresh && (!!p.unseen || e.hp > e.maxHp * FRESH_OVER);
/** Whether a move pressed now would land at its opener's strength, on whoever it would go for: its button glows. */
export function opensNow(s: State, id: AbilityId): boolean {
  const k = skillOf(id), p = s.player; if (!k?.fresh || !inRangeFor(s, id)) return false;
  const reach = k.range ?? (isRanged(s.cls) ? RANGED.range : mods(s).reach + PLAYER.radius + 0.5), near = (e?: Enemy | null): e is Enemy => !!e && targetable(e) && len(sub(e.pos, p.pos)) <= reach + ENEMIES[e.type].radius;
  const mine = s.enemies.find(e => e.id === p.target), e = near(mine) ? mine : pickTarget(s, reach + 1, p.facing);
  return near(e) && opensOn(p, k, e);
}
export function inRangeFor(s: State, want: AbilityId): boolean {
  const p = s.player, m = mods(s), id = TWIN[want] ?? want; // (a twin class's moves: their Warrior's or Hunter's twins')
  const near = (r: number, min = 0) => s.enemies.some(e => { const d = len(sub(e.pos, p.pos)); return targetable(e) && d <= r + ENEMIES[e.type].radius && d >= min; });
  const sk = skillOf(id);
  if (sk) {
    if (sk.pet && !petUp(s)) return false;
    if (sk.aim === 'self') return sk.radius && !sk.heal ? near(sk.radius) : true;
    return near(sk.range ?? (isRanged(s.cls) ? RANGED.range : m.reach + PLAYER.radius + 0.5));
  }
  if (id === 'rend' && s.cls === 'paladin') return near(IDENTITY.ground.radius); // (Consecration: the ground he stands on)
  if (id === 'trap') return SPRUNG.includes(s.cls ?? 'knight') ? near(ABILITIES.nova.radius) : true; // (Frost Nova: round her)
  if (id === 'pummel' || id === 'counterspell') { // (the interrupts: at your target)
    const t = s.enemies.find(e => e.id === p.target), d = t ? len(sub(t.pos, p.pos)) - ENEMIES[t.type].radius : Infinity;
    return d <= (id === 'counterspell' ? RANGED.range : m.reach + PLAYER.radius + 0.5);
  }
  if (isRanged(s.cls)) return near(RANGED.range);
  if (id === 'charge' && (s.cls === 'paladin' || s.cls === 'dreadknight') || id === 'execute' && s.cls === 'paladin') return near(CHARGE.range); // (Hammer of Justice and of Wrath: thrown, close up too)
  if (id === 'charge') return near(CHARGE.range + (WEAPON_TYPES[m.weapon].reach ? 3 : 0), CHARGE.min);
  if (id === 'thunderclap') return near(ABILITIES.thunderclap.radius);
  return near(m.reach + PLAYER.radius + 0.5);
}

/** Advance one tick. */
/** The share of its health an enemy of `level` has: less with the global cooldown on, as you make fewer moves (GCD). */
const eased = (s: State, level: number, boss = false) => !s.paced ? 1 : between(boss ? GCD.boss : GCD.mob, level);
/** The global cooldown on, as it is but in Diablo mode, or off: whoever's about has their health changed for it, as hurt as they were. */
function setPace(s: State, on: boolean) {
  const share = (e: Enemy) => eased(s, mightOf(e), isBoss(e.type)), was = s.enemies.map(share);
  if (on) s.paced = true; else { delete s.paced; s.player.gcd = 0; }
  s.enemies.forEach((e, i) => { const k = share(e) / was[i], left = e.hp / e.maxHp; e.maxHp = Math.max(1, Math.round(e.maxHp * k)); if (e.hp > 0) e.hp = Math.max(1, Math.round(e.maxHp * left)); });
}
/** One of a camp's ordinary mobs, as Diablo mode has more of: not a boss or his helpers, a rare elite, a named villain, a rival or one of a raid's own fights. */
const common = (e: Enemy) => e.camp > 0 && !isBoss(e.type) && !e.rare && !e.named && !e.rival && !e.foe && !e.owner;
/** Whether a kill leaves what one used to: in Diablo mode one in DIABLO.loot does (their ids run on, so it's shared out evenly), or the crowds would bring as many times the loot. */
const pays = (s: State, e: Enemy) => !s.diablo || !common(e) || e.id % DIABLO.loot === 0;
/** Diablo mode switched on or off (DIABLO): camps not fighting stand afresh in their new numbers; one that is keeps who's left, as hurt as they were
 *  (switched off, no more of them than there would be). The counts go with it (`matchCounts`). */
function setDiablo(s: State, on: boolean) {
  const busy = new Set(s.enemies.filter(e => common(e) && alive(e) && !['idle', 'home', 'spawn', 'lying'].includes(e.state)).map(e => e.camp)), mixed = new Set(s.enemies.filter(e => e.camp > 0 && !common(e)).map(e => e.camp)), deep = isRift(hereKind(s)), left = new Map<string, number>(), defs = campsOf(zone(s.worldSeed));
  if (on) s.diablo = true; else delete s.diablo;
  s.enemies = s.enemies.filter(e => {
    if (!common(e) || !alive(e)) return true;
    if (!busy.has(e.camp) && !mixed.has(e.camp)) return false;
    const its = between(DIABLO.hp, e.level), k = on ? its : 1 / its, share = e.hp / e.maxHp; e.maxHp = Math.max(1, Math.round(e.maxHp * k * (e.lead ? on ? DIABLO.elite.hp : 1 / DIABLO.elite.hp : 1))); e.hp = Math.max(1, Math.round(e.maxHp * share));
    const slot = `${e.camp}:${e.slot}`, n = (left.get(slot) ?? 0) + 1; left.set(slot, n);
    return on || n <= packSize(defs.get(e.camp)?.enemies[e.slot ?? 0] ?? e.type, s.level, deep);
  });
  for (const c of s.camps) if (c.status === 'awake' && !busy.has(c.id) && !mixed.has(c.id)) c.status = 'dormant';
}
export function step(prev: State, input: Input): { state: State; events: GameEvent[] } {
  const s: State = clone(prev);
  const ev: GameEvent[] = [];
  bagRoom = input.bagRoom ?? (input.bagFull ? 0 : Infinity); stacks = input.stacks ?? []; noJunk = !!input.noJunk; raresGot = input.raresGot ?? {}; villainsGot = input.villainsGot ?? {}; slain = input.slain;
  s.tick++;
  if (!!input.diablo !== !!s.diablo && s.phase === 'fight' && !s.player.flight) setDiablo(s, !!input.diablo);
  if (!!s.paced === !!s.diablo) setPace(s, !s.diablo); // (the global cooldown: everywhere but Diablo mode)
  matchCounts(s);
  updateChests(s);
  if (PROFESSIONS.on) { if (!s.player.flight) gather(s, ev); regrow(s); }
  if (s.phase !== 'fight') { fallen(s, input, ev); return { state: s, events: ev }; }
  if (s.player.flight) { flyOn(s, s.player.flight, ev); return { state: s, events: ev }; } // (on the gryphon: the world holds still under you)
  const p = s.player, hp0 = p.hp;
  const n0 = ev.length;
  updatePlayer(s, p, input, ev);
  if (s.worldSeed !== prev.worldSeed) return { state: s, events: ev }; // (walked out into the next zone: it starts next tick)
  findPath(s, ev);
  // A twin class's moves run as their Warrior's or Hunter's (TWIN); the buttons hear back under the class's own names.
  if (s.cls && BASE_OF[s.cls] !== s.cls) for (let k = n0; k < ev.length; k++) { const e = ev[k]; if (e.type === 'ability' || e.type === 'noRage') e.id = ownMove(s.cls, e.id); }
  if (input.tame) tame(s, input.tame, ev);
  updatePet(s, ev);
  if (input.abandon !== undefined && input.abandon !== null) abandon(s, input.abandon, ev);
  if (input.talk !== undefined && input.talk !== null) talk(s, input.talk, ev, input.pick ?? 0, input.bagFull);
  if (input.fly) fly(s, input.fly, ev, input.city);
  if (input.trade) trade(s, input.trade, ev);
  if (input.rift && s.phase === 'fight') { enterRift(s, input.rift, !!input.riftAny, ev); if (s.rift?.on && hereKind(prev) === 'town') return { state: s, events: ev }; }
  if (s.owed && s.phase === 'fight' && !p.flight) settle(s, ev);
  if (s.tick % 30 === 0) stockHere(s); // (a level gained may be all its quests waited for)
  if (input.board && !p.flight) {
    const at = boardAt(s), k = hereKind(s), offers = s.givers.filter(g => g.where === k && g.status === 'offer');
    if (at && Math.hypot(at.x - s.player.pos.x, at.z - s.player.pos.z) <= BOUNTY.reach) {
      if (bountiesReady(s) || !offers.length) handInBounties(s, ev, input.bagFull, input.boardQuest);
      else if (s.givers.filter(g => (g.status === 'taken' || g.status === 'done') && !isErrand(g.quest)).length + offers.length > QUEST.log) ev.push({ type: 'questLogFull' });
      else { for (const g of offers) { takeQuest(s, g); remember(s.recent.quests, g.quest, FRESH.quests); } s.took = k; ev.push({ type: 'bountiesTaken', zone: k }); }
    }
  }
  if (input.visit && s.bounty && hereKind(s) === 'town') visited(s, input.visit, ev);
  if (s.phase === 'fight') scout(s, ev);
  if (s.risen !== undefined && s.phase === 'fight') riseOn(s, ev, input.bagFull);
  if (input.loot && s.phase === 'fight') loot(s, ev, input.bagRoom ?? (input.bagFull ? 0 : Infinity));
  const places = fanned(s);
  for (const e of s.enemies) updateEnemy(s, e, ev, places.get(e.id));
  updateShots(s, ev);
  updateHearth(s, hp0, ev);
  updateTrap(s, ev);
  updateGrounds(s, ev);
  assignTokens(s);
  separate(s);
  s.enemies = s.enemies.filter(e => !gone(e));
  updateCamps(s, ev);
  updateFight(s, ev);
  updateLair(s, ev);
  updateRival(s, ev);
  updateRift(s, ev);
  if (hereKind(s) !== hereKind(prev) && s.rift?.on) return { state: s, events: ev }; // (stepped in: it starts next tick)
  if (s.bounty) for (const e of s.enemies) if (lootable(e)) emptyBody(s, e, ev); // (Questfall: nothing waits in a body, Steve 2026-12-20; bodies from older builds or a full bag included)
  if (s.phase === 'fight') {
    updateLoot(s, ev, false, input.bagFull);
    const c = chestNear(s); if (c) openChest(s, c.at, ev, bagRoom); // (run over it and it opens, as items are picked up: Steve 2026-12-21)
    updateCave(s, ev); updateCrumb(s, ev); updateDiscover(s, ev);
  }
  if (p.hp <= 0) die(s, ev);
  return { state: s, events: ev };
}

// ------------------------------------------------------------------------------------------------------- death (WoW's)

/** You fall: your body lies where you fell, and everything that was after you gives up and goes home (healing as it
 *  goes, as WoW's mobs evade). The run goes on: Release Spirit, run back as a ghost, and get up again. */
function die(s: State, ev: GameEvent[]) {
  const p = s.player;
  s.phase = 'dead'; p.hp = 0; s.corpse = { ...p.pos };
  p.auto = false; p.target = null; p.next = null; p.vel = { x: 0, z: 0 }; p.action = { kind: 'none' }; p.hearthT = 0; p.runT = 0; p.shield = 0; p.unseen = p.quick = undefined; Object.assign(p, SPENT);
  if (p.mounted) { p.mounted = false; ev.push({ type: 'mount', on: false }); }
  const foe = s.enemies.find(e => e.rival && alive(e) && hostile(e));
  if (foe) ev.push({ type: 'gloat', who: foe.rival! });
  for (const e of s.enemies) if (alive(e)) {
    if (e.state !== 'idle' && e.state !== 'lying' && e.state !== 'spawn') { evade(e); if (e.camp === RIVAL_CAMP) { e.state = 'idle'; e.left = true; } } // (a rival stands over you till you release)
    if (e.camp === 0) e.hp = e.maxHp;
  }
  s.shots = s.shots.filter(sh => sh.mine);
  delete s.trail; p.dazeT = p.ran = 0;
  if (s.rift?.on) s.rift.fell = true;
  if (s.fight) { s.fight.lost = true; if (s.fight.over) s.corpse = { ...(padsHere(s)?.[0] ?? s.corpse) }; } // (fallen on their deck: your body's brought back to yours)
  ev.push({ type: 'die', pos: { ...s.corpse } });
}

/** Where a ghost rises: the zone's graveyard nearest the corpse (wayside.ts), or where you land if it has none. */
export const graveyardFor = (z: Zone, by: Vec): Vec => (z.graveyards ?? []).reduce<Vec | undefined>((b, g) => (!b || len(sub(g.at, by)) < len(sub(b, by)) ? g.at : b), undefined) ?? z.flight.land;

/** Fallen or a ghost: the world goes on about you (they walk home, camps keep), but nothing sees you. Fallen, Release
 *  Spirit puts you at the nearest graveyard; a ghost runs (faster than you do) and, within reach of the corpse, comes
 *  back to life where it stands. */
function fallen(s: State, input: Input, ev: GameEvent[]) {
  const p = s.player;
  s.corpse ??= { ...p.pos };
  if (s.phase === 'dead' && input.release) {
    const z = zone(s.worldSeed), to = z.kind === 'town' ? { ...townOf(s).hearth } : s.rift?.on ? { ...s.rift.at } : { ...graveyardFor(z, s.corpse) }; // (in a rift: where you stepped out)
    collide(s.worldSeed, to, PLAYER.radius);
    s.enemies = s.enemies.filter(e => e.camp !== RIVAL_CAMP || !alive(e)); // (the rival who did it moves on: no camping your corpse)
    ev.push({ type: 'release', from: { ...p.pos }, to: { ...to } });
    s.phase = 'ghost'; p.pos = to; p.vel = { x: 0, z: 0 };
  } else if (s.phase === 'ghost') {
    const mv = len(input.move) > 0.12 ? input.move : { x: 0, z: 0 }, moving = len(mv) > 0;
    const want = { x: mv.x * PLAYER.speed * GHOST.speed, z: mv.z * PLAYER.speed * GHOST.speed };
    const dv = sub(want, p.vel), dl = len(dv), rate = (moving ? PLAYER.accel : PLAYER.decel) * TICK;
    p.vel = dl <= rate ? want : { x: p.vel.x + dv.x / dl * rate, z: p.vel.z + dv.z / dl * rate };
    if (input.face !== undefined) p.facing = turnTo(p.facing, input.face, PLAYER.turn * TICK);
    else if (moving) p.facing = turnTo(p.facing, angleOf(mv), PLAYER.turn * TICK);
    p.pos = { x: p.pos.x + p.vel.x * TICK, z: p.pos.z + p.vel.z * TICK };
    collide(s.worldSeed, p.pos, PLAYER.radius);
    if (input.revive && canRevive(s)) {
      s.phase = 'fight'; s.corpse = null;
      p.hp = Math.max(1, Math.round(p.maxHp * GHOST.hp)); p.calm = 0; p.invuln = 1; p.vel = { x: 0, z: 0 };
      if (s.pet) { s.pet.pos = { x: p.pos.x + Math.sin(p.facing + 2.4) * 1.4, z: p.pos.z + Math.cos(p.facing + 2.4) * 1.4 }; s.pet.target = null; }
      ev.push({ type: 'revive', pos: { ...p.pos } });
    }
  }
  for (const e of s.enemies) updateEnemy(s, e, ev);
  updateShots(s, ev);
  separate(s);
  s.enemies = s.enemies.filter(e => !gone(e));
  if (s.phase === 'ghost') updateCave(s, ev);
}

/** A ghost who can come back to life: close enough to its corpse or, in a dungeon or raid, beside a Spirit Healer (Steve 2026-12-29: "Yes, at the way in"). */
export const canRevive = (s: State) => s.phase === 'ghost' && !!s.corpse && (len(sub(s.player.pos, s.corpse)) <= GHOST.reach || byHealer(s));
/** By one, that is, in a dungeon or raid. */
export const byHealer = (s: State) => !!s.rift?.on && healersIn(zone(s.worldSeed), s.worldSeed, s.rift.at).some(h => len(sub(s.player.pos, h.healer)) <= GHOST.healer);

// ---------------------------------------------------------------------------------------------------------------- player

/** Auto-aim: the enemy nearest to you, weighted towards the direction you're pushing (or facing). */
/** An enemy that's up and after you (not asleep, lying, rising or going home). */
const hostile = (e: Enemy) => e.state !== 'idle' && e.state !== 'home' && e.state !== 'spawn' && e.state !== 'lying';

export function pickTarget(s: State, range: number, aim: number, ok: (e: Enemy) => boolean = () => true): Enemy | null {
  let best: Enemy | null = null, bestScore = Infinity;
  for (const e of s.enemies) {
    if (!targetable(e) || !ok(e)) continue;
    const d = sub(e.pos, s.player.pos), dist = len(d);
    if (dist > range) continue;
    const score = dist + Math.abs(wrap(angleOf(d) - aim)) * 1.6 + ((e.state === 'idle' || e.state === 'home') && mild(s, e) ? 8 : 0); // (a grazing stag isn't struck by a swing meant for the wolf beside it)
    if (score < bestScore) { bestScore = score; best = e; }
  }
  return best;
}

/** How far a target can get before you lose it. */
const LOSE_TARGET = 14;
/** What a tap on an enemy does: fights it, or too far off for that and with no fight on, looks at it (null: nothing, it's out of range). */
export function tapDoes(s: State, e: Enemy): 'fight' | 'look' | null {
  const d = len(sub(e.pos, s.player.pos));
  return !targetable(e) ? null : d < (isRanged(s.cls) ? RANGED.lose : LOSE_TARGET) ? 'fight' : !s.player.auto && d < LOOK_RANGE ? 'look' : null;
}

/** What the next and previous target buttons go round: every enemy you could tap, as near as you'd keep it as a target,
 *  but only those fighting you while any are (the camp beyond isn't in the pack you're fighting), in order round you
 *  clockwise (to the right on screen, whichever way the camera looks). Order round you, not by distance, so it holds
 *  still as you turn and walk: pressing next goes on round the pack, each once, and back to the first. */
export function cycleTargets(s: State): Enemy[] {
  const p = s.player, lose = isRanged(s.cls) ? RANGED.lose : LOSE_TARGET;
  const near = s.enemies.filter(e => targetable(e) && len(sub(e.pos, p.pos)) < lose);
  const fighting = near.filter(hostile);
  const ring = (fighting.length ? fighting : near).map(e => ({ e, a: Math.atan2(e.pos.x - p.pos.x, -(e.pos.z - p.pos.z)), d: len(sub(e.pos, p.pos)) }));
  ring.sort((u, v) => u.a - v.a || u.d - v.d || u.e.id - v.e.id);
  return ring.map(r => r.e);
}

/** The next (1) or previous (-1) target round you from yours (with none, or yours not in the ring: the nearest). */
export function cycleTarget(s: State, dir: 1 | -1): Enemy | null {
  const ring = cycleTargets(s);
  if (!ring.length) return null;
  const i = ring.findIndex(e => e.id === s.player.target);
  if (i < 0) return ring.reduce((a, b) => len(sub(b.pos, s.player.pos)) < len(sub(a.pos, s.player.pos)) ? b : a);
  return ring[(i + dir + ring.length) % ring.length];
}

/** A move of yours being struck (not an auto attack), and when in it the blow lands, s. */
type Move = Extract<Player['action'], { kind: 'ability' | 'clap' | 'swing' }>;
const isMove = (a: Player['action']): a is Move => a.kind === 'ability' || a.kind === 'clap' || (a.kind === 'swing' && a.with !== 'auto');
/** What cuts a channel short, rather than waiting for its end: an interrupt, and what saves you (a heal, a shield, an escape). */
const cutsShort = (id: AbilityId) => { const b = TWIN[id] ?? id, k = skillOf(b); return OFF_GCD.includes(b) || !!k && (k.move === 'back' || k.move === 'blink' || k.aim === 'self' && !k.damage && !!(k.heal || k.guard || k.immune || k.bones || k.fear)); };
const landsAt = (a: Move) => a.kind === 'ability' ? STRIKE.windup : a.kind === 'clap' ? THUNDERCLAP.windup : SWING.windup;

function updatePlayer(s: State, p: Player, input: Input, ev: GameEvent[]) {
  const mv = len(input.move) > 0.12 ? input.move : { x: 0, z: 0 };
  const moving = len(mv) > 0;
  const aim = moving ? angleOf(mv) : p.facing;
  // The Hearthstone: its cast begins (off the horse, auto attack off); moving or using anything else stops it.
  if (input.hearth && p.hearthT <= 0) {
    p.hearthT = HEARTH.cast; p.auto = false; p.next = null;
    if (p.mounted) { p.mounted = false; p.runT = 0; ev.push({ type: 'mount', on: false }); }
    ev.push({ type: 'hearth', on: true });
  } else if (p.hearthT > 0 && (moving || input.strike || input.ability || input.swap || (input.target !== undefined && input.target !== null) || input.cycle)) {
    p.hearthT = 0; ev.push({ type: 'hearth', on: false });
  }
  p.chargeCd = Math.max(0, p.chargeCd - TICK);
  p.invuln = Math.max(0, p.invuln - TICK);
  // Out of the fight for a while, health comes back.
  p.calm += TICK;
  const m = mods(s);
  if (p.calm > m.regenAfter && p.hp > 0 && !bossOn(s)) p.hp = Math.min(p.maxHp, p.hp + m.regen * TICK);
  // Overpower (and its twins) is for the fight it came up in: once nothing is fighting you, it goes.
  if (p.overpowerT > 0 && !s.enemies.some(e => alive(e) && hostile(e))) p.overpowerT = 0;
  if (p.saved && !s.enemies.some(e => alive(e) && hostile(e))) p.saved = undefined;
  // Timers: the swing timers, the GCD and cooldowns run all the time.
  if (p.unseen && (p.unseen -= TICK) <= 0) found(s);
  p.swingT = Math.max(0, p.swingT - TICK); p.offT = Math.max(0, p.offT - TICK); p.shotT = Math.max(0, (p.shotT ?? 0) - TICK); p.trapCd = Math.max(0, (p.trapCd ?? 0) - TICK);
  if (p.cds) for (const k of Object.keys(p.cds) as AbilityId[]) if ((p.cds[k]! -= TICK) <= 0) delete p.cds[k];
  if (s.diablo) p.rage = m.rageMax; // (nothing costs any)
  p.gcd = Math.max(0, p.gcd - TICK); p.clapCd = Math.max(0, p.clapCd - TICK);
  const a = p.action;
  const busy = a.kind === 'charge' || a.kind === 'dash' || a.kind === 'rocket' || a.kind === 'clap' || a.kind === 'ability' || a.kind === 'channel';
  // (Locked: mid-rush, or a move of yours still on its way to landing. A press then is kept, PRESS.keep, and goes off as
  // soon as it can: none is lost.)
  const locked = a.kind === 'charge' || a.kind === 'dash' || a.kind === 'rocket' || (isMove(a) && !(a.hit && a.t >= landsAt(a) + PRESS.after));
  const archer = isRanged(s.cls); // (the Archer, or the Mage: the same rules from range)

  // The style button: on to the next fighting style you have the weapons (and the level) for, any time but mid-charge
  // or mid-ability. Its gear comes with it; the swing timers start afresh.
  if (input.swap && !busy) {
    const all = stylesOf(s.kit, s.level, s.skills), next = all[(all.indexOf(s.style) + 1) % all.length];
    if (next && next !== s.style) {
      setStyle(s, next);
      if (p.action.kind === 'swing' || p.action.kind === 'recover') p.action = { kind: 'none' };
      p.swingT = m.swingTime * 0.5; p.offT = m.offTime;
      ev.push({ type: 'swapStyle', style: next });
    }
  }
  const mm = mods(s); // (after a switch)

  // Your target: kept while it lives and stays near; a dead or lost one gives way to the nearest enemy fighting you.
  const lose = archer ? RANGED.lose : LOSE_TARGET;
  let tgt = s.enemies.find(e => e.id === p.target && targetable(e) && len(sub(e.pos, p.pos)) < lose);
  if (!tgt && p.auto) {
    const near = pickTarget(s, AIM_RANGE, aim, e => e.state !== 'idle' && e.state !== 'home');
    p.target = near?.id ?? null; tgt = near ?? undefined;
    if (!near) { p.auto = false; p.next = null; } else ev.push({ type: 'autoOn', target: near.id });
  }
  if (!p.auto && p.target !== null && !s.enemies.some(e => e.id === p.target && targetable(e) && len(sub(e.pos, p.pos)) < LOOK_RANGE)) p.target = null; // (one only looked at, gone)
  const inReach = (e: Enemy | undefined, extra = 0) => !!e && len(sub(e.pos, p.pos)) <= mm.reach + PLAYER.radius + ENEMIES[e.type].radius + extra;
  /** Turn auto attack on at an enemy (the one asked for, or yours, or the nearest you're pushing at). */
  const attack = (e?: Enemy) => {
    const t = e ?? (tgt && (inReach(tgt, 1) || !inReach(pickTarget(s, AIM_RANGE, aim) ?? undefined)) ? tgt : pickTarget(s, AIM_RANGE, aim) ?? undefined);
    if (!t) return undefined;
    if (!p.auto || p.target !== t.id) ev.push({ type: 'autoOn', target: t.id });
    p.auto = true; p.target = t.id; tgt = t;
    return t;
  };

  // Auto attack (no button: J on a keyboard, for testing): it starts by itself once an enemy fighting you is in reach
  // (or attacks you, below).
  const touched = input.target != null ? s.enemies.find(e => e.id === input.target) : undefined, does = touched && tapDoes(s, touched);
  if (does === 'look') p.target = touched!.id;
  const tapped = input.target != null ? does === 'fight' ? touched : undefined
    : input.cycle ? cycleTarget(s, input.cycle) ?? undefined : undefined; // (the next or previous target button: as a tap on it)
  if (tapped) attack(tapped); // (tapped: your target now, and auto attack on it)
  else if (input.strike) attack(pickTarget(s, AIM_RANGE, aim) ?? undefined);
  else if (!p.auto && s.phase === 'fight' && !p.unseen) {
    // (the Archer: an enemy fighting her anywhere in bow range)
    const close = archer ? pickTarget(s, RANGED.range, aim, hostile) : pickTarget(s, mm.reach + 1.2, aim, e => hostile(e) && inReach(e));
    if (close) attack(close);
  }

  // Abilities (a twin class's as their Warrior's or Hunter's: the events are renamed back in step).
  let want = input.ability ?? null;
  if (want) p.press = undefined;
  else if (p.press && (p.press.t -= TICK) > 0) want = p.press.id;
  else p.press = undefined;
  // (And one made while the global cooldown runs goes off as it ends; not at something new, once the fight it was for is over.)
  const wait = want !== null && p.gcd > 0 && !OFF_GCD.includes(TWIN[want] ?? want), fought = () => s.enemies.some(e => alive(e) && hostile(e));
  if (want && wait && mm.knows(TWIN[want] ?? want) && !readyIn(p, mm, want, p.gcd)) { ev.push({ type: 'noRage', id: TWIN[want] ?? want }); p.press = undefined; want = null; } // (its own cooldown longer still: no use keeping it)
  const chan = a.kind === 'channel' ? a : null, stays = chan && want && !cutsShort(want) ? CHANNELS[chan.id]!.ticks * CHANNELS[chan.id]!.every - chan.t : 0;
  if (want && (locked || wait || stays)) { p.press ??= { id: want, t: Math.max(PRESS.keep, Math.max(p.gcd, stays) + 2 * TICK), ...(fought() ? { fight: true as const } : {}) }; want = null; }
  else if (want && p.press?.fight && !fought()) want = null, p.press = undefined;
  // (Diablo mode: each move on its own short cooldown; pressed just before it's up, kept till it is.)
  if (want && s.diablo && mm.knows(TWIN[want] ?? want) && !ready(s, mm, want)) { if (cooling(p, want) <= PRESS.keep) p.press ??= { id: want, t: PRESS.keep + TICK }; else { ev.push({ type: 'noRage', id: TWIN[want] ?? want }); p.press = undefined; } want = null; }
  if (want) {
    p.press = undefined;
    const id = TWIN[want] ?? want, cost = mm.cost(id);
    let failed = false;
    const fail = () => { failed = true; ev.push({ type: 'noRage', id }); };
    if (chan) p.action = { kind: 'none' };
    // (Elemental Mastery: this one is a sure crit. Presence of Mind: it has no cooldown.)
    const plain = !!skillOf(id)?.ready || OFF_GCD.includes(id), crits = p.crits, now = p.now && !plain, before = cooling(p, id);
    if (p.sureNext && !plain) p.crits = id;
    if (!mm.knows(id)) { /* not learned yet: the button isn't there */ }
    else if (skillOf(id)) castSkill(s, p, id as SkillId, tgt, aim, moving, mm, attack, fail, ev);
    else if (archer) archerAbility(s, p, id, tgt, aim, mm, attack, fail, ev);
    else if (id === 'heroic' || id === 'cleave') {
      // A blow of its own straight away, on the global cooldown (paid now; the swing timer carries on as it was).
      const t = tgt && inReach(tgt, 0.5) ? tgt : pickTarget(s, mm.reach + 1.5, aim) ?? undefined;
      if (!t || !inReach(t, 0.5) || p.rage < cost) fail();
      else {
        attack(t);
        pay(s, id, cost); p.gcd = pause(s); if (!moving) p.facing = angleOf(sub(t.pos, p.pos));
        p.action = { kind: 'swing', hand: 'main', t: 0, target: t.id, hit: false, with: id, n: p.swings++ };
        ev.push({ type: 'ability', id }, { type: 'swing', step: p.swings, hand: 'main', with: id });
      }
    }
    else if (id === 'rend' && s.cls === 'paladin') {
      // Consecration: the ground he stands on burns what's on it, and heals him while he's there.
      const g = IDENTITY.ground;
      if (p.rage < cost || !s.enemies.some(e => targetable(e) && len(sub(e.pos, p.pos)) <= g.radius + ENEMIES[e.type].radius)) fail();
      else { pay(s, id, cost); p.gcd = pause(s); layGround(s, 'consecration', p.pos, g, mm.rank('rend')); ev.push({ type: 'ability', id }, { type: 'shock', pos: { ...p.pos }, radius: g.radius }); empower(s, 'consecration', null, p.pos, ev); }
    }
    else if (id === 'charge' && s.cls === 'paladin') {
      // Hammer of Justice: Charge's numbers, thrown (no rush: Steve, paladins don't rush about): it lands a moment later.
      const t = tgt && len(sub(tgt.pos, p.pos)) <= CHARGE.range + ENEMIES[tgt.type].radius ? tgt : pickTarget(s, CHARGE.range, aim) ?? undefined;
      if (!ready(s, mm, id) || !t) fail();
      else {
        p.chargeCd += mm.chargeCd; p.gcd = pause(s); p.facing = angleOf(sub(t.pos, p.pos));
        p.action = { kind: 'recover', t: 0, dur: HAMMER.recover };
        addRage(s, mm.chargeGain);
        attack(t);
        fire(s, { kind: 'hammer', mine: true, owner: 0, from: p.pos, dir: norm(sub(t.pos, p.pos)), speed: HAMMER.speed, damage: 0, ability: 'charge', target: t.id }, ev);
        ev.push({ type: 'throw' }, { type: 'ability', id });
      }
    }
    else if (id === 'charge' && s.cls === 'dreadknight') {
      // Death Grip: Charge's numbers, but the enemy is dragged to him (a boss only feels the blow).
      const t = tgt && len(sub(tgt.pos, p.pos)) <= CHARGE.range + ENEMIES[tgt.type].radius ? tgt : pickTarget(s, CHARGE.range, aim) ?? undefined;
      if (!ready(s, mm, id) || !t) fail();
      else {
        p.chargeCd += mm.chargeCd; p.gcd = pause(s); p.facing = angleOf(sub(t.pos, p.pos));
        p.action = { kind: 'recover', t: 0, dur: GRIP.recover };
        addRage(s, mm.chargeGain);
        attack(t); aggroCamp(s, t.camp);
        ev.push({ type: 'ability', id }, { type: 'grip', from: { ...t.pos }, target: t.id });
        chargeImpact(s, p, t, ev, { ...t.pos });
        const away = sub(t.pos, p.pos), gap = len(away) - GRIP.stop - ENEMIES[t.type].radius;
        if (alive(t) && !isBoss(t.type) && gap > 0) { const v = norm(away); t.knock = { x: -v.x * gap * GRIP.pull, z: -v.z * gap * GRIP.pull }; }
      }
    }
    else if (id === 'charge') {
      const t = pickTarget(s, CHARGE.range + (WEAPON_TYPES[mm.weapon].reach ? 3 : 0), aim);
      if (!ready(s, mm, id) || !t || len(sub(t.pos, p.pos)) < CHARGE.min) fail();
      else {
        const dir = norm(sub(t.pos, p.pos));
        p.action = { kind: 'charge', t: 0, target: t.id, dir, hit: false };
        p.chargeCd += mm.chargeCd; p.gcd = pause(s); p.facing = angleOf(dir);
        addRage(s, mm.chargeGain);
        attack(t);
        ev.push({ type: 'charge' }, { type: 'ability', id });
      }
    } else if (id === 'thunderclap') {
      if (p.rage < cost || !ready(s, mm, id)) fail();
      else { pay(s, id, cost); p.gcd = pause(s); p.clapCd += mm.cooldown(id); p.action = { kind: 'clap', t: 0, hit: false }; ev.push({ type: 'ability', id }); }
    } else if (id === 'pummel') {
      // Pummel (Kick, Rebuke, Bash): your target's spell broken off, if it's casting one in your reach.
      const t = tgt && inReach(tgt, 0.5) && casting(tgt) ? tgt : undefined;
      if (!t || p.rage < cost) fail();
      else { attack(t); pay(s, id, cost); if (!moving) p.facing = angleOf(sub(t.pos, p.pos)); ev.push({ type: 'ability', id }); interrupt(s, t, id, ev); }
    } else if (id === 'execute' && s.cls === 'paladin') {
      // Hammer of Wrath: Execute's numbers, thrown (as WoW's; as far as Hammer of Justice).
      const near = (e: Enemy) => len(sub(e.pos, p.pos)) <= CHARGE.range + ENEMIES[e.type].radius, t = tgt && near(tgt) ? tgt : pickTarget(s, CHARGE.range, aim) ?? undefined;
      if (!t || p.rage < cost || !finishable(p, t)) fail();
      else {
        attack(t); pay(s, id, cost); p.gcd = pause(s); p.sure = undefined;
        if (!moving) p.facing = angleOf(sub(t.pos, p.pos));
        p.action = { kind: 'recover', t: 0, dur: HAMMER.recover };
        fire(s, { kind: 'hammer', mine: true, owner: 0, from: p.pos, dir: norm(sub(t.pos, p.pos)), speed: HAMMER.speed, damage: 0, ability: 'execute', target: t.id }, ev);
        ev.push({ type: 'ability', id });
      }
    } else {
      // Rend, Sunder Armor, Overpower, Execute: at your target (or the nearest) in reach.
      const t = tgt && inReach(tgt, 0.5) ? tgt : pickTarget(s, mm.reach + 1.5, aim) ?? undefined;
            const ok = (id === 'rend' || id === 'sunder' || id === 'overpower' || id === 'execute') && !!t && inReach(t, 0.5) && p.rage >= cost // (the Archer's are above)
        && (id !== 'overpower' || p.overpowerT > 0) && (id !== 'execute' || finishable(p, t));
      if (!ok) fail();
      else {
        attack(t);
        pay(s, id, cost); p.gcd = pause(s);
        if (id === 'overpower') p.overpowerT = 0;
        if (id === 'execute') p.sure = undefined;
        if (!moving) p.facing = angleOf(sub(t!.pos, p.pos));
        p.action = { kind: 'ability', id: id as 'rend', t: 0, target: t!.id, hit: false };
        ev.push({ type: 'ability', id });
        if (id === 'overpower') ev.push({ type: 'overpower' });
      }
    }
    const used = !failed && mm.knows(id) && !plain;
    if (!used) p.crits = crits; else { if (p.sureNext) p.sureNext = undefined; else p.crits = undefined; if (now) { p.now = undefined; cool(p, id, before); } if (p.primed === id) p.primed = undefined; }
    if (chan && failed) p.action = chan; // (it couldn't be used: the channel goes on)
    // (A swing it cut short lands all the same.)
    if (a.kind === 'swing' && a.with === 'auto' && !a.hit && p.action !== a) { const t2 = s.enemies.find(e => e.id === a.target && targetable(e)); if (t2 && inReach(t2, 0.5)) autoHit(s, p, t2, a.hand, 'auto', ev); }
  }

  // Auto attack: each hand swings when its timer's up and the target's in reach (it waits at 0 till then). (Not the
  // Archer: her auto attack is Auto Shot, below; her blades are for Raptor Strike.)
  // (Through a move of yours too, once it has landed: the swing's blow comes with it, so using your skills never costs you one.)
  const through = isMove(p.action) && p.action.hit;
  if (!archer && p.auto && tgt && !p.unseen && (p.action.kind === 'none' || through) && inReach(tgt) && !fleeing(s, tgt)) {
    const off = mm.offTime > 0 && p.offT <= 0 && p.swingT > TICK * 4, again = (h: 'main' | 'off') => mm.again[h] > 0 && rnd(s) < mm.again[h]; // (a fist weapon's: that hand's next blow comes straight after)
    if (through) {
      if (p.swingT <= 0) { p.swingT = again('main') ? 0 : mm.swingTime; swung(p); autoHit(s, p, tgt, 'main', 'auto', ev); }
      else if (off) { p.offT = again('off') ? 0 : mm.offTime; swung(p); autoHit(s, p, tgt, 'off', 'auto', ev); }
    } else if (p.swingT <= 0 || off) {
      const hand = off ? 'off' : 'main', w = 'auto' as const;
      if (!moving) p.facing = angleOf(sub(tgt.pos, p.pos));
      p.action = { kind: 'swing', hand, t: 0, target: tgt.id, hit: false, with: w, n: p.swings++ };
      if (hand === 'main') p.swingT = again('main') ? 0 : mm.swingTime; else p.offT = again('off') ? 0 : mm.offTime;
      swung(p);
      ev.push({ type: 'swing', step: p.swings, hand, with: w });
    }
  }

  // The Archer's Auto Shot: at her target anywhere in range (close up too), moving or not, when the shot timer's up.
  const inRange = (e: Enemy | undefined) => !!e && len(sub(e.pos, p.pos)) <= RANGED.range + ENEMIES[e.type].radius;
  if (archer && p.auto && tgt && !fleeing(s, tgt) && (p.action.kind === 'none' || p.action.kind === 'recover') && inRange(tgt) && p.shotT <= 0) {
    p.shotT = mm.shotTime; swung(p);
    for (let n = struckAgain(s); n >= 0; n--) fire(s, { kind: boltOf(s), mine: true, owner: 0, from: p.pos, dir: norm(sub(tgt.pos, p.pos)), speed: RANGED.arrow, damage: mm.shotDamage * mm.autos * (mm.knows('wandspec') ? 1 + ABILITIES.wandspec.bonus : 1) * boosted(p), target: tgt.id }, ev);
    ev.push({ type: 'shoot' });
    if (!moving) p.facing = angleOf(sub(tgt.pos, p.pos));
  }

  // Run the current action.
  const act = p.action;
  let speed = 0;
  if (act.kind === 'swing') {
    const t2 = s.enemies.find(e => e.id === act.target && targetable(e));
    act.t += TICK; if (!moving) damp(p, 0.6); // (moving, he swings on the run: below)
    if (t2 && !moving) p.facing = turnTo(p.facing, angleOf(sub(t2.pos, p.pos)), PLAYER.turn * 2 * TICK);
    if (!act.hit && act.t >= SWING.windup) {
      act.hit = true;
      if (t2) autoHit(s, p, t2, act.hand, act.with, ev);
    }
    if (act.t >= SWING.windup + SWING.recover) p.action = { kind: 'none' };
  } else if (act.kind === 'charge') {
    act.t += TICK;
    const t2 = s.enemies.find(e => e.id === act.target && alive(e));
    if (t2) act.dir = norm(sub(t2.pos, p.pos));
    p.vel = { x: act.dir.x * CHARGE.speed, z: act.dir.z * CHARGE.speed };
    p.facing = angleOf(act.dir);
    const contact = t2 && len(sub(t2.pos, p.pos)) <= PLAYER.radius + ENEMIES[t2.type].radius + 0.25;
    if (contact || act.t >= (t2 ? CHARGE.maxTime : CHARGE.noTargetDist / CHARGE.speed)) {
      if (act.skill) { if (t2) landSkill(s, act.skill, t2, { ...t2.pos }, ev); }
      else if (t2) chargeImpact(s, p, t2, ev);
      p.vel = { x: p.vel.x * 0.15, z: p.vel.z * 0.15 };
      p.action = { kind: 'recover', t: 0, dur: CHARGE.recover };
    }
  } else if (act.kind === 'dash') {
    act.t += TICK; p.vel = { x: act.dir.x * DASH.speed, z: act.dir.z * DASH.speed };
    if (act.t >= act.dur) { p.action = { kind: 'none' }; p.vel = { x: 0, z: 0 }; }
  } else if (act.kind === 'rocket') { // (over the drop between the ships: nothing in the way)
    act.t += TICK; const k = Math.min(1, act.t / act.dur), e = k * k * (3 - 2 * k); p.vel = { x: 0, z: 0 }; p.facing = angleOf(sub(act.to, act.from));
    p.pos = { x: act.from.x + (act.to.x - act.from.x) * e, z: act.from.z + (act.to.z - act.from.z) * e };
    if (k < 1) return;
    p.pos = { ...act.to }; p.action = { kind: 'none' };
  } else if (act.kind === 'ability') {
    const t2 = s.enemies.find(e => e.id === act.target && targetable(e));
    act.t += TICK; if (!moving) damp(p, 0.6);
    if (t2 && !moving) p.facing = turnTo(p.facing, angleOf(sub(t2.pos, p.pos)), PLAYER.turn * 3 * TICK);
    if (!act.hit && act.t >= STRIKE.windup) {
      act.hit = true;
      if (t2 && act.skill) landSkill(s, act.skill, t2, { ...t2.pos }, ev);
      else if (t2) abilityHit(s, p, t2, act.id, ev);
    }
    if (act.t >= STRIKE.windup + STRIKE.recover) p.action = { kind: 'none' };
  } else if (act.kind === 'clap') {
    const c = THUNDERCLAP, d = ABILITIES.thunderclap;
    act.t += TICK; if (!moving) damp(p, 0.6);
    if (!act.hit && act.t >= c.windup && act.skill) { act.hit = true; landSkill(s, act.skill, null, { ...p.pos }, ev); }
    if (!act.hit && act.t >= c.windup) {
      act.hit = true;
      ev.push({ type: 'thunderclap', pos: { ...p.pos }, radius: d.radius });
      let hits = 0;
      for (const e of s.enemies) {
        if (!targetable(e) || len(sub(e.pos, p.pos)) > d.radius + ENEMIES[e.type].radius) continue;
        damageEnemy(s, e, mm.unit * d.damage * mm.rank('thunderclap'), norm(sub(e.pos, p.pos)), c.knock, true, 'clap', hits ? 0 : c.hitstop, ev, { crit: mm.skill('thunderclap').crit });
        dazed(e, mm.clapStun + mm.skill('thunderclap').stun);
        hits++;
        if (alive(e)) e.slow = mm.clapSlow; // its attacks (everything it does) slowed
      }
      empower(s, ownMove(s.cls, 'thunderclap'), null, p.pos, ev);
      if (mm.rageHeal) mend(s, mm.rageHeal);
    }
    if (act.t >= c.windup + c.recover) p.action = { kind: 'none' };
  } else if (act.kind === 'channel') {
    // Standing still, a tick at a time, till it's done, you walk off, or it's dead or out of range.
    const c = CHANNELS[act.id]!, t2 = s.enemies.find(e => e.id === act.target && targetable(e));
    act.t += TICK; damp(p, 0.6);
    if (!moving) delete act.held;
    if (!t2 || len(sub(t2.pos, p.pos)) > RANGED.lose || (moving && !act.held)) p.action = { kind: 'none' };
    else {
      p.facing = turnTo(p.facing, angleOf(sub(t2.pos, p.pos)), PLAYER.turn * 3 * TICK);
      if (act.t >= c.every * (act.n + 1) - 1e-6) { act.n++; delete act.held; channelTick(s, act.id, t2, c.each, act.n < c.ticks, ev); if (act.n >= c.ticks) p.action = { kind: 'none' }; }
    }
  } else if (act.kind === 'recover') {
    act.t += TICK; damp(p, 0.8);
    if (act.t >= act.dur) p.action = { kind: 'none' };
  }
  // Swings, instant abilities and Thunder Clap never root him (as WoW): pushing, he runs on while they play out
  // (Steve 2026-12-19: movement felt sluggish, every swing stopped him dead). Charge and its recovery still do.
  const onRun = p.action.kind === 'swing' || p.action.kind === 'ability' || p.action.kind === 'clap';
  if (p.action.kind === 'none' || (onRun && moving)) speed = PLAYER.speed * mm.move * ((p.dazeT ?? 0) > 0 ? DAZE.slow : 1);
  p.ran = moving && s.phase === 'fight' ? (p.ran ?? 0) + TICK : 0; p.dazeT = Math.max(0, (p.dazeT ?? 0) - TICK);

  // Your mount: run a while (moving, not fighting) and you're mounted; fighting, being hurt or going in under a roof puts you back on foot.
  const fighting = p.action.kind !== 'none' || input.strike || !!input.ability || (p.auto && p.target !== null), hurt = p.calm < TICK * 1.5, roofed = m.riding && !outdoors(s.worldSeed, p.pos);
  if (p.mounted && (fighting || hurt || roofed || s.phase !== 'fight')) { p.mounted = false; p.runT = 0; ev.push({ type: 'mount', on: false }); }
  else if (!p.mounted) {
    p.runT = moving && !fighting && !hurt && !roofed && m.riding ? p.runT + TICK : 0; // (from MOUNT_LEVEL, riding bought)
    if (p.runT >= m.mountAfter) { p.mounted = true; ev.push({ type: 'mount', on: true }); }
  }
  // Free movement: accelerate towards the stick, ease to a stop, turn smoothly. He only moves when you drag.
  const go = mv, going = moving;
  if (p.action.kind === 'none' || (onRun && going)) {
    const ride = p.mounted ? m.mountSpeed : 1;
    const want = { x: go.x * speed * ride, z: go.z * speed * ride };
    const dv = sub(want, p.vel), dl = len(dv);
    const rate = (going ? PLAYER.accel : PLAYER.decel) * TICK;
    if (dl <= rate) p.vel = want; else p.vel = { x: p.vel.x + dv.x / dl * rate, z: p.vel.z + dv.z / dl * rate };
    // Standing with a target in reach he faces it (to swing); moving, he faces the way he goes.
    if (input.face !== undefined) { /* (the arrow keys turn him: below) */ } else if (going) p.facing = turnTo(p.facing, angleOf(go), PLAYER.turn * TICK);
    else if (p.auto && tgt && (inReach(tgt, 1) || (archer && inRange(tgt)))) p.facing = turnTo(p.facing, angleOf(sub(tgt.pos, p.pos)), PLAYER.turn * TICK);
  }
  // The arrow keys: he faces where they turn him, mid-swing too (as WoW's keyboard turning), not mid-Charge.
  if (input.face !== undefined && (p.action.kind === 'none' || onRun)) p.facing = turnTo(p.facing, input.face, PLAYER.turn * TICK);
  p.pos = { x: p.pos.x + p.vel.x * TICK, z: p.pos.z + p.vel.z * TICK };
  collide(s.worldSeed, p.pos, PLAYER.radius);
}

/** A channel begun on `t` (CHANNELS): paid for already; its first tick comes `every` s in. */
const channel = (p: Player, id: AbilityId, t: Enemy) => { p.facing = angleOf(sub(t.pos, p.pos)); p.action = { kind: 'channel', id, t: 0, n: 0, target: t.id, ...(len(p.vel) > 0.5 ? { held: true as const } : {}) }; };
/** One tick of it on `e`: a missile loosed, or the beam's pull there and then. */
function channelTick(s: State, own: AbilityId, e: Enemy, part: number, early: boolean, ev: GameEvent[]) {
  const p = s.player, m = mods(s), id = TWIN[own] ?? own, c = CHANNELS[own]!, dir = norm(sub(e.pos, p.pos));
  ev.push({ type: 'channel', id: own, target: e.id, pos: { ...e.pos }, n: p.action.kind === 'channel' ? p.action.n : 0 });
  if (c.slow) e.slow = Math.max(e.slow, c.slow);
  if (skillOf(id)) { landSkill(s, id as SkillId, e, { ...e.pos }, ev, part, early); return; }
  const damage = m.shotDamage * ABILITIES.multishot.share * m.rank('multishot') * part;
  if (!c.beam) { fire(s, { kind: boltOf(s), mine: true, owner: 0, from: p.pos, dir, speed: RANGED.arrow * 1.2, damage, ability: id as Shot['ability'], target: e.id }, ev); if (early) s.shots[s.shots.length - 1].early = true; return; }
  abilityArrow(s, { id: 0, kind: boltOf(s), mine: true, owner: 0, pos: { ...e.pos }, vel: dir, damage, life: 0, pierce: 0, hit: [], ability: id as Shot['ability'], part, ...(early ? { early: true as const } : {}) }, e, ev);
}

/** An Archer's ability (tapped): her shots, instant, at her target anywhere in range (moving or not); Frost Trap at her
 *  feet. */
function archerAbility(s: State, p: Player, id: AbilityId, tgt: Enemy | undefined, aim: number, mm: ReturnType<typeof mods>,
  attack: (e?: Enemy) => Enemy | undefined, fail: () => void, ev: GameEvent[]) {
  const cost = mm.cost(id), busy = p.action.kind !== 'none' && p.action.kind !== 'recover';
  if (busy) return;
  if (id === 'concussive' && !ready(s, mm, id)) { fail(); return; } // (Concussive Shot, as Charge: a cooldown, and it gives Focus)
  if (p.rage < cost) { fail(); return; }
  if (id === 'trap') {
    // Frost Trap: set at her feet (a fresh one replaces the last), waiting for the first enemy to come near. (The
    // Mage's Frost Nova: the same, sprung at once round her, if anything's in reach of it.)
    if (!ready(s, mm, id)) { fail(); return; }
    if (SPRUNG.includes(s.cls ?? 'knight')) {
      if (!s.enemies.some(e => targetable(e) && len(sub(e.pos, p.pos)) <= ABILITIES.nova.radius + ENEMIES[e.type].radius)) { fail(); return; }
      p.trapCd += mm.cooldown(id); pay(s, id, cost); p.gcd = pause(s);
      ev.push({ type: 'ability', id });
      spring(s, p.pos, ABILITIES.nova.radius, ev);
      return;
    }
    s.trap = { ...p.pos }; p.trapCd += mm.cooldown(id); pay(s, id, cost); p.gcd = pause(s);
    ev.push({ type: 'ability', id });
    return;
  }
  const inRange = (e: Enemy) => len(sub(e.pos, p.pos)) <= RANGED.range + ENEMIES[e.type].radius;
  if (id === 'counterspell') {
    // Counterspell (Silence, Spell Lock, Wind Shear): your target's spell broken off, if it's casting one in range.
    if (!tgt || !inRange(tgt) || !casting(tgt)) { fail(); return; }
    attack(tgt); pay(s, id, cost); p.facing = angleOf(sub(tgt.pos, p.pos));
    ev.push({ type: 'ability', id }); interrupt(s, tgt, id, ev);
    return;
  }
  const t = tgt && inRange(tgt) ? tgt : pickTarget(s, RANGED.range, aim) ?? undefined;
  if (!t || (id === 'killshot' && !finishable(p, t))) { fail(); return; }
  attack(t);
  pay(s, id, cost); p.gcd = pause(s);
  if (id === 'concussive') { p.chargeCd += mm.concCd; addRage(s, mm.concGain); } // (gives Focus, as Charge gives rage)
  if (id === 'killshot') p.sure = undefined;
  { const own = ownMove(s.cls, id); if (CHANNELS[own]) { ev.push({ type: 'ability', id }); channel(p, own, t); return; } }
  if (id === 'arcane' || id === 'multishot') {
    // Arcane Shot: one hard arrow. Multi-Shot: her target and the nearest others round it (Improved Multi-Shot: more).
    const loose = (e: Enemy, damage: number) => fire(s, { kind: boltOf(s), mine: true, owner: 0, from: p.pos, dir: norm(sub(e.pos, p.pos)), speed: RANGED.arrow * 1.2, damage, ability: id, target: e.id }, ev);
    if (id === 'arcane') loose(t, mm.shotDamage + mm.shotUnit * ABILITIES.arcane.bonus * mm.rank('arcane'));
    else {
      // (Rain of Fire: everything within ARPG.area of her target, for packs.)
      const d = ABILITIES.multishot, area = s.cls === 'warlock';
      const reach = ARPG.area + (mm.multiTargets - d.targets) * ARPG.areaTalent; // (Destructive Reach, Divine Fury: further)
      const near = s.enemies.filter(o => targetable(o) && o !== t && len(sub(o.pos, t.pos)) <= (area ? reach + ENEMIES[o.type].radius : d.radius) && inRange(o))
        .sort((a, b) => len(sub(a.pos, t.pos)) - len(sub(b.pos, t.pos))).slice(0, area ? undefined : mm.multiTargets - 1);
      [t, ...near].forEach((o, k) => {
        loose(o, mm.shotDamage * d.share * mm.rank('multishot'));
        if (s.cls === 'warlock') { const sh = s.shots[s.shots.length - 1], r = ARPG.rain; sh.pos = { ...o.pos }; sh.fall = Math.min(r.last, r.first + k * r.step); } // (Rain of Fire: down out of the sky, one after another)
      });
    }
    ev.push({ type: 'ability', id }, { type: 'shoot' });
    if (!len(p.vel)) p.facing = angleOf(sub(t.pos, p.pos));
    return;
  }
  const shoot = (e: Enemy) => fire(s, { kind: boltOf(s), mine: true, owner: 0, from: p.pos, dir: norm(sub(e.pos, p.pos)), speed: RANGED.arrow * 1.2, damage: 0, ability: id as Shot['ability'], target: e.id }, ev);
  shoot(t);
  ev.push({ type: 'ability', id }, { type: 'shoot' });
  if (!len(p.vel)) p.facing = angleOf(sub(t.pos, p.pos));
}

/** A move paid for (nothing, if the last auto attack made it free: Effects.clear). */
function pay(s: State, id: AbilityId, cost: number) {
  const p = s.player;
  if (s.diablo) { const k = skillOf(id); if (!(k ? k.rage < 0 || k.cooldown : TIMED.includes(id))) (p.cds ??= {})[id] = DIABLO.cooldown; } // (Diablo mode: a cooldown for those that have none; the rest have theirs where they're cast)
  if (p.primed === id) return; // (free: a talent's)
  if (p.free && freed(id)) p.free = undefined; else p.rage -= cost;
}
const TIMED: AbilityId[] = ['charge', 'concussive', 'thunderclap', 'trap'];

/** The global cooldown a move of yours starts: shorter while Power Infusion lasts, one of its moves spent (Skill.surge). */
function pause(s: State) {
  const p = s.player, b = p.surge, t = gcdOf(s.cls, s.style, s.paced) / (1 + (b?.haste ?? 0));
  if (b && --b.n <= 0) p.surge = undefined;
  return t;
}
/** A move's cooldown set to so much left. */
function cool(p: Player, id: AbilityId, t: number) {
  const k = skillOf(id);
  if (k ? k.rage < 0 : id === 'charge' || id === 'concussive') p.chargeCd = t;
  else if (id === 'thunderclap') p.clapCd = t;
  else if (id === 'trap') p.trapCd = t;
  else if (t > 0) (p.cds ??= {})[id] = t; else if (p.cds) delete p.cds[id];
}
/** Every counted buff gone (falling, or another world). */
const SPENT: Partial<Player> = { surge: undefined, seal: undefined, again: undefined, immune: undefined, bones: undefined, frenzy: undefined, reckon: undefined, now: undefined, sureNext: undefined, crits: undefined, victory: undefined, primed: undefined };
/** What's left of a counted skill, in blows or moves: the number on its button (none, 0). */
export const countLeft = (s: State, id: AbilityId): number => {
  const p = s.player, k = skillOf(id); if (!k) return 0;
  return (k.poison ? p.poison : k.quick ? p.quick?.n : k.next ? p.boost?.id === id ? p.boost.n : 0 : k.petNext ? s.pet?.boost?.n : k.surge ? p.surge?.id === id ? p.surge.n : 0
    : k.seal ? p.seal : k.again ? p.again : k.immune ? p.immune : k.bones ? p.bones : k.frenzy ? p.frenzy : 0) ?? 0;
};
/** How many blows a counted skill gives, whole. */
export const countOf = (id: AbilityId): number => { const k = skillOf(id); return k?.poison?.n ?? k?.quick?.n ?? k?.next?.n ?? k?.petNext?.n ?? k?.surge?.n ?? k?.seal?.n ?? k?.again?.n ?? k?.immune ?? k?.bones?.n ?? k?.frenzy?.n ?? 0; };
/** Windfury (Skill.again): how many more times this auto attack comes, one of its attacks spent. */
function struckAgain(s: State) {
  const p = s.player, a = SKILLS.windfury.again;
  if (!p.again) return 0;
  if (--p.again <= 0) p.again = undefined;
  return rnd(s) < a.chance ? a.more : 0;
}
/** Terror (Skill.fear) on an enemy: never a boss. */
function frighten(e: Enemy, t: number, spins?: true) { if (!alive(e) || isBoss(e.type)) return; e.state = 'stunned'; e.t = t; e.token = false; e.castT = 0; e.fear = { t, from: { ...e.pos }, ...(spins ? { spins } : {}) }; }

/** A move of yours ready at once (Talent.ready): off cooldown; what only pops up, up; what only finishes the nearly dead, on anyone. */
function readyUp(s: State, own: AbilityId, ev: GameEvent[]) {
  const p = s.player, id = TWIN[own] ?? own, k = skillOf(id);
  if (!mods(s).knows(id)) return;
  if (id === 'overpower') { if (p.overpowerT > 0) return; p.overpowerT = 1; ev.push({ type: 'overpowerReady' }); }
  else if (k?.primes) { if (p.primed === id) return; p.primed = id; cool(p, id, 0); ev.push({ type: 'proc', what: 'ready', id: 0, pos: { ...p.pos } }); return; }
  else if (id === 'execute' || id === 'killshot') { if (p.sure) return; p.sure = true; }
  else if (cooling(p, id) <= 0) return;
  else if (k ? k.rage < 0 : id === 'charge' || id === 'concussive') p.chargeCd = 0;
  else if (id === 'thunderclap') p.clapCd = 0;
  else if (id === 'trap') p.trapCd = 0;
  else if (p.cds) delete p.cds[id];
  ev.push({ type: 'proc', what: 'ready', id: 0, pos: { ...p.pos } });
}
/** Something that may ready a move (an auto attack, a crit, a tick, a blow avoided, or a move of yours landing). */
function mayReady(s: State, by: 'auto' | 'crit' | 'dot' | 'avoid' | AbilityId, ev: GameEvent[]) {
  if (!s.talents) return;
  for (const r of readies(s)) if ((Array.isArray(r.by) ? r.by.includes(by as AbilityId) : r.by === by) && rnd(s) < r.chance) for (const id of r.skills) readyUp(s, id, ev);
}
/** Whether a finisher (Execute, Kill Shot and their twins) works on it: nearly dead, or yours is sure (Player.sure). */
export const finishable = (p: Player, e: Enemy) => !!p.sure || e.hp <= e.maxHp * ABILITIES.execute.below;
/** What an auto attack landing may set off (Effects.clear, stunChance, extra). */
function autoProcs(s: State, e: Enemy, again: () => void, ev: GameEvent[]) {
  const m = mods(s), p = s.player;
  mayReady(s, 'auto', ev);
  if (m.clear && !p.free && rnd(s) < m.clear) { p.free = true; ev.push({ type: 'proc', what: 'free', id: e.id, pos: { ...p.pos } }); }
  if (m.stunChance && rnd(s) < m.stunChance) dazed(e, PROC_STUN);
  if (m.extra && rnd(s) < m.extra && targetable(e)) again();
}
/** An enemy stunned by a talent (never a boss, nor shortening a longer one). */
function dazed(e: Enemy, t: number) { if (t > 0 && alive(e) && !isBoss(e.type) && !(e.state === 'stunned' && e.t > t)) { e.state = 'stunned'; e.t = t; e.token = false; } }
/** A blow taken: off the shield first, then your health; what would kill you leaves you standing once a fight (Effects.cheat), and it makes you angry (.enrage). Gives what got through. */
function wear(s: State, dmg: number, ev: GameEvent[]): number {
  const p = s.player, m = mods(s);
  if (p.immune && dmg > 0) { if (--p.immune <= 0) p.immune = undefined; ev.push({ type: 'shieldHit', left: p.immune ?? 0 }); return 0; } // (Divine Shield)
  if (p.bones && dmg > 0) { if (--p.bones <= 0) p.bones = undefined; dmg = Math.round(dmg * (1 - SKILLS.boneward.bones.cut)); } // (Bone Shield)
  const through = absorb(s, dmg, ev);
  p.hp -= through;
  if (dmg > 0) fill(s, RAGE.hit);
  if (m.enrage && dmg > 0) p.enraged = ENRAGE;
  if (dmg > 0 && m.knows('reckoning') && rnd(s) < IDENTITY.reckoning.chance + m.reckon) p.reckon = IDENTITY.reckoning.n;
  if (p.hp <= 0 && m.cheat && !p.saved) { p.saved = true; p.hp = p.maxHp * m.cheat; ev.push({ type: 'proc', what: 'saved', id: 0, pos: { ...p.pos } }); }
  return through;
}
/** A blow dodged, parried or blocked: a move readied, and a blow in answer to one struck hand to hand. */
function answered(s: State, e: Enemy | undefined, ev: GameEvent[]) {
  const m = mods(s);
  mayReady(s, 'avoid', ev);
  if (m.counter && e && alive(e)) damageEnemy(s, e, m.unit * m.counter, norm(sub(e.pos, s.player.pos)), 1, false, 'thorns', 0, ev);
}

/** How fast a spring back (Blink, Disengage) goes, m/s, and for how long, s. */
const DASH = { speed: 26, time: 0.25 };

/** A move's cooldown still to run (all its charges back), and whether it can be used now: at least one charge ready
 *  (Skill.charges: each use puts one more cooldown on, and one comes back as each runs out). */
export const cooling = (p: Player, id: AbilityId): number => { const b = TWIN[id] ?? id, k = skillOf(b); return (k ? k.rage < 0 : b === 'charge' || b === 'concussive') ? p.chargeCd : b === 'thunderclap' ? p.clapCd : b === 'trap' ? p.trapCd : p.cds?.[b] ?? 0; };
export const chargesLeft = (p: Player, mm: ReturnType<typeof mods>, id: AbilityId): number => { const cd = mm.cooldown(id); return cd ? Math.max(0, mm.charges(id) - Math.ceil(cooling(p, id) / cd - 1e-6)) : mm.charges(id); };
/** Whether it'll be ready `t` s from now. */
const readyIn = (p: Player, mm: ReturnType<typeof mods>, id: AbilityId, t: number): boolean => { const cd = mm.cooldown(id); return !cd || Math.ceil((cooling(p, id) - t) / cd - 1e-6) < mm.charges(id); };
const ready = (s: State, mm: ReturnType<typeof mods>, id: AbilityId) => chargesLeft(s.player, mm, id) > 0;

/** An auto attack made: one of Slice and Dice's spent (Skill.quick), whether it lands or not. */
function swung(p: Player) { if (p.quick && --p.quick.n <= 0) p.quick = undefined; }
/** What your next auto attack is worth (Skill.next: Power Infusion, Windfury), one of them spent. */
function boosted(p: Player) {
  const b = p.boost;
  if (!b) return 1;
  if (--b.n <= 0) p.boost = undefined;
  return 1 + b.bonus;
}

/** Vanish: whatever's after you loses you where it stands, shots and all, and Ambush is ready to open with. */
function vanish(s: State, time: number) {
  const p = s.player;
  p.unseen = time; p.auto = false; p.target = null; p.next = null; p.press = undefined; s.shots = s.shots.filter(o => o.mine);
  if (p.cds?.ambush) p.cds.ambush = 0;
  for (const e of s.enemies) if (e.state === 'windup' || e.state === 'strike' || e.state === 'recover' || e.state === 'chase') { e.state = 'chase'; e.token = false; e.castT = 0; e.move = undefined; e.bolting = false; }
}
/** It wears off: those still near find you again, the rest give up and go home. */
function found(s: State) {
  s.player.unseen = undefined;
  for (const e of s.enemies) if (e.state === 'chase' && e.camp !== 0 && !isBoss(e.type) && len(sub(e.pos, s.player.pos)) > CAMP.aggro * STEALTH) evade(e);
}

/** One of the later skills pressed (skills.ts): paid for, and on its way (a blow winding up, a bolt in the air, a leap,
 *  something falling out of the sky); what it does is `landSkill`'s, as it lands. */
function castSkill(s: State, p: Player, id: SkillId, tgt: Enemy | undefined, aim: number, moving: boolean, mm: ReturnType<typeof mods>,
  attack: (e?: Enemy) => Enemy | undefined, fail: () => void, ev: GameEvent[]) {
  const k: Skill = SKILLS[id], cost = mm.cost(id), ranged = isRanged(s.cls), builder = k.rage < 0;
  if (!ready(s, mm, id) || p.rage < cost || (k.after && !p.victory)) { fail(); return; }
  const near = (e: Enemy, r: number) => targetable(e) && len(sub(e.pos, p.pos)) <= r + ENEMIES[e.type].radius;
  const reach = k.range ?? (ranged ? RANGED.range : mm.reach + PLAYER.radius + 0.5);
  let t: Enemy | undefined;
  if (k.aim === 'target') {
    t = tgt && near(tgt, reach) ? tgt : pickTarget(s, reach + 1, aim) ?? undefined;
    if (!t || !near(t, reach) || (k.pet && !petUp(s))) { fail(); return; }
  } else if (k.radius && !k.heal && !s.enemies.some(e => near(e, k.radius!))) { fail(); return; }
  if (k.petNext && !petUp(s)) { fail(); return; }
  if (countOf(id) > 0 && !k.next && !k.petNext && countLeft(s, id) >= countOf(id)) { fail(); return; } // (none of it used yet)
  // (Nothing to mend, or a shield still whole: not wasted.)
  if (k.aim === 'self' && !k.damage && !k.next && ((k.heal && p.hp >= p.maxHp) || (k.guard && (p.shield ?? 0) >= Math.round(p.maxHp * k.guard * mm.guard)))) { fail(); return; }
  if (t) attack(t);
  pay(s, id, cost); p.gcd = pause(s);
  if (builder) { p.chargeCd += mm.cooldown(id); addRage(s, (-k.rage + RANK.extra.gain * (mm.rankN(id) - 1)) * (1 + mm.skill(id).gain)); }
  else if (k.cooldown) (p.cds ??= {})[id] = (p.cds[id] ?? 0) + mm.cooldown(id);
  if (t && !moving) p.facing = angleOf(sub(t.pos, p.pos));
  ev.push({ type: 'ability', id });
  const at = t ? { ...t.pos } : { ...p.pos };
  if (t && CHANNELS[id]) channel(p, id, t);
  else if (k.fall) {
    (s.grounds ??= []).push({ key: s.nextId++, id, pos: at, n: 1, t: SKILL_FALL, every: 0, radius: k.radius ?? k.ground?.radius ?? 3, dmg: 0, land: true });
    ev.push({ type: 'falling', id, pos: at, radius: k.radius ?? k.ground?.radius ?? 3 });
  } else if (k.move === 'leap') {
    p.action = { kind: 'charge', t: 0, target: t!.id, dir: norm(sub(t!.pos, p.pos)), hit: false, skill: id };
    ev.push({ type: 'charge' });
  } else if (k.move === 'blink') {
    // The way she's heading, or away from her target standing still; free of any daze.
    const way = moving ? { x: Math.sin(aim), z: Math.cos(aim) } : tgt ? norm(sub(p.pos, tgt.pos)) : { x: Math.sin(p.facing), z: Math.cos(p.facing) };
    p.action = { kind: 'dash', t: 0, dur: DASH.time, dir: way }; p.dazeT = 0;
    landSkill(s, id, null, at, ev);
  } else if (k.move === 'step') {
    // Behind it, if there's room there.
    const d = norm(sub(t!.pos, p.pos)), r = ENEMIES[t!.type].radius + PLAYER.radius + 0.3, to = { x: t!.pos.x + d.x * r, z: t!.pos.z + d.z * r };
    if (standable(zone(s.worldSeed), to)) p.pos = to;
    p.facing = angleOf(sub(t!.pos, p.pos));
    p.action = { kind: 'ability', id: 'overpower', t: 0, target: t!.id, hit: false, skill: id };
  } else if (ranged && t && !k.pet) {
    fire(s, { kind: boltOf(s), mine: true, owner: 0, from: p.pos, dir: norm(sub(t.pos, p.pos)), speed: RANGED.arrow * 1.2, damage: 0, ability: id, target: t.id }, ev);
    ev.push({ type: 'shoot' });
    if (k.move === 'back') { const away = norm(sub(p.pos, t.pos)); p.action = { kind: 'dash', t: 0, dur: DASH.time, dir: away }; }
  } else if (t && k.flies) fire(s, { kind: 'spell', mine: true, owner: 0, from: p.pos, dir: norm(sub(t.pos, p.pos)), speed: RANGED.arrow, damage: 0, ability: id, target: t.id }, ev);
  else if (t && !k.range && !k.pet) p.action = { kind: 'ability', id: (k.damage ?? 0) >= 1.5 ? 'execute' : k.damage ? 'overpower' : 'rend', t: 0, target: t.id, hit: false, skill: id };
  else if (!ranged && k.radius && !t) p.action = { kind: 'clap', t: 0, hit: false, skill: id };
  else landSkill(s, id, t ?? null, at, ev);
}

/** A later skill landing, on `e` (or everything round `at`), and what it does for you. (A channel's tick: `part` of it, `early` but for the last.) */
function landSkill(s: State, id: SkillId, e: Enemy | null, at: Vec, ev: GameEvent[], part = 1, early = false) {
  const k: Skill = SKILLS[id], p = s.player, m = mods(s), rank = m.rank(id), unit = (m.archer ? m.shotUnit : m.unit) * rank, x9 = m.skill(id);
  const wild = p.frenzy && frenzyFor(s, id); // (Berserk: Mangle takes in those beside its target)
  if (wild && !early && --p.frenzy! <= 0) p.frenzy = undefined;
  const hit = wild && e ? [e, ...s.enemies.filter(o => o !== e && targetable(o) && len(sub(o.pos, p.pos)) <= m.reach + 1.5 + ENEMIES[o.type].radius).slice(0, wild.targets - 1)]
    : k.radius ? s.enemies.filter(o => targetable(o) && len(sub(o.pos, at)) <= k.radius! + ENEMIES[o.type].radius)
    .sort((a, b) => Number(b === e) - Number(a === e) || len(sub(a.pos, at)) - len(sub(b.pos, at))).slice(0, k.targets) : e ? [e] : [];
  let missed = false;
  if (k.damage || k.dot || k.stun || k.slow || k.fear || k.weaken || x9.stun || x9.slow) for (const [n, o] of hit.entries()) {
    aggroCamp(s, o.camp);
    if (hit.length === 1 && !k.pet && k.rage >= 0 && avoided(s, o, ev)) { missed = true; continue; } // (as the first eight: a blow or bolt at one enemy can be dodged, a burst can't)
    if (k.breaks && casting(o)) interrupt(s, o, id, ev);
    if (k.damage) {
      const x = (k.damage + (k.perDot ? k.perDot * dotsOn(o) : 0) + (k.perMark ? k.perMark * marksOn(o) : 0)) * (paired(p, k, o) ? 1 + k.pair!.more : 1), big = x >= 1.5;
      if (k.pet) ev.push({ type: 'petBite', target: o.id });
      damageEnemy(s, o, unit * part * x * (opensOn(p, k, o) ? 1 + k.fresh! : 1), norm(sub(o.pos, p.pos)), STRIKE.knock * (big ? 1.5 : 0.7), big, k.pet ? 'pet' : big ? 'heroic' : k.radius ? 'clap' : 'strike', n || part < 1 ? 0 : STRIKE.hitstop * (big ? 1.4 : 0.8), ev, { ...(k.rage < 0 && !k.radius ? { main: true as const } : {}), crit: (m.archer ? m.shotCrit : 0) + x9.crit, early });
    }
    if (!alive(o)) continue;
    if (k.fear) frighten(o, k.fear, k.spins);
    if (k.weaken) o.meek = { by: k.weaken.by, t: k.weaken.time };
    if (k.marks) for (let i = 0; i < k.marks; i++) crack(o, m.archer ? 'mark' : 'sunder', ev);
    if (k.stunKind && unholy(o.type)) dazed(o, k.stunKind);
    if ((k.stun || x9.stun) && !isBoss(o.type)) { o.state = 'stunned'; o.t = (k.stun ?? 0) + x9.stun; o.token = false; }
    if (k.slow || x9.slow) o.slow = Math.max(o.slow, (k.slow ?? 0) + x9.slow);
    if (k.dot) festers(o, id, Math.max(1, Math.round(unit * k.dot.damage * m.bleeds * m.out * dealtBy(mightOf(o), s.level))), k.dot.ticks + x9.ticks);
    if (k.renew) { if (o.bleed > 0) o.bleed = Math.max(o.bleed, ABILITIES.rend.ticks); for (const d of o.dots ?? []) d.n = Math.max(d.n, SKILLS_DOT(d.id).ticks + m.skill(d.id).ticks); }
  }
  const heal = (k.heal ?? 0) + (k.ground?.heal ? 0 : x9.heal);
  if (heal && hit.length + Number(!k.damage && !k.dot) > 0) mend(s, heal * part * (s.diablo ? DIABLO.mend : 1));
  if (k.guard) { p.shield = Math.max(p.shield ?? 0, Math.round(p.maxHp * k.guard * m.guard)); ev.push({ type: 'shieldUp' }); }
  if (k.quick) p.quick = { ...k.quick };
  if (k.poison) p.poison = k.poison.n;
  if (k.surge) p.surge = { id, ...k.surge, n: k.surge.n + x9.next };
  if (k.seal) p.seal = k.seal.n;
  if (k.again) p.again = k.again.n;
  if (k.immune) { p.immune = k.immune; ev.push({ type: 'shieldUp' }); }
  if (k.bones) { p.bones = k.bones.n; ev.push({ type: 'shieldUp' }); }
  if (k.frenzy) p.frenzy = k.frenzy.n;
  if (k.ready) { if (k.ready.crit) p.sureNext = true; else p.now = true; p.free = true; }
  if (k.after) p.victory = undefined;
  if (k.vanish) vanish(s, k.vanish);
  if (k.next) p.boost = { id, ...k.next, n: k.next.n + x9.next };
  if (k.petNext && s.pet) s.pet.boost = { ...k.petNext, n: k.petNext.n + x9.next };
  if (k.ground) layGround(s, id, at, k.ground, rank);
  ev.push({ type: 'skill', id, pos: at, ...(k.radius || k.ground ? { radius: k.radius ?? k.ground!.radius } : {}), ...(k.targets ? { to: hit.map(o => ({ ...o.pos })) } : {}) });
  if (!missed && !early) empower(s, id, e, at, ev);
}

/** A skill landing with its class's set worn (sets.ts): what the set adds to it, on `e` or round `at`. */
function empower(s: State, id: AbilityId, e: Enemy | null, at: Vec, ev: GameEvent[]) {
  if (!skillOf(id)) { // (a later skill's own stun, slow and healing: landSkill)
    const x = mods(s).skill(TWIN[id] ?? id);
    if (e && x.stun && id !== ownMove(s.cls, 'charge')) dazed(e, x.stun);
    if (e && x.slow) e.slow = Math.max(e.slow, x.slow);
    if (x.heal) mend(s, x.heal);
  }
  mayReady(s, id, ev);
  for (const b of setBonusesOf(s.cls, s.kit, id)) add(s, id, b, e, at, ev);
  for (const b of talentBonuses(s, id)) add(s, id, b, e, at, ev); // (a talent's: Talent.bonus)
}
function add(s: State, id: AbilityId, b: Omit<SetBonus, 'at' | 'line'>, e: Enemy | null, at: Vec, ev: GameEvent[]) {
  if (b.heal) { mend(s, b.heal); ev.push({ type: 'setBonus', id, pos: { ...s.player.pos }, radius: 1.3, colour: b.colour }); }
  if (b.ground) layGround(s, id, at, b.ground, mods(s).rank(id));
  if (b.burst?.again) (s.grounds ??= []).push({ key: s.nextId++, id, pos: { ...at }, n: 1, t: b.burst.again, every: 0, radius: b.burst.radius, dmg: 0, set: true });
  else if (b.burst) setBurst(s, b, e, at, ev);
}
/** A set's burst round `at`: all of them hurt or dragged in, or the skill's damage over time on `e` spread to them. */
function setBurst(s: State, b: Omit<SetBonus, 'at' | 'line'>, e: Enemy | null, at: Vec, ev: GameEvent[]) {
  const d = b.burst!, m = mods(s), unit = (m.archer ? m.shotUnit : m.unit) * m.rank(b.skill);
  for (const o of s.enemies.filter(o => targetable(o) && len(sub(o.pos, at)) <= d.radius + ENEMIES[o.type].radius)) {
    const away = sub(o.pos, at), far = len(away);
    if (d.spread && e && o !== e) {
      const dot = e.dots?.find(x => x.id === b.skill);
      if (dot) o.dots = [...(o.dots ?? []).filter(x => x.id !== dot.id), { ...dot }];
      else if (o.bleed <= 0 || o.bleedDmg <= e.bleedDmg) { o.bleed = e.bleed; o.bleedT = 0; o.bleedDmg = e.bleedDmg; o.poison = e.poison; }
      aggroCamp(s, o.camp);
    }
    if (d.damage) damageEnemy(s, o, unit * d.damage, norm(far > 0.01 ? away : sub(o.pos, s.player.pos)), 0, false, 'clap', 0, ev);
    if (d.pull && alive(o) && !isBoss(o.type) && far > 1.5) { const v = norm(away), k = (far - 1.5) * SET_PULL; o.knock = { x: -v.x * k, z: -v.z * k }; }
  }
  ev.push({ type: 'setBonus', id: b.skill, pos: { ...at }, radius: d.radius, colour: b.colour, ...(d.pull ? { pull: true as const } : {}) });
}
const SKILLS_DOT = (id: SkillId) => (SKILLS[id] as Skill).dot!;
/** Sunder Armor, Hunter's Mark and their twins, once more on an enemy: a stack deeper, its time begun again. */
function crack(e: Enemy, id: 'sunder' | 'mark', ev: GameEvent[]) {
  const d = ABILITIES[id], on = (id === 'mark' ? e.markT ?? 0 : e.sunderT) > 0;
  e.stacks = on ? Math.min(d.stacks, (e.stacks ?? 1) + 1) : 1;
  if (id === 'mark') e.markT = d.time; else e.sunderT = d.time;
  ev.push({ type: 'sunder', id: e.id, pos: { ...e.pos }, n: e.stacks });
}
/** How hard a core move hits an enemy, by what's on it (SYNERGY). */
function setUp(s: State, e: Enemy, move: AbilityId): number {
  const y = SYNERGY[s.cls ?? 'knight'];
  return y?.move === move && (y.on === 'slow' ? e.slow > 0 : y.on === 'stun' ? e.state === 'stunned' : e.bleed > 0) ? 1 + y.more : 1;
}
/** The frenzy you're in, if it's for this move. */
const frenzyFor = (s: State, id: AbilityId) => { const z = s.cls === 'druid' ? SKILLS.berserk.frenzy : undefined; return z?.skill === id ? z : undefined; };
/** How deep your mark is on an enemy (Sunder Armor's and Hunter's Mark's twins). */
const marksOn = (e: Enemy) => e.sunderT > 0 || (e.markT ?? 0) > 0 ? e.stacks ?? 1 : 0;
/** Whether what a skill works with is in place (Skill.pair). */
const paired = (p: Player, k: Skill, e: Enemy) => !!k.pair && (k.pair.on === 'slow' ? e.slow > 0 : k.pair.on === 'poison' ? (p.poison ?? 0) > 0 : !!e.dots?.some(d => d.id === k.pair!.on));
/** How many bleeds, poisons and burns of yours are on an enemy. */
const dotsOn = (e: Enemy) => Number(e.bleed > 0) + (e.dots?.length ?? 0);
/** A later skill's damage over time on an enemy, beside any other's; a fresh one replaces the last of its own. */
function festers(e: Enemy, id: SkillId, dmg: number, n = SKILLS_DOT(id).ticks) {
  e.dots = [...(e.dots ?? []).filter(d => d.id !== id), { id, n, t: SKILLS_DOT(id).every, dmg }];
}
/** Health back, a share of your most. */
function mend(s: State, share: number) { heals(s, s.player.maxHp * share * mods(s).healing); }

/** Burning ground laid (or a storm set going round you): the same skill's last goes. */
function layGround(s: State, id: AbilityId, at: Vec, g: GroundDef, rank: number) {
  const m = mods(s), unit = (m.archer ? m.shotUnit : m.unit) * rank;
  s.grounds = [...(s.grounds ?? []).filter(o => o.id !== id || o.land || o.set), { key: s.nextId++, id, pos: { ...at }, n: g.ticks + (g === skillOf(id)?.ground || g === IDENTITY.ground ? m.skill(id).ticks : 0), t: 0, every: g.every, radius: g.radius, dmg: unit * (g.damage ?? 0), ...(g.heal ? { heal: g.heal + (g === skillOf(id)?.ground ? m.skill(id).heal : 0) } : {}), ...(g.slow ? { slow: g.slow } : {}), ...(g.follow ? { follow: true as const } : {}) }];
}
/** Every patch of ground's next tick, and what's falling coming down. */
function updateGrounds(s: State, ev: GameEvent[]) {
  if (!s.grounds?.length) return;
  const p = s.player;
  for (const g of [...s.grounds]) {
    if (g.follow) g.pos = { ...p.pos };
    if ((g.t -= TICK) > 0) continue;
    g.n--; g.t = g.every;
    if (g.set) { const b = setBonusesOf(s.cls, s.kit, g.id).filter(b => b.burst?.again).sort((a, b) => Number(b.burst!.radius === g.radius) - Number(a.burst!.radius === g.radius))[0]; if (b) setBurst(s, b, null, g.pos, ev); continue; }
    const { crit: crit9, stun: stun9 } = g.set || g.land ? { crit: 0, stun: 0 } : mods(s).skill(g.id);
    if (g.land) { landSkill(s, g.id as SkillId, null, g.pos, ev); continue; }
    for (const e of s.enemies) if ((g.dmg || g.slow) && targetable(e) && len(sub(e.pos, g.pos)) <= g.radius + ENEMIES[e.type].radius) {
      if (g.slow) e.slow = Math.max(e.slow, g.slow);
      if (!g.dmg) { aggroCamp(s, e.camp); continue; }
      damageEnemy(s, e, g.dmg, norm(sub(e.pos, g.pos)), g.follow ? 1 : 0, false, g.follow ? 'strike' : 'bleed', 0, ev, { ground: true, crit: crit9 });
      dazed(e, stun9);
    }
    if (g.heal && len(sub(p.pos, g.pos)) <= g.radius) mend(s, g.heal * (s.diablo ? DIABLO.mend : 1));
    ev.push({ type: 'ground', id: g.id, pos: { ...g.pos }, radius: g.radius });
  }
  s.grounds = s.grounds.filter(g => g.n > 0);
}

/** What the player's shots are: the Archer's arrows, or the Mage's bolts (the same rules; drawn as her spells). */
const boltOf = (s: State): Shot['kind'] => (isCaster(s.cls) ? 'spell' : 'arrow');

/** Frost Trap: sprung by the first enemy fighting her (or not) to come within reach of it, slowing the attacks of all
 *  round it (as Thunder Clap does). */
function updateTrap(s: State, ev: GameEvent[]) {
  const t = s.trap, d = ABILITIES.trap;
  if (!t || !s.enemies.some(e => targetable(e) && len(sub(e.pos, t)) <= d.trigger + ENEMIES[e.type].radius)) return;
  spring(s, t, d.radius, ev);
  s.trap = null;
}

/** Frost Trap springing (or the Mage's Frost Nova): everything within `radius` of `t` slowed (Entrapment or Frostbite:
 *  stunned a moment too), and Frost Ward's (Ice Barrier's) heal. */
function spring(s: State, t: Vec, radius: number, ev: GameEvent[]) {
  const d = ABILITIES.trap, m = mods(s);
  for (const e of s.enemies) if (targetable(e) && len(sub(e.pos, t)) <= radius + ENEMIES[e.type].radius) {
    e.slow = d.slow; aggroCamp(s, e.camp);
    damageEnemy(s, e, m.shotDamage * ARPG.control * (1 + m.skill('trap').damage), norm(sub(e.pos, t)), 1, false, 'strike', 0, ev); // (ARPG.control: a little damage, for packs)
    if (!alive(e)) continue;
    if (m.trapStun && !isBoss(e.type)) { e.state = 'stunned'; e.t = m.trapStun; e.token = false; }
  }
  if (m.trapHeal) mend(s, m.trapHeal);
  empower(s, ownMove(s.cls, 'trap'), null, t, ev);
  ev.push({ type: 'trap', pos: { ...t }, radius });
}

/** An Archer's ability arrow landing (it can be dodged, as the Knight's blows can). */
function abilityArrow(s: State, sh: Shot, e: Enemy, ev: GameEvent[]) {
  const m = mods(s), dir = norm(sh.vel), id = sh.ability!;
  aggroCamp(s, e.camp);
  if (skillOf(id)) { landSkill(s, id as SkillId, e, { ...e.pos }, ev); return; }
  if (avoided(s, e, ev)) return;
  if (id === 'sting') {
    const d: { damage: number; hit?: number } = ownBleed(s.cls) ?? ABILITIES.sting;
    if (d.hit) damageEnemy(s, e, m.shotUnit * d.hit * m.rank('sting'), dir, RANGED.knock, false, 'strike', RANGED.hitstop, ev, { crit: m.shotCrit + m.skill('sting').crit }); // (Fireball: a blow, then its burn)
    if (!alive(e)) return;
    layDot(s, e, 'sting', true, Math.max(1, Math.round(m.shotUnit * d.damage * m.rank('sting') * m.out * dealtBy(mightOf(e), s.level))));
    empower(s, ownMove(s.cls, 'sting'), e, e.pos, ev);
    return;
  }
  if (id === 'concussive') { e.slow = Math.max(e.slow, m.concDaze); ev.push({ type: 'daze', id: e.id, pos: { ...e.pos } }); }
  if (id === 'arcane' && m.knows('mark')) crack(e, 'mark', ev); // (Hunter's Mark: Arcane Shot marks)
  if (id !== 'multishot' && !sh.early) empower(s, ownMove(s.cls, id as AbilityId), e, e.pos, ev);
  if (id === 'arcane' || id === 'multishot') {
    // Her Auto Shot, made Arcane Shot or Multi-Shot: its damage carried on the arrow.
    damageEnemy(s, e, sh.damage * setUp(s, e, id), dir, RANGED.knock * (id === 'arcane' ? 2 : 1), id === 'arcane', id === 'arcane' ? 'heroic' : 'strike', id === 'arcane' ? STRIKE.hitstop * 1.4 : sh.early ? 0 : RANGED.hitstop, ev, { crit: m.shotCrit + m.skill(id).crit, early: sh.early });
    return;
  }
  const dmg = (id === 'concussive' ? m.concDamage : ABILITIES.killshot.damage) * m.rank(id as AbilityId) * (sh.part ?? 1);
  const big = id === 'killshot' && !sh.part; // (a channel's pull never throws it about)
  damageEnemy(s, e, m.shotUnit * dmg * setUp(s, e, id as AbilityId), dir, sh.part ? 0 : RANGED.knock * (big ? 2 : 1), big, big ? 'heroic' : 'strike', big ? STRIKE.hitstop * 1.4 : sh.part ? 0 : RANGED.hitstop, ev, { ...(id === 'concussive' ? { main: true as const } : {}), crit: m.shotCrit + m.skill(id as AbilityId).crit, early: sh.early });
}

/** A projectile landing (with its ability, if an ability's, so the view can give each its own sound). */
const shotHit = (sh: Shot): GameEvent => sh.ability ? { type: 'shotHit', kind: sh.kind, pos: { ...sh.pos }, ability: sh.ability } : { type: 'shotHit', kind: sh.kind, pos: { ...sh.pos } };

/** Launch a projectile. */
function fire(s: State, o: { kind: Shot['kind']; mine: boolean; owner: number; from: Vec; dir: Vec; speed: number; damage: number; pierce?: number; ability?: Shot['ability']; target?: number }, ev: GameEvent[]) {
  const id = s.nextId++;
  const sh: Shot = { id, kind: o.kind, mine: o.mine, owner: o.owner, pos: { x: o.from.x + o.dir.x * 0.6, z: o.from.z + o.dir.z * 0.6 },
    vel: { x: o.dir.x * o.speed, z: o.dir.z * o.speed }, damage: o.damage, life: SHOT.life, pierce: o.pierce ?? 0, hit: [] };
  if (o.ability) sh.ability = o.ability;
  if (o.target !== undefined) sh.target = o.target;
  const on = o.mine && o.ability && DIRECT.ids.includes(ownMove(s.cls, o.ability)) ? s.enemies.find(e => e.id === o.target) : undefined;
  if (on) { sh.pos = { ...on.pos }; sh.fall = DIRECT.after; sh.direct = true; } // (on it already, waiting only for the hand)
  s.shots.push(sh);
  ev.push(o.ability ? { type: 'shot', id, kind: o.kind, mine: o.mine, ability: o.ability } : { type: 'shot', id, kind: o.kind, mine: o.mine });
}

/** Move every projectile, each after whom it's for: whether it lands is the hit table's to say, never where they've stepped
 *  to (Steve 2026-12-27: as WoW). */
function updateShots(s: State, ev: GameEvent[]) {
  const p = s.player, m = mods(s), keep: Shot[] = [];
  for (const sh of s.shots) {
    if (sh.fall !== undefined) {
      // Rain of Fire: over its target till it lands (on bare ground, if that's gone by then).
      const e = s.enemies.find(o => o.id === sh.target && targetable(o));
      if (e) sh.pos = { ...e.pos };
      sh.fall -= TICK;
      if (sh.fall > 0) { keep.push(sh); continue; }
      ev.push(shotHit(sh));
      if (e) abilityArrow(s, sh, e, ev);
      continue;
    }
    const mark = sh.mine ? s.enemies.find(o => o.id === sh.target && targetable(o))?.pos : s.phase === 'fight' && !s.diablo ? p.pos : undefined; // (Diablo mode: an enemy's flies straight, where it was aimed)
    if (mark) {
      const to = sub(mark, sh.pos), v = sh.mine ? len(sh.vel) : Math.max(len(sh.vel), Math.min(len(p.vel), PLAYER.speed * Math.max(1, m.move)) + SHOT.gain);
      if (len(to) > 0.01) { const d = norm(to); sh.vel = { x: d.x * v, z: d.z * v }; }
    }
    sh.pos = { x: sh.pos.x + sh.vel.x * TICK, z: sh.pos.z + sh.vel.z * TICK };
    if (sh.mine || !mark) sh.life -= TICK; // (one after you never falls short)
    let gone = sh.life <= 0;
    if (sh.mine) {
      for (const e of s.enemies) {
        if (gone || !targetable(e) || sh.hit.includes(e.id)) continue;
        if (len(sub(e.pos, sh.pos)) > ENEMIES[e.type].radius + SHOT.radius) continue;
        if (sh.kind === 'hammer') {
          // Hammer of Justice: for its own target (it passes others by); lands as Charge does.
          if (sh.target !== undefined && sh.target !== e.id && s.enemies.some(o => o.id === sh.target && targetable(o))) continue;
          gone = true; aggroCamp(s, e.camp);
          if (sh.ability === 'execute') { ev.push({ ...shotHit(sh), pos: { ...e.pos } } as GameEvent); abilityHit(s, p, e, 'execute', ev); continue; } // (Hammer of Wrath)
          ev.push({ type: 'shotHit', kind: sh.kind, pos: { ...sh.pos } });
          chargeImpact(s, p, e, ev, { ...e.pos });
          continue;
        }
        if (sh.kind === 'arrow' || sh.kind === 'spell') {
          // The Archer's arrow: Auto Shot's like a swing (it can be dodged; it fills her bar), for its target, passing others by;
          // an ability's does what the ability does.
          if (sh.target !== undefined && sh.target !== e.id && s.enemies.some(o => o.id === sh.target && targetable(o))) continue;
          gone = true; sh.hit.push(e.id);
          ev.push(shotHit(sh));
          if (sh.ability) { abilityArrow(s, sh, e, ev); continue; }
          if (avoided(s, e, ev)) continue;
          fill(s, RAGE.swing * m.shotTime * m.speed);
          damageEnemy(s, e, sh.damage, norm(sh.vel), RANGED.knock, false, 'strike', RANGED.hitstop, ev, { crit: m.shotCrit, auto: true });
          autoProcs(s, e, () => damageEnemy(s, e, sh.damage, norm(sh.vel), RANGED.knock, false, 'strike', 0, ev, { crit: m.shotCrit }), ev);
          continue;
        }
        if (sh.owner === PET_SHOT) { // (the Imp's firebolt: its own target, a pet's blow, no taunt but a beast's)
          if (sh.target !== undefined && sh.target !== e.id && s.enemies.some(o => o.id === sh.target && targetable(o))) continue;
          gone = true; ev.push({ type: 'shotHit', kind: sh.kind, pos: { ...sh.pos } });
          damageEnemy(s, e, sh.damage, norm(sh.vel), 1, false, 'pet', 0, ev);
          if (s.pet && s.cls === 'archer') { growl(e); bitten(s, s.pet, e, sh.damage, ev); } // (a beast's draws it, as its bite would)
          continue;
        }
        damageEnemy(s, e, sh.damage, norm(sh.vel), 4, true, 'strike', 0.08, ev);
        sh.hit.push(e.id);
        ev.push(shotHit(sh));
        if (sh.pierce-- <= 0) gone = true;
      }
    } else if (!gone && len(sub(p.pos, sh.pos)) < PLAYER.radius + SHOT.radius && s.phase === 'fight') {
      gone = true;
      if (p.invuln > 0) { ev.push(shotHit(sh)); continue; } // (one with another that's just hurt you, as a crowd's blows: hurtInvuln)
      const shooter = s.enemies.find(e => e.id === sh.owner), def = defence(s, shooter?.level ?? s.level); // (armour against the shooter's level)
      const how = defend(s, false, (shooter?.level ?? s.level) - s.level);
      if (how) answered(s, undefined, ev);
      if (how === 'dodge') ev.push({ type: 'dodge', id: sh.owner });
      else if (how === 'block') {
        const dmg = borne(s, sh.damage * def * (1 - m.blockReduce) * m.taken);
        wear(s, dmg, ev); p.calm = 0; p.facing = angleOf({ x: -sh.vel.x, z: -sh.vel.z });
        ev.push({ type: 'blocked', id: sh.owner, damage: dmg });
      } else {
        const dmg = borne(s, sh.damage * def * m.taken);
        wear(s, dmg, ev); p.invuln = PLAYER.hurtInvuln; p.calm = 0;
        ev.push({ type: 'hurt', damage: dmg }, shotHit(sh));
      }
    }
    if (!gone) keep.push(sh);
  }
  s.shots = keep;
}

/** Where the arrow points: the Chieftain while he's up, otherwise the nearest camp you haven't cleared. */
/** Where the guide arrow points: the Chieftain while he's up, else the nearest of the quest's mobs (one already up, or a
 *  camp of them that isn't cleared), found along the paths and through the areas' mouths (`route`). Gives the target
 *  and a point 12 m down the way there (what the arrow points at), or null if there's nothing to find. */
/** Where the quest can be done: the boss if he's up, his lair for a boss quest, else the camps (not cleared) with its
 *  mobs. (Also what the maps mark.) */
export function objectives(s: State, mobs = true): Vec[] {
  if (s.phase !== 'fight' && s.corpse) return [{ ...s.corpse }]; // (a ghost: the way back to your body)
  const z = zone(s.worldSeed);
  const boss = s.boss === null ? undefined : s.enemies.find(e => e.id === s.boss && alive(e));
  if (boss) return [boss.pos];
  if (s.rift?.on) return s.rift.home ? [{ ...s.rift.home }] : [];
  const out: Vec[] = [];
  const here = hereKind(s);
  // (Off to your class trainer: in the city, their building's door.)
  if (here === 'town' && s.givers.some(g => g.quest === 'trainer' && g.status === 'done')) { const t = trainerOf(s); if (t) out.push(doorOf(t)); }
  // (In the city, all there is to do is fly out: the flight master.)
  if (!out.length && (s.bounty ? here === 'town' : !atQuests(s))) return [onward(z)];
  if (boardCalls(s)) { const b = boardAt(s); if (b) out.push(b); }
  for (const g of s.givers) if (g.status === 'taken' && g.where === here) out.push(...takenGoals(s, z, g, mobs));
  // A quest done: back to its giver. Nothing taken (or nothing left to find): the givers with quests on offer.
  s.givers.forEach((g, k) => { if (g.status === 'done' && g.quest !== 'trainer' && giverHere(s, k)) out.push(giverAt(s, k)); });
  if (!out.length && questsOn(s) < QUEST.log) s.givers.forEach((g, k) => { if (g.status === 'offer' && giverHere(s, k)) out.push(giverAt(s, k)); });
  if (!out.length) return [onward(z)]; // (nothing more here: fly on)
  return out;
}

/** A dungeon's bosses besides its last still standing: where each is, or the room he waits in. */
export function bossesUp(s: State): { type: EnemyType; camp: number; x: number; z: number }[] {
  if (!s.rift?.on) return [];
  const last = guardianIn(s.rift.zone), state = new Map(s.camps.map(c => [c.id, c]));
  return zone(s.worldSeed).camps.filter(c => c.boss && c.enemies[0] !== last && state.get(c.id)?.status !== 'cleared' && state.get(c.id)?.down?.[0] === undefined).map(c => {
    const at = s.enemies.find(e => e.camp === c.id && e.slot === 0 && alive(e))?.pos ?? c;
    return { type: c.enemies[0], camp: c.id, x: at.x, z: at.z };
  });
}

/** Where a dungeon's or raid's arrow leads (Steve 2026-12-24: to the next boss, or where he'll spawn if he's not there):
 *  the nearest of a raid's other bosses (where he is, once he's awake), but one you've gone on past (they needn't be fought);
 *  none of them left, the last; and he's down, home. */
function riftGoals(s: State): Vec[] {
  const r = s.rift!, z = zone(s.worldSeed), boss = s.boss === null ? undefined : s.enemies.find(e => e.id === s.boss && alive(e));
  if (r.home) return [{ ...r.home }];
  const f = s.fight, pads = padsHere(s);
  if (pads && f && !!f.frozen !== !!f.over) return [{ ...pads[f.over ? 1 : 0] }]; // (off to their ship, or home from it, by rocket pack)
  const left = bossesUp(s).filter(b => !r.left?.includes(b.camp));
  if (left.length) return left.map(({ x, z }) => ({ x, z }));
  return [boss ? { ...boss.pos } : bossRoom(z)];
}

/** Where a taken quest's objectives are in the zone you're in (it's this zone's): its boss or villain, its things to
 *  find or use, or its mobs (with `mobs`, each one out; and the camps they keep to). */
function takenGoals(s: State, z: Zone, g: Giver, mobs: boolean): Vec[] {
  const q = questDef(s, g.quest);
  if (q.kind === 'boss') { const room = z.camps.find(c => c.boss && c.enemies[0] === q.from[0]); return [room ? { x: room.x, z: room.z } : z.lairs[z.kind]!]; }
  if (q.kind === 'wanted') { const o = s.enemies.find(e => e.named === q.named && alive(e)), at = o?.pos ?? z.camps.find(c => c.who === q.named); return at && g.have < 1 ? [{ x: at.x, z: at.z }] : []; }
  if (q.kind === 'gather' || q.kind === 'use' || q.kind === 'explore') return s.nodes?.seed === s.worldSeed ? s.nodes.list.filter(n => n.quest === q.id && !n.done).map(n => ({ ...n.pos })) : [];
  return [
    ...(mobs ? s.enemies.filter(e => alive(e) && e.state !== 'home' && askedBy(s, q, e)).map(e => e.pos) : []),
    // (A patrol where it's got to, for the arrow; on the map, the spot it walks about.)
    ...s.camps.filter(c => c.status !== 'cleared' && !(s.diablo && !c.swarm && !c.rare && standDown(z).has(c.id))).map(c => ({ c, d: z.camps.find(x => x.id === c.id)! })).filter(({ d }) => !d.who && (q.assault ? d.held === q.held : d.enemies.some(e => q.from.includes(e)))).map(({ c, d }) => { const at = mobs ? campAt(s, z, c, d) : d; return { x: at.x, z: at.z }; }),
  ];
}

/** Where a quest you're on is done in the zone you're in, by its giver's index, for the zone's map: its camps, things or boss (none: it's done, or elsewhere). */
export function questSpots(s: State, k: number): Vec[] {
  const g = s.givers[k];
  return g?.status === 'taken' && g.where === hereKind(s) && !isErrand(g.quest) ? takenGoals(s, zone(s.worldSeed), g, false) : [];
}

/** Where the golden arrow head may lead (Steve 2026-12-27: "just point you to the closest quest objective when in a zone"):
 *  every objective of every quest you're on where you are, its boss if he's up; none left, whoever takes a done one in; none
 *  of this zone's, the way to another's (the flight master). In the city, your errands there, else out. */
function questGoals(s: State): Vec[] {
  const z = zone(s.worldSeed), here = hereKind(s), held = s.givers.map((g, k) => ({ g, k })).filter(x => x.g.status === 'taken' || x.g.status === 'done');
  if (here === 'town') {
    const t = trainerOf(s), market = townOf(s).pieces.find(q => q.kind.startsWith('t_market_'));
    const doors = held.filter(x => isErrand(x.g.quest)).flatMap(({ g }) => { const at = g.quest === 'market' ? market : t; return at ? [doorOf(at)] : []; });
    return doors.length ? doors : s.bounty || held.length ? [onward(z)] : [];
  }
  const mine = held.filter(x => x.g.where === here), taken = mine.filter(x => x.g.status === 'taken');
  if (taken.length) {
    const boss = s.boss === null ? undefined : s.enemies.find(e => e.id === s.boss && alive(e));
    const out = taken.flatMap(({ g }) => boss && questDef(s, g.quest).kind === 'boss' ? [{ ...boss.pos }] : takenGoals(s, z, g, true));
    return out.length ? out : [giverAt(s, taken[0].k)];
  }
  if (mine.length) { const b = boardAt(s); return !s.bounty ? mine.map(x => giverAt(s, x.k)) : b ? [b] : []; } // (handed in at the zone's board)
  return held.length ? [onward(z)] : [];
}

/** The way to the nearest of `targets`, along the paths: a point a little way along it (to point at) and the target. */
function wayTo(s: State, targets: Vec[]): { at: Vec; target: Vec } | null {
  const z = zone(s.worldSeed), p = s.player.pos;
  if (!targets.length) return null;
  if (z.kind === 'town') { const w = townWay(z, s.worldSeed, p, targets, 12); if (w) return w; } // (round the city's houses)
  const r = wayRound(z, s.worldSeed, p, targets);
  if (!r) return { at: { ...targets[0] }, target: { ...targets[0] } };
  return { at: detour(z, p, along(p, r.way, 12)), target: { ...r.target } };
}
export const objective = (s: State) => wayTo(s, objectives(s));
/** The way to your class trainer's door, in the city. */
export const wayToTrainer = (s: State) => { const t = hereKind(s) === 'town' ? trainerOf(s) : null; return t && wayTo(s, [doorOf(t)]); };
/** The way to the quest board where you are. */
export const wayToBoard = (s: State) => { const b = boardAt(s); return b && wayTo(s, [{ x: b.x, z: b.z + 1.2 }]); };
/** The way the golden arrow head points: to the nearest quest objective, or a dungeon's next boss (none while fallen: the
 *  way back to your body is the guide's). */
export function questWay(s: State): { at: Vec; target: Vec } | null {
  if (s.phase !== 'fight') return null;
  if (s.rift?.on) return wayTo(s, riftGoals(s));
  return boardCalls(s) ? wayToBoard(s) : wayTo(s, questGoals(s));
}

/** The nearest enemy that can be hit. */
export function nearest(s: State): Enemy | null {
  let best: Enemy | null = null, bd = Infinity;
  for (const e of s.enemies) {
    if (!targetable(e)) continue;
    const d = len(sub(e.pos, s.player.pos));
    if (d < bd) { bd = d; best = e; }
  }
  return best;
}

const damp = (p: Player, k: number) => { p.vel = { x: p.vel.x * k, z: p.vel.z * k }; };
const norm = (v: Vec): Vec => { const l = len(v) || 1; return { x: v.x / l, z: v.z / l }; };

/** A melee swing: everything in its reach and arc, nearest first, up to `most` of them (Strike: one, more with Cleave). */
/** Fight in another style: its weapons' stats come in (and its block, combo, Overpower and Charge); health keeps its
 *  share of the most. */
export function setStyle(s: State, style: State['style']) {
  const p = s.player, before = p.maxHp;
  s.style = style;
  s.gear = gearFxOf(s.kit, style);
  s.fx = allFx(s);
  p.maxHp = mods(s).maxHp;
  p.hp = Math.max(1, Math.min(p.maxHp, Math.round(p.hp * p.maxHp / before)));
}

/** A hit's extras: + chance to crit, a stagger (seconds) whatever its poise (not a boss), and whether the enemy can
 *  dodge or parry it (your swings and Rend and Execute: yes; Overpower, Charge, Thunder Clap: no). */
interface HitExtra { ground?: boolean; /* (burning ground: worked out as it lands, not when laid) */ crit?: number; stagger?: number; glance?: boolean; auto?: true; main?: true; /* (the Primary's, on one: Diablo mode's splash) */ /* (an auto attack: a Flurry's blows are counted by them) */ wound?: true; /* (what a crit left: it sets nothing off itself) */ early?: boolean; /* (a channel's tick before its last: what a crit gives comes once a cast) */ }

/** Your blows against an enemy, as Classic WoW's hit table (LEVEL_GAP): a swing's, an arrow's or a caster's spell's
 *  chance to miss (a spell's to be resisted), and the enemy's to dodge and, armed, parry (Expertise takes off each); the higher it is above you, the likelier. */
export const mobAvoid = (e: Enemy, s: Pick<State, 'level' | 'cls' | 'fx'>) => {
  const t = hitTable(e.level - s.level, isCaster(s.cls) ? 'spell' : isRanged(s.cls) ? 'ranged' : 'melee', ARMED.includes(e.type)), x = s.fx.expertise ?? 0;
  return { miss: Math.max(0, t.miss - x), dodge: Math.max(0, t.dodge - x), parry: Math.max(0, t.parry - x) };
};
/** Your blow against an enemy's hit table: missed (resisted, a spell), dodged, parried (armed enemies) or landed. A
 *  dodge or parry readies Overpower (once you know it). */
function avoided(s: State, e: Enemy, ev: GameEvent[]): boolean {
  const t = mobAvoid(e, s);
  let r: number; [r, s.seed] = rand(s.seed);
  const how = r < t.miss ? (isCaster(s.cls) ? 'resist' : 'miss') : r < t.miss + t.dodge ? 'dodge' : r < t.miss + t.dodge + t.parry ? 'parry' : null;
  if (!how) return false;
  ev.push({ type: 'miss', id: e.id, pos: { ...e.pos }, how });
  aggroCamp(s, e.camp);
  if (how === 'miss' || how === 'resist') return true;
  if (mods(s).knows('overpower') && s.player.overpowerT <= 0) { s.player.overpowerT = 1; ev.push({ type: 'overpowerReady' }); }
  return true;
}

/** How near its target Seal of Command reaches, m. */
const SEALED = 3.5;
/** An auto-attack swing landing (or Heroic Strike's or Cleave's in its place). */
function autoHit(s: State, p: Player, e: Enemy, hand: 'main' | 'off', w: 'auto' | 'heroic' | 'cleave', ev: GameEvent[]) {
  const m = mods(s); let base = (w === 'auto' ? m.autos : 1) * (hand === 'main' ? m.swingDamage : m.offDamage) * (w === 'auto' ? boosted(p) * (s.cls === 'paladin' && s.level >= IDENTITY.close.level ? 1 + IDENTITY.close.zeal : 1) : 1) * (s.cls === 'dreadknight' ? 1 + IDENTITY.sickly * dotsOn(e) : 1), venom = w === 'auto' && !!p.poison; const dir = norm(sub(e.pos, p.pos));
  // (Heroic Strike and Cleave were paid as they were used; their blows fill nothing.)
  const kind = w;
  if (w !== 'auto') empower(s, ownMove(s.cls, w), e, e.pos, ev);
  if (kind === 'cleave') {
    // Cleave: the target and the nearest others in reach, each the swing and a bit.
    const near = s.enemies.filter(o => targetable(o) && o !== e && len(sub(o.pos, p.pos)) <= ABILITIES.cleave.radius + ENEMIES[o.type].radius)
      .sort((a, b) => len(sub(a.pos, p.pos)) - len(sub(b.pos, p.pos))).slice(0, m.cleaveTargets - 1);
    for (const [k, o] of [e, ...near].entries()) if (!avoided(s, o, ev)) damageEnemy(s, o, base + m.unit * ABILITIES.cleave.bonus * m.rank('cleave'), norm(sub(o.pos, p.pos)), SWING.knock * 1.5, true, 'cleave', k ? 0 : SWING.hitstop * 1.6, ev, { crit: m.skill('cleave').crit });
    return;
  }
  if (avoided(s, e, ev)) return;
  if (w === 'auto') fill(s, RAGE.swing * (hand === 'main' ? m.swingTime : m.offTime * RAGE.off) * m.speed); // (haste brings more)
  if (venom) { base *= 1 + SKILLS.instantpoison.poison.bonus; if (--p.poison! <= 0) p.poison = undefined; ev.push({ type: 'venom', id: e.id }); }
  const heroic = kind === 'heroic';
  // A glancing blow (an auto-attack swing only): more often, and weaker, the higher the enemy is above you; never a crit.
  const gl = glancing(e.level - s.level), glance = !heroic && gl.chance > 0 && rnd(s) < gl.chance, share = glance ? gl.lo + rnd(s) * (gl.hi - gl.lo) : 1;
  if (heroic && m.knows('sunder')) crack(e, 'sunder', ev); // (Sunder Armor: Heroic Strike sunders)
  damageEnemy(s, e, heroic ? (base * share + m.unit * ABILITIES.heroic.bonus * m.rank('heroic')) * setUp(s, e, 'heroic') : base * share, dir, heroic ? SWING.knock * 2 : SWING.knock, heroic, heroic ? 'heroic' : 'strike', heroic ? SWING.hitstop * 1.8 : SWING.hitstop, ev, { ...(w === 'auto' ? { auto: true as const } : {}), crit: m.swingCrit + (heroic ? m.skill('heroic').crit : 0), stagger: m.swingStagger && rnd(s) < m.swingStagger ? 0.8 : 0, glance });
  if (w === 'auto' && p.seal) { // (Seal of Command: Holy damage on top, and to those beside it)
    const k = SKILLS.sealcommand.seal, sealed = m.unit * k.damage * m.rank('sealcommand'), by = s.enemies.filter(o => o !== e && targetable(o) && len(sub(o.pos, e.pos)) <= SEALED + ENEMIES[o.type].radius).sort((x, y) => len(sub(x.pos, e.pos)) - len(sub(y.pos, e.pos))).slice(0, k.more);
    if (--p.seal <= 0) p.seal = undefined;
    for (const o of [e, ...by]) if (targetable(o)) damageEnemy(s, o, sealed, norm(sub(o.pos, p.pos)), 0, false, 'clap', 0, ev, { crit: m.skill('sealcommand').crit });
  }
  if (w === 'auto' && p.reckon) { if (--p.reckon <= 0) p.reckon = undefined; if (targetable(e)) damageEnemy(s, e, base, dir, SWING.knock, false, 'strike', 0, ev, { crit: m.swingCrit }); } // (Reckoning: it strikes twice)
  if (w === 'auto') autoProcs(s, e, () => damageEnemy(s, e, base, dir, SWING.knock, false, 'strike', 0, ev, { crit: m.swingCrit }), ev);
  // Sweeping Strikes and Blade Flurry, the talents: the swing catches others in reach.
  if (w === 'auto' && hand === 'main' && m.caught > 0) {
    const others = s.enemies.filter(o => targetable(o) && o !== e && len(sub(o.pos, p.pos)) <= m.reach + PLAYER.radius + ENEMIES[o.type].radius)
      .sort((a, b) => len(sub(a.pos, p.pos)) - len(sub(b.pos, p.pos))).slice(0, m.caught);
    for (const o of others) damageEnemy(s, o, base * SWING.caught, norm(sub(o.pos, p.pos)), SWING.knock, false, 'strike', 0, ev);
  }
}
const rnd = (s: State) => { let r: number; [r, s.seed] = rand(s.seed); return r; };

/** Rend, Overpower or Execute landing. */
function abilityHit(s: State, p: Player, e: Enemy, id: 'rend' | 'sunder' | 'overpower' | 'execute', ev: GameEvent[]) {
  const m = mods(s), dir = norm(sub(e.pos, p.pos));
  if (id === 'overpower') {
    // Can't be dodged or parried; Sweeping Strikes takes it all the way round.
    const all = m.sweep ? s.enemies.filter(o => targetable(o) && len(sub(o.pos, p.pos)) <= m.reach + 1 + PLAYER.radius + ENEMIES[o.type].radius) : [e];
    if (m.sweep) ev.push({ type: 'shock', pos: { ...p.pos }, radius: m.reach + 1 });
    all.forEach((o, k) => damageEnemy(s, o, m.unit * m.overpower * m.rank('overpower'), norm(sub(o.pos, p.pos)), STRIKE.knock * 2, true, 'overpower', k ? 0 : STRIKE.hitstop * 1.4, ev, { crit: ABILITIES.overpower.crit + m.skill('overpower').crit }));
    empower(s, ownMove(s.cls, 'overpower'), e, e.pos, ev);
    return;
  }
  if (avoided(s, e, ev)) return;
  if (id === 'execute') { damageEnemy(s, e, m.unit * ABILITIES.execute.damage * m.rank('execute'), dir, STRIKE.knock * 2, true, 'execute', STRIKE.hitstop * 1.6, ev, { crit: m.skill('execute').crit }); empower(s, ownMove(s.cls, 'execute'), e, e.pos, ev); if (!alive(e) && s.cls === 'knight') s.player.chargeCd = 0; return; } // (a kill readies the Warrior's Primary)
  // Sunder Armor: its armour cracked, it takes more from everything for a while (a fresh one starts it again).
  if (id === 'sunder') { crack(e, 'sunder', ev); aggroCamp(s, e.camp); return; }
  p.unseen = undefined;
  // Rend: a bleed, ticking every few seconds (a fresh one replaces it).
  const d = ownBleed(s.cls) ?? ABILITIES.rend;
  const front = ownBleed(s.cls)?.hit; if (front) damageEnemy(s, e, m.unit * front * m.rank('rend'), dir, STRIKE.knock * 0.5, false, 'strike', STRIKE.hitstop, ev, { crit: m.skill('rend').crit });
  if (!alive(e)) return;
  layDot(s, e, 'rend', false, Math.max(1, Math.round(m.unit * d.damage * m.rank('rend') * m.out * dealtBy(mightOf(e), s.level)))); // (the first tick at once)
  empower(s, ownMove(s.cls, 'rend'), e, e.pos, ev);
  aggroCamp(s, e.camp);
}

/** The level 4 DoT (Rend and its twins, Serpent Sting and its twins) laid on its one enemy (Steve 2026-12-27: what's
 *  aimed at one stays on one). A fresh one replaces the last. */
function layDot(s: State, e: Enemy, id: 'rend' | 'sting', poison: boolean, dmg: number) {
  const m = mods(s), d = ownBleed(s.cls) ?? ABILITIES[id];
  e.bleed = d.ticks + m.skill(id).ticks; e.bleedT = 0; e.poison = poison; e.bleedDmg = Math.round(dmg * m.bleeds);
}

/** How long a debuff has left on an enemy, of how long in all (s), for its icon: `id` as the view names them, a bleed's or a poison's the
 *  level 4 one, a mark's its class's level 14 one, else a later skill's. */
export function debuffTime(s: State, e: Enemy, id: string): { left: number; whole: number } {
  const time = (left: number, whole: number) => ({ left: Math.max(0, Math.min(whole, left)), whole });
  if (id === 'sunder') return time(e.sunderT, ABILITIES.sunder.time);
  if (id === 'mark') return time(e.markT ?? 0, ABILITIES.mark.time);
  if (id === 'rend' || id === 'sting') { // (its first tick is at once, its last ends it)
    const every = ABILITIES.rend.every, ticks = (ownBleed(s.cls) ?? ABILITIES[id]).ticks + mods(s).skill(id).ticks;
    return time(e.bleed > 0 ? (e.bleed - 1) * every + e.bleedT : 0, (ticks - 1) * every);
  }
  const dot = e.dots?.find(d => d.id === id); if (!dot) return time(0, 1);
  const { ticks, every } = SKILLS_DOT(dot.id);
  return time((dot.n - 1) * every + dot.t, (ticks + mods(s).skill(dot.id).ticks) * every);
}
/** The same as a share, 1 (just laid) to 0. */
export function debuffLeft(s: State, e: Enemy, id: string): number { const { left, whole } = debuffTime(s, e, id); return left / whole; }

/** The Primary's blow landing on `e` (Charge and its twins), and Shockwave's stun round `at`. */
function chargeImpact(s: State, p: Player, e: Enemy, ev: GameEvent[], at: Vec = p.pos) {
  empower(s, ownMove(s.cls, 'charge'), null, at, ev);
  const m = mods(s), shock = m.shock;
  // Shockwave: everything near where you land (or the hammer does) is stunned too.
  if (shock) {
    for (const e of s.enemies) if (targetable(e) && len(sub(e.pos, at)) < shock.radius) { e.state = 'stunned'; e.t = shock.stun; e.token = false; }
    ev.push({ type: 'shock', pos: { ...at }, radius: shock.radius });
  }
  if (!targetable(e)) return;
  const d = sub(e.pos, at);
  damageEnemy(s, e, m.chargeDamage * m.rank('charge'), norm(len(d) > 0.01 ? d : sub(e.pos, p.pos)), CHARGE.knock, true, 'charge', CHARGE.hitstop, ev, { main: true, crit: m.skill('charge').crit });
  if (alive(e)) { e.state = 'stunned'; e.t = m.chargeStun; e.token = false; }
}


/** The Primary's gain put in the bar (Unbridled Wrath and its like add to it), up to the most you can hold. None at all until
 *  there's something to spend it on (level 2), so it starts from nothing then. */
const addRage = (s: State, amount: number) => fill(s, amount * mods(s).rageGain);
/** What an auto attack landing or a blow taken puts in it (RAGE): as it is, whatever the talents. */
function fill(s: State, amount: number) {
  const m = mods(s);
  if (!m.knows(isRanged(s.cls) ? 'arcane' : 'heroic')) { s.player.rage = 0; return; }
  s.player.rage = Math.min(m.rageMax, s.player.rage + amount);
}

/** The dead sent flying by a hard blow (THROW), on their backs away from it. Not a boss, nor what's rooted or too heavy. */
function hurl(e: Enemy, dir: Vec, kind: HitKind) {
  const d = ENEMIES[e.type];
  if (kind === 'bleed' || kind === 'thorns' || kind === 'pet' || len(dir) < 0.01 || isBoss(e.type) || d.rooted || d.knockScale < THROW.least) return;
  // (How far and which way differ by id, not the dice, so a pack scatters and nothing else in the game changes.)
  const light = Math.sqrt(Math.min(THROW.most, d.knockScale)), a = angleOf(dir) + ((e.id * 0.618) % 1 * 2 - 1) * THROW.fan;
  const air = THROW.air * (0.7 + 0.3 * light), v = THROW.dist * light * (0.8 + (e.id * 0.382) % 1 * 0.4) / air;
  e.thrown = { air, high: THROW.high * light };
  e.knock = { x: Math.sin(a) * v, z: Math.cos(a) * v };
  e.facing = a + Math.PI;
}

/** Health back, so much of it. */
/** Health back in a fight; from what you do to a dungeon's or raid's boss as much of it as BOSS_CLASS says (some classes' own healing had outrun any boss's blows). */
const heals = (s: State, amount: number) => { const p = s.player; if (p.hp > 0) p.hp = Math.min(p.maxHp, p.hp + amount * (bossOn(s) ? bossClass(s)?.heal ?? 1 : 1)); };
/** You against a dungeon's or raid's boss: your class's row, a Druid's by form. Till Tier 1's places what it takes is `early`, and it gets back all it
 *  heals; with the global cooldown on it takes `paced` × as much past the levelling places, those who live by many quick casts less. */
const bossClass = (s: State) => {
  const row = BOSS_CLASS[s.cls === 'druid' && s.style === 'two' ? 'cat' : s.cls ?? 'knight']; if (!row) return row;
  const hard = hardIn(s), at = hard < 10 ? { dealt: row.dealt, taken: row.early } : row;
  return s.paced && row.paced && hard > 1 ? { ...at, taken: (at.taken ?? 1) * row.paced } : at;
};
function damageEnemy(s: State, e: Enemy, damage: number, dir: Vec, knock: number, heavy: boolean, kind: HitKind, hitstop: number, ev: GameEvent[], extra: HitExtra = {}) {
  const d = ENEMIES[e.type], m = mods(s), base = damage;
  aggroCamp(s, e.camp);
  // Still fighting it: its camp's leash runs from here now, so you can kite it as far as you keep hitting it.
  for (const o of s.enemies) if (o === e || e.camp !== 0 && o.camp === e.camp) o.fought = { ...s.player.pos };
  // Dark Conviction: a chance to hit twice as hard. Bloodthirst: heal a little on every hit.
  let r: number; [r, s.seed] = rand(s.seed);
  const crit = kind === 'bleed' && !extra.ground ? !extra.wound && r < m.dotCrit : kind !== 'thorns' && kind !== 'bleed' && !extra.glance && r < (kind === 'pet' ? m.petCrit : 0) + (e.slow > 0 ? m.slowCrit : 0) + (e.state === 'stunned' ? m.stunCrit : 0) + m.crit + (extra.crit ?? 0) + (s.cls === 'mage' && e.slow > 0 ? IDENTITY.chill : 0) - LEVEL_GAP.critPer * Math.max(0, e.level - s.level); // (a crit 1% a level less likely on one above you)
  if (kind !== 'bleed' || extra.ground) damage = Math.round(damage * m.out * dealtBy(mightOf(e), s.level) * (crit ? m.critMult : 1));
  else if (crit) damage = Math.round(damage * m.critMult);
  // (Talents: harder on the slowed, the stunned, the nearly dead, or with a shield up.)
  if (kind !== 'thorns') { const x = (e.slow > 0 ? m.slowDamage : 0) + (e.state === 'stunned' ? m.stunDamage : 0) + (e.hp < e.maxHp / 3 ? m.lowDamage : 0) + ((s.player.shield ?? 0) > 0 ? m.shieldDamage : 0) + (m.perDot ? m.perDot * dotsOn(e) : 0); if (x) damage = Math.round(damage * (1 + x)); }
  if (crit && s.cls === 'druid' && s.style === 'two' && s.level >= IDENTITY.close.level) heals(s, s.player.maxHp * IDENTITY.close.lick);
  const own = kind !== 'thorns' && kind !== 'bleed' && kind !== 'pet'; // (a blow or bolt of your own)
  if (own) s.player.unseen = undefined;
  if (own && extra.auto && (s.player.flurry ?? 0) > 0) s.player.flurry!--;
  if (own && (s.player.enraged ?? 0) > 0) s.player.enraged!--;
  if (crit && own && m.flurry) s.player.flurry = FLURRY;
  if (kind === 'bleed' && !extra.ground && m.dotLeech) heals(s, Math.min(damage, e.hp) * m.dotLeech);
  if (e.sunderT > 0) damage = Math.round(damage * (1 + ABILITIES.sunder.bonus * (e.stacks ?? 1)));
  if ((e.markT ?? 0) > 0) damage = Math.round(damage * (1 + ABILITIES.mark.bonus * (e.stacks ?? 1))); // (Hunter's Mark: the same, the Archer's) // (Sunder Armor: everything hits it harder)
  if (e.soft) damage = Math.round(damage * (1 + e.soft.by));
  if (kind !== 'thorns' && kind !== 'bleed' && kind !== 'pet' && m.leech) heals(s, m.leech);
  const mine = PROFESSIONS.on && kind !== 'thorns' && kind !== 'bleed' && kind !== 'pet';
  if (mine && m.rally && (s.rally ?? 0) < 0) damage = Math.round(damage * (1 + m.rally));
  if (isBossHere(s, e)) damage = Math.round(damage * (bossClass(s)?.dealt ?? 1));
  if (s.cls === 'priest' && kind !== 'thorns' && kind !== 'bleed' && kind !== 'pet') heals(s, Math.min(damage, e.hp) * IDENTITY.devotion);
  if (m.drink && own) heals(s, Math.min(damage, e.hp) * m.drink);
  if (m.petHeal && kind === 'pet') heals(s, Math.min(damage, e.hp) * m.petHeal);
  if (crit && own && m.wound) e.wound = { n: WOUND.ticks, t: WOUND.every, dmg: ((e.wound ? e.wound.dmg * e.wound.n : 0) + damage * m.wound) / WOUND.ticks }; // (what was left of the last is kept)
  if (own && e.fear && rnd(s) < FEAR.wakes) { e.fear = undefined; if (e.state === 'stunned') { e.state = 'chase'; e.t = 0; } }
  e.hp -= damage;
  const spared = foeOf(e)?.spared; if (spared) e.hp = Math.max(e.hp, Math.ceil(e.maxHp * spared)); // (a captain's beaten back, never killed)
  ev.push({ type: 'hit', id: e.id, damage, level: mightOf(e), pos: { ...e.pos }, heavy: heavy || crit, hitstop: crit ? Math.max(hitstop, 0.07) : hitstop, kind, crit });
  if (s.diablo && own && (extra.auto || extra.main)) { // (Diablo mode: your main attack catches those beside its target)
    const by = s.enemies.filter(o => o !== e && targetable(o) && len(sub(o.pos, e.pos)) <= DIABLO.splash.radius + ENEMIES[o.type].radius).sort((a, b) => len(sub(a.pos, e.pos)) - len(sub(b.pos, e.pos))).slice(0, DIABLO.splash.most);
    for (const o of by) damageEnemy(s, o, base * DIABLO.splash.share, norm(sub(o.pos, s.player.pos)), knock, false, 'strike', 0, ev);
  }
  if (e.hp <= 0) {
    e.hp = 0; e.state = 'dead'; e.t = 0; e.token = false;
    // (Only the dead are knocked back: the living hold their ground, and the jolt is all in their body, JOLT in view.ts. Steve, 2026-12-28.)
    const k = knock * d.knockScale;
    e.knock = { x: (e.knock.x + dir.x * k) * 1.6, z: (e.knock.z + dir.z * k) * 1.6 };
    if (heavy || crit) hurl(e, dir, kind);
    if (s.cls === 'knight' || !s.cls) s.player.victory = true; // (Victory Rush)
    ev.push({ type: 'kill', id: e.id, pos: { ...e.pos } });
    const few = s.diablo && common(e) ? DIABLO.worth : 1; // (what each of a crowd is worth)
    if (m.killHeal) mend(s, m.killHeal * few);
    if (m.killCd) { const p = s.player, cut = m.killCd * few; p.chargeCd = Math.max(0, p.chargeCd - cut); p.clapCd = Math.max(0, p.clapCd - cut); p.trapCd = Math.max(0, p.trapCd - cut); for (const k of Object.keys(p.cds ?? {}) as AbilityId[]) p.cds![k] = Math.max(0, p.cds![k]! - cut); }
    if (s.player.hp > 0) s.player.hp = Math.min(s.player.maxHp, s.player.hp + s.player.maxHp * (isRift(hereKind(s)) ? ARPG.heal : FIELD.heal) * few); // (Last Stand: life back on every kill)
    // It comes back on its own spot a while later, wherever you are (CAMP.respawn).
    const camp = e.camp && e.slot !== undefined ? s.camps.find(o => o.id === e.camp) : undefined;
    const whole = !!camp && !s.enemies.some(o => o !== e && o.camp === e.camp && o.slot === e.slot && alive(o));
    if (camp) slay(s, camp.id, e.slot!, whole); else if (e.camp === 0 && e.slot !== undefined) slay(s, 0, e.slot, true); // (a dungeon's last boss's escort)
    if (camp && whole) { let j: number; [j, s.seed] = rand(s.seed); (camp.down ??= {})[e.slot!] = s.rift?.on || isBoss(e.type) ? RIFT.gone : (s.diablo ? DIABLO.respawn : CAMP.respawn) * (1 + (j * 2 - 1) * CAMP.jitter); } // (a pack's slot once the last of it falls)
    if (e.rare) { // (a rare elite: always a blue, or the odd epic, or in a dungeon something of his own; and gone from the maps)
      const id = rareId(e.rare), piece = setPiece(s, id, 'always'); if (piece) intoBody(s, e, piece, ev);
      intoBody(s, e, ownArm(s, { type: id }, RIFT_LOOT.own) ?? rollDrop(s, 1), ev);
      const c = s.camps.find(o => o.id === e.camp); if (c) delete c.rare;
      (s.rares ??= {})[hereKind(s)] = { tick: s.tick }; if (s.rift?.on) s.rift.rare = true; // (not another at once, but on the hunt, updateRare; nor in a dungeon till it's reset)
    }
    if (e.rival) honour(s, e, ev);
    if (e.foe) foeFell(s, e, ev);
    const gives = pays(s, e);
    if (gives && !e.owner && !e.foe) { rollJunk(s, e, ev); rollCoin(s, e, ev); }
    if (PROFESSIONS.on && gives) rollMats(s, e, ev);
    if (gives && !e.weak && !e.owner && !e.rival && !e.foe) foundPet(s, companionDrop(e.type, hereKind(s), s.pets ?? [], (s.seed ^ Math.imul(e.id + 13, 0xc2b2ae35)) | 0), e.pos, ev);
    if (gives && !e.weak && !e.owner && !e.rival && !e.foe) foundMount(s, mountDrop(e.type, hereKind(s), s.level, s.mounts ?? [], (s.seed ^ Math.imul(e.id + 29, 0x9e3779b1)) | 0, s.cls), e.pos, ev);
    s.kills++;
    if (e.weak) { // (the opening's swarm: once only; its last drops the copper for a third move)
      s.opened = true;
      if (!s.enemies.some(o => o !== e && o.weak && alive(o))) { if (camp) delete camp.swarm; ev.push({ type: 'coin', amount: OPENING.coin, pos: { ...e.pos } }); }
    }
    if (gives) reputeKill(s, e, ev);
    if (s.diablo && e.lead && !isRift(hereKind(s)) && rnd(s) < DIABLO.elite.loot) intoBody(s, e, rollDrop(s, LOOT.blueChance), ev); // (an elite pack's leader)
    s.killsBy[e.type] = (s.killsBy[e.type] ?? 0) + 1;
    const xp = e.owner || e.foe ? 0 : Math.round(XP[e.type] * (e.lead ? LEADER.xp : 1) * killPay(s.level) * (isBoss(e.type) ? ARPG.boss / ARPG.kill : 1) * mobScale(mightOf(e)).xp * (oneLevel(s) ? xpFor(e.level, s.level, false, true) : xpFor(e.level, s.level)) * outgrownCut(s) * (s.rift?.on && !isBoss(e.type) ? RIFT.xp : 1) * few); // (a zone outgrown: a fifth; a dungeon's mobs: RIFT.xp)
    if (xp > 0) gainXp(s, Math.max(1, xp), e.pos, ev); // (grey mobs give none)
    // The quest: a collect quest's mobs each have a chance of giving one of its items; a slay quest counts its kills; a
    // boss quest ends with him. With them all (or him dead), it's done.
    // (Every quest taken counts: two on the same mobs both go up.)
    // A collect quest's item goes into the body, to be looted (Steve, 2026-12-17). Every kill rolls, even with bodies
    // still holding some lying about: one left out of reach (killed from afar, or by splash) once stopped the quest for
    // good (Steve's Imp Horns stuck at 7/8, 2026-12-20). Spares are cleared from bodies once the quest is done.
    for (const g of s.givers) {
      const q = questDef(s, g.quest);
      if (g.status !== 'taken' || !killQuest(q) || g.have >= q.need || g.where !== hereKind(s) || !askedBy(s, q, e)) continue; // (only its own zone's)
      let r = 0;
      if (q.chance < 1 && !e.weak) [r, s.seed] = rand(s.seed); // (the opening's swarm: every one has it, so the first pack is the first quest done)
      if (r >= q.chance) continue;
      if (q.kind === 'collect' && !s.bounty) { (e.loot ??= []).push(q.id); continue; } // (Questfall: straight into your bag, as a slay quest's kill)
      g.have++;
      ev.push({ type: 'questItem', id: q.id, pos: { ...e.pos }, have: g.have, need: q.need }); // (a slay quest's kill pops up like an item: "Bat slain 2/12")
      if (g.have >= q.need) questReady(s, g, ev);
    }
    // A named villain: what's wanted of him in your bag, his quest done.
    if (e.named) for (const g of s.givers) if (g.status === 'taken' && g.have < 1 && questDef(s, g.quest).named === e.named) { g.have = 1; ev.push({ type: 'questItem', id: g.quest, pos: { ...e.pos }, have: 1, need: 1 }); questReady(s, g, ev); }
    // A boss: a strong mob like any other (his quest, handed in, gives the reward).
    if (isBoss(e.type) && e.id === s.boss) {
      s.boss = null;
      bossFell(s, e, ev);
      if (s.rift?.on) endRift(s, e, ev);
    } else if (isBoss(e.type) && e.camp > 0) { // (a raid's, in his room)
      bossFell(s, e, ev);
      if (s.rift?.on) for (const it of bossLeaves(s, e)) intoBody(s, e, it, ev);
    }
    return;
  }
  if (crit && own && !extra.early) mayReady(s, 'crit', ev);
  if (kind === 'bleed' && !extra.ground && !extra.wound) mayReady(s, 'dot', ev);
  if (mine) { procs(s, e, damage, dir, ev); if (e.hp <= 0) return; }
  // A stagger (a mace's finisher, Overpower's) holds it still, poise or not; bosses only take the damage.
  const st = extra.stagger ?? 0;
  if (st && !isBoss(e.type) && e.state !== 'stunned' && !(e.state === 'staggered' && e.t > st)) { e.state = 'staggered'; e.t = st; e.token = false; return; }
  // A hit interrupts a wind-up, unless the enemy has poise; stuns and staggers keep running. A spell isn't broken off
  // by a hit, only pushed back (CAST).
  if (e.state === 'stunned' || e.state === 'staggered') return;
  if (e.state === 'windup' && e.move !== undefined) return; // (a guardian's spell isn't pushed back, or quick blows would hold it off for good: interrupt it)
  if (isBoss(e.type)) return; // (a boss never flinches: since the global cooldown went, blow after blow held him flinching all fight and he hardly struck, 2026-12-30)
  if (e.rival) return; // (nor a rival: he keeps swinging through your blows, as you do through his)
  if (e.state === 'windup' && e.castT) { e.t = Math.min(e.castT, e.t + CAST.pushback); return; }
  if (e.state === 'windup' || e.state === 'strike') return; // (Last Stand: a blow never breaks a wind-up off, or quick swings would hold every mob still)
  e.state = 'hurt'; e.t = d.hurt * (heavy ? 1.6 : 1);
  if (d.poise) e.t = d.hurt;
}

/** A boss down: the quest for him, if you have it, is done. */
function bossFell(s: State, e: Pick<Enemy, 'type' | 'pos'>, ev: GameEvent[]) {
  ev.push({ type: 'bossDown', pos: { ...e.pos }, boss: e.type });
  reputeBoss(s, e.type, ev);
  const g = s.givers.find(g => g.status === 'taken' && g.where === hereKind(s) && questDef(s, g.quest).kind === 'boss');
  if (g && (!raidHere(s) || questDef(s, g.quest).from.includes(e.type))) { g.have = 1; questReady(s, g, ev); }
}

/** Whether an enemy is casting a spell (CAST), for an interrupt to break off. */
export const casting = (e: Enemy) => e.state === 'windup' && !!e.castT;
/** What it's casting: a guardian's move by its name, or its kind's spell. */
export const castName = (e: Enemy) => (e.move !== undefined ? movesFor(e)?.[e.move]?.name : undefined) ?? spellOf(e.type);
/** An interrupt lands: the spell broken off, and the caster locked out of its spells a while (it fights in melee). */
function interrupt(s: State, e: Enemy, by: AbilityId, ev: GameEvent[]) {
  e.state = 'chase'; e.t = 0; e.castT = 0; e.lockT = (ABILITIES[by as 'pummel'] as { lock?: number })?.lock ?? ABILITIES.pummel.lock;
  e.cd = Math.max(e.cd, ENEMIES[e.type].cooldown * 0.5);
  ev.push({ type: 'interrupted', id: e.id, by: ownMove(s.cls, by) });
}

/** What of a blow lands: the Rogue rolls with the worst of them (IDENTITY.close.roll), and none takes more than PLAYER.most of anyone's health. */
function borne(s: State, dmg: number) {
  const over = s.cls === 'rogue' && s.level >= IDENTITY.close.level ? Math.max(0, dmg - s.player.maxHp * IDENTITY.close.roll) : 0;
  return Math.round(Math.min(s.player.maxHp * PLAYER.most, dmg - over * (1 - IDENTITY.close.past)));
}
/** The Priest's Power Word: Shield takes what it can of a blow first (what's left goes on her health). */
function absorb(s: State, dmg: number, ev: GameEvent[]) {
  const p = s.player, sh = p.shield ?? 0;
  if (sh <= 0 || dmg <= 0) return dmg;
  const took = Math.min(sh, dmg);
  p.shield = sh - took;
  ev.push({ type: 'shieldHit', left: p.shield });
  return dmg - took;
}

// ------------------------------------------------------------------------------------------------------------------- pet

/** A shot's owner when the Warlock's Imp threw it (not an enemy's id). */
const PET_SHOT = -1;

/** Whether the Hunter has her pet out: tamed, once she's trained Tame Beast (the Shaman's totem likewise). */
export const petOut = (s: State) => s.cls === 'archer' ? !!s.petFamily && !PET_FAMILIES[s.petFamily]?.demon && mods(s).knows('pet')
  : s.cls === 'dreadknight' ? mods(s).knows('thrall') : s.cls === 'warlock' ? s.level >= ABILITIES.demon.level : s.cls === 'shaman' && mods(s).knows('searing');
/** Which pet is out: the Hunter's beast, or the Warlock's demon (his Imp till he summons another his level allows). */
const familyOf = (s: State): PetFamily => s.cls === 'shaman' ? 'searing' : s.cls === 'dreadknight' ? 'thrall' : s.cls === 'warlock' && !(s.petFamily && PET_FAMILIES[s.petFamily]?.demon && s.level >= demonLevel(s.petFamily) && (demonLevel(s.petFamily) <= 1 || holds(s.skills, s.petFamily))) ? 'imp' : s.petFamily!;
/** The pet, if it's out and on its feet. */
const petUp = (s: State): Pet | null => (s.pet && s.pet.state !== 'down' && petOut(s) ? s.pet : null);
/** Where it trots when it has nothing to bite: behind her, a little to her right. */
const followSpot = (p: Player): Vec => { const a = p.facing + Math.PI - 0.6; return { x: p.pos.x + Math.sin(a) * PET.follow, z: p.pos.z + Math.cos(a) * PET.follow }; };
const petMaxHp = (s: State, family: PetFamily) => Math.round(mods(s).maxHp * mods(s).petHp * PET.hp * PET_FAMILIES[family].hp);

/** A beast picked at the stable master: her pet from now on (only the Hunter, in the city). */
function tame(s: State, which: string, ev: GameEvent[]) {
  const look = petLook(which), family = PET_FAMILIES[which as PetFamily] ? which as PetFamily : look?.family;
  if (!family || hereKind(s) !== 'town' || !(s.cls === 'archer' && !PET_FAMILIES[family].demon && s.level >= demonLevel(family) || s.cls === 'warlock' && PET_FAMILIES[family].demon && s.level >= demonLevel(family) && (demonLevel(family) <= 1 || holds(s.skills, family)))) return;
  s.petFamily = family; s.petLook = look?.family === family ? look.id : null; s.pet = null;
  ev.push({ type: 'tamed', family, ...(s.petLook ? { look: s.petLook } : {}) });
}

function petDown(s: State, pet: Pet, ev: GameEvent[]) {
  pet.hp = 0; pet.state = 'down'; pet.target = null;
  for (const e of s.enemies) e.onPet = false; // (all back on her)
  ev.push({ type: 'petDown' });
}

/** The pet: at her side, going for her target (or whatever is biting it), biting on its own timer. */
function updatePet(s: State, ev: GameEvent[]) {
  if (!petOut(s)) { s.pet = null; return; }
  const p = s.player, family = familyOf(s), f = PET_FAMILIES[family];
  if (!s.pet || s.pet.family !== family) {
    const hp = petMaxHp(s, family);
    s.pet = { family, pos: followSpot(p), facing: p.facing, hp, maxHp: hp, state: 'follow', target: null, biteT: 0, calm: 99, charged: [], ...(s.petLook && petLook(s.petLook)?.family === family ? { look: s.petLook } : {}) };
  }
  const pet = s.pet, maxHp = petMaxHp(s, family);
  if (maxHp !== pet.maxHp) { pet.hp = pet.hp * maxHp / pet.maxHp; pet.maxHp = maxHp; } // (she levelled, or changed gear)
  // Fallen: it lies there till nothing is fighting her, then gets up.
  if (pet.state === 'down') {
    if (s.enemies.some(e => alive(e) && hostile(e))) return;
    pet.state = 'follow'; pet.hp = Math.max(pet.hp, pet.maxHp * PET.getUp);
    ev.push({ type: 'petUp' });
  }
  pet.calm += TICK; pet.biteT = Math.max(0, pet.biteT - TICK);
  if (pet.calm > PET.regenAfter && !bossOn(s)) pet.hp = Math.min(pet.maxHp, pet.hp + pet.maxHp * PET.regen * TICK);
  // Whom to bite: her target, else whatever is fighting it, else what it was already on.
  const near = (e: Enemy | undefined) => (e && targetable(e) && len(sub(e.pos, p.pos)) < PET.range ? e : undefined);
  let tgt = p.auto && p.target !== null ? near(s.enemies.find(e => e.id === p.target)) : undefined;
  tgt ??= s.enemies.filter(e => e.onPet && hostile(e) && near(e)).sort((a, b) => len(sub(a.pos, pet.pos)) - len(sub(b.pos, pet.pos)))[0];
  if (!tgt && pet.target !== null) { const o = near(s.enemies.find(e => e.id === pet.target)); if (o && hostile(o)) tgt = o; }
  pet.target = tgt?.id ?? null; pet.state = tgt ? 'attack' : 'follow';
  // The Searing Totem: planted where he fights; nothing to throw at, it's at his side again.
  if (f.totem) {
    if (!tgt || len(sub(tgt.pos, pet.pos)) > (f.ranged ?? 0) + 4) { if (!s.enemies.some(e => alive(e) && hostile(e)) || len(sub(p.pos, pet.pos)) > PET.range) pet.pos = followSpot(p); }
    if (tgt) pet.facing = angleOf(sub(tgt.pos, pet.pos));
    if (tgt && len(sub(tgt.pos, pet.pos)) <= (f.ranged ?? 0) + ENEMIES[tgt.type].radius && pet.biteT <= 0) bite(s, pet, tgt, ev);
    return;
  }
  // Far behind (a flight, the Hearthstone, a gallop): at her side at once.
  const dp = len(sub(p.pos, pet.pos));
  if (dp > PET.teleport) pet.pos = followSpot(p);
  if (tgt && f.does?.warps) { // (the Warp Stalker: beside what it's after at once)
    const w = sub(pet.pos, tgt.pos), wl = len(w), at = f.radius + ENEMIES[tgt.type].radius + PET.reach * 0.6;
    if (wl > at + 3) pet.pos = { x: tgt.pos.x + w.x / wl * at, z: tgt.pos.z + w.z / wl * at };
  }
  const goal = tgt ? tgt.pos : followSpot(p), stop = tgt ? (f.ranged ?? f.radius + ENEMIES[tgt.type].radius + PET.reach * 0.8) : 0.3; // (the Imp keeps its distance)
  const g = sub(goal, pet.pos), gl = len(g);
  const sp = PET.speed * f.speed * (tgt ? 1 : Math.min(2, 1 + Math.max(0, dp - 4) / 6) * (p.mounted ? 1 + mountPace(s.mount) : 1));
  if (gl > stop) {
    const m = Math.min(sp * TICK, gl - stop);
    pet.pos = { x: pet.pos.x + g.x / gl * m, z: pet.pos.z + g.z / gl * m };
    pet.facing = turnTo(pet.facing, angleOf(g), 10 * TICK);
  } else if (tgt) pet.facing = turnTo(pet.facing, angleOf(g), 10 * TICK);
  else if (len(p.vel) < 0.5) pet.facing = turnTo(pet.facing, p.facing, 3 * TICK);
  collide(s.worldSeed, pet.pos, f.radius);
  if (tgt && gl <= stop + PET.reach && pet.biteT <= 0) bite(s, pet, tgt, ev);
}

/** Growl: what fights hand to hand turns on the pet. */
const growl = (o: Enemy) => { if (alive(o) && !ENEMIES[o.type].ranged) o.onPet = true; };
/** A bite: a share of her Auto Shot's damage a second, its family's trait, and Growl (what it bites turns on it). */
function bite(s: State, pet: Pet, e: Enemy, ev: GameEvent[]) {
  const f = PET_FAMILIES[pet.family], does = f.does ?? {}, mm = mods(s);
  pet.biteT = PET.swing / mm.petHaste;
  const wild = pet.boost ? 1 + pet.boost.bonus : 1;
  if (pet.boost && --pet.boost.n <= 0) pet.boost = undefined;
  if (does.ramp || does.every) pet.bites = pet.bites?.on === e.id ? { on: e.id, n: pet.bites.n + 1 } : { on: e.id, n: 0 };
  const more = (does.caster && ENEMIES[e.type].ranged ? does.caster : 1) * (does.ramp ? 1 + does.ramp.by * Math.min(does.ramp.most, pet.bites!.n) : 1);
  const dmg = (isRanged(s.cls) ? mm.shotDamage / mm.shotTime : mm.swingDamage / mm.swingTime) / ((s.player.flurry ?? 0) > 0 ? 1 + mm.flurry : 1) * // (its owner's quickened blows aren't its)
     PET.swing * PET.share * f.damage * mm.pet * more * wild * ((e.markT ?? 0) > 0 ? 1 + IDENTITY.marked : 1), dir = norm(sub(e.pos, pet.pos));
  ev.push({ type: 'petBite', target: e.id });
  if (f.ranged) { fire(s, { kind: f.shot ?? 'fireball', mine: true, owner: PET_SHOT, from: pet.pos, dir, speed: PET.bolt, damage: dmg, target: e.id }, ev); return; } // (the Imp's firebolt, a Wind Serpent's lightning: lands in updateShots)
  damageEnemy(s, e, dmg, dir, 1, false, 'pet', 0, ev);
  growl(e); bitten(s, pet, e, dmg, ev);
}
/** What a pet's bite, or what it breathes, does besides (PetTrait). */
function bitten(s: State, pet: Pet, e: Enemy, dmg: number, ev: GameEvent[]) {
  const does = PET_FAMILIES[pet.family].does; if (!does) return;
  const mm = mods(s), by = (m: number) => s.enemies.filter(o => o !== e && hostile(o) && targetable(o) && len(sub(o.pos, e.pos)) < m);
  if (does.heals) heals(s, s.player.maxHp * does.heals);
  for (const o of does.all ? by(PET.near) : does.splash ? by(2).slice(0, 1) : []) { damageEnemy(s, o, dmg * (does.all ?? does.splash!), norm(sub(o.pos, pet.pos)), 1, false, 'pet', 0, ev); growl(o); }
  const on = [e, ...(does.wide ? by(PET.near) : [])].filter(alive);
  for (const o of on) {
    if (does.slows) o.slow = Math.max(o.slow, does.slows);
    if (does.soften) o.soft = { by: does.soften, t: PET.mark };
    if (does.weaken) o.meek = { by: does.weaken, t: PET.mark };
    if (does.opens && !pet.charged.includes(o.id)) { pet.charged = [...pet.charged.slice(-15), o.id]; still(o, does.opens); } // (a boar's charge, the Succubus's Seduction)
  }
  if (!alive(e)) return;
  if (does.every && (pet.bites!.n + 1) % does.every === 0) still(e, PET_STUN);
  if (does.breaks && ENEMIES[e.type].ranged && (e.state === 'windup' || e.state === 'strike')) { e.state = 'hurt'; e.t = ENEMIES[e.type].hurt; } // (poise or not: the Felhunter's Spell Lock)
  const over = does.bleeds ?? does.poisons;
  if (over && e.bleed <= 0) { e.bleed = ABILITIES.rend.ticks; e.bleedT = ABILITIES.rend.every; e.bleedDmg = Math.round(dmg * over * mm.out); e.poison = !!does.poisons; }
  if (does.growls) for (const o of s.enemies) if (o !== e && hostile(o) && len(sub(o.pos, e.pos)) < PET.growl) growl(o);
}
/** Held still a while; never a boss. */
const still = (e: Enemy, t: number) => { if (!isBoss(e.type)) { e.state = 'stunned'; e.t = t; e.token = false; } };

// --------------------------------------------------------------------------------------------------------------- enemies

/** The player is within a town's walls (your city, or a wild zone's settlement): mobs don't follow you in. */
export const sheltered = (s: State) => { const t = zone(s.worldSeed).town; return !!t && inTown(t, s.player.pos); };

/** Gives up the fight and goes home (WoW's evade): healing as it goes, and whole again when it gets there. */
function evade(e: Enemy) { e.via = undefined; e.lostT = undefined; e.called = undefined; e.raging = undefined; e.cds = undefined; e.move = undefined; e.state = 'home'; e.token = false; e.onPet = false; e.bolting = false; e.fought = undefined; }

/** One's tick; what swims never leaves the water for it, and gives up on you once you're out of it and out of reach. */
function updateEnemy(s: State, e: Enemy, ev: GameEvent[], place?: number) {
  const was = e.pos;
  act(s, e, ev, place);
  if (!SWIMS.includes(e.type)) return;
  const z = zone(s.worldSeed), wet = (p: Vec) => afloat(z, p);
  if (!wet(e.pos) && wet(was)) e.pos = [{ x: e.pos.x, z: was.z }, { x: was.x, z: e.pos.z }].find(wet) ?? was; // (along the edge)
  e.dry = e.state === 'chase' && beyond(s, e) ? (e.dry ?? 0) + TICK : 0;
  if (e.dry > SWIM.quit) { e.dry = 0; evade(e); }
}
/** You're on dry land, out of a swimmer's reach. */
const beyond = (s: State, e: Enemy) => !e.onPet && !afloat(zone(s.worldSeed), s.player.pos) && len(sub(s.player.pos, e.pos)) > ENEMIES[e.type].reach + ENEMIES[e.type].radius + PLAYER.radius;

function act(s: State, e: Enemy, ev: GameEvent[], place?: number) { // (place: its place in the fan round you, `fanned`)
  const d = ENEMIES[e.type], p = s.player;
  // What moves it (a pull towards you, or the blow that killed it) slides and fades.
  e.pos = { x: e.pos.x + e.knock.x * TICK, z: e.pos.z + e.knock.z * TICK };
  const up = e.thrown && e.t < e.thrown.air; // (in the air nothing slows it; down, it skids)
  const fade = up ? (e.t + TICK >= e.thrown!.air ? THROW.skid : 1) : Math.pow(0.0015, TICK);
  e.knock = { x: e.knock.x * fade, z: e.knock.z * fade };
  collide(s.worldSeed, e.pos, d.radius);
  // Slowed: everything it does runs at a little over half speed.
  const pace = e.slow > 0 ? SLOWED : 1;
  e.slow = Math.max(0, e.slow - TICK);
  // Rend: a bleed ticking every few seconds.
  if (e.sunderT > 0) e.sunderT = Math.max(0, e.sunderT - TICK);
  if ((e.markT ?? 0) > 0) e.markT = Math.max(0, e.markT! - TICK);
  if (e.soft && (e.soft.t -= TICK) <= 0) e.soft = undefined;
  if (e.meek && (e.meek.t -= TICK) <= 0) e.meek = undefined;
  if (e.fear) {
    if ((e.fear.t -= TICK) <= 0 || e.state !== 'stunned') e.fear = undefined;
    else if (e.fear.spins) e.facing = wrap(e.facing + Math.sin(e.fear.t * 1.7) * 2.5 * TICK); // (disoriented: it staggers about on the spot)
    else if (!d.rooted) { // (terror: away from you, as far as there's room and no further than FEAR.far)
      const off = sub(e.pos, p.pos), a = angleOf(off) + Math.sin(e.fear.t * 2.1 + e.id) * 0.7, v = { x: Math.sin(a), z: Math.cos(a) }, step = d.speed * FEAR.speed * pace * TICK, to = { x: e.pos.x + v.x * step, z: e.pos.z + v.z * step };
      if (len(sub(to, e.fear.from)) <= FEAR.far && standable(zone(s.worldSeed), to)) { e.pos = to; e.facing = turnTo(e.facing, a, 8 * TICK); }
    }
  }
  if (e.bleed > 0 && e.state !== 'dead') {
    e.bleedT -= TICK;
    if (e.bleedT <= 0) { e.bleed--; e.bleedT = ABILITIES.rend.every; damageEnemy(s, e, e.bleedDmg, { x: 0, z: 0 }, 0, false, 'bleed', 0, ev); if (s.cls === 'knight' && rnd(s) < IDENTITY.taste) readyUp(s, 'overpower', ev); if (!alive(e)) return; }
  }
  if (e.wound && e.state !== 'dead' && (e.wound.t -= TICK) <= 0) {
    const w = e.wound, dmg = Math.max(1, Math.round(w.dmg)); w.t = WOUND.every;
    if (--w.n <= 0) e.wound = undefined;
    damageEnemy(s, e, dmg, { x: 0, z: 0 }, 0, false, 'bleed', 0, ev, { wound: true });
    if (!alive(e)) return;
  }
  if (e.dots?.length && e.state !== 'dead') {
    for (const o of e.dots) {
      if ((o.t -= TICK) > 0) continue;
      o.n--; o.t = SKILLS_DOT(o.id).every;
      const { leech, ticks, grows } = SKILLS_DOT(o.id), was = e.hp, all = ticks + (grows ? mods(s).skill(o.id).ticks : 0);
      damageEnemy(s, e, grows ? Math.max(1, Math.round(o.dmg * 2 * (all - o.n) / (all + 1))) : o.dmg, { x: 0, z: 0 }, 0, false, 'bleed', 0, ev);
      if (leech) heals(s, Math.min(o.dmg, was) * leech);
      if (!alive(e)) return;
    }
    e.dots = e.dots.filter(o => o.n > 0);
  }
  e.t -= TICK * pace; e.cd -= TICK * pace * (e.raging ? enrageOf(e) : 1);
  if (e.cds) e.cds = e.cds.map(c => c - TICK * pace);
  if (e.move !== undefined && e.state !== 'windup' && e.state !== 'strike' && e.state !== 'recover') e.move = undefined; // (broken off, or over)
  if ((e.lockT ?? 0) > 0) e.lockT = Math.max(0, e.lockT! - TICK);
  // A spell broken off (a stun, a stagger, an interrupt, a fall): its cast bar says so.
  if (e.castT && e.state !== 'windup' && e.state !== 'strike' && e.state !== 'recover') { e.castT = 0; if (e.state !== 'dead') ev.push({ type: 'interrupted', id: e.id }); }
  if (e.state === 'dead') { e.t += TICK * (1 + pace); return; } // (a second a second: how long it has lain, CORPSE)
  // Whom it's after: you, or the Hunter's pet once it has bitten it (Growl), till the pet falls.
  const pet = e.onPet ? petUp(s) : null;
  if (e.onPet && !pet) e.onPet = false;
  const to = sub(pet ? pet.pos : p.pos, e.pos), dist = len(to) || 0.01, face = angleOf(to);
  const touch = d.radius + (pet ? PET_FAMILIES[pet.family].radius : PLAYER.radius);
  // You're inside a city's or settlement's walls: whatever was after you gives up (WoW's evade), drops your pet too,
  // and walks home healing; nothing out there takes you on till you come out again.
  const safe = sheltered(s);
  if (safe && e.state !== 'idle' && e.state !== 'home' && e.state !== 'lying' && e.state !== 'spawn') { evade(e); return; }
  switch (e.state) {
    case 'lying':
      // On the crypt floor among the bones: you come close and the whole camp gets up.
      if (s.phase === 'fight' && dist < AWAKEN.range) for (const o of s.enemies) if (o.camp === e.camp && o.state === 'lying') {
        let r: number; [r, s.seed] = rand(s.seed);
        o.state = 'spawn'; o.t = AWAKEN.time + r * AWAKEN.stagger;
        ev.push({ type: 'awaken', id: o.id });
      }
      break;
    case 'spawn': if (e.t <= 0) { e.state = 'idle'; if (!isBoss(e.type)) e.facing = face; } break; // (then waits: a camp, or a boss in his lair)
    case 'idle':
      if (e.rival) { hunt(s, e, to, dist, face, pace, ev); break; }
      // Waiting at camp until you come close, pacing about its spot (a boss waits still in his lair).
      if (s.phase === 'fight' && !safe && !p.unseen && notices(s, e, dist) && !mild(s, e)) { aggroCamp(s, e.camp, false); e.wander = undefined; break; } // (wild things that leave you be don't)
      if (e.march) { // (on patrol: to its place in the walk, which moves on: `march`)
        const g = sub(e.home, e.pos), gl = len(g);
        if (gl < 0.002) break; // (well under a tick's walk, or it would stop and start)
        const m = Math.min(strollOf(e.type) * PATROL.catch * pace * TICK, gl);
        e.pos = { x: e.pos.x + g.x / gl * m, z: e.pos.z + g.z / gl * m };
        e.facing = turnTo(e.facing, angleOf(g), 5 * TICK);
        break;
      }
      if (e.camp === 0 || isBoss(e.type) || d.rooted) break; // (a tentacle stays where it reaches up)
      if (e.wander) {
        const g = sub(e.wander, e.pos), gl = len(g);
        if (gl < 0.15) { let r: number; [r, s.seed] = rand(s.seed); e.wander = undefined; e.t = RESTS.who.has(e.type) && r < RESTS.share ? RESTS.least + r / RESTS.share * RESTS.more : WANDER.wait + r * WANDER.waitMore; break; } // (now and then it settles down)
        const m = Math.min(strollOf(e.type) * pace * TICK, gl);
        e.pos = { x: e.pos.x + g.x / gl * m, z: e.pos.z + g.z / gl * m };
        e.facing = turnTo(e.facing, angleOf(g), 5 * TICK);
      } else if (e.t <= 0) {
        let a: number, r: number, w: number; [a, s.seed] = rand(s.seed); [r, s.seed] = rand(s.seed); [w, s.seed] = rand(s.seed);
        const rr = (campsOf(zone(s.worldSeed)).get(e.camp)?.area !== undefined ? SPREAD.wander : WANDER.radius) * (WANDER.near + (1 - WANDER.near) * Math.sqrt(r)), to = { x: e.home.x + Math.cos(a * Math.PI * 2) * rr, z: e.home.z + Math.sin(a * Math.PI * 2) * rr };
        if (w < 0.25 || !standable(zone(s.worldSeed), to) || !roadFree(zone(s.worldSeed).dungeons[0]?.road, e.pos, to)) e.t = WANDER.wait * w * 2; // (now and then it stays put a while longer; not into a wall, nor across a road)
        else e.wander = to;
      }
      break;
    case 'home': {
      // Gave up the chase: walk home, healing on the way.
      const g = sub(e.home, e.pos), gl = len(g);
      e.onPet = false;
      e.hp = Math.min(e.maxHp, e.hp + e.maxHp * 0.5 * TICK);
      // (Home too when another's in the way of the very spot: a boss and those he called in share one, and shoved each other off it for ever, never to be fought again.)
      const there = gl < 0.3 || !d.speed || (gl < HOME_BY && e.hp >= e.maxHp && s.enemies.some(o => o !== e && alive(o) && len(sub(o.pos, e.pos)) < d.radius + ENEMIES[o.type].radius + 0.2));
      if (there) { e.state = 'idle'; e.hp = e.maxHp; if (isBoss(e.type)) e.facing = watchFacing(zone(s.worldSeed), e.home); break; }
      const m = Math.min(d.speed * 1.2 * TICK, gl);
      e.pos = { x: e.pos.x + g.x / gl * m, z: e.pos.z + g.z / gl * m };
      e.facing = turnTo(e.facing, angleOf(g), 8 * TICK);
      break;
    }
    case 'hurt': case 'stunned': case 'staggered': if (e.t <= 0) { e.state = 'chase'; e.cd = Math.max(e.cd, 0.3); } break;
    case 'chase': {
      if (s.phase !== 'fight') { evade(e); break; }
      if (p.unseen) { e.cd = Math.max(e.cd, 0.5); break; } // (it's lost you: it stands and looks about)
      if (movesFor(e) && guardianMoves(s, e, dist - touch, face, !!pet, ev)) break;
      // You've run off (not hurting it) too far from where it was last fought, or from home if it never was: the whole
      // camp gives up and goes back. Kite it, hitting as you go, and it follows (Steve, 2026-12-17).
      const from = e.fought ?? e.home;
      const deep = isRift(hereKind(s)) && !isBoss(e.type), hunt = hunted(s, e);
      if (deep && track(s, e, dist) || !deep && e.camp !== 0 && Math.hypot(p.pos.x - from.x, p.pos.z - from.z) > CAMP.leash) { // (a dungeon's never do, while they can find you)
        for (const o of s.enemies) if (o.camp === e.camp && o.state === 'chase') evade(o);
        break;
      }
      if (e.via && !pet) { // (round the corner after you, by the way you went)
        const g = sub(e.via, e.pos), gl = len(g), m = Math.min((hunt || d.speed * pace) * TICK, gl);
        if (gl > 0.05) { e.pos = { x: e.pos.x + g.x / gl * m, z: e.pos.z + g.z / gl * m }; e.facing = turnTo(e.facing, angleOf(g), 8 * TICK); }
        break;
      }
      if (d.ranged && !e.lockT) {
        // Ranged: keep your distance (back off if too close, close in if too far), then shoot.
        const want = d.ranged.range, off = dist - want;
        let mv: Vec = { x: 0, z: 0 };
        if (off > 1) mv = { x: to.x / dist, z: to.z / dist };
        else if (off < -2) mv = { x: -to.x / dist, z: -to.z / dist };
        else if (place === undefined) mv = { x: -to.z / dist * e.orbit * 0.5, z: to.x / dist * e.orbit * 0.5 };
        else { const round = wrap(place - face - Math.PI); if (Math.abs(round) * dist > 0.1) mv = { x: -to.z / dist * Math.sign(round) * 0.5, z: to.x / dist * Math.sign(round) * 0.5 }; } // (one of several: clear of the next, then it stands)
        const sp = (off > 1 && hunt || d.speed * pace) * TICK;
        e.pos = { x: e.pos.x + mv.x * sp, z: e.pos.z + mv.z * sp };
        e.facing = turnTo(e.facing, face, 8 * TICK);
        if (e.cd <= 0 && dist < want + 4 && mayShoot(s, e)) { e.state = 'windup'; e.t = d.windup; e.facing = face; if (spellOf(e.type)) e.t = e.castT = d.windup * CAST.time; ev.push({ type: 'windup', id: e.id }); }
        break;
      }
      // A bolt (a thunder lizard's lightning): out of its reach but in range, it throws one as it comes.
      if (d.bolt && !pet && e.cd <= 0 && dist > d.reach + touch + 1 && dist < d.bolt.range) { e.state = 'windup'; e.t = d.windup; e.facing = face; e.bolting = true; ev.push({ type: 'windup', id: e.id }); break; }
      // To its own place round you (`fanned`), or straight at you with no others by, running you down, or its place in a wall. Waiting its turn, it stands behind the rest.
      const hold = holdOf(e, touch), near = dist <= hold, mine = face + Math.PI, round = place === undefined || hunt ? 0 : Math.max(-FAN.most, Math.min(FAN.most, wrap(place - mine)));
      // In reach it strikes; still in another's way it steps round first, but for FAN.wait s at most.
      const reach = d.reach * 0.8 + touch - 0.4 + (hunt ? HUNT.leeway * 0.6 : 0);
      if (dist > reach) e.cd = Math.max(e.cd, 0);
      else if (e.token && e.cd <= 0 && (Math.abs(round) * dist < FAN.close || e.cd < -FAN.wait)) { e.state = 'windup'; e.t = d.windup; e.facing = face; e.bolting = false; ev.push({ type: 'windup', id: e.id }); break; }
      const at = pet ? pet.pos : p.pos, spot = (a: number, r: number) => ({ x: at.x + Math.sin(a) * r, z: at.z + Math.cos(a) * r });
      let goal = e.token ? (near ? e.pos : at) : spot(mine, hold);
      if (round) { const to = spot(mine + round, e.token ? Math.max(hold * 0.85, Math.min(dist, hold - 0.05)) : hold), z = zone(s.worldSeed); if (standable(z, to) || !standable(z, e.pos)) goal = to; }
      const g = sub(goal, e.pos), gl = len(g);
      const sp = hunt && dist > touch + 1 ? hunt : d.speed * pace * (e.token ? (near ? FAN.pace : 1) : 0.55);
      if (gl > (round ? 0.06 : 0.15)) { const m = Math.min(sp * TICK, gl); e.pos = { x: e.pos.x + g.x / gl * m, z: e.pos.z + g.z / gl * m }; }
      e.facing = turnTo(e.facing, face, 8 * TICK);
      break;
    }
    case 'windup':
      // Begun in reach, it lands: it keeps up with you, and the hit table alone says whether you dodge it (Steve 2026-12-27).
      runOn(s, e, to, dist - touch); if (!s.diablo || !strikes(e) && !(e.move !== undefined && movesFor(e)?.[e.move]?.kind === 'charge')) e.facing = turnTo(e.facing, face, 6 * TICK); // (Diablo mode: a blow or charge goes where it was aimed as it began)
      if (e.t <= 0) {
        if (!s.diablo && strikes(e) && outOfReach(s, e, dist - touch)) { e.state = 'chase'; e.cd = 0; e.move = undefined; e.castT = 0; break; } // (left behind, slowed or held: no blow to make)
        e.state = 'strike'; e.t = d.active; if (e.move !== undefined) landMove(s, e, ev); else enemyStrike(s, e, ev);
      }
      break;
    case 'strike': if (e.move !== undefined && rushing(s, e, to, dist - touch, ev)) break; if (e.t <= 0) { e.state = 'recover'; e.t = d.recover * bossRest(s, e); } break;
    case 'recover': if (hunted(s, e)) runOn(s, e, to, dist - touch); if (e.t <= 0) { e.state = 'chase'; let r: number; [r, s.seed] = rand(s.seed); e.cd = (Math.max(0.3, d.cooldown - (e.castT ? e.castT - d.windup : 0)) + r * 0.5) * bossRest(s, e); e.castT = 0; e.move = undefined; } break; // (a spell's longer cast comes off its cooldown)
  }
}

/** Whether one waiting at its camp notices you, `dist` m off: in a dungeon from further off, if there's nothing between. */
function notices(s: State, e: Enemy, dist: number): boolean {
  if (SWIMS.includes(e.type) && beyond(s, e)) return false;
  const k = s.cls === 'rogue' ? STEALTH : 1;
  if (dist < CAMP.aggro * k) return true;
  return dist < RIFT.notice * k && (s.tick + e.id) % 10 === 0 && !isBoss(e.type) && isRift(hereKind(s)) && clearRun(s, e.pos, s.player.pos);
}
/** How fast one after you runs you down (HUNT), m/s: 0 when it goes at its own pace. */
const hunted = (s: State, e: Enemy) => (s.player.ran ?? 0) > HUNT.after && !e.onPet && ENEMIES[e.type].speed > 0 && isRift(hereKind(s))
  ? PLAYER.speed * Math.max(1, mods(s).move) * HUNT.speed * (e.slow > 0 ? SLOWED : 1) : 0;
/** At your back and you're running from it: auto attack stops till you turn (WoW's, you hit what you face). */
const fleeing = (s: State, e: Enemy) => hunted(s, e) > 0 && Math.abs(wrap(angleOf(sub(e.pos, s.player.pos)) - angleOf(s.player.vel))) > Math.PI / 2;
/** Winding up a blow of its own hand (not a shot, a spell or an area move). */
const strikes = (e: Enemy) => e.move !== undefined ? movesFor(e)?.[e.move]?.kind === 'blow' : !e.bolting && !(ENEMIES[e.type].ranged && !e.lockT);
/** Too far off for the blow it began, `gap` m from its edge to yours: only by a leap, or with it slowed or rooted. */
const outOfReach = (s: State, e: Enemy, gap: number) => gap > ENEMIES[e.type].reach + (hunted(s, e) ? HUNT.leeway : LEEWAY);
/** How many of a dungeon's mobs are at you beyond what you'd ever meet in a fair fight (HUNT.crowd). */
const mobbed = (s: State) => isRift(hereKind(s)) ? Math.max(0, s.enemies.filter(e => alive(e) && !e.onPet && !['idle', 'home', 'spawn', 'lying'].includes(e.state)).length - HUNT.crowd) : 0;
/** Mid-blow and you're moving off: it keeps up, near enough to land it; if you're running from it (HUNT), at your very heels. */
function runOn(s: State, e: Enemy, to: Vec, gap: number): boolean {
  const d = ENEMIES[e.type], h = hunted(s, e), l = len(to);
  if (s.diablo || !strikes(e) || !d.speed || l < 0.01) return false; // (Diablo mode: it stands to strike, and you step out of it)
  const v = h || Math.max(d.speed, PLAYER.speed * Math.max(1, mods(s).move)) * (e.slow > 0 ? SLOWED : 1);
  const m = Math.min(v * TICK, Math.max(0, gap - (h ? 0.2 : Math.max(0.2, d.reach * 0.8 - 0.4))));
  if (!m) return false;
  e.pos = { x: e.pos.x + to.x / l * m, z: e.pos.z + to.z / l * m };
  return true;
}
/** A dungeon's mob keeping after you: in plain sight straight at you, else by the last of your trail it can see (`via`). True
 *  once it's had neither for HUNT.lost s. (Looked for five times a second, each in its own turn.) */
function track(s: State, e: Enemy, dist: number): boolean {
  if ((s.tick + e.id) % 12) return false;
  e.via = undefined;
  if (e.onPet || dist < 3 || clearRun(s, e.pos, s.player.pos)) { e.lostT = 0; return false; }
  const t = s.trail ?? [];
  for (let k = t.length - 1; k >= 0; k--) if (Math.hypot(t[k].x - e.pos.x, t[k].z - e.pos.z) < HUNT.sight && clearRun(s, e.pos, t[k])) { e.via = { ...t[k] }; e.lostT = 0; return false; }
  return (e.lostT = (e.lostT ?? 0) + 12 * TICK) > HUNT.lost;
}

/** How hard a mob hits beside others of its kind: a rare elite, a named villain, a guardian enraged; one of the opening's swarm
 *  hardly at all. */
const might = (e: Enemy) => e.foe ? (e.blow ?? 1) * (e.raging ? enrageOf(e) : 1) : e.rare ? RARE.damage * (e.raging ? enrageOf(e) : 1) : e.named ? WANTED.damage * (e.raging ? enrageOf(e) : 1) : e.raging ? enrageOf(e) : e.weak ? Math.min(OPENING.damage, OPENING.blow / ENEMIES[e.type].damage) : 1;
const enrageOf = (e: Enemy) => { const m = movesFor(e)?.find(m => m.kind === 'enrage'); return m?.kind === 'enrage' ? m.hit : 1; };

/** A guardian's signature moves (guardians.ts), between his blows: whether he began one. `gap`: m between his edge and yours
 *  (or your pet's, if it has him: he doesn't charge or shoot at it). */
function guardianMoves(s: State, e: Enemy, gap: number, face: number, pet: boolean, ev: GameEvent[]): boolean {
  const moves = movesFor(e)!, left = e.hp / e.maxHp;
  e.cds ??= moves.map(m => e.lead ? LEADER.first : 'every' in m ? m.every * (m.kind === 'charge' ? 0 : 0.5) : 0); // (the first of each comes sooner than the rest; a charge opens the fight)
  moves.forEach((m, k) => {
    if (m.kind === 'enrage' && !e.raging && left < m.below) { e.raging = true; ev.push({ type: 'move', id: e.id, move: k, at: 'land', pos: { ...e.pos } }); }
    if (m.kind === 'call' && (e.called ?? 0) < m.at.length && left <= m.at[e.called ?? 0]) {
      e.called = (e.called ?? 0) + 1;
      ev.push({ type: 'move', id: e.id, move: k, at: 'land', pos: { ...e.pos } });
      for (let i = 0; i < m.n; i++) callIn(s, e, m.type, face + Math.PI + (i - (m.n - 1) / 2) * 1.2, ev, m.as);
    }
  });
  if (e.cd > 0) return false;
  const can = moves.map((m, k) => 'every' in m && e.cds![k] <= 0 && (m.kind === 'blow' ? gap < m.reach && !e.lockT : m.kind === 'nova' ? gap < m.radius * 0.7
    : m.kind === 'charge' ? !pet && gap > m.from && gap < 16 && clearRun(s, e.pos, s.player.pos)
    : m.kind === 'bolt' ? !pet && !e.lockT && gap < 14 : !e.lockT && (e.foe ? share(neediest(s, e)) : left) < m.below));
  const k = can.reduce((at, ok, k) => ok && (at < 0 || e.cds![k] < e.cds![at]) ? k : at, -1); // (the one that's waited longest, or those listed last never got their turn)
  const m = moves[k];
  if (!m || !('every' in m)) return false;
  e.state = 'windup'; e.move = k; e.t = e.windT = m.time; e.facing = face; e.bolting = false; e.cds[k] = m.every;
  if (m.kind === 'bolt' || m.kind === 'heal' || e.lead) e.castT = m.time; // (a cast bar, to interrupt)
  ev.push({ type: 'windup', id: e.id }, { type: 'move', id: e.id, move: k, at: 'start', pos: { ...e.pos } });
  return true;
}

/** Open ground all the way from `a` to `b`. */
const clearRun = (s: State, a: Vec, b: Vec) => { const z = zone(s.worldSeed), n = Math.ceil(len(sub(b, a))); for (let k = 1; k < n; k++) if (!standable(z, { x: a.x + (b.x - a.x) * k / n, z: a.z + (b.z - a.z) * k / n })) return false; return true; };

/** One of those a boss, a rare elite or a rival calls to his side runs in from behind him, already after you. */
function callIn(s: State, e: Enemy, type: EnemyType, way: number, ev: GameEvent[], as_?: string) {
  const z = zone(s.worldSeed), d = ENEMIES[type], as = Math.max(1, mightOf(e) - 2), hp = Math.round(d.hp * mobScale(as).hp * tough(as, type) * between(TOUGH.aid, hardIn(s)) * HELPER * riftHp(s) * (bossFight(s, e) ? easeOf(s) : 1) * eased(s, as)), id = s.nextId++;
  const at = [6, 4.5, 3, 1.5].map(r => ({ x: e.pos.x + Math.sin(way) * r, z: e.pos.z + Math.cos(way) * r })).find(p => fits(z, p, d.radius)) ?? { ...e.pos };
  s.enemies.push({ id, type, ...(as_ ? { as: as_ } : {}), ...ranked(s, as), camp: e.rival ? e.camp : 0, ...(e.rival ? { owner: e.id } : {}), home: { ...e.home }, pos: { ...at }, knock: { x: 0, z: 0 }, facing: way + Math.PI, hp, maxHp: hp,
    state: 'chase', t: 0, cd: 1, token: false, orbit: id % 2 ? 1 : -1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 });
  ev.push({ type: 'spawn', id });
}

/** A guardian's move lands: the ring round him, the shot let go, the health back; or he's off on his charge. */
function landMove(s: State, e: Enemy, ev: GameEvent[]) {
  const m = movesFor(e)![e.move!], p = s.player;
  if (m.kind === 'charge') { e.t = s.diablo ? DIABLO.lane / RUSH : RUSH_FOR; return; } // (its blow lands as he reaches you: `rushing`)
  ev.push({ type: 'enemySwing', id: e.id }, { type: 'move', id: e.id, move: e.move!, at: 'land', pos: { ...e.pos } });
  if (m.kind === 'heal') { const o = e.foe ? neediest(s, e) : e; o.hp = Math.min(o.maxHp, o.hp + o.maxHp * m.share); if (o !== e) ev.push({ type: 'move', id: o.id, move: e.move!, at: 'land', pos: { ...o.pos } }); }
  if (m.kind === 'bolt') fire(s, { kind: m.shot, mine: false, owner: e.id, from: e.pos, dir: norm(sub(p.pos, e.pos)), speed: m.speed, damage: m.hit * blowOf(s, e) }, ev);
  const pet = petUp(s);
  if (m.kind === 'blow') { if (pet && e.onPet) hurtPet(s, pet, e, m.hit, ev); else if (!sidestepped(s, e, m.reach)) moveHits(s, e, m.hit, ev); }
  if (m.kind !== 'nova') return;
  if (pet && len(sub(pet.pos, e.pos)) <= m.radius + PET_FAMILIES[pet.family].radius) hurtPet(s, pet, e, m.hit, ev);
  if (len(sub(p.pos, e.pos)) <= m.radius + PLAYER.radius) moveHits(s, e, m.hit, ev);
}
/** On his charge: straight at you till he's on you (his blow lands) or out of breath. Whether he's still running. */
function rushing(s: State, e: Enemy, to: Vec, gap: number, ev: GameEvent[]): boolean {
  const m = movesFor(e)![e.move!];
  if (m.kind !== 'charge' || e.t <= 0) return false;
  if (gap < 0.5) {
    ev.push({ type: 'enemySwing', id: e.id }, { type: 'move', id: e.id, move: e.move!, at: 'land', pos: { ...e.pos } });
    moveHits(s, e, m.hit, ev); e.t = 0;
    return false;
  }
  const d = s.diablo ? { x: Math.sin(e.facing), z: Math.cos(e.facing) } : norm(to), step = Math.min(s.diablo ? Infinity : gap, RUSH * TICK * (e.slow > 0 ? SLOWED : 1)); // (Diablo mode: straight on, the way he was facing)
  e.pos = { x: e.pos.x + d.x * step, z: e.pos.z + d.z * step }; if (!s.diablo) e.facing = angleOf(to);
  return true;
}
/** Any of its bosses, or whoever fights beside the last. */
const isBossHere = (s: State, e: Enemy) => bossFight(s, e) || !!s.rift?.on && isBoss(e.type);
/** How long a dungeon's or raid's boss rests between blows beside one elsewhere (RIFT.quick). */
const bossRest = (s: State, e: Enemy) => s.rift?.on && isBoss(e.type) ? RIFT.quick : 1;
/** Whether a boss is fighting you, in a dungeon, a raid or his lair: no health comes back by itself then, as in WoW (his blows come seconds apart, and standing
 *  still between them undid each one: 2026-12-30). */
const bossOn = (s: State) => s.enemies.some(e => isBoss(e.type) && !['dead', 'idle', 'home', 'lying', 'spawn'].includes(e.state));
/** The last boss's fight in a dungeon or raid, him, his escort and whom he calls in: how strong the place has them all (BOSS_EASE). */
const bossFight = (s: State, e: Enemy) => !!s.rift?.on && e.camp === 0 && !e.rival;
const HOME_BY = 3; // (m from its spot that's near enough, when it can't get nearer)
const HELPER = 0.6; // (a called-in helper's health beside its kind's)
const RUSH = 14, RUSH_FOR = 3; // (m/s of a guardian's charge, and the s he keeps it up: long enough to catch you at a run from as far as he starts)
/** Diablo mode: whether you've stepped out of its blow, or out of its great one of `reach` m, by the time it lands. */
const sidestepped = (s: State, e: Enemy, reach?: number) => { if (!s.diablo) return false; const to = sub(s.player.pos, e.pos), g = blowGround(e.type, reach); return len(to) > g.far || Math.abs(wrap(angleOf(to) - e.facing)) > g.half; };
const LEEWAY = 1.5; // (m past its reach a blow already begun still lands)
/** How much harder an ordinary mob hits you (FIELD): never a boss, his helpers or a rival. In a dungeon or raid, as much as it takes
 *  for its blow (`shot`: its shot, SHOT.deep) to be DEEP.blow of what one of its kind lands out in the zones, or DEEP.least where that's more. */
const fieldBlow = (s: State, e: Enemy, shot = false) => {
  if (isBoss(e.type) || e.camp === 0 || e.rival || e.foe) return 1;
  return isRift(hereKind(s)) ? Math.max(DEEP.least, DEEP.blow * outBlow(s, e) / (riftHit(s) * (shot ? SHOT.deep : 1))) : outBlow(s, e);
};
const outBlow = (s: State, e: Enemy) => {
  const own = e.rare ? RARE.damage : e.named ? WANTED.damage : 1; // (theirs is in `might` already)
  return Math.max(1, between(FIELD.blow, mightOf(e)) * Math.min(1, FIELD.like / ENEMIES[e.type].damage) ** FIELD.close * (s.cls === 'druid' && s.style === 'shield' ? FIELD.bear : 1) / own);
};
/** What a mob's blow is worth against you, before your armour. */
export const blowOf = (s: State, e: Enemy, shot = false) => (e.meek ? 1 - e.meek.by : 1) * (s.diablo && common(e) && !e.lead ? between(DIABLO.blow, e.level) : 1) * fieldBlow(s, e, shot) * ENEMIES[e.type].damage * mobScale(mightOf(e)).damage * might(e) * takenFrom(mightOf(e), s.level) * riftHit(s) * (isBoss(e.type) ? raidEase(s, e.camp <= 0) * bossBlow(s) : bossFight(s, e) ? easeOf(s) : 1) * (isBossHere(s, e) ? bossClass(s)?.taken ?? 1 : 1) * (bossFight(s, e) ? BLOW_EASE[s.rift!.id] ?? 1 : 1);
/** A guardian's move on you, for `share` of his blow: dodged or blocked as a shot would be, never parried. */
function moveHits(s: State, e: Enemy, share: number, ev: GameEvent[]) {
  const p = s.player, m = mods(s);
  if (p.invuln > 0 || p.hp <= 0) return;
  const how = defend(s, false, e.level - s.level);
  if (how) answered(s, undefined, ev);
  if (how === 'dodge') { ev.push({ type: 'dodge', id: e.id }); return; }
  const dmg = Math.max(1, borne(s, blowOf(s, e) * share * defence(s, e.level) * m.taken * (how === 'block' ? 1 - m.blockReduce : 1)));
  wear(s, dmg, ev); p.calm = 0;
  if (how !== 'block') p.invuln = PLAYER.hurtInvuln;
  const away = norm(sub(p.pos, e.pos)); p.vel = { x: p.vel.x + away.x * 5, z: p.vel.z + away.z * 5 };
  ev.push(how === 'block' ? { type: 'blocked', id: e.id, damage: dmg } : { type: 'hurt', damage: dmg });
}
/** A mob's blow (`share` of it) on the Hunter's pet: her armour is its armour. */
function hurtPet(s: State, pet: Pet, e: Enemy, share: number, ev: GameEvent[]) {
  const f = PET_FAMILIES[pet.family]; pet.calm = 0;
  if (f.does?.dodges && rnd(s) < f.does.dodges) return;
  const dmg = Math.max(1, Math.round(blowOf(s, e) / fieldBlow(s, e) * share * defence(s, e.level) * f.taken));
  pet.hp -= dmg;
  ev.push({ type: 'petHurt', damage: dmg, by: e.id });
  if (f.does?.spikes) damageEnemy(s, e, dmg * f.does.spikes, norm(sub(e.pos, pet.pos)), 0, false, 'thorns', 0, ev);
  if (pet.hp <= 0) petDown(s, pet, ev);
}

function enemyStrike(s: State, e: Enemy, ev: GameEvent[]) {
  const d = ENEMIES[e.type], p = s.player;
  ev.push({ type: 'enemySwing', id: e.id });
  // Attacked: auto attack turns on at the attacker, if it wasn't already on.
  if (!p.auto && s.phase === 'fight') { p.auto = true; p.target = e.id; ev.push({ type: 'autoOn', target: e.id }); }
  const shot = (e.lockT ? undefined : d.ranged) ?? (e.bolting ? d.bolt : undefined); // (locked out of its spells: a blow)
  // At the Hunter's pet: its blow lands on the pet (no dodge, parry or block: her armour is its armour).
  const pet = e.onPet ? petUp(s) : null;
  if (pet && !shot) {
    hurtPet(s, pet, e, 1, ev);
    return;
  }
  if (shot) {
    // (It follows you: updateShots.)
    e.bolting = false;
    fire(s, { kind: e.type === 'wyrmkin' ? FLIGHT_BOLT[flightOf(zone(s.worldSeed).kind)] : shot.shot, mine: false, owner: e.id, from: e.pos, dir: norm(sub(p.pos, e.pos)), speed: shot.speed, damage: blowOf(s, e, true) * (isRift(hereKind(s)) && !isBoss(e.type) ? SHOT.deep : 1) }, ev);
    return;
  }
  if (p.invuln > 0 || sidestepped(s, e)) return;
  const m = mods(s), hit = blowOf(s, e) * defence(s, e.level); // (harder from higher-level mobs; armour and damage reduction take some off)
  // Your hit table: dodge, parry, block (with a shield), or it lands. A parry knocks it off balance for a moment.
  const behind = len(p.vel) > 1.5 && Math.abs(wrap(angleOf(sub(e.pos, p.pos)) - p.facing)) > Math.PI / 2; // (running from it: WoW's, no parrying or blocking what's behind you)
  const how = defend(s, true, e.level - s.level, behind);
  if (how) answered(s, e, ev);
  if (how === 'dodge') { ev.push({ type: 'dodge', id: e.id }); return; }
  if (how === 'parry') {
    p.facing = angleOf(sub(e.pos, p.pos));
    if (alive(e)) { e.state = 'staggered'; e.t = PARRY.stagger; e.token = false; }
    ev.push({ type: 'parry', id: e.id, pos: { ...e.pos } });
    return;
  }
  if (how === 'block') {
    p.facing = angleOf(sub(e.pos, p.pos));
    const dmg = borne(s, hit * (1 - m.blockReduce) * m.taken);
    wear(s, dmg, ev); p.calm = 0;
    // Spiked Shield: blocked hits hurt the attacker.
    if (m.thorns) damageEnemy(s, e, m.thorns, norm(sub(e.pos, p.pos)), 1, false, 'thorns', 0, ev);
    const away = norm(sub(p.pos, e.pos)), push = d.poise ? 4 : 1.5;
    p.vel = { x: p.vel.x + away.x * push, z: p.vel.z + away.z * push };
    ev.push({ type: 'blocked', id: e.id, damage: dmg });
    return;
  }
  // A crushing blow, from one three or more levels above you (Classic WoW's): half as hard again.
  const crush = crushing(e.level - s.level) > 0 && rnd(s) < crushing(e.level - s.level);
  const dmg = borne(s, hit * m.taken * (crush ? LEVEL_GAP.crushMult : 1));
  const through = wear(s, dmg, ev);
  p.invuln = PLAYER.hurtInvuln; p.calm = 0;
  if (behind && !s.diablo && through > 0 && rnd(s) < dazeChance(s.level, e.level)) { p.dazeT = DAZE.time; ev.push({ type: 'dazed' }); } // (none if a shield took it all, as WoW)
  const away = norm(sub(p.pos, e.pos)), push = d.poise ? 6 : 2;
  p.vel = { x: p.vel.x + away.x * push, z: p.vel.z + away.z * push };
  if (m.spikes && alive(e)) damageEnemy(s, e, m.unit * m.spikes, norm(sub(e.pos, p.pos)), 1, false, 'thorns', 0, ev);
  ev.push({ type: 'hurt', damage: dmg, ...(crush ? { crush: true as const } : {}) });
}

/** How likely a blow from behind is to daze you as you run (DAZE). */
export const dazeChance = (level: number, its: number) => level < DAZE.from ? 0 : Math.max(0, Math.min(DAZE.most, DAZE.chance + DAZE.per * (its - level))) * Math.min(1, level / DAZE.full);

/** Your hit table against an enemy's blow (a shot can't be parried): dodge, parry, block, or null (it lands). */
function defend(s: State, melee: boolean, gap: number, behind = false): 'dodge' | 'parry' | 'block' | null {
  const m = mods(s), r = rnd(s), less = LEVEL_GAP.avoidPer * Math.max(0, gap); // (a little less against one above you)
  const dodge = Math.max(0, m.dodge - less), parry = Math.max(0, m.parry - less), block = m.blockChance > 0 ? Math.max(0, m.blockChance - less) : 0;
  if (r < dodge) {
    if (s.cls === 'rogue' && s.level >= IDENTITY.close.level) heals(s, s.player.maxHp * IDENTITY.close.slip);
    return 'dodge';
  }
  if (behind) return null;
  if (melee && r < dodge + parry) return 'parry';
  if (r < dodge + (melee ? parry : 0) + block) return 'block';
  return null;
}

/** Whether it's this one's turn to cast or shoot: in a dungeon or raid only SHOOTERS do at once (a boss, and those on the pet, whenever they like). */
function mayShoot(s: State, e: Enemy): boolean {
  if (isBoss(e.type) || e.onPet || !isRift(hereKind(s))) return true;
  return s.enemies.filter(o => (o.state === 'windup' || o.state === 'strike') && ENEMIES[o.type].ranged && !isBoss(o.type) && !o.onPet && alive(o)).length < SHOOTERS + mobbed(s) / HUNT.shooter;
}

/** The nearest few enemies get to attack; the rest wait. Anyone mid-swing keeps their turn. */
function assignTokens(s: State) {
  const p = s.player;
  const ready = s.enemies.filter(e => alive(e) && e.state !== 'spawn' && e.state !== 'lying');
  // (Those fighting the Hunter's pet all go at it, and take none of the turns at you.)
  const mine = ready.filter(e => !e.onPet);
  const keep = mine.filter(e => e.token && (e.state === 'windup' || e.state === 'strike' || e.state === 'recover'));
  const rest = mine.filter(e => !keep.includes(e) && e.state === 'chase' && (!ENEMIES[e.type].ranged || !!e.lockT)) // (a caster locked out of its spells: in melee)
    .sort((a, b) => len(sub(a.pos, p.pos)) - len(sub(b.pos, p.pos)));
  for (const e of ready) e.token = keep.includes(e) || !!e.onPet;
  for (const e of rest.slice(0, Math.max(0, ATTACKERS + Math.floor(mobbed(s) / HUNT.attacker) - keep.length))) e.token = true;
}

/** How far off one stands to fight, middle to middle, `touch` being where they'd meet: a caster at its range, one waiting its turn behind the rest. */
const holdOf = (e: Enemy, touch: number) => { const d = ENEMIES[e.type]; return d.ranged && !e.lockT ? d.ranged.range : e.token ? Math.max(touch, d.reach * 0.75 + touch - 0.4) : CIRCLE_DIST + d.radius * 2; };
/** Each one's place round you, or round your pet if it's after that, where there's more than one (fan.ts): those at you, those waiting
 *  their turn and those shooting each make a ring of their own. */
function fanned(s: State): Map<number, number> {
  const rings = new Map<string, Fanned[]>(), pet = petUp(s), all = new Map<number, number>();
  if (s.phase !== 'fight') return all;
  for (const e of s.enemies) {
    if (!alive(e) || ['idle', 'home', 'spawn', 'lying'].includes(e.state)) continue;
    const d = ENEMIES[e.type], on = e.onPet && pet, at = on ? pet.pos : s.player.pos, hold = holdOf(e, d.radius + (on ? PET_FAMILIES[pet.family].radius : PLAYER.radius));
    if (len(sub(e.pos, at)) > hold + FAN.near) continue;
    const ring = `${on ? 'pet' : 'you'} ${d.ranged && !e.lockT ? 'far' : e.token ? 'near' : 'wait'}`;
    rings.set(ring, [...(rings.get(ring) ?? []), { id: e.id, pos: e.pos, radius: d.radius, hold, still: e.state !== 'chase' || isBoss(e.type) || !d.speed }]);
  }
  for (const [ring, g] of rings) if (g.length > 1) for (const [id, a] of fanOut(ring.startsWith('pet') ? pet!.pos : s.player.pos, g)) all.set(id, a);
  return all;
}

/** Nobody overlaps: enemies push each other apart, and the player shoves them. */
function separate(s: State) {
  const bodies = s.enemies.filter(e => alive(e) && e.state !== 'spawn' && e.state !== 'lying');
  const radii = bodies.map(e => ENEMIES[e.type].radius);
  for (let i = 0; i < bodies.length; i++) {
    const a = bodies[i], ra = radii[i];
    for (let j = i + 1; j < bodies.length; j++) {
      const b = bodies[j], min = ra + radii[j];
      if (Math.abs(b.pos.x - a.pos.x) >= min || Math.abs(b.pos.z - a.pos.z) >= min) continue; // (nowhere near: nearly all of them, a few thousand pairs a tick in a big fight)
      const d = sub(b.pos, a.pos), dist = len(d) || 0.01;
      if (dist < min) {
        // (Something rooted doesn't budge: the other takes the whole push.)
        // (Running you down they barely jostle: those keeping their distance would wall off the rest.)
        const ka = ENEMIES[a.type].rooted ? 0 : ENEMIES[b.type].rooted ? 1 : 0.5, push = (min - dist) * (hunted(s, a) && a.state === 'chase' && b.state === 'chase' ? HUNT.jostle : 1);
        a.pos.x -= d.x / dist * push * ka; a.pos.z -= d.z / dist * push * ka; b.pos.x += d.x / dist * push * (1 - ka); b.pos.z += d.z / dist * push * (1 - ka);
      }
    }
    const p = s.player, d = sub(a.pos, p.pos), dist = len(d) || 0.01, min = ra + PLAYER.radius;
    if (dist < min && p.action.kind !== 'charge' && s.phase !== 'ghost') { // (a ghost passes through)
      const push = min - dist, k = ENEMIES[a.type].rooted ? 0 : 0.75;
      a.pos.x += d.x / dist * push * k; a.pos.z += d.z / dist * push * k;
      p.pos.x -= d.x / dist * push * (1 - k); p.pos.z -= d.z / dist * push * (1 - k);
    }
  }
}

// ----------------------------------------------------------------------------------------------------------------- camps

/** Wake camps you come near (their enemies rise from the ground), put untouched ones back to sleep when you leave,
 *  notice when one is cleared, and bring cleared ones back after a while once you're out of sight. */
/** The dead that lie in the ground (bones, the rotting and the gnawing) till you come close. */
const RISEN: EnemyType[] = ['minion', 'skelmage', 'brute', 'zombie', 'ghoul'];
/** A zone's camps by id (looked up every tick: a zone of lone wanderers has a couple of hundred). */
const campIndex = new WeakMap<Zone, Map<number, CampDef>>();
export function campsOf(z: Zone) {
  let m = campIndex.get(z);
  if (!m) { m = new Map(z.camps.map(c => [c.id, c])); campIndex.set(z, m); }
  return m;
}
/** A zone's rare elites (ZONE_RARES: WoW's own, each in its own zone), each with the camps it may stand in: those of its
 *  kind, never a boss's lair. */
const rareIndex = new WeakMap<Zone, { rare: ZoneRare; camps: CampDef[] }[]>();
function raresOf(z: Zone) {
  let got = rareIndex.get(z);
  if (!got) rareIndex.set(z, got = (ZONE_RARES[z.kind] ?? []).map(rare => ({ rare, camps: z.camps.filter(c => rare.at ? c.rare && c.who === rare.name : !c.boss && !c.who && c.enemies.includes(rare.of)) })).filter(r => r.camps.length));
  return got;
}
/** The dice for a rare: from numbers of its own (the world's seed, `gen`), so the run's own come out as they would. */
function rareDice(seed: number, gen: number) {
  let sd = (Math.imul(seed, 31) ^ Math.imul(gen + 1, 0x85ebca6b)) | 0, up: number, who: number, where: number;
  [, sd] = rand(sd); [up, sd] = rand(sd); [who, sd] = rand(sd); [where, sd] = rand(sd);
  return { up, who, where };
}
const standsIn = (c: CampDef, rare: ZoneRare): CampState['rare'] => ({ slot: c.enemies.indexOf(rare.of), name: rare.name });
/** Which of a rare's camps he can stand in now: asleep, and his own place in it not one just killed. */
const freeFor = (s: State, { rare, camps }: { rare: ZoneRare; camps: CampDef[] }) => { const by = new Map(s.camps.map(c => [c.id, c])); return camps.flatMap(def => {
  const c = by.get(def.id);
  const k = def.enemies.indexOf(rare.of);
  return c?.status === 'dormant' && !c.swarm && c.down?.[k] === undefined && !(s.rift?.on && s.rift.slain?.[def.id]?.[k]) ? [{ def, c }] : [];
}); };
/** A zone's rare elite (Steve 2026-12-24: "Have max 1 per zone at once"; "only generate ones that haven't been got before"):
 *  whether there's one, and who, settled as you come. One who's up stays till he's slain, however long that is and wherever you go
 *  (Steve 2026-12-28); with none, it's settled again after RARE.hold, at once if you're there. If nothing else was left to do
 *  there as you came in (`raresOwed`) there's always one, the next out RARE.next s after the last is slain (Steve 2026-12-30); in a dungeon or raid, one till it's reset. */
function updateRare(s: State, z: Zone) {
  const all = raresOf(z), last = s.rares?.[z.kind];
  if (!all.length || s.rift?.on && s.rift.rare || s.camps.some(c => c.rare) || rareStill(s, z)) return;
  if (rareHeld(s, RARE.next, last)) return;
  const owed = raresOwed(s, all);
  if (!owed && rareHeld(s, RARE.hold, last)) return;
  const now: RareRoll = { tick: s.tick }, { up, who, where } = rareDice(s.worldSeed ^ s.seed, s.tick);
  (s.rares ??= {})[z.kind] = now;
  if (!owed && up >= RARE.up) return;
  // (One not yet slain by any of the player's characters, while there is one; in a camp asleep and whole.)
  const left = all.filter(r => !raresGot[r.rare.name]);
  const pool = (left.length ? left : all).map(r => ({ rare: r.rare, free: freeFor(s, r) })).filter(r => r.free.length);
  if (!pool.length) return;
  const { rare, free } = pool[Math.floor(who * pool.length)];
  const { def, c } = free[Math.floor(where * free.length)];
  c.rare = standsIn(def, rare); now.up = { camp: def.id, name: rare.name };
}
/** Whether rare elites are all that's left to do in a zone or dungeon (Steve 2026-12-28: "have 1 remaining one spawn with 100% chance each
 *  visit"): some never slain, and the rest done. */
const raresOwed = (s: State, all: { rare: ZoneRare }[]) => s.hunt === 'rares' && !all.every(r => raresGot[r.rare.name]);
/** What there is to hunt in a zone or dungeon as you come in: its villains, all else done, then its rares. Never begun by what's done while you're
 *  there (Steve 2026-12-30: "so after a quest or final boss is defeated it feels like the end of the zone"). */
const huntOf = (s: State, z: Zone): State['hunt'] => restDone(s, z) ? 'rares' : bossDone(s, z) ? 'villains' : undefined;
/** Whether everything in a zone or dungeon but its rares is done: its bosses slain, its places found and its named villains slain (they count
 *  from 2026-12-30). Companions, mounts and sets are for farming, so never counted. */
function restDone(s: State, z: Zone) {
  return villainsIn(z.kind, sideOf(s.townSeed)).every(v => villainsGot[v.name]) && bossDone(s, z);
}
/** Whether its bosses are slain and its places found. */
function bossDone(s: State, z: Zone) {
  if (!slain || !allFound(s, z)) return false;
  const bosses: readonly string[] = isRift(z.kind) ? mapOf(z.kind)?.bosses?.map(b => b[0]).filter(b => metBy(b, sideOf(s.townSeed))) ?? [guardianIn(z.kind)!] : zoneQuests(s, z.kind).filter(q => q.kind === 'boss').map(q => q.from[0]);
  return bosses.every(b => slain![b]);
}
/** Whether a zone's rare elite was settled less than `secs` ago. */
const rareHeld = (s: State, secs: number, r?: RareRoll) => !!r && s.tick >= r.tick && s.tick - r.tick < secs / TICK;
/** The zone's named villains put on the maps the same way (Steve 2026-12-30: "Same way as rares"): each once you've been near him, or, on their hunt
 *  (`huntOf`), all of those left. */
function spotVillains(s: State, ev: GameEvent[]) {
  if (s.tick % 15) return;
  const p = s.player.pos, left = villainSpots(s).filter(v => !villainsGot[v.name]), un = left.filter(v => !s.met?.includes(v.name));
  const by = (v: { x: number; z: number }) => Math.hypot(v.x - p.x, v.z - p.z) <= RARE.near;
  for (const v of left) if (by(v) && !s.told?.includes(v.name)) { s.told = [...s.told ?? [], v.name]; ev.push({ type: 'nearby', who: 'villain', name: v.name }); }
  if (!un.length) return;
  const now = un.filter(v => s.hunt || by(v)).map(v => v.name);
  if (s.hunt && now.length) ev.push({ type: 'marked', villains: now.length });
  if (now.length) s.met = [...s.met ?? [], ...now];
}
/** Where each named villain of the zone you're in stands. */
const villainSpots = (s: State) => zone(s.worldSeed).camps.filter(c => c.who && !c.rare).map(c => ({ name: c.who!, ...(s.enemies.find(e => e.camp === c.id && e.named && alive(e))?.pos ?? { x: c.x, z: c.z }) }));
/** Those on the maps: found (spotVillains) and never slain (`got`: those slain). */
export const villainsSeen = (s: State, got: Record<string, number> = {}) => s.met ? villainSpots(s).filter(v => s.met!.includes(v.name) && !got[v.name]) : [];
/** The zone's rare elite put on the maps (Steve 2026-12-30: "Hidden first, then a hunt"): once you've been near him, or, with all else there
 *  done, as soon as he's out. He stays on them till he's slain. */
function spotRare(s: State, z: Zone, ev: GameEvent[]) {
  const up = s.rares?.[z.kind]?.up, at = up && !(up.seen && up.near) && rareAt(s);
  if (!at) return;
  const near = Math.hypot(at.x - s.player.pos.x, at.z - s.player.pos.z) <= RARE.near;
  if (near) { up.near = true; ev.push({ type: 'nearby', who: 'rare', name: up.name }); }
  if (up.seen || !near && !(s.tick % 30 === 0 && s.hunt === 'rares')) return;
  up.seen = true; ev.push({ type: 'rare', name: up.name });
}
/** The zone's rare elite you left standing put back (Steve 2026-12-28: "Ensure if a rare elite spawns it remains there until the player
 *  slays it"): in his own camp, or another of his if that's gone or cleared. Whether there's one still to be slain. */
function rareStill(s: State, z: Zone) {
  const up = s.rares?.[z.kind]?.up, r = up && raresOf(z).find(r => r.rare.name === up.name);
  if (!r) return false;
  const free = freeFor(s, r), at = free.find(f => f.def.id === up.camp) ?? free[0];
  if (at) { at.c.rare = standsIn(at.def, r.rare); up.camp = at.def.id; }
  return true;
}
/** A world saved when a zone could hold several: only the first is left. */
function oneRare(s: State) {
  const up = s.camps.filter(c => c.rare);
  if (!s.rares && up.length) s.rares = { [hereKind(s)]: { tick: s.tick, up: { camp: up[0].id, name: up[0].rare!.name } } };
  for (const c of up.slice(1)) {
    delete c.rare;
    if (s.enemies.some(e => e.camp === c.id && e.rare && alive(e))) { s.enemies = s.enemies.filter(e => e.camp !== c.id || lootable(e)); c.status = 'dormant'; }
  }
}
/** The rare elite alive in the zone you're in, and where (himself, or his camp till it wakes): not one of a camp still on its way back. */
export function rareAt(s: State): { name: string; x: number; z: number } | null {
  const c = s.camps.find(c => c.rare);
  if (!c?.rare || c.status === 'cleared' || c.down?.[c.rare.slot] !== undefined) return null;
  const z = zone(s.worldSeed), def = campsOf(z).get(c.id);
  const at = s.enemies.find(e => e.camp === c.id && e.rare && alive(e))?.pos ?? (def && campAt(s, z, c, def));
  return at ? { name: c.rare.name, x: at.x, z: at.z } : null;
}
/** Him, if he's on the maps (spotRare). */
export const rareSeen = (s: State) => s.rares?.[hereKind(s)]?.up?.seen ? rareAt(s) : null;
/** A saved world whose camps aren't this zone's as it's laid out now (an older build's layout; Steve 2026-12-21, a saved
 *  world that wouldn't load): its camps started afresh, their mobs gone, the rest of the world as it was. */
export function fitCamps(s: State) {
  oneRare(s);
  const z = zone(s.worldSeed), defs = campsOf(z);
  if (s.camps.length === z.camps.length && s.camps.every(c => defs.has(c.id))) return false;
  const kept = new Map(s.camps.map(c => [c.id, c]));
  s.camps = freshCamps(z).map(c => (kept.has(c.id) ? kept.get(c.id)! : c)); stillSlain(s, z);
  s.enemies = s.enemies.filter(e => !e.camp || defs.has(e.camp));
  return true;
}
/** A zone's camps as you arrive: all asleep, but the packs a dungeon does without (sparePacks). */
const freshCamps = (z: Zone): CampState[] => { const spare = isRift(z.kind) ? sparePacks(z) : null; return z.camps.map(c => spare?.has(c.id) ? { id: c.id, status: 'cleared', timer: RIFT.gone } : { id: c.id, status: 'dormant', timer: 0 }); };
/** One of a camp's enemies (its `k`th) on its spot: as the camp wakes out of sight (simply standing there, or lying in
 *  the ground), or `rising` back up in sight once its time is up (CAMP.respawn). */
function spawnSlot(s: State, c: CampState, def: CampDef, k: number, ev: GameEvent[], lying: boolean, rising = false) {
  // (Last Stand: each slot is a pack of ARPG.pack, the rest about the first; never a boss, a beast that leaves you be, or a rare.)
  // (Only those of the pack not standing already: one of it killed comes back alone.)
  const n = c.rare?.slot === k ? 1 : standing(def, k, s.level, isRift(hereKind(s)), s.diablo ? DIABLO.pack : 1), up = s.enemies.filter(e => e.camp === c.id && e.slot === k && alive(e)).length;
  // (In a dungeon or raid, those of the pack you've killed stay dead though the rest slept and woke again.)
  const dead = s.rift?.on ? Math.max(0, s.rift.slain?.[c.id]?.[k] ?? 0) : 0, have = Math.min(up + dead, n - (up ? 0 : 1));
  // (Mixed packs, PACK_MIX: the first stands as the camp has it; the rest as any of its variants, or now and then all as
  // the first. A whole pack mixed has one of another kind at least; one coming back alone is any of them.)
  const rare = c.rare?.slot === k ? rareNamed(c.rare.name) : undefined, head = rare ? rareType(rare) : def.enemies[k], pool = mixOf(zone(s.worldSeed), head).filter(t => !c.swarm || t === head || !ENEMIES[t].ranged);
  let same = pool.length < 2, r: number;
  if (!same && have === 0) { [r, s.seed] = rand(s.seed); same = r < PACK_MIX.same; }
  const kinds: EnemyType[] = [];
  for (let i = have; i < n; i++) {
    if (!i || same) { kinds.push(head); continue; }
    [r, s.seed] = rand(s.seed); kinds.push(pool[Math.floor(r * pool.length)]);
  }
  if (have === 0 && !same && kinds.length > 1 && kinds.every(t => t === head)) kinds[kinds.length - 1] = pool.find(t => t !== head)!;
  kinds.forEach((t, j) => spawnOne(s, c, def, k, ev, lying, rising, have + j, t));
  // Now and then a whole pack comes with a leader (LEADER), in the dungeons and raids alone: an open zone's only elites are
  // its rares and its quests' named bosses (Steve 2026-12-24).
  const deep = isRift(hereKind(s));
  if ((deep || s.diablo) && have === 0 && n >= 2 && grows(def.enemies[k]) && s.level >= LEADER.level && !c.swarm) {
    [r, s.seed] = rand(s.seed);
    const e = s.enemies[s.enemies.length - n];
    if (r < (deep ? LEADER.chance : DIABLO.elite.chance) && !e.rare && !ENEMIES[e.type].rooted) { e.lead = true; e.hp = e.maxHp = Math.round(e.maxHp * LEADER.hp * (s.diablo ? DIABLO.elite.hp : 1)); }
  }
}
/** The kinds a pack headed by `t` may hold in this zone (VARIANTS found among its camps; a lead heads only). */
const mixIndex = new WeakMap<Zone, Map<EnemyType, EnemyType[]>>();
export function mixOf(z: Zone, t: EnemyType): EnemyType[] {
  let m = mixIndex.get(z);
  if (!m) mixIndex.set(z, (m = new Map()));
  let got = m.get(t);
  if (!got) {
    const row = VARIANTS.find(v => v.kinds.includes(t) || v.lead?.includes(t));
    const here = new Set(z.camps.flatMap(c => (c.who ? [] : c.enemies)));
    got = row ? row.kinds.filter(o => here.has(o)) : [t];
    if (!got.length) got = [t];
    m.set(t, got);
  }
  return got;
}
/** Whether a kind's packs grow with you: not a boss's or a beast's that leaves you be (alone), nor the heavies' (but for
 *  one who only leads lesser kinds). */
const grows = (t: EnemyType) => !isBoss(t) && !PASSIVE.includes(t) && (!ENEMIES[t].poise || VARIANTS.some(v => v.lead?.includes(t)));
/** How many stand in a camp's slot of this kind: out in the zones as WoW's, beasts and the heavies alone, folk in twos and
 *  threes (`lives`, ARPG.out and .crowd); in a dungeon or raid (`deep`) a pack by your level (ARPG.pack), the heavies two.
 *  A boss, a beast that leaves you be or one of ALONE, always by itself. */
export const packSize = (t: EnemyType, level: number, deep = false) => isBoss(t) || PASSIVE.includes(t) || ALONE.includes(t) ? 1
  : deep ? grows(t) ? ARPG.pack.filter(([l]) => level >= l).at(-1)![1] : ARPG.out
  : !grows(t) || lives(t) === 'alone' ? 1 : lives(t) === 'crowd' ? ARPG.crowd : ARPG.out;
/** How many stand in a camp's `k`th slot, `times` over: in Diablo mode the whole camp is DIABLO.pack, shared out among its slots (Steve 2026-12-31: "Increase group size to 20");
 *  a boss's own guards `many` times as many (4: how every pack was in the mode's first build). */
function standing(def: CampDef, k: number, level: number, deep: boolean, times: number) {
  const t = def.enemies[k], n = def.who ? 1 : packSize(t, level, deep); if (def.who || isBoss(t) || times === 1) return n;
  if (times !== DIABLO.pack || def.enemies.some(o => isBoss(o))) return n * DIABLO.many;
  const slots = def.enemies.length; return Math.floor(times / slots) + (k < times % slots ? 1 : 0);
}
/** An ordinary mob's toughness here (TOUGH), one of `n` out in the zones: in a dungeon or raid never under DEEP.hp of what it is there. */
const toughHere = (s: State, t: EnemyType, level: number, n = 1) => {
  const out = n > 2 ? TOUGH.three : n > 1 ? TOUGH.pair : 1;
  return tough(level, t) * eased(s, level) * (isRift(hereKind(s)) ? Math.max(between(TOUGH.deep, hardIn(s)), DEEP.hp * out / riftHp(s)) : out);
};
/** An ordinary mob's health here, of `level`. */
export const mobHp = (s: State, t: EnemyType, level: number) => ENEMIES[t].hp * mobScale(level).hp * toughHere(s, t, level, packSize(t, s.level)) * riftHp(s);
function spawnOne(s: State, c: CampState, def: CampDef, k: number, ev: GameEvent[], lying: boolean, rising: boolean, i: number, type = def.enemies[k]) {
  const a = (k / def.enemies.length) * Math.PI * 2 + 0.4 + i * 2.1;
  let r: number; [r, s.seed] = rand(s.seed);
  const ring = isBoss(type) || def.area !== undefined || def.who ? (i ? 1.6 + r + Math.floor((i - 1) / 3) * 1.3 : 0) : 2.4 + r * 1.2 + i * 1.3; // (a lone wanderer stands on its own spot, its pack about it, three to a ring)
  const home = { x: def.x + Math.sin(a) * ring, z: def.z + Math.cos(a) * ring };
  // (Not in the rock, the woods or a tent: round the ring to the first clear spot.)
  if (i && s.diablo) { // (a crowd close about its first, each a little further out round him than the last)
    const b = (k / def.enemies.length) * Math.PI * 2 + 0.4, far = def.area !== undefined ? 0 : 3, out = Math.max(1, ENEMIES[type].radius * 1.7) * Math.sqrt(i) * (0.9 + r * 0.25), w = i * 2.4 + k;
    home.x = def.x + Math.sin(b) * far + Math.sin(w) * out; home.z = def.z + Math.cos(b) * far + Math.cos(w) * out;
  }
  if (i) { const z = zone(s.worldSeed); for (let j = 1; j < 9 && !standable(z, home); j++) { home.x = def.x + Math.sin(a + j * 0.7) * ring; home.z = def.z + Math.cos(a + j * 0.7) * ring; } if (!standable(z, home)) collide(s.worldSeed, home, ENEMIES[type].radius); }
  if (!isBoss(type)) collide(s.worldSeed, home, Math.min(0.5, ENEMIES[type].radius)); // (nor inside the mountains round the zone's edge, where no one can follow)
  const d = ENEMIES[type], as = isBoss(type) ? bossLevel(questLevelOf(s)) : campLevel(baseOf(s), s.bounty ? 0 : def.tier, !!d.poise), full = Math.round(d.hp * mobScale(as).hp * (isBoss(type) ? bossHp(as) * raidEase(s, false) * bossPace(s) * eased(s, as, true) * (s.diablo ? between(DIABLO.boss, as) : 1) : toughHere(s, type, as, packSize(def.enemies[k], s.level)) * (s.diablo && !def.who && !(c.rare?.slot === k) ? between(DIABLO.hp, as) : 1)) * riftHp(s)), hp = c.swarm ? Math.ceil(full * OPENING.hp) : full;
  const e: Enemy = { id: s.nextId++, type, ...ranked(s, as), camp: c.id, slot: k, home: { ...home }, pos: { ...home }, knock: { x: 0, z: 0 }, facing: isBoss(type) ? watchFacing(zone(s.worldSeed), home) : r * 6.28,
    hp, maxHp: hp, state: rising ? 'spawn' : lying && RISEN.includes(type) ? 'lying' : 'idle', t: rising ? CAMP.rise : 0, cd: 0.5 + r * 0.5, token: false, orbit: r < 0.5 ? -1 : 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0, ...(c.swarm ? { weak: true as const } : {}) };
  s.enemies.push(e);
  // One of WoW's named villains (WANTED), always here.
  if (def.who && !def.rare) {
    e.named = def.who; if (oneLevel(s)) e.lift = (e.lift ?? 0) + WANTED.levels; else e.level += WANTED.levels;
    e.hp = e.maxHp = Math.round(d.hp * mobScale(mightOf(e)).hp * WANTED.hp * toughHere(s, type, mightOf(e)));
  }
  // Now and then one of them is a rare elite (RARE), decided already (updateRare) so the maps show it.
  if (c.rare?.slot === k && !i) {
    e.rare = c.rare.name; if (oneLevel(s)) e.lift = (e.lift ?? 0) + RARE.levels; else e.level += RARE.levels;
    e.hp = e.maxHp = Math.round(d.hp * mobScale(mightOf(e)).hp * RARE.hp * toughHere(s, type, mightOf(e)) * riftHp(s));
  }
  if (rising) ev.push({ type: 'spawn', id: e.id });
}
/** The beat a camp walks, if it's one that patrols: not the opening's swarm, nor the dead that lie in the ground. */
function beatOf(s: State, z: Zone, c: CampState, def: CampDef) {
  if (c.swarm || c.status === 'cleared' || RISEN.includes(def.enemies[0]) && liesHere(z, def)) return null;
  return patrolOf(z, s.worldSeed, def, !!c.rare);
}
/** Where a camp is now: its spot, or as far as its patrol has got. */
function campAt(s: State, z: Zone, c: CampState, def: CampDef): Vec {
  const p = c.walk === undefined ? null : beatOf(s, z, c, def);
  return p ? placeOn(p, c.walk!) : def;
}
/** Whether the dead lie in the ground here till you come close (the graveyard's; its spirits and the living drift about). */
function liesHere(z: Zone, def: CampDef) { const ground = def.cave ? dungeonAt(z, def)?.kind : undefined; return ground === 'crypt' || ground === 'haunted' || ground === 'plague'; }
/** A patrol moves on: each one's `home` is his place in the walk, so whoever is drawn off goes back to it. While any of them
 *  fights or is on his way back they wait, and slow for one fallen behind. `there`: all simply in their places (it has just woken). */
function march(c: CampState, p: Patrol, mine: Enemy[], there = false) {
  if (!there) {
    if (!mine.every(e => e.state === 'idle')) return;
    const behind = mine.some(e => len(sub(e.home, e.pos)) > PATROL.lag);
    c.walk = (c.walk! + p.speed * TICK * (behind ? 0.25 : 1)) % roundOf(p);
  }
  mine.forEach((e, k) => {
    const { face, ...at } = placeOn(p, c.walk!, k, mine.length);
    e.march = true; e.wander = undefined; e.home = at;
    if (there) { e.pos = { ...at }; e.facing = face; }
  });
}
function updateCamps(s: State, ev: GameEvent[]) {
  const z = zone(s.worldSeed), p = s.player, defs = campsOf(z), living = new Map<number, Enemy[]>(), crowd = s.diablo ? standDown(z) : undefined;
  updateRare(s, z); spotRare(s, z, ev); spotVillains(s, ev);
  const busy = s.enemies.some(e => alive(e) && hostile(e)); // (something's after you)
  for (const e of s.enemies) if (e.camp && alive(e)) living.set(e.camp, [...(living.get(e.camp) ?? []), e]);
  for (const c of s.camps) {
    const def = defs.get(c.id);
    if (!def) continue; // (not this zone's: fitCamps puts that right on loading)
    if (isFight(def.enemies[0])) continue; // (a fight of its own kind: updateFight)
    if (s.rift?.on && def.boss && def.enemies[0] === guardianIn(z.kind)) continue; // (a raid's last boss is the dungeon's own: updateRift)
    // (On patrol: where it has got to. Only looked into once you're near enough for it to matter.)
    const beat = Math.hypot(p.pos.x - def.x, p.pos.z - def.z) < sleepOf(s) + PATROL.arm.out + 5 ? beatOf(s, z, c, def) : null;
    if (beat) c.walk ??= roundOf(beat) * ((Math.imul(c.id, 0x9e3779b1) >>> 0) / 2 ** 32); // (not all setting out together)
    const at = beat ? placeOn(beat, c.walk!) : def, here = beat ? { ...def, x: at.x, z: at.z } : def, dist = Math.hypot(p.pos.x - at.x, p.pos.z - at.z);
    const mine = living.get(c.id) ?? [];
    const lying = liesHere(z, def), down = !c.rare && !c.swarm && !!crowd?.has(c.id);
    // The killed come back one by one as their time is up, wherever you are (Steve, 2026-12-17: by time, not distance):
    // in sight they rise where they stood (their bodies gone); out of sight the camp simply has them again.
    const back: number[] = [];
    // (Not while its body still holds something of yours: nothing earned runs out with time.)
    // (Nor by you while you're still fighting: a breath after, not all the camps about at the same moment.)
    if (c.down && busy && dist < CAMP.clear) for (const k of Object.keys(c.down)) c.down[+k] = Math.max(c.down[+k], CAMP.breath * (1 + (c.id * 7 % 10) / 10));
    if (c.down) for (const k of Object.keys(c.down)) { if ((c.down[+k] = Math.max(0, c.down[+k] - TICK)) <= 0 && !s.enemies.some(e => e.camp === c.id && e.slot === +k && lootable(e))) { delete c.down[+k]; back.push(+k); } }
    if (back.length) {
      s.enemies = s.enemies.filter(e => !(e.camp === c.id && e.state === 'dead' && e.slot !== undefined && back.includes(e.slot)));
      if (c.status !== 'dormant' && !down && !def.rare && dist < wakeOf(s) && s.phase === 'fight') { for (const k of back) spawnSlot(s, c, here, k, ev, false, true); c.status = 'awake'; continue; }
      if (c.status === 'cleared') c.status = 'dormant';
    }
    if (def.rare && !c.rare && c.status === 'dormant') continue; // (a rare's own spot, and he's not here)
    if (down && c.status === 'dormant') continue; // (Diablo mode: packs of twenty need more room between them)
    if (c.status === 'dormant' && dist < wakeOf(s) && s.phase === 'fight') {
      def.enemies.forEach((_, k) => { if (c.down?.[k] === undefined) spawnSlot(s, c, here, k, ev, lying); });
      if (beat) march(c, beat, s.enemies.filter(e => e.camp === c.id && alive(e)), true);
      // (No spawning in: the camp wakes out of sight, so they're simply standing there when you come into view.)
      c.status = 'awake';
      ev.push({ type: 'campWoke', id: c.id });
    } else if (c.status === 'awake') {
      if (!mine.length) {
        // Every one of them down (each on its way back: any without a time yet, gets one).
        c.down ??= {};
        def.enemies.forEach((t, k) => { if (c.down![k] === undefined) { c.down![k] = s.rift?.on || isBoss(t) ? RIFT.gone : CAMP.respawn; slay(s, c.id, k, true); } });
        c.status = 'cleared'; c.timer = Math.max(...Object.values(c.down));
        delete c.rare; if (beat) c.walk = beat.post; // (back at its own spot)
        // (A lone wanderer's area cheers once all of it is down.)
        const area = def.area, whole = area === undefined || s.camps.every(o => o.status === 'cleared' || crowd?.has(o.id) || defs.get(o.id)!.area !== area);
        if (whole) ev.push({ type: 'campCleared', id: c.id, boss: !!def.boss });
        // A dungeon's: now and then a set piece its ordinary mobs have, as likely in all as RIFT_LOOT says of each over a full clear.
        if (s.rift?.on && !def.boss && !def.rare) {
          const who = `trash:${s.rift.zone}`, z = zone(s.worldSeed), spare = sparePacks(z);
          const piece = setPiece(s, who, undefined, Math.max(1, z.camps.filter(o => !o.boss && !o.rare && !spare.has(o.id) && !crowd?.has(o.id)).length));
          const body = piece && s.enemies.filter(e => e.camp === c.id && e.state === 'dead').sort((a, b) => a.t - b.t)[0];
          if (piece && body) intoBody(s, body, piece, ev); else if (piece) dropItem(s, def, ev, 0, false, false, piece);
        }
        // Sometimes a green (now and then a blue).
        let r: number; [r, s.seed] = rand(s.seed);
        if (r < LOOT.campChance(s.level) * (area !== undefined ? SPREAD.loot : 1)) {
          // (In the body of the last of them to fall; on the ground only if no body's left.)
          const last = s.enemies.filter(e => e.camp === c.id && e.state === 'dead').sort((a, b) => a.t - b.t)[0];
          if (last) intoBody(s, last, rollDrop(s, LOOT.blueChance), ev); else dropItem(s, def, ev, LOOT.blueChance);
        }
      }
      else if (dist > sleepOf(s) && mine.every(e => e.state === 'idle' || e.state === 'spawn' || e.state === 'home' || e.state === 'lying')) {
        s.enemies = s.enemies.filter(e => e.camp !== c.id || lootable(e)); // (bodies with quest items in them stay for you)
        c.status = 'dormant';
      }
      else if (beat) march(c, beat, mine);
      else for (const e of mine) if (e.march) delete e.march; // (its rare gone, the rest stay where they are)
    } else if (c.status === 'cleared') {
      c.timer -= TICK;
      if (c.timer <= 0 && !Object.keys(c.down ?? {}).length) c.status = 'dormant';
    }
  }
}

/** Loot (Steve, 2026-12-17): by a body with quest items in it, every such body near gives them up at once (AoE loot,
 *  as WoW's), counting towards their quests; looted, they sink away soon after. */
function loot(s: State, ev: GameEvent[], room = Infinity) {
  const p = s.player.pos, near = (e: Enemy, r: number) => lootable(e) && Math.hypot(e.pos.x - p.x, e.pos.z - p.z) <= r;
  if (!s.enemies.some(e => near(e, CORPSE.reach))) { // (no body by you: a quest's thing)
    const n = nodeNear(s); if (n) useNode(s, n, ev); return;
  }
  const bodies = s.enemies.filter(e => near(e, CORPSE.aoe));
  let full = false, coin = 0;
  for (const e of bodies) {
    coin += e.coin ?? 0; e.coin = 0;
    for (const id of e.loot ?? []) {
      const g = s.givers.find(g => g.quest === id && g.status === 'taken');
      if (!g) continue; // (given up since)
      const q = questDef(s, id);
      if (g.have >= q.need) continue;
      g.have++;
      ev.push({ type: 'questItem', id, pos: { ...e.pos }, have: g.have, need: q.need });
      if (g.have >= q.need) questReady(s, g, ev);
    }
    e.loot = [];
    // Its gear, as far as your bag has room (what's left stays in it: "Bag full").
    const items = e.items ?? [], took = items.splice(0, Math.max(0, room));
    room -= took.length;
    for (const item of took) take(s, item, ev);
    if (items.length) full = true;
    if (!lootable(e)) e.t = 0; // (it lies a moment longer, then sinks away)
  }
  if (full) ev.push({ type: 'bagFull' });
  if (coin) ev.push({ type: 'coin', amount: coin, pos: { ...p } });
  ev.push({ type: 'looted', ids: bodies.map(e => e.id), pos: { ...p } });
}

/** Questfall: what's in a body (from an older build, or a grey with the bag full) given up wherever you are, as at the
 *  kill: quest items counted, copper and greys in (a grey with no room as copper), greens and better onto the ground. */
function emptyBody(s: State, e: Enemy, ev: GameEvent[]) {
  if (e.coin) { ev.push({ type: 'coin', amount: e.coin, pos: { ...e.pos } }); e.coin = 0; }
  for (const id of e.loot ?? []) {
    const g = s.givers.find(g => g.quest === id && g.status === 'taken'), q = g && questDef(s, id);
    if (!g || !q || g.have >= q.need) continue;
    g.have++;
    ev.push({ type: 'questItem', id, pos: { ...e.pos }, have: g.have, need: q.need });
    if (g.have >= q.need) questReady(s, g, ev);
  }
  e.loot = [];
  const items = e.items ?? []; e.items = [];
  for (const item of items) intoBody(s, e, item, ev);
  e.t = 0; // (it lies a moment longer, then sinks away)
}

/** Whether Loot would do anything where you stand (the button shows then). */
export const canLoot = (s: State) => s.phase === 'fight' && (s.enemies.some(e => lootable(e) && Math.hypot(e.pos.x - s.player.pos.x, e.pos.z - s.player.pos.z) <= CORPSE.reach) || !!nodeNear(s));

// --------------------------------------------------------------------------------------------- treasure chests

/** The chests' own rolls, from a number of their own (so the run's other rolls come out as they did). */
function chestRolls(s: State): () => number {
  let seed = (s.townSeed ^ Math.imul(s.tick + 1, 0x9e3779b1) ^ Math.imul(ZONES.indexOf(hereKind(s) as never) + 7, 0x85ebca6b)) | 0;
  return () => { let r: number; [r, seed] = rand(seed); return r; };
}

/** How long till the next chest might appear (CHEST.cooldown, give or take CHEST.jitter of it). */
const chestWait = (r: () => number) => CHEST.cooldown * (1 + (r() * 2 - 1) * CHEST.jitter);

/** Treasure chests (Steve, 2026-12-18): every zone's wait counts down wherever you are; in the zone you're in, once it's
 *  run out there's CHEST.chance of a chest at one of its spots (chests.ts) other than the last one's, else another wait.
 *  A zone you come to for the first time rolls straight away. */
/** Veins, herbs and pools picked coming back, wherever you are. */
function regrow(s: State) {
  for (const zone of Object.values(s.picked ?? {})) for (const at of Object.keys(zone!)) if ((zone![+at] -= TICK) <= 0) delete zone![+at];
}
/** A vein, herb or pool run up to: picked as you pass, as chests are opened (professions.ts), alive and out of a fight's way. */
function gather(s: State, ev: GameEvent[]) {
  const k = hereKind(s), p = s.player;
  if (k === 'town' || s.phase !== 'fight' || p.hp <= 0 || s.tick % 6) return;
  const spots = gatherSpots(s.worldSeed), down = s.picked?.[k];
  const at = spots.findIndex((o, n) => down?.[n] === undefined && Math.hypot(o.x - p.pos.x, o.z - p.pos.z) <= (o.kind === 'fish' ? PROFESSIONS.cast : PROFESSIONS.reach));
  if (at < 0) return;
  const o = spots[at], tier = tierHere(k, s.level), [lo, hi] = PROFESSIONS.node, [n, gem] = ownRolls(s, at + 1, 0x27d4eb2f);
  ((s.picked ??= {})[k] ??= {})[at] = PROFESSIONS.back;
  const got: Mats = { [mat(o.kind, tier)]: lo + Math.floor(n * (hi - lo + 1)) };
  if (o.kind === 'ore' && gem < PROFESSIONS.gem) got[mat('gem', tier)] = 1;
  ev.push({ type: 'mats', got, from: o.kind, pos: { x: o.x, z: o.z }, at });
}
/** Two numbers of their own, so what professions roll changes nothing else's luck. */
function ownRolls(s: State, n: number, salt: number): [number, number] {
  const [a, seed] = rand((s.seed ^ Math.imul(n + s.tick, 0x9e3779b1) ^ salt) | 0), [b] = rand(seed);
  return [a, b];
}
/** What a mob leaves for professions, straight to the store: now and then a piece of its kind's; a rare elite, a named villain or a quest's boss
 *  always some, and at 60 the rare one too. Nothing in a dungeon: that's the zones' (Steve: "Questing will be to get profession materials"). */
function rollMats(s: State, e: Enemy, ev: GameEvent[]) {
  const k = hereKind(s);
  if (isRift(k) || e.weak || e.owner || e.rival) return;
  const big = !!e.rare || !!e.named || isBoss(e.type), [r] = ownRolls(s, e.id, 0x165667b1);
  if (!big && r >= PROFESSIONS.kill) return;
  const tier = tierHere(k, s.level), got: Mats = { [mat(leavings(e.type), tier)]: big ? PROFESSIONS.big : 1 };
  if (big && s.level >= MAX_LEVEL) got[`rare${Math.max(4, tier) as 4 | 5 | 6}`] = PROFESSIONS.rare;
  ev.push({ type: 'mats', got, from: 'mob', pos: { ...e.pos } });
}
/** What a quest pays for professions: its mobs' kind (its first one's), from its own zone, and a gem or two (few come of veins alone). */
export function questMats(s: State, g: Giver): Mats | null {
  const q = questDef(s, g.quest);
  return PROFESSIONS.on && q.from?.length && hasQuests(g.where) ? { [mat(leavings(q.from[0]), tierHere(g.where, s.level))]: PROFESSIONS.quest, [mat('gem', tierHere(g.where, s.level))]: PROFESSIONS.questGem } : null;
}
/** Your enchantment going off on a blow landed: fire for a share of it again, a little health, or the fury of so many blows. */
function procs(s: State, e: Enemy, damage: number, dir: Vec, ev: GameEvent[]) {
  const m = mods(s), p = s.player;
  if (m.rally) {
    const { every, blows, heal } = PROFESSIONS.rally, n = (s.rally ?? 0) + 1;
    if (n >= every) { s.rally = -blows; p.hp = Math.min(p.maxHp, p.hp + p.maxHp * heal); ev.push({ type: 'proc', what: 'rally', id: e.id, pos: { ...p.pos } }); }
    else s.rally = n;
  }
  if (!m.burn && !m.drain) return;
  const [r] = ownRolls(s, e.id, 0x2545f491);
  if (m.drain && r < PROFESSIONS.drain && p.hp > 0) { p.hp = Math.min(p.maxHp, p.hp + p.maxHp * m.drain); ev.push({ type: 'proc', what: 'drain', id: e.id, pos: { ...p.pos } }); }
  if (m.burn && r < PROFESSIONS.burn) { ev.push({ type: 'proc', what: 'burn', id: e.id, pos: { ...e.pos } }); damageEnemy(s, e, Math.max(1, Math.round(damage * m.burn)), dir, 0, false, 'bleed', 0, ev); }
}

function updateChests(s: State) {
  const all = (s.chests ??= {});
  for (const c of Object.values(all)) if (c && c.at < 0 && c.t > 0) c.t -= TICK;
  const k = hereKind(s);
  if (k === 'town' || s.player.flight) return;
  const spots = chestSpots(s.worldSeed);
  if (!spots.length) return;
  const c = (all[k] ??= { at: -1, last: -1, t: 0 });
  if (c.at >= spots.length) c.at = -1; // (the zone's spots changed since)
  if (c.at >= 0 || c.t > 0) return;
  const r = chestRolls(s);
  if (r() >= CHEST.chance) { c.t = chestWait(r); return; }
  // (Never where you'd be standing on it, or see it come from nowhere.)
  const p = s.player.pos, free = spots.map((_, n) => n).filter(n => (n !== c.last || spots.length === 1) && Math.hypot(spots[n].x - p.x, spots[n].z - p.z) >= CHEST.away);
  if (!free.length) { c.t = chestWait(r); return; }
  c.at = free[Math.min(free.length - 1, Math.floor(r() * free.length))];
}

/** The treasure chest within reach of you (CHEST.reach), if one's standing in the zone you're in. */
export function chestNear(s: State): { at: number; pos: Vec } | null {
  const c = s.chests?.[hereKind(s)];
  if (!c || c.at < 0) return null;
  const pos = chestSpots(s.worldSeed)[c.at];
  return pos && Math.hypot(pos.x - s.player.pos.x, pos.z - s.player.pos.z) <= CHEST.reach ? { at: c.at, pos } : null;
}

/** Open a chest, as you come within CHEST.reach of it: its one item (a green, or a blue by CHEST.blue) into your bag, and
 *  the wait for the next begins. With no room in the bag the item lands on the ground by it instead, there till you've
 *  room, as a mob's would. */
function openChest(s: State, at: number, ev: GameEvent[], room = Infinity) {
  const k = hereKind(s), c = s.chests![k]!, pos = { ...chestSpots(s.worldSeed)[at] };
  const item = rollDrop(s, CHEST.blue);
  c.last = at; c.at = -1; c.t = chestWait(chestRolls(s));
  if (room > 0) { bagRoom = room - 1; take(s, item, ev); }
  else { dropItem(s, pos, ev, 0, false, false, item); s.loot[s.loot.length - 1].lie = ARPG.lie; }
  ev.push({ type: 'chest', zone: k, at, pos, item });
}

/** A camp's enemies all join in once one of them notices you or gets hit; those that leave you be (`mild`)
 *  only once one of the camp is hit (`provoked`), or their boss is after you. */
function aggroCamp(s: State, camp: number, provoked = true) {
  const def = camp ? campsOf(zone(s.worldSeed)).get(camp) : undefined, area = def?.area;
  const pulled = s.enemies.filter(e => e.camp === camp && (e.state === 'idle' || e.state === 'home') && (provoked || !!def?.boss || !mild(s, e)));
  for (const e of pulled) e.state = 'chase';
  // A lone wanderer brings any of its area's that wandered close (WoW's social pull), and they theirs.
  if (area === undefined || !pulled.length) return;
  const defs = campsOf(zone(s.worldSeed));
  for (const o of s.enemies) if (o.camp !== camp && o.state === 'idle' && !mild(s, o) && defs.get(o.camp)?.area === area
    && pulled.some(e => Math.hypot(o.pos.x - e.pos.x, o.pos.z - e.pos.z) < SPREAD.link)) aggroCamp(s, o.camp, provoked);
}

export type { EnemyType };
