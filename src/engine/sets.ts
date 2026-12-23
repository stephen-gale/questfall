// What each class's level 60 sets do when enough of one is worn (Steve 2026-12-23: "The change in abilities comes from
// set pieces"): the first set changes a skill at 3 and 6 pieces, the bigger one at 2, 4 and 6. Each bonus is made of parts, all worked by
// `empower` in sim.ts as its skill lands. Damage is in units of a normal swing or shot, as the skills' (skills.ts), at
// the skill's own rank. The skills are ones each class's suggested set of buttons uses at 60 (src/ui/loadout.ts).
import type { ClassId, Kit, SetTier, Style } from './loot';
import type { GroundDef } from './skills';
import type { AbilityId } from './tuning';

/** What bursts where the skill lands, on everything within `radius` m. */
export interface BurstDef {
  radius: number; damage?: number;
  again?: number; // it comes this long after (s), as the skill struck twice
  pull?: true; // drags them in to the middle (not a boss)
  spread?: true; // the skill's own damage over time takes hold of them all
}
export interface SetBonus {
  at: number; // pieces worn
  skill: AbilityId;
  line: string; // what it does to the skill, on the item
  colour: number;
  burst?: BurstDef; ground?: GroundDef;
  heal?: number; // a share of your most health
}
const FIRE: GroundDef = { ticks: 5, every: 0.8, radius: 3, damage: 0.15 };
/** How hard a pull drags: a knock's speed for each metre to go (a knock dies away over a moment). */
export const SET_PULL = 4.9;

export const SET_BONUSES: Record<ClassId, readonly SetBonus[]> = {
  knight: [
    { at: 2, skill: 'rend', colour: 0xe03030, line: 'Rend takes hold of everything near your target', burst: { radius: 5, spread: true } },
    { at: 4, skill: 'mortalstrike', colour: 0xff7a20, line: 'Mortal Strike splits the ground, and it burns', ground: FIRE },
    { at: 6, skill: 'whirlwind', colour: 0xd0e0ff, line: 'Whirlwind drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  ],
  archer: [
    { at: 2, skill: 'sting', colour: 0x70d040, line: 'Poison Sting leaves a pool of venom', ground: FIRE },
    { at: 4, skill: 'aimedshot', colour: 0xffe0a0, line: 'Aimed Shot splinters into everything near your target', burst: { radius: 4, damage: 0.9 } },
    { at: 6, skill: 'explosiveshot', colour: 0xff7a20, line: 'Explosive Shot goes off twice', burst: { radius: 3.5, damage: 0.7, again: 0.5 } },
  ],
  mage: [
    { at: 2, skill: 'ignite', colour: 0xff7a20, line: 'Ignite takes hold of everything near your target', burst: { radius: 6, spread: true } },
    { at: 4, skill: 'blizzard', colour: 0x80d0ff, line: 'Blizzard drags enemies in to its middle', burst: { radius: 7, damage: 0.3, pull: true } },
    { at: 6, skill: 'flamestrike', colour: 0xff7a20, line: 'Flamestrike strikes twice', burst: { radius: 4, damage: 0.6, again: 0.6 } },
  ],
  rogue: [
    { at: 2, skill: 'garrote', colour: 0xe03030, line: 'Garrote takes hold of everything near your target', burst: { radius: 5, spread: true } },
    { at: 4, skill: 'rupture', colour: 0xe03030, line: 'Rupture leaves a pool of burning blood', ground: FIRE },
    { at: 6, skill: 'envenom', colour: 0x70d040, line: 'Envenom bursts over everything near your target', burst: { radius: 4, damage: 0.9 } },
  ],
  priest: [
    { at: 2, skill: 'swpain', colour: 0xa060ff, line: 'Shadow Word: Pain takes hold of everything near your target', burst: { radius: 6, spread: true } },
    { at: 4, skill: 'devouringplague', colour: 0xa060ff, line: 'Devouring Plague fouls the ground', ground: FIRE },
    { at: 6, skill: 'halo', colour: 0xffe890, line: 'Halo rings out twice', burst: { radius: 8, damage: 0.9, again: 0.6 } },
  ],
  warlock: [
    { at: 2, skill: 'immolate', colour: 0xff7a20, line: 'Immolate explodes on everything near your target', burst: { radius: 3.5, damage: 0.45 } },
    { at: 4, skill: 'curseofagony', colour: 0xa060ff, line: 'Curse of Agony takes hold of everything near your target', burst: { radius: 6, spread: true } },
    { at: 6, skill: 'seedofcorruption', colour: 0x90ff50, line: 'Seed of Corruption bursts twice', burst: { radius: 4.5, damage: 0.6, again: 0.6 } },
  ],
  paladin: [
    { at: 2, skill: 'consecration', colour: 0xffe890, line: 'Consecration erupts as it is laid', burst: { radius: 4.5, damage: 0.7 } },
    { at: 4, skill: 'avengersshield', colour: 0xffc040, line: "Avenger's Shield leaves the ground burning", ground: FIRE },
    { at: 6, skill: 'divinestorm', colour: 0xffe890, line: 'Divine Storm drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  ],
  shaman: [
    { at: 2, skill: 'flameshock', colour: 0xff7a20, line: 'Flame Shock takes hold of everything near your target', burst: { radius: 6, spread: true } },
    { at: 4, skill: 'lavaburst', colour: 0xff5a10, line: 'Lava Burst leaves the ground molten', ground: { ...FIRE, damage: 0.22 } },
    { at: 6, skill: 'magmatotem', colour: 0xff7a20, line: 'Magma Totem erupts as it is planted', burst: { radius: 4.5, damage: 0.8 } },
  ],
  druid: [
    { at: 2, skill: 'rake', colour: 0xe03030, line: 'Rake takes hold of everything near your target', burst: { radius: 5, spread: true } },
    { at: 4, skill: 'mangle', colour: 0x70d050, line: 'Mangle heals you', heal: 0.05 },
    { at: 6, skill: 'thrash', colour: 0x70d050, line: 'Thrash leaves the ground thick with thorns', ground: { ...FIRE, radius: 4 } },
  ],
};
/** The first set's (WoW's Tier 0.5): other skills than the bigger set's, or the same ones otherwise, so pieces of both help. */
export const FIRST_BONUSES: Record<ClassId, readonly SetBonus[]> = {
  knight: [
    { at: 3, skill: 'heroicleap', colour: 0xff7a20, line: 'Heroic Leap leaves the ground burning', ground: FIRE },
    { at: 6, skill: 'bladestorm', colour: 0xd0e0ff, line: 'Bladestorm drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  ],
  archer: [
    { at: 3, skill: 'explosiveshot', colour: 0xff7a20, line: 'Explosive Shot leaves the ground burning', ground: FIRE },
    { at: 6, skill: 'chimerashot', colour: 0x70d040, line: 'Chimera Shot bursts over everything near your target', burst: { radius: 4.5, damage: 1.1 } },
  ],
  mage: [
    { at: 3, skill: 'coneofcold', colour: 0x80d0ff, line: 'Cone of Cold strikes twice', burst: { radius: 5.5, damage: 0.5, again: 0.5 } },
    { at: 6, skill: 'meteor', colour: 0xff5a10, line: 'Meteor leaves the ground molten', ground: { ...FIRE, radius: 5, damage: 0.3 } },
  ],
  rogue: [
    { at: 3, skill: 'shadowstep', colour: 0xa060ff, line: 'Shadowstep bursts over everything where you appear', burst: { radius: 4, damage: 0.6 } },
    { at: 6, skill: 'killingspree', colour: 0xe03030, line: 'Killing Spree heals you', heal: 0.2 },
  ],
  priest: [
    { at: 3, skill: 'penance', colour: 0xffe890, line: 'Penance bursts over everything near your target', burst: { radius: 4, damage: 0.5 } },
    { at: 6, skill: 'mindsear', colour: 0xa060ff, line: 'Mind Sear drags enemies in to its middle', burst: { radius: 7, damage: 0.4, pull: true } },
  ],
  warlock: [
    { at: 3, skill: 'chaosbolt', colour: 0x90ff50, line: 'Chaos Bolt leaves the ground burning', ground: FIRE },
    { at: 6, skill: 'corruption', colour: 0xa060ff, line: 'Corruption takes hold of everything near your target', burst: { radius: 6, spread: true } },
  ],
  paladin: [
    { at: 3, skill: 'crusaderstrike', colour: 0xffe890, line: 'Crusader Strike bursts over everything near your target', burst: { radius: 3.5, damage: 0.45 } },
    { at: 6, skill: 'avengingwrath', colour: 0xffc040, line: 'Avenging Wrath erupts all round you', burst: { radius: 6, damage: 1.4 } },
  ],
  shaman: [
    { at: 3, skill: 'thunderstorm', colour: 0x80b0ff, line: 'Thunderstorm strikes twice', burst: { radius: 5.5, damage: 0.4, again: 0.5 } },
    { at: 6, skill: 'earthquake', colour: 0xc89050, line: 'Earthquake drags enemies in to its middle', burst: { radius: 7, damage: 0.4, pull: true } },
  ],
  druid: [
    { at: 3, skill: 'wildcharge', colour: 0x70d050, line: 'Wild Charge bursts over everything where you land', burst: { radius: 4, damage: 0.6 } },
    { at: 6, skill: 'berserk', colour: 0xffa040, line: 'Berserk drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  ],
};
/** Each set's bonuses, the first's then the bigger's (SETS in loot.ts). */
export const BONUSES = [FIRST_BONUSES, SET_BONUSES] as const;
/** How many pieces of one of the class's sets count in a style: the armour (and a bow, staff, quiver or orb), and the style's own weapons. */
export const setCount = (kit: Kit, style: Style, tier: SetTier = 1): number => (kit.set?.[tier] ?? 0) + (kit.styles[style]?.set?.[tier] ?? 0);
/** What the sets do to `skill`, with what's worn: a bonus from each at most. */
export const setBonusesOf = (cls: ClassId, kit: Kit, style: Style, skill: AbilityId): SetBonus[] =>
  ([0, 1] as const).flatMap(tier => { const n = setCount(kit, style, tier); return n < 2 ? [] : BONUSES[tier][cls].filter(b => b.skill === skill && n >= b.at); });
