// Mounts (Steve's backlog, 2026-12-21: "Level 60 epic mount: 100% speed, better-looking model, expensive (like WoW's epic
// riding)" and "More mount colours and mount types to choose from"; built 2026-12-23). Kinds of beast (and machine; which there are:
// src/engine/mountList.ts), each in several coats: the ordinary ones once you've Apprentice Riding, the swift ones, in their own fine tack, once you've
// Journeyman Riding. Bought at a city's market, some for a standing (the rare ones found on the
// right enemy at level 60), yours for good; you ride the one picked under Collections. Their looks are in
// src/ui/mounts.ts. The flying ones run (Steve 2026-12-28).
import { MOUNTS, RARE_MOUNT, type MountDef, type MountKind } from './mountList';
import { MOUNT, MONEY, MOUNT_LEVEL, REPUTATION, SWIFT_LEVEL, type EnemyType } from './tuning';
import type { ClassId } from './loot';
import type { ZoneKind } from './world';
import { rand } from './rng';
import { homeSide, type City, type Faction } from './sides';
import { EXALTED, repOf, standingWith, type Era, type RepId, type Standing } from './reputation';
import type { Recent } from './types';

export { MOUNTS, RARE_MOUNT, type MountDef, type MountFrom, type MountKind } from './mountList';
export type MountId = keyof typeof MOUNTS;
export const MOUNT_IDS = Object.keys(MOUNTS) as MountId[];
export const KIND_ORDER: MountKind[] = ['horse', 'ram', 'sabre', 'strider', 'wolf', 'raptor', 'charger', 'fel', 'bones', 'kodo', 'hawkstrider', 'elekk', 'tank',
  'dreadhorse', 'invincible', 'celestial', 'zhevra', 'talbuk', 'mammoth', 'bear', 'warbear', 'rhino', 'ravenlord', 'rooster', 'turtle', 'gryphon', 'wyvern', 'hippogryph', 'dragonhawk', 'netherray',
  'netherdrake', 'drake', 'protodrake', 'frostwyrm', 'scourgegryphon', 'alar', 'bike', 'copter', 'rocket', 'shark', 'carpet', 'broom', 'mimiron'];
/** The classes whose trainer teaches riding and a mount of their own together, ordinary then swift, as WoW's (Steve
 *  2026-12-24), for what any ability of that level costs; a Death Knight has only a swift one, a Blood Elf Paladin their people's own two. */
const CLASS_MOUNTS: Partial<Record<ClassId, readonly [MountId | undefined, MountId]>> = { paladin: ['warhorse', 'charger'], warlock: ['felsteed', 'dreadsteed'], dreadknight: [undefined, 'acherus'] };
const THALASSIAN: readonly [MountId, MountId] = ['thalassianwarhorse', 'thalassiancharger'];
/** Whose mounts they are: a class, and the race that changes which. */
export interface Rider { cls?: ClassId; race?: string | null }
const ownOf = ({ cls, race }: Rider) => cls === 'paladin' && race === 'bloodelf' ? THALASSIAN : cls && CLASS_MOUNTS[cls];
export const classMount = (who: Rider, swift = false): MountId | undefined => ownOf(who)?.[swift ? 1 : 0];
/** Whether it's one of the class's own, taught rather than found. */
export const isClassMount = (who: Rider, id: MountId) => !!ownOf(who)?.includes(id);
/** Every mount that's a class's own (Steve 2026-12-28: "Class mounts should be reserved for that class"): those taught, which nothing leaves and no market sells, and WoW's two others kept for one class: one sold, one found. */
const TAUGHT = new Set<MountId>([...Object.values(CLASS_MOUNTS).flat(), ...THALASSIAN].filter(id => id !== undefined));
const KEPT: Partial<Record<MountId, ClassId>> = { wingedsteed: 'dreadknight', argentcharger: 'paladin' };
/** Whether it isn't another class's. */
export const classMay = (who: Rider, id: MountId) => TAUGHT.has(id) ? isClassMount(who, id) : !KEPT[id] || KEPT[id] === who.cls;
/** Whether someone may ever have a mount (the other side's own are never sold to them); and all those they may, which is their whole collection. */
export const mayHave = (who: Rider, id: MountId) => classMay(who, id) && (sideFor(id) ?? homeSide(who.race)) === homeSide(who.race);
export const mountsFor = (who: Rider): MountId[] => MOUNT_IDS.filter(id => mayHave(who, id));
/** Those the markets sell. */
export const FOR_SALE = MOUNT_IDS.filter(id => !(MOUNTS[id] as MountDef).from && !TAUGHT.has(id));
/** Where each race's own are sold, as WoW (Steve 2026-12-28: "Ensure race reputation works like in wow. E.g. a human must be exalted with NE to get a sabre mount, and can only be bought in
 *  Darnassus, not stormwind"): in its city alone, to its own people at once and to the rest of its side once Exalted with it; never to the other side. */
export const RACE_MOUNTS: Partial<Record<MountKind, { race: string; city: City; rep: RepId }>> = {
  horse: { race: 'human', city: 'kingsreach', rep: 'kingsreach' }, ram: { race: 'dwarf', city: 'ironforge', rep: 'ironforge' }, strider: { race: 'gnome', city: 'ironforge', rep: 'gnomeregan' },
  sabre: { race: 'nightelf', city: 'darnassus', rep: 'darnassus' }, elekk: { race: 'draenei', city: 'exodar', rep: 'exodar' },
  wolf: { race: 'orc', city: 'orgrimar', rep: 'orgrimmar' }, raptor: { race: 'troll', city: 'orgrimar', rep: 'darkspear' }, kodo: { race: 'tauren', city: 'thunderbluff', rep: 'thunderbluff' },
  bones: { race: 'deathless', city: 'undercity', rep: 'undercity' }, hawkstrider: { race: 'bloodelf', city: 'silvermoon', rep: 'silvermoon' },
};
/** The fliers (Steve 2026-12-28: "Have 'flying' mounts only available from shattrath and dalaran as per wow"), each side's own as in WoW. A faction's are sold in its continent's city. */
const FLIERS: Partial<Record<MountKind, Faction>> = { gryphon: 'alliance', wyvern: 'horde' }, ERA_CITY: Record<Era, City> = { old: 'darnassus', outland: 'shattrath', northrend: 'dalaran' };
/** Those of the fliers that only WoW's own seller in Dalaran has. */
const ONLY_DALARAN: readonly MountId[] = ['armouredgryphon', 'armouredrider'];
const raceMount = (id: MountId) => mountDef(id).rep ? undefined : RACE_MOUNTS[MOUNTS[id].kind];
/** The cities that sell one. No settlement sells any ("Settlement markets are only to sell to"). */
export function soldAt(id: MountId): readonly City[] {
  const d = mountDef(id), own = raceMount(id);
  const theirs = Object.values(RACE_MOUNTS).find(m => m.rep === d.rep?.of[0]); // (the Argent Tournament's, for its champions Exalted with their city)
  return !FOR_SALE.includes(id) ? [] : d.rep ? [theirs?.city ?? ERA_CITY[repOf(d.rep.of[0]).era]] : own ? [own.city] : FLIERS[d.kind] && !ONLY_DALARAN.includes(id) ? ['shattrath', 'dalaran'] : ['dalaran'];
}
/** The side that may buy one, if only one may. */
function sideFor(id: MountId): Faction | undefined {
  const d = mountDef(id), reps = d.rep?.of ?? [raceMount(id)?.rep].filter(r => !!r);
  return d.from ? undefined : FLIERS[d.kind] ?? (reps.length === 1 ? repOf(reps[0]!).side : undefined);
}
/** The standing someone needs to buy one, whether or not they have it; none if there's nothing to earn. */
export function repFor(who: Rider, id: MountId): { rep: RepId; at: Standing } | null {
  const d = mountDef(id), own = raceMount(id), side = homeSide(who.race);
  if (!REPUTATION.on || !FOR_SALE.includes(id)) return null;
  if (d.rep) return { rep: d.rep.of.find(r => (repOf(r).side ?? side) === side) ?? d.rep.of[0], at: d.rep.at };
  return own && own.race !== (who.race ?? 'human') ? { rep: own.rep, at: EXALTED } : null;
}
/** Whether they'd be sold it: theirs to have, and in good enough standing. */
export const wouldSell = (who: Rider, id: MountId, reps?: Pick<Recent, 'reps'>) => { const need = repFor(who, id); return FOR_SALE.includes(id) && mayHave(who, id) && (!need || standingWith(reps, need.rep) >= need.at); };
/** What a city sells that someone may ever have, those they've yet to earn the standing for among them. */
export const soldIn = (city: City, who: Rider): MountId[] => FOR_SALE.filter(id => soldAt(id).includes(city) && mayHave(who, id));
const LEFT = new Map<EnemyType, MountId[]>(); // (what each kind of enemy may leave)
for (const id of MOUNT_IDS) for (const t of (MOUNTS[id] as MountDef).from?.types ?? []) LEFT.set(t, [...(LEFT.get(t) ?? []), id]);
/** The rare mount a kill leaves, if any: at level 60, one of those its kind can have here that you don't and your class may. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function mountDrop(type: EnemyType, zone: ZoneKind, level: number, have: readonly string[], seed: number, cls?: ClassId): MountId | null {
  if (level < RARE_MOUNT.level) return null;
  for (const id of LEFT.get(type) ?? []) {
    const f = mountDef(id).from!;
    if ((f.zones && !f.zones.includes(zone)) || have.includes(id) || !mayHave({ cls }, id)) continue;
    let r: number; [r, seed] = rand(seed);
    if (r < (f.chance ?? RARE_MOUNT.chance)) return id;
  }
  return null;
}
export const mountDef = (id: MountId): MountDef => MOUNTS[id];
/** Two that vanilla never had, sold for an hour or so on 2026-12-23: whoever bought one has what took its place. */
const RENAMED: Record<string, MountId> = { orangeraptor: 'turquoiseraptor', swiftvioletraptor: 'swiftblueraptor' };
export const mountNow = (id: string): string => Object.hasOwn(RENAMED, id) ? RENAMED[id] : id;
export const isMount = (id: unknown): id is MountId => typeof id === 'string' && Object.hasOwn(MOUNTS, id);
/** The one everyone rode before there was a choice: given to characters from then. */
export const FIRST_MOUNT: MountId = 'brownhorse';

/** How much faster than on foot a mount goes (a fraction); none picked: an ordinary one's. */
export const mountPace = (id: string | null | undefined) => isMount(id) && mountDef(id).swift ? MOUNT.swift : MOUNT.speed;
export const ridingLevel = (swift = false) => swift ? SWIFT_LEVEL : MOUNT_LEVEL;
export const ridingPrice = (who: Rider, swift = false) => classMount(who, swift) ? MONEY.train(ridingLevel(swift)) : swift ? MONEY.swiftRiding : MONEY.riding;
export const mountPrice = (id: MountId) => mountDef(id).swift ? MONEY.swiftMount : MONEY.mount;
