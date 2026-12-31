// The skills past each class's first eight (Steve 2026-12-23: "many skills to unlock but the player selects their load
// out", for all nine classes at once). The first eight still run as their Warrior's or Hunter's twins (TWIN in
// tuning.ts); these are made of parts, any mix of them, all worked by `castSkill` and `landSkill` in sim.ts. Damage is in
// units of a normal swing or shot, as every ability's. Nothing here lasts by the clock on you: what readies your next
// blows is counted in blows, and a shield stands till it's broken (docs/design.md: no time pressure).
import type { AbilityId } from './tuning';

/** A patch of ground (or a storm round you, `follow`) hitting everything on it every so often. */
export interface GroundDef { ticks: number; every: number; radius: number; damage?: number; heal?: number; slow?: number; follow?: true }
export interface Skill {
  name: string; level: number; rage: number; // (rage under 0: a builder, for the big button)
  line: string; // what it does, in a line
  /** Whom it's for: your target (melee reach, or a caster's range; `range` its own), or all round you. */
  aim: 'target' | 'self'; range?: number;
  cooldown?: number;
  charges?: number; // it can be used this many times before its cooldown matters: each use puts one more on, and one comes back at a time
  damage?: number;
  radius?: number; // everything this near the target (or you)
  targets?: number; // at most this many of them
  dot?: { ticks: number; every: number; damage: number; leech?: number; grows?: true }; // on each it hits (leech: the share of each tick that heals you; grows: weak at first and stronger with every tick, `damage` the middle one's)
  stun?: number; slow?: number; // seconds
  heal?: number; // a share of your most health
  guard?: number; // a shield of this share of your most health, till it's broken
  next?: { n: number; bonus: number }; // your next `n` auto attacks hit this much harder
  perDot?: number; // this much more damage for each bleed, poison or burn of yours on the target
  quick?: { n: number; haste: number }; // your next `n` auto attacks come this much faster (Steve 2026-12-28: counted, never by the clock)
  poison?: { n: number; bonus: number }; // your next `n` auto attacks that land do this much more, kept till used; put on again, there are `n` again
  vanish?: number; // whatever's after you loses you for this long (s), or till you strike
  fresh?: number; // this much more damage on a target still above `FRESH_OVER` of its health, or struck from Vanish
  pair?: { on: 'slow' | 'poison' | 'immolate'; more: number }; // this much more damage on a target that's slowed, while your weapons are poisoned, or with that skill's burn on it
  renew?: true; // every damage over time of yours on the target starts again
  ground?: GroundDef;
  move?: 'leap' | 'step' | 'back' | 'blink'; // rush in, appear behind the target, spring away from it, or be gone the way you're heading (away from your target, standing still)
  fall?: true; // it falls out of the sky (SKILL_FALL s), or breaks out of the ground, on the spot the target stood
  pet?: true; // your pet does it (its bite's look, wherever it stands)
  flies?: true; // a melee class's own bolt, flying to its target (a caster's does anyway, but for DIRECT's)
  petNext?: { n: number; bonus: number }; // your pet's next `n` bites hit this much harder
  // (Steve 2026-12-31, "Check spells what they really do": the parts WoW's own effects needed.)
  fear?: number; spins?: true; // each it hits runs from you in terror this long (s; `spins`: staggers about on the spot, disoriented), till a blow of yours brings it round (FEAR); never a boss
  breaks?: true; // it breaks off a spell being cast, a boss's too, as Pummel does
  weaken?: { by: number; time: number }; // their blows land this much softer for so long
  perMark?: number; // this much more damage for each stack of your class's mark on the target (Expose Armor, Faerie Fire)
  marks?: number; // it leaves this many stacks of the mark at once
  stunKind?: number; // stuns only the undead and demons it hits, for this long (s)
  after?: 'kill'; // it pops up once you've killed something, and waits to be used
  surge?: { n: number; haste?: number; cheap?: number; more?: number }; // your next `n` abilities: attacks and abilities come this much faster, cost this much less, all damage and healing this much more
  ready?: { crit?: true }; // your next ability costs nothing: and has no cooldown, or (`crit`) is a sure critical strike
  seal?: { n: number; damage: number; more: number }; // your next `n` auto attacks that land deal this much more, to `more` other enemies near too
  again?: { n: number; chance: number; more: number }; // your next `n` auto attacks may each come `more` times over again
  immune?: number; // the next so many blows can't hurt you
  bones?: { n: number; cut: number }; // the next `n` blows land this much softer
  frenzy?: { n: number; targets: number; skill: string }; // your next `n` uses of `skill` hit up to `targets` enemies, with no cooldown and at half the cost
  primes?: true; // a talent that readies it (Talent.ready) has its next one cost nothing
}
/** Terror (Skill.fear): how fast they run, a share of their own speed, how far at most (m), and the chance that a blow of yours brings one round (WoW's: "Damage caused may interrupt the effect"). */
export const FEAR = { speed: 0.75, far: 7, wakes: 0.3 };
/** How many of a counted skill's `n` blows are its last: its button shakes at each (Steve 2026-12-28). */
export const lastFew = (n: number) => Math.min(5, Math.round(n / 4));
/** How long what falls from the sky takes to land, s. */
export const SKILL_FALL = 0.4;
/** What a Primary puts in the bar, at rank 1: most of what fills it (RAGE, tuning.ts). */
export const GIVES = 20;
/** A target with more than this share of its health left is still one to open on (`fresh`: Ambush). Low enough that a few auto
 *  attacks first, or Cheap Shot, don't spoil it (Steve 2026-12-29). */
export const FRESH_OVER = 0.75;
const table = <T extends Record<string, Skill>>(t: T) => t;

export const SKILLS = table({
  // The Warrior's.
  whirlwind: { name: 'Whirlwind', level: 16, rage: 25, aim: 'self', radius: 4, damage: 3.6, cooldown: 8, line: 'Strikes all nearby enemies at once for heavy damage' },
  victoryrush: { name: 'Victory Rush', level: 20, rage: 0, after: 'kill', aim: 'target', damage: 1.8, heal: 0.12, line: 'Strikes your target and heals you. Usable after you kill an enemy' },
  mortalstrike: { name: 'Mortal Strike', level: 28, rage: 30, aim: 'target', damage: 5, cooldown: 6, line: 'Strikes your target for heavy damage' },
  heroicleap: { name: 'Heroic Leap', level: 36, rage: -GIVES, aim: 'target', range: 12, move: 'leap', radius: 4.5, damage: 1.2, stun: 0.6, cooldown: 5, charges: 2, line: 'Leaps to your target, damaging and stunning enemies where you land. Generates Rage' },
  intimidatingshout: { name: 'Intimidating Shout', level: 40, rage: 15, aim: 'self', radius: 6, stun: 3, cooldown: 15, line: 'Stuns all nearby enemies with fear' },
  concussionblow: { name: 'Concussion Blow', level: 44, rage: 15, aim: 'target', damage: 2, stun: 4, cooldown: 12, line: 'Damages and stuns your target' },
  bladestorm: { name: 'Bladestorm', level: 50, rage: 40, aim: 'self', cooldown: 20, ground: { ticks: 8, every: 0.4, radius: 5, damage: 1, follow: true }, line: 'Strikes all nearby enemies repeatedly as you move' },
  // The Hunter's.
  rapidfire: { name: 'Rapid Fire', level: 12, rage: 15, aim: 'self', quick: { n: 12, haste: 0.4 }, cooldown: 25, line: 'Increases attack speed' },
  scatter: { name: 'Scatter Shot', level: 34, rage: 10, aim: 'target', damage: 0.5, fear: 4, spins: true, breaks: true, cooldown: 12, line: 'Damages and disorients your target, interrupting its spell' },
  aimedshot: { name: 'Aimed Shot', level: 14, rage: 25, aim: 'target', damage: 3.2, fresh: 0.6, cooldown: 6, line: 'Shoots your target for heavy damage, increased against healthy enemies' },
  explosiveshot: { name: 'Explosive Shot', level: 24, rage: 25, aim: 'target', damage: 1.3, dot: { ticks: 2, every: 1, damage: 0.9 }, pair: { on: 'slow', more: 0.5 }, cooldown: 4, charges: 2, line: 'Lodges an explosive charge in your target that blasts it again every second. The first blast is increased against slowed enemies' },
  killcommand: { name: 'Kill Command', level: 28, rage: 20, aim: 'target', damage: 3.7, pet: true, cooldown: 6, charges: 2, line: 'Commands your pet to savage your target' },
  volley: { fall: true, name: 'Volley', level: 32, rage: 30, aim: 'target', cooldown: 8, ground: { ticks: 6, every: 0.5, radius: 5, damage: 0.8 }, line: 'Rains arrows on the area around your target' },
  disengage: { name: 'Disengage', level: 36, rage: -GIVES, aim: 'target', move: 'back', radius: 4, damage: 1.4, slow: 4, cooldown: 5, charges: 2, line: 'Leaps backwards, damaging and slowing enemies. Generates Focus' },
  bestialwrath: { name: 'Bestial Wrath', level: 44, rage: 25, aim: 'self', petNext: { n: 10, bonus: 0.6 }, cooldown: 20, line: 'Increases your pet\'s damage' },
  chimerashot: { name: 'Chimera Shot', level: 50, rage: 35, aim: 'target', damage: 6, renew: true, cooldown: 8, line: 'Deals heavy damage and refreshes your poisons on the target' },
  // The Mage's.
  icelance: { name: 'Ice Lance', level: 12, rage: 15, aim: 'target', damage: 0.75, pair: { on: 'slow', more: 2 }, primes: true, line: 'Deals Frost damage, tripled against slowed enemies' },
  pyroblast: { name: 'Pyroblast', level: 34, rage: 30, aim: 'target', damage: 3.6, dot: { ticks: 4, every: 1, damage: 0.25 }, primes: true, cooldown: 8, line: 'Hurls an immense fireball that deals heavy Fire damage and burns your target' },
  coneofcold: { name: 'Cone of Cold', level: 14, rage: 15, aim: 'self', radius: 5.5, damage: 1.7, slow: 6, cooldown: 5, line: 'Damages and slows all nearby enemies' },
  manashield: { name: 'Mana Shield', level: 20, rage: 20, aim: 'self', guard: 0.2, cooldown: 12, line: 'Absorbs damage until broken' },
  blizzard: { fall: true, name: 'Blizzard', level: 28, rage: 25, aim: 'target', cooldown: 8, ground: { ticks: 7, every: 0.5, radius: 5, damage: 0.5, slow: 2 }, line: 'Damages and slows enemies around your target' },
  scorch: { name: 'Scorch', level: 30, rage: -GIVES, aim: 'target', damage: 1.5, cooldown: 5, charges: 2, line: 'Scorches your target for Fire damage. Generates Mana' },
  blink: { name: 'Blink', level: 36, rage: 10, aim: 'self', move: 'blink', cooldown: 12, line: 'Teleports you the way you are heading, or away from your target' },
  flamestrike: { fall: true, name: 'Flamestrike', level: 40, rage: 20, aim: 'target', radius: 4, damage: 1.6, dot: { ticks: 4, every: 1, damage: 0.3 }, cooldown: 6, charges: 2, line: 'Burns your target and all enemies near it, dealing further damage over time' },
  presence: { name: 'Presence of Mind', level: 44, rage: 0, aim: 'self', ready: {}, cooldown: 20, line: 'Your next ability costs no Mana and has no cooldown' },
  meteor: { fall: true, name: 'Meteor', level: 50, rage: 35, aim: 'target', radius: 5, damage: 5, stun: 1, cooldown: 15, line: 'Damages and stuns your target and all enemies near it' },
  // The Rogue's.
  eviscerate: { name: 'Eviscerate', level: 16, rage: 30, aim: 'target', damage: 1.7, perMark: 0.7, cooldown: 5, line: 'Finishing move. Deals more damage for each stack of Expose Armor on your target' },
  fanofknives: { name: 'Fan of Knives', level: 40, rage: 25, aim: 'self', radius: 6, damage: 2.7, cooldown: 4, line: 'Damages all nearby enemies' },
  sliceanddice: { name: 'Slice and Dice', level: 8, rage: 20, aim: 'self', quick: { n: 40, haste: 0.4 }, line: 'Increases attack speed' },
  ambush: { name: 'Ambush', level: 18, rage: 20, aim: 'target', damage: 2, fresh: 0.5, cooldown: 4, line: 'Deals increased damage to healthy enemies, or from Vanish' },
  instantpoison: { name: 'Instant Poison', level: 20, rage: 20, aim: 'self', poison: { n: 100, bonus: 0.4 }, line: 'Coats your weapons in poison, increasing auto attack damage' },
  vanish: { name: 'Vanish', level: 22, rage: 0, aim: 'self', vanish: 6, cooldown: 20, line: 'Hides you from all enemies until you attack. Readies Ambush' },
  envenom: { name: 'Envenom', level: 24, rage: 25, aim: 'target', damage: 1.8, perDot: 1.6, pair: { on: 'poison', more: 0.4 }, cooldown: 4, line: 'Damages your target. Deals more if it is bleeding from Garrote, and while Instant Poison is on your weapons' },
  gouge: { name: 'Gouge', level: 30, rage: 10, aim: 'target', damage: 1.5, stun: 4, cooldown: 10, line: 'Damages and stuns your target' },
  shadowstep: { name: 'Shadowstep', level: 36, rage: -GIVES, aim: 'target', range: 12, move: 'step', damage: 1.4, stun: 0.6, cooldown: 5, charges: 2, line: 'Teleports you behind an enemy, damaging and stunning it. Generates Focus' },
  killingspree: { name: 'Killing Spree', level: 50, rage: 40, aim: 'target', range: 8, radius: 6, targets: 7, damage: 4.5, cooldown: 18, line: 'Strikes your target and all enemies near it for heavy damage' },
  // The Priest's.
  smite: { name: 'Smite', level: 1, rage: -GIVES, aim: 'target', damage: 1.5, cooldown: 4, line: 'Deals Holy damage to your target. Generates Mana' },
  pwshield: { name: 'Power Word: Shield', level: 6, rage: 20, aim: 'self', guard: 0.3, cooldown: 12, line: 'Absorbs damage until broken' },
  holynova: { name: 'Holy Nova', level: 14, rage: 20, aim: 'self', radius: 5.5, damage: 1.7, heal: 0.04, line: 'Damages all nearby enemies and heals you' },
  psychicscream: { name: 'Psychic Scream', level: 18, rage: 15, aim: 'self', radius: 6, fear: 8, cooldown: 15, line: 'Causes all nearby enemies to flee in terror. Damage may interrupt it' },
  mindflay: { name: 'Mind Flay', level: 22, rage: 20, aim: 'target', damage: 2, slow: 3, line: 'Assaults your target\'s mind, dealing Shadow damage and slowing it' },
  holyfire: { name: 'Holy Fire', level: 34, rage: 25, aim: 'target', damage: 3, dot: { ticks: 5, every: 1, damage: 0.35 }, cooldown: 8, line: 'Deals heavy Holy damage and burns your target' },
  devouringplague: { name: 'Devouring Plague', level: 8, rage: 15, aim: 'target', dot: { ticks: 4, every: 1, damage: 0.5, leech: 0.4 }, line: 'Damages your target over time and heals you' },
  flashheal: { name: 'Flash Heal', level: 16, rage: 25, aim: 'self', heal: 0.22, cooldown: 8, line: 'Restores health' },
  swdeath: { name: 'Shadow Word: Death', level: 24, rage: 20, aim: 'target', damage: 4, cooldown: 6, charges: 2, line: 'Deals heavy Shadow damage to your target' },
  mindsear: { fall: true, name: 'Mind Sear', level: 22, rage: 25, aim: 'target', cooldown: 7, ground: { ticks: 6, every: 0.45, radius: 5, damage: 0.75 }, line: 'Deals Shadow damage to enemies around your target' },
  penance: { name: 'Penance', level: 36, rage: -GIVES, aim: 'target', damage: 1.6, heal: 0.04, cooldown: 5, charges: 2, line: 'Damages your target and heals you. Generates Mana' },
  powerinfusion: { name: 'Power Infusion', level: 44, rage: 10, aim: 'self', surge: { n: 8, haste: 0.2, cheap: 0.2 }, cooldown: 25, line: 'Increases casting and attack speed, and reduces the Mana cost of your abilities' },
  halo: { name: 'Halo', level: 50, rage: 40, aim: 'self', radius: 8, damage: 3.8, heal: 0.15, cooldown: 15, line: 'Damages all nearby enemies and heals you' },
  // The Warlock's.
  deathcoil: { name: 'Death Coil', level: 1, rage: -GIVES, aim: 'target', damage: 1.1, heal: 0.02, fear: 3, cooldown: 5, line: 'Damages your target, which flees in terror, and heals you. Generates Mana' },
  shadowburn: { name: 'Shadowburn', level: 22, rage: 15, aim: 'target', damage: 2.6, primes: true, cooldown: 6, line: 'Instantly blasts your target for heavy Shadow damage' },
  howl: { name: 'Howl of Terror', level: 34, rage: 15, aim: 'self', radius: 6, fear: 8, cooldown: 15, line: 'Causes all nearby enemies to flee in terror. Damage may interrupt it' },
  immolate: { name: 'Immolate', level: 6, rage: 15, aim: 'target', damage: 0.8, dot: { ticks: 4, every: 1, damage: 0.35 }, line: 'Damages and burns your target. Strengthens Soul Fire' },
  drainlife: { name: 'Drain Life', level: 10, rage: 20, aim: 'target', damage: 1.4, heal: 0.05, cooldown: 4, line: 'Drains health from your target and heals you' },
  curseofagony: { name: 'Curse of Agony', level: 20, rage: 15, aim: 'target', dot: { ticks: 10, every: 1, damage: 0.28, grows: true }, line: 'Damages your target over a long time, growing stronger with every hit' },
  seedofcorruption: { name: 'Seed of Corruption', level: 28, rage: 25, aim: 'target', radius: 4.5, damage: 1.3, dot: { ticks: 4, every: 1, damage: 0.3 }, cooldown: 5, charges: 2, line: 'Damages your target and all enemies near it, dealing further damage over time' },
  chaosbolt: { name: 'Chaos Bolt', level: 36, rage: -GIVES, aim: 'target', damage: 1.4, perDot: 0.4, cooldown: 5, line: 'Damages your target. Deals more for each of your afflictions on it. Generates Mana' },
  soulfire: { name: 'Soul Fire', level: 42, rage: 35, aim: 'target', damage: 6, pair: { on: 'immolate', more: 0.3 }, cooldown: 8, line: 'Deals heavy Fire damage to your target, increased while Immolate burns it' },
  inferno: { fall: true, name: 'Inferno', level: 50, rage: 40, aim: 'target', radius: 5, damage: 3.2, stun: 1.5, cooldown: 18, ground: { ticks: 6, every: 0.6, radius: 5, damage: 0.4 }, line: 'Damages and stuns enemies around your target and burns the ground' },
  // The Shaman's.
  earthshock: { name: 'Earth Shock', level: 12, rage: 15, aim: 'target', damage: 1.7, slow: 8, cooldown: 5, line: 'Deals Nature damage and slows your target\'s attacks' },
  stormstrike: { name: 'Stormstrike', level: 14, rage: 20, aim: 'target', damage: 2, marks: 5, cooldown: 8, line: 'Strikes your target with lightning and increases the damage it takes' },
  earthbind: { name: 'Earthbind Totem', level: 22, rage: 10, aim: 'self', cooldown: 12, ground: { ticks: 10, every: 1, radius: 6, slow: 2 }, line: 'Summons a totem that slows nearby enemies' },
  elemastery: { name: 'Elemental Mastery', level: 34, rage: 0, aim: 'self', ready: { crit: true }, cooldown: 20, line: 'Your next ability costs no Mana and is a critical strike' },
  magmatotem: { name: 'Magma Totem', level: 6, rage: 20, aim: 'self', cooldown: 6, ground: { ticks: 7, every: 0.5, radius: 4.5, damage: 1.2 }, line: 'Summons a totem that burns nearby enemies' },
  healingstream: { name: 'Healing Stream Totem', level: 18, rage: 20, aim: 'self', cooldown: 12, ground: { ticks: 6, every: 1.5, radius: 6, heal: 0.04 }, line: 'Summons a totem that heals you while you are near it' },
  lavaburst: { name: 'Lava Burst', level: 28, rage: 30, aim: 'target', damage: 3, perDot: 1.8, cooldown: 6, charges: 2, line: 'Damages your target. Deals more if it is affected by Flame Shock' },
  windfury: { name: 'Windfury', level: 32, rage: 20, aim: 'self', again: { n: 12, chance: 0.3, more: 2 }, cooldown: 15, line: 'Gives your auto attacks a chance to strike two extra times' },
  thunderstorm: { fall: true, name: 'Thunderstorm', level: 36, rage: -GIVES, aim: 'target', radius: 5.5, damage: 1.4, slow: 4, cooldown: 5, line: 'Damages and slows your target and all enemies near it. Generates Mana' },
  healingwave: { name: 'Healing Wave', level: 42, rage: 30, aim: 'self', heal: 0.4, cooldown: 14, line: 'Restores health' },
  earthquake: { fall: true, name: 'Earthquake', level: 50, rage: 40, aim: 'target', cooldown: 15, ground: { ticks: 8, every: 0.4, radius: 6, damage: 1.9, slow: 2 }, line: 'Damages and slows enemies around your target' },
  // The Paladin's.
  sealcommand: { name: 'Seal of Command', level: 6, rage: 20, aim: 'self', seal: { n: 6, damage: 0.45, more: 2 }, line: 'Your auto attacks deal extra Holy damage to your target and two enemies near it' },
  holywrath: { name: 'Holy Wrath', level: 26, rage: 25, aim: 'self', radius: 5.5, damage: 3.2, stunKind: 3, cooldown: 6, line: 'Deals Holy damage to all nearby enemies, stunning Undead and Demons' },
  flashoflight: { name: 'Flash of Light', level: 10, rage: 25, aim: 'self', heal: 0.2, cooldown: 8, line: 'Restores health' },
  divinestorm: { name: 'Divine Storm', level: 18, rage: 25, aim: 'self', radius: 4, damage: 2.5, heal: 0.08, cooldown: 6, charges: 2, line: 'Damages all nearby enemies and heals you' },
  avengersshield: { name: "Avenger's Shield", level: 28, rage: 25, aim: 'target', range: 12, radius: 6, targets: 4, damage: 2.1, stun: 1.5, guard: 0.15, cooldown: 8, line: 'Damages and stuns up to four enemies and shields you from damage' },
  exorcism: { name: 'Exorcism', level: 32, rage: 20, aim: 'target', range: 12, damage: 3.4, cooldown: 6, charges: 2, line: 'Deals heavy Holy damage from range' },
  crusaderstrike: { name: 'Crusader Strike', level: 36, rage: -GIVES, aim: 'target', damage: 2.6, heal: 0.05, cooldown: 4, line: 'Strikes your target and heals you. Generates Mana' },
  divineshield: { name: 'Divine Shield', level: 42, rage: 30, aim: 'self', immune: 4, cooldown: 25, line: 'Protects you from all damage' },
  avengingwrath: { name: 'Avenging Wrath', level: 50, rage: 20, aim: 'self', surge: { n: 8, more: 0.2 }, cooldown: 25, line: 'Increases all damage and healing you do' },
  // The Druid's.
  roar: { name: 'Demoralizing Roar', level: 12, rage: 10, aim: 'self', radius: 6, weaken: { by: 0.25, time: 12 }, cooldown: 8, line: 'Reduces the damage nearby enemies deal' },
  bite: { name: 'Ferocious Bite', level: 22, rage: 30, aim: 'target', damage: 1.7, perMark: 0.7, cooldown: 5, line: 'Finishing move. Deals more damage for each stack of Faerie Fire on your target' },
  shred: { name: 'Shred', level: 26, rage: 25, aim: 'target', damage: 3.4, line: 'Shreds your target for heavy damage' },
  bash: { name: 'Bash', level: 34, rage: 10, aim: 'target', stun: 4, breaks: true, cooldown: 15, line: 'Stuns your target and interrupts its spell' },
  mangle: { name: 'Mangle', level: 10, rage: 20, aim: 'target', damage: 1.6, perDot: 0.7, cooldown: 3, charges: 2, line: 'Damages your target. Deals more for each of your bleeds on it' },
  rip: { name: 'Rip', level: 16, rage: 20, aim: 'target', dot: { ticks: 10, every: 1, damage: 0.45 }, line: 'Makes your target bleed heavily for a long time' },
  frenziedregeneration: { name: 'Frenzied Regeneration', level: 20, rage: 25, aim: 'self', heal: 0.22, cooldown: 8, line: 'Restores health' },
  thrash: { name: 'Thrash', level: 28, rage: 25, aim: 'self', radius: 4.5, damage: 2, dot: { ticks: 5, every: 1, damage: 0.4 }, cooldown: 6, line: 'Damages all nearby enemies and makes them bleed' },
  wildcharge: { name: 'Wild Charge', level: 36, rage: -GIVES, aim: 'target', range: 12, move: 'leap', damage: 1.3, slow: 5, cooldown: 5, charges: 2, line: 'Leaps to an enemy, damaging and slowing it. Generates Rage or Focus' },
  savageroar: { name: 'Savage Roar', level: 44, rage: 20, aim: 'self', next: { n: 14, bonus: 0.5 }, cooldown: 12, line: 'Increases the damage of your next auto attacks' },
  berserk: { name: 'Berserk', level: 50, rage: 0, aim: 'self', frenzy: { n: 8, targets: 3, skill: 'mangle' }, cooldown: 25, line: 'Mangle hits up to three enemies, has no cooldown and costs half as much' },
  // The Death Knight's.
  gravehunger: { name: 'Death Strike', level: 16, rage: 25, aim: 'target', damage: 1.7, perDot: 0.4, heal: 0.1, cooldown: 5, line: 'Damages your target and heals you. Deals more for each of your diseases on it' },
  defiledground: { name: 'Death and Decay', level: 20, rage: 25, aim: 'target', range: 10, cooldown: 8, ground: { ticks: 7, every: 0.7, radius: 4.5, damage: 0.45, slow: 2 }, line: 'Damages and slows enemies around your target' },
  boneward: { name: 'Bone Shield', level: 24, rage: 20, aim: 'self', bones: { n: 5, cut: 0.4 }, cooldown: 12, line: 'Whirling bones reduce the damage you take. Each blow uses one up' },
  hoarblast: { name: 'Howling Blast', level: 28, rage: 25, aim: 'target', range: 10, radius: 5, damage: 2.1, dot: { ticks: 4, every: 1, damage: 0.35 }, cooldown: 6, charges: 2, line: 'Damages your target and all enemies near it and infects them with a disease' },
  runebreaker: { name: 'Obliterate', level: 36, rage: -GIVES, aim: 'target', damage: 1.4, perDot: 0.4, cooldown: 5, charges: 2, line: 'Damages your target. Deals more for each of your diseases on it. Generates Runic Power' },
  plaguebolt: { name: 'Death Coil', level: 40, rage: 20, aim: 'target', range: 12, flies: true, damage: 2.4, dot: { ticks: 4, every: 1, damage: 0.4 }, cooldown: 6, line: 'Damages your target from range, dealing further damage over time' },
  barrowlegion: { name: 'Army of the Dead', level: 50, rage: 40, aim: 'self', cooldown: 20, ground: { ticks: 8, every: 0.4, radius: 5, damage: 0.95, follow: true }, line: 'Summons the dead to strike nearby enemies as you move' },
});
export type SkillId = keyof typeof SKILLS;
/** Each class's, in the order they're learnt (the fifth or so, giving its resource, is the other big button). */
export const CLASS_SKILLS = {
  knight: ['whirlwind', 'victoryrush', 'mortalstrike', 'heroicleap', 'intimidatingshout', 'concussionblow', 'bladestorm'],
  archer: ['aimedshot', 'explosiveshot', 'killcommand', 'volley', 'disengage', 'bestialwrath', 'chimerashot'],
  mage: ['coneofcold', 'manashield', 'blizzard', 'scorch', 'blink', 'flamestrike', 'presence', 'meteor'],
  rogue: ['sliceanddice', 'ambush', 'instantpoison', 'vanish', 'envenom', 'gouge', 'shadowstep', 'killingspree'],
  priest: ['pwshield', 'devouringplague', 'flashheal', 'mindsear', 'swdeath', 'penance', 'powerinfusion', 'halo'],
  warlock: ['immolate', 'drainlife', 'curseofagony', 'seedofcorruption', 'chaosbolt', 'soulfire', 'inferno'],
  paladin: ['flashoflight', 'divinestorm', 'avengersshield', 'exorcism', 'crusaderstrike', 'divineshield', 'avengingwrath'],
  shaman: ['magmatotem', 'stormstrike', 'healingstream', 'lavaburst', 'windfury', 'thunderstorm', 'healingwave', 'earthquake'],
  druid: ['mangle', 'rip', 'frenziedregeneration', 'thrash', 'wildcharge', 'savageroar', 'berserk'],
  dreadknight: ['gravehunger', 'defiledground', 'boneward', 'hoarblast', 'runebreaker', 'plaguebolt', 'barrowlegion'],
} as const satisfies Record<string, readonly SkillId[]>;
/** A skill's makings, or none for one of the first eight (and the passives). */
export const skillOf = (id: string): Skill | undefined => (SKILLS as Record<string, Skill>)[id];
/** Whether it deals any damage itself (one that doesn't has a single rank: a rank's worth is its damage). */
export const strikes = (k: Skill) => !!(k.damage || k.dot || k.ground?.damage || k.seal);

/** What sets the classes apart in how they fight (Steve 2026-12-23: "make the classes feel different"). */
export const IDENTITY = {
  // (The Warrior: a kill with Execute readies the Primary, sim.ts.)
  chill: 0.1, // the Mage: more chance to crit whatever is slowed
  taste: 0.15, // the Warrior: each tick of his Rend may ready Overpower (WoW's Taste for Blood)
  devotion: 0.05, // the Priest: this share of the damage of her own spells comes back as health
  marked: 0.3, // the Hunter: her pet bites that much harder at what she has marked
  bear: 2, // the Druid as a bear: Swipe takes in this many more
  cat: 0.25, // and as a cat: her bleeds bite that much harder
  /** Up close, from this level: what a melee class has against a boss who can't be stood off from. The Warrior takes a
   *  little less (`grit`), and less the more he's hurt (`hurt` off with no health left), the Paladin takes less throughout and his swings strike
   *  harder, the Death Knight takes less throughout (`pall`), the Rogue dodges more,
   *  each blow dodged giving back this share of the Rogue's health, and what a blow would take past `roll` of it cut to
   *  `past` as much. The Druid has more health as a bear (`hide`), and as a cat crits give back a share of it (`lick`). */
  close: { level: 10, grit: 0.1, hurt: 0.8, faith: 0.38, zeal: 1, evade: 0.27, slip: 0.07, roll: 0.11, past: 0.5, hide: 0.2, lick: 0.035, pall: 0.25 },
  sickly: 0.13, // the Death Knight: his blows land this much harder for each sickness of his on whom they strike
  /** the Paladin's Reckoning: a blow taken may have his next `n` swings strike twice. */
  reckoning: { chance: 0.1, n: 4 },
  /** The Paladin's Consecration: the ground he stands on, burning what's on it and healing him while he's there. */
  ground: { ticks: 4, every: 0.9, radius: 4, damage: 0.35, heal: 0.01 } as GroundDef,
} as const;
/** A class's level 4 bleed or poison, if it isn't Rend's or Serpent Sting's numbers. */
const BLEEDS: Partial<Record<string, { ticks: number; every: number; damage: number; hit?: number }>> = {
  mage: { ticks: 4, every: 1, damage: 0.2, hit: 1 }, // Fireball: a blow, and a burn after it
  rogue: { ticks: 8, every: 1, damage: 0.5 }, // Garrote: her only bleed, long and heavy
  priest: { ticks: 10, every: 1, damage: 0.28 }, // Shadow Word: Pain: long, so Mind Blast keeps its bonus (Devouring Plague is the short one that heals)
  druid: { ticks: 4, every: 1, damage: 0.3, hit: 0.8 }, // Rake: a blow (`hit`) and a short bleed (Rip is the long one)
};
export const ownBleed = (cls: string | undefined) => cls ? BLEEDS[cls] : undefined;
/** A core move that hits this much harder (`more`) on an enemy another of the class's has set up (Steve 2026-12-27: "2 abilities with synergy"):
 *  slowed, stunned, or with the level 4 damage over time on it. (The later skills': Skill.perDot, .fresh; the Warrior's: IDENTITY.taste.) */
export const SYNERGY: Partial<Record<string, { move: AbilityId; on: 'slow' | 'stun' | 'dot'; more: number }>> = {
  // (The Mage's: Ice Lance on whatever's chilled, Skill.pair.)
  priest: { move: 'arcane', on: 'dot', more: 0.4 }, // Mind Blast, over Shadow Word: Pain
  paladin: { move: 'heroic', on: 'stun', more: 0.6 }, // Judgement, on whoever Hammer of Justice holds
};
