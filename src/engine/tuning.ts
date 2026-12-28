// Every number that shapes how combat feels, in one place. Distances in metres, times in seconds.
import type { ZoneId } from './maps/zones';
import { eachFar, FAR_LEVEL } from './maps/continents';
import { GUARDIANS, GUARDIAN_IDS, guardianIn, type GuardianId } from './guardians';
import { GARRISON, GARRISON_TYPES, guardsOf, type GarrisonType } from './garrison';
import { RIVALS, RIVAL_TYPES, type RivalType } from './rivals';
import { CLASS_SKILLS, GIVES, SKILLS, skillOf, strikes, type SkillId } from './skills';

export const TICK = 1 / 60;

/** Camps wake when you come within `wake` m, fall back asleep beyond `sleep` m if untouched, chase you up to `leash` m
 *  from home, notice you within `aggro` m, and come back `respawn` s after being cleared (once you're out of sight). */
/** The crypt's skeletons lie among the bones until you come close, then get up (a beat apart) before they fight. */
export const AWAKEN = { range: 9.5, time: 1.5, stagger: 0.45 };
/** Camp mobs waiting for you pace about their spot, as in WoW, so they look alive: a slow walk to a point up to `radius`
 *  m from home (where there's ground to stand on), then a pause of `wait` to `wait + waitMore` s, and again. */
/** The Hearthstone: its cast (seconds; no cooldown), and how far a hit sets the cast back. Quest givers are spoken to
 *  from within `talk` m. */
export const HEARTH = { cast: 2.5, pushback: 1, talk: 5 };
/** The big button pressed out of a fight uses a building within this many metres of its walls. */
export const USE = { reach: 3 };
/** Where a new character first stands in a settlement (`overlook` in town.ts): `pad` m in from the walls, `room` m clear
 *  of the buildings, every quest giver `near` to `far` m off, within `ahead` radians of the way you face and within `cone` either side of the way you face, as
 *  seen by the camera `back` m behind you (view.ts's CAM_BEHIND.back), which no building's `over` × its radius hides them from. */
export const OVERLOOK = { pad: 2.5, room: 1, near: 4, far: 17, ahead: 0.7, cone: 0.2, back: 15, over: 1 };
/** Falling, as WoW: Release Spirit and you rise as a ghost at the zone's graveyard (by its flight master; the
 *  tavern's door in the city), run back (`speed` × your pace, nothing sees you) and come back to life where you stand
 *  within `reach` m of your corpse, with `hp` of your health. No timer, no sickness. */
export const GHOST = { speed: 1.5, reach: 14, hp: 0.5 };

/** Quests: a zone offers one only if one of its mob areas holds enough of its mobs to do it there (SPREAD.quest); `easy`: the share of the count asked below level 6.
 *  Every zone's settlement has quests; the flight master's pick (State.questZone) pays `bonus` × their XP, the rest
 *  1 ÷ `bonus` of the quest table's (Steve 2026-12-17: the table's XP is the bonus zone's). `log`: the most quests on at
 *  once (taken, done or not yet handed in). `early`: below this level a quest (or a breadcrumb) gives at most `earlyMost` of a level's XP
 *  (Steve 2026-12-19: a playtester's first quest, the Marshal's boars, took them from level 2 to 5; a whole level each until 2026-12-25, when the first set handed in was three at once). */
export const QUEST = { easy: 0.5, ramp: { slay: [[1, 4], [4, 5], [6, 6], [10, 8], [20, 10]], collect: [[1, 3], [4, 4], [6, 5], [10, 6]] } as Record<string, [number, number][]>, lone: 0.75, xp: 260, bonus: 1.5, log: 9, early: 6, earlyMost: 0.5 }; // (easy: a gather or use quest's count below EASY.below; ramp: every slay and loot quest's count by level, [from level, count], never more than its own count times BOUNTY.more (Steve 2026-12-21: one ramp easing players in while they have few skills; past 20 it grows with the packs, about five of them a quest); lone: the share of it asked where the mobs stand alone, not in packs (Steve 2026-12-23); xp: an ordinary quest's, before its level: the breadcrumb and discoveries are shares of it)
/** Never a clean place to stop (Steve, 2026-12-15): a giver whose quest is handed in offers a follow-up at once (a fresh
 *  quest of the zone), up to `steps` in all while the zone has fresh ones; the quests move on once every giver has none
 *  left. Then a breadcrumb: reaching the zone they've moved to pays `crumb` × a quest's XP. Each reward is a choice of
 *  `rewards` items, shown on the quest's card before you take it (pick one on handing it in, WoW-style). */
/** Quests at your level (Steve, 2026-12-18: first "the first quests for the entry level or 1 over, then progressively
 *  harder", then "just do it based on my current level"): a quest's tier is that of the camps you'd fight it in
 *  (`questTier` in sim.ts; a boss the top, an outlaw `wanted`); a giver's quest is of the hardest tier whose mobs are no
 *  higher than you (`campLevel`), never above it or below it while any such are left, each tier below `below` × as
 *  likely again. */
export const RAMP = { tiers: 4, wanted: 2, below: 0.3, boss: 5, assault: 3 }; // (boss: on a settlement's board, where any quest of a zone may come up, a boss's this many times as likely as another, never in two sets running; assault: one on the other side's town or post, in the zones that have any, this many times as likely)
export const CHAIN = { steps: 6, crumb: 0.35, rewards: 3, deliver: 0.3, fight: 0.85, local: 5, localR: 45 };
// (fight: the chance a quest (not an errand) is to slay mobs or loot their bodies when objects in the world are also on
// offer, so with the errands about 3 in 4 are (Steve, 2026-12-17); deliver: the chance a giver's second step is an errand to someone out at a landmark, whose quests are the third;
// (a follow-up is never on the same mobs as the quest before it: freshQuest); local: how much
// likelier someone out at a landmark gives a quest on the mobs within localR m of it.)
/** A gather or use quest's things in the world: how near you must be to pick one up or use it, how far the camps within
 *  `alarm` m come at you for using one on their things, how many spare to a gather quest, how far apart, the ring round a
 *  camp they lie in, how far herbs keep from camps, how many of the quest's mobs a zone needs to have them by their
 *  camps, and how far off a delivery's landmark is (if one is). */
export const NODE = { scout: 12, reach: 3.2, alarm: 16, spare: 2, gap: 3.5, ring: [6, 11] as [number, number], campGap: 12, open: 26, camps: 4, far: 70,
  safe: 14, out: [12, 16, 20, 25] }; // safe: how far from every camp someone out at a landmark stands (its mobs' spots and CAMP.aggro, with room), stepping out from the landmark's edge by `out` m for it
/** Discovery XP (Steve, 2026-12-15): coming within `reach` m of a landmark's edge gives `xp` × a quest's XP and its name
 *  in a banner, once each visit (a zone's laid out afresh each flight, its landmarks with it). */
/** A Wanted quest's outlaw (Steve 2026-12-18, a WoW clip's Garrick Padfoot): `levels` over the quests' level, `hp` ×
 *  the health and `damage` × the blows of his kind, drawn `size` × bigger; his guard one of the zone's own, at its level.
 *  He stands at his landmark as you come within CAMP.wake of it, and goes once you're CAMP.sleep away and he's unhurt. */
export const WANTED = { levels: 1, hp: 2.4, damage: 1.25, size: 1.1 };
/** Rare elites (Steve, 2026-12-15; WoW's own, each in its own zone, 2026-12-23: rares.ts): one at most in a zone, `up` of the
 *  time, settled anew once `hold` s have been played (updateRare in sim.ts): its own name, `levels` above the rest, `hp` × the health and `damage` × the blows,
 *  drawn `size` × bigger, a silver winged frame; it always drops a blue (or the odd epic), and at level 60 is likelier to drop a piece of your epic set (EPIC.rare). */
export const RARE = { up: 1 / 3, hold: 1200, levels: 1, hp: 3, damage: 1.35, size: 1.33 };
/** Reputations (reputation.ts; 2026-12-24; `on` false takes all of it out: what's earned, the Reputation screen,
 *  achievements and titles). `steps`: the points each standing starts at, WoW's own. A quest earns `quest`
 *  with whoever's zone it's for; a dungeon's kills `kill` × what they're worth (riftWorth) and completing it `clear`, so
 *  three quests and a dungeon earn about the same, as they do everything else. Standings bring achievements and nothing else (Steve). */
export const REPUTATION = { on: true, steps: [0, 3000, 9000, 21000, 42000], quest: 500, kill: 8, clear: 500 };
/** Rival adventurers (rivals.ts, updateRival in sim.ts): from `level`, out in the wild zones (never a dungeon or
 *  rift), one comes for you after so many metres on foot or horse with nothing fighting you: `first` the first time,
 *  `every` (from, to) after. He comes running from `ahead` m off, out of sight, once nothing stands within `clear` m of you
 *  and you've `hp` of your health; turns on you within `near` m (a caster `far`), and gives up after `patience` s. If
 *  you're fighting something else he holds back at `wait` m till you're done. Away from you or your corpse, he's gone past
 *  `gone` m. He drops a green, a blue `blue` of the time; a rank gained, a blue as well. */
export const RIVAL = { on: false /* (out of the game for now, Steve 2026-12-23: true brings back the rivals, ranks and achievements) */, level: 10, first: 350, every: [1400, 2800] as const, ahead: 30, clear: 15, hp: 0.7, near: 6, far: 7.5, patience: 25, wait: 13, gone: 25, blue: 0.25, early: 0.8 };
/** Professions (professions.ts, gather.ts; Steve 2026-12-24: "Build out professions but don't enable in game yet. Have them
 *  ready to go"). `on: true` brings them in; while off nothing is earned, shown or saved.
 *  Materials: a quest handed in pays `quest` of its mobs' kind and `questGem` gems; a kill has `kill` of the chance of one (a rare elite or a
 *  quest's boss `big`, and at 60 a rare material); a vein, herb or fishing pool gives `node`, `spots` of them out in a zone
 *  at least `gap` m apart, picked by coming within `reach` m (a pool's `cast`), and back after `back` s.
 *  A gatherer's ranks come at `gather` brought in, each adding `rankYield`. The tiers open at `levels`.
 *  What's made costs `cost`; what it's worth: LINES in professions.ts, but for what goes off on a blow: `burn` and `drain`
 *  its chance, and `rally` (after `every` blows landed, the next `blows` hit harder: counted, never timed). */
export const PROFESSIONS = {
  on: false as boolean,
  levels: [5, 15, 30, 45, 60, 60] as const,
  quest: 6, questGem: 2, kill: 0.12, big: 3, rare: 1,
  node: [2, 4] as const, gem: 0.35, spots: { ore: 7, herb: 7, fish: 4 }, gap: 26, reach: 2.4, cast: 5, back: 600,
  gather: [40, 150, 400, 900, 2000] as const, rankYield: 0.1,
  cost: { main: [6, 8, 10, 14, 16, 20] as const, other: [2, 3, 3, 5, 5, 6] as const, coin: 0.5, forge: 1.25 },
  epic: { main: 30, other: 15, rare: 3, coin: 4, budget: [3.1, 9.4, 18.7] as const },
  glyphs: [15, 30, 50] as const, glyph: { damage: 0.12, cooldown: 0.15 },
  disenchant: { green: 1, blue: 3, epic: 8 }, transmute: 3, bag: 2,
  burn: 0.12, drain: 0.06, rally: { every: 40, blows: 10, heal: 0.05 },
};
/** Exploring (src/engine/explore.ts): each of a zone's named places found gives this share of the XP your
 *  level takes, rounded but never under 1 (Steve: XP at every level), once a visit. Very small (Steve, 2026-12-17: walking out of
 *  the city took him to level 3 when it was a tenth of a quest's XP): a whole zone explored is about a fifth of a level. */
export const DISCOVER = { xp: 0.005 };

/** How quest offers lean towards what you haven't done lately: a zone or quest's weight is 1 if it isn't among the
 *  last few (`zones`, `quests` long, most recent first), else 1 − (1 − floor) × regrow^rank, so the last one flown to
 *  or taken is still possible, just much less likely, and each step further back counts for less. Weighted at random,
 *  never a round: what comes next can't be read off what came before. */
export const FRESH = { zones: 5, quests: 8, zoneFloor: 0.15, questFloor: 0.1, regrow: 0.6 };
/** The flight master's gryphon (Steve 2026-12-17: "have gryphons fly you there in real time"): its speed (m/s), how far
 *  past a zone's edge it flies before the zone beyond comes in (in the clouds), and how high it flies and how far it
 *  takes to climb and come down (m; for the drawing: the engine is flat). */
export const FLIGHT = { speed: 34, past: 30, alt: 26, climb: 70 };

/** The highest level, for characters, mobs and gear alike. */
export const MAX_LEVEL = 60;
/** Levels go to 60 as WoW's (Steve 2026-12-17, the zones at WoW's own levels): everything that grows with level grows at
 *  the pace it did when the cap was 30, so level 60 is as strong as 30 was and every two levels are one of then
 *  (`pace`: 1 at level 1, 30 at 60). Ability, style and other unlock levels were moved to 2L − 2 (Rend 6 → 10), but
 *  WoW's own where it has them: Tame Beast, the Searing Totem and the Voidwalker 10, the Succubus 20, the Felhunter 30, riding 40. */
export const pace = (level: number) => 1 + (level - 1) * 29 / 59;
/** How long a level takes (Steve 2026-12-20: XP from mobs felt too low at level 7, "have it feel the same as before 7"):
 *  from level `from`, `quests` quests' XP at your level (Normal's mobs are your level), so every level after takes
 *  the same (most of a set of three quests with their kills, or ~150 kills alone). Before it, EARLY_XP. */
export const LEVELLING = { from: 10, quests: 2.8, kill: 0.5, ease: [5, 20] as const, longer: [20, 59, 2] as const }; // (longer: from the first level to the second each takes a little longer than the last, the second this many times as long as the first: about 2% a level, Steve 2026-12-25;
// kill: a kill's XP, of what the first levels get: Steve 2026-12-25, levels flew by on kills alone; ease: down to it a little each level between these, so the XP you see a kill give hardly moves: at level 6 all at once, on top of a level 5 costing 3.4 of level 4, was a wall; quests: 2.8, Steve 2026-12-20: kills worth ARPG.kill × as much, the level a little longer so the pace holds)
/** XP shown ten times what it was (Steve 2026-12-20: "1 XP a kill doesn't seem right"): ARPG.xp and EARLY_XP carry it; a
 *  character or run saved before has its XP multiplied up on loading (profile.ts, runSave.ts). */
export const XP_SCALE = 10;

/** The levels each old zone rises through with you (Steve 2026-12-27: "level with you to a point. E.g. Westfall could be
 *  10-17"): every mob in it is your level, but never below the first nor above the second. WoW Classic's own ranges ("Zones
 *  by level (Classic)", warcraft.wiki.gg), stopping three short of WoW's top, as a zone stays white two levels past its last; those
 *  WoW runs to 60 stop at 58, still white at 60 (the rest stay low there: Steve 2026-12-26). */
const RANGE = {
  plains: [1, 9], dunmorogh: [1, 9], teldrassil: [1, 9], tirisfal: [1, 9], durotar: [1, 9], mulgore: [1, 9], eversong: [1, 9], azuremyst: [1, 9],
  westfall: [10, 17], darkshore: [10, 17], lochmodan: [10, 17], silverpine: [10, 17], ghostlands: [10, 17], bloodmyst: [10, 17], barrens: [10, 22],
  redridge: [15, 22], canyons: [15, 24], moonwood: [18, 27], haunted: [18, 27], wetlands: [20, 27], hillsbrad: [20, 32], thousandneedles: [25, 32],
  alterac: [30, 37], arathi: [30, 37], desolace: [30, 37], jungle: [30, 42], dustwallow: [35, 42], badlands: [35, 42], swamp: [35, 42],
  hinterlands: [40, 47], forest: [40, 47], desert: [40, 47], searinggorge: [45, 47], blastedlands: [45, 52], cove: [45, 52], crater: [48, 52], felwood: [48, 52],
  peaks: [50, 55], plague: [51, 55], epl: [53, 58], snow: [55, 58], deadwind: [55, 58], silithus: [55, 58], moonglade: [55, 58], enclave: [55, 58],
} satisfies Partial<Record<ZoneId, [number, number]>>;
const lowest = Object.fromEntries(Object.entries(RANGE).map(([k, [from]]) => [k, from])) as Record<keyof typeof RANGE, number>;
/** The highest level a zone rises to (`RANGE`); one that isn't here keeps its `ZONE_LEVEL`. */
export const ZONE_TOP: Partial<Record<ZoneId, number>> = Object.fromEntries(Object.entries(RANGE).map(([k, [, to]]) => [k, to]));
/** The level a zone starts at: the lowest of its range, or the one level of Outland's and Northrend's. A dungeon's is the level it opens at (rifts.ts). */
export const ZONE_LEVEL: Record<ZoneId, number> = {
  ragefire: 13, wailingcaverns: 17, cave: 17, shadowfang: 22, blackfathom: 24, stockade: 24, gnomeregan: 29, razorfenkraul: 29, scarletgraveyard: 28, scarletlibrary: 33, scarletarmoury: 35, scarletcathedral: 36,
  razorfendowns: 37, uldaman: 41, zulfarak: 44, maraudon: 46, sunkentemple: 50, blackrockdepths: 52, lowerblackrock: 55, upperblackrock: 57, diremauleast: 55, diremaulwest: 57, diremaulnorth: 57,
  crypt: 58, stratholmeliving: 58, stratholmedead: 58,
  ...eachFar(() => FAR_LEVEL), ...lowest,
};


/** Paths are the player's (Steve, 2026-12-17): no mob stands, rises or paces within `clear` m of a road as drawn (each
 *  road cell a disc `r` × the 4 m cell across, round its middle). Only one chasing you, or going home after, crosses one. */
export const ROAD = { r: 0.85, clear: 1.5 };
export const WANDER = { radius: 7, near: 0.35, speed: 1.1, wait: 2.5, waitMore: 5 }; // (each walk goes to a spot `near`..1 × radius from home)
/** How fast a mob walks when nothing's the matter, pacing about its spot or on patrol, m/s: what its legs cover at an easy walk (Steve 2026-12-28: patrols'
 *  "footsteps are too quick"). The short-legged go slower, or their feet would patter. */
const SHORT_LEGS = new Set<EnemyType>(['imp', 'guardgnome', 'gnome', 'magegnome', 'radguard', 'sparkwright', 'plaguegnome', 'gundwarf', 'guarddwarf', 'ironguard', 'ironrunner', 'firebinder', 'irondwarf', 'goblin', 'goblincaster', 'gorilla', 'makrura', 'gorloc', 'mechagnome', 'ganarg', 'warboar']);
export const strollOf = (t: EnemyType) => SHORT_LEGS.has(t) ? 0.6 : WANDER.speed;
/** Those that settle now and then when left alone (Steve, 2026-12-27: "All"): one stay in so many (`share`) they keep where they are for `least` to `least + more` s, lying down or sat by the fire (what it looks like is habits.ts's). */
export const RESTS = { share: 0.16, least: 16, more: 26, who: new Set<EnemyType>(['wolf', 'worg', 'canyonwolf', 'silvermane', 'fox', 'hyena', 'lion', 'lioness', 'tiger', 'panther', 'lynx', 'frostsaber', 'stag', 'talbuk', 'ram', 'zhevra',
  'bandit', 'woodbandit', 'footpad', 'banditmage', 'orc', 'orccaster', 'felorc', 'troll', 'trollaxe', 'trollhexer', 'foresttroll', 'foresttrollaxe', 'sandtroll', 'icetroll', 'drakkari', 'tauren', 'taurencaster', 'gnoll', 'gnollbrute', 'gnollmystic', 'goblin', 'goblincaster', 'hobgoblin', 'quilboar',
  'vrykul', 'ironguard', 'firebinder', 'irondwarf', 'crusader', 'buccaneer', 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletminer', 'scarletpeasant', 'argent', 'durnholde', 'broken', 'gnome', 'wolvar']) };
/** Patrols (Steve 2026-12-27: "Have mobs patrol like in wow"; patrols.ts): this `share` of the camps walk a beat, folk out in the zones, beasts
 *  that live `alone`, and a dungeon's or raid's packs (`deep`); a rare elite always does. Out `arm` m each way from their spot in legs of `leg` m, each
 *  bending up to half of `bend` rad either way, `least` m from end to end or they stay put. At a stroll (`strollOf`), standing `stop` s at each end; one
 *  who has fallen behind catches up at `catch` × that, the rest slowing if he's over `lag` m off. Kept `apart` m from other mobs' spots (so one pull isn't always
 *  two), `boss` m from a boss, `door` m from a dungeon's way in and `town` m from a settlement, and off the roads (ROAD). */
export const PATROL = { share: { folk: 0.3, alone: 0.15, deep: 0.3 }, arm: { out: 24, deep: 18 }, leg: 4, bend: 0.7, least: 16, stop: 3, catch: 1.35, lag: 2.5, apart: 7.5, boss: 18, door: 24, town: 10 };
/** WoW's mob areas (Steve, 2026-12-16): each kind wanders alone, `count` to an area (a map's pocket), at least `gap` m apart where
 *  there's room, within `reach` m of the area's camp spots; none within `lair` m of the boss's lair.
 *  On foot (looked at out to `walk` m) it's no more than `round` × as far as straight there, so none is through a wall.
 *  One that notices you or is hit brings any of its area within `link` m (WoW's social pull: two that wandered close
 *  come together). They pace further about their spot than a camp's (`wander`). A lone one cleared drops a green `loot` ×
 *  as often as a camp did, and turns out a rare elite `rare` × as often; the area's cheer is for clearing all of it.
 *  An area a quest is done in has at least `quest` × the kills it needs on average (its need over its drop chance), so
 *  clearing the one area once nearly always does it (Steve, 2026-12-18): more than `count` where a quest asks for it. */
export const SPREAD = { quest: 1.25, count: 10, gap: 18, reach: 30, round: 1.5, walk: 120, lair: 18, link: 5, wander: 4, loot: 0.3, few: 3 }; // (few: an area left with this many camps or fewer by its neighbours is filled again, closer in)
export const CAMP = { wake: 50, sleep: 65, /* (Last Stand: the high camera sees ~35 m round you; was 90, 110) */ aggro: 7.5, leash: 22, respawn: 60, jitter: 0.25, rise: 1.2 }; // (wake: far off, out in the haze, so camps are already standing there when they come into view; Steve 2026-12-17 wanted mobs seen from further: 48 → 90 m) // respawn: s after it was killed that each enemy comes back on its own spot, wherever you are (Steve, 2026-12-17: by time, not distance), give or take `jitter` of it; one coming back in sight rises out of the ground over `rise` s
/** Bodies (Steve, 2026-12-17, as WoW): one with quest items in it lies till you loot it; Loot within `reach` of one takes
 *  every such body within `aoe` (AoE loot). A body with nothing in it (or looted) is done with after `fade` s: the
 *  screen keeps it lying there (view.ts BODIES). */
export const CORPSE = { reach: 4.5, aoe: 14, fade: 4 };
/** Thrown by the blow that kills it (Steve, 2026-12-23): a heavy blow or a crit sends the dead flying about `dist` m (by
 *  how light it is: its `knockScale`, nothing under `least` leaves the ground), up to `high` m up, down again `air` s
 *  later, fanned out by up to `fan` rad, then skidding on with `skid` of its speed. */
export const THROW = { dist: 3.4, high: 1.2, air: 0.5, least: 0.25, most: 1.6, fan: 0.35, skid: 0.35 };
/** Treasure chests (Steve, 2026-12-18): each wild zone has `spots` set places one may stand (chests.ts). Once one's
 *  opened (run within `reach` of it), after `cooldown` s (give or take `jitter` of it, wherever you are) there's
 *  `chance` of a fresh one at another of its spots, else another wait. In it one item: a green, or a blue by `blue`. */
export const CHEST = { spots: 6, reach: 2, away: 40, cooldown: 420, jitter: 0.3, chance: 0.6, blue: 0.35, gap: 45 }; // (reach: right by it, so it's seen to open; away: it never appears nearer you than this)

export const PLAYER = {
  radius: 0.45,
  hp: 100,
  speed: 6.2, // (5.6 till Steve 2026-12-19 found movement sluggish)
  accel: 90, // reach full speed in ~0.07 s (was 45)
  decel: 110, // stop in ~0.06 s (was 60)
  turn: 32, // radians per second towards where you're going: about-face in 0.1 s (was 20)
  blockSpeed: 0.4, // fraction of speed while blocking
  hurtInvuln: 0.35,
  regenAfter: 5, // seconds without being hurt before health comes back
  most: 0.7, // no one blow takes more than this share of all your health (a raid boss's charge killed a Mage in his own set outright)
  regen: 8, // health per second
  regenShare: 0.04, // or this share of it all, if that's more (a raid's set holds ten times a level 60's health, so 8 a second was over four minutes)
};

/** Auto-aim: the nearest enemy within this range, favouring the one you're pushing towards. */
export const AIM_RANGE = 4.5;

export const CHARGE = {
  cooldown: 4, first: 0.6, // (first: at level 1, with nothing else to press, × this: Steve's new players)
  range: 14, // finds a target this far away
  min: 0, // and no nearer
  speed: 24,
  noTargetDist: 4,
  maxTime: 0.5,
  damage: 30,
  stun: 1.1,
  knock: 5,
  hitstop: 0.08,
  recover: 0.2,
};

/** A parried enemy's stagger (a hit of yours it parried doesn't stagger it: this is when you parry its blow). */
export const PARRY = { stagger: 0.5 };

// ── WoW-style combat ──────────────────────────────────────────────────────────────────────────────────────────
// Auto attack swings on a timer at whoever you've attacked while they're in reach; abilities spend rage and share a
// global cooldown (GCD); Heroic Strike and Cleave replace your next main-hand swing instead. Every style and weapon
// deals the same auto-attack damage over time (a test checks); they differ in how it comes.
export type Style = 'shield' | 'two' | 'dual';
export type Weapon = 'sword' | 'axe' | 'mace' | 'spear' | 'dagger' | 'fist' | 'bow' | 'crossbow' | 'gun' | 'staff' | 'wand';
/** Auto attack by style: seconds between swings and damage per swing (level 1, a level-1 weapon). Dual wield swings
 *  both blades, the off hand for half (its timer half a swing behind). */
export const AUTO: Record<Style, { speed: number; damage: number; off?: number }> = {
  shield: { speed: 1.8, damage: 43 },
  two: { speed: 2.8, damage: 67 },
  dual: { speed: 1.8, damage: 29, off: 14.5 },
};
/** A swing's animation: the hit lands after `windup`; he can't move until `recover` is over. `reach` is added to both
 *  radii. `caught`: the share of a swing that others take, with a talent that has it catch them. */
/** The styles' trade: two-handed and dual wield deal more (everything: swings and abilities) and take more than
 *  weapon and shield, which keeps its block and the best parry (as WoW's Defensive against Battle and Berserker). */
export const STYLE_RISK: Record<Style, { dealt: number; taken: number }> = { shield: { dealt: 1, taken: 1 }, two: { dealt: 1.15, taken: 1.15 }, dual: { dealt: 1.15, taken: 1.15 } };
export const SWING = { windup: 0.16, recover: 0.26, reach: 1.7, knock: 2, hitstop: 0.05, caught: 0.5 };
/** Weapon types: `speed` (slower swings hit harder by as much: damage over time stays the same), and what each adds to
 *  auto attacks: a sword's and an axe's crit chance, a mace's
 *  chance to stagger (not a boss), a spear's reach, a fist weapon's chance that its hand strikes `again` at once. */
export const WEAPON_TYPES: Record<Weapon, { speed: number; crit: number; stagger: number; reach: number; again?: number }> = {
  sword: { speed: 1, crit: 0.05, stagger: 0, reach: 0 },
  axe: { speed: 1.1, crit: 0.05, stagger: 0, reach: 0 },
  mace: { speed: 1.2, crit: 0, stagger: 0.1, reach: 0 },
  spear: { speed: 1, crit: 0, stagger: 0, reach: 1.2 },
  dagger: { speed: 0.75, crit: 0.03, stagger: 0, reach: 0 }, // (quick, light stabs)
  fist: { speed: 0.9, crit: 0, stagger: 0, reach: 0, again: 0.05 },
  // Ranged (the Archer's Auto Shot; `speed` as for swings: slower shots hit harder by as much, and no more than that, as a Hunter's race settles which they shoot)
  bow: { speed: 1, crit: 0, stagger: 0, reach: 0 },
  gun: { speed: 1.15, crit: 0, stagger: 0, reach: 0 },
  crossbow: { speed: 1.35, crit: 0, stagger: 0, reach: 0 },
  // The Mage's Shoot, the same way: a wand as a bow, a staff slower and harder (and the Druid's, swung in both hands)
  wand: { speed: 1, crit: 0, stagger: 0, reach: 0 },
  staff: { speed: 1.35, crit: 0.03, stagger: 0, reach: 0 },
};
/** The swings' animations by style (they take turns; the off hand has its own), and Heroic Strike's and Cleave's. */
export interface Clip { clip: string; from: number; impact: number; to: number }
/** The Universal Animation Library's attacks, retargeted onto KayKit's rig (scripts/ual.mjs): its overhand sword cut
 *  (the second flourish after `to` left out), and its cross and jab. */
const UAL_SWORD: Clip = { clip: 'UAL_Sword_Attack', from: 0.05, impact: 0.46, to: 0.78 };
const UAL_CROSS: Clip = { clip: 'UAL_Punch_Cross', from: 0.1, impact: 0.24, to: 0.85 };
const UAL_JAB: Clip = { clip: 'UAL_Punch_Jab', from: 0.08, impact: 0.18, to: 0.75 };
/** What a mob's own attack clip gives way to every other blow (src/ui/view.ts), where its model has the clip. */
export const UAL_ATTACKS: Record<string, Clip[]> = {
  '1H_Melee_Attack_Chop': [UAL_SWORD], '1H_Melee_Attack_Slice_Diagonal': [UAL_SWORD], '1H_Melee_Attack_Stab': [UAL_SWORD],
  Dualwield_Melee_Attack_Slice: [UAL_SWORD], Dualwield_Melee_Attack_Chop: [UAL_SWORD], Dualwield_Melee_Attack_Stab: [UAL_SWORD],
  Unarmed_Melee_Attack_Punch_A: [UAL_CROSS, UAL_JAB],
};
export const SWING_CLIPS: Record<Style, { main: Clip[]; off?: Clip; heroic: Clip; cleave: Clip }> = {
  shield: {
    main: [{ clip: '1H_Melee_Attack_Slice_Diagonal', from: 0.2, impact: 0.42, to: 0.85 }, { clip: '1H_Melee_Attack_Slice_Horizontal', from: 0.1, impact: 0.3, to: 0.8 }, UAL_SWORD],
    heroic: { clip: '1H_Melee_Attack_Chop', from: 0.2, impact: 0.55, to: 1.0 }, cleave: { clip: '1H_Melee_Attack_Slice_Horizontal', from: 0.05, impact: 0.28, to: 0.85 },
  },
  two: {
    main: [{ clip: '2H_Melee_Attack_Slice', from: 0.12, impact: 0.38, to: 0.85 }, { clip: '2H_Melee_Attack_Chop', from: 0.35, impact: 0.72, to: 1.3 }],
    heroic: { clip: '2H_Melee_Attack_Chop', from: 0.3, impact: 0.72, to: 1.35 }, cleave: { clip: '2H_Melee_Attack_Slice', from: 0.05, impact: 0.38, to: 0.9 },
  },
  dual: {
    main: [{ clip: 'Dualwield_Melee_Attack_Slice', from: 0.3, impact: 0.55, to: 0.95 }, { clip: 'Dualwield_Melee_Attack_Chop', from: 0.3, impact: 0.55, to: 0.8 }, UAL_SWORD],
    off: { clip: 'Dualwield_Melee_Attack_Chop', from: 0.62, impact: 0.85, to: 1.15 },
    heroic: { clip: 'Dualwield_Melee_Attack_Stab', from: 0.15, impact: 0.38, to: 0.8 }, cleave: { clip: 'Dualwield_Melee_Attack_Slice', from: 0.2, impact: 0.55, to: 1.0 },
  },
};
/** A hand in a fist weapon punches, whatever the style: the right hand's blows, and the left's. */
export const PUNCHES: { main: Clip[]; off: Clip } = {
  main: [{ clip: 'Unarmed_Melee_Attack_Punch_A', from: 0.08, impact: 0.48, to: 1.1 }, { clip: 'Unarmed_Melee_Attack_Punch_B', from: 0.05, impact: 0.46, to: 1 }],
  off: { clip: 'Dualwield_Melee_Attack_Chop', from: 0.62, impact: 0.85, to: 1.15 }, // (KayKit's punches are both the right hand's)
};
/** Abilities, learned by level. Damage is in units of a normal swing (43 at level 1 with a level-1 weapon; × the
 *  style's `ABILITY_SCALE`). Heroic Strike and Cleave go on your next main-hand swing (no rage from that swing); the
 *  rest are instant on the GCD. */
export type AbilityId = 'heroic' | 'charge' | 'cleave' | 'rend' | 'sunder' | 'thunderclap' | 'overpower' | 'execute'
  | 'arcane' | 'concussive' | 'multishot' | 'sting' | 'mark' | 'pierce' | 'pet' | 'trap' | 'rapidfire' | 'killshot' // (the Archer's; pierce now only as the Mage's Wand Specialization's twin)
  | 'fireblast' | 'frostbolt' | 'missiles' | 'ignite' | 'weakness' | 'wandspec' | 'nova' | 'icelance' | 'pyroblast' // (the Mage's)
  | 'cheapshot' | 'sinister' | 'bladeflurry' | 'garrote' | 'expose' | 'riposte' | 'fanofknives' | 'eviscerate' // (the Rogue's)
  | 'mindflay' | 'mindblast' | 'holynova' | 'swpain' | 'weaving' | 'pwshield' | 'psychicscream' | 'smite' | 'holyfire' // (the Priest's)
  | 'deathcoil' | 'shadowbolt' | 'rainoffire' | 'corruption' | 'shadowvuln' | 'demon' | 'howl' | 'shadowburn' | 'drainsoul' // (the Warlock's)
  | 'hammerjustice' | 'judgement' | 'sealcommand' | 'consecration' | 'crusader' | 'reckoning' | 'holywrath' | 'hammerwrath' // (the Paladin's)
  | 'frostshock' | 'lightningbolt' | 'chainlightning' | 'flameshock' | 'stormstrike' | 'searing' | 'earthbind' | 'earthshock' | 'elemastery' // (the Shaman's)
  | 'pounce' | 'claw' | 'swipe' | 'rake' | 'faeriefire' | 'shred' | 'roar' | 'bite' // (the Druid's)
  | 'gravegrip' | 'rimestrike' | 'marrowcleave' | 'blightstrike' | 'gravechill' | 'grimanswer' | 'reap' | 'throttle' | 'creepingrot' | 'thrall' // (the Death Knight's)
  | SkillId // (each class's later skills, made of parts: skills.ts)
  | 'pummel' | 'scatter' | 'kick' | 'rebuke' | 'bash' | 'counterspell' | 'silence' | 'spelllock' | 'windshear'; // (the interrupts: Pummel and Scatter Shot, and their twins)
export const ABILITY_IDS: AbilityId[] = ['heroic', 'charge', 'cleave', 'rend', 'thunderclap', 'overpower', 'execute', 'pummel']; // (the buttons; Sunder Armor is a passive, below)
/** The Archer's, in the order of the keys 1–8 (as ABILITY_IDS is the Knight's). */
export const ARCHER_IDS: AbilityId[] = ['arcane', 'concussive', 'multishot', 'sting', 'trap', 'rapidfire', 'killshot', 'scatter'];
/** The Mage's (Classic WoW's mage spells), each the twin of an Archer's move in the same place. */
export const MAGE_IDS: AbilityId[] = ['fireblast', 'frostbolt', 'missiles', 'ignite', 'nova', 'icelance', 'pyroblast', 'counterspell'];
/** The Rogue's (Classic WoW's rogue moves), each the twin of a Warrior's in the same place, in the order of ABILITY_IDS. */
export const ROGUE_IDS: AbilityId[] = ['sinister', 'cheapshot', 'bladeflurry', 'garrote', 'fanofknives', 'riposte', 'eviscerate', 'kick'];
/** The Priest's, Warlock's and Shaman's (each the Hunter's twin, in the order of ARCHER_IDS), and the Paladin's and
 *  Druid's (the Warrior's twins, in the order of ABILITY_IDS): docs/mechanics.md. */
export const PRIEST_IDS: AbilityId[] = ['mindblast', 'smite', 'holynova', 'swpain', 'psychicscream', 'mindflay', 'holyfire', 'silence']; // (Smite her first spell, a holy caster: Steve 2026-12-19)
export const WARLOCK_IDS: AbilityId[] = ['shadowbolt', 'deathcoil', 'rainoffire', 'corruption', 'howl', 'shadowburn', 'drainsoul', 'spelllock'];
export const SHAMAN_IDS: AbilityId[] = ['lightningbolt', 'frostshock', 'chainlightning', 'flameshock', 'earthbind', 'earthshock', 'elemastery', 'windshear'];
export const PALADIN_IDS: AbilityId[] = ['judgement', 'hammerjustice', 'sealcommand', 'consecration', 'holywrath', 'reckoning', 'hammerwrath', 'rebuke'];
export const DRUID_IDS: AbilityId[] = ['claw', 'pounce', 'swipe', 'rake', 'roar', 'shred', 'bite', 'bash'];
/** The Death Knight's: the Warrior's twins, but Death Grip drags its target to him. */
export const DREADKNIGHT_IDS: AbilityId[] = ['rimestrike', 'gravegrip', 'marrowcleave', 'blightstrike', 'gravechill', 'grimanswer', 'reap', 'throttle'];
/** Every class's first eight, whose places say what they do: the spender, the builder, the multi-target move, the DoT,
 *  the area control, then the three that pop up (a proc, the finisher, the interrupt). */
export const CLASS_CORE = { knight: ABILITY_IDS, archer: ARCHER_IDS, mage: MAGE_IDS, rogue: ROGUE_IDS, priest: PRIEST_IDS, warlock: WARLOCK_IDS, paladin: PALADIN_IDS, shaman: SHAMAN_IDS, druid: DRUID_IDS, dreadknight: DREADKNIGHT_IDS } as const;
/** Everything with a button a class can learn: those eight, then its later skills (skills.ts). Which of them are on the
 *  buttons is the player's to choose (src/ui/loadout.ts). */
export const CLASS_ABILITIES = Object.fromEntries(Object.entries(CLASS_CORE).map(([c, ids]) => [c, [...ids, ...CLASS_SKILLS[c as keyof typeof CLASS_CORE]]])) as Record<keyof typeof CLASS_CORE, AbilityId[]>;
export type ClassKey = keyof typeof CLASS_ABILITIES;
/** Each of the Mage's spells and passives, and the Archer's move it works as (the same numbers, the same rules; Arcane
 *  Explosion and Frost Nova go off round her rather than at a target or as a trap: sim.ts). */
export const TWIN: Partial<Record<AbilityId, AbilityId>> = {
  fireblast: 'arcane', frostbolt: 'concussive', missiles: 'multishot', ignite: 'sting', weakness: 'mark', wandspec: 'pierce',
  nova: 'trap', icelance: 'rapidfire', pyroblast: 'killshot',
  // The Rogue's, on the Warrior's moves: Cheap Shot rushes in as Charge, Eviscerate finishes as Execute.
  cheapshot: 'charge', sinister: 'heroic', bladeflurry: 'cleave', garrote: 'rend', expose: 'sunder', riposte: 'overpower', fanofknives: 'thunderclap', eviscerate: 'execute',
  // The Priest's, Warlock's and Shaman's on the Hunter's (Psychic Scream and Howl of Terror sprung round them at once, as
  // Frost Nova; Power Word: Shield a shield of her own; the Warlock's demon and the Shaman's totem are the pet).
  smite: 'concussive', mindblast: 'arcane', holynova: 'multishot', swpain: 'sting', weaving: 'mark', psychicscream: 'trap', mindflay: 'rapidfire', holyfire: 'killshot',
  deathcoil: 'concussive', shadowbolt: 'arcane', rainoffire: 'multishot', corruption: 'sting', shadowvuln: 'mark', demon: 'pet', howl: 'trap', shadowburn: 'rapidfire', drainsoul: 'killshot',
  frostshock: 'concussive', lightningbolt: 'arcane', chainlightning: 'multishot', flameshock: 'sting', stormstrike: 'mark', searing: 'pet', earthbind: 'trap', earthshock: 'rapidfire', elemastery: 'killshot',
  // The Paladin's and Druid's on the Warrior's (Hammer of Justice thrown, not a rush: Steve).
  hammerjustice: 'charge', judgement: 'heroic', sealcommand: 'cleave', consecration: 'rend', crusader: 'sunder', reckoning: 'overpower', holywrath: 'thunderclap', hammerwrath: 'execute',
  // The Death Knight's on the Warrior's, his thrall the pet.
  gravegrip: 'charge', rimestrike: 'heroic', marrowcleave: 'cleave', blightstrike: 'rend', creepingrot: 'sunder', grimanswer: 'overpower', gravechill: 'thunderclap', reap: 'execute', throttle: 'pummel', thrall: 'pet',
  // The interrupts: the melee classes' as Pummel, the casters' as the Hunter's Scatter Shot.
  kick: 'pummel', rebuke: 'pummel', bash: 'pummel', counterspell: 'scatter', silence: 'scatter', spelllock: 'scatter', windshear: 'scatter',
  pounce: 'charge', claw: 'heroic', swipe: 'cleave', rake: 'rend', faeriefire: 'sunder', shred: 'overpower', roar: 'thunderclap', bite: 'execute',
};
/** A class's own move (or passive) that works as the base class's `id` (the move itself for the Warrior and Hunter). */
export const ownMove = (cls: ClassKey | undefined, id: AbilityId): AbilityId =>
  ([...CLASS_ABILITIES[cls ?? 'knight'], ...PASSIVES[cls ?? 'knight']] as AbilityId[]).find(x => x !== id && TWIN[x] === id) ?? id;
/** Ranks (Steve 2026-12-18: "buy ranks of skills to keep the damage increasing, giving them a reason to come back to the
 *  city every 2 levels all the way to 60"), as WoW's: each button ability gets a new rank every `every` levels from the
 *  one it's learnt at (Classic's ranks come every 6 to 10 levels; the abilities' learn levels stagger them, so something
 *  comes to train about every two levels), bought only at the class's trainer in the city for what a new ability of
 *  that level costs (MONEY.train). An ability grows with your level until its next rank comes out, then holds there
 *  (its level's share of the damage, `RUN.hp` a six-pace step) until that rank is trained. The traps and fears
 *  (Frost Trap and its twins) deal no damage, so they have one rank, as do the passives. */
export const RANK = { every: 8, unranked: ['trap', 'pummel', 'scatter'] as AbilityId[],
  /** What each rank past the first adds besides damage (Steve 2026-12-18, as WoW's ranks lengthen Hammer of Justice's
   *  stun and Thunder Clap's slow): Charge's stun (s) and Thunder Clap's and Concussive Shot's slows (s), and the rage
   *  (Focus, Mana) Charge and Concussive Shot give. Their twins likewise. */
  extra: { stun: 0.1, slow: 1, daze: 0.5, gain: 1 } };
/** The levels an ability's ranks come at (rank 1 first: the level it's learnt at). Every rank past the first comes at an
 *  even level (Steve 2026-12-18: "level requirements for skills always even numbers so they're easier to remember"), so
 *  those learnt at level 1 get theirs at 10, 18, 26 … */
export const rankLevels = (id: AbilityId): number[] => {
  const from: number = ABILITIES[id].level, out = [from];
  const k = skillOf(id);
  if (RANK.unranked.includes(TWIN[id] ?? id) || (k && !strikes(k)) || Object.values(PASSIVES).some(ps => (ps as readonly AbilityId[]).includes(id))) return out;
  const second = (ABILITIES[id] as { rank2?: number }).rank2 ?? (ABILITIES[TWIN[id] ?? id] as { rank2?: number }).rank2; // (its own phase, so something comes every two levels: ABILITIES' rank2)
  for (let l = second ?? from + RANK.every + (from % 2); l <= 60; l += RANK.every) out.push(l);
  return out;
};
/** How many ranks of an ability a level allows. */
export const ranksAt = (id: AbilityId, level: number) => rankLevels(id).filter(l => l <= level).length;
/** The other way: the Archer's move, and the Mage's spell that works as it. */
export const MAGE_OF: Partial<Record<AbilityId, AbilityId>> = Object.fromEntries([...MAGE_IDS, 'weakness', 'wandspec'].map(m => [TWIN[m as AbilityId], m]));
/** Learned by level but with no button: Sunder Armor (Heroic Strike sunders), Hunter's Mark (Arcane Shot marks), Tame
 *  Beast (the Hunter's pet, in Piercing Shots' old place; the Mage's Wand Specialization still works as Piercing Shots). */
export const PASSIVES = {
  knight: ['sunder'] as AbilityId[], archer: ['mark', 'pet'] as AbilityId[], mage: ['weakness', 'wandspec'] as AbilityId[], rogue: ['expose'] as AbilityId[],
  priest: ['weaving', 'pwshield'] as AbilityId[], warlock: ['shadowvuln', 'demon'] as AbilityId[], paladin: ['crusader'] as AbilityId[], shaman: ['stormstrike', 'searing'] as AbilityId[], druid: ['faeriefire'] as AbilityId[], dreadknight: ['creepingrot', 'thrall'] as AbilityId[],
} as const;
/** The passives are bought at the class trainer like any ability (Steve 2026-12-21: "nothing auto acquired"), all but
 *  Summon Demon, the Warlock's from level 1 as Charge is the Warrior's. */
export const OWN_PLACE: readonly AbilityId[] = ['demon'];
/** How many levels you go without seeing your trainer before a visit goes in your quests (Steve 2026-12-28: "We shouldn't nudge players every level"). */
export const TRAINER_CALL = 4;
/** Everything a class's trainer teaches: its abilities, then its passives. */
export const TRAINED = (cls: keyof typeof CLASS_ABILITIES): AbilityId[] => [...CLASS_ABILITIES[cls], ...PASSIVES[cls].filter(id => !OWN_PLACE.includes(id))];
// (Every pop-up, the interrupts too, is free, so what pops up can always be used: Steve 2026-12-23.)
/** Talents (talentTrees.ts): the blows a Flurry lasts, the hits an Enrage does, a crit's wound (its ticks, and seconds
 *  between them), how long an auto attack's stun lasts (s), and what share of your health counts as badly hurt. */
export const FLURRY = 3, ENRAGE = 8, WOUND = { ticks: 4, every: 1 }, PROC_STUN = 1.5, LOW = 0.35;
export const ABILITIES = {
  heroic: { name: 'Heroic Strike', level: 2, rank2: 8, rage: 15, bonus: 0.9 }, // + this many swings' damage
  charge: { name: 'Charge', level: 1, rage: -GIVES }, // gives rage (the resource builder, from level 1)
  cleave: { name: 'Cleave', level: 8, rage: 20, bonus: 0.9, targets: 4, radius: 2.8, more: 1.2 }, // the swing hits this many, each + bonus
  rend: { name: 'Rend', level: 4, rage: 10, ticks: 4, every: 1, damage: 0.4 }, // a bleed: each tick
  sunder: { name: 'Sunder Armor', level: 14, rage: 0, bonus: 0.04, stacks: 5, time: 20 }, // a passive: each Heroic Strike has its target take +bonus more damage, up to `stacks` times over, for `time` seconds from the last (Steve 2026-12-27: something to build up on bosses)
  overpower: { name: 'Overpower', level: 12, rage: 0, damage: 1.6, crit: 0.25 }, // after a target dodges or parries
  thunderclap: { name: 'Thunder Clap', level: 6, rage: 20, cooldown: 4, radius: 5, damage: 2.5, slow: 10 }, // slow: seconds of slowed attacks
  execute: { name: 'Execute', level: 34, rage: 0, below: 0.2, damage: 3 }, // a target under 20% health
  // The Archer's (Focus for rage): all ranged (no melee moves or weapons). Shots are instant (no stopping), at her target
  // anywhere in Auto Shot's range; each `damage` is in normal shots (an ability's unit).
  arcane: { name: 'Arcane Shot', level: 2, rank2: 8, rage: 15, bonus: 0.9 }, // on her next Auto Shot (as Heroic Strike): + this many units
  concussive: { name: 'Concussive Shot', level: 1, rage: -GIVES, damage: 0.9, daze: 4, cooldown: 4 }, // as Charge: gives Focus, a light shot slowing everything the target does for `daze` s
  multishot: { name: 'Multi-Shot', level: 16, rage: 20, share: 1.5, targets: 5, radius: 7 }, // on her next Auto Shot (as Cleave): an arrow each at her target and the nearest others round it, each `share` of the shot
  sting: { name: 'Serpent Sting', level: 4, rage: 10, ticks: 4, every: 1, damage: 0.4 }, // poison: each tick (as Rend)
  mark: { name: "Hunter's Mark", level: 14, rage: 0, bonus: 0.04, stacks: 5, time: 20 }, // a passive, as Sunder Armor, from Arcane Shot
  pet: { name: 'Tame Beast', level: 10, rage: 0 }, // a passive: her pet (PET), tamed at the stable master in the city
  pierce: { name: 'Piercing Shots', level: 18, rage: 0 }, // (what the Mage's stands in for)
  trap: { name: 'Frost Trap', level: 6, rage: 15, trigger: 2.2, radius: 5, slow: 10, cooldown: 4 }, // set at her feet: the first enemy to come within `trigger` m springs it, slowing the attacks of all within `radius` m for `slow` s (as Thunder Clap)
  rapidfire: { name: 'Rapid Fire', level: 12, rage: 0, damage: 1.6, barrage: 3.5 }, // after she crits: another instant shot (barrage: the Barrage talent's reach round the target, m)
  killshot: { name: 'Kill Shot', level: 26, rage: 0, below: 0.2, damage: 3 }, // a target under 20% health (as Execute)
  // The Mage's (Mana for Focus; Classic WoW's mage spells): each works as its Archer twin (TWIN), with its numbers, all
  // instant (no cast bars, as every move in the game). Here for their names and levels.
  fireblast: { name: 'Fire Blast', level: 2, rage: 15 }, // as Arcane Shot: instant
  frostbolt: { name: 'Frostbolt', level: 1, rage: -GIVES }, // as Concussive Shot: gives Mana, chills (slows) her target
  missiles: { name: 'Arcane Missiles', level: 10, rage: 20 }, // channelled at her target (CHANNELS); each a Multi-Shot arrow's worth
  ignite: { name: 'Ignite', level: 4, rage: 10 }, // as Serpent Sting: her target burns
  weakness: { name: 'Fire Vulnerability', level: 14, rage: 0 }, // a passive, as Hunter's Mark: Fire Blast's target takes more from everything
  wandspec: { name: 'Wand Specialization', level: 26, rage: 0, bonus: 0.25 }, // a passive: Shoot deals this much more (WoW's)
  nova: { name: 'Frost Nova', level: 6, rage: 15, radius: 5 }, // as Frost Trap, sprung at once round her
  icelance: { name: 'Ice Lance', level: 12, rage: 0 }, // as Rapid Fire: after a crit (WoW's Fingers of Frost)
  pyroblast: { name: 'Pyroblast', level: 34, rage: 0 }, // as Kill Shot: a target under 20% health
  // The Rogue's (Focus for rage; Classic WoW's rogue moves): each works as its Warrior twin (TWIN), with its numbers.
  // Learned at their twins' levels (Steve: Garrote in Rend's place at 6, Eviscerate in Execute's at 18).
  cheapshot: { name: 'Cheap Shot', level: 1, rage: -GIVES }, // as Charge: a dash from the shadows, a stun and Focus
  sinister: { name: 'Sinister Strike', level: 2, rage: 15 }, // as Heroic Strike
  bladeflurry: { name: 'Blade Flurry', level: 6, rage: 20, more: 1.1 }, // as Cleave
  eviscerate: { name: 'Eviscerate', level: 16, rage: 0 }, // as Execute: a target under 20% health
  expose: { name: 'Expose Armor', level: 14, rage: 0 }, // a passive, as Sunder Armor: Sinister Strike's target takes more
  riposte: { name: 'Riposte', level: 26, rage: 0 }, // as Overpower: after her target dodges or parries
  fanofknives: { name: 'Fan of Knives', level: 40, rage: 20, more: 1.2 }, // as Thunder Clap: knives all round, slowing
  garrote: { name: 'Garrote', level: 4, rage: 10 }, // as Rend: her target bleeds
  // The Priest's (Mana; Classic WoW's priest spells), each as its Hunter twin.
  smite: { name: 'Smite', level: 1, rage: -GIVES }, // as Concussive Shot: gives Mana, her target slowed (her first spell, holy: Steve 2026-12-19)
  mindblast: { name: 'Mind Blast', level: 2, rage: 15 }, // as Arcane Shot
  holynova: { name: 'Holy Nova', level: 14, rage: 20, more: 1.1 }, // as Multi-Shot: light bursts on her target and those beside it
  swpain: { name: 'Shadow Word: Pain', level: 4, rage: 10 }, // as Serpent Sting
  weaving: { name: 'Shadow Weaving', level: 14, rage: 0 }, // a passive, as Hunter's Mark: Mind Blast's target takes more
  pwshield: { name: 'Power Word: Shield', level: 6, rage: 0, share: 0.1 }, // a passive (in Tame Beast's place): a shield of `share` of her max health whenever a fight starts, kept till broken
  psychicscream: { name: 'Psychic Scream', level: 18, rage: 15, radius: 5 }, // as Frost Trap, sprung at once round her (as Frost Nova)
  mindflay: { name: 'Mind Flay', level: 22, rage: 0 }, // as Rapid Fire: after a crit
  holyfire: { name: 'Holy Fire', level: 34, rage: 0 }, // as Kill Shot
  // The Warlock's.
  deathcoil: { name: 'Death Coil', level: 1, rage: -GIVES }, // as Concussive Shot: his target cowers (slowed)
  shadowbolt: { name: 'Shadow Bolt', level: 2, rage: 15 }, // as Arcane Shot
  rainoffire: { name: 'Rain of Fire', level: 16, rage: 20, more: 1.3 }, // as Multi-Shot (at its level: Summon Demon is his from 1)
  corruption: { name: 'Corruption', level: 4, rage: 10 }, // as Serpent Sting
  shadowvuln: { name: 'Shadow Vulnerability', level: 14, rage: 0 }, // a passive, as Hunter's Mark: Shadow Bolt's target takes more
  demon: { name: 'Summon Demon', level: 1, rage: 0 }, // a passive, as Tame Beast: his demon (PET_FAMILIES' demons, each from its own level: the Imp from 1, as WoW), picked at his trainer
  howl: { name: 'Howl of Terror', level: 34, rage: 15, radius: 5 }, // as Frost Trap, sprung at once round him
  shadowburn: { name: 'Shadowburn', level: 22, rage: 0 }, // as Rapid Fire: after a crit (Shadow Trance)
  drainsoul: { name: 'Drain Soul', level: 26, rage: 0 }, // as Kill Shot
  // The Paladin's (Mana; each as its Warrior twin).
  hammerjustice: { name: 'Hammer of Justice', level: 1, rage: -GIVES }, // as Charge, thrown (no rush): a stun and Mana
  judgement: { name: 'Judgement', level: 2, rage: 15 }, // as Heroic Strike
  sealcommand: { name: 'Seal of Command', level: 6, rage: 20, more: 1.6 }, // as Cleave
  consecration: { name: 'Consecration', level: 4, rage: 10, more: 1.4 }, // as Rend: holy ground under his target
  crusader: { name: 'Judgement of the Crusader', level: 14, rage: 0 }, // a passive, as Sunder Armor: Judgement's target takes more
  reckoning: { name: 'Reckoning', level: 12, rage: 0 }, // as Overpower
  holywrath: { name: 'Holy Wrath', level: 26, rage: 20, more: 1.45 }, // as Thunder Clap
  hammerwrath: { name: 'Hammer of Wrath', level: 34, rage: 0 }, // as Execute
  // The Shaman's (Mana; each as its Hunter twin).
  frostshock: { name: 'Frost Shock', level: 1, rage: -GIVES }, // as Concussive Shot
  lightningbolt: { name: 'Lightning Bolt', level: 2, rage: 15 }, // as Arcane Shot
  chainlightning: { name: 'Chain Lightning', level: 16, rage: 20, more: 0.9 }, // as Multi-Shot
  flameshock: { name: 'Flame Shock', level: 4, rage: 10 }, // as Serpent Sting
  stormstrike: { name: 'Stormstrike', level: 14, rage: 0 }, // a passive, as Hunter's Mark: Lightning Bolt's target takes more
  searing: { name: 'Searing Totem', level: 10, rage: 0 }, // a passive, as Tame Beast: a totem planted by him, throwing fire
  earthbind: { name: 'Earthbind Totem', level: 22, rage: 15 }, // as Frost Trap: set at his feet
  earthshock: { name: 'Earth Shock', level: 12, rage: 0 }, // as Rapid Fire
  elemastery: { name: 'Elemental Mastery', level: 34, rage: 0 }, // as Kill Shot
  // The Druid's (each as its Warrior twin; Rage in Bear Form, Focus in Cat Form).
  pounce: { name: 'Pounce', level: 1, rage: -GIVES }, // as Charge
  claw: { name: 'Claw', level: 2, rage: 15 }, // as Heroic Strike (Maul in Bear Form)
  swipe: { name: 'Swipe', level: 6, rage: 20 }, // as Cleave
  rake: { name: 'Rake', level: 4, rage: 10 }, // as Rend
  faeriefire: { name: 'Faerie Fire', level: 14, rage: 0 }, // a passive, as Sunder Armor: Claw's target takes more
  shred: { name: 'Shred', level: 26, rage: 0 }, // as Overpower
  roar: { name: 'Demoralizing Roar', level: 12, rage: 20 }, // as Thunder Clap
  bite: { name: 'Ferocious Bite', level: 22, rage: 0 }, // as Execute
  // The Death Knight's (Dread; each as its Warrior twin).
  gravegrip: { name: 'Death Grip', level: 1, rage: -GIVES }, // as Charge, but the enemy comes to him
  rimestrike: { name: 'Frost Strike', level: 2, rage: 15 }, // as Heroic Strike
  marrowcleave: { name: 'Heart Strike', level: 8, rage: 20 }, // as Cleave
  blightstrike: { name: 'Plague Strike', level: 4, rage: 10 }, // as Rend: a disease
  creepingrot: { name: 'Ebon Plague', level: 14, rage: 0 }, // a passive, as Sunder Armor: Frost Strike's target takes more
  thrall: { name: 'Raise Dead', level: 10, rage: 0 }, // a passive, as Tame Beast: a ghoul at his side
  grimanswer: { name: 'Rune Strike', level: 12, rage: 0 }, // as Overpower
  gravechill: { name: 'Hungering Cold', level: 6, rage: 20, more: 1.15 }, // as Thunder Clap
  reap: { name: 'Soul Reaper', level: 34, rage: 0 }, // as Execute
  throttle: { name: 'Mind Freeze', level: 26, rage: 0 }, // as Pummel
  // The interrupts (Steve 2026-12-18, from a WoW clip: "enemy cast bars, and interrupts"): each pops up while your
  // target is casting a spell (CAST) and breaks it off, locking the caster out of its spells for `lock` s, so it comes at
  // you in melee meanwhile. No damage, so one rank. Pummel in melee reach; Scatter Shot and its twins at range.
  pummel: { name: 'Pummel', level: 26, rage: 0, lock: 6 },
  scatter: { name: 'Scatter Shot', level: 34, rage: 0, lock: 6 },
  kick: { name: 'Kick', level: 12, rage: 0 }, // as Pummel
  rebuke: { name: 'Rebuke', level: 22, rage: 0 }, // as Pummel
  bash: { name: 'Bash', level: 34, rage: 0 }, // as Pummel
  counterspell: { name: 'Counterspell', level: 22, rage: 0 }, // as Scatter Shot
  silence: { name: 'Silence', level: 26, rage: 0 }, // as Scatter Shot
  spelllock: { name: 'Spell Lock', level: 12, rage: 0 }, // as Scatter Shot
  windshear: { name: 'Wind Shear', level: 26, rage: 0 }, // as Scatter Shot
  // Each class's later skills (skills.ts).
  ...SKILLS,
} as const;
/** The classes whose area-control move goes off round them at once (Frost Nova, Psychic Scream, Howl of Terror) rather
 *  than waiting at their feet as Frost Trap (and Earthbind Totem) does. */
export const SPRUNG: string[] = ['mage', 'priest', 'warlock'];
/** The Paladin's Hammer of Justice: Charge's numbers, thrown (m/s), and the moment he takes to throw it (s). */
export const HAMMER = { speed: 24, recover: 0.35 };
/** Out of a fight the Rogue is stealthed: camps notice her only this close (a share of CAMP.aggro). */
export const STEALTH = 0.5;
export const NORMAL_SWING = 43;
export const ABILITY_SCALE: Record<Style, number> = { shield: 1.3, two: 1.65, dual: 1.15 };
/** The global cooldown, s after a move before another: none (Steve 2026-12-26, "Get rid of the global cooldown"; WoW's 1.5, 1 on Energy, till then, and 1.2 and
 *  1.0 before). Set above 0 it's back, with its sweep on the buttons; mobs' and bosses' health (TOUGH, bossHp) is weighed for the moves made without it. */
export const GCD = 0, GCD_ENERGY = 0;
/** The moves outside it: they neither wait for it nor start it (the interrupts: Pummel, Scatter Shot and their twins), as WoW's. */
export const OFF_GCD: string[] = ['pummel', 'scatter'];
/** The channelled spells, WoW's own (Steve 2026-12-25): standing still, one tick `every` s, each `each` times what the move
 *  does (a missile, or a pull of the beam). Walking stops one (not a drag already held as it's pressed, till its first
 *  tick), as does an interrupt, a heal, a shield or an escape; anything else pressed waits for its end. `beam`: held on
 *  the target, nothing flies. */
export const CHANNELS: Partial<Record<AbilityId, { ticks: number; every: number; each: number; beam?: true; slow?: number }>> = {
  missiles: { ticks: 5, every: 0.45, each: 1.52 / 1.5 },
  mindflay: { ticks: 3, every: 0.7, each: 1.05, beam: true, slow: 3 },
  drainlife: { ticks: 5, every: 0.5, each: 0.6, beam: true },
  drainsoul: { ticks: 4, every: 0.55, each: 0.52, beam: true },
};
/** An instant ability's animation (Rend, Overpower, Execute): the hit after `windup`. */
export const STRIKE = { windup: 0.12, recover: 0.3, knock: 4, hitstop: 0.1 };
export const ABILITY_CLIPS: Record<'rend' | 'sunder' | 'overpower' | 'execute', Record<Style, Clip>> = {
  rend: { shield: SWING_CLIPS.shield.cleave, two: SWING_CLIPS.two.cleave, dual: SWING_CLIPS.dual.cleave },
  sunder: { shield: SWING_CLIPS.shield.heroic, two: SWING_CLIPS.two.heroic, dual: SWING_CLIPS.dual.heroic },
  overpower: { shield: { clip: '1H_Melee_Attack_Stab', from: 0.15, impact: 0.38, to: 0.9 }, two: { clip: '2H_Melee_Attack_Stab', from: 0.15, impact: 0.38, to: 0.9 }, dual: SWING_CLIPS.dual.heroic },
  execute: { shield: SWING_CLIPS.shield.heroic, two: SWING_CLIPS.two.heroic, dual: { clip: 'Dualwield_Melee_Attack_Chop', from: 0.3, impact: 0.55, to: 1.0 } },
};
/** Styles open by level (two-handed and dual wield specialisations), and the horse. */
export const STYLE_LEVEL: Record<Style, number> = { shield: 1, two: 20, dual: 30 }; // (two-handed at 20: Steve 2026-12-21)
/** The Rogue's dual wield, at WoW's own level (Steve 2026-12-27; 20 before, now Instant Poison's). */
export const ROGUE_DUAL_LEVEL = 10;
export const MOUNT_LEVEL = 40; // (WoW's)
/** Journeyman Riding, for the swift mounts (Steve's backlog: "Level 60 epic mount"). */
export const SWIFT_LEVEL = 60;
/** Defence and the hit table. Yours: dodge (base + Agility), parry (by style + Strength), block (a shield: base + per
 *  class of shield) stopping `blockReduce` of a hit; armour cuts what lands (armour / (armour + armourK × the
 *  attacker's level scale): a set of your level's takes off about a fifth). Theirs: every enemy dodges, armed ones
 *  parry too, more the higher their level above yours (LEVEL_GAP). */
export const DEFENCE = {
  armourK: 128, max: 0.3, blockMax: 0.5,
  dodge: 0.05, parry: { shield: 0.08, two: 0.05, dual: 0.05 } as Record<Style, number>, block: 0.1, blockPer: 0.01, blockReduce: 0.6,
  mobMin: 0.03, // (even mobs well below you dodge now and then, so Overpower comes up)
};
/** The level gap, as Classic WoW's hit tables (warcraft.wiki.gg: Attack table, Hit cap, Glancing blow, Crushing blow;
 *  a mob's defence and your weapon skill are 5 a level, so a level is 5 points). Against a mob `gap` levels above you:
 *  - you **miss** 5% + 0.5% a level up to two above, then 2% + 2% a level (8% at three, 10% at four);
 *  - it **dodges** 5% + 0.5% a level; armed ones **parry** as often up to two above, then 14% (+1.5% a level past three);
 *    shots can be dodged but not parried;
 *  - a **spell** (the casters' bolts and spells) can't be dodged or parried but misses (resisted) 4% + 1% a level up to
 *    two above, then 17% + 11% a level (28% at four);
 *  - **glancing blows**: 10% of your auto-attack swings + 10% a level (40% at three), each doing between `glanceLo` and
 *    `glanceHi` of the hit, less the wider the gap (about 95% even, 65% at three, 45% at four), and never a crit;
 *  - your crits come 1% a level less;
 *  - its blows **crush** (×1.5) once it's three or more above you: 15% + 10% a level (25% at four), unless
 *    dodged, parried or blocked; and your dodge, parry and block are 0.2% a level less.
 *  Below you, all of it eases off the same way (no miss, glance or crush under 0). */
export const LEVEL_GAP = {
  far: 3, // (where the steep part starts)
  miss: 0.05, missPer: 0.005, missFar: 0.02, missFarPer: 0.02,
  dodge: 0.05, dodgePer: 0.005,
  parryFar: 0.14, parryFarPer: 0.015,
  spell: 0.04, spellPer: 0.01, spellFar: 0.17, spellFarPer: 0.11, spellMin: 0.01, spellMax: 0.99,
  glance: 0.1, glancePer: 0.1, // (chance)
  glanceLo: [1.3, 0.05, 0.91] as const, glanceHi: [1.2, 0.03, 0.2, 0.99] as const, // (per point of the gap: 5 a level)
  critPer: 0.01,
  crush: 0.15, crushPer: 0.1, crushMult: 1.5,
  avoidPer: 0.002,
};

/** Every class's bar (Rage, Runic Power, Focus, Mana) works the same way: 0 to `max`, filled mostly by the move on the
 *  big button (GIVES a press, skills.ts; RANK.extra.gain more a rank), and by fighting (Steve 2026-12-28: "Resource should accumulate
 *  on auto attack hits and taking damage"): an auto attack that lands gives `swing` for each second between that hand's swings (so
 *  much the same whatever the weapon; the off hand half), a blow taken or blocked `hit`. Nothing by time, crits or kills; talents
 *  may have the Primary give more (Effects.rageGain). It never drains (docs/design.md). */
export const RAGE = { max: 100, swing: 2.5, off: 0.5, hit: 2 };
export type Resource = 'dread' | 'rage' | 'focus' | 'mana';
export const resourceOf = (cls: ClassKey | undefined, style: Style): Resource => cls === 'dreadknight' ? 'dread' : cls === 'archer' || cls === 'rogue' || (cls === 'druid' && style === 'two') ? 'focus' : !cls || cls === 'knight' || cls === 'druid' ? 'rage' : 'mana';
/** This character's global cooldown, s. */
export const gcdOf = (cls: ClassKey | undefined, style: Style) => cls === 'rogue' || (cls === 'druid' && style === 'two') ? GCD_ENERGY : GCD;
/** Death Grip: how fast what it drags comes, as a knock (it slides and fades), and how near him it stops, m. */
export const GRIP = { pull: 4.9, stop: 1.4, recover: 0.35 };
/** A press made while a move is still on its way is kept this long, s, and goes off as soon as it can: `after` s past the
 *  blow before it landing. */
export const PRESS = { keep: 0.6, after: 0.08 };

/** Thunderclap, the rage ability: slam the ground, hitting and stunning everything around you (the Chieftain only
 *  takes the damage). */
export const THUNDERCLAP = {
  knock: 4, hitstop: 0.12, // (the rest in ABILITIES.thunderclap)
  windup: 0.32, recover: 0.38,
  clip: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4,
};

/** (Left from when the rage ability was chosen: saves still carry it. Thunder Clap is an ability now.) */
export type RageAbility = 'thunderclap' | 'whirlwind';
export const RAGE_ABILITIES: RageAbility[] = ['thunderclap'];

/* Enemy health (ENEMIES below) is set so a camp mob takes about three times the hits it used to at the character
 * level meant for its run level (your level's power keeps pace with the run levels: talents.ts levelPower); one- and
 * two-hit kills are for going back to lower runs. The Chieftain and his guards have twice their old health, and the
 * big hits (Charge, Overpower, Thunderclap, Whirlwind) were raised to match. */
export type EnemyType = GuardianId | RivalType | GarrisonType | 'dragonspawn' | 'wyrmkin' | 'scalebane' | 'sailback' | 'deadfurbolg' | 'frostsaber' | 'blackflamecaller' | 'blackdrakonid' | 'blackdrake' | 'blackwhelp' | 'shadowmage' | 'footpad' | 'jadeooze' | 'fencreeper' | 'plaguehound' | 'trogg' | 'troggcaster' | 'grub' | 'grubdevourer' | 'abomination' | 'abomspewer' | 'imp' | 'infernal' | 'imp' | 'plaguebear' | 'plagueboar' | 'pactwarlock' | 'pactenforcer' | 'chimaera' | 'treant' | 'treantcaster' | 'faerie' | 'shredder' | 'pterrordax' | 'owl' | 'chimaera' | 'nightwing' | 'windserpent' | 'skycoil' | 'deathstalker' | 'vulture' | 'roc' | 'goblincaster' | 'gravewarden' | 'plaguebrewer' | 'necromancer' | 'goblin' | 'minion' | 'brute' | 'chieftain' | 'archer' | 'skelmage' | 'guard' | 'wolf' | 'hobgoblin' | 'rat' | 'spider' | 'spiderlurker' | 'tarantula' | 'wasp' | 'snake' | 'frog' | 'zombie' | 'bandit' | 'thornhulk' | 'prickling' | 'woodbandit' | 'banditmage' | 'ogre' | 'ogremage' | 'bat'
  | 'snowling' | 'canyonwolf' | 'silvermane' | 'boar' | 'raider' | 'yeti' | 'sporeking' | 'lich' | 'bogtyrant' | 'sandreaver' | 'rimefiend'
  | 'orc' | 'stag' | 'zhevra' | 'borer' | 'lasher' | 'gnometank' | 'gnomestrider' | 'gnomebot' | 'giraffe' | 'firehound' | 'arcaneelemental' | 'lostone' | 'earthen' | 'seagiant' | 'scarab' | 'threshadon' | 'wargolem' | 'wyvern' | 'duskzealot' | 'duskdoomsayer' | 'fox' | 'raptor' | 'ooze' | 'spikeooze' | 'tarooze' | 'mushnub' | 'mushbrute' | 'mirefin' | 'ghost' | 'wraith'
  | 'whelp' | 'drake' | 'golemling' | 'golem' | 'witch' | 'bull' | 'strider' | 'armabee' | 'tribal' | 'monkroose' | 'birb' | 'wyrm' | 'hag' | 'thunderhoof' | 'witchdoctor'
  | 'harpy' | 'drakonid' | 'ironguard' | 'firebinder' | 'velociraptor' | 'trex' | 'triceratops' | 'stegosaurus' | 'parasaurolophus' | 'apatosaurus' | 'corsair' | 'finback' | 'jawbrute' | 'drowned' | 'gunner' | 'tentacle' | 'redgale' | 'naga' | 'kobold' | 'murloc' | 'tideseer' | 'nagacaster' | 'rockcaller' | 'quilboar' | 'earthcaller' | 'harpycaster' | 'drakonidcaster' | 'gnoll' | 'gnollmystic' | 'gnollbrute' | 'gnome' | 'sparkwright' | 'radguard' | 'ghoul' | 'orccaster' | 'centaur' | 'nightelf' | 'nightelfdruid' | 'centaurcaster' | 'centaurbrute'
  | 'dreadlord'
  | 'gronnpriest' // (The raids's, Gruul's Lair's)
  | 'dragonturtle'
  | 'lynx' | 'warbear' | 'doomfire' | 'reaverguard'
  | 'nexuslord' | 'eternityscion' | 'powerspark' | 'frostwarder'
  | 'titankeeper' | 'compactbot' | 'mechagnome' | 'arachnobot' | 'bomberbot' | 'crushtentacle' | 'constellation' | 'leafent'
  | 'snobold' | 'champwarrior' | 'champwarlock' | 'champpaladin' | 'champrogue' | 'champpriest'
  | 'thedamned' | 'throneservant' | 'cultzealot' | 'cultadherent' | 'plaguegnome' | 'pusthorror' | 'bloodknight' | 'darkmage' | 'tactician' | 'bonewhelp'
  | 'phantomguest' | 'spectralpatron' | 'operaplayer' | 'spectralcharger' | 'phasehound' | 'arcaneguard' | 'homunculus' | 'fleshbeast' | 'lairbrute' | 'hellwarder' | 'hellchanneler' // (The raids's, Karazhan's, Gruul's Lair's and Magtheridon's Lair's)
  | 'naxcult' | 'patchgolem' | 'livingmonstrosity' | 'necroknight' | 'naxxcaptain' | 'naxxknight' | 'bonyconstruct' | 'unholyaxe' | 'cavalier' // (The raids's, Naxxramas's)
  | 'witheredmistress' | 'gurubashi' | 'gurubashaxe' | 'hakkaripriest' | 'gurubashberserker' | 'sonofhakkar' | 'qirajiwarrior' | 'swarmguard' | 'mindslayer' | 'obsidian' | 'eyetentacle' | 'clawtentacle' // (The raids's, Zul'Gurub's and Ahn'Qiraj's)
  | 'flamewaker' | 'flamepriest' | 'moltengiant' | 'slaglord' | 'talonguard' | 'talonwing' // (The raids's, the Molten Core's and Blackwing Lair's)
  | 'shardling' // (Northrend's, the Hall of Stones')
  | 'spectralfootman' | 'phantommage' | 'ghostlypriest' // (Northrend's, Frostmourne's)
  | 'ruinsdweller' // (Northrend's, Gundrak's)
  | 'ymirjar' | 'ymirjarseer' | 'ironvrykul' | 'runeconstruct' | 'irongiant' | 'crusher' | 'faceless' | 'diretroll' | 'fleshgiant' | 'argent' | 'argentpriest' | 'soulreaper' | 'centrifuge' // (Northrend's, its dungeons' own)
  | 'auchenai' | 'auchenaipriest' | 'wretched' | 'durnholde' | 'shivarra' | 'doomguard' | 'tempestgolem' | 'bogstrok' | 'boglurker' | 'fenray' | 'underbat' | 'frayer' | 'proteanhorror' | 'deathwatcher' | 'warhound' | 'infinite' | 'infinitecaster' // (Outland's, its dungeons' own)
  | 'frostwyrm' | 'stormrevenant' | 'stonerevenant' | 'flamerevenant' | 'waterrevenant' | 'deathknight' | 'ram' | 'eagle' // (Northrend's, the frostwyrms, the revenants, Acherus's death knights and the wild rams)
  | 'warboar' | 'manawyrm'
  | 'corehound' | 'silithidcolossus' | 'anubisath' | 'eredar' // (kinds only a rare elite is, so far)
  | 'dragonhawk' // (Outland's, the dragonhawk)
  | 'felorc' | 'felorccaster' | 'bloodelf' | 'bloodelfcaster' | 'demonhunter' | 'arakkoa' | 'arakkoamage' | 'ethereal' | 'etherealcaster' | 'broken' | 'brokenseer' | 'ganarg' | 'moarg' | 'terrorfiend' | 'voidwraith' | 'rockflayer' | 'fungalgiant' | 'colossus' | 'ravager' | 'helboar' | 'clefthoof' | 'talbuk' | 'elekk' | 'windroc' | 'warpstalker' | 'netherray' | 'netherdrake' | 'sporebat' | 'marshstrider' | 'moth' | 'hydra' // (Outland's, the fel orcs, blood elves, arakkoa, ethereals, the Legion's workers and the beasts of a broken world)
  | 'magnataur' | 'nerubian' | 'geist' | 'valkyr' | 'wolvar' | 'gorloc' | 'protodrake' // (Northrend's, the magnataur, nerubians, geists, val'kyr, wolvar, gorlocs and proto-drakes)
  | 'vrykul' | 'vrykulmaiden' | 'vrykulseer' | 'vargul' | 'kvaldir' | 'mammoth' | 'rhino' | 'shoveltusk' | 'irondwarf' | 'ironrunner' | 'drakkari' | 'drakkarioracle' | 'jormungar' | 'sapphirewasp' | 'frostgiant' | 'iceelemental' // (Northrend's, the vrykul, the great beasts and the recoloured kinds)
  | 'fleetdefender' | 'scarletinfantry' | 'scarletmarksman' | 'scarletmedic' | 'scarletminer' | 'scarletpeasant' | 'scarletcaptain' | 'havenhorse' // (the Scarlet Enclave's)
  | 'frenzy' | 'shark' | 'eel' | 'seal' | 'beholder' | 'tuskarr' | 'rhinocalf' | 'mammothcalf' | 'tuskcalf' | 'bearcub' | 'convertedhero' | 'orcspirit' | 'shade' // (the kinds nobody had checked for: scripts/wow-maps/passed.txt)
  | 'cryptfiend'
  | 'voidwalker' | 'harvestgolem' | 'harvestwatcher' | 'troll' | 'trollaxe' | 'trollhexer' | 'foresttroll' | 'foresttrollaxe' | 'sandtroll' | 'sandtrollhexer' | 'matriarch' | 'nightwarden' | 'tyrantking' | 'foresttrollhexer' | 'warlord' | 'jadelord' | 'owlbeast' | 'tarbeast' | 'bogbeast' | 'hyena' | 'tauren' | 'taurencaster' | 'furbolg' | 'furbolgshaman' | 'bear' | 'lion' | 'lioness' | 'gryphon' | 'tiger' | 'hippogryph' | 'worg' | 'worgen' | 'worgencaster' | 'felhound' | 'scorpid' | 'serpent' | 'silithid' | 'silithidreaver' | 'silithidwasp' | 'crab' | 'turtle' | 'makrura' | 'makrurabrute' | 'crocolisk' | 'basilisk' | 'kodo' | 'thunderlizard' | 'airelemental' | 'waterelemental' | 'rockelemental' | 'giant' | 'satyr' | 'satyrcaster' | 'satyrrogue' | 'banshee' | 'apparition' | 'dryad' | 'dryadthorn' | 'moonkin' | 'moonkincaster' | 'panther' | 'gargoyle' | 'gorilla' | 'silverback' | 'succubus' | 'felguard' | 'mossflayer' | 'mosscannibal' | 'icetroll' | 'icetrollhexer' | 'crusader' | 'inquisitor' | 'buccaneer' | 'magus';

/** Too big to come in packs: one to a camp's slot at any level. */
export const ALONE: EnemyType[] = ['scarletcaptain', 'warbear', 'doomfire', 'reaverguard', 'dragonturtle', 'arcaneguard', 'fleshbeast', 'lairbrute', 'irongiant', 'crusher', 'faceless', 'fleshgiant', 'deathwatcher', 'frostwyrm', 'fungalgiant', 'colossus', 'netherdrake', 'hydra', 'protodrake', 'magnataur', 'frostgiant', 'seagiant'];
/** Wild animals that leave you be until you attack them (or one of their camp): Elwynn Forest's boars, foxes, stags and tallgrass striders, and the
 *  jungle's plant-eating dinosaurs. The others (wolves, bulls, raptors, the devilsaur and the rest) come for you as
 *  soon as they notice you. */
export const PASSIVE: EnemyType[] = ['havenhorse', 'ram', 'clefthoof', 'talbuk', 'elekk', 'marshstrider', 'mammoth', 'shoveltusk', 'rhinocalf', 'mammothcalf', 'tuskcalf', 'bearcub', 'boar', 'giant', 'faerie', 'crab', 'kodo', 'fox', 'stag', 'zhevra', 'giraffe', 'strider', 'triceratops', 'stegosaurus', 'parasaurolophus', 'apatosaurus'];

/** What lives in the water and never leaves it (WoW's frenzies, eels and sharks): they mind you only once you're in it, stop at its edge,
 *  and give up on you `quit` s after you're out of their reach. */
export const SWIMS: EnemyType[] = ['frenzy', 'shark', 'eel'];
export const SWIM = { quit: 4 } as const;

export interface EnemyDef {
  hp: number; radius: number; speed: number;
  windup: number; active: number; recover: number; cooldown: number;
  reach: number; damage: number; arc: number; // (arc: how wide its swing sweeps, for its description only: a blow lands whichever way you step)
  /** Heavy enemies shrug off normal hits mid-swing; only a parry or a charge stops them. */
  poise: boolean;
  /** How far the blow that kills it knocks it back, against others (0: not at all). The living are never knocked back. */
  knockScale: number;
  spawn: number; // seconds to rise from the ground
  hurt: number; // flinch time
  clipAttack: string; clipFrom: number; clipImpact: number; clipTo: number;
  /** Rooted where it stands (the cove's tentacles, reaching up out of the shallows): it never walks, paces or gets
   *  pushed; you go to it. */
  rooted?: boolean;
  /** Ranged enemies keep their distance and shoot: a projectile of this kind, speed (m/s) and preferred range (m). */
  ranged?: { shot: 'spear' | 'bolt' | 'fireball' | 'waterbolt' | 'rock' | 'lightning' | 'axe' | 'hex' | 'shadow' | 'moonfire'; speed: number; range: number };
  /** A shot it also has, for when you're out of its reach: it doesn't keep its distance (as `ranged` does) but keeps
   *  coming, and between its blows fires this at you from beyond its reach (a thunder lizard's lightning from its horn). */
  bolt?: { shot: 'lightning'; speed: number; range: number };
}

const MOBS: Record<Exclude<EnemyType, GuardianId | RivalType | GarrisonType>, EnemyDef> = {
  // The carrion grubs (Steve, 2026-12-16; the Plaguelands' fat maggots, parked in the haunted woods till that zone
  // ships): slow crawlers that rear up and lunge with a bite of their mandibles. The Devourer is the bigger, tougher one.
  // The lashers, walking orchids: slow on their roots, the vines a wide sweep with a long reach.
  lasher: { hp: 160, radius: 0.55, speed: 2.8, windup: 0.95, active: 0.1, recover: 0.55, cooldown: 1.3, reach: 2.2, damage: 13, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Lash', clipFrom: 0.1, clipImpact: 0.67, clipTo: 1.2 },
  // The wyverns: the gryphon's build and clips, a little lighter and quicker to turn on you.
  wyvern: { hp: 260, radius: 0.75, speed: 4.4, windup: 0.95, active: 0.1, recover: 0.65, cooldown: 1.45, reach: 2.0, damage: 17, arc: 1.6, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: 'Strike', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  // The threshadons: the neck draws back, then whips down a long way in front of them.
  threshadon: { hp: 300, radius: 0.85, speed: 3.2, windup: 1.05, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.4, damage: 18, arc: 1.2, poise: true, knockScale: 0.35, spawn: 0.6, hurt: 0.35, clipAttack: 'Bite', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  // The scarabs: hard little beetles that come in numbers, rear up and stamp both front legs down.
  scarab: { hp: 140, radius: 0.5, speed: 3.7, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.25, reach: 1.6, damage: 11, arc: 1.4, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: 'Slash', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  // The Earthen: Uldaman's stone dwarves, sturdy and hard to stagger, one great downward swing of the maul.
  earthen: { hp: 230, radius: 0.55, speed: 2.9, windup: 1.0, active: 0.08, recover: 0.7, cooldown: 1.4, reach: 1.7, damage: 17, arc: 1.5, poise: false, knockScale: 0.4, spawn: 0.5, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The sea giants: as big as the mountain giants, and they come for you.
  // Northrend's, the vrykul, the great beasts and the recoloured kinds (2026-12-23).
  vrykul: { hp: 250, radius: 0.65, speed: 3.3, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 2.2, damage: 17, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  vrykulmaiden: { hp: 210, radius: 0.55, speed: 3.7, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 2.1, damage: 15, arc: 1.3, poise: false, knockScale: 0.75, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.95 },
  vrykulseer: { hp: 170, radius: 0.6, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 9, range: 9 } },
  vargul: { hp: 280, radius: 0.7, speed: 3.0, windup: 1.15, active: 0.08, recover: 0.75, cooldown: 1.7, reach: 2.4, damage: 19, arc: 1.3, poise: false, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.75, clipTo: 1.35 },
  kvaldir: { hp: 240, radius: 0.65, speed: 3.4, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 2.2, damage: 16, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  frenzy: { hp: 120, radius: 0.6, speed: 4.6, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.8, damage: 11, arc: 1.2, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  shark: { hp: 270, radius: 0.95, speed: 4.4, windup: 0.9, active: 0.08, recover: 0.65, cooldown: 1.4, reach: 2.6, damage: 18, arc: 1.1, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  eel: { hp: 170, radius: 0.65, speed: 4.4, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 2.1, damage: 13, arc: 1.1, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  seal: { hp: 240, radius: 0.85, speed: 3.2, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.45, reach: 2.2, damage: 16, arc: 1.2, poise: true, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  beholder: { hp: 300, radius: 0.95, speed: 3.2, windup: 1.05, active: 0.08, recover: 0.65, cooldown: 1.5, reach: 2.4, damage: 20, arc: 1.4, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  tuskarr: { hp: 260, radius: 0.75, speed: 3.2, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.3, damage: 17, arc: 1.5, poise: false, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  rhinocalf: { hp: 150, radius: 0.65, speed: 4.2, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 1.8, damage: 10, arc: 1.2, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  mammothcalf: { hp: 170, radius: 0.75, speed: 3.8, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 1.9, damage: 11, arc: 1.2, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  tuskcalf: { hp: 140, radius: 0.55, speed: 4.4, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 1.7, damage: 10, arc: 1.2, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  bearcub: { hp: 130, radius: 0.5, speed: 4.4, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.5, damage: 10, arc: 1.4, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  convertedhero: { hp: 260, radius: 0.55, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.2, damage: 18, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  orcspirit: { hp: 170, radius: 0.5, speed: 3.0, windup: 0.95, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.8, damage: 14, arc: 1.6, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  shade: { hp: 170, radius: 0.55, speed: 4.1, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 2.0, damage: 14, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  mammoth: { hp: 440, radius: 1.4, speed: 3.0, windup: 1.15, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 3.0, damage: 21, arc: 1.3, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  rhino: { hp: 380, radius: 1.25, speed: 3.7, windup: 1.05, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 2.7, damage: 20, arc: 1.3, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  shoveltusk: { hp: 260, radius: 0.9, speed: 4.0, windup: 0.95, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 2.3, damage: 16, arc: 1.3, poise: true, knockScale: 0.45, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  irondwarf: { hp: 280, radius: 0.5, speed: 2.7, windup: 1.1, active: 0.08, recover: 0.7, cooldown: 1.7, reach: 1.4, damage: 17, arc: 1.2, poise: false, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  ironrunner: { hp: 150, radius: 0.5, speed: 2.7, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 9, range: 9 } },
  drakkari: { hp: 170, radius: 0.5, speed: 3.6, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 2.3, damage: 14, arc: 0.9, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  drakkarioracle: { hp: 135, radius: 0.5, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'waterbolt', speed: 9, range: 9 } },
  jormungar: { hp: 260, radius: 0.75, speed: 2.8, windup: 1.0, active: 0.1, recover: 0.6, cooldown: 1.5, reach: 2.5, damage: 17, arc: 1.0, poise: false, knockScale: 0.35, spawn: 0.5, hurt: 0.3, clipAttack: 'Strike', clipFrom: 0.1, clipImpact: 0.65, clipTo: 1.2 },
  sapphirewasp: { hp: 110, radius: 0.6, speed: 4.4, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.8, damage: 10, arc: 1.3, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Stinger_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  frostgiant: { hp: 780, radius: 1.1, speed: 2.2, windup: 1.45, active: 0.12, recover: 0.95, cooldown: 2.1, reach: 2.8, damage: 32, arc: 1.9, poise: true, knockScale: 0.1, spawn: 0.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  iceelemental: { hp: 330, radius: 0.75, speed: 2.4, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.1, damage: 20, arc: 1.7, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // Northrend's, the magnataur, nerubians, geists, val'kyr, wolvar, gorlocs and proto-drakes (2026-12-23).
  magnataur: { hp: 560, radius: 1.15, speed: 3.1, windup: 1.25, active: 0.1, recover: 0.85, cooldown: 1.8, reach: 3.0, damage: 25, arc: 1.5, poise: true, knockScale: 0.2, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  nerubian: { hp: 260, radius: 0.95, speed: 3.5, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.4, reach: 2.3, damage: 17, arc: 1.2, poise: false, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: 'Nerubian_Attack', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.75 },
  geist: { hp: 130, radius: 0.5, speed: 4.6, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.8, damage: 12, arc: 1.3, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.95 },
  valkyr: { hp: 230, radius: 0.65, speed: 3.4, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 1.9, reach: 1.3, damage: 19, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  wolvar: { hp: 170, radius: 0.6, speed: 3.7, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.25, reach: 2.2, damage: 14, arc: 0.9, poise: false, knockScale: 0.85, spawn: 0.5, hurt: 0.35, clipAttack: '2H_Melee_Attack_Stab', clipFrom: 0.15, clipImpact: 0.45, clipTo: 0.95 },
  gorloc: { hp: 140, radius: 0.6, speed: 3.2, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 9, range: 9 } },
  protodrake: { hp: 420, radius: 1.3, speed: 3.4, windup: 1.05, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.9, damage: 21, arc: 1.3, poise: true, knockScale: 0.25, spawn: 0.7, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Outland's, the fel orcs, blood elves, arakkoa, ethereals, the Legion's workers and the beasts of a broken world (2026-12-23).
  felorc: { hp: 210, radius: 0.65, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.1, damage: 17, arc: 1.4, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  felorccaster: { hp: 165, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 18, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  bloodelf: { hp: 180, radius: 0.5, speed: 3.9, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.9, damage: 15, arc: 1.3, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  bloodelfcaster: { hp: 135, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  demonhunter: { hp: 200, radius: 0.5, speed: 4.6, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 0.95, reach: 2.0, damage: 14, arc: 1.7, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  arakkoa: { hp: 160, radius: 0.55, speed: 3.8, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.9, damage: 14, arc: 1.3, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  arakkoamage: { hp: 130, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 9, range: 9 } },
  ethereal: { hp: 170, radius: 0.5, speed: 4.0, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.9, damage: 14, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  etherealcaster: { hp: 140, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  broken: { hp: 185, radius: 0.6, speed: 3.4, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.0, damage: 15, arc: 1.3, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  brokenseer: { hp: 145, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 9, range: 9 } },
  ganarg: { hp: 120, radius: 0.45, speed: 3.5, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.7, damage: 11, arc: 1.2, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  moarg: { hp: 330, radius: 0.85, speed: 3.0, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.5, damage: 20, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  terrorfiend: { hp: 340, radius: 0.9, speed: 3.2, windup: 1.1, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.5, damage: 21, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  voidwraith: { hp: 190, radius: 0.6, speed: 4.1, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.15, reach: 2.2, damage: 15, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  rockflayer: { hp: 200, radius: 0.65, speed: 4.1, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.15, reach: 2.2, damage: 16, arc: 1.6, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  fungalgiant: { hp: 400, radius: 1.0, speed: 2.7, windup: 1.25, active: 0.1, recover: 0.85, cooldown: 1.8, reach: 2.8, damage: 21, arc: 1.5, poise: true, knockScale: 0.2, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  colossus: { hp: 460, radius: 1.05, speed: 2.4, windup: 1.35, active: 0.12, recover: 0.9, cooldown: 1.9, reach: 2.8, damage: 23, arc: 1.6, poise: true, knockScale: 0.15, spawn: 0.6, hurt: 0.2, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  ravager: { hp: 170, radius: 0.75, speed: 4.2, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 2.0, damage: 15, arc: 1.3, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  helboar: { hp: 190, radius: 0.75, speed: 4.0, windup: 0.9, active: 0.1, recover: 0.6, cooldown: 1.3, reach: 1.9, damage: 15, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  clefthoof: { hp: 430, radius: 1.35, speed: 3.0, windup: 1.15, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 2.9, damage: 21, arc: 1.3, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  talbuk: { hp: 180, radius: 0.65, speed: 4.4, windup: 0.95, active: 0.1, recover: 0.6, cooldown: 1.4, reach: 1.9, damage: 14, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  elekk: { hp: 460, radius: 1.4, speed: 3.0, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 3.0, damage: 22, arc: 1.3, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  windroc: { hp: 130, radius: 0.6, speed: 4.5, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.8, damage: 12, arc: 1.3, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  warpstalker: { hp: 185, radius: 0.7, speed: 4.2, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.15, reach: 1.9, damage: 15, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  netherray: { hp: 150, radius: 0.65, speed: 4.0, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.9, damage: 13, arc: 1.3, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  netherdrake: { hp: 420, radius: 1.3, speed: 3.5, windup: 1.05, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.9, damage: 21, arc: 1.3, poise: true, knockScale: 0.25, spawn: 0.7, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  sporebat: { hp: 110, radius: 0.5, speed: 4.0, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.7, damage: 10, arc: 1.3, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  marshstrider: { hp: 230, radius: 0.8, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.3, damage: 16, arc: 1.2, poise: false, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  moth: { hp: 105, radius: 0.5, speed: 4.1, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.6, damage: 10, arc: 1.3, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  hydra: { hp: 400, radius: 1.2, speed: 3.0, windup: 1.1, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 2.9, damage: 20, arc: 1.4, poise: true, knockScale: 0.25, spawn: 0.7, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  // Kinds only a rare elite is, so far (scripts/blender/rarehounds.py, rarebugs.py, rarebeasts.py, rarefolk.py; docs/rares.md).
  corehound: { hp: 330, radius: 0.95, speed: 3.6, windup: 1.0, active: 0.1, recover: 0.65, cooldown: 1.4, reach: 2.4, damage: 20, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  silithidcolossus: { hp: 340, radius: 1.1, speed: 3.0, windup: 1.1, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.5, damage: 21, arc: 1.5, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.83 },
  // The quillbacks' war boars (rarewar.py).
  warboar: { hp: 210, radius: 0.65, speed: 4.2, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.35, reach: 1.8, damage: 15, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  manawyrm: { hp: 130, radius: 0.55, speed: 4.0, windup: 0.8, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.8, damage: 12, arc: 1.2, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  anubisath: { hp: 360, radius: 0.95, speed: 3.0, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.6, damage: 22, arc: 1.5, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  eredar: { hp: 340, radius: 0.85, speed: 3.3, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.4, damage: 21, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Outland's, the dragonhawk (2026-12-23).
  dragonhawk: { hp: 150, radius: 0.6, speed: 4.4, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.9, damage: 13, arc: 1.3, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  // Northrend's, the frostwyrms, the revenants, Acherus's death knights and the wild rams (2026-12-23).
  frostwyrm: { hp: 520, radius: 1.5, speed: 3.3, windup: 1.15, active: 0.1, recover: 0.8, cooldown: 1.7, reach: 3.2, damage: 24, arc: 1.3, poise: true, knockScale: 0.2, spawn: 0.7, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  stormrevenant: { hp: 230, radius: 0.65, speed: 3.7, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.25, reach: 2.2, damage: 17, arc: 1.4, poise: true, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  stonerevenant: { hp: 300, radius: 0.65, speed: 2.9, windup: 1.15, active: 0.08, recover: 0.6, cooldown: 1.45, reach: 2.2, damage: 19, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  flamerevenant: { hp: 230, radius: 0.65, speed: 3.3, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.45, reach: 2.2, damage: 18, arc: 1.4, poise: true, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  waterrevenant: { hp: 230, radius: 0.65, speed: 3.4, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.45, reach: 2.2, damage: 17, arc: 1.4, poise: true, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  deathknight: { hp: 260, radius: 0.6, speed: 3.4, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.2, damage: 19, arc: 1.4, poise: true, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  ram: { hp: 190, radius: 0.7, speed: 4.2, windup: 0.95, active: 0.1, recover: 0.6, cooldown: 1.4, reach: 2.0, damage: 14, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  eagle: { hp: 130, radius: 0.5, speed: 4.4, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.7, damage: 11, arc: 1.3, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Rake', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  // Outland's, its dungeons' own (2026-12-23).
  auchenai: { hp: 230, radius: 0.65, speed: 3.4, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.1, damage: 17, arc: 1.4, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  auchenaipriest: { hp: 165, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 18, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  wretched: { hp: 130, radius: 0.5, speed: 4.3, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.6, damage: 12, arc: 1.3, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  durnholde: { hp: 200, radius: 0.55, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.0, damage: 15, arc: 1.3, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  shivarra: { hp: 330, radius: 0.85, speed: 3.4, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.6, damage: 20, arc: 1.9, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  doomguard: { hp: 330, radius: 0.9, speed: 3.3, windup: 1.1, active: 0.08, recover: 0.7, cooldown: 1.6, reach: 2.7, damage: 22, arc: 1.6, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  tempestgolem: { hp: 340, radius: 0.9, speed: 2.9, windup: 1.2, active: 0.08, recover: 0.7, cooldown: 1.7, reach: 2.6, damage: 21, arc: 1.5, poise: true, knockScale: 0.25, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  bogstrok: { hp: 240, radius: 0.75, speed: 3.2, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.4, reach: 2.1, damage: 16, arc: 1.4, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  boglurker: { hp: 260, radius: 0.8, speed: 3.0, windup: 1.1, active: 0.08, recover: 0.7, cooldown: 1.5, reach: 2.3, damage: 17, arc: 1.5, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  fenray: { hp: 180, radius: 0.75, speed: 3.9, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.9, damage: 14, arc: 1.3, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  underbat: { hp: 150, radius: 0.65, speed: 4.4, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.8, damage: 12, arc: 1.3, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  frayer: { hp: 190, radius: 0.75, speed: 3.2, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.1, damage: 15, arc: 1.4, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  proteanhorror: { hp: 200, radius: 0.75, speed: 4.0, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.25, reach: 1.9, damage: 15, arc: 1.4, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  deathwatcher: { hp: 320, radius: 1.1, speed: 3.0, windup: 1.1, active: 0.08, recover: 0.7, cooldown: 1.6, reach: 2.4, damage: 20, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  warhound: { hp: 200, radius: 0.65, speed: 4.7, windup: 0.75, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.8, damage: 14, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  infinite: { hp: 210, radius: 0.8, speed: 3.7, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.2, damage: 16, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  infinitecaster: { hp: 165, radius: 0.8, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  // Northrend's, its dungeons' own (2026-12-23).
  ymirjar: { hp: 270, radius: 0.7, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.3, damage: 19, arc: 1.5, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  ymirjarseer: { hp: 190, radius: 0.65, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 19, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  ironvrykul: { hp: 290, radius: 0.75, speed: 3.3, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.3, damage: 19, arc: 1.4, poise: true, knockScale: 0.35, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  runeconstruct: { hp: 280, radius: 0.85, speed: 2.9, windup: 1.15, active: 0.08, recover: 0.6, cooldown: 1.6, reach: 2.3, damage: 18, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  irongiant: { hp: 480, radius: 1.3, speed: 2.6, windup: 1.4, active: 0.08, recover: 0.9, cooldown: 2.0, reach: 3.4, damage: 24, arc: 1.5, poise: true, knockScale: 0.1, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  crusher: { hp: 420, radius: 1.3, speed: 2.9, windup: 1.25, active: 0.08, recover: 0.8, cooldown: 1.8, reach: 3.1, damage: 23, arc: 1.7, poise: true, knockScale: 0.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 1.0 },
  faceless: { hp: 340, radius: 1.0, speed: 2.9, windup: 1.15, active: 0.08, recover: 0.6, cooldown: 1.6, reach: 2.8, damage: 21, arc: 1.6, poise: true, knockScale: 0.25, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  diretroll: { hp: 330, radius: 0.95, speed: 3.1, windup: 1.1, active: 0.08, recover: 0.6, cooldown: 1.6, reach: 2.7, damage: 21, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  fleshgiant: { hp: 360, radius: 1.0, speed: 2.8, windup: 1.2, active: 0.08, recover: 0.6, cooldown: 1.7, reach: 2.8, damage: 21, arc: 1.5, poise: true, knockScale: 0.2, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  argent: { hp: 230, radius: 0.55, speed: 3.7, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.25, reach: 2.0, damage: 17, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  argentpriest: { hp: 170, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  soulreaper: { hp: 260, radius: 0.65, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.5, damage: 20, arc: 1.7, poise: true, knockScale: 0.45, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  centrifuge: { hp: 300, radius: 0.95, speed: 3.0, windup: 1.1, active: 0.08, recover: 0.6, cooldown: 1.6, reach: 2.5, damage: 19, arc: 1.6, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Northrend's, Gundrak's (2026-12-23).
  ruinsdweller: { hp: 210, radius: 0.75, speed: 3.9, windup: 0.8, active: 0.08, recover: 0.55, cooldown: 1.25, reach: 1.9, damage: 17, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.5, clipTo: 1.0 },
  // Northrend's, Frostmourne's (2026-12-23).
  spectralfootman: { hp: 220, radius: 0.55, speed: 3.6, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.0, damage: 17, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  phantommage: { hp: 160, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'waterbolt', speed: 9, range: 9 } },
  ghostlypriest: { hp: 170, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  // Northrend's, the Hall of Stones' (2026-12-23).
  shardling: { hp: 260, radius: 0.8, speed: 3.0, windup: 1.05, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 2.2, damage: 18, arc: 1.4, poise: true, knockScale: 0.35, spawn: 0.5, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The raids's, the Molten Core's and Blackwing Lair's (2026-12-23).
  flamewaker: { hp: 300, radius: 0.75, speed: 3.5, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.3, damage: 20, arc: 1.4, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  flamepriest: { hp: 230, radius: 0.7, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 20, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  moltengiant: { hp: 480, radius: 1.15, speed: 2.6, windup: 1.25, active: 0.08, recover: 0.8, cooldown: 1.8, reach: 3.0, damage: 25, arc: 1.7, poise: true, knockScale: 0.2, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  slaglord: { hp: 330, radius: 0.95, speed: 2.9, windup: 1.05, active: 0.08, recover: 0.65, cooldown: 1.5, reach: 2.4, damage: 21, arc: 1.6, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  talonguard: { hp: 340, radius: 0.8, speed: 3.3, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.5, damage: 21, arc: 1.5, poise: true, knockScale: 0.35, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  talonwing: { hp: 380, radius: 1.0, speed: 3.2, windup: 1.1, active: 0.1, recover: 0.7, cooldown: 1.6, reach: 2.5, damage: 22, arc: 1.8, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The raids's, Zul'Gurub's and Ahn'Qiraj's (2026-12-23).
  witheredmistress: { hp: 210, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 18, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  gurubashi: { hp: 290, radius: 0.55, speed: 3.7, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 2.3, damage: 20, arc: 1.1, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  gurubashaxe: { hp: 230, radius: 0.55, speed: 3.3, windup: 0.95, active: 0.05, recover: 0.6, cooldown: 1.9, reach: 1.3, damage: 18, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0, ranged: { shot: 'axe', speed: 11, range: 9 } },
  hakkaripriest: { hp: 220, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 19, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  gurubashberserker: { hp: 430, radius: 0.95, speed: 3.1, windup: 1.15, active: 0.08, recover: 0.7, cooldown: 1.6, reach: 2.7, damage: 24, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  sonofhakkar: { hp: 250, radius: 0.7, speed: 3.8, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.0, damage: 19, arc: 1.2, poise: true, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  qirajiwarrior: { hp: 360, radius: 0.9, speed: 3.3, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.45, reach: 2.6, damage: 22, arc: 1.6, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  swarmguard: { hp: 240, radius: 0.6, speed: 4.0, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 2.0, damage: 18, arc: 1.6, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  mindslayer: { hp: 280, radius: 0.8, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  obsidian: { hp: 440, radius: 1.2, speed: 3.2, windup: 1.15, active: 0.08, recover: 0.75, cooldown: 1.6, reach: 2.9, damage: 24, arc: 1.6, poise: true, knockScale: 0.2, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  eyetentacle: { hp: 220, radius: 0.5, speed: 0, windup: 1.1, active: 0.05, recover: 0.7, cooldown: 2.0, reach: 1.6, damage: 20, arc: 1, poise: true, knockScale: 0, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0, rooted: true, ranged: { shot: 'shadow', speed: 11, range: 10 } },
  clawtentacle: { hp: 300, radius: 0.7, speed: 0, windup: 1.1, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 3.4, damage: 23, arc: 1.4, poise: true, knockScale: 0, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0, rooted: true },
  // The raids's, Naxxramas's (2026-12-23).
  naxcult: { hp: 220, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 19, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  patchgolem: { hp: 430, radius: 1.0, speed: 2.6, windup: 1.2, active: 0.08, recover: 0.75, cooldown: 1.6, reach: 2.7, damage: 24, arc: 1.5, poise: true, knockScale: 0.2, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  livingmonstrosity: { hp: 340, radius: 0.9, speed: 3.2, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.5, damage: 22, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  necroknight: { hp: 280, radius: 0.7, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 21, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  naxxcaptain: { hp: 380, radius: 0.8, speed: 3.3, windup: 1.05, active: 0.08, recover: 0.65, cooldown: 1.5, reach: 2.7, damage: 23, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  naxxknight: { hp: 300, radius: 0.6, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.3, damage: 21, arc: 1.3, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  bonyconstruct: { hp: 200, radius: 0.5, speed: 4.2, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.9, damage: 18, arc: 1.4, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  unholyaxe: { hp: 230, radius: 0.6, speed: 3.9, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 2.3, damage: 20, arc: 1.6, poise: false, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  cavalier: { hp: 360, radius: 1.1, speed: 4.3, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.5, reach: 2.8, damage: 22, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The raids's, Karazhan's, Gruul's Lair's and Magtheridon's Lair's (2026-12-23).
  phantomguest: { hp: 230, radius: 0.55, speed: 3.5, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.0, damage: 18, arc: 1.3, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  spectralpatron: { hp: 200, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 18, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  operaplayer: { hp: 250, radius: 0.6, speed: 3.6, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.35, reach: 2.1, damage: 20, arc: 1.3, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  spectralcharger: { hp: 250, radius: 0.8, speed: 4.6, windup: 0.95, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 2.2, damage: 20, arc: 1.1, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  phasehound: { hp: 240, radius: 0.65, speed: 4.6, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 2.1, damage: 20, arc: 1.2, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  arcaneguard: { hp: 460, radius: 1.1, speed: 2.8, windup: 1.2, active: 0.08, recover: 0.8, cooldown: 1.7, reach: 2.9, damage: 25, arc: 1.5, poise: true, knockScale: 0.15, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  homunculus: { hp: 170, radius: 0.45, speed: 4.3, windup: 0.7, active: 0.08, recover: 0.45, cooldown: 1.1, reach: 1.7, damage: 16, arc: 1.2, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  dragonturtle: { hp: 470, radius: 1.35, speed: 2.4, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.7, reach: 3.1, damage: 25, arc: 1.4, poise: true, knockScale: 0.1, spawn: 0.7, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  lynx: { hp: 330, radius: 0.65, speed: 5, windup: 0.75, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2, damage: 20, arc: 1.5, poise: false, knockScale: 0.7, spawn: 0.6, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  warbear: { hp: 520, radius: 1, speed: 4, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.5, damage: 26, arc: 1.5, poise: true, knockScale: 0.2, spawn: 0.6, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  doomfire: { hp: 620, radius: 1.5, speed: 2.8, windup: 1.2, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 3.4, damage: 28, arc: 1.5, poise: true, knockScale: 0.05, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  reaverguard: { hp: 640, radius: 1.5, speed: 2.5, windup: 1.3, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 3.4, damage: 29, arc: 1.5, poise: true, knockScale: 0.05, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  nexuslord: { hp: 320, radius: 0.55, speed: 3.7, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.4, damage: 21, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  eternityscion: { hp: 260, radius: 0.55, speed: 3.2, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.4, damage: 18, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.6, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'waterbolt', speed: 10, range: 9 } },
  powerspark: { hp: 140, radius: 0.5, speed: 4.2, windup: 0.8, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.8, damage: 16, arc: 1.5, poise: false, knockScale: 1, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  frostwarder: { hp: 320, radius: 0.65, speed: 2.9, windup: 1.15, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.2, damage: 20, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  titankeeper: { hp: 360, radius: 0.8, speed: 2.8, windup: 1.2, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.6, damage: 22, arc: 1.5, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  compactbot: { hp: 330, radius: 0.85, speed: 2.7, windup: 1.15, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.5, damage: 21, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  mechagnome: { hp: 210, radius: 0.45, speed: 3.5, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.6, damage: 17, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  arachnobot: { hp: 340, radius: 1.0, speed: 3.4, windup: 1.1, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.6, damage: 21, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  bomberbot: { hp: 150, radius: 0.5, speed: 4.3, windup: 0.8, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.5, damage: 18, arc: 1.5, poise: false, knockScale: 1, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  crushtentacle: { hp: 270, radius: 0.8, speed: 0, windup: 1.2, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 3.6, damage: 24, arc: 1.5, poise: true, knockScale: 0, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, rooted: true },
  constellation: { hp: 250, radius: 0.7, speed: 3.2, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.6, damage: 19, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  leafent: { hp: 350, radius: 0.8, speed: 2.6, windup: 1.2, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.5, damage: 21, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  snobold: { hp: 180, radius: 0.5, speed: 3.7, windup: 0.9, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.7, damage: 17, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  champwarrior: { hp: 360, radius: 0.8, speed: 3.2, windup: 1.1, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.8, damage: 22, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  champwarlock: { hp: 230, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.3, damage: 19, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'shadow', speed: 10, range: 9 } },
  champpaladin: { hp: 290, radius: 0.55, speed: 3.6, windup: 0.9, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.2, damage: 20, arc: 1.5, poise: false, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  champrogue: { hp: 230, radius: 0.5, speed: 4.1, windup: 0.75, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.9, damage: 19, arc: 1.5, poise: false, knockScale: 0.7, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  champpriest: { hp: 210, radius: 0.5, speed: 3.1, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.3, damage: 19, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'shadow', speed: 10, range: 9 } },
  thedamned: { hp: 300, radius: 0.6, speed: 3.3, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.2, damage: 20, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  throneservant: { hp: 320, radius: 0.6, speed: 3.1, windup: 1.1, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.2, damage: 21, arc: 1.5, poise: false, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  cultzealot: { hp: 230, radius: 0.5, speed: 3.6, windup: 0.85, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.9, damage: 18, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  cultadherent: { hp: 200, radius: 0.5, speed: 3.1, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.3, damage: 18, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'shadow', speed: 10, range: 9 } },
  plaguegnome: { hp: 170, radius: 0.45, speed: 3.4, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.3, damage: 17, arc: 1.5, poise: false, knockScale: 1, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'hex', speed: 10, range: 9 } },
  pusthorror: { hp: 520, radius: 1.1, speed: 2.6, windup: 1.3, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 3.2, damage: 26, arc: 1.5, poise: true, knockScale: 0.15, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  bloodknight: { hp: 310, radius: 0.55, speed: 3.6, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.2, damage: 21, arc: 1.5, poise: false, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  darkmage: { hp: 220, radius: 0.5, speed: 3.1, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.3, damage: 17, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'fireball', speed: 11, range: 9 } },
  tactician: { hp: 240, radius: 0.5, speed: 4.1, windup: 0.75, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.9, damage: 20, arc: 1.5, poise: false, knockScale: 0.7, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  bonewhelp: { hp: 170, radius: 0.5, speed: 4.0, windup: 0.85, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.6, damage: 17, arc: 1.5, poise: false, knockScale: 1, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95, ranged: { shot: 'waterbolt', speed: 11, range: 7 } },
  fleshbeast: { hp: 430, radius: 1.1, speed: 3.2, windup: 1.1, active: 0.08, recover: 0.7, cooldown: 1.5, reach: 2.8, damage: 24, arc: 1.4, poise: true, knockScale: 0.25, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  lairbrute: { hp: 480, radius: 1.1, speed: 3.1, windup: 1.15, active: 0.08, recover: 0.75, cooldown: 1.6, reach: 2.9, damage: 26, arc: 1.5, poise: true, knockScale: 0.2, spawn: 0.5, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  hellwarder: { hp: 260, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 21, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  hellchanneler: { hp: 230, radius: 0.55, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  // The raids's, Gruul's Lair's (2026-12-23).
  gronnpriest: { hp: 230, radius: 1.0, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.3, damage: 17, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  seagiant: { hp: 700, radius: 1.05, speed: 2.3, windup: 1.4, active: 0.12, recover: 0.95, cooldown: 2.0, reach: 2.8, damage: 31, arc: 1.9, poise: true, knockScale: 0.1, spawn: 0.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The Lost Ones: stooping outcasts of the swamp, a spiked club swung overhand.
  lostone: { hp: 175, radius: 0.5, speed: 3.2, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.65, damage: 14, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.32, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The Barrens' giraffes: yellow till hit, then a slow swing of that long neck.
  giraffe: { hp: 230, radius: 0.7, speed: 4.2, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.6, reach: 2.2, damage: 15, arc: 1.3, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.8 },
  // Blackrock Depths' hounds: quick, thin and always in packs.
  firehound: { hp: 135, radius: 0.55, speed: 4.6, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.15, reach: 1.7, damage: 12, arc: 1.3, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.75 },
  // Dire Maul's arcane remnants: a claw's sweep.
  arcaneelemental: { hp: 210, radius: 0.6, speed: 3.4, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.7, damage: 14, arc: 1.5, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.35, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.42, clipTo: 0.8 },
  // Gnomeregan's machines: the tank rears and drives both front claws down, the sentry pecks fast, the enforcer swings a pincer.
  gnometank: { hp: 290, radius: 0.95, speed: 3.0, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.6, reach: 2.2, damage: 19, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.25, clipAttack: 'Slam', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  gnomestrider: { hp: 150, radius: 0.55, speed: 4.3, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.8, damage: 13, arc: 1.2, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Peck', clipFrom: 0.0, clipImpact: 0.5, clipTo: 0.92 },
  gnomebot: { hp: 240, radius: 0.7, speed: 2.8, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.9, damage: 17, arc: 1.6, poise: false, knockScale: 0.4, spawn: 0.5, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The war golems: slow, heavy and hard to stop, both fists raised high before they come down.
  wargolem: { hp: 330, radius: 0.85, speed: 2.3, windup: 1.25, active: 0.12, recover: 0.8, cooldown: 1.8, reach: 2.4, damage: 21, arc: 1.7, poise: true, knockScale: 0.2, spawn: 0.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The borer worms, reared up out of the ground: slow to come, a long reach, a readable coil back before the stab.
  borer: { hp: 210, radius: 0.6, speed: 2.6, windup: 1.0, active: 0.1, recover: 0.6, cooldown: 1.5, reach: 2.2, damage: 15, arc: 1.0, poise: false, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Strike', clipFrom: 0.1, clipImpact: 0.65, clipTo: 1.2 },
  grub: { hp: 150, radius: 0.42, speed: 2.4, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 1.3, damage: 11, arc: 1.3, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.62, clipTo: 1.2 },
  grubdevourer: { hp: 260, radius: 0.58, speed: 2.3, windup: 1.0, active: 0.08, recover: 0.65, cooldown: 1.5, reach: 1.6, damage: 17, arc: 1.4, poise: false, knockScale: 0.45, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.62, clipTo: 1.2 },
  // The haunted woods' deathless (built in Blender, scripts/blender/forsaken.py): the free risen dead, gaunt and rotting in
  // their old gear. Wardens in an iron helm and spiked pauldrons with a cleaver; plaguebrewers in long dark-green hooded
  // robes, throwing flasks of glowing green plague from range; nightblades, hooded, quick, a dagger in each hand.
  gravewarden: { hp: 160, radius: 0.45, speed: 3.1, windup: 0.95, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.6, damage: 13, arc: 1.4, poise: false, knockScale: 0.95, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  plaguebrewer: { hp: 115, radius: 0.42, speed: 2.9, windup: 1.0, active: 0.05, recover: 0.6, cooldown: 2.0, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Throw', clipFrom: 0.1, clipImpact: 0.55, clipTo: 0.95, ranged: { shot: 'hex', speed: 9, range: 9 } },
  deathstalker: { hp: 125, radius: 0.42, speed: 3.7, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.3, damage: 11, arc: 1.4, poise: false, knockScale: 1.05, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Stab', clipFrom: 0.15, clipImpact: 0.38, clipTo: 0.8 },
  // The Scholomance Necromancer (scripts/blender/necromancer.py): a living cultist of the plague, after Classic's Cult of
  // the Damned (Scholomance, Stratholme, the Plaguelands): black robe, tall pointed hat, a staff with a green crystal. He
  // keeps back among the dead he raised and throws shadow bolts. In the haunted woods' skeleton and zombie camps until
  // the Plaguelands come.
  necromancer: { hp: 120, radius: 0.42, speed: 2.8, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9.5 } },
  goblin: { hp: 84, radius: 0.4, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.25, damage: 6, arc: 1.6, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  minion: { hp: 120, radius: 0.42, speed: 2.7, windup: 0.95, active: 0.08, recover: 0.5, cooldown: 1.3, reach: 1.4, damage: 9, arc: 1.6, poise: false, knockScale: 1, spawn: 1.6, hurt: 0.4, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipFrom: 0.1, clipImpact: 0.45, clipTo: 1.0 },
  chieftain: { hp: 1300, radius: 0.9, speed: 2.3, windup: 1.4, active: 0.12, recover: 0.9, cooldown: 1.6, reach: 2.7, damage: 30, arc: 1.6, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: '1H_Melee_Attack_Jump_Chop', clipFrom: 0.15, clipImpact: 0.8, clipTo: 1.33 },
  archer: { hp: 102, radius: 0.42, speed: 2.8, windup: 0.9, active: 0.05, recover: 0.6, cooldown: 1.6, reach: 1.2, damage: 8, arc: 1, poise: false, knockScale: 1, spawn: 1.6, hurt: 0.4, clipAttack: '1H_Ranged_Shoot', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0, ranged: { shot: 'bolt', speed: 13, range: 8 } },
  skelmage: { hp: 135, radius: 0.42, speed: 2.4, windup: 1.1, active: 0.05, recover: 0.7, cooldown: 2.2, reach: 1.2, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 1.6, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 8.5, range: 9 } },
  // The forest's wolves: quick, fragile, in packs; a short bite with a readable lunge.
  wolf: { hp: 66, radius: 0.45, speed: 4.6, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.3, damage: 5, arc: 1.4, poise: false, knockScale: 1.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The cave's vermin: rats (quick, weak, in swarms; a hit interrupts them) and spiders (heavier, a slow venomous lunge
  // that can't be interrupted).
  // Spiders (scripts/blender/spider.py, on Quaternius's spider rig): the Green Recluse above, the cave's; and the
  // Wildthorn Lurker, Moonwood's, in nests: bigger, tougher and a little quicker, a lunge just as heavy and unstoppable.
  tarantula: { hp: 270, radius: 0.6, speed: 3.5, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.4, reach: 1.6, damage: 16, arc: 1.3, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: 'Spider_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 }, // (the round, shaggy one: rarebugs.py)
  spiderlurker: { hp: 260, radius: 0.5, speed: 3.7, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.4, reach: 1.6, damage: 16, arc: 1.3, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: 'Spider_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  rat: { hp: 45, radius: 0.4, speed: 4.4, windup: 0.6, active: 0.08, recover: 0.45, cooldown: 0.9, reach: 1.1, damage: 4, arc: 1.4, poise: false, knockScale: 1.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Rat_Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The swamp's: frogs (weak hoppers), wasps (fast, fragile stingers) and snakes (a long, readable lunge; a hit can
  // stop it).
  frog: { hp: 70, radius: 0.5, speed: 3.6, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.3, damage: 6, arc: 1.4, poise: false, knockScale: 1.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Frog_Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  wasp: { hp: 50, radius: 0.45, speed: 4.8, windup: 0.55, active: 0.08, recover: 0.45, cooldown: 0.9, reach: 1.3, damage: 5, arc: 1.4, poise: false, knockScale: 1.6, spawn: 0.5, hurt: 0.25, clipAttack: 'Wasp_Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The snake is the Deviate Adder (scripts/blender/serpent.py adder): a big banded ground snake, the front raised to
  // strike. The Emperor Cobra beside it is the rearing hooded serpent of Wailing Caverns and Zul'Gurub (serpent.py
  // serpent): slow, tough and tall; it draws its hood back and strikes down over a long reach. Can't be interrupted.
  serpent: { hp: 250, radius: 0.6, speed: 2.9, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.3, damage: 17, arc: 1.1, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: 'Serpent_Strike', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  snake: { hp: 140, radius: 0.55, speed: 3.2, windup: 0.95, active: 0.1, recover: 0.6, cooldown: 1.3, reach: 1.9, damage: 13, arc: 1.0, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.3, clipAttack: 'Adder_Strike', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  // The crypt's zombies (Rotting Dead): slow and sturdy, both fists brought down overhead, a swing you can see
  // coming. A hit interrupts it.
  zombie: { hp: 150, radius: 0.45, speed: 2.2, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 1.4, damage: 11, arc: 1.4, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.95 },
  // Ghouls (Gravegnaw Ghouls): the zombie's quick, frail kin; they come loping in and rake with both claws, a short
  // wind-up, often.
  // The abominations (Steve, 2026-12-15; the Plaguelands' brutes, parked in the haunted woods till that zone ships): huge, slow
  // and hard-hitting. The Butcher hacks with his cleaver; the Spewer keeps back and spits bile.
  abomination: { hp: 420, radius: 0.8, speed: 2.1, windup: 1.3, active: 0.1, recover: 0.85, cooldown: 1.9, reach: 2.1, damage: 26, arc: 1.7, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The Mossrot trolls (Steve, 2026-12-16: "moss flayers", Classic's Mossflayer tribe of Zul'Mashar; parked in the haunted
  // woods till the Plaguelands ship): the Shambler is one of their risen dead, hunched and white-haired, raking with
  // both claws like the ghoul but slower and tougher; the Cannibal one of the living, the troll witch doctor's hexes.
  mossflayer: { hp: 170, radius: 0.5, speed: 3.0, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.6, damage: 13, arc: 1.4, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.95 },
  mosscannibal: { hp: 120, radius: 0.48, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'hex', speed: 9, range: 9 } },
  abomspewer: { hp: 340, radius: 0.8, speed: 2.0, windup: 1.2, active: 0.05, recover: 0.8, cooldown: 2.3, reach: 1.6, damage: 20, arc: 1, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: 'Throw', clipFrom: 0.1, clipImpact: 0.55, clipTo: 0.95, ranged: { shot: 'hex', speed: 8, range: 9 } },
  ghoul: { hp: 100, radius: 0.45, speed: 3.8, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.5, damage: 9, arc: 1.4, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.95 },
  // The desert's: bandits (quick blades, in gangs), pricklings (small biting cacti) and thornhulks (big cactus brutes
  // that can't be interrupted).
  bandit: { hp: 95, radius: 0.42, speed: 3.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.35, damage: 8, arc: 1.6, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  prickling: { hp: 60, radius: 0.45, speed: 3.4, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 1.0, reach: 1.2, damage: 5, arc: 1.4, poise: false, knockScale: 1.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite_Front', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The desert's carrion birds (scripts/blender/vulture.py: their own rig, always on the wing): vultures in flocks,
  // hovering, then a swoop that rakes with the talons (a readable rear-up first); a hit knocks one out of it. Further
  // in, the rocs: the same bird twice the size in red, a heavier rake that can't be interrupted.
  // The red canyons' wind serpents (scripts/blender/windserpent.py: a rig of their own, always on the wing): the
  // Cloud Serpent, in twos and threes, hanging upright in the air on its wings, rearing back and striking in with a
  // bite; further in, the Elder Cloud Serpent, the same serpent half as big again in lilac and white, keeping back and
  // breathing lightning (the old world's wind serpents' Lightning Breath).
  windserpent: { hp: 120, radius: 0.55, speed: 3.9, windup: 0.8, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.7, damage: 10, arc: 1.2, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  skycoil: { hp: 250, radius: 0.75, speed: 3.3, windup: 1.1, active: 0.05, recover: 0.7, cooldown: 2.2, reach: 1.6, damage: 18, arc: 1, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: 'Breath', clipFrom: 0.05, clipImpact: 0.5, clipTo: 1.0, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // The jungle's pterrordaxes (scripts/blender/pterrordax.py: their own rig, always on the wing): Amberwing
  // Pterrordaxes in twos to fours, hovering on great tan wings; it rears back with its wings high and its long beak
  // gaping, then lunges in and snaps (Bite: the snap at half way).
  pterrordax: { hp: 130, radius: 0.6, speed: 4.4, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.25, reach: 1.8, damage: 10, arc: 1.3, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.5, clipTo: 1.0 },
  vulture: { hp: 90, radius: 0.5, speed: 4.2, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.6, damage: 8, arc: 1.5, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Rake', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  // Moonwood's owls (scripts/blender/owl.py: the vulture's kind of bird rig, always on the wing): snowy owls in
  // parliaments, as Classic Teldrassil's strigid owls and Winterspring's (Steve, 2026-12-15: one owl type). They rear back on raised wings and rake with their talons, landing at 55%.
  owl: { hp: 150, radius: 0.55, speed: 4.4, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.7, damage: 13, arc: 1.5, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.3, clipAttack: 'Rake', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  // Moonwood's faerie dragons (scripts/blender/faeriedragon.py: a rig of their own, always on the wing): Glimmerwing
  // flights, as Classic Feralas's Sprite Darters: little turquoise lizards on butterfly wings, leaving you be until hit
  // (PASSIVE). One form (Steve 2026-12-15: only the lighter one). It rears back and darts in to bite, snapping at 50%.
  faerie: { hp: 110, radius: 0.5, speed: 4.6, windup: 0.75, active: 0.08, recover: 0.45, cooldown: 1.15, reach: 1.5, damage: 11, arc: 1.4, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.5, clipTo: 1.0 },
  roc: { hp: 280, radius: 0.75, speed: 3.6, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.6, reach: 2.1, damage: 17, arc: 1.6, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: 'Rake', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  // The red canyons' chimaeras (scripts/blender/chimaera.py: their own rig, always on the wing): two-headed, hovering on
  // broad gold wings; they rear back and lunge, both heads snapping (the left a beat ahead). Big and heavy: can't be interrupted.
  chimaera: { hp: 320, radius: 0.8, speed: 3.6, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.6, reach: 2.4, damage: 18, arc: 1.7, poise: true, knockScale: 0.4, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  thornhulk: { hp: 330, radius: 0.65, speed: 2.2, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.7, reach: 1.9, damage: 20, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Punch', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  spider: { hp: 200, radius: 0.55, speed: 3.4, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.4, reach: 1.6, damage: 14, arc: 1.2, poise: true, knockScale: 0.6, spawn: 0.6, hurt: 0.25, clipAttack: 'Spider_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  // The forest's Defias Cutthroats (the desert's bandits in red masks and brown leather: quick blades, in gangs), and ogres (worth two goblin bruisers:
  // very slow, a huge, wide maul swing that can't be interrupted; the two-headed Twinmage hangs back and hurls fireballs). The cave's bats: quick, fragile, in flocks.
  woodbandit: { hp: 95, radius: 0.42, speed: 3.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.35, damage: 8, arc: 1.6, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  footpad: { hp: 95, radius: 0.42, speed: 3.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.35, damage: 8, arc: 1.6, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The Defias Rogue Wizard: the outlaws' renegade fire mage, in with the cutthroats from the second tier on; keeps back
  // and throws fire.
  banditmage: { hp: 90, radius: 0.42, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 10, range: 9 } },
  shadowmage: { hp: 90, radius: 0.42, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 10, range: 9 } },
  ogre: { hp: 720, radius: 0.85, speed: 2.0, windup: 1.45, active: 0.12, recover: 0.95, cooldown: 2.0, reach: 2.4, damage: 34, arc: 1.8, poise: true, knockScale: 0.15, spawn: 0.6, hurt: 0.2, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  ogremage: { hp: 420, radius: 0.85, speed: 2.0, windup: 1.2, active: 0.05, recover: 0.8, cooldown: 2.4, reach: 1.6, damage: 22, arc: 1, poise: false, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 8.5, range: 10 } },
  // The cave's bats (scripts/blender/bat.py: their own rig, always on the wing): Gloomfang Bats in flocks; Pallid
  // Nightwings (the bat in ash grey and pale pink, drawn bigger) among the later ones. It rears back with its wings
  // thrown high and its mouth gaping, then lunges in and bites (Bite: the snap at half way).
  bat: { hp: 80, radius: 0.5, speed: 4.6, windup: 0.7, active: 0.08, recover: 0.45, cooldown: 1.1, reach: 1.5, damage: 7, arc: 1.4, poise: false, knockScale: 1.3, spawn: 0.5, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.5, clipTo: 1.0 },
  nightwing: { hp: 240, radius: 0.7, speed: 4.0, windup: 0.9, active: 0.1, recover: 0.6, cooldown: 1.5, reach: 1.9, damage: 15, arc: 1.5, poise: true, knockScale: 0.6, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.0, clipImpact: 0.5, clipTo: 1.0 },
  // The goblins' heavy, the crew's hired muscle in iron with a spiked mace and a buckler (the brute's job up top).
  // Feralas' treants (scripts/blender/treant.py, a smooth walking tree on KayKit's Barbarian rig), as Classic's Warpwood
  // treants of Dire Maul, Feralas's Wandering Forest Walkers and Felwood's Irontree Stompers: the Irontree Stomper, slow and
  // heavy, a long clawed swipe; the Warpwood Tangler (violet leaves, vines round its arms) keeps back and hurls green bolts
  // of the wild. Both barely moved by knockback; can't be interrupted.
  treant: { hp: 400, radius: 0.5, speed: 2.3, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 1.6, damage: 22, arc: 1.6, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.25, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.2 },
  treantcaster: { hp: 300, radius: 0.8, speed: 2.2, windup: 1.15, active: 0.05, recover: 0.8, cooldown: 2.3, reach: 1.6, damage: 18, arc: 1, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'hex', speed: 8.5, range: 10 } },
  // The goblin crews' Venture Co. Shredder (scripts/blender/shredder.py, a new walker on the Barbarian's rig), as Classic
  // Stonetalon's and Ashenvale's logging shredders: slow, heavy, a long reach with the buzz saw on its right arm. Can't be interrupted.
  shredder: { hp: 460, radius: 0.85, speed: 2.3, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.9, reach: 2.4, damage: 26, arc: 1.5, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  hobgoblin: { hp: 360, radius: 0.6, speed: 2.2, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 1.9, damage: 22, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.25, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The snowfields': snowlings (little yetis in swarms), ice wolves (a pack hunter, a little tougher than the forest's),
  // frost raiders (axe-men, in war parties) and yetis (the Mountain Yeti, rebuilt WoW-style, scripts/blender/yeti.py: the heavy,
  // a slow two-fisted smash that can't be interrupted).
  snowling: { hp: 60, radius: 0.45, speed: 3.5, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 1.0, reach: 1.2, damage: 5, arc: 1.4, poise: false, knockScale: 1.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite_Front', clipFrom: 0, clipImpact: 0.25, clipTo: 0.4 },
  canyonwolf: { hp: 80, radius: 0.45, speed: 4.6, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.3, damage: 6, arc: 1.4, poise: false, knockScale: 1.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  silvermane: { hp: 90, radius: 0.45, speed: 4.6, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.3, damage: 7, arc: 1.4, poise: false, knockScale: 1.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 }, // (the Hinterlands' Silvermane Wolf, in the wild plains' highlands until that zone ships: the timber wolf in silver-white, a touch tougher)
  raider: { hp: 110, radius: 0.42, speed: 3.4, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.4, damage: 9, arc: 1.6, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'SwordSlash', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.0 },
  yeti: { hp: 380, radius: 0.65, speed: 2.2, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 1.9, damage: 22, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.12, clipImpact: 0.56, clipTo: 0.85 },
  // The forest's orcs (warriors with their wolves; a heavy cleaver swing), and its wild beasts on their own: stags
  // (a slow, hard antler charge that can't be stopped) and foxes (quick, weak). The red canyons' raptors (fast biters, in
  // packs). The cave's oozes (spiked, in clusters) and mushnubs (little fungi; the grown ones heavy). The swamp's oozes
  // and mirefins (fishmen in shoals). The crypt's ghosts (drifting, a cold touch) and wraiths (flying skulls, a hard
  // butt that can't be stopped).
  orc: { hp: 170, radius: 0.5, speed: 3.0, windup: 0.95, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.6, damage: 13, arc: 1.6, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The Barrens' zhevras, as WoW's: striped, horned, yellow till hit, a quick butt of the horn.
  zhevra: { hp: 180, radius: 0.6, speed: 4.4, windup: 0.95, active: 0.1, recover: 0.6, cooldown: 1.5, reach: 1.9, damage: 14, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.8 },
  stag: { hp: 190, radius: 0.6, speed: 4.2, windup: 1.05, active: 0.1, recover: 0.6, cooldown: 1.5, reach: 1.8, damage: 15, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.8 },
  fox: { hp: 50, radius: 0.4, speed: 4.6, windup: 0.6, active: 0.08, recover: 0.45, cooldown: 0.9, reach: 1.15, damage: 4, arc: 1.4, poise: false, knockScale: 1.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  raptor: { hp: 90, radius: 0.5, speed: 4.6, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 1.0, reach: 1.4, damage: 7, arc: 1.4, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.83 },
  ooze: { hp: 120, radius: 0.6, speed: 2.6, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.6, damage: 9, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: 'Slam', clipFrom: 0.1, clipImpact: 0.56, clipTo: 1.1 },
  jadeooze: { hp: 120, radius: 0.6, speed: 2.6, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.6, damage: 9, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.6, hurt: 0.3, clipAttack: 'Slam', clipFrom: 0.1, clipImpact: 0.56, clipTo: 1.1 },
  spikeooze: { hp: 110, radius: 0.5, speed: 2.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.3, damage: 9, arc: 1.4, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite_Front', clipFrom: 0, clipImpact: 0.25, clipTo: 0.4 },
  tarooze: { hp: 170, radius: 0.65, speed: 2.5, windup: 0.9, active: 0.08, recover: 0.65, cooldown: 1.4, reach: 1.7, damage: 12, arc: 1.5, poise: false, knockScale: 0.7, spawn: 0.6, hurt: 0.3, clipAttack: 'Slam', clipFrom: 0.1, clipImpact: 0.56, clipTo: 1.1 },
  mushnub: { hp: 55, radius: 0.45, speed: 3.3, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 1.0, reach: 1.2, damage: 5, arc: 1.4, poise: false, knockScale: 1.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite_Front', clipFrom: 0, clipImpact: 0.25, clipTo: 0.4 },
  mushbrute: { hp: 340, radius: 0.65, speed: 2.3, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.7, reach: 1.8, damage: 20, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite_Front', clipFrom: 0, clipImpact: 0.25, clipTo: 0.4 },
  mirefin: { hp: 120, radius: 0.45, speed: 3.2, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.4, damage: 9, arc: 1.6, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  ghost: { hp: 100, radius: 0.45, speed: 3.0, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.4, damage: 9, arc: 1.4, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Punch', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  wraith: { hp: 220, radius: 0.55, speed: 3.4, windup: 1.1, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.6, damage: 16, arc: 1.2, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.25, clipAttack: 'Headbutt', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The dragon peaks': whelps (small dragons that keep back and spit fire), drakes (the heavy: a hard, wide bite) and
  // fire elementals (type ids kept from the cinder golems they replaced, 2026-12-14: 'golemling' the Burning Exile, a
  // brute of living flame in threes, 'golem' the Molten War Golem, floating basalt and lava, slow and very hard to stop). The haunted
  // woods': witches (keep back and hurl fire). The wild plains': bulls (a heavy charge that can't be stopped) and
  // tallgrass striders (plainstriders: big flightless birds on long legs, in flocks; they leave you be, then peck). The jungle's: tribesmen (spears, in war parties), birbs (quick, fragile
  // pecking birds), armabees (armoured bees) and monkrooses (the heavy: a big, wide swipe).
  whelp: { hp: 85, radius: 0.45, speed: 3.2, windup: 0.95, active: 0.05, recover: 0.6, cooldown: 2.0, reach: 1.2, damage: 11, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0, ranged: { shot: 'fireball', speed: 9, range: 8 } },
  blackwhelp: { hp: 85, radius: 0.45, speed: 3.2, windup: 0.95, active: 0.05, recover: 0.6, cooldown: 2.0, reach: 1.2, damage: 11, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0, ranged: { shot: 'fireball', speed: 9, range: 8 } },
  // The dragon peaks' harpies (the first mob built in Blender, scripts/blender/harpy.py): quick, in flocks, a wide
  // two-winged swipe (the knight's two-handed chop, her wings sweeping down).
  // The pirate cove's naga (built in Blender, scripts/blender/naga.py): serpent-folk wardens of the shallows, in
  // pairs and threes, a long trident thrust (the knight's two-handed stab) that reaches past a sword's.
  naga: { hp: 150, radius: 0.5, speed: 3.3, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.9, damage: 12, arc: 1.0, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: '2H_Melee_Attack_Stab', clipFrom: 0.2, clipImpact: 0.75, clipTo: 1.3 },
  // The cave's kobolds (built in Blender, scripts/blender/kobold.py): small, hunched rat-folk diggers in gangs, a
  // candle on the head and a pickaxe in hand; weak alone, quick, an overhead pick chop (the rogue's one-handed chop).
  kobold: { hp: 85, radius: 0.4, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.3, reach: 1.35, damage: 8, arc: 1.2, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The swamp's murlocs (scripts/blender/murloc.py): hunched frog-fish folk with a crest of fins, in shoals of three
  // to five; a quick, darting jab of a short fishing spear (the rogue's one-handed stab). Their Tideseers
  // (scripts/blender/murloc_caster.py, on the murloc) keep back and fling bolts of seawater from a clam-topped staff.
  murloc: { hp: 95, radius: 0.42, speed: 3.7, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.5, damage: 8, arc: 1.0, poise: false, knockScale: 1.15, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Stab', clipFrom: 0.12, clipImpact: 0.4, clipTo: 0.9 },
  tideseer: { hp: 95, radius: 0.42, speed: 3.1, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 12, arc: 1, poise: false, knockScale: 1.15, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'waterbolt', speed: 9, range: 9 } },
  // The wild plains' centaurs (scripts/blender/centaur.py: KayKit's Barbarian from the waist up on a horse's body of
  // its own): big, quick nomad raiders in war bands of two to four; rears up on its hind legs as the axe goes back
  // and stamps down as it lands (the one-handed chop), a wide, heavy blow. Too big to stagger.
  centaur: { hp: 240, radius: 0.75, speed: 4.4, windup: 1.0, active: 0.1, recover: 0.6, cooldown: 1.6, reach: 2.1, damage: 16, arc: 1.6, poise: true, knockScale: 0.45, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Their casters, the windseers (scripts/blender/centaur_caster.py, on the centaur with KayKit's Rogue from the waist up):
  // keep back among the warhoofs and hurl crackling bolts of lightning from a golden staff.
  centaurcaster: { hp: 150, radius: 0.7, speed: 3.8, windup: 1.0, active: 0.05, recover: 0.6, cooldown: 2.0, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // Their heavy brutes, the ironhoofs (scripts/blender/centaur_mauler.py, on the centaur): helmed and plated in red,
  // a great two-handed warhammer; slow, and the hammer comes down hard (they rear as it goes up).
  centaurbrute: { hp: 340, radius: 0.8, speed: 3.6, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 2.0, reach: 2.3, damage: 24, arc: 1.8, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The naga's casters (scripts/blender/naga_caster.py, built on the Naga): sea-witches with a staff and a fin hood,
  // standing off about 9 m among the tidewardens and hurling bolts of seawater.
  nagacaster: { hp: 120, radius: 0.5, speed: 2.8, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'waterbolt', speed: 9, range: 9 } },
  // The wild plains' quillbacks (scripts/blender/quilboar.py): hunched boar-folk brutes with a crest of quills, in war
  // bands; a thorn-studded club brought down overhead (the barbarian's one-handed chop).
  tauren: { hp: 300, radius: 0.6, speed: 3.1, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.1, damage: 20, arc: 1.8, poise: true, knockScale: 0.4, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  taurencaster: { hp: 170, radius: 0.6, speed: 2.9, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 16, arc: 1, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  quilboar: { hp: 120, radius: 0.5, speed: 3.3, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.4, reach: 1.5, damage: 11, arc: 1.2, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The quillbacks' earth-caster (scripts/blender/quilboar_caster.py, on the tusker): in a long red robe, keeps back
  // and hurls glowing rocks from a root-bound staff.
  earthcaller: { hp: 110, radius: 0.5, speed: 2.9, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'rock', speed: 9, range: 9 } },
  // The kobolds' earth-caster (scripts/blender/kobold_geomancer.py, on the kobold): keeps back and hurls glowing rocks.
  // The goblins' caster: keeps his distance and hurls fireballs.
  // The Imp (scripts/blender/imp.py, KayKit Barbarian rig): a small pale-grey demon with long ridged horns, broad
  // ears and a grin of little teeth, legs wreathed in fire; as Classic's imps, it keeps its distance and throws firebolts.
  imp: { hp: 80, radius: 0.35, speed: 3.6, windup: 0.85, active: 0.05, recover: 0.55, cooldown: 1.8, reach: 1.1, damage: 11, arc: 1, poise: false, knockScale: 1.4, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 10, range: 9 } },
  goblincaster: { hp: 90, radius: 0.4, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 8.5, range: 9 } },
  rockcaller: { hp: 90, radius: 0.4, speed: 3.0, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 12, arc: 1, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'rock', speed: 9, range: 9 } },
  // The harpies' spellcasters (scripts/blender/harpy_caster.py, built on the Harpy): Stormcallers, in storm violet
  // with a crown of cyan plumes, keeping about 9 m back among the flock and hurling crackling bolts of lightning.
  harpycaster: { hp: 105, radius: 0.45, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.6, cooldown: 2.0, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // The drakonids' caster (scripts/blender/drakonid.py caster, on the broodguard): hooded, keeps back and casts fireballs from a staff.
  drakonidcaster: { hp: 170, radius: 0.55, speed: 2.9, windup: 1.1, active: 0.05, recover: 0.65, cooldown: 2.2, reach: 1.2, damage: 18, arc: 1, poise: false, knockScale: 0.8, spawn: 0.6, hurt: 0.35, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  blackflamecaller: { hp: 170, radius: 0.55, speed: 2.9, windup: 1.1, active: 0.05, recover: 0.65, cooldown: 2.2, reach: 1.2, damage: 18, arc: 1, poise: false, knockScale: 0.8, spawn: 0.6, hurt: 0.35, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  // The Dark Iron dwarves of the dragon peaks (scripts/blender/oldkin.py): the Ironguard, short and broad in
  // blackened plate behind a shield, a heavy hammer, barely knocked back; the Firebinder keeps back and hurls fire.
  ironguard: { hp: 280, radius: 0.5, speed: 2.7, windup: 1.1, active: 0.08, recover: 0.7, cooldown: 1.7, reach: 1.4, damage: 17, arc: 1.2, poise: false, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  firebinder: { hp: 150, radius: 0.5, speed: 2.7, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 16, arc: 1, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  // The dragon peaks' drakonid (built in Blender on KayKit's Barbarian, scripts/blender/drakonid.py): hulking
  // dragonkin broodguards, hunched, in pairs among the drakes, a long glaive swept down in both hands (the knight's
  // two-handed chop): a hard, wide cut that can't be stopped.
  // The cave's troggs (scripts/blender/trogg.py, on KayKit's Barbarian): Gravelback Skullbashers, hunched, long-armed
  // cave brutes crusted with stone, in bands; a stone-studded club brought down overhead (the barbarian's one-handed chop).
  trogg: { hp: 130, radius: 0.5, speed: 3.3, windup: 0.95, active: 0.08, recover: 0.55, cooldown: 1.4, reach: 1.6, damage: 12, arc: 1.3, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Their earth-casters (scripts/blender/trogg_caster.py, on the trogg): Gravelback Geomancers, slate-blue, in a hide
  // mantle, a rough stone in the fist; keep back and hurl rocks.
  troggcaster: { hp: 105, radius: 0.5, speed: 3.0, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'rock', speed: 9, range: 9 } },
  // Feralas' gnolls (built in Blender on KayKit's Barbarian, scripts/blender/gnoll.py): hunched hyena-men in packs.
  // Scavengers: a crude cleaver brought down overhead (the one-handed chop), a little tougher than a kobold.
  orccaster: { hp: 125, radius: 0.5, speed: 2.9, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 0.95, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  gnoll: { hp: 110, radius: 0.45, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.3, reach: 1.5, damage: 10, arc: 1.3, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Night elves (scripts/blender/nightelf.py and nightelf_druid.py, on KayKit's Rogue and Knight): Night Elf
  // Sentinels, quick and tall, a crescent glaive swept down across (a long reach), and their Druids, in brown hooded robes
  // with a leafy staff (as Classic WoW's druids; Steve), keeping about 9 m back and calling down lightning.
  nightelf: { hp: 150, radius: 0.45, speed: 3.9, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.3, reach: 1.8, damage: 12, arc: 1.5, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipFrom: 0.1, clipImpact: 0.45, clipTo: 1.0 },
  // Bears (scripts/blender/bear.py, a new body on Quaternius's wolf rig): the snowfields' Gray Bear, as the bears of
  // Classic Dun Morogh, Alterac and Winterspring. Heavy and quick, in pairs and threes: a lunging bite and swipe.
  // Scorpids (scripts/blender/scorpid.py, a new body on Quaternius's spider rig, a tail of new bones): the desert's
  // Scorpid Hunter, as the scorpids of Classic Tanaris, Durotar and Silithus. Wide, low and tough; the claws snap
  // and the sting whips over its head (a long reach). Can't be interrupted.
  // Thunder lizards (scripts/blender/thunderlizard.py, a new smooth body on Quaternius's bull rig and its clips, the
  // kodo's road): the wild plains' Thunder Lizard, as the thunder lizards of Classic's Durotar, Barrens and
  // Desolace: a low rhino of a lizard with a double row of crystal plates down its back; heavy and hard to shift, it
  // lowers its horned head and butts, and from further off throws lightning from its horn as it comes (never backing off).
  thunderlizard: { hp: 300, radius: 1.1, speed: 3.5, windup: 0.95, active: 0.1, recover: 0.75, cooldown: 1.5, reach: 2.4, damage: 16, arc: 1.3, poise: true, knockScale: 0.35, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0, bolt: { shot: 'lightning', speed: 12, range: 11 } },
  // Kodos (scripts/blender/kodo.py, a new smooth body on Quaternius's bull rig and its clips): the red canyons' Ashback
  // Kodo, as the kodos of Classic's Barrens and Desolace: huge, slow and placid (they leave you be until one of the herd
  // is hit), then a lowered head and a heavy swing of the horns (a long reach). Hard to knock about; can't be interrupted.
  kodo: { hp: 360, radius: 1.3, speed: 3.2, windup: 1.05, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 2.6, damage: 18, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.7, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  // Basilisks (scripts/blender/basilisk.py, a new six-legged body on Quaternius's spider rig, new neck, jaw and tail
  // bones): the red canyons' Saltstone Basilisk, as the basilisks of Classic's Badlands, Blasted Lands and Desolace.
  // Slow and armoured; rears back and snaps its jaws shut in a lunge. Can't be interrupted.
  basilisk: { hp: 260, radius: 0.85, speed: 3.0, windup: 1.0, active: 0.1, recover: 0.75, cooldown: 1.5, reach: 1.9, damage: 16, arc: 1.2, poise: true, knockScale: 0.45, spawn: 0.6, hurt: 0.25, clipAttack: 'Basilisk_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  // Crocolisks (scripts/blender/crocolisk.py, a body, rig and clips of their own on the dragon kit): the swamp's
  // River Crocolisk, as the six-legged crocolisks of the Wetlands, Stranglethorn and Dustwallow. Long, low and
  // tough; slow on land, the long snout lunges and snaps (a long reach). Can't be interrupted.
  crocolisk: { hp: 210, radius: 0.6, speed: 3.3, windup: 0.9, active: 0.08, recover: 0.65, cooldown: 1.35, reach: 1.9, damage: 14, arc: 1.1, poise: true, knockScale: 0.6, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  // The Elder Diemetradon (scripts/blender/sailback.py, the crocolisk's road on the dragon kit): Un'Goro Crater's
  // sail-backed lizards, as Un'Goro's diemetradons. Squat on four legs under a tall red sail, tusked; bites.
  sailback: { hp: 250, radius: 0.75, speed: 3.0, windup: 0.9, active: 0.08, recover: 0.65, cooldown: 1.35, reach: 1.9, damage: 15, arc: 1.1, poise: true, knockScale: 0.6, spawn: 0.6, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  // Crabs (scripts/blender/crab.py, a new body on Quaternius's spider rig): the pirate cove's Shore Crawler, as
  // the crawlers of Classic Westfall, Darkshore and Durotar. Tall on spindly legs, a big crusher claw and a long
  // cutter; the claws snap down together. Can't be interrupted.
  crab: { hp: 190, radius: 0.55, speed: 3.5, windup: 0.9, active: 0.1, recover: 0.65, cooldown: 1.35, reach: 1.6, damage: 13, arc: 1.2, poise: true, knockScale: 0.6, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.83 },
  // Silithids (scripts/blender/silithid.py on Quaternius's spider rig, silithid_wasp.py on his wasp rig): the desert's
  // Silithid, as the hives of Classic Silithus, Tanaris and Un'Goro. Burrowers ('silithid': domed and chunky, the old
  // world's tunnelers) swarm in threes and fours; an ambusher ('silithidreaver': high on long thin legs, scythes raised, a
  // slow, wide double cut that can't be interrupted) leads the bigger swarms; stingers hover over them and dart in.
  silithid: { hp: 150, radius: 0.5, speed: 3.9, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.7, damage: 11, arc: 1.4, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Silithid_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  silithidreaver: { hp: 320, radius: 0.65, speed: 3.4, windup: 1.05, active: 0.1, recover: 0.75, cooldown: 1.5, reach: 2.1, damage: 19, arc: 1.7, poise: true, knockScale: 0.4, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.83 },
  silithidwasp: { hp: 85, radius: 0.5, speed: 4.4, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.6, damage: 8, arc: 1.3, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Stinger_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  scorpid: { hp: 230, radius: 0.55, speed: 3.6, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.4, reach: 1.6, damage: 15, arc: 1.3, poise: true, knockScale: 0.55, spawn: 0.6, hurt: 0.25, clipAttack: 'Scorpid_Attack', clipFrom: 0.05, clipImpact: 0.5, clipTo: 0.95 },
  // Worgs (scripts/blender/worg.py, a new body on Quaternius's wolf rig): the haunted woods' Worg, as Classic
  // Silverpine's and Duskwood's worgs: a wolf grown huge and savage, a great black mane; quick, in packs, a lunging bite.
  // The felhound (scripts/blender/oldhounds.py, a new body on Quaternius's wolf rig): a demon's hunting hound, as Classic
  // Felwood's and the Blasted Lands' felhounds: two tentacles, an eyeless jaw, bone horns; parked by Moonwood's fel
  // circle with the satyrs until Felwood is built. Tough and quick, a savage bite.
  // The plaguehound (scripts/blender/plaguehound.py, a new body on Quaternius's wolf rig): Classic's Eastern Plaguelands
  // darkhounds, a lean teal hound with glowing green runes, a pale spiky mane and paws in plague fire; in packs in the
  // haunted woods until the Plaguelands come. Quick, a snapping bite.
  plaguehound: { hp: 170, radius: 0.5, speed: 4.7, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.15, reach: 1.7, damage: 12, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  felhound: { hp: 210, radius: 0.6, speed: 4.4, windup: 0.75, active: 0.08, recover: 0.55, cooldown: 1.25, reach: 1.75, damage: 14, arc: 1.5, poise: false, knockScale: 0.75, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  worg: { hp: 200, radius: 0.6, speed: 4.6, windup: 0.75, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.7, damage: 13, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // Worgen (scripts/blender/worgen.py, a new body on KayKit's Barbarian rig, both roles in one script): the haunted woods'
  // Nightbane pack, as Classic's Nightbane and Moonrage. The Ripper rakes with both claws from close in; the Nightcaller
  // keeps back and hurls bolts of shadow.
  worgen: { hp: 190, radius: 0.55, speed: 4.0, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.6, damage: 14, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  worgencaster: { hp: 140, radius: 0.55, speed: 3.4, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.0, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  // Banshees (scripts/blender/banshee.py, KayKit's Rogue with her legs set aside: she floats on her gown): the haunted
  // woods' Mournveil, as Classic's wailing banshees: one form (Steve, 2026-12-15), in the light style, sweeping in to rake
  // with both claws.
  // Crypt Fiend (scripts/blender/cryptfiend.py, a new body on Quaternius's spider rig): the Scourge's crypt fiends
  // (nerubians raised) of the Plaguelands, Stratholme, Razorfen Downs and Naxxramas, parked in the haunted woods until the
  // Plaguelands zone ships. Big and slow to turn: a gaunt torso on six legs, the arms lunging down with their talons.
  cryptfiend: { hp: 300, radius: 0.65, speed: 3.6, windup: 0.95, active: 0.1, recover: 0.65, cooldown: 1.45, reach: 1.8, damage: 18, arc: 1.6, poise: true, knockScale: 0.4, spawn: 0.6, hurt: 0.3, clipAttack: 'Cryptfiend_Attack', clipFrom: 0.05, clipImpact: 0.62, clipTo: 0.95 },
  // Stoneskin Gargoyle (scripts/blender/gargoyle.py, a smooth new body on KayKit's Barbarian rig, bat's wings on new bones):
  // the Scourge's gargoyles of the Plaguelands, Stratholme and Naxxramas, parked in the haunted woods until the Plaguelands
  // zone ships. Stone-skinned and tough for their size, quick on the ground, raking with both claws.
  gargoyle: { hp: 210, radius: 0.55, speed: 4.0, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.35, reach: 1.7, damage: 14, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  banshee: { hp: 150, radius: 0.5, speed: 4.2, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.5, damage: 13, arc: 1.4, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  // The Rogue Voidwalker (scripts/blender/voidwalker.py, a body of shadow grown on KayKit's Barbarian's rig, hunched, the
  // legs gone into a tail of smoke, bronze bracers on the forearms): Classic's voidwalker, the demon the satyrs' hellcallers
  // call up beside them. Slow and hard to shift: it soaks blows and clubs down with both fists.
  voidwalker: { hp: 260, radius: 0.6, speed: 3.0, windup: 1.05, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 1.9, damage: 13, arc: 1.6, poise: true, knockScale: 0.35, spawn: 0.6, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  // The Highborne Apparition (scripts/blender/apparition.py, on KayKit's hooded Rogue's rig drawn out tall, the body a tail of
  // mist, grown as one smooth body of light): Moonwood's haunting Highborne, as Classic's hooded apparitions of Dire Maul
  // and Darkshore. It drifts in and rakes with both long talons.
  apparition: { hp: 150, radius: 0.5, speed: 4.0, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.6, damage: 13, arc: 1.4, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  // Tigers (scripts/blender/bigcat.py, a new cat body on Quaternius's wolf rig, shared with the panthers): the jungle's
  // Stranglethorn Tiger, as Classic Stranglethorn's. Lean and quick, in pairs: a pouncing bite and rake. Hitting it interrupts it.
  // Hippogryphs (scripts/blender/hippogryph.py, a body of their own on the dragon kit's winged-quadruped rig): Moonwood's
  // Frayfeather Hippogryph, as Classic Ashenvale's, Feralas's and Azshara's: a raptor's front on a stag's hindquarters, in
  // flocks of two and three. Big and strong: a stabbing peck of the hooked beak. Hitting it interrupts it.
  hippogryph: { hp: 230, radius: 0.85, speed: 4.4, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 2.1, damage: 15, arc: 1.6, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Harvest golems (scripts/blender/harvestgolem.py, a new scarecrow-dressed iron body on the Barbarian's rig): the wild
  // plains' rogue farm machines, as Classic Westfall's. Slow and heavy, a wide two-claw slash. The Scarewatch is the bigger, tougher one.
  harvestgolem: { hp: 220, radius: 0.7, speed: 2.6, windup: 0.95, active: 0.08, recover: 0.7, cooldown: 1.7, reach: 1.9, damage: 15, arc: 2.0, poise: false, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.9 },
  harvestwatcher: { hp: 320, radius: 0.8, speed: 2.5, windup: 1.05, active: 0.08, recover: 0.75, cooldown: 1.9, reach: 2.1, damage: 20, arc: 2.0, poise: true, knockScale: 0.35, spawn: 0.6, hurt: 0.28, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.9 },
  // Lions (the shared big cat, scripts/blender/bigcat.py; the mane by scripts/blender/lion.py): the wild plains' Sunhide
  // prides, as Classic's Barrens and Mulgore lions: the maned Savannah Patriarch, heavier, and the lean Savannah Huntress, quicker;
  // both a pouncing bite.
  lion: { hp: 210, radius: 0.5, speed: 4.6, windup: 0.8, active: 0.08, recover: 0.55, cooldown: 1.25, reach: 1.5, damage: 14, arc: 1.5, poise: false, knockScale: 0.75, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  lioness: { hp: 160, radius: 0.45, speed: 5.0, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.15, reach: 1.45, damage: 11, arc: 1.5, poise: false, knockScale: 0.85, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The Snickerfang Hyena (scripts/blender/hyena.py, on the wolf's rig as the big cats): the wild plains' pack hunters, as
  // Classic's Barrens and Thousand Needles hyenas: lanky, quick and weak alone, in packs of three to five; a snapping bite.
  hyena: { hp: 130, radius: 0.45, speed: 5.2, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 1.05, reach: 1.45, damage: 9, arc: 1.5, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.38, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  tiger: { hp: 190, radius: 0.6, speed: 4.8, windup: 0.75, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.8, damage: 13, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  frostsaber: { hp: 190, radius: 0.6, speed: 4.8, windup: 0.75, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.8, damage: 13, arc: 1.5, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The jungle's gorillas (2026-12-15, Steve: WoW-style gorillas; Classic Stranglethorn's Ashenvale gorillas, Feralas's
  // Groddoc apes and Un'Goro's): scripts/blender/gorilla.py on KayKit's Barbarian rig. The Mistvale Gorilla throws big
  // punches; the Elder Mistvale Gorilla, an elder, brings both fists down in a slow, crushing smash and finishes it.
  gorilla: { hp: 240, radius: 0.5, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.6, damage: 15, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.35, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.2 },
  silverback: { hp: 400, radius: 0.6, speed: 2.8, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 1.8, damage: 24, arc: 1.5, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.12, clipImpact: 0.56, clipTo: 0.85 },
  // Gryphons (scripts/blender/gryphon.py, a rig and body of its own: no pack has a winged quadruped): the wild plains'
  // Razorbeak Gryphon, in the highlands as the Hinterlands' Razorbeaks. It rears up, wings high, and lunges with beak
  // and talons. Big and strong; can't be interrupted.
  gryphon: { hp: 280, radius: 0.75, speed: 4.4, windup: 0.95, active: 0.1, recover: 0.65, cooldown: 1.45, reach: 2.0, damage: 17, arc: 1.6, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: 'Strike', clipFrom: 0.0, clipImpact: 0.55, clipTo: 1.0 },
  bear: { hp: 260, radius: 0.7, speed: 4.2, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.8, damage: 16, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // The plagued beasts (the grizzly's and the boar's builds in a sickly atlas: plaguekit.py), parked in the haunted woods until
  // the Plaguelands come: the Diseased Grizzly, as the Plaguelands' Diseased Grizzlies and Felwood's Angerclaws, a
  // little tougher than the snowfields' bears; the Plagued Swine, as the Plagued Swine, in the boars' sounders.

  plaguebear: { hp: 280, radius: 0.7, speed: 4.2, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.8, damage: 16, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // Panthers (the big-cat body of scripts/blender/bigcat.py, its panther atlas): the jungle's Panther, as
  // Stranglethorn's black panthers. Quick prowlers in pairs and threes: a pouncing bite and swipe.
  panther: { hp: 150, radius: 0.55, speed: 5.0, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.6, damage: 10, arc: 1.4, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // Snapjaws (scripts/blender/turtle.py, a new body and a spiked shell on Quaternius's wolf rig): the pirate cove's
  // Snapjaw, as the snapjaws of Classic's coasts and oases. Slow, very tough, the shell shrugs off knockback;
  // a lunging snap of the jaws.
  // Makrura (scripts/blender/makrura.py, a new smooth creature on KayKit's Barbarian rig, both roles in one script): the
  // pirate cove's Reefclaw lobster-men, as the makrura of Classic's Durotar coast, Desolace and Azshara. Squat and
  // armoured, they close in sideways on four legs and crush with both claws at once; the Shellback is slower and tougher.
  makrura: { hp: 200, radius: 0.55, speed: 3.3, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.7, damage: 13, arc: 1.5, poise: false, knockScale: 0.6, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  makrurabrute: { hp: 290, radius: 0.8, speed: 2.9, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 1.9, damage: 17, arc: 1.5, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  turtle: { hp: 300, radius: 0.85, speed: 2.6, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 1.9, damage: 16, arc: 1.4, poise: true, knockScale: 0.35, spawn: 0.6, hurt: 0.25, clipAttack: 'Attack', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.95 },
  // Furbolgs (scripts/blender/furbolg.py, on KayKit's Barbarian, both roles in one script): Moonwood's bear-folk, as the
  // Timbermaw, Foulweald and Thistlefur of Classic Ashenvale. The Ravager clubs from close in, slow and heavy; the
  // Totemcaller keeps back and hurls lightning from a totem staff.
  // Satyrs (scripts/blender/satyr.py, on KayKit's Barbarian, every role in one script): Moonwood's Bleakheart satyrs,
  // as the Classic satyrs of Ashenvale and Felwood: goat-legged, horned, clawed. The Ravager rakes with both claws,
  // quick and light; the Hellcaller keeps back and hurls fire; the Nightstalker darts in and stabs with two daggers.
  satyr: { hp: 150, radius: 0.45, speed: 3.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.4, damage: 12, arc: 1.5, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  // Moonkin (scripts/blender/moonkin.py, a smooth new body on KayKit's Barbarian rig): Moonwood's owlbeasts, as the
  // moonkin of Classic Darkshore and the owlbeasts of Winterspring. Big and lumbering, raking with both talons; their
  // oracles keep off and call down moonfire. Hitting them interrupts them.
  moonkin: { hp: 240, radius: 0.6, speed: 3.1, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.45, reach: 1.9, damage: 15, arc: 1.6, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  // The Primitive Owlbeast (2026-12-15): the moonkin's body in the Hinterlands' red and black (Classic's Primitive and
  // Vicious Owlbeasts), drawn bigger: a heavier, slower rake that a hit doesn't knock about, in the wild plains' highlands.
  owlbeast: { hp: 360, radius: 0.7, speed: 3.0, windup: 1.05, active: 0.08, recover: 0.65, cooldown: 1.6, reach: 2.2, damage: 20, arc: 1.7, poise: false, knockScale: 0.4, spawn: 0.6, hurt: 0.3, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  moonkincaster: { hp: 150, radius: 0.6, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 0.7, spawn: 0.6, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'moonfire', speed: 9, range: 9 } },
  satyrcaster: { hp: 115, radius: 0.45, speed: 3.3, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 11, range: 9 } },
  // The succubus (scripts/blender/succubus.py, KayKit's Rogue with bat wings, horns, hooves, a tail and a whip): the
  // Succubus, the Burning Legion's first demon in the game (Felwood's to come; for now by Moonwood's fel
  // circle, beside the satyrs who serve the Legion). A long lash cracked down across from her shoulder: long reach, narrow.
  // The felguard (scripts/blender/felguard.py, KayKit's Barbarian made a horned blue demon in the Legion's red plate):
  // the Felguard, the Burning Legion's foot soldier (Felwood's to come; for now by Moonwood's fel circle).
  // A great glaive brought down two-handed: slow, heavy, wide, and he shrugs off knockback.
  felguard: { hp: 420, radius: 0.6, speed: 3.0, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.4, damage: 24, arc: 1.9, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The dreadlord (scripts/blender/dreadlord.py, KayKit's Barbarian as a tall nathrezim: bat wings on new bones, swept
  // horns, dark teal plate, goat legs): an elite that rakes with long claws, both hands, slow and heavy.
  dreadlord: { hp: 640, radius: 0.6, speed: 3.2, windup: 1.0, active: 0.1, recover: 0.7, cooldown: 1.6, reach: 2.3, damage: 26, arc: 1.8, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  succubus: { hp: 130, radius: 0.42, speed: 3.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 2.6, damage: 12, arc: 0.9, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipFrom: 0.1, clipImpact: 0.45, clipTo: 1.0 },
  duskzealot: { hp: 160, radius: 0.44, speed: 3.4, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.2, reach: 1.45, damage: 13, arc: 1.6, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  duskdoomsayer: { hp: 110, radius: 0.42, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1.05, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  pactwarlock: { hp: 115, radius: 0.42, speed: 3.1, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1.05, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'shadow', speed: 9, range: 9 } },
  pactenforcer: { hp: 150, radius: 0.44, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.1, reach: 1.4, damage: 12, arc: 1.6, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  satyrrogue: { hp: 125, radius: 0.42, speed: 3.9, windup: 0.75, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.3, damage: 11, arc: 1.4, poise: false, knockScale: 1.05, spawn: 0.5, hurt: 0.35, clipAttack: 'Dualwield_Melee_Attack_Stab', clipFrom: 0.15, clipImpact: 0.38, clipTo: 0.8 },
  // Dryads (scripts/blender/dryad.py: KayKit's Rogue from the waist up on a fawn's body of its own): Moonwood's
  // Grovewild dryads, as Classic Ashenvale's and Maraudon's. The Spearmaiden keeps back and throws spears (as the
  // Warcraft III dryads); the Thornguard, green as Maraudon's Celebrian dryads, closes in and stabs with hers.
  dryad: { hp: 120, radius: 0.5, speed: 3.9, windup: 0.9, active: 0.05, recover: 0.6, cooldown: 1.9, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: 'Throw', clipFrom: 0.1, clipImpact: 0.55, clipTo: 0.95, ranged: { shot: 'spear', speed: 12, range: 9 } },
  dryadthorn: { hp: 150, radius: 0.5, speed: 4.0, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.9, damage: 13, arc: 1.1, poise: false, knockScale: 0.9, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Stab', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  furbolg: { hp: 230, radius: 0.55, speed: 3.3, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 1.9, damage: 15, arc: 1.6, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  deadfurbolg: { hp: 230, radius: 0.55, speed: 3.3, windup: 1.0, active: 0.08, recover: 0.6, cooldown: 1.5, reach: 1.9, damage: 15, arc: 1.6, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  furbolgshaman: { hp: 140, radius: 0.55, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 0.7, spawn: 0.6, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  nightelfdruid: { hp: 110, radius: 0.45, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // Their shamans (scripts/blender/gnoll_mystic.py, on the gnoll): Spirithowlers, hooded and feathered, keeping about
  // 9 m back among the pack and calling down bolts of lightning from a storm orb on a staff.
  gnollmystic: { hp: 95, radius: 0.45, speed: 3.1, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // The snowfields' leper gnomes (built in Blender on KayKit's Barbarian, scripts/blender/oldkin.py): small, sickly,
  // goggled gnomes driven mad by the fallout, in gangs out of their ruined workshops. Scrappers: quick and frail, an
  // oversized spanner swung overhead (the one-handed chop).
  gnome: { hp: 80, radius: 0.36, speed: 3.9, windup: 0.75, active: 0.08, recover: 0.45, cooldown: 1.15, reach: 1.3, damage: 8, arc: 1.2, poise: false, knockScale: 1.3, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // Their engineers (scripts/blender/oldkin.py): Sparkwrights, one great lens, in braces,
  // keeping about 9 m back and throwing crackling sparks from a coil-wound rod.
  sparkwright: { hp: 85, radius: 0.36, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 12, arc: 1, poise: false, knockScale: 1.25, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // Their armoured ones (scripts/blender/gnome_defender.py, on the scrapper): Radguards, sealed in padded red rad suits
  // under a round diving-bell helmet with a glowing green window; tougher and slower, a short sword's diagonal slash.
  radguard: { hp: 170, radius: 0.42, speed: 3.3, windup: 0.95, active: 0.08, recover: 0.5, cooldown: 1.35, reach: 1.4, damage: 11, arc: 1.2, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.4, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipFrom: 0.1, clipImpact: 0.45, clipTo: 1.0 },
  // Their brutes (scripts/blender/gnoll_brute.py, on the gnoll): Maulers in spiked iron, bigger, leading the later packs;
  // a two-handed maul brought down hard (the two-handed chop) that can't be stopped.
  gnollbrute: { hp: 280, radius: 0.55, speed: 3.0, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.0, damage: 19, arc: 1.8, poise: true, knockScale: 0.5, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  drakonid: { hp: 300, radius: 0.6, speed: 2.9, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.2, damage: 19, arc: 2.0, poise: true, knockScale: 0.4, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The dragonspawn (scripts/blender/dragonspawn.py: three forms on one four-legged body, in their flight's colours by zone,
  // FLIGHTS): the scimitar-armed warrior, the hooded caster, who keeps back and throws his flight's bolts, and the plated
  // scalebane, slow and heavy.
  dragonspawn: { hp: 240, radius: 0.85, speed: 3.4, windup: 0.95, active: 0.1, recover: 0.7, cooldown: 1.5, reach: 2.4, damage: 17, arc: 1.7, poise: true, knockScale: 0.45, spawn: 0.6, hurt: 0.3, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.15, clipImpact: 0.5, clipTo: 1.0 },
  wyrmkin: { hp: 160, radius: 0.8, speed: 3.2, windup: 1.1, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 17, arc: 1, poise: false, knockScale: 0.6, spawn: 0.6, hurt: 0.35, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  scalebane: { hp: 320, radius: 0.95, speed: 2.9, windup: 1.2, active: 0.1, recover: 0.7, cooldown: 1.8, reach: 2.4, damage: 20, arc: 2.0, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  blackdrakonid: { hp: 300, radius: 0.6, speed: 2.9, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.2, damage: 19, arc: 2.0, poise: true, knockScale: 0.4, spawn: 0.6, hurt: 0.3, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  harpy: { hp: 120, radius: 0.45, speed: 3.9, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.2, reach: 1.5, damage: 10, arc: 1.8, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The jungle's dinosaurs (Quaternius's animated dinosaurs). Hunters, that come for you: velociraptors (quick, in
  // packs, a snapping lunge) and the devilsaur (the heavy: a slow, huge bite that can't be stopped). Plant-eaters,
  // that leave you be until one of their herd is attacked: parasaurolophus (light, quick), triceratops (a hard horn
  // butt), stegosaurus (a wide sweep of the spiked tail) and apatosaurus (enormous and slow, a crushing stamp).
  velociraptor: { hp: 95, radius: 0.45, speed: 4.8, windup: 0.65, active: 0.08, recover: 0.45, cooldown: 1.0, reach: 1.4, damage: 7, arc: 1.4, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.83 },
  trex: { hp: 540, radius: 1.15, speed: 3.3, windup: 1.3, active: 0.12, recover: 0.85, cooldown: 2.0, reach: 3.0, damage: 28, arc: 1.4, poise: true, knockScale: 0.2, spawn: 0.6, hurt: 0.2, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.6, clipTo: 1.17 },
  parasaurolophus: { hp: 110, radius: 0.55, speed: 4.2, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.5, damage: 8, arc: 1.4, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.3, clipAttack: 'Parasaurolophus_Attack', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.83 },
  triceratops: { hp: 340, radius: 0.8, speed: 3.7, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.2, damage: 20, arc: 1.2, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.25, clipAttack: 'Triceratops_Attack', clipFrom: 0, clipImpact: 0.4, clipTo: 0.75 },
  stegosaurus: { hp: 330, radius: 0.85, speed: 2.7, windup: 1.2, active: 0.12, recover: 0.8, cooldown: 1.9, reach: 2.4, damage: 18, arc: 2.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.25, clipAttack: 'Stegosaurus_Attack', clipFrom: 0.2, clipImpact: 0.9, clipTo: 1.6 },
  apatosaurus: { hp: 680, radius: 1.15, speed: 2.3, windup: 1.5, active: 0.12, recover: 0.9, cooldown: 2.2, reach: 2.9, damage: 30, arc: 1.6, poise: true, knockScale: 0.1, spawn: 0.6, hurt: 0.2, clipAttack: 'Apatosaurus_Attack', clipFrom: 0.2, clipImpact: 1.0, clipTo: 1.7 },
  // The pirate cove's (Quaternius's Pirate Kit): corsairs (axe-women, in crews), finbacks (shark-folk deckhands, quick,
  // in gangs), reef brutes (the heavy: hulking shark-men, a cleaver that can't be stopped), drowned sailors (skeletons
  // with daggers), headless gunners (skeletons without heads, keeping back and lobbing lit bombs) and sea tentacles
  // (rooted in the shallows, a long, sweeping slap: you go to them).
  corsair: { hp: 115, radius: 0.42, speed: 3.5, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.5, damage: 9, arc: 1.6, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'Sword', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.85 },
  finback: { hp: 90, radius: 0.42, speed: 4.0, windup: 0.75, active: 0.08, recover: 0.45, cooldown: 1.0, reach: 1.4, damage: 7, arc: 1.6, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.3, clipAttack: 'Sword', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.85 },
  jawbrute: { hp: 390, radius: 0.65, speed: 2.4, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.0, damage: 22, arc: 1.6, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Sword', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.85 },
  drowned: { hp: 120, radius: 0.42, speed: 3.0, windup: 0.9, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.35, damage: 9, arc: 1.4, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'Sword', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.85 },
  gunner: { hp: 110, radius: 0.42, speed: 2.8, windup: 1.0, active: 0.05, recover: 0.6, cooldown: 2.1, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Punch', clipFrom: 0.05, clipImpact: 0.4, clipTo: 0.77, ranged: { shot: 'fireball', speed: 8, range: 9 } },
  tentacle: { hp: 300, radius: 0.6, speed: 0, windup: 1.15, active: 0.1, recover: 0.8, cooldown: 1.6, reach: 3.4, damage: 18, arc: 1.4, poise: true, knockScale: 0, spawn: 0.6, hurt: 0.25, clipAttack: 'Tentacle_Attack', clipFrom: 0, clipImpact: 0.5, clipTo: 0.9, rooted: true },
  drake: { hp: 400, radius: 1.0, speed: 2.8, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.6, damage: 23, arc: 1.8, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  blackdrake: { hp: 400, radius: 1.0, speed: 2.8, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.6, damage: 23, arc: 1.8, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  golemling: { hp: 190, radius: 0.6, speed: 2.8, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.6, damage: 12, arc: 1.4, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.35, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.2 },
  // The cave's Rock Elemental (elemental.py earth): floating slabs of sandstone, a little head crowned with a flame,
  // great stone forearms in bands of glowing runes; in pairs, a slow overhead slam.
  // Tar beasts (scripts/blender/tarbeast.py, a smooth hunched body on KayKit's Barbarian rig): the jungle's Blackpitch
  // Lurker, as Un'Goro's tar beasts of the Lakkari Tar Pits (Classic's bog beast in tar). A normal mob, not an elite (Steve),
  // in ones and twos: slow, a two-armed clawing slam; hitting it interrupts it.
  // The moss flayer (Steve, 2026-12-16: "the Warpwood moss flayers... a large elemental"; Classic's bog beasts, as Dire
  // Maul's Warpwood Moss Flayers): the tar beast's body plated in crimson bark (tarbeast.py, FORM=flayer), drawn bigger;
  // in Feralas' treant groves. A slow, heavy two-handed slam, staggers only when it means to.
  bogbeast: { hp: 520, radius: 0.65, speed: 2.4, windup: 1.3, active: 0.1, recover: 0.85, cooldown: 1.9, reach: 1.8, damage: 25, arc: 1.7, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  tarbeast: { hp: 260, radius: 0.8, speed: 2.4, windup: 1.1, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.0, damage: 16, arc: 1.6, poise: false, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  fencreeper: { hp: 260, radius: 0.8, speed: 2.4, windup: 1.1, active: 0.1, recover: 0.75, cooldown: 1.7, reach: 2.0, damage: 16, arc: 1.6, poise: false, knockScale: 0.5, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // Mountain giants (scripts/blender/giant.py, a smooth stone body on KayKit's Barbarian rig): the red canyons' Rimrock
  // Giant, as Classic's sandstone giants of Desolace and the Badlands. An elite, not a boss: always alone and passive (Steve), very slow, a
  // huge overhead two-fisted slam with a long reach; barely moved by knockback. Can't be interrupted.
  giant: { hp: 760, radius: 1.05, speed: 2.1, windup: 1.45, active: 0.12, recover: 0.95, cooldown: 2.1, reach: 2.7, damage: 32, arc: 1.9, poise: true, knockScale: 0.1, spawn: 0.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  rockelemental: { hp: 330, radius: 0.75, speed: 2.4, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.1, damage: 20, arc: 1.7, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The pirate cove's Water Elemental (elemental.py water): a heavy-shouldered body of sea water on a spout, crests
  // breaking off its shoulders and head, clawed hands, gold bracers; in the shallows in twos and threes, a hard punch.
  waterelemental: { hp: 240, radius: 0.65, speed: 3.0, windup: 0.95, active: 0.08, recover: 0.6, cooldown: 1.4, reach: 1.7, damage: 15, arc: 1.5, poise: true, knockScale: 0.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.2 },
  // The desert's Dust Devil (elemental.py air): a hooded body of dust-laden wind on a vortex, streaks of wind
  // wound round it, clawed fists in iron bracers; quick, in twos and threes, a hard punch.
  airelemental: { hp: 200, radius: 0.6, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.7, damage: 13, arc: 1.5, poise: false, knockScale: 0.7, spawn: 0.5, hurt: 0.35, clipAttack: 'Unarmed_Melee_Attack_Punch_A', clipFrom: 0.1, clipImpact: 0.5, clipTo: 1.2 },
  golem: { hp: 460, radius: 0.85, speed: 2.0, windup: 1.4, active: 0.12, recover: 0.9, cooldown: 2.0, reach: 2.3, damage: 26, arc: 1.8, poise: true, knockScale: 0.2, spawn: 0.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  // The Infernal (scripts/blender/infernal.py: separate boulders on KayKit's Barbarian rig, held together by fel
  // fire): Classic's infernal, the demon of stone that falls from the sky, parked by Moonwood's Fel Circle (the satyrs
  // call them down) until Felwood is built. One at a time; a slow two-fisted smash, can't be interrupted.
  infernal: { hp: 420, radius: 1.1, speed: 2.3, windup: 1.3, active: 0.12, recover: 0.85, cooldown: 1.9, reach: 2.9, damage: 24, arc: 1.8, poise: true, knockScale: 0.25, spawn: 0.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 },
  witch: { hp: 115, radius: 0.42, speed: 2.8, windup: 1.0, active: 0.05, recover: 0.6, cooldown: 2.0, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Shoot_OneHanded', clipFrom: 0, clipImpact: 0.3, clipTo: 0.54, ranged: { shot: 'fireball', speed: 8.5, range: 9 } },
  bull: { hp: 380, radius: 0.7, speed: 3.8, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.2, damage: 22, arc: 1.2, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.25, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  // The wild plains' boars (scripts/blender/boar.py, on the pack's bull): low, heavy-fronted, a tall black crest; in
  // sounders of three to five. A short dip of the head, then a hooking toss of the tusks.
  boar: { hp: 125, radius: 0.55, speed: 4.2, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.6, damage: 10, arc: 1.2, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  plagueboar: { hp: 140, radius: 0.55, speed: 4.2, windup: 0.85, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 1.6, damage: 10, arc: 1.2, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.3, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  strider: { hp: 115, radius: 0.55, speed: 3.8, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.2, reach: 1.6, damage: 9, arc: 1.2, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.3, clipAttack: 'Peck', clipFrom: 0, clipImpact: 0.58, clipTo: 1.0 }, // (the neck rears back, then the beak stabs down: frame 14 of 24)
  armabee: { hp: 90, radius: 0.45, speed: 4.2, windup: 0.7, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.3, damage: 7, arc: 1.4, poise: false, knockScale: 1.2, spawn: 0.5, hurt: 0.3, clipAttack: 'Headbutt', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The trolls (scripts/blender/oldtrolls.py): lanky and hunched, tusked, crested; three tribes (the jungle's Bloodscalp,
  // sky-blue; the forest's Vilebranch, green; the desert's Sandfury, sand-pale) and three roles. Headhunters jab with a
  // long spear from further off than most (2.2 m), axe throwers keep about 8 m back and hurl spinning axes, witch
  // doctors keep back and cast bolts of green hex. The tribes are the same troll in other colours, the forest's and the
  // desert's a little tougher (they're met further from the flight point).
  troll: { hp: 140, radius: 0.48, speed: 3.6, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 2.2, damage: 12, arc: 0.9, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  trollaxe: { hp: 110, radius: 0.48, speed: 3.4, windup: 0.9, active: 0.05, recover: 0.6, cooldown: 1.9, reach: 1.2, damage: 12, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'Throw', clipFrom: 0.1, clipImpact: 0.55, clipTo: 0.95, ranged: { shot: 'axe', speed: 11, range: 8 } },
  trollhexer: { hp: 110, radius: 0.48, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'hex', speed: 9, range: 9 } },
  foresttroll: { hp: 150, radius: 0.48, speed: 3.6, windup: 0.9, active: 0.08, recover: 0.6, cooldown: 1.3, reach: 2.2, damage: 13, arc: 0.9, poise: false, knockScale: 0.95, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  foresttrollaxe: { hp: 120, radius: 0.48, speed: 3.4, windup: 0.9, active: 0.05, recover: 0.6, cooldown: 1.9, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 0.95, spawn: 0.5, hurt: 0.35, clipAttack: 'Throw', clipFrom: 0.1, clipImpact: 0.55, clipTo: 0.95, ranged: { shot: 'axe', speed: 11, range: 8 } },
  sandtroll: { hp: 150, radius: 0.48, speed: 3.8, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.2, damage: 13, arc: 0.9, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  foresttrollhexer: { hp: 120, radius: 0.48, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'hex', speed: 9, range: 9 } },
  sandtrollhexer: { hp: 120, radius: 0.48, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 16, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'hex', speed: 9, range: 9 } },
  // The Frostmane, Winterspring's ice trolls (Frostmane): headhunters with spears, seers throwing bolts of frost.
  icetroll: { hp: 150, radius: 0.48, speed: 3.7, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 2.2, damage: 13, arc: 0.9, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  icetrollhexer: { hp: 120, radius: 0.48, speed: 3.0, windup: 1.05, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 15, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'waterbolt', speed: 9, range: 9 } },
  // The Scarlet Crusade, the Western Plaguelands' zealot crusaders (the Scarlet Crusade): crusaders with longswords,
  // inquisitors throwing holy fire.
  crusader: { hp: 130, radius: 0.42, speed: 3.6, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.1, reach: 1.4, damage: 11, arc: 1.6, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  inquisitor: { hp: 100, radius: 0.42, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 14, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 10, range: 9 } },
  // The Scarlet Enclave's: the fleet's guards and quick infantry behind their shields, marksmen with rifles, medics throwing
  // holy light, miners and peasants with their tools, captains on horseback, and Havenshire's horses, which leave you be.
  fleetdefender: { hp: 135, radius: 0.42, speed: 3.5, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.1, reach: 1.45, damage: 12, arc: 1.6, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  scarletinfantry: { hp: 140, radius: 0.42, speed: 3.7, windup: 0.85, active: 0.08, recover: 0.55, cooldown: 1.1, reach: 1.4, damage: 11, arc: 1.6, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  scarletminer: { hp: 115, radius: 0.42, speed: 3.3, windup: 0.95, active: 0.08, recover: 0.55, cooldown: 1.1, reach: 1.5, damage: 11, arc: 1.4, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  scarletpeasant: { hp: 95, radius: 0.42, speed: 3.4, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.1, reach: 1.4, damage: 9, arc: 1.4, poise: false, knockScale: 1.0, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  scarletmarksman: { hp: 100, radius: 0.42, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: '2H_Ranged_Shoot', clipFrom: 0.1, clipImpact: 0.4, clipTo: 1.0, ranged: { shot: 'bolt', speed: 13, range: 9 } },
  scarletmedic: { hp: 95, radius: 0.42, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 8 } },
  scarletcaptain: { hp: 340, radius: 1.1, speed: 4.3, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.5, reach: 2.9, damage: 21, arc: 1.4, poise: true, knockScale: 0.3, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  havenhorse: { hp: 210, radius: 0.95, speed: 4.4, windup: 0.95, active: 0.08, recover: 0.65, cooldown: 1.6, reach: 2.2, damage: 15, arc: 1.2, poise: true, knockScale: 0.4, spawn: 0.5, hurt: 0.3, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The Bloodsail, Azshara's pirates (the Bloodsail Buccaneers): buccaneers with cutlasses, magi throwing
  // bolts of brine.
  buccaneer: { hp: 110, radius: 0.42, speed: 3.8, windup: 0.8, active: 0.08, recover: 0.5, cooldown: 1.0, reach: 1.4, damage: 10, arc: 1.6, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  magus: { hp: 95, radius: 0.42, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1.1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'waterbolt', speed: 10, range: 9 } },
  tribal: { hp: 130, radius: 0.45, speed: 3.4, windup: 0.85, active: 0.08, recover: 0.5, cooldown: 1.1, reach: 1.6, damage: 10, arc: 1.4, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.35, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  monkroose: { hp: 370, radius: 0.65, speed: 2.6, windup: 1.25, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.0, damage: 22, arc: 1.8, poise: true, knockScale: 0.3, spawn: 0.6, hurt: 0.25, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  birb: { hp: 60, radius: 0.4, speed: 4.6, windup: 0.6, active: 0.08, recover: 0.45, cooldown: 0.9, reach: 1.2, damage: 5, arc: 1.4, poise: false, knockScale: 1.5, spawn: 0.5, hurt: 0.3, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  // The newer areas' bosses: the Wyrm (the dragon peaks) the hardest-hitting, a huge, wide bite; the Hag (the haunted
  // woods) keeps her distance and throws fire quickly; Old Thunderhoof (the wild plains) charges in from far off, often;
  // the Witch Doctor (the jungle) quick for his size, a wide sweep.
  // Captain Redbrine (the pirate cove's boss): quick on his feet, a wide cutlass sweep.
  redgale: { hp: 1300, radius: 0.9, speed: 3.1, windup: 1.1, active: 0.12, recover: 0.7, cooldown: 1.3, reach: 2.7, damage: 27, arc: 2.2, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Sword', clipFrom: 0.05, clipImpact: 0.42, clipTo: 0.85 },
  wyrm: { hp: 1550, radius: 1.5, speed: 2.4, windup: 1.6, active: 0.12, recover: 1.1, cooldown: 1.8, reach: 4.2, damage: 36, arc: 2.4, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 },
  // The Storm Matriarch (the red canyons' boss): the harpies' queen, the stormcaller grown huge; she keeps her distance
  // and hurls lightning, two harpy raiders rising with her.
  matriarch: { hp: 1150, radius: 0.85, speed: 3.2, windup: 1.0, active: 0.05, recover: 0.6, cooldown: 1.3, reach: 1.6, damage: 24, arc: 1, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'lightning', speed: 11, range: 9 } },
  // The Tyrant King (the crater's boss, Steve 2026-12-15): the oldest devilsaur in the crater, a Tyrant Devilsaur grown
  // huge; a slow, sweeping bite that hits like a falling tree, two velociraptors rising with him.
  tyrantking: { hp: 1450, radius: 1.6, speed: 3.1, windup: 1.45, active: 0.12, recover: 0.95, cooldown: 1.9, reach: 4.0, damage: 34, arc: 1.6, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Bite', clipFrom: 0.1, clipImpact: 0.6, clipTo: 1.17 },
  // The Night Warden (Moonwood's boss): the sentinels' captain, a sentinel grown huge with a great crescent glaive;
  // a long, sweeping slash, two sentinels rising with her.
  // The Hinterlands' boss: the forest trolls' warlord, a Vilebranch headhunter grown huge: a long, heavy spear thrust (3.4 m) that
  // hits hard but turns slowly.
  warlord: { hp: 1300, radius: 0.85, speed: 3.4, windup: 1.15, active: 0.1, recover: 0.75, cooldown: 1.4, reach: 3.4, damage: 30, arc: 0.7, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: '2H_Melee_Attack_Stab', clipFrom: 0.15, clipImpact: 0.45, clipTo: 0.95 },
  nightwarden: { hp: 1250, radius: 0.85, speed: 3.6, windup: 1.05, active: 0.1, recover: 0.7, cooldown: 1.3, reach: 3.2, damage: 27, arc: 1.8, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipFrom: 0.1, clipImpact: 0.45, clipTo: 1.0 },
  // Felwood's boss (2026-12-16): the Jadefire Lord, the satyrs' lord, a Bleakheart Satyr drawn 3.8 m tall:
  // both claws raked through a wide arc, slow to wind up and hard to stop.
  jadelord: { hp: 1300, radius: 0.85, speed: 3.7, windup: 1.0, active: 0.1, recover: 0.65, cooldown: 1.25, reach: 3.0, damage: 28, arc: 2.0, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Dualwield_Melee_Attack_Slice', clipFrom: 0.1, clipImpact: 0.45, clipTo: 0.85 },
  hag: { hp: 1050, radius: 0.8, speed: 2.4, windup: 0.9, active: 0.05, recover: 0.5, cooldown: 1.2, reach: 1.6, damage: 20, arc: 1, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Shoot_OneHanded', clipFrom: 0, clipImpact: 0.3, clipTo: 0.54, ranged: { shot: 'fireball', speed: 10, range: 8 } },
  thunderhoof: { hp: 1350, radius: 1.0, speed: 3.6, windup: 1.2, active: 0.12, recover: 0.8, cooldown: 1.4, reach: 3.8, damage: 30, arc: 1.2, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Attack_Headbutt', clipFrom: 0.05, clipImpact: 0.55, clipTo: 1.0 },
  witchdoctor: { hp: 1250, radius: 0.9, speed: 3.0, windup: 1.1, active: 0.12, recover: 0.7, cooldown: 1.3, reach: 2.8, damage: 26, arc: 2.2, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  // The bosses, one to each kind of ground (BOSSES): each fights its own way. The Chieftain (the forest) is the plain
  // heavy hitter; the Hollow King (the cave) slow, with a huge, wide slam; the Lich (the crypt) stands off and hurls
  // fireballs (parry them back); the Bog Tyrant (the swamp) lunges a long way, narrowly; the Sand Reaver (the desert) is
  // quick, with short wind-ups and lighter hits; the Rime Fiend (the snowfields) toughest of all, a wide, crushing blow.
  sporeking: { hp: 1400, radius: 0.9, speed: 2.0, windup: 1.6, active: 0.12, recover: 1.0, cooldown: 1.8, reach: 3.2, damage: 32, arc: 2.6, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  lich: { hp: 1000, radius: 0.8, speed: 2.2, windup: 1.2, active: 0.05, recover: 0.7, cooldown: 1.8, reach: 1.6, damage: 26, arc: 1, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9, ranged: { shot: 'fireball', speed: 9, range: 9 } },
  bogtyrant: { hp: 1300, radius: 0.9, speed: 2.8, windup: 1.3, active: 0.12, recover: 0.9, cooldown: 1.6, reach: 3.6, damage: 30, arc: 1.0, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Punch', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  sandreaver: { hp: 1150, radius: 0.85, speed: 3.4, windup: 0.95, active: 0.1, recover: 0.6, cooldown: 1.0, reach: 2.4, damage: 22, arc: 1.8, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  rimefiend: { hp: 1500, radius: 0.9, speed: 2.2, windup: 1.5, active: 0.12, recover: 1.1, cooldown: 1.7, reach: 2.9, damage: 34, arc: 2.0, poise: true, knockScale: 0.1, spawn: 1.6, hurt: 0.2, clipAttack: 'Weapon', clipFrom: 0.05, clipImpact: 0.45, clipTo: 0.86 },
  // The Chieftain's two bodyguards: tougher than any camp enemy, well short of the Chieftain.
  guard: { hp: 480, radius: 0.6, speed: 2.4, windup: 1.2, active: 0.1, recover: 0.8, cooldown: 1.7, reach: 2.0, damage: 18, arc: 1.4, poise: true, knockScale: 0.3, spawn: 1.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Jump_Chop', clipFrom: 0.15, clipImpact: 0.8, clipTo: 1.33 },
  brute: { hp: 390, radius: 0.6, speed: 2.1, windup: 1.3, active: 0.1, recover: 0.8, cooldown: 1.8, reach: 2.0, damage: 24, arc: 1.4, poise: true, knockScale: 0.3, spawn: 1.6, hurt: 0.25, clipAttack: '1H_Melee_Attack_Jump_Chop', clipFrom: 0.15, clipImpact: 0.8, clipTo: 1.33 },
};
/** Every enemy: the mobs and bosses above, and the guardians (guardians.ts), each his mob's body and blow with numbers of
 *  his own, as hard to stop as any boss. */
export const ENEMIES: Record<EnemyType, EnemyDef> = { ...MOBS, ...Object.fromEntries(RIVAL_TYPES.map(t => [t, RIVALS[t].def])) as Record<RivalType, EnemyDef>, ...Object.fromEntries(GARRISON_TYPES.map(t => [t, GARRISON[t].def])) as Record<GarrisonType, EnemyDef>, ...Object.fromEntries(GUARDIAN_IDS.map(g => {
  const { base, def } = GUARDIANS[g], { ranged: _shot, bolt: _bolt, ...mob } = MOBS[base];
  return [g, { ...mob, poise: true, knockScale: def.speed === 0 ? 0 : 0.1, spawn: 1.6, hurt: 0.2, recover: 0.8, cooldown: 1.4, ...(def.speed === 0 ? { rooted: true } : {}), ...def }]; // (one that can't walk is never knocked from its place: it couldn't walk back)
})) as Record<GuardianId, EnemyDef> };

/** Last Stand's action pace (Steve 2026-12-19: Diablo 3's loop, all about slaying): each camp's slot is a pack of
 *  `pack` ([from your level, how many]: they grow as you do, Steve 2026-12-23, "power you can see"; the heavies, who can't be
 *  interrupted, stay at the first; each of a bigger pack's blows (first ÷ its size) to the power `ease` as hard); mobs have `hp` of their health and deal `damage` of their damage, and each gives `xp` of its XP (there are
 *  `pack` times as many); swings come `swing` times as often
 *  and `reach` m further, on their one target (Steve 2026-12-27: "We need the aoe abilities to mean something"); each kill gives back `heal` of your health; `gcd` is the global cooldown; a body by you gives up what's in it `loot` s
 *  after it falls (no Loot button). */
export const ARPG = { pack: [[1, 3], [20, 4]] as [number, number][], out: 2, crowd: 3, ease: 0.5, hp: 0.45, damage: 0.55, xp: 4, kill: 11, boss: 2.5, swing: 0.6, reach: 0.6, heal: 0.08, loot: 0.5, lie: 2.3, // (lie: s from a green or better leaving a mob till it can be picked up: 1.25 in the air, the rest on the ground, its light seen (Steve 2026-12-20) and its name read)
  /** Moves for packs (Steve 2026-12-20, "do all, as long as classes stay balanced and consistent"). `area`: Rain of Fire and Holy Nova hit everything within this many m of the target, `areaTalent` m more a rank of
   *  their Improved talents (the other Multi-Shot twins: ABILITIES.multishot.targets). `control`: Frost Trap, Frost
   *  Nova, Psychic Scream, Howl of Terror and Earthbind Totem deal this many shots' damage to all they catch. */
  area: 5, areaTalent: 1, control: 0.5,
  /** Rain of Fire's fireballs (Steve 2026-12-23): the target's lands `first` s after the cast, each further enemy's `step` s
   *  after the last, none later than `last`. */
  rain: { first: 0.4, step: 0.06, last: 0.8 } };

/** Out in the zones (Steve 2026-12-27: "I never fear for my health ... I don't want a challenge but for it to feel a little more
 *  purposeful"; he chose 2.5 times and less back a kill): an ordinary mob's blows and shots land `blow` × as hard, [its level, times],
 *  straight between them (the starting zones ease in), a kind that hits harder than `like` less so, to the power `close` (a devilsaur's
 *  took a third of your health already in two), and a kill gives back `heal` of your health where a dungeon's gives ARPG.heal.
 *  A rare elite's or an outlaw's are as hard as the rest's, no harder; a boss and whoever fights beside him, and a mob's blows on your pet, are as they were.
 *  `bear`: a Druid in Bear Form, with no shield to block with, takes this share of it (WoW's thick hide): below 20 she fell five times as often as a Warrior. */
export const FIELD = { blow: [[1, 1.25], [10, 2.5]] as [number, number][], like: 16, close: 0.6, heal: 0.03, bear: 0.55 };

/** How tough an ordinary mob is beside its health above (Steve 2026-12-25, "WoW pace and WoW packs"): [level, times], straight
 *  between them, so one lasts about 6 s of your moves at every level (yours grow faster than its health does from 40 on).
 *  The kinds are drawn together about `like`, their health's distance from it to the power `close` (a wolf had a tenth of an
 *  ogre's: about 4 s to his 11). Each of a camp's two or three has `pair` or `three` of it. Dungeons' and raids', who come in
 *  packs, have `deep` of it, [how hard the dungeon is (Step.hard), share], its bosses `boss` of theirs, and whoever fights beside a boss `aid`: in a set the skills do
 *  most of the work, and there are fewer of them now. A quest's boss has his own (bossHp). */
export const TOUGH = { at: [[1, 3], [5, 4.6], [10, 4.1], [20, 4], [30, 4.95], [40, 7], [50, 8.8], [60, 10.3]] as [number, number][], like: 150, close: 0.4, pair: 0.72, three: 0.5, aid: [[1, 0.28], [10, 0.16], [30, 0.11]] as [number, number][],
  deep: [[1, 0.34], [10, 0.22], [30, 0.17], [80, 0.155]] as [number, number][], boss: [[1, 0.5], [10, 0.4], [30, 0.36], [70, 0.34]] as [number, number][] };
/** A table's value at `n`: straight between its rows, its ends' beyond them. */
export const between = (at: [number, number][], n: number) => {
  const k = at.findIndex(([l]) => l >= n);
  if (k <= 0) return k ? at[at.length - 1][1] : at[0][1];
  const [a, x] = at[k - 1], [b, y] = at[k];
  return x + (y - x) * (n - a) / (b - a);
};
/** The numbers as they're shown (Steve 2026-12-26: 33 damage at level 2 "should look a lot lower ... but still do the same relative
 *  damage"): fights are worked out as ever, and only what's read is scaled to Classic WoW's at that level, [level, times], so
 *  nothing about how long one lasts changes. `mob`: a mob's health and all that's dealt to it, by the mob's own level (WoW's have 42
 *  health at level 1, 55 at 2, 102 at 5, about 200 at 10, 550 at 20 and 1,000 at 30: a wolf here has the same; past that fights
 *  here take more blows, so the damage is WoW's and the health above it). `you`: your health and your pet's, and all that's dealt to
 *  or heals you, by your level. `weapon`: [a weapon's rating, the damage on its card] (rises with it all the way, so a better one always reads better). */
export const SHOWN: Record<'mob' | 'you' | 'weapon', [number, number][]> = {
  mob: [[1, 0.137], [2, 0.153], [5, 0.19], [10, 0.28], [20, 0.4], [30, 0.45], [45, 0.5]],
  you: [[1, 0.55], [10, 1.6], [20, 2.9], [30, 4.2], [40, 5.6], [50, 6.9], [60, 8]],
  weapon: [[0, 0], [10, 3], [13, 8], [19, 17], [26, 27], [37, 40], [51, 54], [71, 74]],
};
/** Damage or healing as shown, on a mob of `level` or (`you`) on you at `level`: never nothing when it was something. */
export const shownHit = (amount: number, level: number, whose: 'mob' | 'you' = 'mob') => amount <= 0 ? 0 : Math.max(1, Math.round(amount * between(SHOWN[whose], level)));
/** Health as shown: what's left (never more than the whole, nor 0 while there's any), and the whole. */
export const shownHealth = (hp: number, max: number, level: number, whose: 'mob' | 'you' = 'mob'): [number, number] => {
  const k = between(SHOWN[whose], level), all = Math.max(1, Math.round(max * k));
  return [Math.min(all, Math.ceil(Math.max(0, hp) * k)), all];
};
/** A weapon's damage as its card gives it. */
export const shownWeapon = (rating: number) => { const [top, at] = SHOWN.weapon.at(-1)!; return Math.round(rating > top ? rating * at / top : between(SHOWN.weapon, rating)); };
export const tough = (level: number, t: EnemyType) => between(TOUGH.at, level) * (TOUGH.like / ENEMIES[t].hp) ** (1 - TOUGH.close);
/** The kinds that live alone out in the zones (Steve 2026-12-25: "hacking through wolves and bears just feels odd"): beasts,
 *  elementals, dragons, plants, machines. */
const WILD = /(frenzy|shark|eel|seal|rhinocalf|mammothcalf|tuskcalf|bearcub|havenhorse|owl|eagle|vulture|roc|gryphon|hippogryph|pterrordax|bat|nightwing|birb|strider|chimaera|windserpent|skycoil|spider|spiderlurker|scorpid|silithid|scarab|wasp|cryptfiend|grub|borer|ravager|moth|netherray|jormungar|fencreeper|armabee|crab|turtle|raptor|velociraptor|rex|basilisk|lizard|serpent|snake|frog|tarbeast|ooze|lasher|mushnub|mushbrute|sporebat|treant|treantcaster|bogbeast|elemental|golem|giant|threshadon|wyvern|wolf|helboar|warpstalker|drake|wyrm|whelp|wyrmkin|rhino|worg|hyena|lion|lioness|tiger|panther|saber|bear|boar|gorilla|silverback|yeti|bull|monkroose|rat|hound|lynx|fenray|dragonhawk|silithidreaver|colossus|thunderlizard|crocolisk|grubdevourer|snowling|golemling|owlbeast|moonkin|moonkincaster)$/;
export const lives = (t: EnemyType): 'alone' | 'crowd' | 'folk' => WILD.test(t) && t !== 'quilboar' ? 'alone' : CROWDS.test(t) ? 'crowd' : 'folk';
/** Those who come in threes, not twos: the little, the many and the risen. */
const CROWDS = /^(imp|kobold|murloc|gnoll|mirefin|gorloc|wretched|zombie|ghoul|minion|bandit|goblin|leper|gnome|gnomebot|homunculus|powerspark|snobold|thedamned|plaguegnome|mechagnome|bomberbot|prickling|trogg)$/;

/** A new character's first quest: till their first hand-in at level 1 the board offers only quests on mobs that fight, in
 *  zones of WoW's level `zones` (its starting zones), and the nearest camp of them as they land is an easy one: `hp` of its
 *  health, dealing `damage` of its damage (`blow` at the most), each with the quest's item, and the last to fall drops the copper
 *  for their second move (`coin`, MONEY.train at level 2). (A swarm of ten until Steve chose WoW's packs, 2026-12-25.) */
/** What an auto attack does to the others it catches, as a share of the blow: a good deal at first, with few skills to
 *  use, less by level 20, when hitting a crowd is what your skills are for (Steve 2026-12-23). */
/** A pack's leader (Steve 2026-12-23; dungeons and raids only, 2026-12-24): from `level`, this share of whole packs of three or more is led by a tougher one,
 *  `hp` times as hardy and worth `xp` times as much. Now and then he winds up one great blow (LEADER_MOVES, guardians.ts),
 *  a cast you can see: stun or interrupt him, take it on a shield, or bear it. */
export const LEADER = { level: 8, chance: 0.3, hp: 2.6, xp: 2, size: 1.14, first: 1.5 };
/** A boss's health beside its base, growing past level 10 so he's a fight at every level, and up to 1.3 times it for the moves made without a global cooldown. */
export const bossHp = (level: number) => between([[1, 0.93], [10, 1.08], [20, 1.3], [40, 2.5], [60, 3.9]], level);
export const OPENING = { hp: 0.5, damage: 0.35, blow: 3, coin: 10, zones: 1 };

/** Which flight a zone's dragonspawn are of, as WoW's (their colours, and the bolt the casters throw); the green where it isn't said. */
export type Flight = 'green' | 'red' | 'blue' | 'black';
export const FLIGHTS: Record<string, Flight> = { obsidiansanctum: 'black', rubysanctum: 'black', wetlands: 'red', cove: 'blue', snow: 'blue', borean: 'blue', dragonblight: 'blue', crystalsong: 'blue', nexus: 'blue', oculus: 'blue', violethold: 'blue', peaks: 'black', dustwallow: 'black', badlands: 'black', upperblackrock: 'black', lowerblackrock: 'black', blackwinglair: 'black', onyxiaslair: 'black' };
export const flightOf = (zone: string): Flight => FLIGHTS[zone] ?? 'green';
export const FLIGHT_BOLT = { green: 'lightning', red: 'fireball', blue: 'waterbolt', black: 'fireball' } as const;

/** The fury (Steve 2026-12-23, after Diablo Immortal's Ultimate): an auto attack landed adds one for each enemy it
 *  catches, up to `most`, and `hits` of them fill it (so a pack fills it far sooner than a lone mob); the next
 *  `blows` auto attacks then hit `bonus` harder and can't miss. Counted in blows, never by the clock: part filled or part
 *  spent, it keeps from fight to fight. Counting blows, not time, gives quick and slow weapons the same from it. */
export const FURY = { hits: 18, most: 3, blows: 3, bonus: 2 };

/** Mixed packs (Steve 2026-12-21: "lion packs should have a mix of male and female", and melee with casters): the rest
 *  of a pack stand as any of its kind's variants found in the zone, or now and then (`same`) all as the first. Each
 *  row a kind's variants; a `lead` (the heavies) only ever stands at a pack's head, where the camp puts it. */
export const PACK_MIX = { same: 1 / 3 };
export const VARIANTS: { kinds: EnemyType[]; lead?: EnemyType[] }[] = [
  { kinds: ['lion', 'lioness'] },
  { kinds: ['centaur', 'centaurcaster'], lead: ['centaurbrute'] },
  { kinds: ['quilboar', 'earthcaller'] },
  { kinds: ['harpy', 'harpycaster'] },
  { kinds: ['kobold', 'rockcaller'] },
  { kinds: ['murloc', 'tideseer'] },
  { kinds: ['naga', 'nagacaster'] },
  { kinds: ['gnoll', 'gnollmystic'], lead: ['gnollbrute'] },
  { kinds: ['gnome', 'sparkwright', 'radguard'] },
  { kinds: ['drakonid', 'drakonidcaster'] },
  { kinds: ['dragonspawn', 'wyrmkin'], lead: ['scalebane'] },
  { kinds: ['ironguard', 'firebinder'] },
  { kinds: ['orc', 'orccaster'] },
  { kinds: ['tauren', 'taurencaster'] },
  { kinds: ['furbolg', 'furbolgshaman'] },
  { kinds: ['satyr', 'satyrcaster', 'satyrrogue'] },
  { kinds: ['pactwarlock', 'pactenforcer'] },
  { kinds: ['duskzealot', 'duskdoomsayer'] },
  { kinds: ['dryad', 'dryadthorn'] },
  { kinds: ['moonkin', 'moonkincaster'] },
  { kinds: ['makrura'], lead: ['makrurabrute'] },
  { kinds: ['silithid', 'silithidreaver', 'silithidwasp'] },
  { kinds: ['worgen', 'worgencaster'] },
  { kinds: ['trogg', 'troggcaster'] },
  { kinds: ['treant', 'treantcaster'] },
  { kinds: ['abomination', 'abomspewer'] },
  { kinds: ['mossflayer', 'mosscannibal'] },
  { kinds: ['borer'] },
  { kinds: ['lasher'] },
  { kinds: ['wargolem'] },
  { kinds: ['gnometank'] },
  { kinds: ['gnomestrider'] },
  { kinds: ['gnomebot'] },
  { kinds: ['giraffe'] },
  { kinds: ['firehound'] },
  { kinds: ['arcaneelemental'] },
  { kinds: ['lostone'] },
  { kinds: ['earthen'] },
  { kinds: ['seagiant'] },
  { kinds: ['lairbrute', 'gronnpriest'] },
  { kinds: ['phantomguest', 'spectralpatron'] },
  { kinds: ['hellwarder', 'hellchanneler'] },
  { kinds: ['naxxknight', 'naxxcaptain', 'necroknight'] },
  { kinds: ['gurubashi', 'gurubashaxe', 'hakkaripriest'] },
  { kinds: ['eyetentacle', 'clawtentacle'] },
  { kinds: ['flamewaker', 'flamepriest'] },
  { kinds: ['spectralfootman', 'phantommage', 'ghostlypriest'] },
  { kinds: ['ymirjar', 'ymirjarseer'] },
  { kinds: ['argent', 'argentpriest'] },
  { kinds: ['auchenai', 'auchenaipriest'] },
  { kinds: ['infinite', 'infinitecaster'] },
  { kinds: ['stormrevenant', 'stonerevenant', 'flamerevenant', 'waterrevenant'] },
  { kinds: ['felorc', 'felorccaster'] },
  { kinds: ['bloodelf', 'bloodelfcaster'] },
  { kinds: ['arakkoa', 'arakkoamage'] },
  { kinds: ['ethereal', 'etherealcaster'] },
  { kinds: ['broken', 'brokenseer'] },
  { kinds: ['vrykul', 'vrykulmaiden', 'vrykulseer'] },
  { kinds: ['irondwarf', 'ironrunner'] },
  { kinds: ['drakkari', 'drakkarioracle'] },
  { kinds: ['frostgiant'] },
  { kinds: ['scarab'] },
  { kinds: ['threshadon'] },
  { kinds: ['wyvern'] },
  { kinds: ['grub', 'grubdevourer'] },
  { kinds: ['fleetdefender', 'scarletmarksman'] },
  { kinds: ['scarletinfantry', 'scarletmedic'] },
  { kinds: ['scarletminer'] },
  { kinds: ['scarletpeasant'] },
  { kinds: ['crusader', 'inquisitor'] },
  { kinds: ['buccaneer', 'magus'] },
  { kinds: ['woodbandit', 'banditmage'] },
  { kinds: ['footpad', 'shadowmage'] },
  { kinds: ['ogre', 'ogremage'] },
  { kinds: ['goblin', 'hobgoblin', 'goblincaster'] },
  { kinds: ['troll', 'trollaxe', 'trollhexer'] },
  { kinds: ['foresttroll', 'foresttrollaxe', 'foresttrollhexer'] },
  { kinds: ['sandtroll', 'sandtrollhexer'] },
  { kinds: ['icetroll', 'icetrollhexer'] },
  { kinds: ['minion', 'archer', 'skelmage'], lead: ['brute'] },
  { kinds: ['gravewarden', 'plaguebrewer', 'deathstalker'] },
  { kinds: ['nightelf', 'nightelfdruid'] },
  { kinds: ['gorilla'], lead: ['silverback'] },
  { kinds: ['bat', 'nightwing'] },
  { kinds: ['windserpent', 'skycoil'] },
  { kinds: ['vulture', 'roc'] },
  { kinds: ['mushnub'], lead: ['mushbrute'] },
  { kinds: ['harvestgolem', 'harvestwatcher'] },
  { kinds: ['snake', 'serpent'] },
  ...[...new Set(GARRISON_TYPES.map(t => GARRISON[t].people))].map(p => ({ kinds: guardsOf(p) as EnemyType[] })), // (each people's guards)
];

/** Bounties (Last Stand, as Diablo 3's): each wild zone's three quests are yours as you arrive, only fighting ones
 *  (`kinds`); each is paid as it's done, wherever you are, and once all three are, the bounty cache: `cache` pieces,
 *  each a blue by `blue` (Steve 2026-12-19: as a WoW boss, about two pieces), and `xp` × a quest's XP. */
export const BOUNTY = { kinds: ['collect', 'slay', 'wanted', 'boss'] as string[], cache: 1, blue: 0.25, xp: 1, tries: 60, fresh: 40, board: 3, reach: 4, drop: 3.2, lie: 2.3, more: { slay: 3, collect: 1.5 } as Record<string, number> }; // (tries: quests drawn to fill a board; fresh: how many of them for one on mobs neither on the board nor in the set before; more: a bounty's count times this, by kind, Steve 2026-12-20: Diablo's are kill 30-odd) // (cache: items out of the board per bounty handed in, green or (blue) blue (Steve 2026-12-20); board: bounties held or on the board at once; back: the board north of the street above the flight master; reach: how near to hand in; drop: how far east of it (and a metre in front) the item lands; lie: s it lies there, its light seen, before it can be picked up; scale: the mobs' base over your level, so Normal's are your level, heavies a level up (was 2: level 9 met red 12s, Steve 2026-12-20): mobBase)

/** Dungeons and raids (rifts.ts; Steve 2026-12-24), Tier 0.5's and on from `level`: every boss stands in his room from the start, what's
 *  between is yours to clear or run past (HUNT), and with the last boss down it's done.
 *  To its faction a whole pack is worth `pack`, a rare elite `rare`, a beast that leaves you be `passive`, a boss `boss`, and in a raid with several bosses all but them `raid` of that. A raid's other bosses have `side` of a guardian's health and blows, and its last `last` (they were made for the zones' quests, harder than the dungeons' bosses).
 *  Of the packs along the way in to the last boss (within `beside` m of it) at most `packs` stand, or the second of them in a raid with several bosses, and the third along the round of all of them.
 *  Where the way runs `bare` m with none by it, one's moved on to it (packs.ts). They notice you from `notice` m, if nothing's between (CAMP.aggro out in the zones).
 *  Nothing killed in there comes back (`gone` s). You step into a portal within `step` m.
 *  How hard (Step.hard in rifts.ts): Tier 0.5's from `half`, `halfTo` harder by its last; then ten a set, up to `within` of them by its last place. Each step's mobs have `hp` × the last's health and hit `hit` × as hard,
 *  up to `steep` (meant to be too much in Tier 0, the rares, and to be had in Tier 0.5), then the second of each a step (10 to be had in the whole of that set),
 *  and past `late` the third: 20 to be had in Tier 1, 30 in Tier 2 and so on;
 *  past `far` the fourth, as Outland's and Northrend's sets make you stronger more slowly.
 *  Where you step in: `clear` m off any camp and `tents` off the tents at the way in, no more than `inside` m from where
 *  you'd land. The portal home opens `near` m off you, and has to be `away` m clear of you before it
 *  takes you. `tap` m: the Meeting Stone's reach. `xp`: what a kill in one is worth of its XP
 *  outdoors, bosses aside: its packs stand so close that a level and a half came before the boss did (Steve 2026-12-25; 0.4 until kills everywhere were halved that evening). */
export const RIFT = { level: 60, xp: 0.3, pack: 8, rare: 10, passive: 1, raid: 0.5, boss: 25, side: 0.45, last: 0.75, half: 2, halfTo: 7, within: 8, hp: [1.25, 1.06, 1.039, 1.030] as const, hit: [1.4, 1.05, 1.018, 1.019] as const, steep: 5, late: 10, far: 40, gone: 1e9, packs: [18, 24, 45], beside: 12, bare: 14, notice: 12, clear: 13, tents: 3, inside: 80, near: [8, 10, 6.5, 12, 5] as readonly number[], step: 1.5, away: 3.5, tap: 5 };
/** The classes against a dungeon's or raid's bosses: how many times as hard each hits them (its pet and bleeds too), and is hit by them.
 *  The boss's escort and helpers count as him. Each gates the next. (Hunter and Shaman had bonuses here, and the Mage a bigger one, until the bot playtest of 2026-12-25: they never lost.) */
export const BOSS_CLASS: Partial<Record<import('./loot').ClassId | 'cat', { dealt?: number; taken?: number }>> = { mage: { dealt: 0.95, taken: 0.8 }, warlock: { dealt: 1.1, taken: 0.9 }, priest: { dealt: 1.2, taken: 1.4 }, paladin: { dealt: 1.2 }, dreadknight: { dealt: 1.25 }, cat: { dealt: 0.8 } };
/** What a dungeon's bosses leave (Steve 2026-12-24: "Dungeons 1-59, final boss drops an epic. Sub bosses drop a rare. Dungeons 60+, final boss
 *  drops a token and set piece, sub bosses drop a non set epic"), always: the piece any of its set's, had already or not ("like in wow. Makes it
 *  that much sweeter the right piece drops"), and Tier 0's places the same ("anything with a set piece should drop from the final boss. Other bosses a standalone
 *  epic"). Where there's no set, any boss a rare, or an epic `epic`
 *  of the time (Steve, later that day: "have bosses drop a rare with a chance of an epic"). `price` tokens are a piece you
 *  choose, at the Meeting Stone ("So always progressing"; 4 since sets had bracers and belts, 5 before: about as many runs a set). `blue`: how much likelier the mobs' drops are blue, a step of `hard`; `coin`: how
 *  much more coin they carry, a step (both by `late` of a step past RIFT.late). `own`: how often what a boss leaves is a weapon, shield or armour of his
 *  own (bossLoot.ts) if he has one for you (the last of a place with a set leaves that besides its piece). */
export const RIFT_LOOT = { price: 4, epic: 0.2, blue: 0.15, coin: 0.15, late: 0.4, own: 0.75 };

/** Why nobody runs past everything in WoW (Steve 2026-12-25: "Consider how / why people don't speed run in wow. There's the daze debuff"):
 *  its mobs run faster than you do (8 yards a second to your 7), those in a dungeon never give up, and a blow from behind as you
 *  run may daze you. So in a dungeon or raid, once you've been running for `after` s, whatever's after you runs `speed` × as fast as
 *  you, round corners by the way you went (your last `trail` spots, `step` m apart, those within `sight` m of it), swinging as it runs;
 *  one that can't find you for `lost` s gives up. As in WoW, a blow at someone running has `leeway` m more reach; and they
 *  `jostle` each other that much less. (Standing and fighting, nothing's different.) Past `crowd` at you at once, one more strikes at a time
 *  for every `attacker` and one more casts for every `shooter`: a dungeon's worth dragged to its boss isn't a queue. */
export const HUNT = { after: 1.2, speed: 8 / 7, trail: 60, step: 2, sight: 24, lost: 6, leeway: 2.4, jostle: 0.2, crowd: 12, attacker: 3, shooter: 4 };
/** Dazed (WoW's): a blow from behind as you run away has `chance` to halve your speed (`slow`) for `time` s, `per` more a level it has on
 *  you (less a level under), `most` at the most; growing from nothing to that by level `full`, and never below level `from`. */
export const DAZE = { chance: 0.2, per: 0.04, most: 0.4, full: 30, from: 6, slow: 0.5, time: 4 };

/** At most this many enemies swing at you at once; the rest stand behind, waiting their turn. */
export const ATTACKERS = 7;
/** And in a dungeon or raid at most this many cast or shoot at you at once (bosses aside); the rest wait their turn. (A whole
 *  pack of casters, seven or eight in one volley, killed anyone in cloth outright in the later raids: the bot playtest, 2026-12-25.) */
export const SHOOTERS = 2;
/** How far off those waiting their turn stand, and as much more as they're wide: behind the ones at you, not among them. */
export const CIRCLE_DIST = 2.8;
/** A group fans out round you (fan.ts): `gap` m of air between one and the next, side-stepping at `pace` × its speed, never more
 *  than `most` rad round at a time (so it goes round you, not through you); those within `near` m of their place make room for each other.
 *  One more than `close` m from its place gets there before it strikes, for `wait` s at most. */
export const FAN = { gap: 0.8, pace: 0.7, most: 1.2, near: 8, passes: 24, close: 0.45, wait: 1 };

/** What each enemy is called on screen and in docs/mechanics.md. */
/** Enemy casters' spells, the WoW way (Steve 2026-12-18 chose it): a spell winds up `time` × the caster's wind-up (the
 *  extra taken off its cooldown, so it hurts no harder over a fight), shown in a cast bar under its nameplate; your
 *  hits only push it back `pushback` s each (never past its start); a stun, a stagger or an interrupt (Pummel and its
 *  twins) breaks it off. */
export const CAST = { time: 2, pushback: 0.35 };
/** Enemy spells (Steve 2026-12-18, from a WoW clip: casters' cast bars under their nameplates): what a caster's shot is
 *  called while it winds up, by the shot's kind, or by the caster where it has its own. Thrown and shot weapons (spears,
 *  arrows, axes) aren't spells, nor are a beast's breath or a flask: those have no cast bar. */
export const SPELL_NAMES: Partial<Record<NonNullable<EnemyDef['ranged']>['shot'], string>> = {
  fireball: 'Fireball', shadow: 'Shadow Bolt', hex: 'Hex', lightning: 'Lightning Bolt', waterbolt: 'Frostbolt', moonfire: 'Moonfire', rock: 'Stone Bolt',
};
const SPELL_OWN: Partial<Record<EnemyType, string | null>> = { rivalpriest: 'Smite', imp: 'Firebolt', wyrmkin: 'Wyrm Bolt', whelp: null, blackwhelp: null, gunner: null, skycoil: null, abomspewer: null, plaguebrewer: null };
/** The spell an enemy casts, if it's a caster (its cast bar's name), else undefined. */
export const spellOf = (t: EnemyType): string | undefined => {
  const own = SPELL_OWN[t], shot = ENEMIES[t].ranged?.shot;
  return own === null ? undefined : own ?? (shot && SPELL_NAMES[shot]);
};
export const ENEMY_NAMES: Record<EnemyType, string> = {
  ...Object.fromEntries(RIVAL_TYPES.map(t => [t, `Rival ${RIVALS[t].label}`])) as Record<RivalType, string>, // (each has a name of his own: Enemy.rival)
  ...Object.fromEntries(GARRISON_TYPES.map(t => [t, GARRISON[t].name])) as Record<GarrisonType, string>, // (called after the place they hold: `guardName`, garrison.ts)
  ...Object.fromEntries(GUARDIAN_IDS.map(g => [g, GUARDIANS[g].name])) as Record<GuardianId, string>,
  sailback: 'Elder Diemetradon',
  deadfurbolg: 'Deadwood Warrior',
  frostsaber: 'Frostsaber',
  blackflamecaller: 'Rage Talon Fire Tongue',
  dragonspawn: 'Black Dragonspawn', wyrmkin: 'Black Wyrmkin', scalebane: 'Green Scalebane',
  blackdrakonid: 'Rage Talon Dragonspawn',
  blackdrake: 'Black Drake',
  blackwhelp: 'Black Broodling',
  shadowmage: 'Mage Hunter Initiate',
  footpad: 'Syndicate Footpad',
  jadeooze: 'Jade Ooze',
  fencreeper: 'Fen Creeper',
  plaguehound: 'Plaguehound',
  trogg: 'Stonesplinter Skullthumper', troggcaster: 'Stonesplinter Geomancer',
  grub: 'Carrion Grub', grubdevourer: 'Carrion Devourer', abomination: 'Stitched Horror', abomspewer: 'Bile Spewer', mossflayer: 'Unliving Mossflayer', mosscannibal: 'Mossflayer Cannibal',
  imp: 'Imp', treant: 'Irontree Stomper', treantcaster: 'Warpwood Tangler', shredder: 'Venture Co. Shredder', faerie: 'Sprite Darter', pterrordax: 'Pterrordax', gravewarden: 'Deathguard Elite', plaguebrewer: 'Naxxramas Acolyte', necromancer: 'Scholomance Necromancer', deathstalker: 'Deathstalker', rat: 'Rat', spider: 'Green Recluse', spiderlurker: 'Wildthorn Lurker', tarantula: 'Tarantula', wasp: 'Marshlight Bleeder', snake: 'Deviate Adder', serpent: 'Emperor Cobra', frog: 'Toad', zombie: 'Rotting Dead', bandit: 'Wastewander Bandit', woodbandit: 'Defias Cutpurse', banditmage: 'Defias Rogue Wizard', ogre: 'Boulderfist Brute', ogremage: 'Boulderfist Magus', bat: 'Duskbat', nightwing: 'Vampiric Duskbat', prickling: 'Prickling', thornhulk: 'Thornhulk', vulture: 'Buzzard', owl: 'Strigid Owl', chimaera: 'Chillwind Chimaera', windserpent: 'Cloud Serpent', skycoil: 'Elder Cloud Serpent', roc: 'Roc', goblin: 'Venture Co. Laborer', minion: 'Skeletal Warrior', brute: 'Skeletal Guardian', chieftain: 'Chieftain', guard: 'Chieftain\'s Guard', wolf: 'Timber Wolf', hobgoblin: 'Venture Co. Enforcer', goblincaster: 'Blackwing Technician', archer: 'Skeletal Archer', skelmage: 'Skeletal Mage',
  snowling: 'Snowling', canyonwolf: 'Coyote', silvermane: 'Silvermane Wolf', boar: 'Mountain Boar', raider: 'Frost Raider', yeti: 'Mountain Yeti', sporeking: 'The Hollow King', lich: 'The Lich', bogtyrant: 'The Bog Tyrant', sandreaver: 'The Sand Reaver', rimefiend: 'The Rime Fiend',
  orc: 'Blackrock Grunt', stag: 'Wild Buck', zhevra: 'Zhevra Runner', borer: 'Rock Borer', lasher: 'Bloodpetal Lasher', wargolem: 'War Golem', gnometank: 'Mechano-Tank', gnomestrider: 'Mechanized Sentry', gnomebot: 'Arcane Nullifier X-21', giraffe: 'Barrens Giraffe', firehound: 'Bloodhound', arcaneelemental: 'Arcane Aberration', lostone: 'Lost One Muckdweller', earthen: 'Earthen Stonebreaker', seagiant: 'Shore Strider', scarab: 'Scarab', threshadon: 'Young Threshadon', wyvern: 'Highperch Wyvern', duskzealot: 'Twilight Avenger', duskdoomsayer: 'Twilight Geomancer', fox: 'Fox', raptor: 'Mottled Raptor', ooze: 'Tainted Ooze', spikeooze: 'Corrosive Swamp Ooze', tarooze: 'Black Ooze', mushnub: 'Mushnub', mushbrute: 'Grown Mushnub', mirefin: 'Mirefin', ghost: 'Ghost', wraith: 'Wraith',
  frenzy: 'Lake Frenzy', shark: 'Ravenous Jaws', eel: 'Lagoon Eel', seal: 'Lion Seal', beholder: 'Eye of Culuthas', tuskarr: 'Deranged Indu\'le Villager', rhinocalf: 'Wooly Rhino Calf', mammothcalf: 'Mammoth Calf', tuskcalf: 'Shoveltusk Calf', bearcub: 'Arctic Grizzly Cub', convertedhero: 'Converted Hero', orcspirit: 'Agitated Orc Spirit', shade: 'Wandering Shadow',
  vrykul: 'Winterskorn Warrior', vrykulmaiden: 'Winterskorn Shield-Maiden', vrykulseer: 'Winterskorn Rune-Seer', vargul: 'Vargul Slayer', kvaldir: 'Kvaldir Raider', mammoth: 'Wooly Mammoth', rhino: 'Wooly Rhino Bull', shoveltusk: 'Shoveltusk Stag', irondwarf: 'Iron Rune Steelguard', ironrunner: 'Iron Rune Stonecaller', drakkari: 'Drakkari Warrior', drakkarioracle: 'Drakkari Oracle', jormungar: 'Snowdrift Jormungar', sapphirewasp: 'Sapphire Hive Wasp', frostgiant: 'Niffelem Frost Giant', iceelemental: 'Ice Elemental',
  magnataur: 'Magnataur Alpha', nerubian: 'Anub\'ar Warrior', geist: 'Vicious Geist', valkyr: 'Val\'kyr Battle-maiden', wolvar: 'Snowfall Glade Wolvar', gorloc: 'Mistwhisper Oracle', protodrake: 'Proto-Drake',
  felorc: 'Bonechewer Backbreaker', felorccaster: 'Bonechewer Evoker', bloodelf: 'Sunfury Guardsman', bloodelfcaster: 'Sunfury Magister', demonhunter: 'Illidari Shadowstalker', arakkoa: 'Sethekk Guard', arakkoamage: 'Skettis Windwalker', ethereal: 'Ethereal Plunderer', etherealcaster: 'Ethereum Nullifier', broken: 'Murkblood Raider', brokenseer: 'Murkblood Oracle', ganarg: 'Gan\'arg Tinkerer', moarg: 'Mo\'arg Doomsmith', terrorfiend: 'Fear Fiend', voidwraith: 'Unstable Voidwraith', rockflayer: 'Crystal Flayer', fungalgiant: 'Fungal Giant', colossus: 'Raging Colossus', ravager: 'Quillfang Ravager', helboar: 'Hulking Helboar', clefthoof: 'Clefthoof Bull', talbuk: 'Talbuk Stag', elekk: 'Wild Elekk', windroc: 'Windroc Hunter', warpstalker: 'Warp Stalker', netherray: 'Nether Ray', netherdrake: 'Netherwing Drake', sporebat: 'Sporebat', marshstrider: 'Marsh Walker', moth: 'Royal Teromoth', hydra: 'Mire Hydra',
  corehound: 'Core Hound', silithidcolossus: 'Colossus of Zora', manawyrm: 'Mana Wyrm', warboar: 'Agam\'ar', anubisath: 'Anubisath Guardian', eredar: 'Eredar Deathbringer',
  dragonhawk: 'Sunblade Dragonhawk',
  frostwyrm: 'Frostbrood Destroyer', stormrevenant: 'Tempest Revenant', stonerevenant: 'Brittle Revenant', flamerevenant: 'Seething Revenant', waterrevenant: 'Water Revenant', deathknight: 'Death Knight Initiate', ram: 'Frosthorn Ram', eagle: 'Imperial Eagle',
  auchenai: 'Auchenai Vindicator', auchenaipriest: 'Auchenai Soulpriest', wretched: 'Wretched Bruiser', durnholde: 'Durnholde Sentry', shivarra: 'Spiteful Temptress', doomguard: 'Unbound Devastator', tempestgolem: 'Tempest-Forge Peacekeeper', bogstrok: 'Greater Bogstrok', boglurker: 'Underbog Lurker', fenray: 'Fen Ray', underbat: 'Underbat', frayer: 'Tempest-Forge Patroller', proteanhorror: 'Protean Horror', deathwatcher: 'Death Watcher', warhound: 'Shattered Hand Warhound', infinite: 'Infinite Saboteur', infinitecaster: 'Infinite Chronomancer',
  ymirjar: 'Ymirjar Warrior', ymirjarseer: 'Ymirjar Necromancer', ironvrykul: 'Titanium Siegebreaker', runeconstruct: 'Unrelenting Construct', irongiant: 'Dark Rune Giant', crusher: 'Anub\'ar Crusher', faceless: 'Forgotten One', diretroll: 'Drakkari Earthshaker', fleshgiant: 'Plague Walker', argent: 'Argent Lightwielder', argentpriest: 'Argent Priestess', soulreaper: 'Soulguard Reaper', centrifuge: 'Centrifuge Construct',
  ruinsdweller: 'Ruins Dweller',
  spectralfootman: 'Spectral Footman', phantommage: 'Phantom Mage', ghostlypriest: 'Ghostly Priest',
  shardling: 'Crystalline Shardling',
  flamewaker: 'Flamewaker Protector', flamepriest: 'Flamewaker Priest', moltengiant: 'Molten Giant', slaglord: 'Lava Annihilator', talonguard: 'Death Talon Wyrmguard', talonwing: 'Death Talon Captain',
  witheredmistress: 'Withered Mistress', gurubashi: 'Gurubashi Blood Drinker', gurubashaxe: 'Gurubashi Axe Thrower', hakkaripriest: 'Hakkari Priest', gurubashberserker: 'Gurubashi Berserker', sonofhakkar: 'Son of Hakkar', qirajiwarrior: 'Qiraji Warrior', swarmguard: 'Qiraji Swarmguard', mindslayer: 'Qiraji Mindslayer', obsidian: 'Obsidian Destroyer', eyetentacle: 'Eye Tentacle', clawtentacle: 'Claw Tentacle',
  naxcult: 'Naxxramas Cultist', patchgolem: 'Patchwork Golem', livingmonstrosity: 'Living Monstrosity', necroknight: 'Necro Knight', naxxcaptain: 'Death Knight Captain', naxxknight: 'Dark Touched Warrior', bonyconstruct: 'Bony Construct', unholyaxe: 'Unholy Axe', cavalier: 'Death Knight Cavalier',
  dragonturtle: 'Dragon Turtle',
  lynx: 'Amani Lynx', warbear: 'Amani Bear', doomfire: 'Doomfire Destroyer', reaverguard: 'Shadowsword Guardian',
  nexuslord: 'Nexus Lord', eternityscion: 'Scion of Eternity', powerspark: 'Power Spark', frostwarder: 'Frost Warder',
  titankeeper: 'Storm Tempered Keeper', compactbot: 'XD-175 Compactobot', mechagnome: 'Clockwork Mechanic', arachnobot: 'Arachnopod Destroyer', bomberbot: 'Boomer XP-500', crushtentacle: 'Crusher Tentacle', constellation: 'Living Constellation', leafent: 'Mangrove Ent',
  snobold: 'Snobold Vassal', champwarrior: 'Stormwind Champion', champwarlock: 'Undercity Champion', champpaladin: 'Silvermoon Champion', champrogue: 'Darnassus Champion', champpriest: 'Exodar Champion',
  thedamned: 'The Damned', throneservant: 'Servant of the Throne', cultzealot: 'Deathspeaker Zealot', cultadherent: 'Cult Adherent', plaguegnome: 'Plague Scientist', pusthorror: 'Pustulating Horror', bloodknight: 'Darkfallen Blood Knight', darkmage: 'Darkfallen Archmage', tactician: 'Darkfallen Tactician', bonewhelp: 'Frostwing Whelp',
  phantomguest: 'Phantom Guest', spectralpatron: 'Spectral Patron', operaplayer: 'Spectral Performer', spectralcharger: 'Spectral Charger', phasehound: 'Phase Hound', arcaneguard: 'Arcane Protector', homunculus: 'Homunculus', fleshbeast: 'Fleshbeast', lairbrute: 'Lair Brute', hellwarder: 'Hellfire Warder', hellchanneler: 'Hellfire Channeler',
  gronnpriest: 'Gronn-Priest',
  whelp: 'Crimson Whelp', drake: 'Azure Drake', golemling: 'Burning Exile', golem: 'Molten War Golem', infernal: 'Infernal', rockelemental: 'Rock Elemental', giant: 'Cliff Giant', tarbeast: 'Tar Lurker', bogbeast: 'Warpwood Moss Flayer', waterelemental: 'Water Elemental', airelemental: 'Dust Devil', witch: 'Hedge Witch', bull: 'Wild Bull', strider: 'Plainstrider', armabee: 'Armabee', tribal: 'Jungle Tribesman', troll: 'Bloodscalp Headhunter', trollaxe: 'Bloodscalp Axe Thrower', trollhexer: 'Bloodscalp Witch Doctor', foresttroll: 'Witherbark Headhunter', foresttrollaxe: 'Witherbark Axe Thrower', sandtroll: 'Sandfury Shadowhunter', sandtrollhexer: 'Sandfury Witch Doctor', icetroll: 'Frostmane Headhunter', icetrollhexer: 'Frostmane Seer', fleetdefender: 'Scarlet Fleet Defender', scarletinfantry: 'Scarlet Infantryman', scarletmarksman: 'Scarlet Marksman', scarletmedic: 'Scarlet Medic', scarletminer: 'Scarlet Miner', scarletpeasant: 'Scarlet Peasant', scarletcaptain: 'Scarlet Captain', havenhorse: 'Havenshire Stallion',
  crusader: 'Scarlet Crusader', inquisitor: 'Scarlet Chaplain', buccaneer: 'Bloodsail Swashbuckler', magus: 'Bloodsail Mage', monkroose: 'Monkroose', birb: 'Shrikebill',
  dreadlord: 'Dreadlord', gargoyle: 'Stoneskin Gargoyle', cryptfiend: 'Crypt Fiend', wyrm: 'The Ember Wyrm', tyrantking: 'The Tyrant King', foresttrollhexer: 'Witherbark Witch Doctor', warlord: 'The Vilebranch Warlord', hag: 'The Hollow Hag', thunderhoof: 'Old Thunderhoof', witchdoctor: 'The Witch Doctor', nightelf: 'Eldreth Seether', voidwalker: 'Rogue Voidwalker', nightwarden: 'The Night Warden', jadelord: 'The Jadefire Lord', nightelfdruid: 'Druid of the Fang', bear: 'Gray Bear', plaguebear: 'Diseased Grizzly', plagueboar: 'Plagued Swine', kodo: 'Barrens Kodo', thunderlizard: 'Thunder Lizard', lion: 'Savannah Patriarch', lioness: 'Savannah Huntress', hyena: 'Snickerfang Hyena', panther: 'Panther', gorilla: 'Mistvale Gorilla', silverback: 'Elder Mistvale Gorilla', gryphon: 'Razorbeak Gryphon', tiger: 'Stranglethorn Tiger', harvestgolem: 'Harvest Golem', harvestwatcher: 'Harvest Watcher', hippogryph: 'Frayfeather Hippogryph', worg: 'Worg', felhound: 'Felhound', worgen: 'Nightbane Worgen', worgencaster: 'Nightbane Shadow Weaver', banshee: 'Wailing Death', apparition: 'Highborne Apparition', scorpid: 'Scorpid Hunter', silithid: 'Silithid Swarmer', silithidreaver: 'Silithid Ravager', silithidwasp: 'Hazzali Stinger', crab: 'Shore Crawler', turtle: 'Snapjaw', makrura: 'Makrura Clacker', makrurabrute: 'Makrura Shellhide', crocolisk: 'River Crocolisk', basilisk: 'Saltstone Basilisk', furbolg: 'Thistlefur Avenger', furbolgshaman: 'Thistlefur Totemic', satyr: 'Bleakheart Satyr', satyrcaster: 'Bleakheart Hellcaller', satyrrogue: 'Bleakheart Shadowstalker', pactwarlock: 'Shadow Council Warlock', pactenforcer: 'Shadowsworn Enforcer', succubus: 'Succubus', felguard: 'Felguard', dryad: 'Dryad', dryadthorn: 'Keeper of the Grove', moonkin: 'Moonkin', moonkincaster: 'Moonkin Oracle', owlbeast: 'Primitive Owlbeast', harpy: 'Bloodfeather Harpy', naga: 'Daggerspine Shorehunter', nagacaster: 'Daggerspine Siren', kobold: 'Kobold Miner', murloc: 'Murloc Coastrunner', tideseer: 'Murloc Oracle', rockcaller: 'Kobold Geomancer', quilboar: 'Razormane Quilboar', earthcaller: 'Razormane Geomancer', harpycaster: 'Bloodfeather Sorceress', drakonid: 'Chromatic Drakonid', drakonidcaster: 'Rage Talon Flamescale', ironguard: 'Dark Iron Dwarf', firebinder: 'Dark Iron Geologist', centaur: 'Kolkar Marauder', centaurcaster: 'Kolkar Windchaser', centaurbrute: 'Kolkar Mauler', orccaster: 'Blackrock Warlock', gnoll: 'Riverpaw Gnoll', gnome: 'Leper Gnome', sparkwright: 'Leprous Technician', radguard: 'Leprous Defender', gnollmystic: 'Riverpaw Mystic', gnollbrute: 'Riverpaw Brute', ghoul: 'Rotting Ghoul', matriarch: 'The Storm Matriarch', tauren: 'Grimtotem Brute', taurencaster: 'Grimtotem Geomancer',
  velociraptor: 'Ravasaur', trex: 'Tyrant Devilsaur', triceratops: 'Triceratops', stegosaurus: 'Stegosaurus', parasaurolophus: 'Parasaurolophus', apatosaurus: 'Apatosaurus',
  corsair: 'Corsair', finback: 'Finback', jawbrute: 'Reef Brute', drowned: 'Drowned Sailor', gunner: 'Headless Gunner', tentacle: 'Sea Tentacle', redgale: 'Captain Redbrine' };

/** Where you stand when a boss quest's last kill falls decides who rises: each kind of ground has its own boss, and two
 *  of its toughest as his escort (the forest's Chieftain his old guards). */
export type Ground = 'forest' | 'cave' | 'crypt' | 'swamp' | 'desert' | 'snow' | 'peaks' | 'haunted' | 'plains' | 'jungle' | 'cove' | 'canyons' | 'moonwood' | 'crater' | 'plague' | 'hinterlands' | 'barrens' | 'felwood';
export const BOSSES: Record<Ground, { boss: EnemyType; escort: EnemyType }> = {
  forest: { boss: 'chieftain', escort: 'guard' }, cave: { boss: 'sporeking', escort: 'spider' }, crypt: { boss: 'lich', escort: 'brute' },
  swamp: { boss: 'bogtyrant', escort: 'murloc' }, desert: { boss: 'sandreaver', escort: 'sandtroll' }, snow: { boss: 'rimefiend', escort: 'bear' },
  peaks: { boss: 'wyrm', escort: 'blackdrake' }, haunted: { boss: 'hag', escort: 'zombie' }, plains: { boss: 'chieftain', escort: 'woodbandit' }, jungle: { boss: 'witchdoctor', escort: 'troll' },
  cove: { boss: 'redgale', escort: 'naga' }, canyons: { boss: 'matriarch', escort: 'harpy' }, moonwood: { boss: 'nightwarden', escort: 'nightelf' }, crater: { boss: 'tyrantking', escort: 'velociraptor' }, plague: { boss: 'lich', escort: 'ghoul' }, felwood: { boss: 'jadelord', escort: 'satyr' },
  hinterlands: { boss: 'warlord', escort: 'foresttroll' },
  barrens: { boss: 'thunderhoof', escort: 'centaur' }, // (the starting zone's (plains) is a stand-in till one is built: it has no boss quest)
};
export const isBoss = (t: EnemyType) => t in GUARDIANS || Object.values(BOSSES).some(b => b.boss === t);
/** Who waits in a zone's lair: its guardian (guardians.ts), or till he's built the boss of its look. */
export const bossIn = (zone: string, look: Ground): { boss: EnemyType; escort: EnemyType } => { const g = guardianIn(zone); return g ? { boss: g, escort: GUARDIANS[g].escort } : BOSSES[look]; };

/** How much slower a slowed enemy does everything. */
export const SLOWED = 0.55;
/** The enemies with a weapon in hand: they can parry your blows (every enemy can dodge). */
export const ARMED: EnemyType[] = [...GARRISON_TYPES, 'tuskarr', 'convertedhero', 'orcspirit', 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletmedic', 'scarletminer', 'scarletpeasant', 'scarletcaptain', 'gronnpriest', 'lairbrute', 'hellwarder', 'hellchanneler', 'necroknight', 'naxxcaptain', 'naxxknight', 'cavalier', 'gurubashi', 'gurubashaxe', 'flamewaker', 'talonguard', 'talonwing', 'spectralfootman', 'phantommage', 'ghostlypriest', 'ymirjar', 'ymirjarseer', 'ironvrykul', 'argent', 'argentpriest', 'soulreaper', 'auchenai', 'auchenaipriest', 'durnholde', 'shivarra', 'doomguard', 'infinite', 'stormrevenant', 'stonerevenant', 'flamerevenant', 'waterrevenant', 'deathknight', 'felorc', 'bloodelf', 'demonhunter', 'arakkoa', 'ethereal', 'broken', 'ganarg', 'magnataur', 'wolvar', 'vrykul', 'vrykulmaiden', 'vargul', 'kvaldir', 'irondwarf', 'drakkari', 'rivalwarrior', 'rivalrogue', 'thelzan', 'drakuru', 'blackknight', 'archaedus', 'rivendere', 'hexx', 'taragamon', 'helculer', 'thalnus', 'ukorz', 'thaurisson', 'tortheldrim', 'gathilzog', 'nekrosk', 'kromzer', 'mugthul', 'gordokk', 'thredd', 'caliph', 'nathanos', 'doane', 'whitemane', 'gandling', 'vancleeve', 'herod', 'drakkisath', 'dragonspawn', 'scalebane', 'hogger', 'stitches', 'murkdeep', 'maggoteye', 'mutanus', 'wyrmthalak', 'icetroll', 'crusader', 'buccaneer', 'trogg', 'abomination', 'felguard', 'lostone', 'earthen', 'seagiant', 'duskzealot', 'pactenforcer', 'shredder', 'dryad', 'dryadthorn', 'satyrrogue', 'furbolg', 'deathstalker', 'gravewarden', 'nightelf', 'goblin', 'minion', 'brute', 'chieftain', 'guard', 'bandit', 'woodbandit', 'ogre', 'raider', 'hobgoblin', 'sandreaver', 'orc', 'mirefin', 'tribal', 'witchdoctor', 'corsair', 'finback', 'jawbrute', 'drowned', 'redgale', 'naga', 'kobold', 'drakonid', 'ironguard', 'murloc', 'gnoll', 'gnollbrute', 'centaur', 'centaurbrute', 'quilboar', 'tauren', 'troll', 'foresttroll', 'sandtroll', 'gnome', 'radguard', 'footpad', 'blackdrakonid', 'deadfurbolg'];

/** Projectiles: how fast a reflected shot flies back, and how hard it hits. */
export const SHOT = { reflectSpeed: 20, reflectDamage: 2.5, radius: 0.35, life: 3, gain: 8, deep: 0.7 }; // (gain: m/s an enemy's shot has on you at the least, however you run, so it soon gets to you; deep: a dungeon's or raid's ordinary mobs' shots beside their blows, now that every one gets there)
/** The Archer's Auto Shot: at her target anywhere within `range` m (close up too), moving or standing (a casual game:
 *  no stopping to shoot). Every `speed` s (× the bow's or crossbow's speed), each arrow doing `damage` (× the same:
 *  damage over time as a one-handed swing's); arrows fly at `arrow` m/s. She loses a target past `lose` m. */
export const RANGED = { range: 16, lose: 20, speed: 2.0, damage: 47.8, arrow: 30, knock: 1.5, hitstop: 0.04 };

/** Your mount (mounts.ts), once riding is bought: run (moving, not fighting) for `after` seconds and you're instantly
 *  mounted, `speed` faster (a fraction) on an ordinary one, `swift` on a swift one, as WoW's; attacking or being hurt puts
 *  you back on foot. */
export const MOUNT = { after: 3, speed: 0.6, swift: 1 };

/** The Hunter's pet (from level 10, ABILITIES.pet): a beast she tames at the stable master in the city, from the
 *  families she has slain. It follows her, bites her target (or whatever is biting it), and what it bites turns on it
 *  (Growl: melee mobs only). It's her level; its health a share of hers, its damage a share of her Auto Shot's damage
 *  a second (her gear and talents count). Fallen, it lies there and gets up (at `getUp` of its health) once nothing is
 *  fighting her: no timers. */
export const PET = {
  share: 0.35, // its damage a second, of her Auto Shot's
  hp: 1, // its health, of hers
  swing: 1.6, // seconds between bites
  speed: 6.2, // m/s (faster still when it's fallen behind)
  reach: 0.6, // m past the two bodies
  range: 20, // goes for her target this far from her
  follow: 2.2, // m behind her, to one side
  teleport: 30, // further than this from her (a flight, the horse), it's at her side at once
  regenAfter: 5, regen: 0.04, // its health comes back (a share of it a second) after this long unhurt
  getUp: 0.5,
  growl: 3, // the bear's: what's within this many m of its bite turns on it too
  bleed: 0.15, // the raptor's: each bite's bleed, a share of the bite a tick (3 ticks, as Rend)
  slow: 3, // the spider's: seconds its bite slows
  stun: 1.1, // the boar's: its first bite on a target stuns
  bolt: 18, // the Imp's firebolts, m/s
  seduce: 2.5, // the Succubus's: seconds her first lash on each foe holds it charmed (still)
  spellLock: 1.5, // the Felhunter's: its bites on a caster (a foe that fights from range) hit this much harder, and always interrupt
};
export type PetFamily = 'wolf' | 'bear' | 'cat' | 'boar' | 'raptor' | 'spider' | 'crab' | 'bat' | 'imp' | 'voidwalker' | 'succubus' | 'felhound' | 'searing' | 'thrall';
/** Each family: its model (a mob of ours, drawn at `height`), from which mobs she can tame it (one slain is enough),
 *  and its trait. hp, damage and speed multiply PET's; taken multiplies the damage it takes. */
export const PET_FAMILIES: Record<PetFamily, { name: string; model: EnemyType; from: EnemyType[]; height: number; radius: number; hp: number; damage: number; speed: number; taken: number; trait: string; demon?: true; level?: number; ranged?: number; totem?: true; raised?: true }> = {
  wolf: { name: 'Wolf', model: 'wolf', from: ['wolf', 'canyonwolf', 'silvermane', 'worg'], height: 1.1, radius: 0.45, hp: 1, damage: 1, speed: 1.3, taken: 1, trait: 'Fast: keeps up with you anywhere' },
  bear: { name: 'Bear', model: 'bear', from: ['bear', 'plaguebear'], height: 1.35, radius: 0.6, hp: 1.5, damage: 0.8, speed: 0.9, taken: 1, trait: 'Tough: more health, and its growl draws others near its bite' },
  cat: { name: 'Cat', model: 'tiger', from: ['tiger', 'panther', 'lion', 'lioness', 'frostsaber'], height: 1.1, radius: 0.5, hp: 0.85, damage: 1.3, speed: 1.1, taken: 1, trait: 'Fierce: bites hardest' },
  boar: { name: 'Boar', model: 'boar', from: ['boar', 'plagueboar', 'warboar'], height: 1.1, radius: 0.5, hp: 1.15, damage: 0.95, speed: 1, taken: 1, trait: 'Charges in: its first bite stuns' },
  raptor: { name: 'Raptor', model: 'raptor', from: ['raptor', 'velociraptor'], height: 1.4, radius: 0.5, hp: 0.95, damage: 1.05, speed: 1.1, taken: 1, trait: 'Savage: its bites bleed' },
  spider: { name: 'Spider', model: 'spider', from: ['spider', 'spiderlurker', 'tarantula'], height: 0.8, radius: 0.5, hp: 0.95, damage: 1, speed: 1, taken: 1, trait: 'Venomous: its bites slow' },
  crab: { name: 'Crab', model: 'crab', from: ['crab'], height: 0.7, radius: 0.5, hp: 1.1, damage: 0.9, speed: 0.9, taken: 0.7, trait: 'Armoured: takes less from every blow' },
  bat: { name: 'Bat', model: 'bat', from: ['bat', 'nightwing'], height: 1.2, radius: 0.45, hp: 0.85, damage: 1, speed: 1.2, taken: 1, trait: 'On the wing: each bite catches another nearby for half' },
  // The Warlock's demons (summoned at his Slaughtered Lamb, not tamed: `from` is empty), each answering him from its
  // `level`, as WoW's: the Imp first, then the Voidwalker, the Succubus and the Felhunter (Steve, 2026-12-17). Drawn
  // as the mobs of theirs in Felwood.
  imp: { name: 'Imp', model: 'imp', from: [], height: 0.8, radius: 0.4, hp: 0.7, damage: 1.15, speed: 1.1, taken: 1, trait: 'Throws firebolts from range; never draws enemies off you', demon: true, level: 1, ranged: 8 },
  // The Shaman's Searing Totem: planted where he fights (it never moves; out of a fight it's at his side again), throwing
  // fire at his target within its reach; nothing fights it. Drawn as the red canyons' totem.
  searing: { name: 'Searing Totem', model: 'golemling', from: [], height: 1, radius: 0.35, hp: 1, damage: 1.25, speed: 0, taken: 1, trait: 'Planted where he fights, it throws fire at his target', ranged: 12, totem: true },
  // The Death Knight's thrall: a ghoul raised to fight beside him, up again after each fight.
  thrall: { name: 'Ghoul', model: 'ghoul', from: [], height: 1.7, radius: 0.45, hp: 0.9, damage: 0.9, speed: 1.2, taken: 1, trait: 'Risen to fight at his side', raised: true },
  voidwalker: { name: 'Voidwalker', model: 'voidwalker', from: [], height: 2.0, radius: 0.55, hp: 1.6, damage: 0.65, speed: 0.95, taken: 0.75, trait: 'The tank: takes less, and its threat draws everything near its target', demon: true, level: 10 },
  succubus: { name: 'Succubus', model: 'succubus', from: [], height: 1.9, radius: 0.45, hp: 0.85, damage: 1.35, speed: 1.1, taken: 1, trait: 'Lash of Pain hits hardest; her first lash on each foe seduces it, holding it still', demon: true, level: 20 },
  felhound: { name: 'Felhunter', model: 'felhound', from: [], height: 2.35, radius: 0.5, hp: 1.15, damage: 1, speed: 1.2, taken: 1, trait: 'Spell Lock: its bites hit casters harder and always break their spells', demon: true, level: 30 },
};
/** The Hunter's beasts, tamed from mobs she has slain. */
export const PET_IDS = (Object.keys(PET_FAMILIES) as PetFamily[]).filter(f => !PET_FAMILIES[f].demon && !PET_FAMILIES[f].totem && !PET_FAMILIES[f].raised);
/** The Warlock's demons. */
export const DEMON_IDS = (Object.keys(PET_FAMILIES) as PetFamily[]).filter(f => PET_FAMILIES[f].demon);
/** The level a demon answers the Warlock from. */
export const demonLevel = (f: PetFamily) => PET_FAMILIES[f].level ?? 1;

/** Money (Steve, 2026-12-17: "Do mount, bags, training. Also have some mobs drop greys"), in copper: 100 copper a
 *  silver, 100 silver a gold, as WoW. Earned by selling at a merchant and from quests; spent on training, riding and
 *  bags. Nothing costs anything by the hour (no repairs, no upkeep): it's only ever spent when you choose. */
export const MONEY = {
  /** A kill's chance of a piece of grey junk, out in the zones and in a dungeon or raid (a boss's or rare elite's: always,
   *  and worth `junkBoss` times as much). Four in ten everywhere until Steve's bag filled too fast (2026-12-24): each piece
   *  is worth `junkPer` ÷ its chance times as much, so a kill still pays the same. */
  junkChance: 0.4, junkDungeon: 0.15, junkPer: 2, junkBoss: 4,
  /** What a kill's junk is worth at a mob's level (± `spread`), before `junkPer`. */
  junk: (level: number) => Math.round(2 + pace(level) * 3), spread: 0.3,
  /** Loose copper (Steve 2026-12-18, from a WoW clip: "You loot 4 Copper" off every Defias Thug): `coinChance` of the
   *  folk who carry money (COIN_FOLK) have some on them, `coin` at their level (± `coinSpread`); a boss or rare elite
   *  always, `junkBoss` times as much. */
  coinChance: 0.8, coin: (level: number) => Math.max(1, Math.round(pace(level) * 4.5)), coinSpread: 0.6,
  /** What gear sells for: a green at its item level; a grey (worn starter gear) `poor` of that; a blue and an epic more. */
  green: (level: number) => Math.round(5 + pace(level) * 6), poor: 0.25, blue: 2.5, epic: 4,
  /** A quest handed in: coins on top of its XP, at the quests' level. */
  quest: (level: number) => Math.round(10 + pace(level) * 5),
  /** Training an ability at your class's trainer, by the level it's learnt at (those of level 1 come free), rounded to
   *  a clean price (Steve: "cleaner numbers"): 10 copper steps under a silver, 50 under 10 silver, then whole silver.
   *  The first comes at level 2 for 10 copper (OPENING.coin sees to it). (1.2 till the later skills came, 2026-12-23:
   *  half as many again to buy, for about the same in all.) */
  train: (level: number) => { const c = pace(level) ** 2 * 0.7, step = c < 100 ? 10 : c < 1000 ? 50 : 100; return Math.max(10, Math.round(c / step) * step); },
  /** Apprentice Riding (from MOUNT_LEVEL), bought from your trainer: the big thing to save up for. (Steve 2026-12-25: 2 gold, and 50 silver for the mount; 4 and 1 before.) */
  riding: 20000,
  /** Journeyman Riding (from SWIFT_LEVEL): the next one, "expensive (like WoW's epic riding)": four times the first, as its mount is. */
  swiftRiding: 80000,
  /** A mount at the market, ordinary and swift (mounts.ts). */
  mount: 5000, swiftMount: 20000,
};
/** The folk who carry money (MONEY.coin): people of every kind, not beasts, spirits or the mindless dead. */
export const COIN_FOLK = new Set<string>([...GARRISON_TYPES, 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletmedic', 'scarletminer', 'scarletpeasant', 'scarletcaptain', 'gronnpriest', 'phantomguest', 'spectralpatron', 'operaplayer', 'lairbrute', 'hellwarder', 'hellchanneler', 'naxcult', 'naxxknight', 'gurubashi', 'gurubashaxe', 'hakkaripriest', 'talonguard', 'talonwing', 'ymirjar', 'ymirjarseer', 'diretroll', 'argent', 'argentpriest', 'auchenai', 'auchenaipriest', 'durnholde', 'infinite', 'deathknight', 'felorc', 'felorccaster', 'bloodelf', 'bloodelfcaster', 'demonhunter', 'arakkoa', 'arakkoamage', 'ethereal', 'etherealcaster', 'broken', 'brokenseer', 'ganarg', 'moarg', 'magnataur', 'wolvar', 'gorloc', 'vrykul', 'vrykulmaiden', 'vrykulseer', 'irondwarf', 'ironrunner', 'drakkari', 'drakkarioracle', ...RIVAL_TYPES, 'bandit', 'woodbandit', 'banditmage', 'footpad', 'shadowmage', 'crusader', 'inquisitor', 'duskzealot', 'duskdoomsayer', 'pactwarlock', 'pactenforcer',
  'necromancer', 'gnoll', 'gnollmystic', 'gnollbrute', 'goblin', 'goblincaster', 'hobgoblin', 'raider', 'corsair', 'buccaneer', 'gunner', 'jawbrute', 'magus',
  'murloc', 'tideseer', 'mirefin', 'kobold', 'rockcaller', 'trogg', 'troggcaster', 'gnome', 'sparkwright', 'radguard', 'ironguard', 'firebinder', 'orc', 'orccaster',
  'centaur', 'centaurcaster', 'centaurbrute', 'quilboar', 'earthcaller', 'tribal', 'witchdoctor', 'troll', 'trollaxe', 'trollhexer', 'foresttroll',
  'foresttrollaxe', 'foresttrollhexer', 'sandtroll', 'sandtrollhexer', 'icetroll', 'icetrollhexer', 'ogre', 'ogremage', 'tauren', 'taurencaster', 'naga',
  'dragonspawn', 'wyrmkin', 'scalebane', 'nightelf', 'satyr', 'satyrcaster', 'satyrrogue', 'chieftain', 'guard', 'drakonid', 'blackdrakonid', 'deathstalker', 'gravewarden', 'plaguebrewer', 'wanted', 'wantedguard']);
/** The bags a merchant sells, one after another, each adding its slots to the inventory (it starts at BAG.base). */
export const BAG = {
  base: 12, // (Steve 2026-12-18: the starting bag holds only 12, so there's reason to buy bigger; was 24)
  /** The bag you start with (its slots are `base`); each bought is bigger, as Steve wants them to grow: a small sack, a
   *  little bag, a satchel, a backpack (2026-12-18). */
  start: 'Small Sack',
  /** How many of the same grey go in one slot (Steve 2026-12-24). */
  stack: 64,
  /** Free slots at or under which the bag button's count turns orange (red when none: Steve 2026-12-18). */
  low: 3,
  bags: [
    { name: 'Linen Pouch', slots: 4, price: 1000, level: 1 },
    { name: 'Woollen Satchel', slots: 6, price: 4000, level: 14 },
    { name: "Traveller's Pack", slots: 8, price: 15000, level: 28 },
    { name: 'Silk Haversack', slots: 8, price: 40000, level: 42 },
  ],
};
/** Grey junk, by what dropped it: the first rule whose pattern matches the mob's type id; each piece a name
 *  and its icon (src/ui/gameIcons.ts, `j_*`). The last rule catches everyone else (people: bandits, cultists, pirates). */
export const JUNK: { match: RegExp; items: [string, string][] }[] = [
  { match: /gnometank|gnomestrider|gnomebot|shredder|harvest|sparkwright|radguard|gunner/, items: [['Bent Gear', 'j_gear'], ['Rusty Bolts', 'j_gear']] },
  { match: /imp|voidwalker|succubus|felguard|felhound|dreadlord|infernal|satyr/, items: [['Fel Ash', 'j_shard'], ['Chipped Horn', 'j_horn'], ['Smouldering Cinder', 'j_shard']] },
  { match: /whelp|drake|wyrm|drakonid|dragonspawn|scalebane|sailback/, items: [['Scorched Scale', 'j_scale'], ['Broken Talon', 'j_claw'], ['Charred Horn', 'j_horn']] },
  { match: /owl|eagle|vulture|roc$|harpy|gryphon|hippogryph|pterrordax|bat$|nightwing|birb|strider|moonkin|chimaera|windserpent|skycoil|faerie/, items: [['Bent Feather', 'j_feather'], ['Hollow Bone', 'j_bone'], ['Ruffled Plume', 'j_feather']] },
  { match: /spider|scorpid|silithid|scarab|wasp|cryptfiend|grub|borer|ravager|moth|netherray|nerubian|jormungar|fencreeper|armabee/, items: [['Cracked Chitin', 'j_chitin'], ['Severed Leg', 'j_claw'], ['Broken Stinger', 'j_chitin']] },
  { match: /crab|makrura|turtle|finback|jawbrute|tentacle/, items: [['Cracked Shell', 'j_shell'], ['Briny Claw', 'j_claw'], ['Slimy Shell', 'j_shell']] },
  { match: /raptor|rex|saurus|tops|crocolisk|basilisk|lizard|serpent|snake|frog|tarbeast/, items: [['Cracked Scale', 'j_scale'], ['Shed Skin', 'j_hide'], ['Dull Claw', 'j_claw']] },
  { match: /ooze|bogtyrant/, items: [['Murky Residue', 'j_slime'], ['Sticky Goo', 'j_slime']] },
  { match: /treant|lasher|thornhulk|prickling|mush|spore|dryad|bogbeast/, items: [['Withered Leaf', 'j_leaf'], ['Rotting Bark', 'j_leaf'], ['Squashed Mushroom', 'j_mushroom']] },
  { match: /elemental|golem|giant|earthen|rockcaller|earthcaller|rimefiend|redgale|snowling/, items: [['Dull Shard', 'j_shard'], ['Crumbled Stone', 'j_shard'], ['Cooled Ember', 'j_shard']] },
  { match: /skel|zombie|ghoul|ghost|wraith|banshee|apparition|lich|abom|necro|grave|deathstalker|drowned|geist|valkyr|vargul|kvaldir|mossflayer|mosscannibal|deadfurbolg|gargoyle|plague|minion|brute|chieftain|^archer$|^guard$/, items: [['Bone Fragments', 'j_bone'], ['Rotten Rag', 'j_cloth'], ['Cracked Skull', 'j_bone']] },
  { match: /threshadon|wyvern|wolf|helboar|clefthoof|talbuk|elekk|warpstalker|hydra|netherdrake|magnataur|wolvar|mammoth|rhino$|rhinocalf|shoveltusk|tuskcalf|worg|hyena|lion|tiger|panther|saber|bear|boar|fox|gorilla|silverback|yeti|kodo|bull|havenhorse|stag|zhevra|giraffe|thunderhoof|monkroose|furbolg|rat$|owlbeast|matriarch|tyrantking|hound/, items: [['Broken Fang', 'j_fang'], ['Ragged Pelt', 'j_hide'], ['Cracked Claw', 'j_claw'], ['Torn Hide', 'j_hide']] },
  { match: /./, items: [['Torn Cloth Scrap', 'j_cloth'], ['Tarnished Earring', 'j_trinket'], ['Cracked Vial', 'j_vial'], ['Frayed Rag', 'j_cloth']] },
];

/** The kind of material a mob leaves (professions.ts), by its family: beasts leather, folk cloth, stone, fire and machines ore,
 *  plants and the fey herbs, spirits, demons and dragons dust, the sea's folk fish. The first that fits. */
export const JUNK_KINDS: { match: RegExp; mat: 'ore' | 'leather' | 'cloth' | 'herb' | 'dust' | 'fish' }[] = [
  { match: /gnometank|gnomestrider|gnomebot|shredder|harvest|sparkwright|radguard|compactbot|mechagnome|arachnobot|bomberbot/, mat: 'ore' },
  { match: /imp$|impling|voidwalker|succubus|felguard|felhound|dreadlord|infernal|satyr|doomguard|beholder|orcspirit|shade$/, mat: 'dust' },
  { match: /whelp|drake|wyrm|drakonid|dragonspawn|scalebane|faerie/, mat: 'dust' },
  { match: /crab|makrura|turtle|murloc|naga|finback|jawbrute|tentacle|gorloc|tuskarr|threshadon|crocolisk|hydra|kvaldir|frenzy|shark|eel$|seal$/, mat: 'fish' },
  { match: /treant|lasher|thornhulk|prickling|mush|spore|dryad|bogbeast|ooze|bogtyrant|leafent|moonkin/, mat: 'herb' },
  { match: /elemental|golem|giant|earthen|rockcaller|earthcaller|rimefiend|redgale|snowling|trogg|kobold|constellation|titankeeper/, mat: 'ore' },
  { match: /ghost|wraith|banshee|apparition|lich|necro|geist|valkyr|spectral|phantom|skelmage|warlock|mage|cult|caster|oracle|hexer/, mat: 'dust' },
  { match: /spider|scorpid|silithid|scarab|wasp|cryptfiend|grub|borer|ravager|moth|netherray|nerubian|jormungar|fencreeper|armabee|serpent|snake|frog/, mat: 'herb' },
  { match: /owl|eagle|vulture|roc$|gryphon|hippogryph|pterrordax|bat$|nightwing|birb|strider|chimaera|windserpent|skycoil|raptor|rex|saurus|tops|basilisk|lizard|tarbeast|sailback|wyvern|wolf|helboar|clefthoof|talbuk|elekk|warpstalker|magnataur|mammoth|rhino|shoveltusk|tuskcalf|worg|hyena|lion|tiger|panther|saber|bear|boar|fox|gorilla|silverback|yeti|kodo|bull|havenhorse|stag|zhevra|giraffe|thunderhoof|monkroose|furbolg|rat$|matriarch|tyrantking|hound|centaur|quilboar/, mat: 'leather' },
  { match: /./, mat: 'cloth' },
];

/** New players' hints: how to move is said `first` s after the world shows, till you move; the next waits till `moved` s after that.
 *  The next thing to do is named once it's gone undone `wait` s (in a fight, `fight` s), `above` px over the frames
 *  (Steve 2026-12-24); why a press did nothing is said for `told` s, once, below level `veteran`; a player with a character of that level when hints came in is past them all.
 *  Auto-run is told of after `straight` s of running one way, give or take `sway` radians (Steve 2026-12-27). */
export const HINT = { first: 2, told: 4, straight: 5, sway: Math.PI / 6, moved: 4, wait: 4, fight: 1, above: 14, veteran: 10, sight: 14 };
/** Whether what one character finds (companions, rare mounts, which rare elites are slain) is every character's, and achievements ask for every
 *  class. Off for now (Steve 2026-12-26: "Scrap shared achievements and collectables for now"): each has only its own. */
export const SHARED = { on: false };
/** The big button pressed again within this many ms of being lifted: auto-run on or off, out of a fight (Steve 2026-12-19). A tap out of a fight waits this
 *  long before it's Charge, so a double tap never is (Steve 2026-12-27); in one it's Charge at once. */
export const DOUBLE_TAP = 240;
/** Auto-running with the big button the only stick (Steve 2026-12-20): a drag anywhere steers it and it keeps on; a quick
 *  flick (lifted within `flickMs` ms, `flickPx` px or more) stops it. */
export const AUTORUN = { flickMs: 220, flickPx: 70 };
/** The arrow keys (Settings → Movement: Arrows, Steve 2026-12-19: WoW's WASD on a phone): left and right turn him this
 *  fast (rad/s, WoW's 180°/s), and backing off goes at this share of his run (WoW: 4.5 of 7 yd/s). */
export const ARROWS = { turn: Math.PI, back: 0.65 };

/** The XP bar's light as XP comes in: held this long, then fading this long, in ms (Steve 2026-12-27: "by the time I look down it's gone"). */
export const XP_LIT = { hold: 3000, fade: 3000 };
/** "Auto saving" under the place name by the minimap: how long it shows after a save, in ms (the save itself is
 *  instant; this long so it's seen). */
export const SAVING = { shown: 1800 };
