// What each class's level 60 sets do when enough of one is worn (Steve 2026-12-23: "The change in abilities comes from
// set pieces"): Tiers 0, 0.5 and 2.5 change a skill at 3 and 6 (2.5: 3 and 5) pieces, the rest at 2, 4 and 6. Each bonus is made of parts, all worked by
// `empower` in sim.ts as its skill lands. Damage is in units of a normal swing or shot, as the skills' (skills.ts), at
// the skill's own rank. The skills are ones each class's suggested set of buttons uses at 60 (src/ui/loadout.ts).
import { FAR_BONUSES } from './farSets';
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
  deathknight: [
    { at: 2, skill: 'blightstrike', colour: 0x90d040, line: 'Blight Strike takes hold of everything near your target', burst: { radius: 5, spread: true } },
    { at: 4, skill: 'runebreaker', colour: 0x60c0ff, line: 'Runebreaker heals you', heal: 0.05 },
    { at: 6, skill: 'plaguebolt', colour: 0x90d040, line: 'Plague Bolt fouls the ground', ground: { ...FIRE, radius: 4 } },
  ],
};
/** Tier 0's: the first a character meets, on the skills they use most. */
export const ZERO_BONUSES: Record<ClassId, readonly SetBonus[]> = {
  knight: [
    { at: 3, skill: 'cleave', colour: 0xd0e0ff, line: 'Cleave strikes twice', burst: { radius: 4, damage: 0.4, again: 0.4 } },
    { at: 6, skill: 'thunderclap', colour: 0xff7a20, line: 'Thunder Clap leaves the ground burning', ground: { ...FIRE, radius: 4 } },
  ],
  archer: [
    { at: 3, skill: 'arcane', colour: 0xa060ff, line: 'Arcane Shot leaves the ground burning', ground: FIRE },
    { at: 6, skill: 'aimedshot', colour: 0xffe0a0, line: 'Aimed Shot drags enemies in to your target', burst: { radius: 6, damage: 0.4, pull: true } },
  ],
  mage: [
    { at: 3, skill: 'fireblast', colour: 0xff7a20, line: 'Fire Blast strikes twice', burst: { radius: 3.5, damage: 0.4, again: 0.4 } },
    { at: 6, skill: 'flamestrike', colour: 0xff7a20, line: 'Flamestrike drags enemies in to its middle', burst: { radius: 7, damage: 0.4, pull: true } },
  ],
  rogue: [
    { at: 3, skill: 'sinister', colour: 0xe03030, line: 'Sinister Strike heals you', heal: 0.05 },
    { at: 6, skill: 'bladeflurry', colour: 0xd0e0ff, line: 'Blade Flurry bursts over everything round you', burst: { radius: 5, damage: 0.9 } },
  ],
  priest: [
    { at: 3, skill: 'mindblast', colour: 0xa060ff, line: 'Mind Blast strikes twice', burst: { radius: 3.5, damage: 0.4, again: 0.4 } },
    { at: 6, skill: 'swdeath', colour: 0xa060ff, line: 'Shadow Word: Death strikes twice', burst: { radius: 4, damage: 0.6, again: 0.5 } },
  ],
  warlock: [
    { at: 3, skill: 'shadowbolt', colour: 0xa060ff, line: 'Shadow Bolt fouls the ground', ground: FIRE },
    { at: 6, skill: 'seedofcorruption', colour: 0x90ff50, line: 'Seed of Corruption heals you', heal: 0.08 },
  ],
  paladin: [
    { at: 3, skill: 'judgement', colour: 0xffe890, line: 'Judgement heals you', heal: 0.05 },
    { at: 6, skill: 'divinestorm', colour: 0xffe890, line: 'Divine Storm strikes twice', burst: { radius: 5, damage: 0.5, again: 0.5 } },
  ],
  shaman: [
    { at: 3, skill: 'lightningbolt', colour: 0x80b0ff, line: 'Lightning Bolt strikes twice', burst: { radius: 3.5, damage: 0.4, again: 0.4 } },
    { at: 6, skill: 'lavaburst', colour: 0xff5a10, line: 'Lava Burst drags enemies in to your target', burst: { radius: 6, damage: 0.4, pull: true } },
  ],
  druid: [
    { at: 3, skill: 'claw', colour: 0xe03030, line: 'Claw heals you', heal: 0.05 },
    { at: 6, skill: 'swipe', colour: 0x70d050, line: 'Swipe drags enemies in to you', burst: { radius: 7, damage: 0.3, pull: true } },
  ],
  deathknight: [
    { at: 3, skill: 'rimestrike', colour: 0x80d8ff, line: 'Rime Strike heals you', heal: 0.05 },
    { at: 6, skill: 'marrowcleave', colour: 0xd8d0b8, line: 'Marrow Cleave drags enemies in to you', burst: { radius: 7, damage: 0.3, pull: true } },
  ],
};
/** Tier 0.5's: other skills than Tier 1's, or the same ones otherwise, so pieces of both help. */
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
  deathknight: [
    { at: 3, skill: 'hoarblast', colour: 0x80d8ff, line: 'Hoarblast leaves the ground frozen', ground: FIRE },
    { at: 6, skill: 'barrowlegion', colour: 0x90d040, line: 'Barrow Legion drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  ],
};
/** Tier 2's. */
export const WRATH_BONUSES: Record<ClassId, readonly SetBonus[]> = {
  knight: [
    { at: 2, skill: 'thunderclap', colour: 0xffe0a0, line: 'Thunder Clap strikes twice', burst: { radius: 6, damage: 0.7, again: 0.5 } },
    { at: 4, skill: 'heroicleap', colour: 0xff7a20, line: 'Heroic Leap bursts over everything where you land', burst: { radius: 5, damage: 1.0 } },
    { at: 6, skill: 'mortalstrike', colour: 0xe03030, line: 'Mortal Strike bursts over everything near your target', burst: { radius: 4, damage: 1.0 } },
  ],
  archer: [
    { at: 2, skill: 'disengage', colour: 0xff7a20, line: 'Disengage leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.35 } },
    { at: 4, skill: 'sting', colour: 0x70d040, line: 'Poison Sting bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 6, skill: 'aimedshot', colour: 0xffe0a0, line: 'Aimed Shot leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.3 } },
  ],
  mage: [
    { at: 2, skill: 'fireblast', colour: 0xff7a20, line: 'Fire Blast bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 4, skill: 'coneofcold', colour: 0x80d0ff, line: 'Cone of Cold leaves the ground frozen', ground: { ...FIRE, radius: 4, damage: 0.3 } },
    { at: 6, skill: 'meteor', colour: 0xff5a10, line: 'Meteor drags enemies in to its middle', burst: { radius: 8, damage: 1.0, pull: true } },
  ],
  rogue: [
    { at: 2, skill: 'sinister', colour: 0xe03030, line: 'Sinister Strike bursts over everything near your target', burst: { radius: 4, damage: 0.6 } },
    { at: 4, skill: 'shadowstep', colour: 0xa060ff, line: 'Shadowstep leaves the ground burning with shadow', ground: { ...FIRE, radius: 3, damage: 0.3 } },
    { at: 6, skill: 'killingspree', colour: 0xe03030, line: 'Killing Spree leaves a pool of burning blood', ground: { ...FIRE, radius: 4, damage: 0.4 } },
  ],
  priest: [
    { at: 2, skill: 'mindblast', colour: 0xa060ff, line: 'Mind Blast bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 4, skill: 'swpain', colour: 0xa060ff, line: 'Shadow Word: Pain bursts over everything near your target', burst: { radius: 5, damage: 0.8 } },
    { at: 6, skill: 'halo', colour: 0xffe890, line: 'Halo drags enemies in to you', burst: { radius: 9, damage: 0.6, pull: true } },
  ],
  warlock: [
    { at: 2, skill: 'shadowbolt', colour: 0xa060ff, line: 'Shadow Bolt bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 4, skill: 'corruption', colour: 0xa060ff, line: 'Corruption fouls the ground', ground: { ...FIRE, radius: 3, damage: 0.3 } },
    { at: 6, skill: 'inferno', colour: 0x90ff50, line: 'Inferno drags enemies in to its middle', burst: { radius: 8, damage: 1, pull: true } },
  ],
  paladin: [
    { at: 2, skill: 'judgement', colour: 0xffe890, line: 'Judgement bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 4, skill: 'exorcism', colour: 0xffe890, line: 'Exorcism leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.3 } },
    { at: 6, skill: 'divinestorm', colour: 0xffe890, line: 'Divine Storm heals you', heal: 0.08 },
  ],
  shaman: [
    { at: 2, skill: 'lightningbolt', colour: 0x80b0ff, line: 'Lightning Bolt bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 4, skill: 'flameshock', colour: 0xff7a20, line: 'Flame Shock bursts over everything near your target', burst: { radius: 4, damage: 0.8 } },
    { at: 6, skill: 'earthquake', colour: 0xc89050, line: 'Earthquake bursts as it begins', burst: { radius: 6, damage: 1.2 } },
  ],
  druid: [
    { at: 2, skill: 'claw', colour: 0xe03030, line: 'Claw bursts over everything near your target', burst: { radius: 4, damage: 0.6 } },
    { at: 4, skill: 'swipe', colour: 0x70d050, line: 'Swipe heals you', heal: 0.06 },
    { at: 6, skill: 'wildcharge', colour: 0x70d050, line: 'Wild Charge leaves the ground thick with thorns', ground: { ...FIRE, radius: 4, damage: 0.35 } },
  ],
  deathknight: [
    { at: 2, skill: 'rimestrike', colour: 0x80d8ff, line: 'Rime Strike bursts over everything near your target', burst: { radius: 5, damage: 0.8 } },
    { at: 4, skill: 'gravehunger', colour: 0xc02840, line: 'Grave Hunger strikes twice', burst: { radius: 4, damage: 0.9, again: 0.5 } },
    { at: 6, skill: 'hoarblast', colour: 0x80d8ff, line: 'Hoarblast drags enemies in to your target', burst: { radius: 8, damage: 0.6, pull: true } },
  ],
};
/** Tier 2.5's. */
export const QIRAJI_BONUSES: Record<ClassId, readonly SetBonus[]> = {
  knight: [
    { at: 3, skill: 'whirlwind', colour: 0xd0e0ff, line: 'Whirlwind strikes twice', burst: { radius: 5, damage: 0.8, again: 0.5 } },
    { at: 5, skill: 'bladestorm', colour: 0xd0e0ff, line: 'Bladestorm erupts all round you', burst: { radius: 6, damage: 1.4 } },
  ],
  archer: [
    { at: 3, skill: 'chimerashot', colour: 0x70d040, line: 'Chimera Shot leaves a pool of venom', ground: { ...FIRE, radius: 4, damage: 0.35 } },
    { at: 5, skill: 'explosiveshot', colour: 0xff7a20, line: 'Explosive Shot drags enemies in to its middle', burst: { radius: 7, damage: 0.6, pull: true } },
  ],
  mage: [
    { at: 3, skill: 'ignite', colour: 0xff7a20, line: 'Ignite bursts over everything near your target', burst: { radius: 5, damage: 0.9 } },
    { at: 5, skill: 'flamestrike', colour: 0xff7a20, line: 'Flamestrike leaves the ground burning', ground: { ...FIRE, radius: 4, damage: 0.35 } },
  ],
  rogue: [
    { at: 3, skill: 'bladeflurry', colour: 0xd0e0ff, line: 'Blade Flurry drags enemies in to you', burst: { radius: 7, damage: 0.5, pull: true } },
    { at: 5, skill: 'envenom', colour: 0x70d040, line: 'Envenom leaves a cloud of poison', ground: { ...FIRE, radius: 3, damage: 0.4 } },
  ],
  priest: [
    { at: 3, skill: 'swdeath', colour: 0xa060ff, line: 'Shadow Word: Death bursts over everything near your target', burst: { radius: 5, damage: 1.2 } },
    { at: 5, skill: 'penance', colour: 0xffe890, line: 'Penance leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.35 } },
  ],
  warlock: [
    { at: 3, skill: 'chaosbolt', colour: 0x90ff50, line: 'Chaos Bolt bursts over everything near your target', burst: { radius: 5, damage: 1.2 } },
    { at: 5, skill: 'seedofcorruption', colour: 0x90ff50, line: 'Seed of Corruption drags enemies in to its middle', burst: { radius: 7, damage: 0.7, pull: true } },
  ],
  paladin: [
    { at: 3, skill: 'avengersshield', colour: 0xffc040, line: "Avenger's Shield bursts over everything near your target", burst: { radius: 5, damage: 1.0 } },
    { at: 5, skill: 'consecration', colour: 0xffe890, line: 'Consecration drags enemies in to you', burst: { radius: 8, damage: 0.6, pull: true } },
  ],
  shaman: [
    { at: 3, skill: 'thunderstorm', colour: 0x80b0ff, line: 'Thunderstorm drags enemies in to you', burst: { radius: 8, damage: 0.7, pull: true } },
    { at: 5, skill: 'flameshock', colour: 0xff7a20, line: 'Flame Shock leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.35 } },
  ],
  druid: [
    { at: 3, skill: 'thrash', colour: 0x70d050, line: 'Thrash drags enemies in to you', burst: { radius: 8, damage: 0.6, pull: true } },
    { at: 5, skill: 'mangle', colour: 0xe03030, line: 'Mangle bursts over everything near your target', burst: { radius: 5, damage: 1.0 } },
  ],
  deathknight: [
    { at: 3, skill: 'blightstrike', colour: 0x90d040, line: 'Blight Strike heals you', heal: 0.05 },
    { at: 5, skill: 'runebreaker', colour: 0x60c0ff, line: 'Runebreaker bursts over everything near your target', burst: { radius: 5, damage: 1.2 } },
  ],
};
/** Tier 3's. */
export const NAXX_BONUSES: Record<ClassId, readonly SetBonus[]> = {
  knight: [
    { at: 2, skill: 'cleave', colour: 0xff7a20, line: 'Cleave leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.35 } },
    { at: 4, skill: 'rend', colour: 0xe03030, line: 'Rend bursts over everything near your target', burst: { radius: 5, damage: 1.0 } },
    { at: 6, skill: 'bladestorm', colour: 0xd0e0ff, line: 'Bladestorm strikes twice', burst: { radius: 7, damage: 2, again: 0.8 } },
  ],
  archer: [
    { at: 2, skill: 'arcane', colour: 0xa060ff, line: 'Arcane Shot bursts over everything near your target', burst: { radius: 4, damage: 1.0 } },
    { at: 4, skill: 'aimedshot', colour: 0xffe0a0, line: 'Aimed Shot strikes twice', burst: { radius: 4, damage: 1.1, again: 0.5 } },
    { at: 6, skill: 'chimerashot', colour: 0x70d040, line: 'Chimera Shot strikes twice', burst: { radius: 5, damage: 1.6, again: 0.6 } },
  ],
  mage: [
    { at: 2, skill: 'fireblast', colour: 0xff7a20, line: 'Fire Blast leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.35 } },
    { at: 4, skill: 'blizzard', colour: 0x80d0ff, line: 'Blizzard bursts twice', burst: { radius: 6, damage: 0.9, again: 0.8 } },
    { at: 6, skill: 'meteor', colour: 0xff5a10, line: 'Meteor strikes twice', burst: { radius: 6, damage: 2.0, again: 0.8 } },
  ],
  rogue: [
    { at: 2, skill: 'garrote', colour: 0xe03030, line: 'Garrote bursts over everything near your target', burst: { radius: 4, damage: 1.0 } },
    { at: 4, skill: 'shadowstep', colour: 0xa060ff, line: 'Shadowstep strikes twice', burst: { radius: 5, damage: 1.0, again: 0.5 } },
    { at: 6, skill: 'killingspree', colour: 0xe03030, line: 'Killing Spree bursts over everything near your target', burst: { radius: 6, damage: 2.2 } },
  ],
  priest: [
    { at: 2, skill: 'devouringplague', colour: 0xa060ff, line: 'Devouring Plague bursts over everything near your target', burst: { radius: 5, damage: 1.1 } },
    { at: 4, skill: 'mindblast', colour: 0xa060ff, line: 'Mind Blast fouls the ground', ground: { ...FIRE, radius: 3, damage: 0.4 } },
    { at: 6, skill: 'penance', colour: 0xffe890, line: 'Penance strikes twice', burst: { radius: 6, damage: 1.8, again: 0.6 } },
  ],
  warlock: [
    { at: 2, skill: 'immolate', colour: 0xff7a20, line: 'Immolate leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.4 } },
    { at: 4, skill: 'drainlife', colour: 0x90ff50, line: 'Drain Life heals you', heal: 0.12 },
    { at: 6, skill: 'inferno', colour: 0x90ff50, line: 'Inferno strikes twice', burst: { radius: 7, damage: 2.2, again: 0.8 } },
  ],
  paladin: [
    { at: 2, skill: 'sealcommand', colour: 0xffc040, line: 'Seal of Command bursts over everything near your target', burst: { radius: 4, damage: 1.0 } },
    { at: 4, skill: 'crusaderstrike', colour: 0xffe890, line: 'Crusader Strike leaves the ground burning', ground: { ...FIRE, radius: 3, damage: 0.35 } },
    { at: 6, skill: 'avengingwrath', colour: 0xffc040, line: 'Avenging Wrath erupts twice', burst: { radius: 7, damage: 2.2, again: 0.8 } },
  ],
  shaman: [
    { at: 2, skill: 'magmatotem', colour: 0xff7a20, line: 'Magma Totem drags enemies in to it', burst: { radius: 7, damage: 0.8, pull: true } },
    { at: 4, skill: 'lavaburst', colour: 0xff5a10, line: 'Lava Burst bursts over everything near your target', burst: { radius: 5, damage: 1.2 } },
    { at: 6, skill: 'earthquake', colour: 0xc89050, line: 'Earthquake strikes twice', burst: { radius: 7, damage: 1.9, again: 0.8 } },
  ],
  druid: [
    { at: 2, skill: 'rake', colour: 0x70d050, line: 'Rake leaves the ground thick with thorns', ground: { ...FIRE, radius: 3, damage: 0.4 } },
    { at: 4, skill: 'swipe', colour: 0xe03030, line: 'Swipe strikes twice', burst: { radius: 5, damage: 1.0, again: 0.5 } },
    { at: 6, skill: 'berserk', colour: 0xffa040, line: 'Berserk erupts all round you', burst: { radius: 7, damage: 2.2 } },
  ],
  deathknight: [
    { at: 2, skill: 'blightstrike', colour: 0x90d040, line: 'Blight Strike fouls the ground', ground: FIRE },
    { at: 4, skill: 'marrowcleave', colour: 0xd8d0b8, line: 'Marrow Cleave strikes twice', burst: { radius: 5, damage: 0.8, again: 0.5 } },
    { at: 6, skill: 'barrowlegion', colour: 0x90d040, line: 'Barrow Legion erupts all round you', burst: { radius: 6, damage: 1.8 } },
  ],
};
/** Each set's bonuses, by tier (SETS in loot.ts). */
export const BONUSES = [ZERO_BONUSES, FIRST_BONUSES, SET_BONUSES, WRATH_BONUSES, QIRAJI_BONUSES, NAXX_BONUSES, ...FAR_BONUSES] as readonly Record<ClassId, readonly SetBonus[]>[];
/** How many pieces of one of the class's sets count in a style: the armour (and a bow, staff, quiver or orb), and the style's own weapons. */
export const setCount = (kit: Kit, style: Style, tier: SetTier = 2): number => (kit.set?.[tier] ?? 0) + (kit.styles[style]?.set?.[tier] ?? 0);
/** What the sets do to `skill`, with what's worn: a bonus from each at most. */
export const setBonusesOf = (cls: ClassId, kit: Kit, style: Style, skill: AbilityId): SetBonus[] =>
  BONUSES.flatMap((by, tier) => { const n = setCount(kit, style, tier as SetTier); return n < 2 ? [] : by[cls].filter(b => b.skill === skill && n >= b.at); });
