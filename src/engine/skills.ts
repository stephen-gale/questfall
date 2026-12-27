// The skills past each class's first eight (Steve 2026-12-23: "many skills to unlock but the player selects their load
// out", for all nine classes at once). The first eight still run as their Warrior's or Hunter's twins (TWIN in
// tuning.ts); these are made of parts, any mix of them, all worked by `castSkill` and `landSkill` in sim.ts. Damage is in
// units of a normal swing or shot, as every ability's. Nothing here lasts by the clock on you: what readies your next
// blows is counted in blows, and a shield stands till it's broken (docs/design.md: no time pressure).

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
  dot?: { ticks: number; every: number; damage: number; leech?: number }; // on each it hits (leech: the share of each tick that heals you)
  stun?: number; slow?: number; // seconds
  heal?: number; // a share of your most health
  guard?: number; // a shield of this share of your most health, till it's broken
  next?: { n: number; bonus: number }; // your next `n` auto attacks hit this much harder
  perDot?: number; // this much more damage for each bleed, poison or burn of yours on the target (a Garrote's each stack)
  quick?: { time: number; haste: number }; // auto attacks this much faster for `time` s (Steve 2026-12-27: by the clock, as WoW's)
  vanish?: number; // whatever's after you loses you for this long (s), or till you strike
  fresh?: number; // this much more damage on a target still above nine tenths of its health, or struck from Vanish
  renew?: true; // every damage over time of yours on the target starts again
  ground?: GroundDef;
  move?: 'leap' | 'step' | 'back'; // rush in, appear behind the target, or spring away from it
  fall?: true; // it falls out of the sky (SKILL_FALL s), or breaks out of the ground, on the spot the target stood
  pet?: true; // your pet does it (its bite's look, wherever it stands)
  petNext?: { n: number; bonus: number }; // your pet's next `n` bites hit this much harder
}
/** How long what falls from the sky takes to land, s. */
export const SKILL_FALL = 0.4;
const table = <T extends Record<string, Skill>>(t: T) => t;

export const SKILLS = table({
  // The Warrior's.
  whirlwind: { name: 'Whirlwind', level: 16, rage: 25, aim: 'self', cooldown: 8, ground: { ticks: 5, every: 0.4, radius: 4, damage: 0.5, follow: true }, line: 'Spin as you walk, striking everything around you' },
  victoryrush: { name: 'Victory Rush', level: 20, rage: 20, aim: 'target', damage: 1.6, heal: 0.12, cooldown: 6, line: 'A blow that heals you' },
  mortalstrike: { name: 'Mortal Strike', level: 28, rage: 30, aim: 'target', damage: 5, cooldown: 6, line: 'One crushing blow' },
  heroicleap: { name: 'Heroic Leap', level: 36, rage: -15, aim: 'target', range: 12, move: 'leap', radius: 4.5, damage: 1.2, stun: 0.6, cooldown: 5, charges: 2, line: 'Leap in, shaking everything where you land, and gain Rage' },
  intimidatingshout: { name: 'Intimidating Shout', level: 40, rage: 15, aim: 'self', radius: 6, stun: 3, cooldown: 15, line: 'Everything around you cowers' },
  concussionblow: { name: 'Concussion Blow', level: 44, rage: 15, aim: 'target', damage: 3, stun: 4, cooldown: 12, line: 'A blow that leaves your target reeling' },
  bladestorm: { name: 'Bladestorm', level: 50, rage: 40, aim: 'self', cooldown: 20, ground: { ticks: 8, every: 0.4, radius: 5, damage: 1, follow: true }, line: 'A storm of steel goes with you' },
  // The Hunter's.
  aimedshot: { name: 'Aimed Shot', level: 14, rage: 25, aim: 'target', damage: 2.8, cooldown: 6, line: 'One heavy arrow' },
  explosiveshot: { name: 'Explosive Shot', level: 24, rage: 25, aim: 'target', radius: 3.5, damage: 1.3, cooldown: 4, charges: 2, line: 'An arrow that bursts on everything near your target' },
  killcommand: { name: 'Kill Command', level: 28, rage: 20, aim: 'target', damage: 4, pet: true, cooldown: 6, charges: 2, line: 'Your pet savages your target' },
  volley: { fall: true, name: 'Volley', level: 32, rage: 30, aim: 'target', cooldown: 8, ground: { ticks: 6, every: 0.5, radius: 5, damage: 0.6 }, line: 'Arrows rain down round your target' },
  disengage: { name: 'Disengage', level: 36, rage: -15, aim: 'target', move: 'back', radius: 4, damage: 1, slow: 4, cooldown: 5, charges: 2, line: 'Spring back from a shot that slows, and gain Focus' },
  bestialwrath: { name: 'Bestial Wrath', level: 44, rage: 25, aim: 'self', petNext: { n: 10, bonus: 1 }, cooldown: 20, line: 'Your pet goes wild' },
  chimerashot: { name: 'Chimera Shot', level: 50, rage: 35, aim: 'target', damage: 6, renew: true, cooldown: 8, line: 'A great shot that starts your poisons afresh' },
  // The Mage's.
  coneofcold: { name: 'Cone of Cold', level: 14, rage: 20, aim: 'self', radius: 5.5, damage: 1.1, slow: 6, cooldown: 5, line: 'Bitter cold chills everything around you' },
  manashield: { name: 'Mana Shield', level: 20, rage: 20, aim: 'self', guard: 0.2, cooldown: 12, line: 'A shield that stands till it is broken' },
  blizzard: { fall: true, name: 'Blizzard', level: 28, rage: 30, aim: 'target', cooldown: 8, ground: { ticks: 7, every: 0.5, radius: 5, damage: 0.5, slow: 2 }, line: 'Ice falls round your target, chilling all beneath it' },
  blink: { name: 'Blink', level: 36, rage: -15, aim: 'target', move: 'back', damage: 0.8, cooldown: 5, charges: 2, line: 'Strike and vanish to safety, and gain Mana' },
  flamestrike: { fall: true, name: 'Flamestrike', level: 40, rage: 25, aim: 'target', radius: 4, damage: 1.6, dot: { ticks: 3, every: 1, damage: 0.2 }, cooldown: 6, charges: 2, line: 'A pillar of fire that leaves everything near your target burning' },
  presence: { name: 'Presence of Mind', level: 44, rage: 20, aim: 'self', next: { n: 10, bonus: 1 }, cooldown: 15, line: 'Your next bolts hit harder' },
  meteor: { fall: true, name: 'Meteor', level: 50, rage: 40, aim: 'target', radius: 5, damage: 5, stun: 1, cooldown: 15, line: 'A burning rock falls on your target' },
  // The Rogue's.
  sliceanddice: { name: 'Slice and Dice', level: 8, rage: 20, aim: 'self', quick: { time: 15, haste: 0.4 }, line: 'You attack faster for a while' },
  ambush: { name: 'Ambush', level: 18, rage: 25, aim: 'target', damage: 2, fresh: 1.3, cooldown: 4, line: 'Far deadlier on an enemy not yet hurt, or from Vanish' },
  vanish: { name: 'Vanish', level: 22, rage: 0, aim: 'self', vanish: 6, cooldown: 20, line: 'Everything loses sight of you till you strike, and Ambush opens at full strength' },
  envenom: { name: 'Envenom', level: 24, rage: 25, aim: 'target', damage: 1.8, perDot: 0.75, cooldown: 4, line: 'Hits harder the deeper your Garrote' },
  gouge: { name: 'Gouge', level: 30, rage: 10, aim: 'target', damage: 1.5, stun: 4, cooldown: 10, line: 'Leaves your target helpless' },
  shadowstep: { name: 'Shadowstep', level: 36, rage: -15, aim: 'target', range: 12, move: 'step', damage: 1.4, stun: 0.6, cooldown: 5, charges: 2, line: 'Appear behind an enemy and strike, and gain Energy' },
  killingspree: { name: 'Killing Spree', level: 50, rage: 40, aim: 'target', range: 8, radius: 6, targets: 7, damage: 4.5, cooldown: 18, line: 'Cut down everyone near your target in one breath' },
  // The Priest's.
  devouringplague: { name: 'Devouring Plague', level: 8, rage: 15, aim: 'target', dot: { ticks: 4, every: 1, damage: 0.5, leech: 0.4 }, line: 'A plague that feeds you' },
  flashheal: { name: 'Flash Heal', level: 16, rage: 25, aim: 'self', heal: 0.22, cooldown: 8, line: 'Heals you' },
  swdeath: { name: 'Shadow Word: Death', level: 24, rage: 20, aim: 'target', damage: 3.2, cooldown: 6, charges: 2, line: 'One terrible word' },
  mindsear: { fall: true, name: 'Mind Sear', level: 22, rage: 25, aim: 'target', cooldown: 7, ground: { ticks: 6, every: 0.45, radius: 5, damage: 0.6 }, line: 'Shadow lashes everything round your target' },
  penance: { name: 'Penance', level: 36, rage: -15, aim: 'target', damage: 1.2, heal: 0.04, cooldown: 5, charges: 2, line: 'Holy light that heals you and gives Mana' },
  powerinfusion: { name: 'Power Infusion', level: 44, rage: 20, aim: 'self', next: { n: 10, bonus: 1 }, cooldown: 15, line: 'Your next bolts hit harder' },
  halo: { name: 'Halo', level: 50, rage: 40, aim: 'self', radius: 8, damage: 3.8, heal: 0.15, cooldown: 15, line: 'A ring of light that burns them and heals you' },
  // The Warlock's.
  immolate: { name: 'Immolate', level: 6, rage: 15, aim: 'target', damage: 0.4, dot: { ticks: 3, every: 1, damage: 0.45 }, line: 'Sets your target alight, on top of Corruption' },
  drainlife: { name: 'Drain Life', level: 10, rage: 20, aim: 'target', damage: 1.4, heal: 0.05, cooldown: 4, line: 'Hold still and drain their life into yours' },
  curseofagony: { name: 'Curse of Agony', level: 20, rage: 15, aim: 'target', dot: { ticks: 6, every: 1, damage: 0.45 }, line: 'A long, slow curse' },
  seedofcorruption: { name: 'Seed of Corruption', level: 28, rage: 25, aim: 'target', radius: 4.5, damage: 1.1, dot: { ticks: 3, every: 1, damage: 0.2 }, cooldown: 5, charges: 2, line: 'Bursts on everything near your target and festers' },
  chaosbolt: { name: 'Chaos Bolt', level: 36, rage: -15, aim: 'target', damage: 0.9, perDot: 0.4, cooldown: 5, line: 'Hits harder for each curse on your target, and gives Mana' },
  soulfire: { name: 'Soul Fire', level: 42, rage: 35, aim: 'target', damage: 6, cooldown: 8, line: 'A great bolt of fire' },
  inferno: { fall: true, name: 'Inferno', level: 50, rage: 40, aim: 'target', radius: 5, damage: 3.2, stun: 1.5, cooldown: 18, ground: { ticks: 6, every: 0.6, radius: 5, damage: 0.4 }, line: 'A meteor falls from the Nether and the ground burns' },
  // The Shaman's.
  magmatotem: { name: 'Magma Totem', level: 6, rage: 20, aim: 'self', cooldown: 6, ground: { ticks: 7, every: 0.7, radius: 4.5, damage: 0.3 }, line: 'A totem that burns everything around it' },
  healingstream: { name: 'Healing Stream Totem', level: 18, rage: 20, aim: 'self', cooldown: 12, ground: { ticks: 6, every: 1.5, radius: 6, heal: 0.04 }, line: 'A totem that heals you while you stand by it' },
  lavaburst: { name: 'Lava Burst', level: 28, rage: 30, aim: 'target', damage: 2.6, perDot: 1.6, cooldown: 6, charges: 2, line: 'Hits harder on a target that Flame Shock has set alight' },
  windfury: { name: 'Windfury', level: 32, rage: 20, aim: 'self', next: { n: 10, bonus: 1 }, cooldown: 15, line: 'Your next bolts hit harder' },
  thunderstorm: { name: 'Thunderstorm', level: 36, rage: -15, aim: 'self', radius: 5.5, damage: 1, slow: 4, cooldown: 5, line: 'Lightning all round you slows them and gives Mana' },
  healingwave: { name: 'Healing Wave', level: 42, rage: 30, aim: 'self', heal: 0.28, cooldown: 10, line: 'Heals you' },
  earthquake: { fall: true, name: 'Earthquake', level: 50, rage: 40, aim: 'target', cooldown: 15, ground: { ticks: 8, every: 0.5, radius: 6, damage: 0.85, slow: 2 }, line: 'The ground breaks beneath them' },
  // The Paladin's.
  flashoflight: { name: 'Flash of Light', level: 10, rage: 25, aim: 'self', heal: 0.2, cooldown: 8, line: 'Heals you' },
  divinestorm: { name: 'Divine Storm', level: 18, rage: 25, aim: 'self', radius: 4, damage: 1.3, heal: 0.08, cooldown: 6, charges: 2, line: 'Holy steel all round you, healing you a little' },
  avengersshield: { name: "Avenger's Shield", level: 28, rage: 25, aim: 'target', range: 12, radius: 6, targets: 4, damage: 1.8, stun: 1.5, guard: 0.15, cooldown: 8, line: 'A shield thrown from foe to foe, stunning each and shielding you' },
  exorcism: { name: 'Exorcism', level: 32, rage: 20, aim: 'target', range: 12, damage: 3.4, cooldown: 6, charges: 2, line: 'Holy fire at a distance' },
  crusaderstrike: { name: 'Crusader Strike', level: 36, rage: -15, aim: 'target', damage: 1.6, heal: 0.05, cooldown: 4, line: 'A holy blow that heals you a little and gives Mana' },
  divineshield: { name: 'Divine Shield', level: 42, rage: 30, aim: 'self', guard: 0.3, cooldown: 18, line: 'A shield that stands till it is broken' },
  avengingwrath: { name: 'Avenging Wrath', level: 50, rage: 30, aim: 'self', next: { n: 15, bonus: 1 }, heal: 0.3, cooldown: 18, line: 'Your next attacks hit harder' },
  // The Druid's.
  mangle: { name: 'Mangle', level: 10, rage: 20, aim: 'target', damage: 1.6, perDot: 0.7, cooldown: 3, charges: 2, line: 'Hits harder for each bleed on your target' },
  rip: { name: 'Rip', level: 16, rage: 15, aim: 'target', dot: { ticks: 5, every: 1, damage: 0.55 }, line: 'A deep wound, on top of Rake' },
  frenziedregeneration: { name: 'Frenzied Regeneration', level: 20, rage: 25, aim: 'self', heal: 0.22, cooldown: 8, line: 'Heals you' },
  thrash: { name: 'Thrash', level: 28, rage: 25, aim: 'self', radius: 4.5, damage: 1.2, dot: { ticks: 3, every: 1, damage: 0.3 }, cooldown: 6, line: 'Everything around you bleeds' },
  wildcharge: { name: 'Wild Charge', level: 36, rage: -15, aim: 'target', range: 12, move: 'leap', damage: 1.3, slow: 5, cooldown: 5, charges: 2, line: 'Leap on an enemy, slowing it, and build your next move' },
  savageroar: { name: 'Savage Roar', level: 44, rage: 20, aim: 'self', next: { n: 14, bonus: 0.8 }, cooldown: 12, line: 'Your next attacks hit harder' },
  berserk: { name: 'Berserk', level: 50, rage: 40, aim: 'self', cooldown: 20, ground: { ticks: 8, every: 0.4, radius: 5, damage: 1, follow: true }, line: 'Claws in every direction as you go' },
  // The Death Knight's.
  gravehunger: { name: 'Death Strike', level: 16, rage: 25, aim: 'target', damage: 1.7, perDot: 0.4, heal: 0.1, cooldown: 5, line: 'A blow that feeds on your target, healing you' },
  defiledground: { name: 'Death and Decay', level: 20, rage: 25, aim: 'target', range: 10, cooldown: 8, ground: { ticks: 7, every: 0.7, radius: 4.5, damage: 0.45, slow: 2 }, line: 'The ground round your target rots, dragging at their feet' },
  boneward: { name: 'Bone Shield', level: 24, rage: 20, aim: 'self', guard: 0.22, cooldown: 12, line: 'Bones circle you, taking blows till they break' },
  hoarblast: { name: 'Howling Blast', level: 28, rage: 25, aim: 'target', range: 10, radius: 5, damage: 1.5, slow: 5, cooldown: 6, charges: 2, line: 'Frost bursts over everything near your target' },
  runebreaker: { name: 'Obliterate', level: 36, rage: -15, aim: 'target', damage: 1.4, perDot: 0.4, cooldown: 5, charges: 2, line: 'A heavy blow, harder for each sickness on your target, that builds Runic Power' },
  plaguebolt: { name: 'Death Coil', level: 40, rage: 20, aim: 'target', range: 12, damage: 1.8, dot: { ticks: 4, every: 1, damage: 0.35 }, cooldown: 6, line: 'A bolt of sickness at a distance' },
  barrowlegion: { name: 'Army of the Dead', level: 50, rage: 40, aim: 'self', cooldown: 20, ground: { ticks: 8, every: 0.4, radius: 5, damage: 0.95, follow: true }, line: 'The dead claw up all round you as you go' },
});
export type SkillId = keyof typeof SKILLS;
/** Each class's, in the order they're learnt (the fifth or so, giving its resource, is the other big button). */
export const CLASS_SKILLS = {
  knight: ['whirlwind', 'victoryrush', 'mortalstrike', 'heroicleap', 'intimidatingshout', 'concussionblow', 'bladestorm'],
  archer: ['aimedshot', 'explosiveshot', 'killcommand', 'volley', 'disengage', 'bestialwrath', 'chimerashot'],
  mage: ['coneofcold', 'manashield', 'blizzard', 'blink', 'flamestrike', 'presence', 'meteor'],
  rogue: ['sliceanddice', 'ambush', 'vanish', 'envenom', 'gouge', 'shadowstep', 'killingspree'],
  priest: ['devouringplague', 'flashheal', 'mindsear', 'swdeath', 'penance', 'powerinfusion', 'halo'],
  warlock: ['immolate', 'drainlife', 'curseofagony', 'seedofcorruption', 'chaosbolt', 'soulfire', 'inferno'],
  paladin: ['flashoflight', 'divinestorm', 'avengersshield', 'exorcism', 'crusaderstrike', 'divineshield', 'avengingwrath'],
  shaman: ['magmatotem', 'healingstream', 'lavaburst', 'windfury', 'thunderstorm', 'healingwave', 'earthquake'],
  druid: ['mangle', 'rip', 'frenziedregeneration', 'thrash', 'wildcharge', 'savageroar', 'berserk'],
  dreadknight: ['gravehunger', 'defiledground', 'boneward', 'hoarblast', 'runebreaker', 'plaguebolt', 'barrowlegion'],
} as const satisfies Record<string, readonly SkillId[]>;
/** A skill's makings, or none for one of the first eight (and the passives). */
export const skillOf = (id: string): Skill | undefined => (SKILLS as Record<string, Skill>)[id];
/** Whether it deals any damage itself (one that doesn't has a single rank: a rank's worth is its damage). */
export const strikes = (k: Skill) => !!(k.damage || k.dot || k.ground?.damage);

/** What sets the classes apart in how they fight (Steve 2026-12-23: "make the classes feel different"). */
export const IDENTITY = {
  execute: 25, // the Warrior: rage back when Execute kills
  chill: 0.1, // the Mage: more chance to crit whatever is slowed
  stacks: 3, // the Rogue: Garrote deepens on one enemy, up to this many times over, rather than taking in those beside it
  devotion: 0.05, // the Priest: this share of the damage of her own spells comes back as health
  jump: 7, // the Warlock, the Rogue and the Druid as a cat: their curses and bleeds leap from a dying enemy to the nearest within this many metres
  curses: 2, // and the Warlock's to this many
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
  /** The Paladin's Consecration: the ground he stands on, burning what's on it and healing him while he's there. */
  ground: { ticks: 4, every: 1.5, radius: 4, damage: 0.28, heal: 0.01 } as GroundDef,
} as const;
/** Who lives by damage over time: theirs outlives whom it kills (IDENTITY.jump). */
export const leaps = (cls: string | undefined, style: string) => cls === 'warlock' || cls === 'rogue' || (cls === 'druid' && style === 'two');
