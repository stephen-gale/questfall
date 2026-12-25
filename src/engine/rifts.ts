// The road of dungeons and raids (Steve 2026-12-24: "Scrap rifts and difficulty. They are chosen at the meeting stone. You can
// advance to the next dungeon when the previous one is beat once"): every one is a step on it (ROAD), in WoW's order, each of
// one difficulty, picked at the city's Meeting Stone. All are played the same (`isRift` in maps, State.rift): you step
// in at its way in, fill the bar by killing enough of its mobs, and its own boss, its guardian, rises in his room; he's down,
// and a portal takes you home (sim.ts runs it; the numbers are RIFT in tuning.ts). (The code still calls it a rift.) This file
// also finds where in a dungeon you step out.
import { hasSet, TIER_NAMES, type ClassId, type SetTier } from './loot';
import { guardianIn } from './guardians';
import { isRift, MAPS } from './maps';
import { route } from './nav';
import { inTown } from './town';
import { isBoss, PASSIVE, PLAYER, RIFT, RIFT_LOOT, ZONE_LEVEL, type EnemyType } from './tuning';
import type { Vec } from './types';
import { standable, ZONES, type WildKind, type Zone, type ZoneKind } from './world';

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
 *  `level`: open from; `hard`: how hard, on the scale of riftHealth and riftBlow (1: as its mobs are outside). */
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
const AT = new Map(ROAD.map((st, i) => [st.id, i]));
export const stepOf = (id: string | undefined): Step | undefined => ROAD[AT.get(id ?? '') ?? -1];
/** What a step's called beside its place: the tier whose set it leaves your class, or, the second time round and none for you, that it's harder. */
export const stepTier = (st: Step, cls: ClassId): string | null => st.set !== null && hasSet(cls, st.set) ? `Tier ${TIER_NAMES[st.set]}` : st.id.endsWith('+') ? 'Harder' : null;
/** Whether a step is open: from its level, once the one before it's been beaten (or it has, or it's no further than `road`, what a
 *  character from before the road had reached). */
export const stepOpen = (level: number, recent: { rifts?: string[]; road?: string }, id: string): boolean => {
  const i = AT.get(id) ?? -1, done = recent.rifts ?? [];
  return i >= 0 && level >= ROAD[i].level && (i === 0 || done.includes(id) || done.includes(ROAD[i - 1].id) || i <= (AT.get(recent.road ?? '') ?? -1));
};
/** How many are open: more than when you last looked, and the Meeting Stone glows (Steve 2026-12-24). */
export const stepsOpen = (level: number, recent: { rifts?: string[]; road?: string }) => ROAD.filter(st => stepOpen(level, recent, st.id)).length;
/** The furthest step a character from before the road had open: by level every one of the old world's dungeons, and by the hardest
 *  Nether Rift completed the places as hard. */
export const roadReached = (level: number, bestRift = 0): string => ROAD.filter(st => st.level <= level && (st.hard <= 1 || (bestRift > 0 && st.hard <= bestRift + 9))).pop()?.id ?? '';

/** Where you step into a dungeon and which way you face. */
export interface RiftSpot { at: Vec; face: number }

const fightable = (t: EnemyType) => !PASSIVE.includes(t);
/** Open ground all round a spot, `r` m out. */
const roomy = (z: Zone, p: Vec, r: number) => standable(z, p) && Array.from({ length: 8 }, (_, k) => k * Math.PI / 4).every(a => standable(z, { x: p.x + Math.sin(a) * r, z: p.z + Math.cos(a) * r }));

/** Where a dungeon's or raid's last boss rises, WoW's own spot for him (Steve 2026-12-24, so you make your way through). */
export function bossRoom(z: Zone): Vec {
  const last = guardianIn(z.kind), room = z.camps.find(c => c.boss && c.enemies[0] === last), l = room ?? z.lairs[z.kind] ?? z.flight.land;
  return { x: l.x, z: l.z };
}
/** Where you step into a dungeon: its way in, a little down the way to the boss, clear of the tents there and of its mobs. */
export function riftSpot(z: Zone): RiftSpot {
  const land = z.flight.land, way = route(z, land, [bossRoom(z)])?.way ?? [];
  const outside = (p: Vec) => !(z.town && inTown(z.town, p, RIFT.tents));
  const n = way.findIndex(p => outside(p) && roomy(z, p, PLAYER.radius + 0.6) && z.camps.every(c => Math.hypot(c.x - p.x, c.z - p.z) >= RIFT.clear));
  const at = n >= 0 && Math.hypot(way[n].x - land.x, way[n].z - land.z) < RIFT.inside ? way[n] : land, on = way[Math.min(way.length - 1, Math.max(0, n) + 4)] ?? bossRoom(z);
  return { at: { ...at }, face: Math.atan2(on.x - at.x, on.z - at.z) };
}

/** The packs left out along the way in to the last boss: at most RIFT.packs of them stand by it (more in a raid with a string of bosses, whose
 *  bar is longer), a few more than fill the bar, the closest together left out first. Some places had sixty and more and took
 *  four times as long as the rest, most of it after the bar was full (the bot playtest, 2026-12-25). Off the way they all stand. */
const spareOf = new WeakMap<Zone, Set<number>>();
export function sparePacks(z: Zone): Set<number> {
  let out = spareOf.get(z); if (out) return out;
  spareOf.set(z, out = new Set());
  const way = route(z, riftSpot(z).at, [bossRoom(z)])?.way ?? [], most = RIFT.packs[manyBosses(z.kind) ? 1 : 0];
  let on = z.camps.filter(c => !c.boss && c.enemies.some(fightable) && way.some(p => Math.hypot(p.x - c.x, p.z - c.z) < RIFT.beside));
  while (on.length > most) {
    const gap = (c: typeof on[number]) => Math.min(...on.map(o => o === c ? Infinity : Math.hypot(o.x - c.x, o.z - c.z)));
    const out1 = on.map(c => [gap(c), c] as const).reduce((a, b) => (b[0] < a[0] ? b : a))[1];
    out.add(out1.id); on = on.filter(c => c !== out1);
  }
  return out;
}

/** (`tier` in these: how hard it is, Step.hard.) How many times the health of a mob outside a tier's have, and how many times as hard they hit. */
const grown = ([a, b, c, d]: readonly [number, number, number, number], tier: number) => a ** (Math.min(tier, RIFT.steep) - 1) * b ** Math.max(0, Math.min(tier, RIFT.late) - RIFT.steep) * c ** Math.max(0, Math.min(tier, RIFT.far) - RIFT.late) * d ** Math.max(0, tier - RIFT.far);
export const riftHealth = (tier: number) => grown(RIFT.hp, tier);
export const riftBlow = (tier: number) => grown(RIFT.hit, tier);
/** The tiers its loose loot goes by (epics, blues and coin): slower past RIFT.late. */
export const riftLootTier = (tier: number) => Math.min(tier, RIFT.late) + Math.max(0, tier - RIFT.late) * RIFT_LOOT.late;

/** Whether a raid has a string of bosses on the way to its last (not Onyxia's, Gruul's or Magtheridon's lairs). */
const manyBosses = (k: ZoneKind) => k !== 'town' && (MAPS[k].bosses?.length ?? 0) > 2;
/** The bar filled by a kill: a whole pack is worth RIFT.pack whatever its size at your level, a rare elite RIFT.rare, a
 *  beast that leaves you be RIFT.passive; in a raid with a string of them, whose bar is longer, RIFT.raid of that, and one of its bosses RIFT.boss. */
export const riftWorth = (type: EnemyType, size: number, rare: boolean, zone: ZoneKind = 'town') =>
  isBoss(type) ? RIFT.boss : (rare ? RIFT.rare : !fightable(type) ? RIFT.passive : RIFT.pack / Math.max(1, size)) * (manyBosses(zone) ? RIFT.raid : 1);
