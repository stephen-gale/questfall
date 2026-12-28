// Mounts (Steve's backlog, 2026-12-21: "Level 60 epic mount: 100% speed, better-looking model, expensive (like WoW's epic
// riding)" and "More mount colours and mount types to choose from"; built 2026-12-23). Kinds of beast (and machine; which there are:
// src/engine/mountList.ts), each in several coats: the ordinary ones once you've Apprentice Riding, the swift ones, in their own fine tack, once you've
// Journeyman Riding. Bought at a market (the rare ones found on the
// right enemy at level 60), yours for good; you ride the one picked under Collections. Their looks are in
// src/ui/mounts.ts. The flying ones run (Steve 2026-12-28).
import { MOUNTS, RARE_MOUNT, type MountDef, type MountKind } from './mountList';
import { MOUNT, MONEY, MOUNT_LEVEL, SWIFT_LEVEL, type EnemyType } from './tuning';
import type { ClassId } from './loot';
import type { ZoneKind } from './world';
import { rand } from './rng';

export { MOUNTS, RARE_MOUNT, type MountDef, type MountFrom, type MountKind } from './mountList';
export type MountId = keyof typeof MOUNTS;
export const MOUNT_IDS = Object.keys(MOUNTS) as MountId[];
export const KIND_ORDER: MountKind[] = ['horse', 'ram', 'sabre', 'strider', 'wolf', 'raptor', 'charger', 'fel', 'bones', 'kodo', 'hawkstrider', 'elekk', 'tank',
  'dreadhorse', 'invincible', 'celestial', 'zhevra', 'talbuk', 'mammoth', 'bear', 'warbear', 'rhino', 'ravenlord', 'rooster', 'turtle', 'gryphon', 'wyvern', 'hippogryph', 'dragonhawk', 'netherray',
  'netherdrake', 'drake', 'protodrake', 'frostwyrm', 'scourgegryphon', 'alar', 'bike', 'copter', 'rocket', 'shark', 'carpet', 'broom', 'mimiron'];
/** Those the market sells. */
export const FOR_SALE = MOUNT_IDS.filter(id => !(MOUNTS[id] as MountDef).from);
const LEFT = new Map<EnemyType, MountId[]>(); // (what each kind of enemy may leave)
for (const id of MOUNT_IDS) for (const t of (MOUNTS[id] as MountDef).from?.types ?? []) LEFT.set(t, [...(LEFT.get(t) ?? []), id]);
/** The rare mount a kill leaves, if any: at level 60, one of those its kind can have here that you don't. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function mountDrop(type: EnemyType, zone: ZoneKind, level: number, have: readonly string[], seed: number): MountId | null {
  if (level < RARE_MOUNT.level) return null;
  for (const id of LEFT.get(type) ?? []) {
    const f = mountDef(id).from!;
    if ((f.zones && !f.zones.includes(zone)) || have.includes(id)) continue;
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
export const ridingLevel = (swift = false) => swift ? SWIFT_LEVEL : MOUNT_LEVEL;
export const ridingPrice = (who: Rider, swift = false) => classMount(who, swift) ? MONEY.train(ridingLevel(swift)) : swift ? MONEY.swiftRiding : MONEY.riding;
export const mountPrice = (id: MountId) => mountDef(id).swift ? MONEY.swiftMount : MONEY.mount;
