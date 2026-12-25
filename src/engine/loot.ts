// Gear, for the three classes: the Knight wears plate, the Archer leather, the Mage cloth (each can find the others',
// but can't wear it).
// A new class of gear every five levels (plate: Recruit's, Iron, Steel, Knight's, Reinforced, Champion's; leather:
// Scout's, Blackened Defias, Venomshroud, Devilsaur, Cadaverous, then each class's own), each with its own look: eight armour pieces and the weapons. An item's class gives its base (armour for
// armour and shields, a damage rating for weapons); its suffix ("of the Bear") gives attributes (Strength, Stamina,
// Agility, Spirit). Greens (uncommon) have one suffix; blues (rare) two different ones and a name of their own. One
// suffix pool for everything.
import { FAR_SETS, type FarSet } from './farSets';
import { nowNamed } from './renames';
import { rand } from './rng';
import { MAX_LEVEL, MONEY, ROGUE_DUAL_LEVEL, STYLE_LEVEL, pace } from './tuning';
import type { Effects } from './talents';

// ── Slots ──────────────────────────────────────────────────────────────────────────────────────────────────────────
/** What an item is: an armour piece, a one-handed weapon (main or off hand), a shield or a two-handed weapon. */
export type ItemKind = 'head' | 'shoulders' | 'chest' | 'wrists' | 'hands' | 'waist' | 'legs' | 'feet' | 'one' | 'shield' | 'two' | 'ranged' | 'quiver' | 'orb' | 'junk'; // (orb: the Mage's off-hand, worn in the quiver's slot; junk: grey vendor trash, worn nowhere)
/** Where it's worn: the eight armour slots (in WoW's order), and the weapon slots of the three fighting styles (sword and shield: main
 *  hand + shield; two-handed; dual wield: main hand + off hand). */
export type GearSlot = 'head' | 'shoulders' | 'chest' | 'wrists' | 'hands' | 'waist' | 'legs' | 'feet' | 'main' | 'off' | 'shield' | 'two' | 'ranged' | 'quiver';
export const ARMOUR_SLOTS: GearSlot[] = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
export const WEAPON_SLOTS: GearSlot[] = ['main', 'off', 'shield', 'two', 'ranged', 'quiver'];
export const GEAR_SLOTS: GearSlot[] = [...ARMOUR_SLOTS, ...WEAPON_SLOTS];
export const SLOT_NAMES: Record<GearSlot, string> = {
  head: 'Helm', shoulders: 'Shoulders', chest: 'Chest', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Boots',
  main: 'Main hand', off: 'Off hand', shield: 'Shield', two: 'Two hand', ranged: 'Ranged', quiver: 'Quiver',
};
export const KIND_NAMES: Record<ItemKind, string> = {
  head: 'Helm', shoulders: 'Shoulders', chest: 'Chest', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Boots',
  one: 'One-handed', shield: 'Shield', two: 'Two-handed', ranged: 'Ranged', quiver: 'Quiver', orb: 'Held in off-hand', junk: 'Junk',
};
/** The slots an item can go in (a one-handed weapon in either hand). */
export const slotsFor = (k: ItemKind): GearSlot[] => (k === 'one' ? ['main', 'off'] : k === 'orb' ? ['quiver'] : k === 'junk' ? [] : [k]);

/** The fighting styles, by the weapons worn: sword and shield, two-handed, dual wield. */
export type Style = 'shield' | 'two' | 'dual';
export const STYLES: Style[] = ['shield', 'two', 'dual'];
export const STYLE_NAMES: Record<Style, string> = { shield: 'Weapon and shield', two: 'Two-handed', dual: 'Dual wield' };
/** Weapon types: swords, axes and maces come one- or two-handed; spears (polearms) only two-handed (all the Knight's);
 *  bows and crossbows are ranged (the Archer's), and so are staves and wands (the Mage's). */
export type WeaponType = 'sword' | 'axe' | 'mace' | 'spear' | 'dagger' | 'bow' | 'crossbow' | 'staff' | 'wand';
export const ONE_TYPES: WeaponType[] = ['sword', 'axe', 'mace', 'dagger']; // (daggers: the Rogue's only)
export const TWO_TYPES: WeaponType[] = ['sword', 'axe', 'mace', 'spear'];
export const RANGED_TYPES: WeaponType[] = ['bow', 'crossbow', 'staff', 'wand'];

// ── Classes ────────────────────────────────────────────────────────────────────────────────────────────────────────
/** The three classes: the Knight (plate, Strength), the Archer (leather, Agility) and the Mage (cloth, Intellect). */
export type ClassId = 'knight' | 'archer' | 'mage' | 'rogue' | 'priest' | 'warlock' | 'paladin' | 'shaman' | 'druid' | 'dreadknight';
export const CLASSES: ClassId[] = ['knight', 'archer', 'mage', 'rogue', 'priest', 'warlock', 'paladin', 'shaman', 'druid', 'dreadknight'];
/** The classes a new character can be: the rest are being built (and the Shaman waits for an orc or troll to be). */
export const OPEN_CLASSES: ClassId[] = ['knight', 'archer', 'mage', 'rogue', 'priest', 'paladin', 'warlock', 'druid', 'shaman', 'dreadknight'];
/** The names shown (Steve, 2026-12-15: WoW's Warrior and Hunter); the ids stay knight and archer, so saves carry on. */
export const CLASS_NAMES: Record<ClassId, string> = { knight: 'Warrior', archer: 'Hunter', mage: 'Mage', rogue: 'Rogue', priest: 'Priest', warlock: 'Warlock', paladin: 'Paladin', shaman: 'Shaman', druid: 'Druid', dreadknight: 'Dread Knight' };
/** The machinery each class runs on: the Warrior's (melee: the Rogue, Paladin and Druid are his twins move for move) or
 *  the Hunter's (from range: the Mage, Priest, Warlock and Shaman are hers). Every move of a twin class works as its
 *  twin's (TWIN in tuning.ts), with the same numbers. */
export const BASE_OF: Record<ClassId, 'knight' | 'archer'> = { knight: 'knight', archer: 'archer', mage: 'archer', rogue: 'knight', priest: 'archer', warlock: 'archer', paladin: 'knight', shaman: 'archer', druid: 'knight', dreadknight: 'knight' };
/** Whether a class fights from range (the Archer's Auto Shot, the casters' Shoot: the same rules). */
export const isRanged = (cls: ClassId | undefined) => BASE_OF[cls ?? 'knight'] === 'archer';
/** The casters (Intellect, Mana, spells for shots): the Mage, Priest, Warlock and Shaman. */
export const isCaster = (cls: ClassId | undefined) => isRanged(cls) && cls !== 'archer';
/** Armour types: plate for the Knight, leather for the Archer, cloth for the Mage, mail for the Shaman. */
export type ArmourType = 'plate' | 'leather' | 'cloth' | 'mail';
export const ARMOUR_OF: Record<ClassId, ArmourType> = { knight: 'plate', archer: 'leather', mage: 'cloth', rogue: 'leather', priest: 'cloth', warlock: 'cloth', paladin: 'plate', shaman: 'mail', druid: 'leather', dreadknight: 'plate' };
/** Classes with no shield to block with (one blade, or a beast's form). */
export const NO_BLOCK: ClassId[] = ['rogue', 'druid', 'dreadknight'];
/** What each class can use: its armour, its weapon types, shields and two-handers (the Knight), the ranged slot and a
 *  quiver (the Archer: no melee weapons at all). */
export const CLASS_GEAR: Record<ClassId, { kinds: ItemKind[]; weapons: WeaponType[] }> = {
  knight: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'one', 'shield', 'two'], weapons: ['sword', 'axe', 'mace', 'spear'] },
  archer: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'ranged', 'quiver'], weapons: ['bow', 'crossbow'] },
  mage: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'ranged', 'orb'], weapons: ['staff', 'wand'] },
  // The Rogue: leather, and daggers and one-handed swords and maces (one in each hand from level 10); no shields, no two-handers.
  rogue: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'one'], weapons: ['dagger', 'sword', 'mace'] },
  // The Priest and Warlock: cloth, a wand or staff and an off-hand orb, as the Mage.
  priest: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'ranged', 'orb'], weapons: ['staff', 'wand'] },
  warlock: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'ranged', 'orb'], weapons: ['staff', 'wand'] },
  // The Paladin: the Warrior's plate, shields and two-handers (never two weapons at once), no daggers.
  paladin: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'one', 'shield', 'two'], weapons: ['sword', 'axe', 'mace', 'spear'] },
  // The Shaman: mail, a staff (no wands, as WoW's) and an off-hand orb.
  shaman: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'ranged', 'orb'], weapons: ['staff'] },
  // The Druid: leather, one-handed maces and daggers (Bear Form) and two-handed maces and polearms (Cat Form).
  druid: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'one', 'two'], weapons: ['mace', 'dagger', 'spear'] },
  // The Dread Knight: plate, a great blade or one in each hand, never a shield.
  dreadknight: { kinds: ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet', 'one', 'two'], weapons: ['sword', 'axe', 'mace', 'spear'] },
};
/** The fighting styles a melee class can learn (the Warrior's three; the Rogue no two-handers; the Paladin never dual
 *  wields; the Druid's two styles are his forms, Bear and Cat). */
export const STYLES_OF: Partial<Record<ClassId, Style[]>> = { knight: ['shield', 'two', 'dual'], rogue: ['shield', 'dual'], paladin: ['shield', 'two'], druid: ['shield', 'two'], dreadknight: ['shield', 'two', 'dual'] };
/** The level a class learns a fighting style (`STYLE_LEVEL`: the Warrior's two-handed at 20, dual wield at 30); the
 *  Rogue dual wields from 20 (Steve 2026-12-21: level 20 brings something really rewarding, and dual wield is). */
export const styleLevel = (cls: ClassId | undefined, st: Style) => (cls === 'rogue' && st === 'dual' ? ROGUE_DUAL_LEVEL : STYLE_LEVEL[st]);
/** A class's names for its styles (the Druid's are his forms). */
export const styleName = (cls: ClassId | undefined, st: Style) => (cls === 'druid' ? DRUID_FORMS[st] ?? STYLE_NAMES[st] : STYLE_NAMES[st]);
/** The slots a class may wear an item in: a one-handed weapon goes in either hand only for a class that dual wields,
 *  and only once it has learnt to (at `level`: `styleLevel`, as the off hand's slot; Steve, 2026-12-18); the
 *  Paladin and the Druid hold it in the main hand alone (shield or two-hander, never a weapon in the off hand). */
export const handsOf = (cls: ClassId, k: ItemKind, level: number, skills?: readonly string[]): GearSlot[] => (k === 'one' && (!STYLES_OF[cls]?.includes('dual') || level < styleLevel(cls, 'dual') || !holds(skills, 'dual')) ? ['main'] : slotsFor(k));
/** Whether a fighting style, the quiver's (or orb's) slot or a demon bought at the trainer (Steve 2026-12-21: "nothing auto
 *  acquired") is held: its id ('two', 'dual', 'quiver', a demon's family) in `skills`; none given, all are (tests). */
export const holds = (skills: readonly string[] | undefined, id: string) => !skills || skills.includes(id);
export const DRUID_FORMS: Partial<Record<Style, string>> = { shield: 'Bear Form', two: 'Cat Form' };
/** An item's armour type (armour pieces only; items from before leather are plate). */
export const armourType = (it: Item): ArmourType | undefined => (ARMOUR_KINDS.includes(it.kind) ? it.material ?? 'plate' : undefined);
export const ARMOUR_KINDS: ItemKind[] = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
/** The Archer's quiver slot (the Mage's off-hand orb) opens at level 16 (as the Knight's off hand); none drop before. */
export const QUIVER_LEVEL = 30;
/** Pieces that come later, as WoW's (Steve, 2026-12-18): no helms or shoulders drop (or are a quest's reward) before
 *  these levels. */
export const KIND_LEVEL: Partial<Record<ItemKind, number>> = { head: 20, shoulders: 20 };
/** Whether a kind of piece can drop for a character of `level` (two-handers once learned, quivers and orbs once their
 *  slot opens, helms and shoulders from KIND_LEVEL). */
const dropsAt = (k: ItemKind, level: number) => (k !== 'two' || level >= STYLE_LEVEL.two) && (k !== 'quiver' && k !== 'orb' || level >= QUIVER_LEVEL) && level >= (KIND_LEVEL[k] ?? 0);
/** Whether a class can wear or wield an item (at a level: a quiver from QUIVER_LEVEL). */
export function usable(cls: ClassId, it: Item, level = 99, skills?: readonly string[]): boolean {
  if ((it.kind === 'quiver' || it.kind === 'orb') && (level < QUIVER_LEVEL || !holds(skills, 'quiver'))) return false;
  const g = CLASS_GEAR[cls];
  if (!g.kinds.includes(it.kind)) return false;
  if (it.weapon && !g.weapons.includes(it.weapon)) return false;
  const a = armourType(it);
  return !a || a === ARMOUR_OF[cls];
}
/** Why a class can't use an item, for its card: "Knight only". */
export const onlyFor = (it: Item): ClassId | null => CLASSES.filter(c => usable(c, it)).length === 1 ? CLASSES.find(c => usable(c, it))! : null;

// ── Stats ──────────────────────────────────────────────────────────────────────────────────────────────────────────
/** The attributes: the character's own from his level, and gear's from its suffixes. */
export type Stat = 'str' | 'sta' | 'agi' | 'spi' | 'int';
export const STAT_NAMES: Record<Stat, string> = { str: 'Strength', sta: 'Stamina', agi: 'Agility', spi: 'Spirit', int: 'Intellect' };
/** What one point of each attribute gives, by class: each class's main attribute (the Knight's Strength, the Archer's
 *  Agility, the Mage's Intellect) gives 1% damage; the other one far less (a Knight's Agility half the crit, an
 *  Archer's Strength or a Mage's Agility a fifth of the damage). Stamina and Spirit are the same for all. Intellect is
 *  only on the Mage's gear (cloth, staves, wands, orbs), and Strength never is. */
export const CLASS_STAT_FX: Record<ClassId, Record<Stat, Effects>> = {
  knight: { str: { damage: 0.01, crit: 0.0007, parry: 0.0005 }, sta: { hp: 2 }, agi: { crit: 0.002, dodge: 0.001 }, spi: { regen: 0.03 }, int: {} },
  archer: { str: { damage: 0.002 }, sta: { hp: 2 }, agi: { damage: 0.01, crit: 0.0015, dodge: 0.0008 }, spi: { regen: 0.03 }, int: {} },
  mage: { str: {}, sta: { hp: 2 }, agi: { damage: 0.002 }, spi: { regen: 0.03 }, int: { damage: 0.01, crit: 0.0015, dodge: 0.0008 } },
  rogue: { str: { damage: 0.002 }, sta: { hp: 2 }, agi: { damage: 0.01, crit: 0.0015, dodge: 0.0008 }, spi: { regen: 0.03 }, int: {} },
  priest: { str: {}, sta: { hp: 2 }, agi: { damage: 0.002 }, spi: { regen: 0.03 }, int: { damage: 0.01, crit: 0.0015, dodge: 0.0008 } },
  warlock: { str: {}, sta: { hp: 2 }, agi: { damage: 0.002 }, spi: { regen: 0.03 }, int: { damage: 0.01, crit: 0.0015, dodge: 0.0008 } },
  paladin: { str: { damage: 0.01, crit: 0.0007, parry: 0.0005 }, sta: { hp: 2 }, agi: { crit: 0.002, dodge: 0.001 }, spi: { regen: 0.03 }, int: {} },
  shaman: { str: {}, sta: { hp: 2 }, agi: { damage: 0.002 }, spi: { regen: 0.03 }, int: { damage: 0.01, crit: 0.0015, dodge: 0.0008 } },
  druid: { str: { damage: 0.002 }, sta: { hp: 2 }, agi: { damage: 0.01, crit: 0.0015, dodge: 0.0008 }, spi: { regen: 0.03 }, int: {} },
  dreadknight: { str: { damage: 0.01, crit: 0.0007, parry: 0.0005 }, sta: { hp: 2 }, agi: { crit: 0.002, dodge: 0.001 }, spi: { regen: 0.03 }, int: {} },
};
/** The Knight's (kept as the default). */
export const STAT_FX = CLASS_STAT_FX.knight;
/** Each class's main attribute (the one that grows fastest and gives the damage). */
export const PRIMARY: Record<ClassId, Stat> = { knight: 'str', archer: 'agi', mage: 'int', rogue: 'agi', priest: 'int', warlock: 'int', paladin: 'str', shaman: 'int', druid: 'agi', dreadknight: 'str' };
/** Each class's other attribute (the one that grows by 1 a level): the Knight's Agility, the Archer's Strength, the
 *  Mage's Agility. */
/** The attributes a class's Character screen shows, in order. */
export const CLASS_STATS: Record<ClassId, Stat[]> = { knight: ['str', 'sta', 'agi', 'spi'], archer: ['str', 'sta', 'agi', 'spi'], mage: ['int', 'sta', 'agi', 'spi'], rogue: ['str', 'sta', 'agi', 'spi'], priest: ['int', 'sta', 'agi', 'spi'], warlock: ['int', 'sta', 'agi', 'spi'], paladin: ['str', 'sta', 'agi', 'spi'], shaman: ['int', 'sta', 'agi', 'spi'], druid: ['str', 'sta', 'agi', 'spi'], dreadknight: ['str', 'sta', 'agi', 'spi'] };
/** The character's own attributes from its level, by class: a value at level 1 and a gain per level. Only what's above
 *  the level-1 value has an effect. The main attribute grows by 3 a level, the other one by 1. */
export const CLASS_BASE_STATS: Record<ClassId, Record<Stat, { at1: number; per: number }>> = {
  knight: { str: { at1: 20, per: 3 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 10, per: 0 } },
  archer: { str: { at1: 15, per: 1 }, sta: { at1: 20, per: 2 }, agi: { at1: 20, per: 3 }, spi: { at1: 15, per: 1 }, int: { at1: 10, per: 0 } },
  mage: { str: { at1: 10, per: 0 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 20, per: 3 } },
  rogue: { str: { at1: 15, per: 1 }, sta: { at1: 20, per: 2 }, agi: { at1: 20, per: 3 }, spi: { at1: 15, per: 1 }, int: { at1: 10, per: 0 } },
  priest: { str: { at1: 10, per: 0 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 20, per: 3 } },
  warlock: { str: { at1: 10, per: 0 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 20, per: 3 } },
  paladin: { str: { at1: 20, per: 3 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 10, per: 0 } },
  shaman: { str: { at1: 10, per: 0 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 20, per: 3 } },
  druid: { str: { at1: 15, per: 1 }, sta: { at1: 20, per: 2 }, agi: { at1: 20, per: 3 }, spi: { at1: 15, per: 1 }, int: { at1: 10, per: 0 } },
  dreadknight: { str: { at1: 20, per: 3 }, sta: { at1: 20, per: 2 }, agi: { at1: 15, per: 1 }, spi: { at1: 15, per: 1 }, int: { at1: 10, per: 0 } },
};
export const BASE_STATS = CLASS_BASE_STATS.knight;
export const baseStat = (stat: Stat, level: number, cls: ClassId = 'knight') => CLASS_BASE_STATS[cls][stat].at1 + CLASS_BASE_STATS[cls][stat].per * (pace(level) - 1);
/** What the character's level adds through its attributes (the part above level 1). */
export function levelFx(level: number, cls: ClassId = 'knight'): Effects {
  const out: Effects = {}, base = CLASS_BASE_STATS[cls], fx = CLASS_STAT_FX[cls];
  for (const k of Object.keys(base) as Stat[]) for (const [e, x] of Object.entries(fx[k])) {
    const key = e as keyof Effects; out[key] = (out[key] ?? 0) + (x as number) * base[k].per * (pace(level) - 1);
  }
  return out;
}

/** How an attribute reads on an item: "+5 Strength". */
export const statText = (k: Stat, points: number) => `+${points} ${STAT_NAMES[k]}`;

/** The suffixes, and the attributes each splits its points between (shared by armour and weapons). */
export const SUFFIXES: { name: string; stats: Stat[] }[] = [
  { name: 'of Strength', stats: ['str'] }, { name: 'of Stamina', stats: ['sta'] }, { name: 'of Agility', stats: ['agi'] },
  { name: 'of Spirit', stats: ['spi'] }, { name: 'of the Bear', stats: ['str', 'sta'] }, { name: 'of the Tiger', stats: ['str', 'agi'] },
  { name: 'of the Monkey', stats: ['agi', 'sta'] }, { name: 'of the Boar', stats: ['str', 'spi'] }, { name: 'of the Whale', stats: ['sta', 'spi'] },
  { name: 'of the Wolf', stats: ['agi', 'spi'] },
];
/** The Mage's gear's suffixes (cloth, staves, wands, orbs): the same pool with Intellect for Strength, under WoW's names
 *  for them (of the Eagle for the Bear, of the Falcon for the Tiger, of the Owl for the Boar). */
export const MAGE_SUFFIXES: { name: string; stats: Stat[] }[] = [
  { name: 'of Intellect', stats: ['int'] }, { name: 'of Stamina', stats: ['sta'] }, { name: 'of Agility', stats: ['agi'] },
  { name: 'of Spirit', stats: ['spi'] }, { name: 'of the Eagle', stats: ['int', 'sta'] }, { name: 'of the Falcon', stats: ['int', 'agi'] },
  { name: 'of the Monkey', stats: ['agi', 'sta'] }, { name: 'of the Owl', stats: ['int', 'spi'] }, { name: 'of the Whale', stats: ['sta', 'spi'] },
  { name: 'of the Wolf', stats: ['agi', 'spi'] },
];

// ── Gear classes (every five levels) ──────────────────────────────────────────────────────────────────────────────
export const BRACKETS = ['Recruit\'s', 'Green Iron', 'Scarlet', 'Imperial Plate', 'Deathbone', 'Glorious'];
/** The Paladin's: the Warrior's, but the last class his own. */
export const PALADIN_BRACKETS = [...BRACKETS.slice(0, 5), 'Templar'];
/** And the Dread Knight's his. */
export const DREADKNIGHT_BRACKETS = [...BRACKETS.slice(0, 5), 'Acherus Knight\'s'];
/** Leather's, and the Archer's weapons'. */
export const LEATHER_BRACKETS = ['Scout\'s', 'Blackened Defias', 'Venomshroud', 'Devilsaur', 'Cadaverous', 'Nightshade'];
/** The Hunter's and the Druid's leather: the shared sets, then each one's own Tier 0 at 26-30. */
export const HUNTER_BRACKETS = [...LEATHER_BRACKETS.slice(0, 5), 'Tracker\'s'];
export const DRUID_BRACKETS = [...LEATHER_BRACKETS.slice(0, 5), 'Grand'];
/** Cloth's, and the Mage's weapons' (after WoW's best-remembered cloth sets; docs/mechanics.md). */
export const CLOTH_BRACKETS = ['Linen', 'Azure Silk', 'Black Mageweave', 'Shadoweave', 'Necropile', 'Elegant'];
/** The Priest's and the Warlock's cloth: the shared sets, then each one's own Tier 0 at 26-30. */
export const PRIEST_BRACKETS = [...CLOTH_BRACKETS.slice(0, 5), 'Celestial'];
export const WARLOCK_BRACKETS = [...CLOTH_BRACKETS.slice(0, 5), 'Bonecaster\'s'];
/** Mail's (the Shaman's). */
export const MAIL_BRACKETS = ['Light Mail', 'Chainmail', 'Scalemail', 'Banded', 'Green Dragonscale', 'Triumphant'];
/** Which class an item level belongs to: 1–10 Recruit's, 11–20 Green Iron … 51–60 Glorious. */
export const bracketOf = (level: number) => Math.max(0, Math.min(BRACKETS.length - 1, Math.floor((level - 1) / 10)));
/** Base names. */
type ArmourKind = Exclude<ItemKind, 'one' | 'two' | 'ranged' | 'quiver' | 'orb' | 'junk'>;
const NOUNS: Record<ArmourKind, string> = { head: 'Helm', shoulders: 'Pauldrons', chest: 'Breastplate', wrists: 'Vambraces', hands: 'Gauntlets', waist: 'Girdle', legs: 'Legplates', feet: 'Sabatons', shield: 'Shield' };
const LEATHER_NOUNS: Record<ArmourKind, string> = { head: 'Hood', shoulders: 'Shoulderpads', chest: 'Jerkin', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Breeches', feet: 'Boots', shield: 'Shield' };
const CLOTH_NOUNS: Record<ArmourKind, string> = { head: 'Cowl', shoulders: 'Mantle', chest: 'Robe', wrists: 'Cuffs', hands: 'Gloves', waist: 'Sash', legs: 'Leggings', feet: 'Slippers', shield: 'Shield' };
const MAIL_NOUNS: Record<ArmourKind, string> = { head: 'Coif', shoulders: 'Spaulders', chest: 'Hauberk', wrists: 'Bracers', hands: 'Gauntlets', waist: 'Girdle', legs: 'Leggings', feet: 'Greaves', shield: 'Shield' };
/** What WoW calls each piece, where it has one of that name (Steve 2026-12-25: "Use the exact names for everything you can"); the rest take the words above. */
const PIECE_NAMES: Record<string, Partial<Record<ArmourKind, string>>> = {
  'Recruit\'s': { chest: 'Tunic', legs: 'Pants', feet: 'Boots', shield: 'Shield' },
  'Green Iron': { head: 'Helm', shoulders: 'Shoulders', chest: 'Hauberk', wrists: 'Bracers', hands: 'Gauntlets', legs: 'Leggings', feet: 'Boots' },
  Scarlet: { chest: 'Chestpiece', wrists: 'Wristguards', hands: 'Gauntlets', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  'Imperial Plate': { head: 'Helm', shoulders: 'Shoulders', chest: 'Chest', wrists: 'Bracers', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  Deathbone: { chest: 'Chestplate', hands: 'Gauntlets', waist: 'Girdle', legs: 'Legguards', feet: 'Sabatons' },
  Glorious: { head: 'Headdress', shoulders: 'Shoulder Pads', chest: 'Breastplate', wrists: 'Bindings', hands: 'Gauntlets', waist: 'Belt', legs: 'Legplates', feet: 'Sabatons', shield: 'Shield' },
  Templar: { head: 'Crown', shoulders: 'Pauldrons', chest: 'Chestplate', wrists: 'Bracers', hands: 'Gauntlets', waist: 'Girdle', legs: 'Legplates', feet: 'Boots', shield: 'Shield' },
  'Acherus Knight\'s': { head: 'Hood', shoulders: 'Pauldrons', chest: 'Tunic', wrists: 'Wristguard', hands: 'Gauntlets', waist: 'Girdle', legs: 'Legplates', feet: 'Greaves' },
  'Scout\'s': { head: 'Hood', legs: 'Pants', feet: 'Boots' },
  'Blackened Defias': { chest: 'Armor', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  Venomshroud: { head: 'Mask', shoulders: 'Mantle', chest: 'Vest', wrists: 'Armguards', hands: 'Mitts', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  Devilsaur: { hands: 'Gauntlets', legs: 'Leggings' },
  Cadaverous: { chest: 'Armor', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Walkers' },
  Nightshade: { head: 'Helmet', shoulders: 'Spaulders', chest: 'Tunic', wrists: 'Armguards', hands: 'Gloves', waist: 'Girdle', legs: 'Leggings', feet: 'Boots' },
  'Tracker\'s': { head: 'Headband', shoulders: 'Shoulderpads', chest: 'Tunic', wrists: 'Wristguards', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  Grand: { head: 'Crown', shoulders: 'Shoulders', chest: 'Breastplate', wrists: 'Armguards', hands: 'Gauntlets', waist: 'Belt', legs: 'Legguards', feet: 'Boots' },
  Linen: { waist: 'Belt', feet: 'Boots' },
  'Azure Silk': { head: 'Hood', chest: 'Vest', hands: 'Gloves', waist: 'Belt', legs: 'Pants' },
  'Black Mageweave': { head: 'Headband', shoulders: 'Shoulders', chest: 'Robe', hands: 'Gloves', legs: 'Leggings', feet: 'Boots' },
  Shadoweave: { head: 'Mask', shoulders: 'Shoulders', chest: 'Robe', hands: 'Gloves', waist: 'Belt', legs: 'Pants', feet: 'Boots' },
  Necropile: { shoulders: 'Mantle', chest: 'Robe', wrists: 'Cuffs', legs: 'Leggings', feet: 'Boots' },
  Elegant: { head: 'Circlet', shoulders: 'Mantle', chest: 'Tunic', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  Celestial: { head: 'Crown', shoulders: 'Pauldrons', chest: 'Tunic', wrists: 'Bindings', hands: 'Handwraps', waist: 'Belt', legs: 'Kilt', feet: 'Slippers' },
  'Bonecaster\'s': { head: 'Crown', shoulders: 'Spaulders', chest: 'Vest', wrists: 'Bindings', hands: 'Gloves', waist: 'Belt', legs: 'Sarong', feet: 'Boots' },
  'Light Mail': { chest: 'Armor', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Leggings', feet: 'Boots' },
  Chainmail: { chest: 'Armor', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Pants', feet: 'Boots' },
  Scalemail: { chest: 'Vest', wrists: 'Bracers', hands: 'Gloves', waist: 'Belt', legs: 'Pants', feet: 'Boots' },
  Banded: { head: 'Helm', shoulders: 'Pauldrons', chest: 'Armor', wrists: 'Bracers', hands: 'Gauntlets', waist: 'Girdle', legs: 'Leggings', feet: 'Boots', shield: 'Shield' },
  'Green Dragonscale': { chest: 'Breastplate', hands: 'Gauntlets', legs: 'Leggings' },
  Triumphant: { head: 'Skullcap', shoulders: 'Shoulder Pads', chest: 'Chestpiece', wrists: 'Bracers', hands: 'Gauntlets', waist: 'Girdle', legs: 'Legplates', feet: 'Sabatons', shield: 'Shield' },
};
const ONE_NOUNS: Partial<Record<WeaponType, string>> = { sword: 'Sword', axe: 'Axe', mace: 'Mace', spear: 'Spear', dagger: 'Dagger', bow: 'Bow', crossbow: 'Crossbow', staff: 'Staff', wand: 'Wand' };
const TWO_NOUNS: Partial<Record<WeaponType, string>> = { sword: 'Greatsword', axe: 'Greataxe', mace: 'Maul', spear: 'Spear' };
/** Whose an item is, by what it's made of: the Archer's (leather, bows, crossbows, quivers), the Mage's (cloth,
 *  staves, wands, orbs), or the Knight's (named by plate's classes). */
export const ownerOf = (kind: ItemKind, weapon?: WeaponType, material?: ArmourType): ClassId =>
  material === 'mail' ? 'shaman' : material === 'leather' || weapon === 'bow' || weapon === 'crossbow' || kind === 'quiver' ? 'archer'
    : material === 'cloth' || weapon === 'staff' || weapon === 'wand' || kind === 'orb' ? 'mage' : 'knight';
/** Each class's gear's classes (the words before the piece). */
export const BRACKETS_OF: Record<ClassId, string[]> = { knight: BRACKETS, archer: HUNTER_BRACKETS, mage: CLOTH_BRACKETS, rogue: LEATHER_BRACKETS, priest: PRIEST_BRACKETS, warlock: WARLOCK_BRACKETS, paladin: PALADIN_BRACKETS, shaman: MAIL_BRACKETS, druid: DRUID_BRACKETS, dreadknight: DREADKNIGHT_BRACKETS };
/** Whose bracket names a piece takes: its owner's, but a Paladin's plate is his own (Templar), and a Rogue's or a
 *  Druid's leather theirs (Nightshade, Grand) where the Hunter's is Tracker's, and a Priest's or a Warlock's
 *  cloth theirs (Celestial, Bonecaster's) where the Mage's is Elegant. */
const namer = (owner: ClassId, cls?: ClassId): ClassId =>
  owner === 'knight' && (cls === 'paladin' || cls === 'dreadknight') ? cls : owner === 'archer' && (cls === 'rogue' || cls === 'druid') ? cls
    : owner === 'mage' && (cls === 'priest' || cls === 'warlock') ? cls : owner;
/** A piece's plain name: its class (bracket), then the piece. `cls`, who it drops for: the Paladin's plate and weapons
 *  take his own last class's name (Templar) where the Warrior's are Glorious; likewise leather (namer). */
export const baseName = (kind: ItemKind, level: number, weapon?: WeaponType, material?: ArmourType, cls?: ClassId) => {
  const family = BRACKETS_OF[namer(ownerOf(kind, weapon, material), cls)][bracketOf(level)];
  return `${family} ${PIECE_NAMES[family]?.[kind as ArmourKind] ?? (kind === 'quiver' ? 'Quiver' : kind === 'orb' ? 'Orb' : kind === 'one' || kind === 'ranged' ? ONE_NOUNS[weapon!] : kind === 'two' ? TWO_NOUNS[weapon!] : (material === 'leather' ? LEATHER_NOUNS : material === 'cloth' ? CLOTH_NOUNS : material === 'mail' ? MAIL_NOUNS : NOUNS)[kind as ArmourKind])}`;
};

/** A blue's name: its own, from the class's word and a word for the piece ("Gravewatch Helm", "Bonesplitter"). */
const ROOTS = [
  ['Gloom', 'Thorn', 'Moss', 'Oak', 'Bramble', 'Fern'],
  ['Grave', 'Bone', 'Marrow', 'Cairn', 'Ash', 'Dusk'],
  ['Stone', 'Ruin', 'Crown', 'Rubble', 'Pillar', 'Flint'],
  ['Storm', 'Thunder', 'Zephyr', 'Squall', 'Tempest', 'Sky'],
  ['Frost', 'Dread', 'Blood', 'Wraith', 'Grim', 'Night'],
  ['Dawn', 'Sun', 'King', 'Glory', 'Oath', 'Star'],
];
const TAILS = ['warden', 'heart', 'bound', 'watch', 'guard', 'crest', 'forged', 'vein', 'wake', 'born'];
const BLUE_NOUNS: Record<ArmourKind, string[]> = {
  head: ['Helm', 'Visor', 'Greathelm'], shoulders: ['Pauldrons', 'Mantle', 'Spaulders'], chest: ['Cuirass', 'Breastplate', 'Carapace'],
  wrists: ['Vambraces', 'Bracers', 'Armguards'], hands: ['Gauntlets', 'Grips', 'Fists'], waist: ['Girdle', 'Waistguard', 'Warbelt'], legs: ['Greaves', 'Legguards', 'Legplates'], feet: ['Sabatons', 'Treads', 'Stompers'], shield: ['Aegis', 'Bulwark', 'Ward'],
};
const BLUE_LEATHER: Record<ArmourKind, string[]> = {
  head: ['Hood', 'Cowl', 'Mask'], shoulders: ['Shoulderpads', 'Mantle', 'Spaulders'], chest: ['Jerkin', 'Tunic', 'Vest'],
  wrists: ['Bracers', 'Armguards', 'Wristwraps'], hands: ['Gloves', 'Grips', 'Handwraps'], waist: ['Belt', 'Waistband', 'Strap'], legs: ['Breeches', 'Leggings', 'Trousers'], feet: ['Boots', 'Treads', 'Footpads'], shield: ['Ward'],
};
const BLUE_MAIL: Record<ArmourKind, string[]> = {
  head: ['Coif', 'Headguard', 'Helm'], shoulders: ['Spaulders', 'Mantle', 'Shoulderguards'], chest: ['Hauberk', 'Chain', 'Vest'],
  wrists: ['Bracers', 'Wristguards', 'Armbands'], hands: ['Gauntlets', 'Grips', 'Handguards'], waist: ['Girdle', 'Waistguard', 'Links'], legs: ['Leggings', 'Legguards', 'Kilt'], feet: ['Greaves', 'Boots', 'Treads'], shield: ['Ward'],
};
const BLUE_CLOTH: Record<ArmourKind, string[]> = {
  head: ['Cowl', 'Circlet', 'Hood'], shoulders: ['Mantle', 'Amice', 'Shoulders'], chest: ['Robe', 'Vestments', 'Raiment'],
  wrists: ['Cuffs', 'Bindings', 'Wristwraps'], hands: ['Gloves', 'Handwraps', 'Mitts'], waist: ['Sash', 'Cord', 'Cincture'], legs: ['Leggings', 'Pants', 'Trousers'], feet: ['Slippers', 'Sandals', 'Footwraps'], shield: ['Ward'],
};
const WEAPON_TAILS: Record<WeaponType, string[]> = {
  sword: ['reaver', 'fang', 'edge', 'brand'], axe: ['splitter', 'cleaver', 'bite', 'hewer'],
  mace: ['breaker', 'crusher', 'smasher', 'fall'], spear: ['piercer', 'lance', 'spire', 'thorn'], dagger: ['shiv', 'stiletto', 'sting', 'whisper'],
  bow: ['string', 'flight', 'song', 'reach'], crossbow: ['bolt', 'quarrel', 'striker', 'shot'],
  staff: ['staff', 'spire', 'stave', 'rod'], wand: ['wand', 'spark', 'gleam', 'twig'],
};

// ── Bases ─────────────────────────────────────────────────────────────────────────────────────────────────────────
/** Gear grows ×1.5 every six item levels, like the character's power and the mobs' health. */
export const levelScale = (level: number) => Math.pow(1.5, (pace(level) - 1) / 6);
/** Base armour: a piece's share of a set (the chest most), × 8 × the level's scale. A shield counts only in the sword
 *  and shield style. */
export const ARMOUR_SHARE: Partial<Record<ItemKind, number>> = { chest: 0.85, legs: 0.65, head: 0.5, shoulders: 0.5, hands: 0.4, waist: 0.4, feet: 0.4, wrists: 0.3, shield: 1.2 };
export const ARMOUR_BASE = 8;
/** Leather gives this much of plate's armour (the Archer fights more from range), and so does cloth (the Mage fights
 *  from the same range: her twin). */
export const LEATHER_ARMOUR = 0.6;
export const CLOTH_ARMOUR = 0.6;
/** Mail (the Shaman's): between leather and plate. */
export const MAIL_ARMOUR = 0.8;
export const armourFor = (kind: ItemKind, level: number, material: ArmourType = 'plate') => Math.round((ARMOUR_SHARE[kind] ?? 0) * ARMOUR_BASE * levelScale(level) * (material === 'leather' ? LEATHER_ARMOUR : material === 'cloth' ? CLOTH_ARMOUR : material === 'mail' ? MAIL_ARMOUR : 1));
/** A weapon's damage rating (what the item shows): 10 × the level's scale. */
export const ratingFor = (level: number) => Math.round(10 * levelScale(level));

/** Loot: how often a cleared camp drops an item, quests' rewards, blues' chance and points, and an item's stat points
 *  by level. Weapons carry more (the active style's weapons add up to 2.6 items' worth whichever style). */
export const LOOT = {
  campChance: (level: number) => (level <= 20 ? 0.24 : 0.18), // (by your level: more in the first two tiers, short as they are)
  starterBelow: 10, // quests below this level reward a Recruit's piece you're missing (the first set, collected while it lasts)
  quest: 1, blueChance: 0.1, // blueChance: a camp's green is a blue instead (Steve 2026-12-18: blues only from mobs, never quests)
  epicShare: 0.1, // of the drops that would be a blue, how many are an epic instead, at any level (Steve 2026-12-23: "obviously are rarer than rares")
  blue: 1.5, epic: 1.75, reach: 2.6, rewardAfter: 1.6, // blue, epic: × a green's points (a set piece's: EPIC.budget); rewardAfter: s till a quest's reward comes to you
  budget: (level: number) => 1 + Math.round(pace(level) * 0.6),
  weight: { head: 0.9, chest: 0.9, legs: 0.9, shoulders: 0.7, hands: 0.7, waist: 0.7, feet: 0.7, wrists: 0.5, // (armour as WoW shares it out: the eight pieces together six items' worth)
    one: 1.3, shield: 1.3, two: 2.6, ranged: 1.3, quiver: 0.5, orb: 0.5 } as Partial<Record<ItemKind, number>>, // (a quiver or an orb: half an item's points)
  /** Drops are all made for your own class (armour of your type, your weapons). Each kind of piece you don't yet hold in
   *  the class (bracket) dropping is `missing` times as likely, so a tier's set fills in before the next. */
  missing: 3,
};
/** The best class (bracket) of each kind of piece among `items` that `cls` can use (worn and in the bag), for drops to
 *  fill in what's missing. */
export function haveOf(items: (Item | undefined)[], cls: ClassId): Partial<Record<ItemKind, number>> {
  const out: Partial<Record<ItemKind, number>> = {};
  for (const it of items) if (it && usable(cls, it)) out[it.kind] = Math.max(out[it.kind] ?? -1, heldBracket(it));
  return out;
}
/** How often each kind drops, by class (each class's own kinds). */
const DROPS: Record<ClassId, [ItemKind, number][]> = {
  knight: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['one', 1.3], ['shield', 0.7], ['two', 1]],
  archer: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['ranged', 1.8], ['quiver', 1]],
  mage: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['ranged', 1.8], ['orb', 1]],
  rogue: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['one', 2]],
  priest: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['ranged', 1.8], ['orb', 1]],
  warlock: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['ranged', 1.8], ['orb', 1]],
  paladin: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['one', 1.3], ['shield', 0.7], ['two', 1]],
  shaman: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['ranged', 1.8], ['orb', 1]],
  druid: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['one', 1.5], ['two', 1.5]],
  dreadknight: [['head', 1], ['shoulders', 1], ['chest', 1], ['wrists', 1], ['hands', 1], ['waist', 1], ['legs', 1], ['feet', 1], ['one', 1.5], ['two', 1.3]],
};

/** The class sets, thirteen a class, one piece of each kind it wears, item level 60, fixed stats (`budget` × a green's points,
 *  by set) and bonuses for wearing enough of one (sets.ts). WoW's Tier 0 is the set of levels 50 to 60 (Steve 2026-12-23):
 *  its pieces are the blues that drop from level `from` (rollItem). The rest are epics, only from the bosses at the Meeting Stone from level 60, a set
 *  after a set along the road of dungeons and raids (ORDER in rifts.ts). A piece you hold (worn, in the bag
 *  or picked up this run) is out of the pool, so none drops twice. `bracket`: the class each counts as, above the greens'. */
export const EPIC = { level: 60, from: 50, budget: [1.5, 2.2, 3.1, 4.2, 5.6, 7.3, 9.4, 12, 15, 18.7, 23.2, 28.8, 35.7], bracket: [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18] };
interface SetDef { name: string; pieces: Partial<Record<ItemKind, { name: string; weapon?: WeaponType }>> }
type Eight = [string, string, string, string, string, string, string, string];
/** A set: its armour's names (in ARMOUR_KINDS' order) and the rest of it. */
/** A class WoW has no set of the tier for: the Dread Knight's begin at Tier 7 (Steve 2026-12-25: "don't invent tiers"). */
const NO_SET: SetDef = { name: '', pieces: {} };
const suit = (name: string, armour: Eight, rest: SetDef['pieces']): SetDef =>
  ({ name, pieces: { ...Object.fromEntries(ARMOUR_KINDS.map((k, i) => [k, { name: armour[i] }])), ...rest } });
/** Both go by WoW's own names, a letter or a word changed only where it can't be (Steve 2026-12-23); the weapons, which
 *  WoW's sets have none of, by their set's. Tier 1: */
export const EPIC_SETS: Record<ClassId, SetDef> = {
  knight: suit('Battlegear of Might', ['Helm of Might', 'Pauldrons of Might', 'Breastplate of Might', 'Bracers of Might', 'Gauntlets of Might', 'Belt of Might', 'Legplates of Might', 'Sabatons of Might'], { one: { name: 'Kingsbane, Blade of Might', weapon: 'sword' }, shield: { name: 'Bulwark of Might' }, two: { name: 'Ashfall, Warhammer of Might', weapon: 'mace' } }),
  archer: suit('Giantstalker Armor', ["Giantstalker's Helmet", "Giantstalker's Epaulets", "Giantstalker's Breastplate", "Giantstalker's Bracers", "Giantstalker's Gloves", "Giantstalker's Belt", "Giantstalker's Leggings", "Giantstalker's Boots"], { ranged: { name: "Thunderstring, Giantstalker's Bow", weapon: 'bow' }, quiver: { name: "Giantstalker's Quiver" } }),
  mage: suit('Arcanist Regalia', ['Arcanist Crown', 'Arcanist Mantle', 'Arcanist Robes', 'Arcanist Bindings', 'Arcanist Gloves', 'Arcanist Belt', 'Arcanist Leggings', 'Arcanist Boots'], { ranged: { name: 'Astralis, Arcanist Staff', weapon: 'staff' }, orb: { name: 'Arcanist Orb' } }),
  rogue: suit('Nightslayer Armor', ['Nightslayer Cover', 'Nightslayer Shoulder Pads', 'Nightslayer Chestpiece', 'Nightslayer Bracelets', 'Nightslayer Gloves', 'Nightslayer Belt', 'Nightslayer Pants', 'Nightslayer Boots'], { one: { name: 'Nightsting, Nightslayer Dagger', weapon: 'dagger' } }),
  priest: suit('Vestments of Prophecy', ['Circlet of Prophecy', 'Mantle of Prophecy', 'Robes of Prophecy', 'Vambraces of Prophecy', 'Gloves of Prophecy', 'Girdle of Prophecy', 'Pants of Prophecy', 'Boots of Prophecy'], { ranged: { name: 'Lightbinder, Staff of Prophecy', weapon: 'staff' }, orb: { name: 'Orb of Prophecy' } }),
  warlock: suit('Felheart Raiment', ['Felheart Horns', 'Felheart Shoulder Pads', 'Felheart Robes', 'Felheart Bracers', 'Felheart Gloves', 'Felheart Belt', 'Felheart Pants', 'Felheart Slippers'], { ranged: { name: 'Soulwick, Felheart Staff', weapon: 'staff' }, orb: { name: 'Felheart Orb' } }),
  paladin: suit('Lawbringer Armor', ['Lawbringer Helm', 'Lawbringer Spaulders', 'Lawbringer Chestguard', 'Lawbringer Bracers', 'Lawbringer Gauntlets', 'Lawbringer Belt', 'Lawbringer Legplates', 'Lawbringer Boots'], { one: { name: 'Dawnmaul, Lawbringer Hammer', weapon: 'mace' }, shield: { name: 'Aegis of the Lawbringer' }, two: { name: 'Dawnforge, Lawbringer Greathammer', weapon: 'mace' } }),
  shaman: suit('The Earthfury', ['Earthfury Helmet', 'Earthfury Epaulets', 'Earthfury Vestments', 'Earthfury Bracers', 'Earthfury Gauntlets', 'Earthfury Belt', 'Earthfury Legguards', 'Earthfury Boots'], { ranged: { name: 'Stormroot, Earthfury Staff', weapon: 'staff' }, orb: { name: 'Earthfury Orb' } }),
  druid: suit('Cenarion Raiment', ['Cenarion Helm', 'Cenarion Spaulders', 'Cenarion Vestments', 'Cenarion Bracers', 'Cenarion Gloves', 'Cenarion Belt', 'Cenarion Leggings', 'Cenarion Boots'], { one: { name: 'Thornclaw, Cenarian Mace', weapon: 'mace' }, two: { name: 'Moonbough, Cenarian Greatmaul', weapon: 'mace' } }),
  dreadknight: NO_SET,
};
/** Tier 0: */
export const ZERO_SETS: Record<ClassId, SetDef> = {
  knight: suit('Battlegear of Valor', ['Helm of Valor', 'Spaulders of Valor', 'Breastplate of Valor', 'Bracers of Valor', 'Gauntlets of Valor', 'Belt of Valor', 'Legplates of Valor', 'Boots of Valor'], { one: { name: 'Blade of Valor', weapon: 'sword' }, shield: { name: 'Shield of Valor' }, two: { name: 'Greatsword of Valor', weapon: 'sword' } }),
  archer: suit('Beaststalker Armor', ["Beaststalker's Cap", "Beaststalker's Mantle", "Beaststalker's Tunic", "Beaststalker's Bindings", "Beaststalker's Gloves", "Beaststalker's Belt", "Beaststalker's Pants", "Beaststalker's Boots"], { ranged: { name: "Beaststalker's Bow", weapon: 'bow' }, quiver: { name: "Beaststalker's Quiver" } }),
  mage: suit("Magister's Regalia", ["Magister's Crown", "Magister's Mantle", "Magister's Robes", "Magister's Bindings", "Magister's Gloves", "Magister's Belt", "Magister's Leggings", "Magister's Boots"], { ranged: { name: "Magister's Staff", weapon: 'staff' }, orb: { name: "Magister's Orb" } }),
  rogue: suit('Shadowcraft Armor', ['Shadowcraft Cap', 'Shadowcraft Spaulders', 'Shadowcraft Tunic', 'Shadowcraft Bracers', 'Shadowcraft Gloves', 'Shadowcraft Belt', 'Shadowcraft Pants', 'Shadowcraft Boots'], { one: { name: 'Shadowcraft Dagger', weapon: 'dagger' } }),
  priest: suit('Vestments of the Devout', ['Devout Crown', 'Devout Mantle', 'Devout Robe', 'Devout Bracers', 'Devout Gloves', 'Devout Belt', 'Devout Skirt', 'Devout Sandals'], { ranged: { name: 'Devout Staff', weapon: 'staff' }, orb: { name: 'Devout Orb' } }),
  warlock: suit('Dreadmist Raiment', ['Dreadmist Mask', 'Dreadmist Mantle', 'Dreadmist Robe', 'Dreadmist Bracers', 'Dreadmist Wraps', 'Dreadmist Belt', 'Dreadmist Leggings', 'Dreadmist Sandals'], { ranged: { name: 'Dreadmist Staff', weapon: 'staff' }, orb: { name: 'Dreadmist Orb' } }),
  paladin: suit('Lightforge Armor', ['Lightforge Helm', 'Lightforge Spaulders', 'Lightforge Breastplate', 'Lightforge Bracers', 'Lightforge Gauntlets', 'Lightforge Belt', 'Lightforge Legplates', 'Lightforge Boots'], { one: { name: 'Lightforge Mace', weapon: 'mace' }, shield: { name: 'Lightforge Shield' }, two: { name: 'Lightforge Maul', weapon: 'mace' } }),
  shaman: suit('The Elements', ['Coif of Elements', 'Pauldrons of Elements', 'Vest of Elements', 'Bindings of Elements', 'Gauntlets of Elements', 'Cord of Elements', 'Kilt of Elements', 'Boots of Elements'], { ranged: { name: 'Staff of Elements', weapon: 'staff' }, orb: { name: 'Orb of Elements' } }),
  druid: suit('Wildheart Raiment', ['Wildheart Cowl', 'Wildheart Spaulders', 'Wildheart Vest', 'Wildheart Bracers', 'Wildheart Gloves', 'Wildheart Belt', 'Wildheart Kilt', 'Wildheart Boots'], { one: { name: 'Wildheart Mace', weapon: 'mace' }, two: { name: 'Wildheart Maul', weapon: 'mace' } }),
  dreadknight: NO_SET,
};
/** Tier 0.5: */
export const FIRST_SETS: Record<ClassId, SetDef> = {
  knight: suit('Battlegear of Heroism', ['Helm of Heroism', 'Spaulders of Heroism', 'Breastplate of Heroism', 'Bracers of Heroism', 'Gauntlets of Heroism', 'Belt of Heroism', 'Legplates of Heroism', 'Boots of Heroism'], { one: { name: 'Blade of Heroism', weapon: 'sword' }, shield: { name: 'Shield of Heroism' }, two: { name: 'Greatsword of Heroism', weapon: 'sword' } }),
  archer: suit('Beastmaster Armor', ["Beastmaster's Cap", "Beastmaster's Mantle", "Beastmaster's Tunic", "Beastmaster's Bindings", "Beastmaster's Gloves", "Beastmaster's Belt", "Beastmaster's Pants", "Beastmaster's Boots"], { ranged: { name: "Beastmaster's Bow", weapon: 'bow' }, quiver: { name: "Beastmaster's Quiver" } }),
  mage: suit("Sorcerer's Regalia", ["Sorcerer's Crown", "Sorcerer's Mantle", "Sorcerer's Robes", "Sorcerer's Bindings", "Sorcerer's Gloves", "Sorcerer's Belt", "Sorcerer's Leggings", "Sorcerer's Boots"], { ranged: { name: "Sorcerer's Staff", weapon: 'staff' }, orb: { name: "Sorcerer's Orb" } }),
  rogue: suit('Darkmantle Armor', ['Darkmantle Cap', 'Darkmantle Spaulders', 'Darkmantle Tunic', 'Darkmantle Bracers', 'Darkmantle Gloves', 'Darkmantle Belt', 'Darkmantle Pants', 'Darkmantle Boots'], { one: { name: 'Darkmantle Dagger', weapon: 'dagger' } }),
  priest: suit('Vestments of the Virtuous', ['Virtuous Crown', 'Virtuous Mantle', 'Virtuous Robe', 'Virtuous Bracers', 'Virtuous Gloves', 'Virtuous Belt', 'Virtuous Skirt', 'Virtuous Sandals'], { ranged: { name: 'Virtuous Staff', weapon: 'staff' }, orb: { name: 'Virtuous Orb' } }),
  warlock: suit('Deathmist Raiment', ['Deathmist Mask', 'Deathmist Mantle', 'Deathmist Robe', 'Deathmist Bracers', 'Deathmist Wraps', 'Deathmist Belt', 'Deathmist Leggings', 'Deathmist Sandals'], { ranged: { name: 'Deathmist Staff', weapon: 'staff' }, orb: { name: 'Deathmist Orb' } }),
  paladin: suit('Soulforge Armor', ['Soulforge Helm', 'Soulforge Spaulders', 'Soulforge Breastplate', 'Soulforge Bracers', 'Soulforge Gauntlets', 'Soulforge Belt', 'Soulforge Legplates', 'Soulforge Boots'], { one: { name: 'Soulforge Mace', weapon: 'mace' }, shield: { name: 'Soulforge Shield' }, two: { name: 'Soulforge Maul', weapon: 'mace' } }),
  shaman: suit('The Five Thunders', ['Coif of The Five Thunders', 'Pauldrons of The Five Thunders', 'Vest of The Five Thunders', 'Bindings of The Five Thunders', 'Gauntlets of The Five Thunders', 'Cord of The Five Thunders', 'Kilt of The Five Thunders', 'Boots of The Five Thunders'], { ranged: { name: 'Staff of The Five Thunders', weapon: 'staff' }, orb: { name: 'Orb of The Five Thunders' } }),
  druid: suit('Feralheart Raiment', ['Feralheart Cowl', 'Feralheart Spaulders', 'Feralheart Vest', 'Feralheart Bracers', 'Feralheart Gloves', 'Feralheart Belt', 'Feralheart Kilt', 'Feralheart Boots'], { one: { name: 'Feralheart Mace', weapon: 'mace' }, two: { name: 'Feralheart Maul', weapon: 'mace' } }),
  dreadknight: NO_SET,
};
/** Tier 2: */
export const WRATH_SETS: Record<ClassId, SetDef> = {
  knight: suit('Battlegear of Wrath', ['Helm of Wrath', 'Pauldrons of Wrath', 'Breastplate of Wrath', 'Bracelets of Wrath', 'Gauntlets of Wrath', 'Waistband of Wrath', 'Legplates of Wrath', 'Sabatons of Wrath'], { one: { name: 'Blade of Wrath', weapon: 'sword' }, shield: { name: 'Shield of Wrath' }, two: { name: 'Warhammer of Wrath', weapon: 'mace' } }),
  archer: suit('Dragonstalker Armor', ["Dragonstalker's Helm", "Dragonstalker's Spaulders", "Dragonstalker's Breastplate", "Dragonstalker's Bracers", "Dragonstalker's Gauntlets", "Dragonstalker's Belt", "Dragonstalker's Legguards", "Dragonstalker's Greaves"], { ranged: { name: "Dragonstalker's Bow", weapon: 'bow' }, quiver: { name: "Dragonstalker's Quiver" } }),
  mage: suit('Netherwind Regalia', ['Netherwind Crown', 'Netherwind Mantle', 'Netherwind Robes', 'Netherwind Bindings', 'Netherwind Gloves', 'Netherwind Belt', 'Netherwind Pants', 'Netherwind Boots'], { ranged: { name: 'Netherwind Staff', weapon: 'staff' }, orb: { name: 'Netherwind Orb' } }),
  rogue: suit('Bloodfang Armor', ['Bloodfang Hood', 'Bloodfang Spaulders', 'Bloodfang Chestpiece', 'Bloodfang Bracers', 'Bloodfang Gloves', 'Bloodfang Belt', 'Bloodfang Pants', 'Bloodfang Boots'], { one: { name: 'Bloodfang Dagger', weapon: 'dagger' } }),
  priest: suit('Vestments of Transcendence', ['Halo of Transcendence', 'Pauldrons of Transcendence', 'Robes of Transcendence', 'Bindings of Transcendence', 'Handguards of Transcendence', 'Belt of Transcendence', 'Leggings of Transcendence', 'Boots of Transcendence'], { ranged: { name: 'Staff of Transcendence', weapon: 'staff' }, orb: { name: 'Orb of Transcendence' } }),
  warlock: suit('Nemesis Raiment', ['Nemesis Skullcap', 'Nemesis Spaulders', 'Nemesis Robes', 'Nemesis Bracers', 'Nemesis Gloves', 'Nemesis Belt', 'Nemesis Leggings', 'Nemesis Boots'], { ranged: { name: 'Nemesis Staff', weapon: 'staff' }, orb: { name: 'Nemesis Orb' } }),
  paladin: suit('Judgement Armor', ['Judgement Crown', 'Judgement Spaulders', 'Judgement Breastplate', 'Judgement Bindings', 'Judgement Gauntlets', 'Judgement Belt', 'Judgement Legplates', 'Judgement Sabatons'], { one: { name: 'Judgement Hammer', weapon: 'mace' }, shield: { name: 'Judgement Shield' }, two: { name: 'Judgement Greathammer', weapon: 'mace' } }),
  shaman: suit('The Ten Storms', ['Helmet of Ten Storms', 'Epaulets of Ten Storms', 'Breastplate of Ten Storms', 'Bracers of Ten Storms', 'Gauntlets of Ten Storms', 'Belt of Ten Storms', 'Legplates of Ten Storms', 'Greaves of Ten Storms'], { ranged: { name: 'Staff of Ten Storms', weapon: 'staff' }, orb: { name: 'Orb of Ten Storms' } }),
  druid: suit('Stormrage Raiment', ['Stormrage Cover', 'Stormrage Pauldrons', 'Stormrage Chestguard', 'Stormrage Bracers', 'Stormrage Handguards', 'Stormrage Belt', 'Stormrage Legguards', 'Stormrage Boots'], { one: { name: 'Stormrage Mace', weapon: 'mace' }, two: { name: 'Stormrage Greatmaul', weapon: 'mace' } }),
  dreadknight: NO_SET,
};
/** Tier 2.5 (WoW's have no gloves: ours named with the rest): */
export const QIRAJI_SETS: Record<ClassId, SetDef> = {
  knight: suit("Conqueror's Battlegear", ["Conqueror's Crown", "Conqueror's Spaulders", "Conqueror's Breastplate", "Conqueror's Bracers", "Conqueror's Gauntlets", "Conqueror's Girdle", "Conqueror's Legguards", "Conqueror's Greaves"], { one: { name: "Conqueror's Blade", weapon: 'sword' }, shield: { name: "Conqueror's Shield" }, two: { name: "Conqueror's Warhammer", weapon: 'mace' } }),
  archer: suit("Striker's Garb", ["Striker's Diadem", "Striker's Pauldrons", "Striker's Hauberk", "Striker's Bracers", "Striker's Gauntlets", "Striker's Belt", "Striker's Leggings", "Striker's Footguards"], { ranged: { name: "Striker's Bow", weapon: 'bow' }, quiver: { name: "Striker's Quiver" } }),
  mage: suit('Enigma Vestments', ['Enigma Circlet', 'Enigma Shoulderpads', 'Enigma Robes', 'Enigma Bindings', 'Enigma Gloves', 'Enigma Sash', 'Enigma Leggings', 'Enigma Boots'], { ranged: { name: 'Enigma Staff', weapon: 'staff' }, orb: { name: 'Enigma Orb' } }),
  rogue: suit("Deathdealer's Embrace", ["Deathdealer's Helm", "Deathdealer's Spaulders", "Deathdealer's Vest", "Deathdealer's Bracers", "Deathdealer's Gloves", "Deathdealer's Belt", "Deathdealer's Leggings", "Deathdealer's Boots"], { one: { name: "Deathdealer's Dagger", weapon: 'dagger' } }),
  priest: suit('Garments of the Oracle', ['Tiara of the Oracle', 'Mantle of the Oracle', 'Vestments of the Oracle', 'Bindings of the Oracle', 'Gloves of the Oracle', 'Cord of the Oracle', 'Trousers of the Oracle', 'Footwraps of the Oracle'], { ranged: { name: 'Staff of the Oracle', weapon: 'staff' }, orb: { name: 'Orb of the Oracle' } }),
  warlock: suit("Doomcaller's Attire", ["Doomcaller's Circlet", "Doomcaller's Mantle", "Doomcaller's Robes", "Doomcaller's Bindings", "Doomcaller's Gloves", "Doomcaller's Cord", "Doomcaller's Trousers", "Doomcaller's Footwraps"], { ranged: { name: "Doomcaller's Staff", weapon: 'staff' }, orb: { name: "Doomcaller's Orb" } }),
  paladin: suit("Avenger's Battlegear", ["Avenger's Crown", "Avenger's Pauldrons", "Avenger's Breastplate", "Avenger's Bracers", "Avenger's Gauntlets", "Avenger's Girdle", "Avenger's Legguards", "Avenger's Greaves"], { one: { name: "Avenger's Hammer", weapon: 'mace' }, shield: { name: "Avenger's Shield" }, two: { name: "Avenger's Greathammer", weapon: 'mace' } }),
  shaman: suit("Stormcaller's Garb", ["Stormcaller's Diadem", "Stormcaller's Pauldrons", "Stormcaller's Hauberk", "Stormcaller's Bracers", "Stormcaller's Gauntlets", "Stormcaller's Girdle", "Stormcaller's Leggings", "Stormcaller's Footguards"], { ranged: { name: "Stormcaller's Staff", weapon: 'staff' }, orb: { name: "Stormcaller's Orb" } }),
  druid: suit('Genesis Raiment', ['Genesis Helm', 'Genesis Shoulderpads', 'Genesis Vest', 'Genesis Wristguards', 'Genesis Gloves', 'Genesis Waistguard', 'Genesis Trousers', 'Genesis Boots'], { one: { name: 'Genesis Mace', weapon: 'mace' }, two: { name: 'Genesis Greatmaul', weapon: 'mace' } }),
  dreadknight: NO_SET,
};
/** Tier 3: */
export const NAXX_SETS: Record<ClassId, SetDef> = {
  knight: suit("Dreadnaught's Battlegear", ['Dreadnaught Helmet', 'Dreadnaught Pauldrons', 'Dreadnaught Breastplate', 'Dreadnaught Bracers', 'Dreadnaught Gauntlets', 'Dreadnaught Waistguard', 'Dreadnaught Legplates', 'Dreadnaught Sabatons'], { one: { name: 'Dreadnaught Blade', weapon: 'sword' }, shield: { name: 'Dreadnaught Shield' }, two: { name: 'Dreadnaught Warhammer', weapon: 'mace' } }),
  archer: suit('Cryptstalker Armor', ['Cryptstalker Headpiece', 'Cryptstalker Spaulders', 'Cryptstalker Tunic', 'Cryptstalker Wristguards', 'Cryptstalker Handguards', 'Cryptstalker Girdle', 'Cryptstalker Legguards', 'Cryptstalker Boots'], { ranged: { name: 'Cryptstalker Bow', weapon: 'bow' }, quiver: { name: 'Cryptstalker Quiver' } }),
  mage: suit('Frostfire Regalia', ['Frostfire Circlet', 'Frostfire Shoulderpads', 'Frostfire Robe', 'Frostfire Bindings', 'Frostfire Gloves', 'Frostfire Belt', 'Frostfire Leggings', 'Frostfire Sandals'], { ranged: { name: 'Frostfire Staff', weapon: 'staff' }, orb: { name: 'Frostfire Orb' } }),
  rogue: suit('Bonescythe Armor', ['Bonescythe Helmet', 'Bonescythe Pauldrons', 'Bonescythe Breastplate', 'Bonescythe Bracers', 'Bonescythe Gauntlets', 'Bonescythe Waistguard', 'Bonescythe Legplates', 'Bonescythe Sabatons'], { one: { name: 'Bonescythe Dagger', weapon: 'dagger' } }),
  priest: suit('Vestments of Faith', ['Circlet of Faith', 'Shoulderpads of Faith', 'Robe of Faith', 'Bindings of Faith', 'Gloves of Faith', 'Belt of Faith', 'Leggings of Faith', 'Sandals of Faith'], { ranged: { name: 'Staff of Faith', weapon: 'staff' }, orb: { name: 'Orb of Faith' } }),
  warlock: suit('Plagueheart Raiment', ['Plagueheart Circlet', 'Plagueheart Shoulderpads', 'Plagueheart Robe', 'Plagueheart Bindings', 'Plagueheart Gloves', 'Plagueheart Belt', 'Plagueheart Leggings', 'Plagueheart Sandals'], { ranged: { name: 'Plagueheart Staff', weapon: 'staff' }, orb: { name: 'Plagueheart Orb' } }),
  paladin: suit('Redemption Armor', ['Redemption Headpiece', 'Redemption Spaulders', 'Redemption Tunic', 'Redemption Wristguards', 'Redemption Handguards', 'Redemption Girdle', 'Redemption Legguards', 'Redemption Boots'], { one: { name: 'Redemption Hammer', weapon: 'mace' }, shield: { name: 'Redemption Shield' }, two: { name: 'Redemption Greathammer', weapon: 'mace' } }),
  shaman: suit('The Earthshatterer', ['Earthshatter Headpiece', 'Earthshatter Spaulders', 'Earthshatter Tunic', 'Earthshatter Wristguards', 'Earthshatter Handguards', 'Earthshatter Girdle', 'Earthshatter Legguards', 'Earthshatter Boots'], { ranged: { name: 'Earthshatter Staff', weapon: 'staff' }, orb: { name: 'Earthshatter Orb' } }),
  druid: suit('Dreamwalker Raiments', ['Dreamwalker Headpiece', 'Dreamwalker Spaulders', 'Dreamwalker Tunic', 'Dreamwalker Wristguards', 'Dreamwalker Handguards', 'Dreamwalker Girdle', 'Dreamwalker Legguards', 'Dreamwalker Boots'], { one: { name: 'Dreamwalker Mace', weapon: 'mace' }, two: { name: 'Dreamwalker Greatmaul', weapon: 'mace' } }),
  dreadknight: NO_SET,
};
/** Tiers 4 to 10 (farSets.ts), their weapons, which WoW's sets have none of, called as their other pieces. */
const ARMS: Record<ClassId, readonly (readonly [ItemKind, string, WeaponType?])[]> = {
  knight: [['one', 'Blade', 'sword'], ['shield', 'Shield'], ['two', 'Warhammer', 'mace']], paladin: [['one', 'Hammer', 'mace'], ['shield', 'Shield'], ['two', 'Greathammer', 'mace']],
  rogue: [['one', 'Dagger', 'dagger']], archer: [['ranged', 'Bow', 'bow'], ['quiver', 'Quiver']], druid: [['one', 'Mace', 'mace'], ['two', 'Greatmaul', 'mace']],
  mage: [['ranged', 'Staff', 'staff'], ['orb', 'Orb']], priest: [['ranged', 'Staff', 'staff'], ['orb', 'Orb']], warlock: [['ranged', 'Staff', 'staff'], ['orb', 'Orb']], shaman: [['ranged', 'Staff', 'staff'], ['orb', 'Orb']],
  dreadknight: [['one', 'Runeblade', 'sword'], ['two', 'Greatsword', 'sword']],
};
const far = (sets: Record<ClassId, FarSet | null>) => Object.fromEntries(CLASSES.map(c => { const set = sets[c]; if (!set) return [c, NO_SET]; const [name, as, ...eight] = set, call = (s: string) => as.replace('*', s);
  return [c, suit(name, eight.map(call) as Eight, Object.fromEntries(ARMS[c].map(([k, n, w]) => [k, { name: call(n), ...(w ? { weapon: w } : {}) }])))]; })) as Record<ClassId, SetDef>;
/** The sets by tier, the first (Tier 0) to the last (Tier 10). */
export type SetTier = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12;
export const SETS: readonly Record<ClassId, SetDef>[] = [ZERO_SETS, FIRST_SETS, EPIC_SETS, WRATH_SETS, QIRAJI_SETS, NAXX_SETS, ...FAR_SETS.map(far)];
/** Whether a class has a set of a tier, and the tiers it has one of. */
export const hasSet = (cls: ClassId, tier: SetTier) => !!SETS[tier][cls].name;
export const tiersOf = (cls: ClassId): SetTier[] => SETS.map((_, t) => t as SetTier).filter(t => hasSet(cls, t));
/** What WoW calls each. */
export const TIER_NAMES = ['0', '0.5', '1', '2', '2.5', '3', '4', '5', '6', '7', '8', '9', '10'] as const;
const PIECES = new Map(SETS.flatMap((sets, tier) => CLASSES.flatMap(cls => Object.entries(sets[cls].pieces).map(([kind, p]) => [`${kind}:${p.name}`, { cls, tier: tier as SetTier }] as const))));
/** The sets' names before they took WoW's (2026-12-23), as every piece's had them: one saved then is its set's still, renamed as it loads (freshPiece). */
const WERE: readonly (readonly [string, ClassId, SetTier])[] = [
  ['Ashen Crown', 'knight', 2], ['Stormrunner', 'archer', 2], ['Starweaver', 'mage', 2], ['Shadowveil', 'rogue', 2], ['Dawnchoir', 'priest', 2], ['Hollow Pact', 'warlock', 2], ['Sunward Oath', 'paladin', 2], ['Earthcaller', 'shaman', 2], ['Grovewarden', 'druid', 2],
  ['of Renown', 'knight', 1], ['Beastwarden', 'archer', 1], ['Runeweaver', 'mage', 1], ['Gloammantle', 'rogue', 1], ['Hallowed', 'priest', 1], ['Gravemist', 'warlock', 1], ['Soultempered', 'paladin', 1], ['Thunderborn', 'shaman', 1], ['Primalheart', 'druid', 1],
];
const pieceOf = (it: Item | undefined) => it?.rarity === 'epic' || it?.rarity === 'blue' ? PIECES.get(`${it.kind}:${it.name}`) : undefined;
/** Whose class set an item is a piece of, if any's; and which of them. */
export const setOf = (it: Item | undefined): ClassId | undefined => pieceOf(it)?.cls;
export const setTier = (it: Item | undefined): SetTier | undefined => pieceOf(it)?.tier;
/** Whether an item is a piece of a class's set, not a blue or an epic that stands alone (those epics drop at any
 *  level and are just better blues: Steve 2026-12-23). */
export const isSetPiece = (it: Item) => !!pieceOf(it);
/** The class (bracket) an item counts as when filling in sets: a class set's piece its own, above every other. */
export const heldBracket = (it: Item) => { const p = pieceOf(it); return p ? EPIC.bracket[p.tier] : bracketOf(it.level); };
/** A set piece's key, as its look is collected under (profile.looks). */
export const pieceKey = (kind: string, tier: SetTier) => `${kind}:t${tier}`;
/** The pieces of a class's set still to find: those it doesn't hold (`have`: haveOf), nor better, less any in `skip`; and, with
 *  `looks` (every armour piece ever found), those never found, however good what you wear now (Steve 2026-12-24: "a reason to
 *  replay earlier rift levels - to collect missing set pieces", rifts then). */
export const epicsLeft = (cls: ClassId, have: Partial<Record<ItemKind, number>> = {}, skip: ItemKind[] = [], tier: SetTier = 2, looks?: string[]): ItemKind[] =>
  (Object.keys(SETS[tier][cls].pieces) as ItemKind[]).filter(k => ((have[k] ?? -1) < EPIC.bracket[tier] || (!!looks && ARMOUR_KINDS.includes(k) && !looks.includes(pieceKey(k, tier)))) && !skip.includes(k));
/** A set piece as it's made now: one saved under its set's old name, or found when its set gave less, brought up. (For an hour
 *  Tier 0.5 was the blue set of levels 50 to 60: a blue piece of it is Tier 0's now.) */
export const freshPiece = (it: Item): Item => {
  const w = it.rarity === 'epic' && it.level === EPIC.level ? WERE.find(([was, cls, tier]) => it.name.includes(was) && SETS[tier][cls].pieces[it.kind]) : undefined, p = pieceOf(it) ?? (w && { cls: w[1], tier: w[2] });
  return p ? epicItem(p.cls, it.kind, it.id, it.rarity === 'blue' ? 0 : p.tier) : it;
};
/** A piece of a class's set (Tier 0's blue, the rest epic): item level 60, `EPIC.budget` × a green's points in its main attribute and Stamina
 *  (60/40), a weapon's or armour's base of the level. */
export function epicItem(cls: ClassId, kind: ItemKind, id: number, tier: SetTier = 2): Item {
  const p = SETS[tier][cls].pieces[kind]!, level = EPIC.level, material: ArmourType | undefined = ARMOUR_KINDS.includes(kind) ? ARMOUR_OF[cls] : undefined;
  const points = Math.round(LOOT.budget(level) * (LOOT.weight[kind] ?? 1) * EPIC.budget[tier]), main = Math.round(points * 0.6);
  const item: Item = { id, kind, name: p.name, level, rarity: tier ? 'epic' : 'blue', suffixes: [], stats: { [PRIMARY[cls]]: main, sta: points - main } };
  if (p.weapon) { item.weapon = p.weapon; item.damage = ratingFor(level); }
  if (material && material !== 'plate') item.material = material;
  if (ARMOUR_SHARE[kind]) item.armour = armourFor(kind, level, material);
  return item;
}

/** A character's gear from before bracers and belts (2026-12-24: six armour pieces, as strong together as the eight are now): a piece
 *  as it's shared out today, and the bracers or belt to go with one. A set's pieces are brought up by freshPiece. */
const spread = (stats: Item['stats'], k: number) => Object.fromEntries(Object.entries(stats).map(([s, v]) => [s, Math.max(1, Math.round((v as number) * k))]));
export const sharedOut = (it: Item): Item => isSetPiece(it) || !ARMOUR_KINDS.includes(it.kind) ? it : { ...it, armour: armourFor(it.kind, it.level, armourType(it)), stats: spread(it.stats, LOOT.weight[it.kind]!) };
export function matching(it: Item, kind: 'wrists' | 'waist', id: number, cls: ClassId): Item {
  const tier = setTier(it), owner = setOf(it), material = armourType(it)!;
  if (tier !== undefined && owner) return epicItem(owner, kind, id, tier);
  const noun = (material === 'leather' ? BLUE_LEATHER : material === 'cloth' ? BLUE_CLOTH : material === 'mail' ? BLUE_MAIL : BLUE_NOUNS)[kind][0];
  return { ...it, id, kind, name: it.suffixes.length > 1 ? it.name.replace(/\S+$/, noun) : `${baseName(kind, it.level, undefined, material, cls)}${it.suffixes[0] ? ` ${it.suffixes[0]}` : ''}`,
    armour: armourFor(kind, it.level, material), stats: spread(it.stats, LOOT.weight[kind]! / LOOT.weight[it.kind]!) };
}

export type Rarity = 'poor' | 'green' | 'blue' | 'epic';
export interface Item {
  id: number; kind: ItemKind; name: string; level: number; rarity?: Rarity;
  weapon?: WeaponType; // weapons: sword, axe, mace, spear, bow, crossbow, staff or wand
  material?: ArmourType; // armour pieces: plate (the default: items from before leather), leather or cloth
  armour?: number; // armour pieces and shields: base armour
  damage?: number; // weapons: damage rating
  suffixes: string[]; // one (green) or two (blue, epic; a set piece none)
  stats: Partial<Record<Stat, number>>; // attribute points, from the suffixes
  count?: number; // junk: how many are in the stack (none: one; at most BAG.stack)
  value?: number; // junk: what a merchant pays for it (the whole stack), in copper (gear's is worked out: sellPrice)
  icon?: string; // junk: its icon (`j_*` in src/ui/gameIcons.ts)
}
/** What a merchant pays for an item, in copper (MONEY): junk its own worth; gear by its item level and rarity. */
export const sellPrice = (it: Item) => it.kind === 'junk' ? it.value ?? 1
  : Math.max(1, Math.round(MONEY.green(it.level) * (it.rarity === 'poor' ? MONEY.poor : it.rarity === 'blue' ? MONEY.blue : it.rarity === 'epic' ? MONEY.epic : 1)));
/** Rarity colours, WoW-style: green uncommon, blue rare. */
export const RARITY_COLOUR: Record<Rarity, number> = { poor: 0x9d9d9d, green: 0x1eff00, blue: 0x2a8cff, epic: 0xa335ee };
/** What a new character starts with: a poor (grey) sword and shield (the Knight), bow (the Archer) or wand (the Mage). */
export const starterGear = (cls: ClassId = 'knight'): Partial<Record<GearSlot, Item>> => cls === 'shaman' ? {
  ranged: { id: 2, kind: 'ranged', name: 'Gnarled Staff', level: 1, rarity: 'poor', weapon: 'staff', damage: ratingFor(1), suffixes: [], stats: {} },
} : cls === 'paladin' ? {
  main: { id: 1, kind: 'one', name: 'Worn Mace', level: 1, rarity: 'poor', weapon: 'mace', damage: ratingFor(1), suffixes: [], stats: {} },
  shield: { id: 2, kind: 'shield', name: 'Battered Buckler', level: 1, rarity: 'poor', armour: Math.round(armourFor('shield', 1) * 0.6), suffixes: [], stats: {} },
} : cls === 'dreadknight' ? {
  main: { id: 1, kind: 'one', name: 'Pitted Sword', level: 1, rarity: 'poor', weapon: 'sword', damage: ratingFor(1), suffixes: [], stats: {} },
} : cls === 'druid' ? {
  main: { id: 1, kind: 'one', name: 'Worn Mace', level: 1, rarity: 'poor', weapon: 'mace', damage: ratingFor(1), suffixes: [], stats: {} },
} : isCaster(cls) ? {
  ranged: { id: 2, kind: 'ranged', name: 'Cracked Wand', level: 1, rarity: 'poor', weapon: 'wand', damage: ratingFor(1), suffixes: [], stats: {} },
} : cls === 'rogue' ? {
  main: { id: 1, kind: 'one', name: 'Worn Dagger', level: 1, rarity: 'poor', weapon: 'dagger', damage: ratingFor(1), suffixes: [], stats: {} },
} : cls === 'archer' ? {
  ranged: { id: 2, kind: 'ranged', name: 'Warped Shortbow', level: 1, rarity: 'poor', weapon: 'bow', damage: ratingFor(1), suffixes: [], stats: {} },
} : {
  main: { id: 1, kind: 'one', name: 'Worn Shortsword', level: 1, rarity: 'poor', weapon: 'sword', damage: ratingFor(1), suffixes: [], stats: {} },
  shield: { id: 2, kind: 'shield', name: 'Battered Buckler', level: 1, rarity: 'poor', armour: Math.round(armourFor('shield', 1) * 0.6), suffixes: [], stats: {} },
};

/** Roll an item (a green unless asked for a blue or an epic) on run level `run`: item levels span the six character levels that
 *  run level is meant for (run level 1: item levels 1–6, run level 2: 7–12…). Returns the item and the new seed. */
/** The set to collect at `level` (the Character screen's counter): your level's class (bracket) of gear, and how many of
 *  the kinds that drop for you then you hold in it or better (worn or in the bag). */
export function setProgress(items: (Item | undefined)[], cls: ClassId, level: number): { name: string; have: number; of: number } {
  const b = bracketOf(level), have = haveOf(items, cls);
  const kinds = DROPS[cls].map(([k]) => k).filter(k => dropsAt(k, level));
  return { name: BRACKETS_OF[cls][b], have: kinds.filter(k => (have[k] ?? -1) >= b).length, of: kinds.length };
}
/** `charLevel`: two-handed weapons only drop once you can use them (two-handed is learned at level 10). `cls`: whose
 *  run it is: every drop is made for that class. `have`: the best class of each kind you hold (haveOf): kinds missing
 *  in the dropping item's class come `LOOT.missing` times as often. From level EPIC.from a blue is a piece of the class's Tier 0
 *  you don't hold, then (`looks`: every armour piece ever found) one never found though you wear better, till you've had all of them. */
export function rollItem(seed: number, base: number, id: number, rarity: Rarity = 'green', charLevel = 99, cls: ClassId = 'knight', have?: Partial<Record<ItemKind, number>>, starter = false, looks?: string[]): [Item, number] {
  let s = seed;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const pick = <T>(xs: T[]) => xs[Math.floor(r() * xs.length)];
  const forCls = cls;
  const rolled = Math.min(MAX_LEVEL, Math.max(1, base) + Math.floor(r() * 6)); // (from the bottom of the mobs' band: mobBase)
  if (rarity === 'blue' && charLevel >= EPIC.from && bracketOf(base + 5) === bracketOf(EPIC.level)) {
    const need = epicsLeft(cls, have, [], 0), left = need.length ? need : epicsLeft(cls, have, [], 0, looks);
    if (left.length) return [epicItem(cls, pick(left), id, 0), s];
  }
  const level = starter ? Math.min(rolled, LOOT.starterBelow - 1) : rolled; // (`starter`: a Recruit's piece, one you're missing if any)
  const want = bracketOf(level);
  const all = DROPS[forCls].filter(([k]) => dropsAt(k, charLevel));
  const missing = all.filter(([k]) => have && (have[k] ?? -1) < want);
  const drops = starter && missing.length ? missing : all.map(([k, x]): [ItemKind, number] => [k, x * (have && (have[k] ?? -1) < want ? LOOT.missing : 1)]);
  let w = r() * drops.reduce((a, [, x]) => a + x, 0), kind: ItemKind = 'head';
  for (const [k, x] of drops) { if ((w -= x) < 0) { kind = k; break; } }
  const mine = (xs: WeaponType[]) => xs.filter(x => CLASS_GEAR[forCls].weapons.includes(x));
  const weapon = kind === 'one' ? pick(mine(ONE_TYPES)) : kind === 'two' ? pick(mine(TWO_TYPES)) : kind === 'ranged' ? pick(mine(RANGED_TYPES)) : undefined;
  const material: ArmourType | undefined = ARMOUR_KINDS.includes(kind) ? ARMOUR_OF[forCls] : undefined;
  const fine = rarity === 'blue' || rarity === 'epic', share1 = LOOT.budget(level) * (LOOT.weight[kind] ?? 1), bluePoints = Math.round(share1 * LOOT.blue);
  const points = rarity === 'epic' ? Math.max(bluePoints + 1, Math.round(share1 * LOOT.epic)) : rarity === 'blue' ? Math.max(1, bluePoints) : Math.max(1, Math.round(share1)); // (an epic always beats a blue, small as the numbers are at first)
  // The suffixes: one, or two different ones, each with an even share of the points, split between its attributes
  // (35–65% to the first).
  const pool = PRIMARY[forCls] === 'int' ? MAGE_SUFFIXES : SUFFIXES; // (the casters' gear: Intellect for Strength)
  const sufs = [pick(pool)];
  if (fine) { let b = pick(pool); while (b === sufs[0]) b = pick(pool); sufs.push(b); }
  const stats: Partial<Record<Stat, number>> = {};
  sufs.forEach((suf, i) => {
    const share = fine ? (i === 0 ? Math.ceil(points / 2) : Math.floor(points / 2)) : points;
    if (suf.stats.length === 1) { stats[suf.stats[0]] = (stats[suf.stats[0]] ?? 0) + share; return; }
    const a = Math.min(share, Math.max(1, Math.round(share * (0.35 + r() * 0.3))));
    stats[suf.stats[0]] = (stats[suf.stats[0]] ?? 0) + a;
    if (share - a > 0) stats[suf.stats[1]] = (stats[suf.stats[1]] ?? 0) + share - a;
  });
  const b = bracketOf(level);
  const name = fine
    ? weapon ? `${pick(ROOTS[b])}${pick(WEAPON_TAILS[weapon])}` : kind === 'quiver' ? `${pick(ROOTS[b])}${pick(['fletch', 'flight', 'feather', 'shaft'])} Quiver`
      : kind === 'orb' ? `${pick(ROOTS[b])}${pick(['glow', 'light', 'heart', 'eye'])} Orb` : `${pick(ROOTS[b])}${pick(TAILS)} ${pick((material === 'leather' ? BLUE_LEATHER : material === 'cloth' ? BLUE_CLOTH : material === 'mail' ? BLUE_MAIL : BLUE_NOUNS)[kind as ArmourKind])}`
    : `${baseName(kind, level, weapon, material, forCls)} ${sufs[0].name}`;
  const item: Item = { id, kind, name, level, suffixes: sufs.map(x => x.name), stats };
  if (fine) item.rarity = rarity;
  if (weapon) { item.weapon = weapon; item.damage = ratingFor(level); }
  if (material === 'leather' || material === 'cloth' || material === 'mail') item.material = material;
  if (ARMOUR_SHARE[kind]) item.armour = armourFor(kind, level, material);
  return [item, s];
}

/** An item's attributes (and base armour) as effects, for a class (what each attribute gives depends on it). */
export function itemFx(it: Item, cls: ClassId = 'knight'): Effects {
  const out: Effects = {};
  const add = (e: Effects, n: number) => { for (const [k, x] of Object.entries(e)) out[k as keyof Effects] = (out[k as keyof Effects] ?? 0) + (x as number) * n; };
  for (const [k, v] of Object.entries(it.stats)) add(CLASS_STAT_FX[cls][k as Stat] ?? {}, v as number);
  if (it.armour) add({ armour: 1 }, it.armour);
  return out;
}
const sum = (fxs: Effects[]) => { const out: Effects = {}; for (const e of fxs) for (const [k, x] of Object.entries(e)) out[k as keyof Effects] = (out[k as keyof Effects] ?? 0) + (x as number); return out; };

/** What a style fights with: its weapons' stats, the weapon type that sets the swings, and the damage rating (both
 *  weapons' average when dual wielding). With no weapon in the main hand he uses his own sword (a Recruit's Sword's
 *  rating at level 1) and his own shield. */
export interface StyleKit { fx: Effects; weapon: WeaponType; rating: number; off?: WeaponType; block?: number; set?: SetCount } // (set: how many of its weapons are the class's set's: sets.ts)
/** The Archer's or Mage's ranged weapon: its type (bow, crossbow, staff or wand) and damage rating. */
export interface RangedKit { weapon: WeaponType; rating: number }
/** Everything worn, as the run needs it: the class, the armour's effects (and the ranged weapon's attributes, worn in
 *  every style), each available style, and the ranged weapon. */
export interface Kit { cls?: ClassId; armour: Effects; styles: Partial<Record<Style, StyleKit>>; ranged?: RangedKit; set?: SetCount } // (set: how many pieces of each of the class's sets are worn, bar the styles' weapons)
export type SetCount = number[]; // (by tier: SETS)
export const OWN_RATING = ratingFor(1);
/** A shield's chance to block: 10%, +1% for each class above Recruit's (his own shield counts as Recruit's). */
export const SHIELD_BLOCK = { base: 0.1, per: 0.01 };
/** Only what the class can use counts (anything else worn, from an old save, is ignored). */
export function kitOf(worn: Partial<Record<GearSlot, Item>>, cls: ClassId = 'knight', level = 99, skills?: readonly string[]): Kit {
  const ok = (it: Item | undefined) => (it && usable(cls, it) ? it : undefined), fx = (it: Item) => itemFx(it, cls);
  const ranged = ok(worn.ranged);
  const inSet = (its: (Item | undefined)[]) => SETS.map((_, t) => its.filter(it => setOf(it) === cls && setTier(it) === t).length);
  const always = [...ARMOUR_SLOTS.map(s => ok(worn[s])), ranged, worn.quiver && usable(cls, worn.quiver, level, skills) ? worn.quiver : undefined], set = inSet(always);
  const armour = sum(always.filter((x): x is Item => !!x).map(fx)); // (her bow and quiver, or staff and orb: worn in every style)
  if (isRanged(cls)) {
    // The Archer (and the Mage): one style (no melee weapons), her bow (or crossbow, staff, wand) its weapon.
    const r: RangedKit = { weapon: ranged?.weapon ?? (cls === 'shaman' ? 'staff' : isCaster(cls) ? 'wand' : 'bow'), rating: ranged?.damage ?? OWN_RATING };
    return { cls, armour, styles: { shield: { fx: {}, weapon: r.weapon, rating: r.rating, block: 0 } }, ranged: r, set };
  }
  const main = ok(worn.main), off = ok(worn.off), shield = ok(worn.shield), two = ok(worn.two);
  const own: WeaponType = cls === 'paladin' || cls === 'druid' ? 'mace' : 'sword';
  const styles: Kit['styles'] = {
    shield: { fx: sum([main, shield].filter((x): x is Item => !!x).map(fx)), weapon: main?.weapon ?? own, rating: main?.damage ?? OWN_RATING, block: NO_BLOCK.includes(cls) ? 0 : SHIELD_BLOCK.base + SHIELD_BLOCK.per * (shield ? bracketOf(shield.level) : 0) }, // (the Rogue: one blade, no shield, no block)
  };
  if (two) styles.two = { fx: fx(two), weapon: two.weapon ?? 'sword', rating: two.damage ?? OWN_RATING };
  if (off) styles.dual = { fx: sum([main, off].filter((x): x is Item => !!x).map(fx)), weapon: main?.weapon ?? own, off: off.weapon ?? own, rating: Math.round(((main?.damage ?? OWN_RATING) + (off.damage ?? OWN_RATING)) / 2) };
  if (styles.shield) styles.shield.set = inSet([main, shield]);
  if (styles.two) styles.two.set = inSet([two]);
  if (styles.dual) styles.dual.set = inSet([main, off]);
  for (const st of STYLES) if (!(STYLES_OF[cls] ?? STYLES).includes(st)) delete styles[st]; // (the Rogue: no two-handers; the Paladin and Druid: never two weapons at once)
  return { cls, armour, styles, set };
}
/** The effects of what's worn in a style. */
export const gearFxOf = (kit: Kit, style: Style): Effects => sum([kit.armour, kit.styles[style]?.fx ?? kit.styles.shield!.fx]);
/** The styles you can switch between, in order (sword and shield always; the others from `styleLevel`). */
export const stylesOf = (kit: Kit, level = 99, skills?: readonly string[]): Style[] => STYLES.filter(s => kit.styles[s] && level >= styleLevel(kit.cls, s) && (s === 'shield' || holds(skills, s)));

/** An item's attributes, for showing: "+5 Strength, +3 Stamina". */
export const statLine = (it: Item) => (Object.entries(it.stats) as [Stat, number][]).map(([k, v]) => statText(k, v)).join(', ');
/** Its base line: "48 Armour" or "Damage 14". */
export const baseLine = (it: Item) => (it.damage ? `Damage ${it.damage}` : it.armour ? `${it.armour} Armour` : '');
/** A rough worth, for comparing items in the same slot. */
export const score = (it: Item) => Object.values(it.stats).reduce((a, b) => a + b, 0) + (it.armour ?? 0) / 3 + (it.damage ?? 0) / 2;

/** Items saved before plate (a single weapon slot), or with this morning's direct stats: the same item in today's
 *  terms: its slot (the old weapon slot is the main hand), item level and points, as attributes (Damage → Strength,
 *  Health → Stamina, Crit → Agility, Regen → Spirit; armour, damage reduction and block → Stamina, attack speed and crit
 *  damage → Agility, stagger → Strength), with its class's base armour or damage. */
const BACK: Record<string, Stat> = { str: 'str', sta: 'sta', agi: 'agi', spi: 'spi', int: 'int', damage: 'str', hp: 'sta', crit: 'agi', regen: 'spi', armour: 'sta', resist: 'sta', block: 'sta', haste: 'agi', critDmg: 'agi', stagger: 'str' };
export function upgradeItem(old: Record<string, unknown>): Item | null {
  if (typeof old !== 'object' || !old || typeof old.level !== 'number' || typeof old.name !== 'string') return null;
  const stats: Partial<Record<Stat, number>> = {};
  for (const [k, v] of Object.entries((old.stats ?? {}) as Record<string, number>)) if (BACK[k]) stats[BACK[k]] = (stats[BACK[k]] ?? 0) + v;
  if (old.kind) return freshPiece({ ...(old as unknown as Item), name: nowNamed(old.name), stats });
  const slotMap: Record<string, ItemKind> = { weapon: 'one', head: 'head', chest: 'chest', hands: 'hands', legs: 'legs', feet: 'feet' };
  const kind = slotMap[old.slot as string];
  if (!kind) return null;
  const level = old.level;
  const it: Item = { id: old.id as number, kind, name: nowNamed(old.name), level, suffixes: [], stats };
  if (old.rarity === 'blue') it.rarity = 'blue';
  if (kind === 'one') { it.weapon = /axe|splitter|cleaver/i.test(old.name) ? 'axe' : /hammer|bringer/i.test(old.name) ? 'mace' : 'sword'; it.damage = ratingFor(level); }
  if (ARMOUR_SHARE[kind]) it.armour = armourFor(kind, level);
  return it;
}
