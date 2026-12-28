// Mounts (Steve's backlog, 2026-12-21: "Level 60 epic mount: 100% speed, better-looking model, expensive (like WoW's epic
// riding)" and "More mount colours and mount types to choose from"; built 2026-12-23). Six kinds of beast (and machine), each
// in several coats: the ordinary ones once you've Apprentice Riding, the swift ones, in their own fine tack, once you've
// Journeyman Riding. Bought at a market (the rare ones found on the
// right enemy at level 60), yours for good; you ride the one picked under Collections. Their looks are in
// src/ui/mounts.ts.
import { MOUNT, MONEY, MOUNT_LEVEL, SWIFT_LEVEL, type EnemyType } from './tuning';
import type { ClassId } from './loot';
import type { ZoneKind } from './world';
import { rand } from './rng';

export type MountKind = 'horse' | 'ram' | 'sabre' | 'wolf' | 'raptor' | 'strider' | 'charger' | 'fel' | 'bones' | 'kodo' | 'tank' | 'packhorn' | 'grave' | 'heron' | 'crystal' | 'kudu' | 'mammoth' | 'bear';
/** `from`: what a rare one drops from, in words and in kinds of enemy, in the zones named (none: anywhere), at its own `chance` (none: RARE_MOUNT's). */
export interface MountFrom { who: string; types: EnemyType[]; zones?: ZoneKind[]; chance?: number }
export interface MountDef { name: string; kind: MountKind; swift?: boolean; from?: MountFrom }

const M = (kind: MountKind, name: string, swift?: boolean): MountDef => ({ name, kind, ...(swift ? { swift } : {}) });
/** The rare ones (Steve 2026-12-23: "Have the other rare mounts to be drops from their appropriate mobs at level 60"): vanilla's
 *  that were never a shop's, so its raids', its battlegrounds' and its paladins' and warlocks'. Each drops from whoever has it in
 *  WoW, or whose people ride it; any class may have any. */
const F = (kind: MountKind, name: string, swift: boolean, who: string, types: EnemyType[], more: { zones?: ZoneKind[]; chance?: number } = {}): MountDef => ({ ...M(kind, name, swift), from: { who, types, ...more } });
const DWARVES: EnemyType[] = ['ironguard', 'firebinder'], ORCS: EnemyType[] = ['orc', 'orccaster'], SILITHIDS: EnemyType[] = ['silithid', 'silithidreaver', 'silithidwasp'];
/** A kill's chance of a rare mount of its kind's, and Baron Rivendare's of his, killed far less often. */
export const RARE_MOUNT = { level: SWIFT_LEVEL, chance: 0.003, baron: 0.02 };
export const MOUNTS = {
  brownhorse: M('horse', 'Brown Horse'), chestnutmare: M('horse', 'Chestnut Mare'), blackstallion: M('horse', 'Black Stallion'),
  palomino: M('horse', 'Palomino'), pinto: M('horse', 'Pinto'), whitestallion: M('horse', 'White Stallion'),
  swiftbrownsteed: M('horse', 'Swift Brown Steed', true), swiftpalomino: M('horse', 'Swift Palomino', true), swiftwhitesteed: M('horse', 'Swift White Steed', true),
  whiteram: M('ram', 'White Ram'), greyram: M('ram', 'Gray Ram'), brownram: M('ram', 'Brown Ram'), blackram: M('ram', 'Black Ram'), frostram: M('ram', 'Frost Ram'),
  swiftwhiteram: M('ram', 'Swift White Ram', true), swiftgreyram: M('ram', 'Swift Gray Ram', true), swiftbrownram: M('ram', 'Swift Brown Ram', true),
  nightsabre: M('sabre', 'Striped Nightsaber'), spottedfrostsabre: M('sabre', 'Spotted Frostsaber'), stripedfrostsabre: M('sabre', 'Striped Frostsaber'), bengaltiger: M('sabre', 'Bengal Tiger'),
  swiftfrostsabre: M('sabre', 'Swift Frostsaber', true), swiftmistsabre: M('sabre', 'Swift Mistsaber', true), swiftstormsabre: M('sabre', 'Swift Stormsaber', true),
  redstrider: M('strider', 'Red Mechanostrider'), bluestrider: M('strider', 'Blue Mechanostrider'), greenstrider: M('strider', 'Green Mechanostrider'), barestrider: M('strider', 'Unpainted Mechanostrider'),
  swiftgreenstrider: M('strider', 'Swift Green Mechanostrider', true), swiftwhitestrider: M('strider', 'Swift White Mechanostrider', true), swiftyellowstrider: M('strider', 'Swift Yellow Mechanostrider', true),
  timberwolf: M('wolf', 'Timber Wolf'), direwolf: M('wolf', 'Dire Wolf'), brownwolf: M('wolf', 'Brown Wolf'), blackwolf: M('wolf', 'Black Wolf'), arcticwolf: M('wolf', 'Arctic Wolf'),
  swifttimberwolf: M('wolf', 'Swift Timber Wolf', true), swiftbrownwolf: M('wolf', 'Swift Brown Wolf', true), swiftgreywolf: M('wolf', 'Swift Gray Wolf', true),
  violetraptor: M('raptor', 'Violet Raptor'), emeraldraptor: M('raptor', 'Emerald Raptor'), redraptor: M('raptor', 'Mottled Red Raptor'), turquoiseraptor: M('raptor', 'Turquoise Raptor'),
  swiftblueraptor: M('raptor', 'Swift Blue Raptor', true), swiftoliveraptor: M('raptor', 'Swift Olive Raptor', true), swiftorangeraptor: M('raptor', 'Swift Orange Raptor', true),
  // The Tauren's, Forsaken's, Blood Elves' and Draenei's (2026-12-28): beasts, tack and names of our own.
  dunpackhorn: M('packhorn', 'Dun Packhorn'), slatepackhorn: M('packhorn', 'Slate Packhorn'), umberpackhorn: M('packhorn', 'Umber Packhorn'),
  sunpackhorn: M('packhorn', 'Swift Sunrise Packhorn', true), rainpackhorn: M('packhorn', 'Swift Raincloud Packhorn', true), duskpackhorn: M('packhorn', 'Swift Nightfall Packhorn', true),
  bluepalemane: M('grave', 'Coldfire Palemane'), greenpalemane: M('grave', 'Marshlight Palemane'), redpalemane: M('grave', 'Ember Palemane'),
  mourningpalemane: M('grave', 'Swift Mourning Palemane', true), vigilpalemane: M('grave', 'Swift Vigil Palemane', true), requiempalemane: M('grave', 'Swift Requiem Palemane', true),
  roseribbonwing: M('heron', 'Rose Ribbonwing'), azureribbonwing: M('heron', 'Azure Ribbonwing'), inkribbonwing: M('heron', 'Ink Ribbonwing'),
  dawnribbonwing: M('heron', 'Swift Dawn Ribbonwing', true), jaderibbonwing: M('heron', 'Swift Jade Ribbonwing', true), pearlribbonwing: M('heron', 'Swift Pearl Ribbonwing', true),
  greyprismback: M('crystal', 'Gray Prismback'), sandprismback: M('crystal', 'Sand Prismback'), mossprismback: M('crystal', 'Moss Prismback'),
  skyprismback: M('crystal', 'Swift Skylit Prismback', true), roseprismback: M('crystal', 'Swift Roselit Prismback', true), goldprismback: M('crystal', 'Swift Goldlit Prismback', true),
  // Outland's and Northrend's (2026-12-28), our own too.
  duskspirehorn: M('kudu', 'Dusk Spirehorn'), rustspirehorn: M('kudu', 'Rust Spirehorn'), palespirehorn: M('kudu', 'Pale Spirehorn'),
  glassspirehorn: M('kudu', 'Swift Glass Spirehorn', true), emberspirehorn: M('kudu', 'Swift Ember Spirehorn', true), stormspirehorn: M('kudu', 'Swift Storm Spirehorn', true),
  browndrifttusk: M('mammoth', 'Brown Drifttusk'), frostdrifttusk: M('mammoth', 'Frost Drifttusk'), irondrifttusk: M('mammoth', 'Swift Iron Drifttusk', true), auroradrifttusk: M('mammoth', 'Swift Aurora Drifttusk', true),
  brownrimepaw: M('bear', 'Brown Rimepaw'), whiterimepaw: M('bear', 'White Rimepaw'), ironrimepaw: M('bear', 'Swift Iron Rimepaw', true), aurorarimepaw: M('bear', 'Swift Aurora Rimepaw', true),
  zuliantiger: F('sabre', 'Swift Zulian Tiger', true, 'tigers', ['tiger'], { zones: ['jungle'] }),
  razzashiraptor: F('raptor', 'Swift Razzashi Raptor', true, 'raptors', ['raptor'], { zones: ['jungle'] }),
  deathcharger: F('bones', "Rivendare's Deathcharger", true, 'Baron Rivendare', ['rivendere'], { chance: RARE_MOUNT.baron }),
  wintersabre: F('sabre', 'Winterspring Frostsaber', true, 'Frostsabers', ['frostsaber'], { zones: ['snow'] }),
  bluetank: F('tank', 'Blue Qiraji Battle Tank', true, 'silithids', SILITHIDS, { zones: ['silithus'] }), redtank: F('tank', 'Red Qiraji Battle Tank', true, 'silithids', SILITHIDS, { zones: ['silithus'] }),
  yellowtank: F('tank', 'Yellow Qiraji Battle Tank', true, 'silithids', SILITHIDS, { zones: ['silithus'] }), greentank: F('tank', 'Green Qiraji Battle Tank', true, 'silithids', SILITHIDS, { zones: ['silithus'] }),
  blacktank: F('tank', 'Black Qiraji Battle Tank', true, 'silithids', SILITHIDS, { zones: ['silithus'] }),
  warsteed: F('horse', 'Black War Steed', true, 'Scarlet Crusade Crusaders', ['crusader']), warram: F('ram', 'Black War Ram', true, 'Dwarves', DWARVES), wartiger: F('sabre', 'Black War Tiger', true, 'Night Elves', ['nightelf', 'nightelfdruid']),
  battlestrider: F('strider', 'Black Battlestrider', true, 'Leper Gnomes', ['gnome', 'sparkwright', 'radguard']),
  warwolf: F('wolf', 'Black War Wolf', true, 'Orcs', ORCS), warraptor: F('raptor', 'Black War Raptor', true, 'Trolls', ['troll', 'trollaxe', 'trollhexer', 'foresttroll', 'foresttrollaxe', 'foresttrollhexer', 'sandtroll', 'sandtrollhexer', 'icetroll', 'icetrollhexer']),
  warkodo: F('kodo', 'Black War Kodo', true, 'Tauren', ['tauren', 'taurencaster']), redwarhorse: F('bones', 'Red Skeletal Warhorse', true, 'the Forsaken', ['gravewarden', 'plaguebrewer', 'deathstalker']),
  stormpike: F('ram', 'Stormpike Battle Charger', true, 'Dwarves', DWARVES, { zones: ['dunmorogh'] }), frostwolf: F('wolf', 'Frostwolf Howler', true, 'Orcs', ORCS, { zones: ['grizzly', 'wintergrasp'] }),
  warhorse: F('charger', 'Warhorse', false, 'Scarlet Crusade Crusaders', ['crusader']), charger: F('charger', 'Charger', true, 'Scarlet Crusade Inquisitors', ['inquisitor']),
  felsteed: F('fel', 'Felsteed', false, 'Shadow Council Warlocks', ['pactwarlock', 'pactenforcer']), dreadsteed: F('fel', 'Dreadsteed', true, 'dreadlords and felguards', ['dreadlord', 'felguard']),
} satisfies Record<string, MountDef>;
export type MountId = keyof typeof MOUNTS;
export const MOUNT_IDS = Object.keys(MOUNTS) as MountId[];
export const KIND_ORDER: MountKind[] = ['horse', 'ram', 'sabre', 'strider', 'wolf', 'raptor', 'packhorn', 'grave', 'heron', 'crystal', 'kudu', 'mammoth', 'bear', 'charger', 'fel', 'bones', 'kodo', 'tank'];
/** Those the market sells. */
export const FOR_SALE = MOUNT_IDS.filter(id => !(MOUNTS[id] as MountDef).from);
const RARE = MOUNT_IDS.filter(id => (MOUNTS[id] as MountDef).from);
/** The rare mount a kill leaves, if any: at level 60, one of those its kind can have here that you don't. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function mountDrop(type: EnemyType, zone: ZoneKind, level: number, have: readonly string[], seed: number): MountId | null {
  if (level < RARE_MOUNT.level) return null;
  for (const id of RARE) {
    const f = mountDef(id).from!;
    if (have.includes(id) || !f.types.includes(type) || (f.zones && !f.zones.includes(zone))) continue;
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
/** The two classes whose trainer teaches riding and a mount of their own together, ordinary then swift, as WoW's (Steve
 *  2026-12-24), for what any ability of that level costs. */
const CLASS_MOUNTS: Partial<Record<ClassId, readonly [MountId, MountId]>> = { paladin: ['warhorse', 'charger'], warlock: ['felsteed', 'dreadsteed'] };
export const classMount = (cls: ClassId, swift = false): MountId | undefined => CLASS_MOUNTS[cls]?.[swift ? 1 : 0];
/** Whether it's one of the class's own, taught rather than found. */
export const isClassMount = (cls: ClassId | undefined, id: MountId) => !!cls && !!CLASS_MOUNTS[cls]?.includes(id);
export const ridingLevel = (swift = false) => swift ? SWIFT_LEVEL : MOUNT_LEVEL;
export const ridingPrice = (cls: ClassId, swift = false) => classMount(cls, swift) ? MONEY.train(ridingLevel(swift)) : swift ? MONEY.swiftRiding : MONEY.riding;
export const mountPrice = (id: MountId) => mountDef(id).swift ? MONEY.swiftMount : MONEY.mount;
