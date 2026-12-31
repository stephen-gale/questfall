import { WAKING, risenGear } from '../engine/risen';
import { DEFENCE, PLAYER, PROFESSIONS, ABILITIES, BAG, CLASS_ABILITIES, TRAINED, DEMON_IDS, demonLevel, MOUNT_LEVEL, MONEY, TWIN, XP_SCALE, LEVEL_CURVE, rankLevels, ranksAt, type AbilityId, type PetFamily, type RageAbility } from '../engine/tuning';
// The character, kept between runs in the browser: level and XP, talents, gear worn and the bag (items go in as
// they're picked up).
import { CLASS_STAT_FX, PRIMARY, levelFx, levelScale, QUIVER_LEVEL, STYLES_OF, isRanged, styleLevel, ARMOUR_SLOTS, CLASSES, CLASS_NAMES, GEAR_SLOTS, armourType, haveOf, heldOf, handsOf, kitOf, starterGear, slotsFor, upgradeItem, usable, sellPrice, toShot, setOf, setTier, epicItem, pieceKey, sharedOut, matching, SETS, type ClassId, type GearSlot, type Item, type SetTier, type ShotWith, type Stat, type Style } from '../engine/loot';
import { armOf } from '../engine/bossLoot';
import { MAX_LEVEL, onNewCurve, validTalents, type Build, type Talents } from '../engine/talents';
import type { Recent, State } from '../engine/types';
import { markSaved } from './cloud';
import { RACE_HOME, raceOf, shotOf, type RaceId, type Sex } from './races';
import type { ZoneKind } from '../engine/world';
import type { Loadouts } from './loadout';
import type { Look } from './groom';
import { COMPANION_WAS, type CompanionId } from '../engine/companions';
import { asRareMounts, foundOf, settleFinds, sharedFinds, together, type Found } from './sharedPool';
import { asWorks, bagMore, type Works } from '../engine/professions';
import { FIRST_MOUNT, classMay, wouldSell, classMount, isMount, ridingLevel, ridingPrice, mountDef, mountNow, mountPrice, type MountId } from '../engine/mounts';

const KEY = 'laststand-character';
/** How many items the inventory holds: BAG.base and every bag bought from a merchant (BAG.bags, in order). */
export const bagSize = (p: Profile) => BAG.base + BAG.bags.slice(0, p.bags ?? 0).reduce((t, b) => t + b.slots, 0) + bagMore(p.works);
/** The next bag a merchant has for you, if any. */
export const nextBag = (p: Profile) => BAG.bags[p.bags ?? 0];
/** The abilities this character's level allows that are still to be trained (MONEY.train), lowest first. */
export const toTrain = (p: Profile): AbilityId[] => TRAINED(p.cls).filter(id => ABILITIES[id].level > 1 && ABILITIES[id].level <= p.level && !p.trained?.includes(id)).sort((a, b) => ABILITIES[a].level - ABILITIES[b].level);
/** Whether a class has a move first learnt at this very level (one left untrained from before isn't new: Steve 2026-12-31). */
export const newAt = (cls: ClassId, level: number) => level > 1 && TRAINED(cls).some(id => ABILITIES[id].level === level);
/** What training an ability (rank 1) or one of its ranks costs, in copper: what a new ability of that rank's level does. */
export const trainPrice = (id: AbilityId, rank = 1) => MONEY.train(rankLevels(id)[rank - 1] ?? ABILITIES[id].level);
/** The rank of an ability held (0: not learnt yet; its rank 1 is learning it). */
export const rankOf = (p: Profile, id: AbilityId) => ABILITIES[id].level > 1 && !p.trained?.includes(id) ? 0 : p.ranks?.[id] ?? 1;
/** What the trainer has for this character now: each of its class's abilities' next rank its level allows (a new
 *  ability is its rank 1), lowest level first. */
export const trainable = (p: Profile) => TRAINED(p.cls).map(id => ({ id, rank: rankOf(p, id) + 1 }))
  .filter(r => (rankLevels(r.id)[r.rank - 1] ?? Infinity) <= p.level).sort((a, b) => rankLevels(a.id)[a.rank - 1] - rankLevels(b.id)[b.rank - 1]);
/** The fighting styles, the quiver's (or orb's) slot and the demons past the Imp a class buys at its trainer, each from
 *  its level (Steve 2026-12-21: "nothing auto acquired - it should be bought"), for what a new ability of that level costs. */
export const skillsFor = (cls: ClassId): { id: string; level: number }[] => [
  ...(isRanged(cls) ? [{ id: 'quiver', level: QUIVER_LEVEL }] : (STYLES_OF[cls] ?? []).filter(st => st !== 'shield').map(st => ({ id: st as string, level: styleLevel(cls, st) }))),
  ...(cls === 'warlock' ? DEMON_IDS.filter(f => demonLevel(f) > 1).map(f => ({ id: f as string, level: demonLevel(f) })) : []),
];
export const skillPrice = (level: number) => MONEY.train(level);
/** Those your level's up to and not yet bought, lowest first. */
export const skillsToBuy = (p: Profile) => skillsFor(p.cls).filter(k => k.level <= p.level && !p.skills?.includes(k.id)).sort((a, b) => a.level - b.level);
/** Buy one, if it's ready and affordable. */
export const buySkill = (p: Profile, id: string) => {
  const k = skillsToBuy(p).find(x => x.id === id);
  if (!k || !spend(p, skillPrice(k.level))) return false;
  p.skills = [...(p.skills ?? []), id];
  return true;
};
/** Train an ability's next rank (or learn it), if it's ready and affordable. */
export const trainNext = (p: Profile, id: AbilityId) => {
  const rank = rankOf(p, id) + 1, at = rankLevels(id)[rank - 1];
  if (at === undefined || at > p.level || !spend(p, trainPrice(id, rank))) return false;
  if (rank === 1) p.trained = [...(p.trained ?? []), id]; else p.ranks = { ...p.ranks, [id]: rank };
  return true;
};

export interface Profile {
  cls: ClassId; // Knight or Archer (characters from before classes are Knights)
  race?: RaceId; // how they look (src/ui/races.ts); none is Human (characters from before races)
  sex?: Sex; // man or woman; none: as their class's figure was before there was a choice (`bornAs`)
  look?: Look; // the skin, hair, face and horns chosen (groom.ts); none: as their figure was modelled (characters from before 2026-12-29)
  level: number; xp: number; talents: Talents;
  worn: Partial<Record<GearSlot, Item>>; bag: Item[]; nextItem: number;
  runLevel?: number; bestRun?: number; // (no longer used)
  rageAbility?: RageAbility; // which rage ability sits in the fourth slot (Whirlwind, the only one for now)
  trainerCard?: boolean; // the card saying abilities are learnt at the class's trainer has been shown (level 2)
  tree1?: boolean; // its talents are of its class's one tree (2026-12-26)
  talentCard?: boolean; // the card explaining talents has been shown (with the first talent point, at level 10)
  hints?: string[]; // buildings used once, so no longer glowing ('wardrobe': the blacksmith, with a set look to show), their city once seen ('city'), and hints said once ('move', 'board', 'map', 'cool', 'short', 'run')
  stoneLast?: string; // the last dungeon or raid gone into there (Step.id): it opens on it
  loreSeen?: string[]; // what could be read when the Lore Library was last looked in: it lights up for more
  stoneOpen?: number; // how much of the road was open when the Meeting Stone was last looked at: it glows for more
  questNudged?: boolean; // the reminder to take a quest has been shown (walking out of a settlement with none taken)
  setCard?: boolean; // the card explaining set bonuses and transmog has been shown (with the first piece of a class set)
  upgrade?: boolean; // an item better than what's worn has gone in the bag since the Character screen was last open (the dot)
  fresh?: number[]; // items put on by themselves (into an empty slot) since the Character screen was last open: a dot on each, and on the portrait
  style?: Style; // the fighting style last used (a run starts in it if its weapons are still worn)
  name?: string; // the character's name (chosen when made; editable by the pencil on the character select)
  title?: string; // the title worn: its achievement's id (titles.ts)
  recent?: Recent; // the zones flown to and quests taken lately, most recent first (quest offers lean away from them)
  pet?: PetFamily | null; // the Hunter's tamed beast (from level 10; tamed at the stable master by the archery range)
  petLook?: string | null; // which beast it looks like (petLooks.ts; none: its family's plainest)
  looks?: string[]; // transmog: the class sets' armour looks collected (`slot:tN`, lookKey), kept for good even once the item's sold
  mog?: Partial<Record<GearSlot, SetTier>>; // transmog: the class set (its tier) whose look is shown in each armour slot over what's worn
  townSeed?: number; // their town's seed (kept from run to run till "Go to new town"; none yet: one's made at the first run)
  city?: string; // their city's name (learnt on setting out from it): where the character select says they are with no run to go back to
  gold?: number; // money, in copper (MONEY): from selling at merchants and from quests
  leaveTrash?: boolean; // Auto loot junk turned off (the inventory's tick): greys are left behind (the key keeps its old word, for the saves that have it)
  bags?: number; // how many of BAG.bags have been bought (each adds its slots)
  xpCurve?: number; // the LEVEL_CURVE its XP was earned on (none: before levels took twice as long, 2026-12-30)
  xpScale?: number; // the XP_SCALE its XP was saved at (none: 1, before XP was shown ten times bigger, 2026-12-20)
  dots4?: boolean; // saved in the hour the opening moves came sooner (2026-12-23): put right on loading
  slots8?: boolean; // gear with bracers and belts (2026-12-24: a character from before was given its own, `withWrists`)
  asleep?: true; // a Death Knight not yet played: they wake under their hill (risen.ts)
  cap60?: boolean; // levels on the 60 scale (2026-12-17: a character from before had its level and its gear's moved, `to60`)
  ranks?: Partial<Record<AbilityId, number>>; // the rank of each trained ability (none listed: rank 1; characters from before ranks: every rank their level allowed)
  trained?: AbilityId[]; // abilities trained at the class's trainer (characters from before: every one their level allowed)
  skills?: string[]; // fighting styles, the quiver's (or orb's) slot and demons bought at the trainer (`skillsFor`; Steve 2026-12-21)
  loadouts?: Loadouts; // which skills are on the buttons (src/ui/loadout.ts; none: the first learnt)
  seenSkills?: AbilityId[]; // learnt with every button taken, and offered a place since
  found?: Found; // the companions and rare mounts this character found itself (sharedPool.ts)
  pets?: CompanionId[]; // the companions collected (by any character while they're shared, SHARED: here, as they were when this one was last played)
  petOut?: CompanionId | null; // the one following you
  rides?: boolean; // riding bought from the trainer (characters already at MOUNT_LEVEL before: theirs already)
  swiftRides?: boolean; // Journeyman Riding bought: swift mounts may be
  mounts?: MountId[]; // the mounts it bought, and those found (by any character while they're shared; src/engine/mounts.ts, sharedPool.ts)
  mount?: MountId; // the one ridden
  works?: Works; // what professions have made for it (none while they're off: PROFESSIONS)
}

/** The longest a name may be. */
export const NAME_MAX = 16;
/** A name as typed, tidied: trimmed, spaces squeezed, at most NAME_MAX letters. */
export const cleanName = (s: string) => s.replace(/\s+/g, ' ').trim().slice(0, NAME_MAX);
/** What a character's called (one from before names: their class). */
export const nameOf = (p: { name?: string | null; cls: ClassId }) => p.name?.trim() || CLASS_NAMES[p.cls] || 'Warrior';

/** A level on the old 30 scale on the new 60 one (as strong: `pace` in tuning.ts). */
export const to60 = (level: number) => Math.min(60, Math.ceil(1 + (level - 1) * 59 / 29));
/** A Death Knight made while they woke at 55, and never played (till 2026-12-30): as they'd have been, in their city, the Enclave long outgrown. */
const raisedAt55 = (): Profile => ({ ...fresh('dreadknight'), worn: risenGear(), nextItem: 20, gold: WAKING.gold, skills: skillsFor('dreadknight').map(k => k.id), style: 'two' });
const fresh = (cls: ClassId = 'knight', shot?: ShotWith): Profile => ({ cls, cap60: true, slots8: true, tree1: true, xpScale: XP_SCALE, xpCurve: LEVEL_CURVE, level: 1, xp: 0, talents: {}, ranks: {}, worn: starterGear(cls, shot), bag: [], nextItem: 3 }); // (a poor sword and shield, or dagger and bow)

export function loadProfile(): Profile {
  settleFinds();
  let json: string | null = null;
  try { json = localStorage.getItem(KEY); } catch { /* storage unavailable */ }
  return parseProfile(json, sharedFinds());
}
/** A character as stored (this one's, or one waiting in the roster: the character select shows them all), with what it
 *  shares of the others' (`shared`; none: only its own). */
export function parseProfile(json: string | null, shared?: Found): Profile {
  try {
    // (Slice and Dice took Rupture's place, 2026-12-27: whoever had trained it, or had it on a button, has that.)
    const stored = JSON.parse((json ?? '{}').replaceAll('"rupture"', '"sliceanddice"')) as Partial<Profile>, cls: ClassId = CLASSES.includes(stored.cls as ClassId) ? stored.cls as ClassId : 'knight';
    const old = cls === 'dreadknight' && !!stored.asleep && (stored.level ?? 1) >= WAKING.was;
    const p = { ...(old ? raisedAt55() : fresh(cls, shotOf(stored))), ...stored, cls } as Profile; if (old) delete p.asleep; // (a new character is stored as just its class: roster.ts)
    // The level cap went from 30 to 60 (Steve 2026-12-17, WoW's zone levels): a character from before keeps its strength,
    // its level and its gear's moved onto the new scale (30 is 60), its XP into the new level from nothing.
    if (!stored.cap60) {
      if (stored.level && stored.level > 1) { p.level = to60(stored.level); p.xp = 0; }
      for (const it of [...Object.values((stored.worn ?? {}) as Record<string, { level?: number }>), ...((stored.bag ?? []) as { level?: number }[])]) if (it && typeof it.level === 'number') it.level = to60(it.level);
      p.cap60 = true;
    }
    if ((stored.xpScale ?? 1) !== XP_SCALE) { p.xp = Math.round((p.xp ?? 0) * XP_SCALE / (stored.xpScale ?? 1)); p.xpScale = XP_SCALE; } // (as far into its level as before)
    p.level = Math.max(1, Math.min(MAX_LEVEL, p.level));
    if (stored.xpCurve !== LEVEL_CURVE) { p.xp = onNewCurve(p.level, p.xp ?? 0); p.xpCurve = LEVEL_CURVE; }
    if (!stored.tree1) { p.talents = {}; p.tree1 = true; } // (one tree for each class, 2026-12-26: the points spent in the ones before to spend again)
    p.talents = validTalents(p.talents, p.level, p.cls);
    // Money (2026-12-17): characters from before keep every ability their level had given them, and riding if they had it.
    p.trained ??= (CLASS_ABILITIES[p.cls] as AbilityId[]).filter(id => ABILITIES[id].level <= p.level);
    p.trained = [...new Set(p.trained)];
    const early = p.rides === undefined || !p.mounts; p.rides ??= p.level >= MOUNT_LEVEL; // (`early`: from before mounts were chosen)
    // Mounts (2026-12-23): whoever could ride before has the Brown Horse.
    if (p.mount) p.mount = mountNow(p.mount) as MountId;
    p.found = foundOf(stored); const all = shared ? together(p.found, shared) : p.found;
    p.mounts = [...new Set([...(p.mounts ?? []).map(mountNow).filter(isMount).filter(id => !mountDef(id).from), ...all.mounts])].filter(id => classMay(p as Profile, id)); /* (one of the other side's, bought or found before 2026-12-28, is kept) */ if (early && p.rides && !p.mounts.length) p.mounts = [FIRST_MOUNT];
    // Some classes learn riding and a mount together (Steve 2026-12-24): whoever had paid for the riding before has the mount.
    for (const swift of [false, true]) { const own = classMount(p as Profile, swift); if (own && (swift ? p.rides && p.swiftRides : p.rides) && !p.mounts.includes(own)) p.mounts.push(own); if (own && p.mounts.includes(own) && isMount(p.mount) && !p.mounts.includes(p.mount) && !!mountDef(p.mount).swift === swift) p.mount = own; } // (a Blood Elf Paladin rode the Humans' till 2026-12-28)
    if (!p.mount || !p.mounts.includes(p.mount) || !canRide(p as Profile, p.mount)) p.mount = p.mounts.find(id => canRide(p as Profile, id));
    // Ranks (2026-12-18): characters from before have every rank of what they'd trained that their level allows.
    p.ranks ??= Object.fromEntries(p.trained.map(id => [id, ranksAt(id, p.level)]));
    // For an hour on 2026-12-23 the second move was free from level 1 and the damage over time came at 2, its second rank at
    // 4 (`dots4`): whoever played then keeps the second move, and that rank goes back to the one its level gives.
    if (stored.dots4) {
      for (const id of CLASS_ABILITIES[p.cls] as AbilityId[]) {
        const base = TWIN[id] ?? id;
        if ((base === 'heroic' || base === 'arcane') && !p.trained.includes(id)) p.trained.push(id);
        if ((base === 'rend' || base === 'sting') && p.ranks[id]) p.ranks[id] = Math.max(1, p.ranks[id]! - 1);
      }
      delete p.dots4;
    }
    p.pets = [...all.pets]; p.petOut &&= COMPANION_WAS[p.petOut] ?? p.petOut; // (the first line-up's names)
    if (p.petOut && !p.pets.includes(p.petOut)) p.petOut = null;
    p.gold = Math.max(0, Math.floor(p.gold ?? 0)); p.bags = Math.max(0, Math.min(BAG.bags.length, p.bags ?? 0));
    // Gear from before plate: the weapon slot is the main hand, and every item in today's terms.
    const worn = p.worn as Record<string, unknown>, out: Profile['worn'] = {};
    for (const [k, v] of Object.entries(worn)) { const it = upgradeItem(v as Record<string, unknown>); const slot = (k === 'weapon' ? 'main' : k) as GearSlot; if (it && GEAR_SLOTS.includes(slot) && slotsFor(it.kind).includes(slot)) out[slot] = it; }
    // A weapon in the off hand of a class that doesn't dual wield (the Paladin, the Druid) goes back into the bag.
    const off: Item[] = [];
    for (const [k, it] of Object.entries(out)) if (it && !handsOf(p.cls, it.kind, 99).includes(k as GearSlot)) { delete out[k as GearSlot]; off.push(it); }
    p.worn = out;
    p.bag = [...p.bag.map(v => upgradeItem(v as unknown as Record<string, unknown>)).filter((x): x is Item => !!x), ...off].reduce<Item[]>((bag, it) => { if (!stackUp(bag, it)) bag.push(it); return bag; }, []); // (greys from before stacks: stacked)
    if (p.looks?.some(k => !/:t\d+$/.test(k))) { p.looks = p.looks.filter(k => /:t\d+$/.test(k)); delete p.mog; } // (from when any armour's look could be worn: a class of gear's, not a set's)
    if (p.works) p.works = asWorks(p.works, p.cls);
    if (!stored.slots8) withWrists(p);
    if (p.cls === 'archer') { // (each race its own weapon, 2026-12-26: an ordinary one from before turned into theirs, as good; a boss's own stays)
      const mine = (it: Item) => toShot(it, shotOf(p), i => !!armOf(i));
      if (p.worn.ranged) p.worn.ranged = mine(p.worn.ranged); p.bag = p.bag.map(mine);
    }
    for (const it of [...Object.values(p.worn), ...p.bag]) if (it) learnLook(p, it);
    return p;
  } catch { return fresh(); }
}

/** Bracers and belts (2026-12-24): a character from before had their armour and points in its other six pieces. Those are shared
 *  out as they are now, bracers to match its gloves and a belt to match its boots make up the rest, and a set it had found
 *  all of is still whole. */
function withWrists(p: Profile) {
  for (const [sl, it] of Object.entries(p.worn)) p.worn[sl as GearSlot] = sharedOut(it);
  p.bag = p.bag.map(sharedOut);
  const w = p.worn;
  let id = Math.max(p.nextItem, ...[...Object.values(w), ...p.bag].map(i => i.id + 1));
  const like = { wrists: w.hands ?? w.chest ?? w.legs ?? w.feet, waist: w.feet ?? w.legs ?? w.chest ?? w.hands };
  for (const sl of ['wrists', 'waist'] as const) if (!w[sl] && like[sl] && ARMOUR_SLOTS.includes(like[sl].kind as GearSlot)) w[sl] = matching(like[sl], sl, id++, p.cls);
  p.nextItem = id;
  const had = ARMOUR_SLOTS.filter(sl => sl !== 'wrists' && sl !== 'waist'), looks = p.looks ??= [];
  SETS.forEach((_, t) => { if (had.every(sl => hasLook(p, sl, t as SetTier))) for (const sl of ['wrists', 'waist'] as const) if (!hasLook(p, sl, t as SetTier)) looks.push(lookKey(sl, t as SetTier)); });
  if (p.mog) { p.mog.wrists ??= p.mog.hands; p.mog.waist ??= p.mog.chest; }
  p.slots8 = true;
}

export function saveProfile(p: Profile) {
  try { localStorage.setItem(KEY, JSON.stringify(p)); markSaved(true); } catch { /* storage unavailable */ }
}

/** Something new to see in the bag (the dot on the bag): a better item gone in, or one taken off for something new. */
export const bagNews = (p: Profile) => !!p.upgrade || !!p.fresh?.some(id => p.bag.some(i => i.id === id));
/** Something gone on by itself (the dot on the portrait: Steve 2026-12-21, it's seen on the Character screen, not in the bag). */
export const wornNews = (p: Profile) => !!p.fresh?.some(id => Object.values(p.worn).some(i => i?.id === id));

export const worn = (p: Profile) => GEAR_SLOTS.map(s => p.worn[s]).filter((x): x is Item => !!x);

/** Where a character with no world of their own yet sets out from: a new one in their race's starting zone, at its settlement (Steve
 *  2026-12-26: "not their city"), a Death Knight where they wake; anyone further on, in their city. */
export const startsIn = (p: Pick<Profile, 'level' | 'race' | 'asleep'>): ZoneKind => (p.asleep ? WAKING.zone : p.level === 1 ? RACE_HOME[raceOf(p)] : 'town');

/** What the character takes into a run. */
export const buildOf = (p: Profile): Build => ({ bounty: true, ...(p.asleep ? { risen: true } : {}), cls: p.cls, ...(p.cls === 'archer' ? { shot: shotOf(p) } : {}), level: p.level, xp: p.xp, rageAbility: p.rageAbility, talents: p.talents, kit: kitOf(p.worn, p.cls, p.level, p.skills ?? []), style: p.style, recent: p.recent, pet: p.pet ?? null, petLook: p.petLook ?? null, trained: p.trained, ranks: p.ranks, rides: mounted(p), mount: p.mount, pets: [...(p.pets ?? [])], mounts: [...(p.mounts ?? [])], skills: [...(p.skills ?? [])], looks: [...(p.looks ?? [])], have: haveOf([...Object.values(p.worn), ...p.bag], p.cls ?? 'knight'), held: heldOf([...Object.values(p.worn), ...p.bag]), ...(PROFESSIONS.on && p.works ? { works: structuredClone(p.works) } : {}) }); // (newGame keeps it to the abilities you can use)

/** A grey put on a stack of the same with room for it (BAG.stack); false if there's none. */
function stackUp(bag: Item[], it: Item): boolean {
  const n = it.count ?? 1, on = it.kind === 'junk' ? bag.find(i => i.kind === 'junk' && i.name === it.name && (i.count ?? 1) + n <= BAG.stack) : undefined;
  if (!on) return false;
  on.count = (on.count ?? 1) + n; on.value = sellPrice(on) + sellPrice(it);
  return true;
}
/** The greys another of which needs no room in the bag (Input.stacks). */
export const openStacks = (p: Profile) => p.bag.filter(i => i.kind === 'junk' && (i.count ?? 1) < BAG.stack).map(i => i.name);

/** An item picked up (straight away, mid-run): armour, a shield, a two-handed or a ranged weapon goes on if its slot is
 *  empty and the class can use it; a one-handed weapon never does (main hand or off hand is yours to choose), so it,
 *  and anything else, goes into the bag; with the bag full it's lost. */
export function addItem(p: Profile, it: Item): 'worn' | 'bag' | 'lost' {
  const item = { ...it, id: p.nextItem++ };
  learnLook(p, item); // (its look collected for good, whatever becomes of it)
  let where: 'worn' | 'bag' | 'lost' = 'lost';
  const empty = item.kind === 'one' || !usable(p.cls, item, p.level, p.skills ?? []) ? undefined : slotsFor(item.kind).find(sl => !p.worn[sl]);
  if (empty) { p.worn[empty] = item; where = 'worn'; p.fresh = [...(p.fresh ?? []), item.id]; }
  else if (stackUp(p.bag, item)) where = 'bag';
  else if (p.bag.length < bagSize(p)) { p.bag.push(item); where = 'bag'; if (compare(p, item) === 'up') p.upgrade = true; }
  saveProfile(p);
  return where;
}

/** After a run (finished, died or quit): keep the level and XP, and note a completed run level. */
export function absorb(p: Profile, s: State) {
  p.level = s.level; p.xp = s.xp;
  saveProfile(p);
}

/** Wear an item from the bag (a one-handed weapon in the hand given, else the main hand); what was worn goes into its
 *  place in the bag. */
export function equip(p: Profile, id: number, slot?: GearSlot) {
  const k = p.bag.findIndex(i => i.id === id);
  if (k < 0) return;
  const item = p.bag[k];
  if (!usable(p.cls, item, p.level, p.skills ?? [])) return; // (the other class's, or one not yet for its level: it can't go on)
  const hands = handsOf(p.cls, item.kind, p.level, p.skills ?? []), sl = slot && hands.includes(slot) ? slot : hands[0], old = p.worn[sl];
  p.worn[sl] = item;
  if (old) p.bag[k] = old; else p.bag.splice(k, 1);
  saveProfile(p);
}

export function discard(p: Profile, id: number) {
  p.bag = p.bag.filter(i => i.id !== id);
  saveProfile(p);
}

/** What an item would replace: what's worn in its slot (for a one-handed weapon, the lower of the two hands, or an empty
 *  one). */
export const against = (p: Profile, it: Item): Item | undefined => {
  const ws = handsOf(p.cls, it.kind, p.level, p.skills ?? []).map(sl => p.worn[sl]);
  return ws.some(w => !w) ? undefined : ws.reduce((a, b) => (gain(p, it, b!) > gain(p, it, a!) ? b : a));
};
/** How much an attribute point is worth to each class: its main attribute the most (the
 *  Knight's Strength, the Archer's Agility), then Stamina, then a Knight's or Paladin's Agility (crit and dodge), then
 *  Spirit. An attribute that isn't the class's counts for nothing (a caster's Agility, an Archer's, Rogue's or Druid's
 *  Strength: Steve 2026-12-23, "for a warlock 1 int is better than any amount of agility"). */
export const STAT_WORTH: Record<ClassId, Record<Stat, number>> = {
  knight: { str: 1, sta: 0.5, agi: 0.3, spi: 0.25, int: 0 },
  archer: { agi: 1, sta: 0.5, str: 0, spi: 0.25, int: 0 },
  mage: { int: 1, sta: 0.5, agi: 0, spi: 0.25, str: 0 },
  rogue: { agi: 1, sta: 0.5, str: 0, spi: 0.25, int: 0 },
  priest: { int: 1, sta: 0.5, agi: 0, spi: 0.25, str: 0 },
  warlock: { int: 1, sta: 0.5, agi: 0, spi: 0.25, str: 0 },
  shaman: { int: 1, sta: 0.5, agi: 0, spi: 0.25, str: 0 },
  paladin: { str: 1, sta: 0.5, agi: 0.3, spi: 0.25, int: 0 },
  druid: { agi: 1, sta: 0.5, str: 0, spi: 0.25, int: 0 },
  dreadknight: { str: 1, sta: 0.5, agi: 0.3, spi: 0.25, int: 0 },
};
/** What an item's attributes are worth to a class, weighted. */
export const worth = (cls: ClassId, it: Item) => (Object.entries(it.stats) as [Stat, number][]).reduce((t, [k, v]) => t + STAT_WORTH[cls][k] * v, 0);
/** What one item's armour (or a weapon's damage) is worth over another's, in points of the main attribute, read off the
 *  numbers you see, so a higher item level that rounds to the same armour counts for nothing (Steve 2026-12-18: a
 *  breastplate one level up with the same 10 Armour and a point less Spirit showed a green arrow). Each by what it really
 *  does (Steve 2026-12-30: a Rogue's boots with 7 more Agility and 1 less Armour showed as worse; on leather and cloth a
 *  point of Armour had counted as 5 levels or more, and a weapon's level as 1 point when it's 1.5 to 3): armour as the
 *  Stamina that would keep you up as long, damage as the points that would have you hit as hard, by your level and what
 *  you wear (weaponFactor, `out`: talents.ts). With two weapons out each is half of it. Quivers and orbs have neither. */
export const baseGap = (p: Pick<Profile, 'cls' | 'level' | 'worn' | 'style'>, it: Item, w: Item) => {
  const { cls, level } = p, by = levelFx(level, cls), fx = CLASS_STAT_FX[cls], main = PRIMARY[cls];
  if (it.damage && w.damage) {
    const dual = it.kind === 'one' && STYLES_OF[cls]?.includes('dual') && p.worn.main && p.worn.off && (cls === 'rogue' || p.style === 'dual');
    const other = dual ? (w === p.worn.off ? p.worn.main : p.worn.off)!.damage ?? 0 : 0, held = worn(p as Profile).reduce((t, i) => t + (i.stats[main] ?? 0), 0);
    const point = fx[main].damage! / (1 + (by.damage ?? 0) + held * fx[main].damage!) + (fx[main].crit ?? 0); // (the share more you deal for a point)
    return Math.log((it.damage + other) / (w.damage + other)) / 2 / point;
  }
  const saved = (PLAYER.hp + (by.hp ?? 0)) / (DEFENCE.armourK * levelScale(level)); // (health a point of armour is as good as: defence, talents.ts)
  return ((it.armour ?? 0) - (w.armour ?? 0)) * saved / fx.sta.hp! * STAT_WORTH[cls].sta;
};
/** What you'd gain by an item in place of another, in points of your main attribute. */
const gain = (p: Profile, it: Item, w: Item) => worth(p.cls, it) - worth(p.cls, w) + baseGap(p, it, w);
/** How an item in the bag compares with what's worn in its slot (by worth, so a Knight's Strength counts for more than
 *  Agility, and the other way round for an Archer): up, down or the same (or no: the other class's, which can't be
 *  worn). */
export const compare = (p: Profile, it: Item): 'up' | 'down' | 'same' | 'no' => {
  if (it.kind === 'junk') return 'same'; // (grey junk: for selling, no arrow)
  if (!usable(p.cls, it, p.level, p.skills ?? [])) return 'no';
  const w = against(p, it);
  if (!w) return 'up';
  const d = gain(p, it, w);
  return d > 0.05 ? 'up' : d < -0.05 ? 'down' : 'same';
};

/** Sell an item from the bag to a merchant: its price (sellPrice) into your money. Returns what it fetched. */
export function sell(p: Profile, id: number): number {
  const it = p.bag.find(i => i.id === id);
  if (!it) return 0;
  const c = sellPrice(it);
  p.bag = p.bag.filter(i => i !== it); p.gold = (p.gold ?? 0) + c;
  saveProfile(p);
  return c;
}
/** Junk (Steve, 2026-12-20): everything in the bag that isn't an upgrade (greys, what you can't use, no better than what's worn), but never a piece of
 *  your class's sets while you've none of a higher one in its place: enough of them change your skills. */
export const junkOf = (p: Profile) => p.bag.filter(it => compare(p, it) !== 'up' && !(setOf(it) === p.cls && ![...p.bag, ...Object.values(p.worn)].some(x => x && x.kind === it.kind && setOf(x) === p.cls && setTier(x)! > setTier(it)!)));
/** Sell junk: sell everything in the bag but the upgrades. Returns what it all fetched. */
export function sellJunk(p: Profile): number {
  const junk = junkOf(p), c = junk.reduce((t, it) => t + sellPrice(it), 0);
  if (!junk.length) return 0;
  p.bag = p.bag.filter(it => !junk.includes(it)); p.gold = (p.gold ?? 0) + c;
  saveProfile(p);
  return c;
}
/** Spend money, if there's enough. */
export function spend(p: Profile, c: number): boolean {
  if ((p.gold ?? 0) < c) return false;
  p.gold = (p.gold ?? 0) - c; saveProfile(p);
  return true;
}



const found = (p: Profile) => (p.found ??= { pets: [], mounts: [] });
/** The companions and mounts that are this character's own doing: found, bought or taught. */
export const ownPets = (p: Profile): CompanionId[] => found(p).pets;
export const ownMounts = (p: Profile): MountId[] => (p.mounts ?? []).filter(id => !asRareMounts([id]).length || found(p).mounts.includes(id));
/** A companion found; out with you at once if none is. False if you had it. */
export function addCompanion(p: Profile, id: CompanionId): boolean {
  if (p.pets?.includes(id)) return false;
  p.pets = [...(p.pets ?? []), id]; found(p).pets.push(id); p.petOut ||= id; saveProfile(p);
  return true;
}

/** Whether you've both the riding and something to ride. */
export const mounted = (p: Profile) => !!p.rides && !!p.mount;
/** Whether your level's up to a riding you haven't (Journeyman's only after Apprentice's). */
export const canLearnRiding = (p: Profile, swift = false) => p.level >= ridingLevel(swift) && (swift ? !!p.rides && !p.swiftRides : !p.rides);
/** Whether the trainer has an ability, a rank of one or riding that your level's up to and you can afford. */
export const canTrain = (p: Profile) => {
  const gold = p.gold ?? 0;
  return [false, true].some(swift => canLearnRiding(p, swift) && gold >= ridingPrice(p, swift))
    || trainable(p).some(r => gold >= trainPrice(r.id, r.rank)) || skillsToBuy(p).some(k => gold >= skillPrice(k.level));
};
/** Riding, learnt from the trainer: Apprentice's, then Journeyman's, for the swift mounts. The mounts themselves are the market's (Steve 2026-12-23, as WoW),
 *  but a class's own come with it (`classMount`), ridden from now on. */
export function buyRiding(p: Profile, swift = false): boolean {
  if (!canLearnRiding(p, swift) || !spend(p, ridingPrice(p, swift))) return false;
  if (swift) p.swiftRides = true; else { p.rides = true; p.mounts ??= []; }
  const own = classMount(p, swift);
  if (own) { p.mounts = [...new Set([...(p.mounts ?? []), own])]; p.mount = own; }
  p.mount ??= p.mounts?.find(id => canRide(p, id)); // (one found before you could ride it)
  saveProfile(p); return true;
}
/** Whether you've the riding a mount needs. */
export const canRide = (p: Profile, id: MountId) => mountDef(id).swift ? !!p.rides && !!p.swiftRides : !!p.rides;
/** A rare mount found; ridden from now on if you can and had none. False if you had it. */
export function addMount(p: Profile, id: MountId): boolean {
  if (p.mounts?.includes(id)) return false;
  p.mounts = [...(p.mounts ?? []), id]; found(p).mounts.push(id); if (canRide(p, id)) p.mount ??= id; saveProfile(p); return true;
}
/** Buy a mount at the market, if you've the standing for it: you're on it from now on. */
export function buyMount(p: Profile, id: MountId, recent: Pick<Recent, 'reps'> | undefined = p.recent): boolean {
  if (p.mounts?.includes(id) || !wouldSell(p, id, recent) || !canRide(p, id) || !spend(p, mountPrice(id))) return false;
  p.mounts = [...(p.mounts ?? []), id]; p.mount = id; saveProfile(p); return true;
}

// Transmog (Steve, 2026-12-15; only class sets' pieces since 2026-12-23): the look of every armour piece of your class's
// sets you pick up is collected for good, even if the item is sold; at the city's blacksmith you can show any collected
// look of a slot over what's worn there.
/** A look's key: the slot and the tier of the set it's from (SETS). */
export const lookKey: (slot: GearSlot, tier: SetTier) => string = pieceKey;
/** Collect an item's look, if it's armour of one of your class's sets. */
export function learnLook(p: Profile, it: Item) {
  const tier = setTier(it);
  if (tier === undefined || setOf(it) !== p.cls || !ARMOUR_SLOTS.includes(it.kind as GearSlot)) return false;
  const k = lookKey(it.kind as GearSlot, tier);
  if ((p.looks ??= []).includes(k)) return false;
  p.looks.push(k); return true;
}
/** Whether a slot's look from a set (by tier) is collected. */
export const hasLook = (p: Profile, slot: GearSlot, tier: SetTier) => !!p.looks?.includes(lookKey(slot, tier));
/** What's worn as it's shown: each armour slot with a look picked shows that set's piece (as WoW, only over something worn). */
export function shownWorn(p: Profile): Profile['worn'] {
  const out = { ...p.worn };
  for (const sl of ARMOUR_SLOTS) {
    const it = out[sl], tier = p.mog?.[sl];
    if (it && tier !== undefined && armourType(it) && hasLook(p, sl, tier)) out[sl] = epicItem(p.cls, sl as Item['kind'], it.id, tier);
  }
  return out;
}
