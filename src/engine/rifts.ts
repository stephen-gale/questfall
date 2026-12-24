// Dungeons and Nether Rifts (Steve 2026-12-23, 2026-12-24). The old world's dungeons are picked at the city's Meeting Stone as you
// level (STONE); the raids, and Outland's and Northrend's dungeons, are the rifts, the end game at level 60 (LADDER). Either is
// played the same (`isRift` in maps, State.rift): you step
// out among its mobs, fill the bar by killing enough of them, and the dungeon's own boss comes, its guardian; he's down,
// and a portal takes you home (sim.ts runs it; the numbers are RIFT in tuning.ts). This file finds where in a dungeon you
// step out.
import { rand } from './rng';
import { EPIC, type SetTier } from './loot';
import { isRift, MAPS } from './maps';
import { inTown } from './town';
import { isBoss, PASSIVE, PLAYER, RIFT, RIFT_LOOT, ZONE_LEVEL, type EnemyType } from './tuning';
import type { Vec } from './types';
import { CELL, standable, ZONES, type WildKind, type Zone, type ZoneKind } from './world';

/** Which places each Nether Rift number holds, in WoW's order (Steve 2026-12-24: "vanilla dungeons, vanilla raids, tbc dungeons,
 *  tbc raids, wotlk dungeons, wotlk raids ... each dungeon and raid also following wow sequencing"): each row's from its number
 *  till the next row's, a new set every ten (RIFT_LOOT.from). A raid not built yet may stand in it: till it's a zone, the
 *  last place before it that is holds its numbers. A new raid needs its zone's id here. */
export const LADDER: readonly (readonly [number, ...string[]])[] = [
  [1, 'moltencore'],
  [11, 'onyxiaslair'], [16, 'blackwinglair'],
  [21, 'zulgurub'], [24, 'ahnruins'], [27, 'ahntemple'],
  [31, 'naxxramas'],
  [41, 'ramparts', 'bloodfurnace', 'slavepens'], [42, 'underbog', 'manatombs', 'auchenai'], [43, 'oldhillsbrad', 'sethekk', 'shadowlab'], [44, 'shatteredhalls', 'steamvault', 'blackmorass'], [45, 'mechanar', 'botanica', 'arcatraz', 'magisters'],
  [46, 'karazhan'], [48, 'gruulslair'], [50, 'magtheridonslair'],
  [51, 'serpentshrine'], [56, 'tempestkeep'],
  [61, 'hyjalsummit'], [64, 'blacktemple'], [67, 'zulaman'], [69, 'sunwell'],
  [71, 'utgardekeep', 'nexus', 'azjolnerub'], [72, 'ahnkahet', 'draktharon', 'violethold'], [73, 'gundrak', 'hallsofstone', 'hallsoflightning'], [74, 'oculus', 'culling', 'utgardepinnacle'], [75, 'trialchampion', 'forgeofsouls', 'pitofsaron', 'hallsofreflection'],
  [76, 'naxxramas'], [78, 'obsidiansanctum'], [79, 'eyeofeternity'], [80, 'archavon'],
  [81, 'ulduar'], [91, 'trialcrusader'], [101, 'icecrowncitadel'], [110, 'icecrowncitadel', 'rubysanctum'],
];
const built = (k: string): k is WildKind => (ZONES as string[]).includes(k);
/** The places a rift number holds. */
export const placesAt = (tier: number): WildKind[] => {
  for (let i = LADDER.length - 1; i >= 0; i--) { const [from, ...ks] = LADDER[i], here = ks.filter(built); if (tier >= from && here.length) return here; }
  return [];
};
const RUNGS = new Set(LADDER.flatMap(([, ...ks]) => ks));
/** The last nine of the old world's dungeons, in WoW's order: Tier 0's from 50 to 59, and harder at 60, each more than the one before, for Tier 0.5
 *  (WoW's own upgrade of it, from the same dungeons). */
export const LATE: readonly string[] = ['blackrockdepths', 'lowerblackrock', 'diremauleast', 'diremaulwest', 'diremaulnorth', 'upperblackrock', 'crypt', 'stratholmeliving', 'stratholmedead'];
/** The dungeons picked at the Meeting Stone (Steve 2026-12-24), each open from its WoW level: every one no rift number holds, the
 *  old world's, in the order of their levels. */
export const STONE: WildKind[] = ZONES.filter(k => isRift(k) && !RUNGS.has(k)).sort((a, b) => ZONE_LEVEL[a] - ZONE_LEVEL[b] || LATE.indexOf(a) - LATE.indexOf(b));
/** The level of the newest thing at the Meeting Stone for a character: the last dungeon to open, then the late ones turning harder
 *  at 60 (0: none yet). It glows till you've been to it since (Steve 2026-12-24). */
export const stoneNewest = (level: number) => level >= RIFT.level ? RIFT.level : Math.max(0, ...STONE.map(k => ZONE_LEVEL[k]).filter(l => l <= level));
/** How hard a place is, on the scale of riftHealth and riftBlow: 1 as its mobs are outside; at 60 the late dungeons 1 to 9; Rift 1
 *  the next, 10, and so on up. */
export const hardOf = (tier: number, zone: ZoneKind, level: number) => tier > 0 ? tier + LATE.length : level >= RIFT.level ? Math.max(1, LATE.indexOf(zone) + 1) : 1;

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

/** The set a place's boss leaves pieces of, and how often (RIFT_LOOT): a rift's by its number; the late dungeons' Tier 0 below 60
 *  and Tier 0.5 at it; none from the rest. */
export const riftSet = (tier: number, zone: ZoneKind, level: number): { set: SetTier; chance: number } | null => {
  const L = RIFT_LOOT, late = LATE.indexOf(zone);
  if (tier > 0) return { set: 1 + L.from.filter(f => tier >= f).length as SetTier, chance: L.most };
  if (late < 0 || level < EPIC.from) return null;
  return level < RIFT.level ? { set: 0, chance: 1 } : { set: 1, chance: Math.min(L.most, L.set + L.setStep * late) };
};
/** (`tier` in these: how hard it is, hardOf.) How many times the health of a mob outside a tier's have, and how many times as hard they hit. */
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
