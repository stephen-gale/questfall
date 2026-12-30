// The road of dungeons and raids (Steve 2026-12-24: "Scrap rifts and difficulty. They are chosen at the meeting stone"): every one is a step on it (ROAD), in WoW's order, each of
// one difficulty, picked at the city's Meeting Stone, open from its level (Steve 2026-12-30). All are played the same (`isRift` in maps, State.rift): you step
// in at its way in, its boss, its guardian, stands in his room from the start, and it's up to you to clear your way to him or run for
// it (Steve 2026-12-25); he's down, and a portal takes you home (sim.ts runs it; the numbers are RIFT in tuning.ts). (The code still
// calls it a rift.) Where you step out and what stands in your way: packs.ts.
import { hasSet, TIER_NAMES, type ClassId, type SetTier } from './loot';
import { isRift } from './maps';
import { closedTo, type Faction } from './sides';
import { isBoss, PASSIVE, RIFT, RIFT_LOOT, ZONE_LEVEL, type EnemyType } from './tuning';
import { ZONES, type WildKind, type ZoneKind } from './world';

/** What leaves which set, in WoW's order (Steve 2026-12-24: "vanilla dungeons, vanilla raids, tbc dungeons, tbc raids, wotlk
 *  dungeons, wotlk raids"), after the levelling dungeons, which leave none. The late nine are in it twice, as is WoW's own
 *  upgrade of Tier 0 (Steve: "Tier 0 and tier 0.5 need to be selections so players can get all tier 0"), and Naxxramas, which
 *  WoW opened again in Northrend. A raid not built yet may stand in it: it joins the road once it's a zone. A new one goes here. */
const LATE = ['blackrockdepths', 'lowerblackrock', 'diremauleast', 'diremaulwest', 'diremaulnorth', 'upperblackrock', 'crypt', 'stratholmeliving', 'stratholmedead'];
export const ORDER: readonly (readonly string[])[] = [
  LATE,
  LATE,
  ['moltencore'],
  ['onyxiaslair', 'blackwinglair'],
  ['zulgurub', 'ahnruins', 'ahntemple'],
  ['naxxramas'],
  ['ramparts', 'bloodfurnace', 'slavepens', 'underbog', 'manatombs', 'auchenai', 'oldhillsbrad', 'sethekk', 'shadowlab', 'shatteredhalls', 'steamvault', 'blackmorass', 'mechanar', 'botanica', 'arcatraz', 'magisters', 'karazhan', 'gruulslair', 'magtheridonslair'],
  ['serpentshrine', 'tempestkeep'],
  ['hyjalsummit', 'blacktemple', 'zulaman', 'sunwell'],
  ['utgardekeep', 'nexus', 'azjolnerub', 'ahnkahet', 'draktharon', 'violethold', 'gundrak', 'hallsofstone', 'hallsoflightning', 'oculus', 'culling', 'utgardepinnacle', 'trialchampion', 'forgeofsouls', 'pitofsaron', 'hallsofreflection', 'naxxramas', 'obsidiansanctum', 'eyeofeternity', 'archavon'],
  ['ulduar'],
  ['trialcrusader'],
  ['icecrowncitadel', 'rubysanctum'],
];
/** One step of the road. `id`: its place's, with a + the second time it comes; `set`: whose pieces its boss leaves;
 *  `level`: open from; `hard`: how hard, on the scale of riftHealth and riftBlow (1: no harder than its level; its ordinary mobs are always stronger than outside, DEEP). */
export interface Step { id: string; zone: WildKind; set: SetTier | null; level: number; hard: number }
/** How hard a set's places are, the `i`th of `n`: Tier 0's as outside; Tier 0.5's from RIFT.half to RIFT.half + RIFT.halfTo; then ten more a
 *  set, its first made to be had in the whole of the set before (Steve: "harder in difficult to require gear from the previous
 *  dungeon to comfortably finish it"), the rest up to RIFT.within on, for what you've had of its own by then. */
const hardness = (set: number, i: number, n: number) => set === 0 ? 1 : set === 1 ? RIFT.half + RIFT.halfTo * i / Math.max(1, n - 1) : (set - 1) * 10 + RIFT.within * i / n;
const inOrder = new Set(ORDER.flat());
export const ROAD: readonly Step[] = [
  ...ZONES.filter(k => isRift(k) && !inOrder.has(k)).sort((a, b) => ZONE_LEVEL[a] - ZONE_LEVEL[b]).map((zone): Step => ({ id: zone, zone, set: null, level: ZONE_LEVEL[zone], hard: 1 })),
  ...ORDER.flatMap((places, set) => places.map((k, i): Step => ({
    id: ORDER.slice(0, set).some(ps => ps.includes(k)) ? `${k}+` : k, zone: k as WildKind, set: set as SetTier,
    level: set === 0 ? ZONE_LEVEL[k as WildKind] : RIFT.level, hard: hardness(set, i, places.length),
  }))).filter(st => (ZONES as string[]).includes(st.zone) && ORDER.slice(0, st.set!).every(ps => ps.some(k => (ZONES as string[]).includes(k)))), // (a set waits till each before it has a place: nobody could be dressed for it)
];
/** The road as a side walks it: without the dungeon in the other's capital. */
export const roadOf = (side?: Faction): readonly Step[] => side ? ROADS[side] : ROAD;
const ROADS: Record<Faction, readonly Step[]> = { alliance: ROAD.filter(st => !closedTo(st.zone, 'alliance')), horde: ROAD.filter(st => !closedTo(st.zone, 'horde')) };
const AT = new Map(ROAD.map(st => [st.id, st]));
export const stepOf = (id: string | undefined): Step | undefined => AT.get(id ?? '');
/** What a step's called beside its place: the tier whose set it leaves your class, or, the second time round and none for you, that it's harder. */
export const stepTier = (st: Step, cls: ClassId): string | null => st.set !== null && hasSet(cls, st.set) ? `Tier ${TIER_NAMES[st.set]}` : st.id.endsWith('+') ? 'Harder' : null;
/** The gear a step's made for (Steve 2026-12-30, picking "the Meeting Stone says which gear each place wants"): the set before its own, epics where your
 *  class has no such set (a Death Knight's first is Tier 7), rares in Tier 0.5's places; none said below that, where the level says it. */
export const gearFor = (st: Step, cls: ClassId): string | null => !st.set ? null : st.set === 1 ? 'Rare' : hasSet(cls, st.set - 1 as SetTier) ? `Tier ${TIER_NAMES[st.set - 1]}` : 'Epic';
/** The step before one, on a side's road. */
export const stepBefore = (id: string, side: Faction): Step | undefined => { const road = ROADS[side]; return road[road.findIndex(st => st.id === id) - 1]; };
/** Whether a step is open to a side: from its level, whatever's been beaten (Steve 2026-12-30: "Dungeons shouldn't be locked until the previous one is
 *  completed anymore": how hard it is keeps you out till you've the gear for it). */
export const stepOpen = (level: number, id: string, side: Faction): boolean => { const st = stepOf(id); return !!st && !closedTo(st.zone, side) && level >= st.level; };
/** How many are open: more than when you last looked, and the Meeting Stone glows (Steve 2026-12-24). */
export const stepsOpen = (level: number, side: Faction) => ROADS[side].filter(st => stepOpen(level, st.id, side)).length;
/** Whether you've got as far as a step: it, or the one before it on your side's road, beaten (what a place leaves of a later set waits for that: setDrops.ts). */
export const stepReached = (rifts: readonly string[] | undefined, id: string, side: Faction) => !!rifts?.includes(id) || !!rifts?.includes(stepBefore(id, side)?.id ?? '');

import { manyBosses } from './packs';
export { bossRoom, riftSpot, sparePacks, type RiftSpot } from './packs';

const fightable = (t: EnemyType) => !PASSIVE.includes(t);
/** (`tier` in these: how hard it is, Step.hard.) How many times the health of a mob outside a tier's have, and how many times as hard they hit. */
const grown = ([a, b, c, d]: readonly [number, number, number, number], tier: number) => a ** (Math.min(tier, RIFT.steep) - 1) * b ** Math.max(0, Math.min(tier, RIFT.late) - RIFT.steep) * c ** Math.max(0, Math.min(tier, RIFT.far) - RIFT.late) * d ** Math.max(0, tier - RIFT.far);
export const riftHealth = (tier: number) => grown(RIFT.hp, tier);
export const riftBlow = (tier: number) => grown(RIFT.hit, tier);
/** The tiers its loose loot goes by (epics, blues and coin): slower past RIFT.late. */
export const riftLootTier = (tier: number) => Math.min(tier, RIFT.late) + Math.max(0, tier - RIFT.late) * RIFT_LOOT.late;

/** What a kill's worth to the place's faction (reputeKill): a whole pack RIFT.pack whatever its size at your level, a rare elite
 *  RIFT.rare, a beast that leaves you be RIFT.passive; in a raid with a string of bosses RIFT.raid of that; and a boss RIFT.boss. */
export const riftWorth = (type: EnemyType, size: number, rare: boolean, zone: ZoneKind = 'town') =>
  isBoss(type) ? RIFT.boss : (rare ? RIFT.rare : !fightable(type) ? RIFT.passive : RIFT.pack / Math.max(1, size)) * (manyBosses(zone) ? RIFT.raid : 1);
