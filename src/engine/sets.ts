// What each class's level 60 set does when enough of it is worn (Steve 2026-12-23: "The change in abilities comes from
// set pieces"): at 2, 4 and 6 pieces one of the class's skills changes. Each bonus is made of parts, all worked by
// `empower` in sim.ts as its skill lands. Damage is in units of a normal swing or shot, as the skills' (skills.ts), at
// the skill's own rank. The skills are ones each class's suggested set of buttons uses at 60 (src/ui/loadout.ts).
import type { ClassId, Kit, Style } from './loot';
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
/** How many pieces of the class's set count in a style: the armour (and a bow, staff, quiver or orb), and the style's own weapons. */
export const setCount = (kit: Kit, style: Style): number => (kit.set ?? 0) + (kit.styles[style]?.set ?? 0);
/** What the set does to `skill`, with what's worn. */
export const setBonusOf = (cls: ClassId, kit: Kit, style: Style, skill: AbilityId): SetBonus | undefined => {
  const n = setCount(kit, style);
  return n < 2 ? undefined : SET_BONUSES[cls].find(b => b.skill === skill && n >= b.at);
};
