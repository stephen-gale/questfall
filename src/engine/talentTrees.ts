// Every class's talents (Steve 2026-12-25: "Improve the talent trees. Copy wows if you need to"): three trees each, WoW's
// own, seven rows down, by their WoW names in their WoW places with their WoW ranks. A row opens with five points in its
// tree for each row above it, so the last (31 points) can be had from level 40, in one tree. Where Classic's talent
// is for something this game hasn't got (Taunt, Eyes of the Beast...), the same tree's from a later WoW stands there.
// The Death Knight's are Wrath's; the Druid's, whose moves are all claws, Feral, Guardian and Restoration.
// What a talent does is all in its parts, and its words are made from them (talentText.ts): `Effects` and `mods`
// (talents.ts), `mod` by mods().skill, `ready` by `mayReady` and `bonus` by `empower` in sim.ts.
import type { Effects, Talent } from './talents';
import type { ClassId } from './loot';
import type { SetBonus } from './sets';
import type { GroundDef } from './skills';
import type { AbilityId } from './tuning';
import { describe } from './talentText';

type Parts = Effects & Pick<Talent, 'mod' | 'ready' | 'when'> & { bonus?: Omit<SetBonus, 'at' | 'line'> };
/** A talent as listed here: its name, ranks, what a rank does, and a line of its own where the numbers can't say it. */
type Row = [name: string, max: number, parts: Parts, line?: string];
const idOf = (name: string) => name.replace(/[^A-Za-z ]/g, '').split(' ').map((w, i) => i ? w[0].toUpperCase() + w.slice(1) : w.toLowerCase()).join('');
const trees = (cls: ClassId, ...all: Row[][][]): Talent[] => all.flatMap((rows, tree) => rows.flatMap((row, tier) => row.map(([name, max, { mod, bonus, ready, when, ...fx }, line], col): Talent => {
  const t = { id: idOf(name), name, max, tree, tier, col, fx, ...(mod ? { mod } : {}), ...(ready ? { ready } : {}), ...(when ? { when } : {}), ...(bonus ? { bonus } : {}) };
  return { ...t, text: n => describe(cls, t, n, line) };
})));

const on = (skill: AbilityId | AbilityId[], m: Omit<NonNullable<Talent['mod']>, 'skills'>) => ({ mod: { skills: Array.isArray(skill) ? skill : [skill], ...m } });
const ready = (by: NonNullable<Talent['ready']>['by'], chance: number, ...skills: AbilityId[]) => ({ ready: { by, chance, skills } });
const FIRE = 0xff7a20, HOLY = 0xffe890, VENOM = 0x70d040, STORM = 0x8ad0ff, WILD = 0x70d050;
const burst = (skill: AbilityId, colour: number, radius: number, damage: number) => ({ bonus: { skill, colour, burst: { radius, damage } } });
const spread = (skill: AbilityId, colour: number, radius = 6) => ({ bonus: { skill, colour, burst: { radius, spread: true as const } } });
const ground = (skill: AbilityId, colour: number, g: Partial<GroundDef> = {}) => ({ bonus: { skill, colour, ground: { ticks: 5, every: 0.6, radius: 3.5, damage: 0.35, ...g } } });

/** Each class's trees, in WoW's order. */
export const TREE_NAMES: Record<ClassId, [string, string, string]> = {
  knight: ['Arms', 'Fury', 'Protection'], archer: ['Beast Mastery', 'Marksmanship', 'Survival'], mage: ['Arcane', 'Fire', 'Frost'],
  rogue: ['Assassination', 'Combat', 'Subtlety'], priest: ['Discipline', 'Holy', 'Shadow'], warlock: ['Affliction', 'Demonology', 'Destruction'],
  paladin: ['Holy', 'Protection', 'Retribution'], shaman: ['Elemental', 'Enhancement', 'Restoration'], druid: ['Feral', 'Guardian', 'Restoration'], dreadknight: ['Blood', 'Frost', 'Unholy'],
};

export const TALENTS = trees('knight', [ // Arms
  [['Improved Heroic Strike', 3, on('heroic', { cost: 1, damage: 0.03 })], ['Deflection', 5, { parry: 0.01 }], ['Improved Rend', 3, on('rend', { damage: 0.12 })]],
  [['Improved Charge', 2, on('charge', { gain: 0.2 })], ['Tactical Mastery', 5, { rageMax: 5 }], ['Improved Thunder Clap', 3, on('thunderclap', { damage: 0.1, cost: 1 })]],
  [['Improved Overpower', 2, on('overpower', { crit: 0.25 })], ['Anger Management', 1, { rageGain: 0.1 }], ['Deep Wounds', 3, { wound: 0.07 }]],
  [['Two-Handed Weapon Specialization', 5, { damage: 0.02, when: 'two' }], ['Impale', 2, { critDamage: 0.2 }]],
  [['Poleaxe Specialization', 5, { crit: 0.01 }], ['Sweeping Strikes', 1, { sweep: 1, catch: 1 }], ['Mace Specialization', 5, { stunChance: 0.01 }], ['Sword Specialization', 5, { extra: 0.01 }]],
  [['Blood Frenzy', 2, { perDot: 0.03 }], ['Improved Mortal Strike', 5, on('mortalstrike', { damage: 0.04, cooldown: 0.04 })]],
  [['Sudden Death', 1, ready('auto', 0.12, 'execute')], ['Endless Rage', 1, { rageGain: 0.25 }]],
], [ // Fury
  [['Booming Voice', 5, on('thunderclap', { damage: 0.06 })], ['Cruelty', 5, { crit: 0.01 }]],
  [['Armored to the Teeth', 5, { damage: 0.01 }], ['Unbridled Wrath', 5, { rageGain: 0.06 }]],
  [['Improved Cleave', 3, { cleave: 1, ...on('cleave', { damage: 0.1 }) }], ['Piercing Howl', 1, on('thunderclap', { stun: 1 })], ['Blood Craze', 3, { drink: 0.01 }], ['Commanding Presence', 5, { vigour: 0.01, damage: 0.005 }]],
  [['Dual Wield Specialization', 5, { damage: 0.02, when: 'dual' }], ['Improved Execute', 2, on('execute', { damage: 0.15 })], ['Enrage', 5, { enrage: 0.04 }]],
  [['Precision', 3, { expertise: 0.01 }], ['Death Wish', 1, { rageDamage: 0.08 }], ['Improved Intercept', 2, on(['charge', 'heroicleap'], { cooldown: 0.1 })]],
  [['Improved Berserker Rage', 2, { killRage: 5 }], ['Flurry', 5, { flurry: 0.06 }], ['Improved Whirlwind', 2, on('whirlwind', { cooldown: 0.1 })]],
  [['Bloodthirst', 1, on('heroic', { damage: 0.2, heal: 0.03 })], ['Rampage', 1, ready('crit', 0.1, 'whirlwind')]],
], [ // Protection
  [['Shield Specialization', 5, { block: 0.01, avoidRage: 1 }], ['Anticipation', 5, { dodge: 0.01 }]],
  [['Improved Bloodrage', 2, on('charge', { gain: 0.25 })], ['Toughness', 5, { plating: 0.02 }], ['Iron Will', 5, { lowTaken: 0.03 }]],
  [['Last Stand', 1, { cheat: 0.3 }], ['Improved Shield Block', 3, { block: 0.02 }], ['Improved Revenge', 3, { counter: 0.25 }], ['Defiance', 5, { damage: 0.01, expertise: 0.005 }]],
  [['Improved Sunder Armor', 3, on('heroic', { damage: 0.08, cost: 1 })], ['Vitality', 3, { vigour: 0.02, damage: 0.01 }], ['Improved Defensive Stance', 2, { wards: 0.02 }]],
  [['Focused Rage', 2, { rageCost: 1 }], ['Concussion Blow', 1, on(['charge', 'concussionblow'], { stun: 1 })], ['Improved Shield Bash', 2, { avoidRage: 2 }]],
  [['One-Handed Weapon Specialization', 5, { damage: 0.02, when: 'one' }], ['Incite', 3, on(['heroic', 'cleave', 'thunderclap'], { crit: 0.05 })]],
  [['Shield Slam', 1, ready('avoid', 0.25, 'mortalstrike', 'victoryrush')], ['Shockwave', 1, { shock: 1 }]],
]);

export const ARCHER_TALENTS = trees('archer', [ // Beast Mastery
  [['Improved Aspect of the Hawk', 5, { haste: 0.01 }], ['Endurance Training', 5, { petHp: 0.05, vigour: 0.01 }]],
  [['Focused Fire', 2, { damage: 0.01 }], ['Improved Aspect of the Monkey', 5, { dodge: 0.01 }], ['Thick Hide', 3, { plating: 0.04 }]],
  [['Pathfinding', 2, { move: 0.04 }], ['Bestial Swiftness', 1, { petHaste: 0.15 }], ['Unleashed Fury', 5, { pet: 0.08 }]],
  [['Improved Mend Pet', 2, { petHeal: 0.1 }], ['Ferocity', 5, { petCrit: 0.05 }]],
  [['Spirit Bond', 2, { killHeal: 0.02 }], ['Intimidation', 1, on('killcommand', { stun: 2 })], ['Bestial Discipline', 2, { regenRes: 0.08 }]],
  [['Frenzy', 5, { petHaste: 0.08 }], ["Serpent's Swiftness", 5, { haste: 0.02 }]],
  [['Bestial Wrath', 1, { pet: 0.25, ...on('bestialwrath', { next: 5 }) }], ['The Beast Within', 1, ready('auto', 0.12, 'killcommand')]],
], [ // Marksmanship
  [['Improved Concussive Shot', 5, on('concussive', { gain: 0.05 })], ['Efficiency', 5, { rageCost: 0.4 }]],
  [["Improved Hunter's Mark", 5, { damage: 0.01 }], ['Lethal Shots', 5, { crit: 0.01 }]],
  [['Aimed Shot', 1, on('aimedshot', { damage: 0.2 })], ['Improved Arcane Shot', 5, on('arcane', { damage: 0.04 })], ['Hawk Eye', 3, { autos: 0.02 }]],
  [['Improved Serpent Sting', 5, on('sting', { damage: 0.06 })], ['Mortal Shots', 5, { critDamage: 0.1 }]],
  [['Scatter Shot', 1, on('concussive', { stun: 1 })], ['Barrage', 3, on(['multishot', 'volley'], { damage: 0.07 })], ['Careful Aim', 3, on(['aimedshot', 'killshot'], { crit: 0.06 })]],
  [['Ranged Weapon Specialization', 5, { might: 0.015 }]],
  [['Trueshot Aura', 1, { damage: 0.04, ...on('aimedshot', { charges: 1 }) }], ['Piercing Shots', 1, { wound: 0.25 }]],
], [ // Survival
  [['Monster Slaying', 3, { damage: 0.015 }], ['Humanoid Slaying', 3, { critDamage: 0.06 }], ['Deflection', 5, { wards: 0.01 }]],
  [['Entrapment', 5, { trapStun: 0.3 }], ['Savage Strikes', 2, on('rapidfire', { crit: 0.1 })], ['Improved Wing Clip', 5, { slowDamage: 0.015 }]],
  [['Clever Traps', 2, on('trap', { damage: 0.5, cooldown: 0.15 })], ['Survivalist', 5, { vigour: 0.02 }], ['Deterrence', 1, { dodge: 0.04 }]],
  [['Trap Mastery', 2, { trapHeal: 0.03 }], ['Surefooted', 3, { expertise: 0.01 }], ['Improved Feign Death', 2, { lowTaken: 0.08 }]],
  [['Killer Instinct', 3, { crit: 0.01 }], ['Counterattack', 1, { counter: 0.8 }], ['Expose Weakness', 3, { damage: 0.02 }]],
  [['Lightning Reflexes', 5, { dodge: 0.01, haste: 0.015 }]],
  [['Wyvern Sting', 1, { perDot: 0.05, ...on('disengage', { stun: 2 }) }], ['Lock and Load', 1, ready('dot', 0.12, 'explosiveshot')]],
]);

export const MAGE_TALENTS = trees('mage', [ // Arcane
  [['Arcane Subtlety', 2, { rageCost: 0.5 }], ['Arcane Focus', 5, { expertise: 0.01 }], ['Improved Arcane Missiles', 5, on('missiles', { damage: 0.04 })]],
  [['Wand Specialization', 2, { autos: 0.08 }], ['Magic Absorption', 5, { wards: 0.01 }], ['Arcane Concentration', 5, { clear: 0.02 }]],
  [['Magic Attunement', 2, { guard: 0.15 }], ['Arcane Impact', 3, on(['fireblast', 'missiles'], { crit: 0.04 })], ['Arcane Fortitude', 1, { plating: 0.3 }]],
  [['Improved Mana Shield', 2, { guard: 0.1, ...on('manashield', { cooldown: 0.15 }) }], ['Prismatic Cloak', 2, { wards: 0.02 }], ['Arcane Meditation', 3, { regenRes: 0.06 }]],
  [['Presence of Mind', 1, ready('auto', 0.1, 'pyroblast')], ['Arcane Mind', 5, { rageMax: 4, damage: 0.01 }]],
  [['Arcane Instability', 3, { damage: 0.015, crit: 0.01 }], ['Netherwind Presence', 3, { haste: 0.02 }]],
  [['Arcane Power', 1, { damage: 0.1 }], ['Missile Barrage', 1, on('missiles', { cost: 10, damage: 0.15 })]],
], [ // Fire
  [['World in Flames', 3, on(['fireblast', 'pyroblast', 'flamestrike', 'meteor'], { damage: 0.04 })], ['Impact', 5, { stunChance: 0.01 }]],
  [['Ignite', 5, { wound: 0.05 }], ['Flame Throwing', 2, { autos: 0.05 }], ['Improved Fire Blast', 3, on('fireblast', { damage: 0.05, cost: 1 })]],
  [['Incineration', 2, on('fireblast', { crit: 0.06 })], ['Molten Shields', 2, { spikes: 0.25 }], ['Playing with Fire', 3, { damage: 0.01 }], ['Burning Soul', 2, { rageCost: 0.5 }]],
  [['Improved Scorch', 3, on('ignite', { damage: 0.08 })], ['Improved Fire Ward', 2, { wards: 0.02 }], ['Master of Elements', 3, { critRage: 2 }]],
  [['Critical Mass', 3, { crit: 0.02 }], ['Blast Wave', 1, burst('fireblast', FIRE, 4, 0.5), 'Fire Blast bursts on everything near your target'], ['Improved Flamestrike', 3, on('flamestrike', { crit: 0.06, damage: 0.05 })]],
  [['Fire Power', 5, { might: 0.015 }]],
  [['Combustion', 1, { critDamage: 0.4 }], ['Hot Streak', 1, ready('crit', 0.2, 'pyroblast')]],
], [ // Frost
  [['Frost Warding', 2, { plating: 0.1 }], ['Improved Frostbolt', 5, on('frostbolt', { damage: 0.06, gain: 0.03 })], ['Elemental Precision', 3, { expertise: 0.01 }]],
  [['Ice Shards', 5, { critDamage: 0.08 }], ['Frostbite', 3, { trapStun: 0.5 }], ['Improved Frost Nova', 2, on('nova', { cooldown: 0.15, damage: 0.3 })], ['Permafrost', 3, { slowDamage: 0.02 }]],
  [['Piercing Ice', 3, on(['icelance', 'coneofcold', 'blizzard'], { damage: 0.05 })], ['Cold Snap', 1, { killCd: 1.5 }], ['Improved Cone of Cold', 3, on('coneofcold', { damage: 0.1 })]],
  [['Improved Blizzard', 3, on('blizzard', { damage: 0.06, slow: 1 })], ['Frost Channeling', 3, { rageCost: 0.7 }], ['Shatter', 5, { slowCrit: 0.03 }]],
  [['Ice Block', 1, { cheat: 0.3 }], ['Frozen Core', 3, { wards: 0.015 }], ['Arctic Winds', 5, { dodge: 0.01, damage: 0.005 }]],
  [["Winter's Chill", 5, { crit: 0.01, damage: 0.005 }]],
  [['Ice Barrier', 1, { guard: 0.5, shieldDamage: 0.1 }], ['Fingers of Frost', 1, ready(['frostbolt'], 0.35, 'icelance')]],
]);

export const ROGUE_TALENTS = trees('rogue', [ // Assassination
  [['Improved Eviscerate', 3, on('eviscerate', { damage: 0.08 })], ['Remorseless Attacks', 2, { killRage: 5 }], ['Malice', 5, { crit: 0.01 }]],
  [['Ruthlessness', 3, { critRage: 1 }], ['Murder', 2, { damage: 0.02 }], ['Blood Spatter', 2, on(['garrote', 'rupture'], { damage: 0.1 })]],
  [['Relentless Strikes', 1, { regenRes: 0.1 }], ['Puncturing Wounds', 3, on(['sinister', 'ambush'], { crit: 0.05 })], ['Lethality', 5, { critDamage: 0.08 }]],
  [['Vile Poisons', 5, { dots: 0.03, ...on('envenom', { damage: 0.05 }) }], ['Improved Poisons', 5, { perDot: 0.008 }]],
  [['Cold Blood', 1, on(['ambush', 'envenom'], { crit: 0.2 })], ['Improved Kidney Shot', 3, on(['cheapshot', 'gouge'], { stun: 0.3 })]],
  [['Seal Fate', 5, { critRage: 1, crit: 0.005 }], ['Find Weakness', 3, { damage: 0.02 }]],
  [['Vigor', 1, { rageMax: 20, regenRes: 0.15 }], ['Hunger For Blood', 1, { perDot: 0.05 }]],
], [ // Combat
  [['Improved Sinister Strike', 2, on('sinister', { cost: 2, damage: 0.05 })], ['Lightning Reflexes', 5, { dodge: 0.01 }]],
  [['Deflection', 5, { parry: 0.01 }], ['Precision', 5, { expertise: 0.01 }]],
  [['Endurance', 2, { vigour: 0.03 }], ['Riposte', 1, { counter: 0.6 }], ['Improved Sprint', 2, { move: 0.04 }]],
  [['Improved Gouge', 3, on('gouge', { cooldown: 0.08, damage: 0.1 })], ['Close Quarters Combat', 5, { crit: 0.01 }], ['Dual Wield Specialization', 5, { damage: 0.02, when: 'dual' }]],
  [['Mace Specialization', 5, { stunChance: 0.01 }], ['Blade Flurry', 1, { catch: 1, ...on('bladeflurry', { damage: 0.2 }) }], ['Sword Specialization', 5, { extra: 0.01 }]],
  [['Weapon Expertise', 2, { expertise: 0.01, autos: 0.04 }], ['Aggression', 3, on(['sinister', 'eviscerate'], { damage: 0.06 })], ['Savage Combat', 2, { damage: 0.02 }]],
  [['Adrenaline Rush', 1, { regenRes: 0.3 }], ['Prey on the Weak', 1, { critDamage: 0.2, damage: 0.03 }]],
], [ // Subtlety
  [['Master of Deception', 5, { wards: 0.01 }], ['Opportunity', 5, on(['garrote', 'ambush'], { damage: 0.05 })]],
  [['Sleight of Hand', 2, { dodge: 0.01 }], ['Elusiveness', 2, on(['cheapshot', 'shadowstep'], { cooldown: 0.1 })], ['Camouflage', 5, { move: 0.02 }]],
  [['Initiative', 3, on('cheapshot', { gain: 0.1 })], ['Ghostly Strike', 1, { dodge: 0.05 }], ['Improved Ambush', 3, on('ambush', { crit: 0.1 })]],
  [['Setup', 3, { avoidRage: 3 }], ['Quick Recovery', 2, { healing: 0.1, killHeal: 0.01 }], ['Serrated Blades', 3, { dots: 0.06, expertise: 0.005 }]],
  [['Heightened Senses', 2, { wards: 0.02 }], ['Preparation', 1, { killCd: 2 }], ['Dirty Deeds', 2, { lowDamage: 0.08 }], ['Hemorrhage', 1, { perDot: 0.02, ...on('sinister', { damage: 0.1 }) }]],
  [['Deadliness', 5, { might: 0.02 }]],
  [['Premeditation', 1, ready(['cheapshot'], 0.5, 'ambush')], ['Shadow Dance', 1, { stunDamage: 0.15, ...on('ambush', { charges: 1 }) }]],
]);

export const PRIEST_TALENTS = trees('priest', [ // Discipline
  [['Unbreakable Will', 5, { wards: 0.01 }], ['Wand Specialization', 5, { autos: 0.04 }]],
  [['Twin Disciplines', 5, { damage: 0.01 }], ['Improved Power Word: Fortitude', 2, { vigour: 0.04 }], ['Improved Power Word: Shield', 3, { guard: 0.15 }], ['Martyrdom', 2, { lowTaken: 0.05 }]],
  [['Inner Focus', 1, { clear: 0.1 }], ['Meditation', 3, { regenRes: 0.05 }]],
  [['Improved Inner Fire', 3, { plating: 0.15, damage: 0.01 }], ['Mental Agility', 5, { rageCost: 0.5 }]],
  [['Mental Strength', 5, { rageMax: 4, damage: 0.005 }], ['Divine Spirit', 1, { damage: 0.05 }]],
  [['Force of Will', 5, { damage: 0.01, crit: 0.01 }]],
  [['Power Infusion', 1, { haste: 0.12, ...on('powerinfusion', { next: 5 }) }], ['Atonement', 1, on(['smite', 'penance', 'holyfire'], { heal: 0.02, damage: 0.15 })]],
], [ // Holy
  [['Healing Focus', 2, { regen: 0.15 }], ['Improved Renew', 3, { killHeal: 0.01 }], ['Holy Specialization', 5, on(['smite', 'holynova', 'holyfire', 'penance'], { crit: 0.03 })]],
  [['Spell Warding', 5, { wards: 0.01 }], ['Divine Fury', 5, on('smite', { damage: 0.05, gain: 0.03 })]],
  [['Holy Nova', 1, on('holynova', { heal: 0.03 })], ['Blessed Recovery', 3, { lowTaken: 0.04 }], ['Inspiration', 3, { plating: 0.1 }]],
  [['Holy Reach', 2, on('holynova', { cost: 3 })], ['Improved Healing', 3, on('flashheal', { cooldown: 0.1 })], ['Searing Light', 2, on(['smite', 'holynova', 'holyfire', 'penance'], { damage: 0.1 })]],
  [['Divine Providence', 2, { healing: 0.05 }], ['Spirit of Redemption', 1, { cheat: 0.3 }], ['Spiritual Guidance', 5, { damage: 0.015 }]],
  [['Spiritual Healing', 5, { healing: 0.04, damage: 0.01 }]],
  [['Lightwell', 1, ground('holynova', HOLY, { damage: 0.2, heal: 0.015 }), 'Holy Nova leaves holy ground that burns enemies and heals you'], ['Surge of Light', 1, { critDamage: 0.2, ...ready('crit', 0.2, 'flashheal') }]],
], [ // Shadow
  [['Spirit Tap', 5, { killRage: 3 }], ['Blackout', 5, { stunChance: 0.015 }]],
  [['Shadow Affinity', 3, { damage: 0.01 }], ['Improved Shadow Word: Pain', 2, on('swpain', { ticks: 1 })], ['Shadow Focus', 5, { expertise: 0.01 }]],
  [['Improved Psychic Scream', 2, on('psychicscream', { cooldown: 0.15 })], ['Improved Mind Blast', 5, on('mindblast', { damage: 0.05 })], ['Mind Flay', 1, on('mindflay', { damage: 0.2 })]],
  [['Shadow Resilience', 2, { wards: 0.02 }], ['Focused Mind', 3, on(['mindblast', 'mindsear'], { cost: 1 })], ['Shadow Weaving', 5, { perDot: 0.01 }]],
  [['Shadow Power', 3, on(['mindblast', 'swdeath'], { crit: 0.05 })], ['Vampiric Embrace', 1, { drink: 0.03 }], ['Improved Vampiric Embrace', 2, { drink: 0.015 }]],
  [['Darkness', 5, { might: 0.02 }]],
  [['Shadowform', 1, { damage: 0.08, wards: 0.05 }], ['Vampiric Touch', 1, { dotLeech: 0.15, dotCrit: 0.2 }]],
]);

export const WARLOCK_TALENTS = trees('warlock', [ // Affliction
  [['Suppression', 5, { expertise: 0.01 }], ['Improved Corruption', 5, on('corruption', { damage: 0.08 })]],
  [['Improved Curse of Weakness', 3, { wards: 0.02 }], ['Improved Drain Soul', 2, { killRage: 5 }], ['Improved Life Tap', 2, on('deathcoil', { gain: 0.1 })], ['Improved Drain Life', 5, on('drainlife', { damage: 0.05, heal: 0.005 })]],
  [['Improved Curse of Agony', 3, on('curseofagony', { damage: 0.08 })], ['Fel Concentration', 5, { rageCost: 0.4, wards: 0.01 }], ['Amplify Curse', 1, on('curseofagony', { ticks: 2 })]],
  [['Empowered Corruption', 3, on(['corruption', 'seedofcorruption'], { damage: 0.06 })], ['Nightfall', 2, ready('dot', 0.06, 'chaosbolt', 'shadowburn')]],
  [['Siphon Life', 1, { dotLeech: 0.2 }], ['Curse of Exhaustion', 1, on('curseofagony', { slow: 6 })], ['Shadow Embrace', 5, { perDot: 0.03 }]],
  [['Shadow Mastery', 5, { dots: 0.05, damage: 0.03 }]],
  [['Dark Pact', 1, { regenRes: 0.2, killHeal: 0.05 }], ['Pandemic', 1, { dotCrit: 0.25 }]],
], [ // Demonology
  [['Improved Healthstone', 2, { healing: 0.1 }], ['Improved Imp', 3, { pet: 0.05 }], ['Demonic Embrace', 5, { vigour: 0.02 }]],
  [['Improved Health Funnel', 3, { petHp: 0.1 }], ['Improved Voidwalker', 3, { pet: 0.05 }], ['Fel Intellect', 5, { rageMax: 4 }]],
  [['Improved Sayaad', 3, { petCrit: 0.06 }], ['Fel Domination', 1, { petHaste: 0.15 }], ['Fel Stamina', 5, { vigour: 0.01, petHp: 0.03 }]],
  [['Master Summoner', 2, { petHeal: 0.08 }], ['Unholy Power', 5, { pet: 0.06 }]],
  [['Demonic Resilience', 3, { wards: 0.01 }], ['Demonic Sacrifice', 1, { damage: 0.06 }], ['Improved Firestone', 2, { autos: 0.06 }]],
  [['Master Demonologist', 5, { damage: 0.02, pet: 0.05 }], ['Demonic Tactics', 5, { crit: 0.01, petCrit: 0.02 }]],
  [['Soul Link', 1, { wards: 0.1, damage: 0.04 }], ['Metamorphosis', 1, { damage: 0.06, plating: 0.5 }]],
], [ // Destruction
  [['Improved Shadow Bolt', 5, on('shadowbolt', { crit: 0.02 })], ['Cataclysm', 5, { rageCost: 0.4 }]],
  [['Bane', 5, on(['shadowbolt', 'immolate', 'soulfire'], { damage: 0.03 })], ['Aftermath', 5, { stunChance: 0.01 }]],
  [['Improved Firebolt', 3, { pet: 0.05 }], ['Devastation', 5, { crit: 0.01 }], ['Shadowburn', 1, on('shadowburn', { damage: 0.2 })]],
  [['Intensity', 2, on(['rainoffire', 'seedofcorruption'], { cost: 2 })], ['Destructive Reach', 2, { multishot: 1 }], ['Molten Skin', 3, { wards: 0.01 }]],
  [['Pyroclasm', 2, { damage: 0.02 }], ['Improved Immolate', 5, on('immolate', { damage: 0.06 })], ['Ruin', 1, { critDamage: 0.3 }]],
  [['Emberstorm', 5, { might: 0.02 }]],
  [['Conflagrate', 1, burst('immolate', FIRE, 4, 0.9), 'Immolate explodes on everything near your target'], ['Backlash', 1, { crit: 0.03, ...ready('crit', 0.15, 'soulfire') }]],
]);

export const PALADIN_TALENTS = trees('paladin', [ // Holy
  [['Divine Strength', 5, { damage: 0.01 }], ['Divine Intellect', 5, { rageMax: 4 }]],
  [['Spiritual Focus', 5, on('flashoflight', { cooldown: 0.05 })], ['Improved Seal of Righteousness', 5, { autos: 0.03 }]],
  [['Healing Light', 3, on('flashoflight', { heal: 0.03 })], ['Consecration', 1, on('consecration', { ticks: 2 })], ['Improved Lay on Hands', 2, { lowTaken: 0.08 }], ['Unyielding Faith', 2, { wards: 0.015 }]],
  [['Illumination', 5, { critRage: 1 }], ['Improved Blessing of Wisdom', 2, { regenRes: 0.1 }]],
  [['Divine Favor', 1, on('flashoflight', { charges: 1 })], ['Lasting Judgement', 3, on('judgement', { damage: 0.08 })]],
  [['Holy Power', 5, { damage: 0.015, ...on(['judgement', 'holywrath', 'exorcism', 'hammerwrath'], { crit: 0.03 }) }]],
  [['Holy Shock', 1, on('judgement', { damage: 0.2, heal: 0.03 })], ['Infusion of Light', 1, ready('crit', 0.2, 'flashoflight', 'exorcism')]],
], [ // Protection
  [['Improved Devotion Aura', 5, { plating: 0.02 }], ['Redoubt', 5, { block: 0.012 }]],
  [['Precision', 3, { expertise: 0.01 }], ["Guardian's Favor", 2, on('hammerjustice', { cooldown: 0.08 })], ['Toughness', 5, { plating: 0.02 }]],
  [['Blessing of Kings', 1, { damage: 0.03, vigour: 0.05 }], ['Improved Righteous Fury', 3, { wards: 0.015 }], ['Shield Specialization', 3, { avoidRage: 2 }], ['Anticipation', 5, { dodge: 0.01 }]],
  [['Improved Hammer of Justice', 3, on('hammerjustice', { stun: 0.4 })], ['Improved Concentration Aura', 3, { regenRes: 0.06 }], ['Ardent Defender', 5, { lowTaken: 0.04 }]],
  [['Blessing of Sanctuary', 1, { wards: 0.03, spikes: 0.4 }], ['Reckoning', 5, ready('avoid', 0.12, 'reckoning')]],
  [['One-Handed Weapon Specialization', 5, { damage: 0.02, when: 'one' }], ['Combat Expertise', 3, { crit: 0.01, vigour: 0.02 }]],
  [['Holy Shield', 1, { block: 0.08, counter: 0.6 }], ['Hammer of the Righteous', 1, burst('judgement', HOLY, 4, 0.6), 'Judgement bursts on everything near your target']],
], [ // Retribution
  [['Improved Blessing of Might', 5, { damage: 0.01 }], ['Benediction', 5, { rageCost: 0.4 }]],
  [['Improved Judgement', 2, on('judgement', { cost: 2, damage: 0.05 })], ['Improved Seal of the Crusader', 3, { crit: 0.01 }], ['Deflection', 5, { parry: 0.01 }]],
  [['Vindication', 3, { wards: 0.01 }], ['Conviction', 5, { crit: 0.01 }], ['Seal of Command', 1, on('sealcommand', { damage: 0.25 })], ['Pursuit of Justice', 2, { move: 0.04 }]],
  [['Eye for an Eye', 2, { spikes: 0.25 }], ['Crusade', 3, { damage: 0.02 }]],
  [['Two-Handed Weapon Specialization', 3, { damage: 0.03, when: 'two' }], ['Sanctity Aura', 1, { damage: 0.06 }], ['Sanctified Wrath', 2, on('hammerwrath', { crit: 0.15, damage: 0.1 })]],
  [['Vengeance', 5, { critDamage: 0.1 }]],
  [['Repentance', 1, { stunDamage: 0.1, ...on('exorcism', { stun: 3 }) }], ['The Art of War', 1, ready('crit', 0.15, 'divinestorm', 'exorcism')]],
]);

export const SHAMAN_TALENTS = trees('shaman', [ // Elemental
  [['Convection', 5, { rageCost: 0.4 }], ['Concussion', 5, on(['lightningbolt', 'chainlightning', 'flameshock', 'earthshock'], { damage: 0.02 })]],
  [["Earth's Grasp", 2, { trapStun: 0.7 }], ['Elemental Warding', 3, { wards: 0.015 }], ['Call of Flame', 3, on(['flameshock', 'magmatotem'], { damage: 0.08 })]],
  [['Elemental Focus', 1, { clear: 0.1 }], ['Reverberation', 5, on('frostshock', { cooldown: 0.05 })], ['Call of Thunder', 5, on(['lightningbolt', 'chainlightning'], { crit: 0.02 })]],
  [['Improved Fire Totems', 2, { pet: 0.12 }], ['Eye of the Storm', 3, { lowTaken: 0.05 }], ['Elemental Devastation', 3, { crit: 0.01 }]],
  [['Storm Reach', 2, { multishot: 1 }], ['Elemental Fury', 1, { critDamage: 0.3 }]],
  [['Lightning Mastery', 5, { damage: 0.01, ...on('lightningbolt', { damage: 0.03, cost: 0.5 }) }]],
  [['Elemental Mastery', 1, { damage: 0.04, ...ready('crit', 0.12, 'elemastery') }], ['Lightning Overload', 1, burst('lightningbolt', STORM, 4, 0.5), 'Lightning Bolt arcs to everything near your target']],
], [ // Enhancement
  [['Ancestral Knowledge', 5, { rageMax: 4 }], ['Shield Specialization', 5, { block: 0.01 }]],
  [['Guardian Totems', 2, { plating: 0.08 }], ['Thundering Strikes', 5, { crit: 0.01 }], ['Improved Ghost Wolf', 2, { move: 0.05 }], ['Improved Lightning Shield', 3, { spikes: 0.2 }]],
  [['Enhancing Totems', 2, { damage: 0.02 }], ['Spirit Weapons', 1, { autos: 0.1 }], ['Anticipation', 5, { dodge: 0.01 }]],
  [['Flurry', 5, { flurry: 0.06 }], ['Toughness', 5, { plating: 0.02 }]],
  [['Improved Weapon Totems', 2, { autos: 0.06 }], ['Elemental Weapons', 3, { autos: 0.04, dots: 0.05 }], ['Shamanistic Focus', 1, { clear: 0.1 }]],
  [['Weapon Mastery', 5, { damage: 0.01, autos: 0.03 }]],
  [['Stormstrike', 1, { extra: 0.15 }], ['Maelstrom Weapon', 1, ready('auto', 0.15, 'lavaburst')]],
], [ // Restoration
  [['Improved Healing Wave', 5, { healing: 0.04 }], ['Tidal Focus', 5, { rageCost: 0.3 }]],
  [['Improved Reincarnation', 2, { cheat: 0.15 }], ['Ancestral Healing', 3, { plating: 0.1 }], ['Totemic Focus', 5, on(['magmatotem', 'healingstream', 'earthbind'], { cost: 1 })]],
  [["Nature's Guidance", 3, { expertise: 0.01, crit: 0.01 }], ['Healing Focus', 5, { regen: 0.08 }], ['Totemic Mastery', 1, on(['magmatotem', 'healingstream'], { ticks: 2 })], ['Healing Grace', 3, { lowTaken: 0.04 }]],
  [['Restorative Totems', 5, on('healingstream', { heal: 0.004 })], ['Tidal Mastery', 5, { crit: 0.01 }]],
  [['Healing Way', 3, { healing: 0.05 }], ["Nature's Swiftness", 1, { clear: 0.1 }], ['Blessing of the Eternals', 2, { damage: 0.02 }]],
  [['Purification', 5, { healing: 0.03, damage: 0.02 }]],
  [['Mana Tide Totem', 1, { regenRes: 0.25 }], ['Earth Shield', 1, { wards: 0.08, drink: 0.03 }]],
]);

export const DRUID_TALENTS = trees('druid', [ // Feral
  [['Ferocity', 5, { rageCost: 0.5 }], ['Feral Aggression', 5, on(['claw', 'mangle'], { damage: 0.03 })]],
  [['Feral Instinct', 5, on('swipe', { damage: 0.05 })], ['Brutal Impact', 2, on('pounce', { stun: 0.4 })], ['Primal Fury', 2, { critRage: 2 }]],
  [['Feline Swiftness', 2, { move: 0.05, dodge: 0.01 }], ['Feral Charge', 1, on('pounce', { gain: 0.25 })], ['Sharpened Claws', 3, { crit: 0.02 }]],
  [['Improved Shred', 2, on('shred', { damage: 0.12 })], ['Predatory Strikes', 3, { damage: 0.015 }], ['Predatory Instincts', 3, { critDamage: 0.08 }]],
  [['Savage Fury', 2, on(['rake', 'rip', 'mangle'], { damage: 0.08 })], ['Primal Precision', 2, { expertise: 0.015 }], ['Omen of Clarity', 1, { clear: 0.1 }]],
  [['Heart of the Wild', 5, { might: 0.02 }]],
  [['Leader of the Pack', 1, { crit: 0.05, drink: 0.02 }], ['Primal Gore', 1, { dotCrit: 0.3 }]],
], [ // Guardian
  [['Thick Hide', 5, { plating: 0.03 }], ['Natural Reaction', 3, { dodge: 0.01, avoidRage: 2 }]],
  [['Survival of the Fittest', 3, { vigour: 0.02, damage: 0.01 }], ['Infected Wounds', 3, on(['claw', 'mangle'], { slow: 2 })], ['Feral Swiftness', 2, { dodge: 0.02 }]],
  [['Faerie Fire', 1, { damage: 0.04 }], ['Protector of the Pack', 3, { wards: 0.015 }], ['Improved Mangle', 3, on('mangle', { cooldown: 0.08, cost: 1 })]],
  [['Nurturing Instinct', 2, { healing: 0.1 }], ['King of the Jungle', 3, { enrage: 0.05 }], ['Natural Perfection', 3, { lowTaken: 0.05 }]],
  [['Survival Instincts', 1, { cheat: 0.3 }], ['Improved Thorns', 3, { spikes: 0.2 }], ['Rend and Tear', 3, { perDot: 0.015 }]],
  [['Tooth and Claw', 5, { autos: 0.03, damage: 0.01 }]],
  [['Savage Defense', 1, { dodge: 0.06, counter: 0.6 }], ['Pulverize', 1, burst('mangle', WILD, 4, 0.8), 'Mangle bursts on everything near your target']],
], [ // Restoration
  [['Improved Mark of the Wild', 5, { damage: 0.01, plating: 0.01 }], ['Furor', 5, on('pounce', { gain: 0.05 })]],
  [['Improved Healing Touch', 5, on('frenziedregeneration', { cooldown: 0.04 })], ['Naturalist', 5, { damage: 0.01 }], ['Improved Enrage', 2, { rageGain: 0.08 }]],
  [['Reflection', 3, { regenRes: 0.05 }], ['Insect Swarm', 1, { dots: 0.1 }], ['Natural Shapeshifter', 3, { rageCost: 0.7 }]],
  [['Tranquil Spirit', 5, { rageMax: 4 }], ['Improved Rejuvenation', 3, { killHeal: 0.01, regen: 0.1 }]],
  [["Nature's Swiftness", 1, { clear: 0.1 }], ['Gift of Nature', 5, { healing: 0.04 }], ['Improved Tranquility', 2, { lowTaken: 0.08 }]],
  [['Improved Regrowth', 5, { crit: 0.01, drink: 0.004 }]],
  [['Swiftmend', 1, ready('crit', 0.12, 'frenziedregeneration')], ['Tree of Life', 1, { vigour: 0.08, damage: 0.05, wards: 0.04 }]],
]);

/** Wrath's trees, the rows its three abilities a tree are learnt in left out (he learns those by level). */
export const DREADKNIGHT_TALENTS = trees('dreadknight', [ // Blood
  [['Butchery', 2, { killRage: 6 }], ['Subversion', 3, on(['marrowcleave', 'gravehunger'], { crit: 0.04 })], ['Blade Barrier', 5, { wards: 0.01 }]],
  [['Bladed Armor', 5, { damage: 0.01 }], ['Scent of Blood', 3, { avoidRage: 3 }], ['Two-Handed Weapon Specialization', 2, { damage: 0.03, when: 'two' }]],
  [['Rune Tap', 1, on('gravehunger', { heal: 0.05 })], ['Dark Conviction', 5, { crit: 0.01 }], ['Death Rune Mastery', 3, { rageCost: 0.7 }]],
  [['Improved Rune Tap', 3, on('gravehunger', { cooldown: 0.08 })], ['Spell Deflection', 3, { parry: 0.01 }], ['Vendetta', 3, { killHeal: 0.02 }]],
  [['Bloody Strikes', 3, on('marrowcleave', { damage: 0.15 })], ['Veteran of the Third War', 3, { vigour: 0.02, expertise: 0.01 }], ['Bloody Vengeance', 3, { critDamage: 0.1 }]],
  [["Abomination's Might", 2, { damage: 0.02 }], ['Improved Death Strike', 2, on('gravehunger', { damage: 0.15, crit: 0.05 })], ['Vampiric Blood', 1, { healing: 0.2 }], ['Will of the Necropolis', 3, { lowTaken: 0.05 }]],
  [['Dancing Rune Weapon', 1, { extra: 0.15 }], ['Blood Gorged', 1, { damage: 0.05, drink: 0.03 }]],
], [ // Frost
  [['Improved Icy Touch', 3, on(['rimestrike', 'gravechill'], { damage: 0.05 })], ['Runic Power Mastery', 2, { rageMax: 10 }], ['Toughness', 5, { plating: 0.02 }]],
  [['Black Ice', 5, on(['rimestrike', 'hoarblast', 'blightstrike', 'gravechill'], { damage: 0.05 })], ['Nerves of Cold Steel', 3, { damage: 0.02, when: 'dual' }]],
  [['Icy Talons', 5, { haste: 0.015 }], ['Lichborne', 1, { lowTaken: 0.15 }], ['Annihilation', 3, on(['rimestrike', 'runebreaker'], { crit: 0.04 })]],
  [['Killing Machine', 5, { clear: 0.03 }], ['Chill of the Grave', 2, { rageGain: 0.08 }]],
  [['Frigid Dreadplate', 3, { wards: 0.015 }], ['Glacier Rot', 3, { slowDamage: 0.05 }], ['Deathchill', 1, on('rimestrike', { crit: 0.15 })]],
  [['Merciless Combat', 2, { lowDamage: 0.08 }], ['Rime', 3, ready(['runebreaker'], 0.15, 'hoarblast')], ['Threat of Thassarian', 3, { autos: 0.06, when: 'dual' }]],
  [['Howling Blast', 1, on('hoarblast', { charges: 1 })], ['Tundra Stalker', 1, { slowDamage: 0.15, damage: 0.05 }]],
], [ // Unholy
  [['Vicious Strikes', 2, { critDamage: 0.1 }], ['Virulence', 3, { expertise: 0.01 }], ['Anticipation', 5, { dodge: 0.01 }]],
  [['Epidemic', 2, on('blightstrike', { ticks: 1 })], ['Morbidity', 3, on(['defiledground', 'plaguebolt'], { damage: 0.08 })], ['Unholy Command', 2, on('gravegrip', { cooldown: 0.1 })], ['Ravenous Dead', 3, { pet: 0.08 }]],
  [['Outbreak', 3, on('blightstrike', { damage: 0.1 })], ['Necrosis', 5, { autos: 0.03 }], ['On a Pale Horse', 2, { move: 0.05 }]],
  [['Blood-Caked Blade', 3, { extra: 0.02 }], ['Night of the Dead', 2, { petHp: 0.2, pet: 0.05 }]],
  [['Unholy Blight', 1, spread('blightstrike', VENOM), 'Plague Strike’s disease takes hold of everything near your target'], ['Impurity', 5, { damage: 0.01 }], ['Dirge', 2, { rageGain: 0.08 }], ['Magic Suppression', 3, { wards: 0.01 }]],
  [['Desolation', 5, { might: 0.01 }], ['Master of Ghouls', 1, { pet: 0.2 }], ['Ghoul Frenzy', 1, { petHaste: 0.25 }]],
  [['Ebon Plaguebringer', 1, { perDot: 0.04 }], ['Sudden Doom', 1, ready('auto', 0.12, 'plaguebolt')]],
]);

export const CLASS_TALENTS: Record<ClassId, Talent[]> = { knight: TALENTS, archer: ARCHER_TALENTS, mage: MAGE_TALENTS, rogue: ROGUE_TALENTS, priest: PRIEST_TALENTS, warlock: WARLOCK_TALENTS, paladin: PALADIN_TALENTS, shaman: SHAMAN_TALENTS, druid: DRUID_TALENTS, dreadknight: DREADKNIGHT_TALENTS };
