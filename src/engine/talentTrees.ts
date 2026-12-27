// Every class's talents (Steve 2026-12-26: "Just have 1 tree per class but use the knowledge you learned how they're
// formed in your new single version"): one tree each, built as WoW's are: seven rows, a row opening with five points for
// each row above it; small steady talents of several ranks first, the single points that change how you fight further
// down, and the great ones along the bottom (31 points, level 40). Each is the pick of the class's three WoW trees by
// its WoW name, so far as it goes a side for each, left to right (Arms, Fury, Protection...), to follow down or to mix.
// About 75 ranks and 51 points, so there's always something left out. The Druid's moves are all claws, so hers are the
// cat's, the bear's and what serves both.
// What a talent does is all in its parts, and its words are made from them (talentText.ts): `Effects` and `mods`
// (talents.ts), `mod` by mods().skill, `ready` by `mayReady` and `bonus` by `empower` in sim.ts.
import type { Effects, Talent } from './talents';
import type { ClassId } from './loot';
import type { SetBonus } from './sets';
import type { AbilityId } from './tuning';
import { describe } from './talentText';

type Parts = Effects & Pick<Talent, 'mod' | 'ready' | 'when'> & { bonus?: Omit<SetBonus, 'at' | 'line'> };
/** A talent as listed here: its name, ranks, what a rank does, and a line of its own where the numbers can't say it. */
type Row = [name: string, max: number, parts: Parts, line?: string];
const idOf = (name: string) => name.replace(/[^A-Za-z ]/g, '').split(' ').map((w, i) => i ? w[0].toUpperCase() + w.slice(1) : w.toLowerCase()).join('');
const tree = (cls: ClassId, rows: Row[][]): Talent[] => rows.flatMap((row, tier) => row.map(([name, max, { mod, bonus, ready, when, ...fx }, line], col): Talent => {
  const t = { id: idOf(name), name, max, tier, col, fx, ...(mod ? { mod } : {}), ...(ready ? { ready } : {}), ...(when ? { when } : {}), ...(bonus ? { bonus } : {}) };
  return { ...t, text: n => describe(cls, t, n, line) };
}));

const on = (skill: AbilityId | AbilityId[], m: Omit<NonNullable<Talent['mod']>, 'skills'>) => ({ mod: { skills: Array.isArray(skill) ? skill : [skill], ...m } });
const ready = (by: NonNullable<Talent['ready']>['by'], chance: number, ...skills: AbilityId[]) => ({ ready: { by, chance, skills } });
const FIRE = 0xff7a20, VENOM = 0x70d040, STORM = 0x8ad0ff, WILD = 0x70d050;
const burst = (skill: AbilityId, colour: number, radius: number, damage: number) => ({ bonus: { skill, colour, burst: { radius, damage } } });
const spread = (skill: AbilityId, colour: number, radius = 6) => ({ bonus: { skill, colour, burst: { radius, spread: true as const } } });

export const TALENTS = tree('knight', [
  [['Improved Heroic Strike', 3, on('heroic', { cost: 1, damage: 0.03 })], ['Cruelty', 5, { crit: 0.01 }], ['Shield Specialization', 5, { block: 0.012 }]],
  [['Improved Rend', 3, on('rend', { damage: 0.12 })], ['Unbridled Wrath', 5, { rageGain: 0.06 }], ['Toughness', 5, { plating: 0.02 }]],
  [['Deep Wounds', 3, { wound: 0.07 }], ['Improved Cleave', 3, { cleave: 1, ...on('cleave', { damage: 0.1 }) }], ['Last Stand', 1, { cheat: 0.3 }], ['Improved Revenge', 3, { counter: 0.25 }]],
  [['Impale', 2, { critDamage: 0.2 }], ['Sweeping Strikes', 1, { sweep: 1, catch: 1 }], ['Enrage', 5, { enrage: 0.04 }], ['Improved Thunder Clap', 3, on('thunderclap', { damage: 0.1, cost: 1 })]],
  [['Two-Handed Weapon Specialization', 5, { damage: 0.02, when: 'two' }], ['Dual Wield Specialization', 5, { damage: 0.02, when: 'dual' }], ['One-Handed Weapon Specialization', 5, { damage: 0.02, when: 'one' }]],
  [['Improved Mortal Strike', 5, on('mortalstrike', { damage: 0.04, cooldown: 0.04 })], ['Flurry', 5, { flurry: 0.06 }], ['Improved Defensive Stance', 2, { wards: 0.02 }]],
  [['Sudden Death', 1, ready('auto', 0.12, 'execute')], ['Bloodthirst', 1, on('heroic', { damage: 0.2, heal: 0.03 })], ['Shockwave', 1, { shock: 1 }]],
]);

export const ARCHER_TALENTS = tree('archer', [
  [['Endurance Training', 5, { petHp: 0.05, vigour: 0.01 }], ['Lethal Shots', 5, { crit: 0.01 }], ['Survivalist', 5, { vigour: 0.02 }]],
  [['Unleashed Fury', 5, { pet: 0.08 }], ['Improved Arcane Shot', 5, on('arcane', { damage: 0.04 })], ['Improved Serpent Sting', 5, on('sting', { damage: 0.06 })]],
  [['Spirit Bond', 2, { killHeal: 0.02 }], ['Efficiency', 5, { rageCost: 0.4 }], ['Clever Traps', 2, on('trap', { damage: 0.5, cooldown: 0.15 })], ['Deterrence', 1, { dodge: 0.04 }]],
  [['Ferocity', 5, { petCrit: 0.05 }], ['Mortal Shots', 5, { critDamage: 0.1 }], ['Surefooted', 3, { expertise: 0.01 }]],
  [['Intimidation', 1, on('killcommand', { stun: 2 })], ['Barrage', 3, on(['multishot', 'volley'], { damage: 0.07 })], ['Careful Aim', 3, on(['aimedshot', 'killshot'], { crit: 0.06 })], ['Counterattack', 1, { counter: 0.8 }]],
  [['Frenzy', 5, { petHaste: 0.08 }], ['Ranged Weapon Specialization', 5, { might: 0.015 }], ['Lightning Reflexes', 5, { dodge: 0.01, haste: 0.015 }]],
  [['Bestial Wrath', 1, { pet: 0.25, ...on('bestialwrath', { next: 5 }) }], ['Trueshot Aura', 1, { damage: 0.04, ...on('aimedshot', { charges: 1 }) }], ['Lock and Load', 1, ready('dot', 0.12, 'explosiveshot')]],
]);

export const MAGE_TALENTS = tree('mage', [
  [['Improved Arcane Missiles', 5, on('missiles', { damage: 0.04 })], ['Improved Fire Blast', 3, on('fireblast', { damage: 0.05, cost: 1 })], ['Improved Frostbolt', 5, on('frostbolt', { damage: 0.06, gain: 0.03 })]],
  [['Arcane Concentration', 5, { clear: 0.02 }], ['Ignite', 5, { wound: 0.05 }], ['Frostbite', 3, { trapStun: 0.5 }]],
  [['Arcane Meditation', 3, { rageGain: 0.04 }], ['Critical Mass', 3, { crit: 0.02 }], ['Ice Shards', 5, { critDamage: 0.08 }]],
  [['Presence of Mind', 1, ready('auto', 0.1, 'pyroblast')], ['Prismatic Cloak', 2, { wards: 0.02 }], ['Improved Scorch', 3, on('ignite', { damage: 0.08 })], ['Improved Frost Nova', 2, on('nova', { cooldown: 0.15, damage: 0.3 })]],
  [['Arcane Mind', 5, { rageMax: 4, damage: 0.01 }], ['Blast Wave', 1, burst('fireblast', FIRE, 4, 0.5), 'Fire Blast bursts on everything near your target'], ['Shatter', 5, { slowCrit: 0.03 }], ['Ice Block', 1, { cheat: 0.3 }]],
  [['Netherwind Presence', 3, { haste: 0.02 }], ['Fire Power', 5, { might: 0.015 }], ['Master of Elements', 3, { rageGain: 0.04 }], ['Piercing Ice', 3, on(['icelance', 'coneofcold', 'blizzard'], { damage: 0.05 })]],
  [['Arcane Power', 1, { damage: 0.1 }], ['Hot Streak', 1, ready('crit', 0.2, 'pyroblast')], ['Fingers of Frost', 1, ready(['frostbolt'], 0.35, 'icelance')], ['Ice Barrier', 1, { guard: 0.5, shieldDamage: 0.1 }]],
]);

export const ROGUE_TALENTS = tree('rogue', [
  [['Malice', 5, { crit: 0.01 }], ['Improved Sinister Strike', 2, on('sinister', { cost: 2, damage: 0.05 })], ['Opportunity', 5, on(['garrote', 'ambush'], { damage: 0.05 })]],
  [['Improved Eviscerate', 3, on('eviscerate', { damage: 0.08 })], ['Lightning Reflexes', 5, { dodge: 0.01 }], ['Camouflage', 5, { move: 0.02 }]],
  [['Lethality', 5, { critDamage: 0.08 }], ['Ruthlessness', 3, { rageGain: 0.04 }], ['Riposte', 1, { counter: 0.6 }], ['Improved Ambush', 3, on('ambush', { crit: 0.1 })]],
  [['Vile Poisons', 5, { dots: 0.03, ...on('envenom', { damage: 0.05 }) }], ['Dual Wield Specialization', 5, { damage: 0.02, when: 'dual' }], ['Serrated Blades', 3, { dots: 0.06, expertise: 0.005 }]],
  [['Cold Blood', 1, on(['ambush', 'envenom'], { crit: 0.2 })], ['Blade Flurry', 1, { catch: 1, ...on('bladeflurry', { damage: 0.2 }) }], ['Sword Specialization', 5, { extra: 0.01 }], ['Dirty Deeds', 2, { lowDamage: 0.08 }]],
  [['Find Weakness', 3, { damage: 0.02 }], ['Aggression', 3, on(['sinister', 'eviscerate'], { damage: 0.06 })], ['Deadliness', 5, { might: 0.02 }], ['Preparation', 1, { killCd: 2 }]],
  [['Hunger For Blood', 1, { perDot: 0.05 }], ['Adrenaline Rush', 1, { rageGain: 0.25 }], ['Shadow Dance', 1, { stunDamage: 0.15, ...on('ambush', { charges: 1 }) }]],
]);

export const PRIEST_TALENTS = tree('priest', [
  [['Twin Disciplines', 5, { damage: 0.01 }], ['Holy Specialization', 5, on(['smite', 'holynova', 'holyfire', 'penance'], { crit: 0.03 })], ['Spirit Tap', 5, { rageGain: 0.03 }]],
  [['Improved Power Word: Shield', 3, { guard: 0.15 }], ['Divine Fury', 5, on('smite', { damage: 0.05, gain: 0.03 })], ['Improved Shadow Word: Pain', 2, on('swpain', { ticks: 1 })]],
  [['Inner Focus', 1, { clear: 0.1 }], ['Meditation', 3, { rageGain: 0.04 }], ['Searing Light', 2, on(['smite', 'holynova', 'holyfire', 'penance'], { damage: 0.1 })], ['Improved Mind Blast', 5, on('mindblast', { damage: 0.05 })]],
  [['Mental Agility', 5, { rageCost: 0.5 }], ['Improved Healing', 3, on('flashheal', { cooldown: 0.1 })], ['Shadow Weaving', 5, { perDot: 0.01 }]],
  [['Inspiration', 3, { plating: 0.1 }], ['Spirit of Redemption', 1, { cheat: 0.3 }], ['Vampiric Embrace', 1, { drink: 0.03 }], ['Shadow Power', 3, on(['mindblast', 'swdeath'], { crit: 0.05 })]],
  [['Force of Will', 5, { damage: 0.01, crit: 0.01 }], ['Spiritual Healing', 5, { healing: 0.04, damage: 0.01 }], ['Darkness', 5, { might: 0.02 }]],
  [['Power Infusion', 1, { haste: 0.12, ...on('powerinfusion', { next: 5 }) }], ['Surge of Light', 1, { critDamage: 0.2, ...ready('crit', 0.2, 'flashheal') }], ['Shadowform', 1, { damage: 0.08, wards: 0.05 }]],
]);

export const WARLOCK_TALENTS = tree('warlock', [
  [['Improved Corruption', 5, on('corruption', { damage: 0.08 })], ['Demonic Embrace', 5, { vigour: 0.02 }], ['Improved Shadow Bolt', 5, on('shadowbolt', { crit: 0.02 })]],
  [['Improved Curse of Agony', 3, on('curseofagony', { damage: 0.08 })], ['Unholy Power', 5, { pet: 0.06 }], ['Bane', 5, on(['shadowbolt', 'immolate', 'soulfire'], { damage: 0.03 })]],
  [['Improved Drain Life', 5, on('drainlife', { damage: 0.05, heal: 0.005 })], ['Fel Domination', 1, { petHaste: 0.15 }], ['Shadowburn', 1, on('shadowburn', { damage: 0.2 })], ['Cataclysm', 5, { rageCost: 0.4 }]],
  [['Nightfall', 2, ready('dot', 0.06, 'chaosbolt', 'shadowburn')], ['Master Summoner', 2, { petHeal: 0.08 }], ['Improved Immolate', 5, on('immolate', { damage: 0.06 })]],
  [['Siphon Life', 1, { dotLeech: 0.2 }], ['Shadow Embrace', 5, { perDot: 0.03 }], ['Demonic Resilience', 3, { wards: 0.01 }], ['Ruin', 1, { critDamage: 0.3 }]],
  [['Shadow Mastery', 5, { dots: 0.05, damage: 0.03 }], ['Demonic Tactics', 5, { crit: 0.01, petCrit: 0.02 }], ['Emberstorm', 5, { might: 0.02 }]],
  [['Pandemic', 1, { dotCrit: 0.25 }], ['Metamorphosis', 1, { damage: 0.06, plating: 0.5 }], ['Conflagrate', 1, burst('immolate', FIRE, 4, 0.9), 'Immolate explodes on everything near your target']],
]);

export const PALADIN_TALENTS = tree('paladin', [
  [['Divine Strength', 5, { damage: 0.01 }], ['Redoubt', 5, { block: 0.012 }], ['Benediction', 5, { rageCost: 0.4 }]],
  [['Healing Light', 3, on('flashoflight', { heal: 0.03 })], ['Toughness', 5, { plating: 0.02 }], ['Improved Judgement', 2, on('judgement', { cost: 2, damage: 0.05 })]],
  [['Consecration', 1, on('consecration', { ticks: 2 })], ['Improved Hammer of Justice', 3, on('hammerjustice', { stun: 0.4 })], ['Conviction', 5, { crit: 0.01 }], ['Seal of Command', 1, on('sealcommand', { damage: 0.25 })]],
  [['Illumination', 5, { rageGain: 0.03 }], ['Ardent Defender', 5, { lowTaken: 0.04 }], ['Crusade', 3, { damage: 0.02 }]],
  [['Divine Favor', 1, on('flashoflight', { charges: 1 })], ['Reckoning', 5, ready('avoid', 0.12, 'reckoning')], ['One-Handed Weapon Specialization', 5, { damage: 0.02, when: 'one' }], ['Two-Handed Weapon Specialization', 3, { damage: 0.03, when: 'two' }]],
  [['Holy Power', 5, { damage: 0.015, ...on(['judgement', 'holywrath', 'exorcism', 'hammerwrath'], { crit: 0.03 }) }], ['Blessing of Sanctuary', 1, { wards: 0.03, spikes: 0.4 }], ['Vengeance', 5, { critDamage: 0.1 }]],
  [['Holy Shock', 1, on('judgement', { damage: 0.2, heal: 0.03 })], ['Holy Shield', 1, { block: 0.08, counter: 0.6 }], ['The Art of War', 1, ready('crit', 0.15, 'divinestorm', 'exorcism')]],
]);

export const SHAMAN_TALENTS = tree('shaman', [
  [['Concussion', 5, on(['lightningbolt', 'chainlightning', 'flameshock', 'earthshock'], { damage: 0.02 })], ['Ancestral Knowledge', 5, { rageMax: 4 }], ['Improved Healing Wave', 5, { healing: 0.04 }]],
  [['Convection', 5, { rageCost: 0.4 }], ['Thundering Strikes', 5, { crit: 0.01 }], ['Totemic Focus', 5, on(['magmatotem', 'healingstream', 'earthbind'], { cost: 1 })]],
  [['Elemental Focus', 1, { clear: 0.1 }], ['Call of Flame', 3, on(['flameshock', 'magmatotem'], { damage: 0.08 })], ['Improved Lightning Shield', 3, { spikes: 0.2 }], ['Ancestral Healing', 3, { plating: 0.1 }]],
  [['Call of Thunder', 5, on(['lightningbolt', 'chainlightning'], { crit: 0.02 })], ['Improved Fire Totems', 2, { pet: 0.12 }], ['Flurry', 5, { flurry: 0.06 }], ['Healing Grace', 3, { lowTaken: 0.04 }]],
  [['Elemental Fury', 1, { critDamage: 0.3 }], ['Storm Reach', 2, { multishot: 1 }], ['Elemental Weapons', 3, { autos: 0.04, dots: 0.05 }], ['Restorative Totems', 5, on('healingstream', { heal: 0.004 })]],
  [['Lightning Mastery', 5, { damage: 0.01, ...on('lightningbolt', { damage: 0.03, cost: 0.5 }) }], ['Weapon Mastery', 5, { damage: 0.01, autos: 0.03 }], ['Purification', 5, { healing: 0.03, damage: 0.02 }]],
  [['Lightning Overload', 1, burst('lightningbolt', STORM, 4, 0.5), 'Lightning Bolt arcs to everything near your target'], ['Maelstrom Weapon', 1, ready('auto', 0.15, 'lavaburst')], ['Earth Shield', 1, { wards: 0.08, drink: 0.03 }]],
]);

export const DRUID_TALENTS = tree('druid', [
  [['Ferocity', 5, { rageCost: 0.5 }], ['Thick Hide', 5, { plating: 0.03 }], ['Furor', 5, on('pounce', { gain: 0.05 })]],
  [['Feral Aggression', 5, on(['claw', 'mangle'], { damage: 0.03 })], ['Primal Fury', 2, { rageGain: 0.06 }], ['Feral Instinct', 5, on('swipe', { damage: 0.05 })]],
  [['Sharpened Claws', 3, { crit: 0.02 }], ['Infected Wounds', 3, on(['claw', 'mangle'], { slow: 2 })], ['Improved Healing Touch', 5, on('frenziedregeneration', { cooldown: 0.04 })]],
  [['Improved Shred', 2, on('shred', { damage: 0.12 })], ['Savage Fury', 2, on(['rake', 'rip', 'mangle'], { damage: 0.08 })], ['King of the Jungle', 3, { enrage: 0.05 }], ['Omen of Clarity', 1, { clear: 0.1 }]],
  [['Predatory Instincts', 3, { critDamage: 0.08 }], ['Improved Mangle', 3, on('mangle', { cooldown: 0.08, cost: 1 })], ['Survival Instincts', 1, { cheat: 0.3 }], ['Gift of Nature', 5, { healing: 0.04 }]],
  [['Heart of the Wild', 5, { might: 0.02 }], ['Tooth and Claw', 5, { autos: 0.03, damage: 0.01 }], ['Protector of the Pack', 3, { wards: 0.015 }]],
  [['Leader of the Pack', 1, { crit: 0.05, drink: 0.02 }], ['Pulverize', 1, burst('mangle', WILD, 4, 0.8), 'Mangle bursts on everything near your target'], ['Tree of Life', 1, { vigour: 0.08, damage: 0.05, wards: 0.04 }]],
]);

export const DREADKNIGHT_TALENTS = tree('dreadknight', [
  [['Blade Barrier', 5, { wards: 0.01 }], ['Improved Icy Touch', 3, on(['rimestrike', 'gravechill'], { damage: 0.05 })], ['Ravenous Dead', 3, { pet: 0.08 }]],
  [['Bladed Armor', 5, { damage: 0.01 }], ['Two-Handed Weapon Specialization', 2, { damage: 0.03, when: 'two' }], ['Nerves of Cold Steel', 3, { damage: 0.02, when: 'dual' }], ['Outbreak', 3, on('blightstrike', { damage: 0.1 })]],
  [['Dark Conviction', 5, { crit: 0.01 }], ['Black Ice', 5, on(['rimestrike', 'hoarblast', 'blightstrike', 'gravechill'], { damage: 0.05 })], ['Necrosis', 5, { autos: 0.03 }]],
  [['Improved Rune Tap', 3, on('gravehunger', { cooldown: 0.08 })], ['Killing Machine', 5, { clear: 0.03 }], ['Epidemic', 2, on('blightstrike', { ticks: 1 })]],
  [['Bloody Vengeance', 3, { critDamage: 0.1 }], ['Improved Death Strike', 2, on('gravehunger', { damage: 0.15, crit: 0.05 })], ['Rime', 3, ready(['runebreaker'], 0.15, 'hoarblast')], ['Unholy Blight', 1, spread('blightstrike', VENOM), 'Plague Strike’s disease takes hold of everything near your target']],
  [['Will of the Necropolis', 3, { lowTaken: 0.05 }], ["Abomination's Might", 2, { damage: 0.02 }], ['Merciless Combat', 2, { lowDamage: 0.08 }], ['Desolation', 5, { might: 0.01 }]],
  [['Dancing Rune Weapon', 1, { extra: 0.15 }], ['Howling Blast', 1, on('hoarblast', { charges: 1 })], ['Sudden Doom', 1, ready('auto', 0.12, 'plaguebolt')]],
]);

export const CLASS_TALENTS: Record<ClassId, Talent[]> = { knight: TALENTS, archer: ARCHER_TALENTS, mage: MAGE_TALENTS, rogue: ROGUE_TALENTS, priest: PRIEST_TALENTS, warlock: WARLOCK_TALENTS, paladin: PALADIN_TALENTS, shaman: SHAMAN_TALENTS, druid: DRUID_TALENTS, dreadknight: DREADKNIGHT_TALENTS };
