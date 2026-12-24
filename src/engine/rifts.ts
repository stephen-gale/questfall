// The road of dungeons and raids (Steve 2026-12-24: "Scrap rifts and difficulty. They are chosen at the meeting stone. You can
// advance to the next dungeon when the previous one is beat once"): every one is a step on it (ROAD), in WoW's order, each of
// one difficulty, picked at the city's Meeting Stone. All are played the same (`isRift` in maps, State.rift): you step
// out among its mobs, fill the bar by killing enough of them, and the dungeon's own boss comes, its guardian; he's down,
// and a portal takes you home (sim.ts runs it; the numbers are RIFT in tuning.ts). (The code still calls it a rift.) This file
// also finds where in a dungeon you step out.
import { rand } from './rng';
import { type SetTier } from './loot';
import { isRift, MAPS } from './maps';
import { inTown } from './town';
import { isBoss, PASSIVE, PLAYER, RIFT, RIFT_LOOT, ZONE_LEVEL, type EnemyType } from './tuning';
import type { Vec } from './types';
import { CELL, standable, ZONES, type WildKind, type Zone, type ZoneKind } from './world';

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
/** One step of the road. `id`: its place's, with a + the second time it comes; `set`: whose pieces its boss leaves, `chance` of
 *  the time; `level`: open from; `hard`: how hard, on the scale of riftHealth and riftBlow (1: as its mobs are outside). */
export interface Step { id: string; zone: WildKind; set: SetTier | null; chance: number; level: number; hard: number }
/** How hard a set's places are, the `i`th of `n`: Tier 0's as outside; Tier 0.5's from RIFT.half to RIFT.half + RIFT.halfTo; then ten more a
 *  set, its first made to be had in the whole of the set before (Steve: "harder in difficult to require gear from the previous
 *  dungeon to comfortably finish it"), the rest up to RIFT.within on, for what you've had of its own by then. */
const hardness = (set: number, i: number, n: number) => set === 0 ? 1 : set === 1 ? RIFT.half + RIFT.halfTo * i / Math.max(1, n - 1) : (set - 1) * 10 + RIFT.within * i / n;
const inOrder = new Set(ORDER.flat());
export const ROAD: readonly Step[] = [
  ...ZONES.filter(k => isRift(k) && !inOrder.has(k)).sort((a, b) => ZONE_LEVEL[a] - ZONE_LEVEL[b]).map((zone): Step => ({ id: zone, zone, set: null, chance: 0, level: ZONE_LEVEL[zone], hard: 1 })),
  ...ORDER.flatMap((places, set) => places.map((k, i): Step => ({
    id: ORDER.slice(0, set).some(ps => ps.includes(k)) ? `${k}+` : k, zone: k as WildKind, set: set as SetTier,
    chance: set === 0 ? 1 : set === 1 ? Math.min(RIFT_LOOT.most, RIFT_LOOT.set + RIFT_LOOT.setStep * i) : RIFT_LOOT.most,
    level: set === 0 ? ZONE_LEVEL[k as WildKind] : RIFT.level, hard: hardness(set, i, places.length),
  }))).filter(st => (ZONES as string[]).includes(st.zone)),
];
const AT = new Map(ROAD.map((st, i) => [st.id, i]));
export const stepOf = (id: string | undefined): Step | undefined => ROAD[AT.get(id ?? '') ?? -1];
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

/** Where you step out in a dungeon and which way you face. `slots`: the camps' packs within RIFT.reach m of walking. */
export interface RiftSpot { at: Vec; face: number; slots: number }

const DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]] as const;
const mid = (cx: number, cz: number): Vec => ({ x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL });
const cellOf = (p: Vec) => [Math.floor(p.x / CELL), Math.floor(p.z / CELL)] as const;
const fightable = (t: EnemyType) => !PASSIVE.includes(t);
/** Open ground all round a spot, `r` m out. */
const roomy = (z: Zone, p: Vec, r: number) => standable(z, p) && Array.from({ length: 8 }, (_, k) => k * Math.PI / 4).every(a => standable(z, { x: p.x + Math.sin(a) * r, z: p.z + Math.cos(a) * r }));

/** How far (m) each cell is on foot from `from`, out to `max` m. */
function walk(z: Zone, from: Vec, max: number): Map<string, number> {
  const [sx, sz] = cellOf(from), far = new Map([[`${sx},${sz}`, 0]]);
  let edge: [number, number][] = [[sx, sz]];
  for (let d = CELL; d <= max && edge.length; d += CELL) {
    const next: [number, number][] = [];
    for (const [x, zz] of edge) for (const [dx, dz] of DIRS) {
      const k = `${x + dx},${zz + dz}`;
      if (far.has(k)) continue;
      const a = mid(x, zz), b = mid(x + dx, zz + dz);
      if (!standable(z, b) || !standable(z, { x: (a.x + b.x) / 2, z: (a.z + b.z) / 2 })) continue;
      far.set(k, d); next.push([x + dx, zz + dz]);
    }
    edge = next;
  }
  return far;
}

/** Where a rift puts you in a zone, drawn from `seed`: the best of RIFT.tries places (more, till one has a bar's worth) for mobs to fight close by, clear of
 *  its camps and of the one at its way in. */
export function riftSpot(z: Zone, seed: number): RiftSpot {
  let s = seed | 0; const r = () => { let v: number; [v, s] = rand(s); return v; };
  const camps = z.camps.filter(c => !c.boss && c.enemies.some(fightable));
  const clear = (p: Vec, m: number) => z.camps.every(c => Math.hypot(c.x - p.x, c.z - p.z) >= m);
  const outside = (p: Vec) => !(z.town && (inTown(z.town, p) || Math.hypot(z.town.x - p.x, z.town.z - p.z) < RIFT.town));
  let best: RiftSpot | null = null;
  for (let n = 0; n < RIFT.tries * 6 && (n < RIFT.tries || !best || best.slots * RIFT.pack < RIFT.need); n++) {
    // (By one of its camps, a little way off it: never out where nothing lives.)
    const c = camps[Math.floor(r() * camps.length)], turn = r() * 6.28;
    let at: Vec | null = null;
    for (let k = 0; k < 24 && !at; k++) {
      const d = RIFT.clear + 1 + (k >> 3) * 4, a = turn + k * 0.8, p = mid(...cellOf({ x: c.x + Math.sin(a) * d, z: c.z + Math.cos(a) * d }));
      if (roomy(z, p, PLAYER.radius + 0.6) && clear(p, RIFT.clear) && outside(p)) at = p;
    }
    if (!at) continue;
    const far = walk(z, at, RIFT.reach), near = camps.filter(c => far.has(cellOf(c).join(','))).map(c => ({ c, d: far.get(cellOf(c).join(','))! }));
    const slots = near.reduce((n, { c }) => n + c.enemies.filter(fightable).length, 0);
    if (best && slots <= best.slots) continue;
    // (Facing the nearest of them.)
    const first = near.sort((a, b) => a.d - b.d)[0]?.c ?? at;
    best = { at, face: Math.atan2(first.x - at.x, first.z - at.z), slots };
  }
  if (best) return best;
  return { at: { ...z.flight.land }, face: 0, slots: 0 }; // (nowhere will do: at its way in)
}

/** (`tier` in these: how hard it is, Step.hard.) How many times the health of a mob outside a tier's have, and how many times as hard they hit. */
const grown = ([a, b, c, d]: readonly [number, number, number, number], tier: number) => a ** (Math.min(tier, RIFT.steep) - 1) * b ** Math.max(0, Math.min(tier, RIFT.late) - RIFT.steep) * c ** Math.max(0, Math.min(tier, RIFT.far) - RIFT.late) * d ** Math.max(0, tier - RIFT.far);
export const riftHealth = (tier: number) => grown(RIFT.hp, tier);
export const riftBlow = (tier: number) => grown(RIFT.hit, tier);
/** The tiers its loose loot goes by (epics, blues and coin): slower past RIFT.late. */
export const riftLootTier = (tier: number) => Math.min(tier, RIFT.late) + Math.max(0, tier - RIFT.late) * RIFT_LOOT.late;
/** How often one of its guardian's rares is an epic instead. */
export const riftEpic = (tier: number) => Math.min(1, RIFT_LOOT.epic + RIFT_LOOT.epicStep * (riftLootTier(tier) - 1));

/** Whether a raid has a string of bosses on the way to its last (not Onyxia's, Gruul's or Magtheridon's lairs). */
const manyBosses = (k: ZoneKind) => k !== 'town' && (MAPS[k].bosses?.length ?? 0) > 2;
/** The bar filled by a kill: a whole pack is worth RIFT.pack whatever its size at your level, a rare elite RIFT.rare, a
 *  beast that leaves you be RIFT.passive; in a raid with a string of them, whose bar is longer, RIFT.raid of that, and one of its bosses RIFT.boss. */
export const riftWorth = (type: EnemyType, size: number, rare: boolean, zone: ZoneKind = 'town') =>
  isBoss(type) ? RIFT.boss : (rare ? RIFT.rare : !fightable(type) ? RIFT.passive : RIFT.pack / Math.max(1, size)) * (manyBosses(zone) ? RIFT.raid : 1);
