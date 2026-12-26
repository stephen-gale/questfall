// Every class's talent tree (Steve 2026-12-23, the review's "each class its own talents"): seven rows of three as Classic
// WoW's, a column for each of the class's three WoW trees, the last row (31 points, level 40) its great ones, which
// change what a skill does. Names are Classic's (or, for the later skills, WoW's) and each works on that class's own
// moves, so no two trees play alike. How a talent's parts are worked: `Effects` and `mods` (talents.ts), `mod` by
// mods().skill, `bonus` by `empower` in sim.ts, as a class set's.
import type { Effects, Talent } from './talents';
import type { ClassId } from './loot';
import type { SetBonus } from './sets';
import type { GroundDef } from './skills';
import type { AbilityId } from './tuning';

/** A talent as listed here: id, name, what a rank does, ranks, and its parts. */
type Row = [id: string, name: string, text: string, max: number, parts: Effects & { mod?: Talent['mod']; bonus?: Omit<SetBonus, 'at' | 'line'> }];
export const tree = (rows: Row[]): Talent[] => rows.map(([id, name, text, max, { mod, bonus, ...fx }], i) => ({ id, name, text, max, tier: Math.floor(i / 3), col: i % 3, fx, ...(mod ? { mod } : {}), ...(bonus ? { bonus } : {}) }));

const on = (skill: AbilityId | AbilityId[], m: Omit<NonNullable<Talent['mod']>, 'skills'>) => ({ mod: { skills: Array.isArray(skill) ? skill : [skill], ...m } });
const RED = 0xe03030, FIRE = 0xff7a20, FROST = 0x80d0ff, HOLY = 0xffe890, SHADOW = 0xa060ff, VENOM = 0x70d040, STEEL = 0xd0e0ff, STORM = 0x8ad0ff, WILD = 0x70d050;
const burst = (skill: AbilityId, colour: number, radius: number, damage: number) => ({ bonus: { skill, colour, burst: { radius, damage } } });
const spread = (skill: AbilityId, colour: number, radius = 6) => ({ bonus: { skill, colour, burst: { radius, spread: true as const } } });
const pull = (skill: AbilityId, colour: number) => ({ bonus: { skill, colour, burst: { radius: 8, damage: 0.3, pull: true as const } } });
const ground = (skill: AbilityId, colour: number, g: Partial<GroundDef> = {}) => ({ bonus: { skill, colour, ground: { ticks: 5, every: 0.6, radius: 3.5, damage: 0.35, ...g } } });

/** The columns' names, as WoW's trees. */
export const TREE_NAMES: Record<ClassId, [string, string, string]> = {
  knight: ['Arms', 'Fury', 'Protection'], archer: ['Marksmanship', 'Beast Mastery', 'Survival'], mage: ['Fire', 'Arcane', 'Frost'],
  rogue: ['Assassination', 'Combat', 'Subtlety'], priest: ['Shadow', 'Holy', 'Discipline'], warlock: ['Affliction', 'Destruction', 'Demonology'],
  paladin: ['Retribution', 'Holy', 'Protection'], shaman: ['Elemental', 'Enhancement', 'Restoration'], druid: ['Feral', 'Guardian', 'Restoration'], dreadknight: ['Blood', 'Frost', 'Unholy'],
};

/** The Warrior's: hard single blows, quick swings and rage, or standing his ground. */
export const TALENTS = tree([
  ['impHeroic', 'Improved Heroic Strike', 'Heroic Strike deals 10% more', 3, on('heroic', { damage: 0.1 })],
  ['cruelty', 'Cruelty', '+2% chance to crit', 5, { crit: 0.02 }],
  ['toughness', 'Toughness', '+8 max health', 5, { hp: 8 }],
  ['impRend', 'Improved Rend', 'Rend deals 15% more', 3, on('rend', { damage: 0.15 })],
  ['flurry', 'Flurry', '+4% attack speed', 5, { haste: 0.04 }],
  ['shieldMastery', 'Shield Specialization', '+2% chance to block', 5, { block: 0.02 }],
  ['impCharge', 'Improved Charge', 'Charge and Heroic Leap ready 8% sooner', 5, { chargeCd: 0.08 }],
  ['cleave', 'Improved Cleave', 'Cleave hits one more enemy', 3, { cleave: 1 }],
  ['bloodCraze', 'Blood Craze', 'Heal 1 per hit', 5, { leech: 1 }],
  ['impale', 'Impale', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['unbridled', 'Unbridled Wrath', '+10% Rage from fighting', 5, { rageGain: 0.1 }],
  ['shockwave', 'Shockwave', 'Charge stuns everything near where you land for 0.5 s', 3, { shock: 0.5 }],
  ['sweep', 'Sweeping Strikes', 'Overpower hits everything around you, +10% damage', 3, { sweep: 1, overpower: 0.1 }],
  ['battleFury', 'Enrage', '+5% damage while at half Rage or more', 3, { rageDamage: 0.05 }],
  ['impThunder', 'Improved Thunder Clap', 'Thunder Clap deals 10% more and heals 3% of your health', 3, { rageHeal: 0.03, ...on('thunderclap', { damage: 0.1 }) }],
  ['executioner', 'Weapon Mastery', '+4% damage', 5, { damage: 0.04 }],
  ['impWhirlwind', 'Improved Whirlwind', 'Whirlwind and Bladestorm deal 10% more', 3, on(['whirlwind', 'bladestorm'], { damage: 0.1 })],
  ['unbreakable', 'Last Stand', '+10 max health, +1% chance to block', 5, { hp: 10, block: 0.01 }],
  ['shatterStrike', 'Sudden Death', 'Mortal Strike bursts over everything near your target', 1, burst('mortalstrike', RED, 4, 1.6)],
  ['recklessness', 'Recklessness', 'Whirlwind holds one more charge', 1, on('whirlwind', { charges: 1 })],
  ['earthshaker', 'Earthshaker', 'Heroic Leap drags enemies in as you land', 1, pull('heroicleap', STEEL)],
]);

/** The Hunter's: aimed arrows, a pet that does the killing, or traps and venom. */
export const ARCHER_TALENTS = tree([
  ['impArcane', 'Improved Arcane Shot', 'Arcane Shot deals 10% more', 3, on('arcane', { damage: 0.1 })],
  ['unleashedFury', 'Unleashed Fury', 'Your pet deals 10% more', 5, { pet: 0.1 }],
  ['toughness', 'Survivalist', '+8 max health', 5, { hp: 8 }],
  ['lethalShots', 'Lethal Shots', '+2% chance to crit', 5, { crit: 0.02 }],
  ['enduranceTraining', 'Endurance Training', 'Your pet has 15% more health', 3, { petHp: 0.15 }],
  ['impSting', 'Improved Stings', 'Serpent Sting deals 15% more', 3, on('sting', { damage: 0.15 })],
  ['impMultishot', 'Improved Multi-Shot', 'Multi-Shot hits one more enemy', 3, { multishot: 1 }],
  ['serpentSwift', "Serpent's Swiftness", '+4% attack speed', 5, { haste: 0.04 }],
  ['entrapment', 'Entrapment', 'Frost Trap stuns what it catches for 0.5 s', 3, { trapStun: 0.5 }],
  ['mortalShots', 'Mortal Shots', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['ferocity', 'Focused Fire', 'Kill Command and Bestial Wrath ready 8% sooner', 3, on(['killcommand', 'bestialwrath'], { cooldown: 0.08 })],
  ['evasion', 'Deterrence', '+2% chance to dodge', 5, { dodge: 0.02 }],
  ['barrage', 'Barrage', 'Volley and Explosive Shot deal 10% more', 3, on(['volley', 'explosiveshot'], { damage: 0.1 })],
  ['invigoration', 'Invigoration', 'Focus comes back 10% faster', 3, { regenRes: 0.1 }],
  ['trapMastery', 'Trap Mastery', 'Frost Trap heals 5% of your health as it springs', 3, { trapHeal: 0.05 }],
  ['marksman', 'Ranged Weapon Specialization', '+4% damage', 5, { damage: 0.04 }],
  ['impKill', 'Improved Kill Command', 'Kill Command deals 15% more', 3, on('killcommand', { damage: 0.15 })],
  ['survivalInstincts', 'Survival Instincts', '+6% damage to slowed enemies', 5, { slowDamage: 0.06 }],
  ['trueshot', 'Trueshot Aura', 'Aimed Shot holds one more charge', 1, on('aimedshot', { charges: 1 })],
  ['beastWithin', 'The Beast Within', 'Kill Command tears into everything near your target', 1, burst('killcommand', RED, 4, 1.4)],
  ['noxiousStings', 'Noxious Stings', 'Serpent Sting takes hold of everything near your target', 1, spread('sting', VENOM)],
]);

/** The Mage's: fire that spreads, arcane power and Mana, or frost that holds them for the kill. */
export const MAGE_TALENTS = tree([
  ['impFireBlast', 'Improved Fire Blast', 'Fire Blast deals 10% more', 3, on('fireblast', { damage: 0.1 })],
  ['arcaneFocus', 'Arcane Concentration', 'Spells cost 1 less Mana', 3, { rageCost: 1 }],
  ['impFrostbolt', 'Improved Frostbolt', 'Frostbolt and Blink ready 8% sooner', 5, { concCd: 0.08 }],
  ['impIgnite', 'Pyromaniac', 'Ignite deals 15% more', 3, on('ignite', { damage: 0.15 })],
  ['netherwind', 'Netherwind Presence', '+4% attack speed', 5, { haste: 0.04 }],
  ['frostWarding', 'Frost Warding', '+8 max health', 5, { hp: 8 }],
  ['criticalMass', 'Critical Mass', '+2% chance to crit', 5, { crit: 0.02 }],
  ['impMissiles', 'Improved Arcane Missiles', 'Arcane Missiles deal 10% more', 3, on('missiles', { damage: 0.1 })],
  ['frostbite', 'Frostbite', 'Frost Nova freezes what it catches for 0.5 s', 3, { trapStun: 0.5 }],
  ['burningSoul', 'Burning Soul', 'Crits give back 2 Mana', 5, { critRage: 2 }],
  ['meditation', 'Arcane Meditation', 'Mana comes back 15% faster', 3, { regenRes: 0.15 }],
  ['iceShards', 'Ice Shards', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['impFlamestrike', 'Improved Flamestrike', 'Flamestrike and Meteor deal 10% more', 3, on(['flamestrike', 'meteor'], { damage: 0.1 })],
  ['arcaneInstability', 'Arcane Instability', '+3% damage', 5, { damage: 0.03 }],
  ['arcticReach', 'Arctic Reach', 'Cone of Cold and Blizzard deal 10% more', 3, on(['coneofcold', 'blizzard'], { damage: 0.1 })],
  ['firePower', 'Fire Power', 'Burns deal 8% more', 5, { dots: 0.08 }],
  ['arcaneShielding', 'Arcane Shielding', '+6% damage while a shield is on you', 3, { shieldDamage: 0.06 }],
  ['shatter', 'Shatter', '+6% damage to chilled enemies', 5, { slowDamage: 0.06 }],
  ['combustion', 'Living Bomb', 'Ignite takes hold of everything near your target', 1, spread('ignite', FIRE)],
  ['arcanePower', 'Arcane Power', 'Each kill takes 0.5 s off every cooldown', 1, { killCd: 0.5 }],
  ['frozenOrb', 'Frozen Core', 'Blizzard drags enemies in to its middle', 1, pull('blizzard', FROST)],
]);

/** The Rogue's: bleeds and poison, blades and Energy, or striking from the shadows. */
export const ROGUE_TALENTS = tree([
  ['malice', 'Malice', '+2% chance to crit', 5, { crit: 0.02 }],
  ['impSinister', 'Improved Sinister Strike', 'Sinister Strike deals 10% more', 3, on('sinister', { damage: 0.1 })],
  ['fleet', 'Elusiveness', '+3% move speed', 5, { move: 0.03 }],
  ['impGarrote', 'Blood Spatter', 'Garrote and Rupture deal 10% more', 3, on(['garrote', 'rupture'], { damage: 0.1 })],
  ['lightningReflexes', 'Precision', '+4% attack speed', 5, { haste: 0.04 }],
  ['deflection', 'Lightning Reflexes', '+2% chance to dodge', 5, { dodge: 0.02 }],
  ['relentless', 'Relentless Strikes', 'Kills give 5 Energy', 3, { killRage: 5 }],
  ['impBladeFlurry', 'Blade Twisting', 'Blade Flurry hits one more enemy', 3, { cleave: 1 }],
  ['impCheapShot', 'Initiative', 'Cheap Shot and Shadowstep ready 8% sooner', 5, { chargeCd: 0.08 }],
  ['lethality', 'Lethality', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['vigor', 'Vigor', 'Hold 10 more Energy', 3, { rageMax: 10 }],
  ['opportunity', 'Opportunity', 'Ambush deals 15% more', 3, on('ambush', { damage: 0.15 })],
  ['vilePoisons', 'Vile Poisons', 'Envenom deals 10% more', 5, on('envenom', { damage: 0.1 })],
  ['combatPotency', 'Combat Potency', 'Energy comes back 10% faster', 5, { regenRes: 0.1 }],
  ['kidneyShot', 'Dirty Deeds', '+8% damage to stunned enemies', 3, { stunDamage: 0.08 }],
  ['bloodSpatter', 'Serrated Blades', 'Bleeds heal you for 5% of their damage', 3, { dotLeech: 0.05 }],
  ['aggression', 'Aggression', '+4% damage', 5, { damage: 0.04 }],
  ['endurance', 'Cheat Death', '+10 max health, +1% chance to dodge', 5, { hp: 10, dodge: 0.01 }],
  ['venomRush', 'Crimson Tempest', 'Rupture takes hold of everything near your target', 1, spread('rupture', RED, 5)],
  ['adrenaline', 'Adrenaline Rush', 'Blade Flurry bursts with steel all round your target', 1, burst('bladeflurry', STEEL, 4, 0.7)],
  ['shadowDance', 'Shadow Dance', 'Shadowstep holds one more charge', 1, on('shadowstep', { charges: 1 })],
]);

/** The Priest's: shadow that lingers, light that burns and heals, or shields. */
export const PRIEST_TALENTS = tree([
  ['impPain', 'Improved Shadow Word: Pain', 'Shadow Word: Pain deals 15% more', 3, on('swpain', { damage: 0.15 })],
  ['holySpec', 'Holy Specialization', '+2% chance to crit', 5, { crit: 0.02 }],
  ['toughness', 'Power Word: Fortitude', '+8 max health', 5, { hp: 8 }],
  ['impMindBlast', 'Improved Mind Blast', 'Mind Blast deals 10% more', 3, on('mindblast', { damage: 0.1 })],
  ['divineFury', 'Divine Fury', 'Smite and Penance ready 8% sooner', 5, { concCd: 0.08 }],
  ['impShield', 'Improved Power Word: Shield', 'Power Word: Shield holds 15% more', 3, { guard: 0.15 }],
  ['darkness', 'Darkness', 'Shadow over time deals 8% more', 5, { dots: 0.08 }],
  ['impHolyNova', 'Blessed Resilience', 'Holy Nova reaches 1 m further', 3, { multishot: 1 }],
  ['mentalAgility', 'Mental Agility', 'Spells cost 1 less Mana', 3, { rageCost: 1 }],
  ['shadowPower', 'Shadow Power', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['searingLight', 'Searing Light', 'Halo and Holy Nova deal 10% more', 3, on(['halo', 'holynova'], { damage: 0.1 })],
  ['meditation2', 'Meditation', 'Mana comes back 15% faster', 3, { regenRes: 0.15 }],
  ['vampiric', 'Vampiric Embrace', 'Shadow over time heals you for 5% of its damage', 3, { dotLeech: 0.05 }],
  ['inspiration', 'Spiritual Healing', 'Flash Heal and Penance heal 3% more of your health', 3, on(['flashheal', 'penance'], { heal: 0.03 })],
  ['enlightenment', 'Enlightenment', '+4% attack speed', 5, { haste: 0.04 }],
  ['shadowForm', 'Shadowform', '+4% damage', 5, { damage: 0.04 }],
  ['holyReach', 'Holy Reach', 'Halo readies 10% sooner', 3, on('halo', { cooldown: 0.1 })],
  ['forceOfWill', 'Force of Will', '+6% damage while a shield is on you', 3, { shieldDamage: 0.06 }],
  ['miseryPlague', 'Misery', 'Devouring Plague takes hold of everything near your target', 1, spread('devouringplague', SHADOW)],
  ['holyWord', 'Holy Word: Sanctify', 'Penance leaves holy ground that burns them and heals you', 1, ground('penance', HOLY, { heal: 0.01 })],
  ['rapture', 'Rapture', 'Kills give 6 Mana', 1, { killRage: 6 }],
]);

/** The Warlock's: curses that outlive their victims, fire, or his demon. */
export const WARLOCK_TALENTS = tree([
  ['impCorruption', 'Improved Corruption', 'Corruption deals 15% more', 3, on('corruption', { damage: 0.15 })],
  ['impShadowBolt', 'Improved Shadow Bolt', 'Shadow Bolt deals 10% more', 3, on('shadowbolt', { damage: 0.1 })],
  ['demonicEmbrace', 'Demonic Embrace', '+8 max health', 5, { hp: 8 }],
  ['impAgony', 'Improved Curse of Agony', 'Curse of Agony deals 15% more', 3, on('curseofagony', { damage: 0.15 })],
  ['devastation', 'Devastation', '+2% chance to crit', 5, { crit: 0.02 }],
  ['impImp', 'Unholy Power', 'Your demon deals 10% more', 5, { pet: 0.1 }],
  ['siphonLife', 'Siphon Life', 'Curses and burns heal you for 4% of their damage', 5, { dotLeech: 0.04 }],
  ['impRainOfFire', 'Destructive Reach', 'Rain of Fire reaches 1 m further', 3, { multishot: 1 }],
  ['felStamina', 'Fel Vitality', 'Your demon has 15% more health', 3, { petHp: 0.15 }],
  ['shadowMastery', 'Shadow Mastery', 'Curses and burns deal 8% more', 5, { dots: 0.08 }],
  ['ruin', 'Ruin', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['grimReach', 'Demonic Tactics', '+4% attack speed', 5, { haste: 0.04 }],
  ['soulHarvest', 'Soul Harvest', 'Kills give 4 Mana', 3, { killRage: 4 }],
  ['impImmolate', 'Emberstorm', 'Immolate, Soul Fire and Inferno deal 10% more', 3, on(['immolate', 'soulfire', 'inferno'], { damage: 0.1 })],
  ['cataclysm', 'Fel Concentration', 'Spells cost 1 less Mana', 3, { rageCost: 1 }],
  ['eradication', 'Eradication', '+10% damage to enemies under a third of their health', 3, { lowDamage: 0.1 }],
  ['shadowAndFlame', 'Shadow and Flame', '+4% damage', 5, { damage: 0.04 }],
  ['demonicPact', 'Demonic Pact', '+10 max health, +1% chance to dodge', 5, { hp: 10, dodge: 0.01 }],
  ['pandemic', 'Pandemic', 'Curse of Agony takes hold of everything near your target', 1, spread('curseofagony', SHADOW)],
  ['havoc', 'Havoc', 'Chaos Bolt bursts over everything near your target', 1, burst('chaosbolt', VENOM, 4, 0.9)],
  ['demonicEmpower', 'Metamorphosis', 'Your demon deals half as much again', 1, { pet: 0.5 }],
]);

/** The Paladin's: holy steel, light that heals as it burns, or the shield. */
export const PALADIN_TALENTS = tree([
  ['impJudgement', 'Improved Judgement', 'Judgement deals 10% more', 3, on('judgement', { damage: 0.1 })],
  ['healingLight', 'Healing Light', 'Flash of Light heals 3% more of your health', 3, on('flashoflight', { heal: 0.03 })],
  ['toughness', 'Toughness', '+8 max health', 5, { hp: 8 }],
  ['conviction', 'Conviction', '+2% chance to crit', 5, { crit: 0.02 }],
  ['impConsecration', 'Improved Consecration', 'Consecration deals 15% more', 3, on('consecration', { damage: 0.15 })],
  ['redoubt', 'Redoubt', '+2% chance to block', 5, { block: 0.02 }],
  ['impSealCommand', 'Sanctified Seals', 'Seal of Command hits one more enemy', 3, { cleave: 1 }],
  ['benediction', 'Illumination', 'Mana comes back 15% faster', 3, { regenRes: 0.15 }],
  ['guardiansFavor', "Guardian's Favor", 'Hammer of Justice and Crusader Strike ready 8% sooner', 5, { chargeCd: 0.08 }],
  ['vengeance', 'Vengeance', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['holyShock', 'Holy Power', 'Exorcism and Holy Wrath deal 10% more', 3, on(['exorcism', 'holywrath'], { damage: 0.1 })],
  ['righteous', 'Hammer of the Righteous', 'Hammer of Justice stuns everything near where it strikes for 0.5 s', 3, { shock: 0.5 }],
  ['fanaticism', 'Fanaticism', '+4% attack speed', 5, { haste: 0.04 }],
  ['divineStrength', 'Divine Intellect', 'Hold 10 more Mana', 3, { rageMax: 10 }],
  ['holyShield', 'Holy Shield', 'Blocking burns the attacker for 4', 3, { thorns: 4 }],
  ['twoHandSpec', 'Crusade', '+4% damage', 5, { damage: 0.04 }],
  ['sacredDuty', 'Sacred Cleansing', 'Divine Storm heals 1% more of your health', 3, on('divinestorm', { heal: 0.01 })],
  ['devotion', 'Improved Devotion Aura', '+10 max health, +1% chance to block', 5, { hp: 10, block: 0.01 }],
  ['repentance', 'Final Verdict', 'Crusader Strike bursts over everything near your target', 1, burst('crusaderstrike', HOLY, 4, 0.8)],
  ['wakeOfAshes', "Light's Hammer", 'Judgement leaves holy ground that burns them and heals you', 1, ground('judgement', HOLY, { heal: 0.01 })],
  ['bulwark', 'Bulwark of Order', "Avenger's Shield holds one more charge", 1, on('avengersshield', { charges: 1 })],
]);

/** The Shaman's: lightning and lava, quick weapons and totems of fire, or water that mends. */
export const SHAMAN_TALENTS = tree([
  ['concussion', 'Concussion', 'Lightning Bolt deals 10% more', 3, on('lightningbolt', { damage: 0.1 })],
  ['thundering', 'Thundering Strikes', '+2% chance to crit', 5, { crit: 0.02 }],
  ['toughness', 'Ancestral Knowledge', '+8 max health', 5, { hp: 8 }],
  ['impFlameShock', 'Storm, Earth and Fire', 'Flame Shock deals 15% more', 3, on('flameshock', { damage: 0.15 })],
  ['impSearing', 'Improved Fire Totems', 'Searing Totem and Magma Totem deal 10% more', 5, { pet: 0.1, ...on('magmatotem', { damage: 0.1 }) }],
  ['anticipation', 'Anticipation', '+2% chance to dodge', 5, { dodge: 0.02 }],
  ['impChain', 'Improved Chain Lightning', 'Chain Lightning hits one more enemy', 3, { multishot: 1 }],
  ['shFlurry', 'Flurry', '+4% attack speed', 5, { haste: 0.04 }],
  ['tidalFocus', 'Tidal Focus', 'Spells cost 1 less Mana', 3, { rageCost: 1 }],
  ['elementalFury', 'Elemental Fury', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['reverberation', 'Reverberation', 'Frost Shock and Thunderstorm ready 8% sooner', 5, { concCd: 0.08 }],
  ['earthsGrasp', "Earth's Grasp", 'Earthbind Totem stuns what it catches for 0.5 s', 3, { trapStun: 0.5 }],
  ['callOfFlame', 'Call of Flame', 'Lava Burst deals 10% more', 3, on('lavaburst', { damage: 0.1 })],
  ['impWindfury', 'Elemental Weapons', 'Windfury readies 10% sooner', 3, on('windfury', { cooldown: 0.1 })],
  ['restorative', 'Restorative Totems', 'Healing Stream Totem heals 1% more of your health each time', 3, on('healingstream', { heal: 0.01 })],
  ['callOfThunder', 'Call of Thunder', '+4% damage', 5, { damage: 0.04 }],
  ['unleashedRage', 'Unleashed Rage', '+5% damage while at half Mana or more', 3, { rageDamage: 0.05 }],
  ['ancestral', "Nature's Guardian", '+10 max health, +1% chance to dodge', 5, { hp: 10, dodge: 0.01 }],
  ['overload', 'Lightning Overload', 'Lightning Bolt arcs to everything near your target', 1, burst('lightningbolt', STORM, 4.5, 0.6)],
  ['fireNova', 'Fire Nova', 'Magma Totem erupts as it is planted', 1, burst('magmatotem', FIRE, 5, 1.4)],
  ['manaTide', 'Mana Tide', 'Mana comes back half as fast again', 1, { regenRes: 0.5 }],
]);

/** The Druid's: the cat's bleeds and Energy, the bear's reach and hide, or what serves both. */
export const DRUID_TALENTS = tree([
  ['impRake', 'Savage Fury', 'Rake and Rip deal 10% more', 3, on(['rake', 'rip'], { damage: 0.1 })],
  ['ferocity2', 'Ferocity', 'Claw deals 10% more', 3, on('claw', { damage: 0.1 })],
  ['fleet', 'Feline Swiftness', '+3% move speed', 5, { move: 0.03 }],
  ['sharpenedClaws', 'Sharpened Claws', '+2% chance to crit', 5, { crit: 0.02 }],
  ['thickHide', 'Thick Hide', '+8 max health', 5, { hp: 8 }],
  ['feralInstinct', 'Feral Instinct', '+2% chance to dodge', 5, { dodge: 0.02 }],
  ['bloodFrenzy', 'Blood Frenzy', 'Bleeds deal 8% more', 5, { dots: 0.08 }],
  ['impSwipe', 'Feral Aggression', 'Swipe hits one more enemy', 3, { cleave: 1 }],
  ['feralCharge', 'Feral Charge', 'Pounce and Wild Charge ready 8% sooner', 5, { chargeCd: 0.08 }],
  ['primalFury', 'Primal Fury', 'Crits give back 2 Rage or Energy', 5, { critRage: 2 }],
  ['brutalImpact', 'Brutal Impact', 'Pounce stuns everything near where you land for 0.5 s', 3, { shock: 0.5 }],
  ['predatory', 'Predatory Strikes', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['rendAndTear', 'Rend and Tear', 'Mangle deals 10% more', 3, on('mangle', { damage: 0.1 })],
  ['furor', 'Furor', 'Demoralizing Roar heals 5% of your health', 3, { rageHeal: 0.05 }],
  ['naturesGrace', "Nature's Grace", '+4% attack speed', 5, { haste: 0.04 }],
  ['heartOfTheWild', 'Heart of the Wild', '+4% damage', 5, { damage: 0.04 }],
  ['survivalOfFittest', 'Survival of the Fittest', '+10 max health, +1% chance to dodge', 5, { hp: 10, dodge: 0.01 }],
  ['impRegeneration', 'Natural Reaction', 'Frenzied Regeneration heals 4% more of your health', 3, on('frenziedregeneration', { heal: 0.04 })],
  ['bloodtalons', 'Primal Wrath', 'Rip takes hold of everything near your target', 1, spread('rip', RED, 5)],
  ['pulverize', 'Pulverize', 'Swipe bursts over everything around you', 1, burst('swipe', WILD, 4.5, 0.6)],
  ['leaderOfThePack', 'Leader of the Pack', 'Mangle heals 3% of your health', 1, on('mangle', { heal: 0.03 })],
]);

/** The Death Knight's: blood that keeps him standing, frost and quick blades, or sickness and his thrall. */
export const DREADKNIGHT_TALENTS = tree([
  ['deepMarrow', 'Veteran of the Third War', '+8 max health', 5, { hp: 8 }],
  ['bitterRime', 'Blood of the North', 'Frost Strike deals 10% more', 3, on('rimestrike', { damage: 0.1 })],
  ['virulence', 'Virulence', 'Plague Strike deals 15% more', 3, on('blightstrike', { damage: 0.15 })],
  ['redThirst', 'Improved Blood Presence', 'Heal 1 per hit', 5, { leech: 1 }],
  ['keenEdge', 'Dark Conviction', '+2% chance to crit', 5, { crit: 0.02 }],
  ['tightLeash', 'Night of the Dead', 'Your ghoul deals 10% more', 5, { pet: 0.1 }],
  ['wideReach', 'Bloody Strikes', 'Heart Strike hits one more enemy', 3, { cleave: 1 }],
  ['coldHaste', 'Icy Talons', '+4% attack speed', 5, { haste: 0.04 }],
  ['longArm', 'Unholy Command', 'Death Grip and Obliterate ready 8% sooner', 5, { chargeCd: 0.08 }],
  ['ironBlood', 'Improved Death Strike', 'Death Strike heals 2% more of your health', 3, on('gravehunger', { heal: 0.02 })],
  ['cruelWinter', 'Guile of Gorefiend', 'Crits deal 20% more', 5, { critDamage: 0.2 }],
  ['gatheringDread', 'Chill of the Grave', '+10% Runic Power from fighting', 5, { rageGain: 0.1 }],
  ['parrying', 'Anticipation', '+2% chance to dodge', 5, { dodge: 0.02 }],
  ['frozenWake', 'Glacier Rot', 'Howling Blast and Hungering Cold deal 10% more', 3, on(['hoarblast', 'gravechill'], { damage: 0.1 })],
  ['foulEarth', 'Morbidity', 'Death and Decay and Death Coil deal 10% more', 3, on(['defiledground', 'plaguebolt'], { damage: 0.1 })],
  ['unbowed', 'Toughness', '+10 max health, +1% chance to dodge', 5, { hp: 10, dodge: 0.01 }],
  ['masterOfArms', 'Nerves of Cold Steel', '+4% damage', 5, { damage: 0.04 }],
  ['stitchedHide', 'Ravenous Dead', 'Your ghoul has 15% more health', 3, { petHp: 0.15 }],
  ['graveRing', 'Gorefiend\'s Grasp', 'Death Grip drags in everything near your target', 1, pull('gravegrip', RED)],
  ['whiteout', 'Rime', 'Howling Blast holds one more charge', 1, on('hoarblast', { charges: 1 })],
  ['outbreak', 'Outbreak', 'Plague Strike takes hold of everything near your target', 1, spread('blightstrike', VENOM)],
]);

export const CLASS_TALENTS: Record<ClassId, Talent[]> = { knight: TALENTS, archer: ARCHER_TALENTS, mage: MAGE_TALENTS, rogue: ROGUE_TALENTS, priest: PRIEST_TALENTS, warlock: WARLOCK_TALENTS, paladin: PALADIN_TALENTS, shaman: SHAMAN_TALENTS, druid: DRUID_TALENTS, dreadknight: DREADKNIGHT_TALENTS };
