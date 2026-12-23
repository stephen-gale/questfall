// Mounts (Steve's backlog, 2026-12-21: "Level 60 epic mount: 100% speed, better-looking model, expensive (like WoW's epic
// riding)" and "More mount colours and mount types to choose from"; built 2026-12-23). Six kinds of beast (and machine), each
// in several coats: the ordinary ones once you've Apprentice Riding, the swift ones, in their own fine tack, once you've
// Journeyman Riding. Bought at a market, yours for good; you ride the one picked under Collections. Their looks are in
// src/ui/mounts.ts.
import { MOUNT, MONEY } from './tuning';

export type MountKind = 'horse' | 'ram' | 'sabre' | 'wolf' | 'raptor' | 'strider';
export interface MountDef { name: string; kind: MountKind; swift?: boolean }

const M = (kind: MountKind, name: string, swift?: boolean): MountDef => ({ name, kind, ...(swift ? { swift } : {}) });
export const MOUNTS = {
  brownhorse: M('horse', 'Brown Horse'), chestnutmare: M('horse', 'Chestnut Mare'), blackstallion: M('horse', 'Black Stallion'),
  palomino: M('horse', 'Palomino'), pinto: M('horse', 'Pinto'), whitestallion: M('horse', 'White Stallion'),
  swiftbrownsteed: M('horse', 'Swift Brown Steed', true), swiftpalomino: M('horse', 'Swift Palomino', true), swiftwhitesteed: M('horse', 'Swift White Steed', true),
  whiteram: M('ram', 'White Ram'), greyram: M('ram', 'Grey Ram'), brownram: M('ram', 'Brown Ram'), blackram: M('ram', 'Black Ram'), frostram: M('ram', 'Frost Ram'),
  swiftwhiteram: M('ram', 'Swift White Ram', true), swiftgreyram: M('ram', 'Swift Grey Ram', true), swiftbrownram: M('ram', 'Swift Brown Ram', true),
  nightsabre: M('sabre', 'Striped Nightsabre'), spottedfrostsabre: M('sabre', 'Spotted Frostsabre'), stripedfrostsabre: M('sabre', 'Striped Frostsabre'), bengaltiger: M('sabre', 'Bengal Tiger'),
  swiftfrostsabre: M('sabre', 'Swift Frostsabre', true), swiftmistsabre: M('sabre', 'Swift Mistsabre', true), swiftstormsabre: M('sabre', 'Swift Stormsabre', true),
  redstrider: M('strider', 'Red Mechanostrider'), bluestrider: M('strider', 'Blue Mechanostrider'), greenstrider: M('strider', 'Green Mechanostrider'), barestrider: M('strider', 'Unpainted Mechanostrider'),
  swiftgreenstrider: M('strider', 'Swift Green Mechanostrider', true), swiftwhitestrider: M('strider', 'Swift White Mechanostrider', true), swiftyellowstrider: M('strider', 'Swift Yellow Mechanostrider', true),
  timberwolf: M('wolf', 'Timber Wolf'), direwolf: M('wolf', 'Dire Wolf'), brownwolf: M('wolf', 'Brown Wolf'), blackwolf: M('wolf', 'Black Wolf'), arcticwolf: M('wolf', 'Arctic Wolf'),
  swifttimberwolf: M('wolf', 'Swift Timber Wolf', true), swiftbrownwolf: M('wolf', 'Swift Brown Wolf', true), swiftgreywolf: M('wolf', 'Swift Grey Wolf', true),
  violetraptor: M('raptor', 'Violet Raptor'), emeraldraptor: M('raptor', 'Emerald Raptor'), redraptor: M('raptor', 'Mottled Red Raptor'), turquoiseraptor: M('raptor', 'Turquoise Raptor'),
  swiftblueraptor: M('raptor', 'Swift Blue Raptor', true), swiftoliveraptor: M('raptor', 'Swift Olive Raptor', true), swiftorangeraptor: M('raptor', 'Swift Orange Raptor', true),
};
export type MountId = keyof typeof MOUNTS;
export const MOUNT_IDS = Object.keys(MOUNTS) as MountId[];
export const KIND_ORDER: MountKind[] = ['horse', 'ram', 'sabre', 'strider', 'wolf', 'raptor'];
export const mountDef = (id: MountId): MountDef => MOUNTS[id];
/** Two that vanilla never had, sold for an hour or so on 2026-12-23: whoever bought one has what took its place. */
const RENAMED: Record<string, MountId> = { orangeraptor: 'turquoiseraptor', swiftvioletraptor: 'swiftblueraptor' };
export const mountNow = (id: string): string => Object.hasOwn(RENAMED, id) ? RENAMED[id] : id;
export const isMount = (id: unknown): id is MountId => typeof id === 'string' && Object.hasOwn(MOUNTS, id);
/** The one everyone rode before there was a choice: given to characters from then. */
export const FIRST_MOUNT: MountId = 'brownhorse';

/** How much faster than on foot a mount goes (a fraction); none picked: an ordinary one's. */
export const mountPace = (id: string | null | undefined) => isMount(id) && mountDef(id).swift ? MOUNT.swift : MOUNT.speed;
export const mountPrice = (id: MountId) => mountDef(id).swift ? MONEY.swiftMount : MONEY.mount;
