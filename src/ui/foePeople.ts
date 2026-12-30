// Who's drawn as whom in the raids' fights that aren't one boss (encounters.ts): the Trial of the Crusader's twenty-eight champions, each in
// their side's own Tier 9 as WoW dressed them (the Alliance's `<class>9`, the players' own; the Horde's `<class>90`, scripts/blender/tier9horde.py),
// and the gunships' crews in their own uniforms (scripts/blender/crews.py). The census: docs/raid-encounters.md.
import { CHAMPIONS } from '../engine/encounters';
import type { EnemyType } from '../engine/tuning';
import type { ClassId, GearSlot } from '../engine/loot';
import type { Person } from './costume';
import { LORD_PEOPLE } from './lordPeople';
import type { RaceId } from './races';

const ARMOUR: readonly GearSlot[] = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
/** Dressed in one set, but for what's said (undefined: nothing there). */
const inSet = (set: string, but: Partial<Record<GearSlot, string | undefined>>): Person['worn'] =>
  Object.fromEntries(Object.entries({ ...Object.fromEntries(ARMOUR.map(s => [s, set])), ...but }).filter(([, w]) => w)) as Person['worn'];

const BODY: Record<ClassId, Person['cls']> = { knight: 'knight', paladin: 'knight', dreadknight: 'knight', rogue: 'rogue', archer: 'rogue', druid: 'rogue', mage: 'mage', priest: 'mage', warlock: 'mage', shaman: 'mage' };
type Role = typeof CHAMPIONS['alliance'][number][0];
/** What each kind of champion is, and holds: the Alliance's, then the Horde's. */
const HANDS: Record<Role, [ClassId, Person['worn'], Person['worn']?]> = {
  deathknight: ['dreadknight', { two: 'ebon_greatsword' }], warrior: ['knight', { two: 'kingsfall' }, { two: 'worldcarver axe' }],
  retribution: ['paladin', { two: 'justicebringer axe' }], holypaladin: ['paladin', { main: 'lights_justice mace', shield: 'argent_defender shield' }],
  balance: ['druid', { ranged: 'nibelung staff' }], restodruid: ['druid', { ranged: 'intensity staff' }],
  hunter: ['archer', { ranged: 'silver_ranger_bow bow' }, { ranged: 'sunfury_bow bow' }], rogue: ['rogue', { main: 'heartpierce dagger', off: 'heartpierce dagger' }],
  mage: ['mage', { ranged: 'nibelung staff' }], discipline: ['priest', { ranged: 'intensity staff' }], shadow: ['priest', { ranged: 'staff_restraint staff' }], warlock: ['warlock', { ranged: 'nibelung staff' }],
  restoshaman: ['shaman', { main: 'lights_justice mace', shield: 'eagle_shield shield' }], enhancement: ['shaman', { main: 'slavedriver mace', off: 'slavedriver mace' }],
};
const CREW: Record<string, Person> = {
  'High Overlord Saurfang': { cls: 'knight', race: 'orc', sex: 'he', worn: inSet('knight91', { two: 'twin_battleaxe axe' }) },
  'Kor\'kron Reaver': { cls: 'knight', race: 'orc', sex: 'he', hair: 0x4a1a6a, beard: 'full', worn: inSet('knight90', { head: undefined, chest: 'knight96', waist: 'knight95', main: 'warsong_axe axe', off: 'warsong_axe axe' }) },
  'Kor\'kron Sergeant': { cls: 'knight', race: 'tauren', sex: 'he', worn: inSet('knight90', { head: undefined, chest: 'knight95', waist: 'knight95', two: 'arced_war_axe axe' }) },
  'Kor\'kron Axethrower': { cls: 'rogue', race: 'troll', sex: 'he', hair: 0xc02810, plain: { feet: 'bare' }, worn: inSet('rogue95', { head: undefined, feet: undefined, main: 'scalping_tomahawk axe', off: 'scalping_tomahawk axe' }) },
  'Kor\'kron Battle-Mage': { cls: 'mage', race: 'bloodelf', sex: 'he', hair: 0xd8d8dc, worn: inSet('mage95', { head: undefined, ranged: 'sindorei_staff staff' }) },
  'Muradin Bronzebeard': { cls: 'knight', race: 'dwarf', sex: 'he', hair: 0xb87a20, worn: inSet('knight92', { main: 'glittering_axe axe', off: 'lightstone_hammer mace' }) },
  'Skybreaker Marine': { cls: 'knight', race: 'human', sex: 'he', hair: 0x5a3418, beard: 'goatee', worn: inSet('knight93', { main: 'north_shortsword', shield: 'lionhead shield' }) },
  'Skybreaker Sergeant': { cls: 'knight', race: 'human', sex: 'he', hair: 0x6a3c18, beard: 'goatee', worn: inSet('knight94', { head: undefined, two: 'arced_war_axe axe' }) },
  'Skybreaker Rifleman': { cls: 'rogue', race: 'dwarf', sex: 'he', hair: 0xb8501c, worn: inSet('rogue93', { ranged: 'old_blunderbuss gun' }) },
  Wushoolay: { cls: 'rogue', race: 'troll', sex: 'he', hair: 0x2c8c1c, skin: 0x7a9a9c, plain: { feet: 'bare' }, worn: inSet('rogue96', { feet: undefined }) },
  'Skybreaker Sorcerer': { cls: 'mage', race: 'gnome', sex: 'he', hair: 0xd060a8, beard: 'long', worn: inSet('mage93', { ranged: 'magus_staff staff' }) },
};

export const FOE_PEOPLE: Readonly<Record<string, Person>> = {
  ...Object.fromEntries((['alliance', 'horde'] as const).flatMap(side => CHAMPIONS[side].map(([role, name, race, sex]): [string, Person] => {
    const [cls, ours, theirs] = HANDS[role];
    return [name, { cls: BODY[cls], race: race as RaceId, sex, worn: inSet(`${cls}${side === 'horde' ? 90 : 9}`, side === 'horde' && theirs || ours), ...(role === 'shadow' ? { shadow: true } : {}) }];
  }))),
  ...CREW,
};
FOE_PEOPLE['Caiphus the Stern'].cut = 'bald'; // (as WoW's)
/** The bosses drawn as people, dressed piece by piece on the players' own figure, by kind. */
export const BOSS_PEOPLE: Partial<Record<EnemyType, Person>> = { ...LORD_PEOPLE, overlord: CREW['High Overlord Saurfang'], wushoolay: CREW.Wushoolay };
