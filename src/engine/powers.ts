// The powers on orange items (Steve 2026-12-23, from the Diablo Immortal review: "Orange items that change a skill"):
// each changes what one of a class's skills does, and is yours for good once found. A power sits in an armour slot, not
// in the item: the wardrobe puts any you've found for a slot on whatever you wear there (src/ui/profile.ts). Each is made
// of parts, all worked by `empower` in sim.ts as its skill lands. Damage is in units of a normal swing or shot, as the
// skills' (skills.ts), at the skill's own rank.
import type { GroundDef } from './skills';
import type { AbilityId } from './tuning';

export type PowerSlot = 'head' | 'shoulders' | 'chest' | 'hands' | 'legs' | 'feet';
/** A power's colour and sound (src/ui/skillFx.ts). */
export type Hue = 'fire' | 'frost' | 'shadow' | 'holy' | 'nature' | 'storm' | 'blood' | 'steel' | 'arcane' | 'fel';
/** What bursts where the skill lands: on everything within `radius` m, or leaping to the `leaps` nearest others. */
export interface BurstDef {
  radius: number; damage?: number; leaps?: number;
  again?: number; // it comes this long after (s), as the skill struck twice
  slow?: number; stun?: number; // seconds
  pull?: true; // drags them in to the middle
  spread?: true; // the skill's own damage over time takes hold of them all
}
export interface Power {
  name: string; slot: PowerSlot; skill: AbilityId; hue: Hue; // name: the orange item's
  line: string; // what it does to the skill, on the item
  first?: true; // the certain one, at POWER.level
  burst?: BurstDef; ground?: GroundDef;
  trail?: GroundDef; // left behind along a rush or a spring back
  heal?: number; guard?: number; // a share of your most health
  kill?: BurstDef & { gain?: number }; // if the skill kills: a burst from the body, and this much rage (Energy, Mana, Focus)
}
/** How the orange items come: from level `level`, the first mob you kill gives the certain one (`first`) if you've none
 *  yet; after that a kill has `kill` chance (a rare elite `rare`, a boss `boss`) of one you've not found, for a skill your
 *  level allows. `budget`: × a green's stat points (a blue 1.5, an epic 2). */
export const POWER = { level: 20, kill: 0.001, rare: 0.06, boss: 0.1, budget: 1.75, step: 1.5 };
const FIRE: GroundDef = { ticks: 5, every: 0.8, radius: 3, damage: 0.15 };
const TRAIL: GroundDef = { ticks: 5, every: 0.8, radius: 1.5, damage: 0.2 };
const table = <T extends Record<string, Power>>(t: T) => t;

export const POWERS = table({
  // The Warrior's.
  emberstride: { name: 'Emberstride Sabatons', slot: 'feet', skill: 'charge', hue: 'fire', line: 'Charge leaves a trail of fire', first: true, trail: TRAIL },
  stormfists: { name: 'Thunderhand Fists', slot: 'hands', skill: 'heroic', hue: 'storm', line: 'Heroic Strike sends lightning to four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  secondthunder: { name: 'Helm of the Second Thunder', slot: 'head', skill: 'thunderclap', hue: 'storm', line: 'Thunder Clap strikes twice', burst: { radius: 5, damage: 0.6, again: 0.6 } },
  bloodtide: { name: 'Bloodtide Breastplate', slot: 'chest', skill: 'rend', hue: 'blood', line: 'Rend takes hold of everything near your target', burst: { radius: 5, spread: true } },
  wideswath: { name: 'Pauldrons of the Wide Swath', slot: 'shoulders', skill: 'cleave', hue: 'steel', line: 'Cleave cuts everything around your target', burst: { radius: 4, damage: 0.45 } },
  maelstrom: { name: 'Maelstrom Legplates', slot: 'legs', skill: 'whirlwind', hue: 'steel', line: 'Whirlwind drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  faultline: { name: 'Faultline Greaves', slot: 'legs', skill: 'mortalstrike', hue: 'fire', line: 'Mortal Strike splits the ground, and it burns', ground: FIRE },
  headsman: { name: "Headsman's Cuirass", slot: 'chest', skill: 'execute', hue: 'blood', line: 'An enemy slain by Execute bursts over the rest', kill: { radius: 5, damage: 1.5 } },
  // The Hunter's.
  cinderstep: { name: 'Cinderstep Treads', slot: 'feet', skill: 'concussive', hue: 'fire', line: 'Concussive Shot explodes on everything near your target', first: true, burst: { radius: 3.5, damage: 0.5 } },
  forkedstring: { name: 'Forkstring Grips', slot: 'hands', skill: 'arcane', hue: 'arcane', line: 'Arcane Shot leaps to four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  longwinter: { name: 'Hood of the Long Winter', slot: 'head', skill: 'trap', hue: 'frost', line: 'Frost Trap springs twice', burst: { radius: 5, damage: 0.6, slow: 10, again: 0.8 } },
  venomtide: { name: 'Venomtide Jerkin', slot: 'chest', skill: 'sting', hue: 'nature', line: 'Poison Sting leaves a pool of venom', ground: FIRE },
  emberfall: { name: 'Emberfall Shoulderpads', slot: 'shoulders', skill: 'multishot', hue: 'fire', line: 'Multi-Shot sets the ground alight', ground: FIRE },
  secondblast: { name: 'Breeches of the Second Blast', slot: 'legs', skill: 'explosiveshot', hue: 'fire', line: 'Explosive Shot goes off twice', burst: { radius: 3.5, damage: 0.7, again: 0.5 } },
  splinterheart: { name: 'Splinterheart Tunic', slot: 'chest', skill: 'aimedshot', hue: 'steel', line: 'Aimed Shot splinters into everything near your target', burst: { radius: 4, damage: 0.9 } },
  scorchtrail: { name: 'Scorchtrail Leggings', slot: 'legs', skill: 'disengage', hue: 'fire', line: 'Disengage leaves a trail of fire', trail: TRAIL },
  // The Mage's.
  shatterstep: { name: 'Shatterstep Slippers', slot: 'feet', skill: 'frostbolt', hue: 'frost', line: 'Frostbolt shatters over everything near your target', first: true, burst: { radius: 3.5, damage: 0.5, slow: 4 } },
  openflame: { name: 'Gloves of the Open Flame', slot: 'hands', skill: 'fireblast', hue: 'fire', line: 'Fire Blast leaves the ground burning', ground: FIRE },
  deepwinter: { name: 'Cowl of Deep Winter', slot: 'head', skill: 'nova', hue: 'frost', line: 'Frost Nova bursts twice', burst: { radius: 5, damage: 0.6, slow: 10, again: 0.6 } },
  wildfire: { name: 'Wildfire Robe', slot: 'chest', skill: 'ignite', hue: 'fire', line: 'Ignite takes hold of everything near your target', burst: { radius: 6, spread: true } },
  arcanetide: { name: 'Mantle of the Arcane Tide', slot: 'shoulders', skill: 'missiles', hue: 'arcane', line: 'Arcane Missiles shields you', guard: 0.08 },
  whiteout: { name: 'Whiteout Leggings', slot: 'legs', skill: 'coneofcold', hue: 'frost', line: 'Cone of Cold leaves the ground frozen', ground: { ...FIRE, radius: 4.5, slow: 2 } },
  stormseye: { name: "Robe of the Storm's Eye", slot: 'chest', skill: 'blizzard', hue: 'frost', line: 'Blizzard drags enemies in to its middle', burst: { radius: 7, damage: 0.3, pull: true } },
  twinpyre: { name: 'Twinpyre Trousers', slot: 'legs', skill: 'flamestrike', hue: 'fire', line: 'Flamestrike strikes twice', burst: { radius: 4, damage: 0.6, again: 0.6 } },
  // The Rogue's.
  nightstep: { name: 'Nightstep Boots', slot: 'feet', skill: 'cheapshot', hue: 'shadow', line: 'Cheap Shot leaves a trail of burning shadow', first: true, trail: TRAIL },
  fivefingers: { name: 'Gloves of Flying Steel', slot: 'hands', skill: 'sinister', hue: 'steel', line: 'Sinister Strike throws knives at four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  redmist: { name: 'Hood of the Red Mist', slot: 'head', skill: 'garrote', hue: 'blood', line: 'Garrote takes hold of everything near your target', burst: { radius: 5, spread: true } },
  whirlingedge: { name: 'Whirling Edge Shoulderpads', slot: 'shoulders', skill: 'bladeflurry', hue: 'steel', line: 'Blade Flurry cuts everything around your target', burst: { radius: 4, damage: 0.45 } },
  crimsonpool: { name: 'Jerkin of the Crimson Pool', slot: 'chest', skill: 'rupture', hue: 'blood', line: 'Rupture leaves a pool of burning blood', ground: FIRE },
  quickkill: { name: 'Breeches of the Quick Kill', slot: 'legs', skill: 'eviscerate', hue: 'blood', line: 'A kill with Eviscerate gives 40 Energy and bursts over the rest', kill: { radius: 4.5, damage: 1, gain: 40 } },
  firstcut: { name: 'Tunic of the First Cut', slot: 'chest', skill: 'ambush', hue: 'shadow', line: 'Ambush strikes everything near your target', burst: { radius: 4, damage: 0.9 } },
  miasma: { name: 'Miasma Leggings', slot: 'legs', skill: 'envenom', hue: 'nature', line: 'Envenom leaves a cloud of poison', ground: { ...FIRE, damage: 0.22 } },
  // The Priest's.
  dawnstep: { name: 'Dawnstep Sandals', slot: 'feet', skill: 'smite', hue: 'holy', line: 'Smite bursts over everything near your target and heals you', first: true, burst: { radius: 3.5, damage: 0.45 }, heal: 0.02 },
  brokenmind: { name: 'Handwraps of the Broken Mind', slot: 'hands', skill: 'mindblast', hue: 'shadow', line: 'Mind Blast leaps to four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  sharedgrief: { name: 'Robe of Shared Grief', slot: 'chest', skill: 'swpain', hue: 'shadow', line: 'Shadow Word: Pain takes hold of everything near your target', burst: { radius: 6, spread: true } },
  pestilence: { name: 'Circlet of Pestilence', slot: 'head', skill: 'devouringplague', hue: 'shadow', line: 'Devouring Plague fouls the ground', ground: FIRE },
  seconddawn: { name: 'Mantle of the Second Dawn', slot: 'shoulders', skill: 'holynova', hue: 'holy', line: 'Holy Nova bursts twice', burst: { radius: 5, damage: 0.45, again: 0.5 } },
  searingmercy: { name: 'Leggings of Searing Mercy', slot: 'legs', skill: 'flashheal', hue: 'holy', line: 'Flash Heal burns everything around you', burst: { radius: 6, damage: 1.2 } },
  endlessscream: { name: 'Raiment of the Endless Scream', slot: 'chest', skill: 'psychicscream', hue: 'shadow', line: 'Psychic Scream stuns', burst: { radius: 5, damage: 0.4, stun: 2 } },
  lastrites: { name: 'Trousers of the Last Rites', slot: 'legs', skill: 'swdeath', hue: 'shadow', line: 'An enemy slain by Shadow Word: Death bursts over the rest', kill: { radius: 5, damage: 1.5 } },
  // The Warlock's.
  felstep: { name: 'Felstep Slippers', slot: 'feet', skill: 'deathcoil', hue: 'fel', line: 'Death Coil sets the ground alight with fel fire', first: true, ground: FIRE },
  splitshadow: { name: 'Gloves of Split Shadow', slot: 'hands', skill: 'shadowbolt', hue: 'shadow', line: 'Shadow Bolt leaps to four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  fullrot: { name: 'Robe of the Creeping Rot', slot: 'chest', skill: 'corruption', hue: 'fel', line: 'Corruption takes hold of everything near your target', burst: { radius: 6, spread: true } },
  cinderhorns: { name: 'Cinderhorn Cowl', slot: 'head', skill: 'immolate', hue: 'fire', line: 'Immolate explodes on everything near your target', burst: { radius: 3.5, damage: 0.45 } },
  hungeringdark: { name: 'Mantle of the Hungering Dark', slot: 'shoulders', skill: 'drainlife', hue: 'shadow', line: 'Drain Life feeds on everything near your target', burst: { radius: 4, damage: 0.6 }, heal: 0.04 },
  ashfall: { name: 'Ashrain Leggings', slot: 'legs', skill: 'rainoffire', hue: 'fire', line: 'Rain of Fire leaves the ground burning', ground: { ...FIRE, radius: 4 } },
  sharedagony: { name: 'Vestments of Shared Agony', slot: 'chest', skill: 'curseofagony', hue: 'shadow', line: 'Curse of Agony takes hold of everything near your target', burst: { radius: 6, spread: true } },
  secondseed: { name: 'Trousers of the Second Seed', slot: 'legs', skill: 'seedofcorruption', hue: 'fel', line: 'Seed of Corruption bursts twice', burst: { radius: 4.5, damage: 0.6, again: 0.6 } },
  // The Paladin's.
  hammerfall: { name: 'Hammerfall Sabatons', slot: 'feet', skill: 'hammerjustice', hue: 'holy', line: 'Hammer of Justice bursts into light over everything near it', first: true, burst: { radius: 4, damage: 0.5 } },
  swiftverdict: { name: 'Gauntlets of the Swift Verdict', slot: 'hands', skill: 'judgement', hue: 'holy', line: 'Judgement leaps to four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  hallowed: { name: 'Helm of Hallowed Ground', slot: 'head', skill: 'consecration', hue: 'holy', line: 'Consecration erupts as it is laid', burst: { radius: 4.5, damage: 0.7 } },
  fullcommand: { name: 'Pauldrons of High Command', slot: 'shoulders', skill: 'sealcommand', hue: 'holy', line: 'Seal of Command strikes everything around your target', burst: { radius: 4, damage: 0.45 } },
  radiance: { name: 'Legplates of Radiance', slot: 'legs', skill: 'flashoflight', hue: 'holy', line: 'Flash of Light burns everything around you', burst: { radius: 6, damage: 1.2 } },
  gatheringstorm: { name: 'Breastplate of the Gathering Storm', slot: 'chest', skill: 'divinestorm', hue: 'storm', line: 'Divine Storm drags enemies in to you', burst: { radius: 8, damage: 0.3, pull: true } },
  twicewrath: { name: 'Breastplate of Twofold Wrath', slot: 'chest', skill: 'holywrath', hue: 'holy', line: 'Holy Wrath strikes twice', burst: { radius: 5, damage: 0.6, again: 0.6 } },
  brightshield: { name: 'Legguards of the Burning Shield', slot: 'legs', skill: 'avengersshield', hue: 'fire', line: "Avenger's Shield leaves the ground burning", ground: FIRE },
  // The Shaman's.
  rimewake: { name: 'Rimewake Boots', slot: 'feet', skill: 'frostshock', hue: 'frost', line: 'Frost Shock freezes the ground around your target', first: true, ground: { ...FIRE, slow: 2 } },
  forkedsky: { name: 'Gauntlets of the Forked Sky', slot: 'hands', skill: 'lightningbolt', hue: 'storm', line: 'Lightning Bolt leaps to four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  grassfire: { name: 'Grassfire Hauberk', slot: 'chest', skill: 'flameshock', hue: 'fire', line: 'Flame Shock takes hold of everything near your target', burst: { radius: 6, spread: true } },
  firstember: { name: 'Headdress of the First Ember', slot: 'head', skill: 'magmatotem', hue: 'fire', line: 'Magma Totem erupts as it is planted', burst: { radius: 4.5, damage: 0.8 } },
  rollingthunder: { name: 'Spaulders of Rolling Thunder', slot: 'shoulders', skill: 'chainlightning', hue: 'storm', line: 'Chain Lightning strikes twice', burst: { radius: 6, damage: 0.45, again: 0.5 } },
  deepspring: { name: 'Legguards of the Deep Spring', slot: 'legs', skill: 'healingstream', hue: 'frost', line: 'Healing Stream Totem shields you', guard: 0.15 },
  undertow: { name: 'Undertow Hauberk', slot: 'chest', skill: 'earthbind', hue: 'nature', line: 'Earthbind Totem drags enemies in to it', burst: { radius: 8, damage: 0.4, pull: true } },
  moltencore: { name: 'Leggings of the Molten Heart', slot: 'legs', skill: 'lavaburst', hue: 'fire', line: 'Lava Burst leaves the ground molten', ground: { ...FIRE, damage: 0.22 } },
  // The Druid's.
  briarstep: { name: 'Briarstep Boots', slot: 'feet', skill: 'pounce', hue: 'nature', line: 'Pounce leaves a trail of thorns', first: true, trail: TRAIL },
  wildswipe: { name: 'Gloves of the Wild Hunt', slot: 'hands', skill: 'claw', hue: 'blood', line: 'Claw rips into four more enemies', burst: { radius: 8, leaps: 4, damage: 0.35 } },
  redharvest: { name: 'Vest of the Red Harvest', slot: 'chest', skill: 'rake', hue: 'blood', line: 'Rake takes hold of everything near your target', burst: { radius: 5, spread: true } },
  wideclaw: { name: 'Spaulders of the Great Bear', slot: 'shoulders', skill: 'swipe', hue: 'steel', line: 'Swipe tears everything around your target', burst: { radius: 4, damage: 0.45 } },
  feast: { name: 'Cowl of the Feast', slot: 'head', skill: 'mangle', hue: 'blood', line: 'Mangle heals you', heal: 0.05 },
  dreadroar: { name: 'Kilt of the Dread Roar', slot: 'legs', skill: 'roar', hue: 'nature', line: 'Demoralizing Roar stuns', burst: { radius: 5, damage: 0.3, stun: 1.5 } },
  thornheart: { name: 'Thornheart Vest', slot: 'chest', skill: 'thrash', hue: 'nature', line: 'Thrash leaves the ground thick with thorns', ground: { ...FIRE, radius: 4 } },
  greenwrath: { name: 'Leggings of the Green Wrath', slot: 'legs', skill: 'frenziedregeneration', hue: 'nature', line: 'Frenzied Regeneration bursts over everything around you', burst: { radius: 6, damage: 1.2 } },
});
export type PowerId = keyof typeof POWERS;
export const CLASS_POWERS = {
  knight: ['emberstride', 'stormfists', 'secondthunder', 'bloodtide', 'wideswath', 'maelstrom', 'faultline', 'headsman'],
  archer: ['cinderstep', 'forkedstring', 'longwinter', 'venomtide', 'emberfall', 'secondblast', 'splinterheart', 'scorchtrail'],
  mage: ['shatterstep', 'openflame', 'deepwinter', 'wildfire', 'arcanetide', 'whiteout', 'stormseye', 'twinpyre'],
  rogue: ['nightstep', 'fivefingers', 'redmist', 'whirlingedge', 'crimsonpool', 'quickkill', 'firstcut', 'miasma'],
  priest: ['dawnstep', 'brokenmind', 'sharedgrief', 'pestilence', 'seconddawn', 'searingmercy', 'endlessscream', 'lastrites'],
  warlock: ['felstep', 'splitshadow', 'fullrot', 'cinderhorns', 'hungeringdark', 'ashfall', 'sharedagony', 'secondseed'],
  paladin: ['hammerfall', 'swiftverdict', 'hallowed', 'fullcommand', 'radiance', 'gatheringstorm', 'twicewrath', 'brightshield'],
  shaman: ['rimewake', 'forkedsky', 'grassfire', 'firstember', 'rollingthunder', 'deepspring', 'undertow', 'moltencore'],
  druid: ['briarstep', 'wildswipe', 'redharvest', 'wideclaw', 'feast', 'dreadroar', 'thornheart', 'greenwrath'],
} as const satisfies Record<string, readonly PowerId[]>;
export const powerOf = (id: string): Power | undefined => (POWERS as Record<string, Power>)[id];
