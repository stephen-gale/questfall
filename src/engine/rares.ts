import type { EnemyType } from './tuning';
import type { GuardianMove } from './guardians';

/** The rare elites' own forms: a camp's rare (RARE in tuning.ts, `rareFor` in sim.ts) of one of these kinds isn't its kind
 *  drawn bigger but its family's matriarch, elder or giant: a body of its own (scripts/blender/rares.py), a name of its own
 *  and a signature move or two between its blows, as the zones' guardians have. Kinds with no form are drawn as they are. */
export interface RareForm { of: EnemyType[]; names: string[]; moves: GuardianMove[] }

export const RARE_FORMS = {
  // The old giant crocolisk (the Barrens' Deadmire): ivory, the spears of those who tried still in its back.
  rarecrocolisk: { of: ['crocolisk'], names: ['Old Spearback', 'Gravewater', 'Palejaw'], moves: [
    { kind: 'charge', name: 'Lunge', look: 'water', every: 14, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 11, time: 1.4, radius: 4, hit: 1.4 }] },
  // The basilisks' matriarch (Crystal Spine, Rockhide): plum hide under a forest of violet crystal.
  rarebasilisk: { of: ['basilisk'], names: ['Mother Shardspine', 'Gloomgaze', 'Violetta the Unblinking'], moves: [
    { kind: 'nova', name: 'Crystal Burst', look: 'storm', every: 11, time: 1.5, radius: 4.5, hit: 1.4 }] },
  // The king crab (King Crawler, Emperor Crab): bottle green, one huge claw, barnacles and coral.
  rarecrab: { of: ['crab'], names: ['The Reef King', 'Barnaclaw', 'Old Pinch'], moves: [
    { kind: 'nova', name: 'Crushing Claw', look: 'water', every: 11, time: 1.4, radius: 4, hit: 1.5 }] },
  // The ironback (Ironback, Cranky Benj): ash white, slabs of stone towering off its shell.
  rareturtle: { of: ['turtle'], names: ['Slabshell', 'Grandfather Tide', 'Cragback'], moves: [
    { kind: 'heal', name: 'Withdraw', look: 'water', every: 24, time: 3, below: 0.5, share: 0.08 },
    { kind: 'nova', name: 'Shell Slam', look: 'earth', every: 12, time: 1.5, radius: 4, hit: 1.4 }] },
  // The brood mother (Mother Fang, the matriarchs): black and bone, her back hung with eggs, which hatch.
  rarespider: { of: ['spiderlurker'], names: ['Mother Skitter', 'The Egg-Bearer', 'Broodmother Nyx'], moves: [
    { kind: 'call', name: 'Hatch', look: 'venom', at: [0.65, 0.3], type: 'spiderlurker', n: 2 },
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 10, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 }] },
  // The raptors' matriarch (Razormaw, Goreclaw): amber, in a war bonnet of feathers.
  rareraptor: { of: ['raptor', 'velociraptor'], names: ['Mother Plumecrest', 'Redbonnet', 'Quillscream'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Shrill Cry', look: 'blood', below: 0.35, hit: 1.25 }] },
  // The thunderer (Groddoc, King Mukla): fire orange, black-maned, his shackles broken.
  raregorilla: { of: ['gorilla', 'silverback'], names: ['Chainbreaker', 'Old Emberback', 'Thunderfist'], moves: [
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 11, time: 1.4, radius: 4.5, hit: 1.4 },
    { kind: 'enrage', name: 'Chest Pounding', look: 'blood', below: 0.35, hit: 1.25 }] },
  // The yetis' patriarch (Ice Thistle, Mezzir): grey with age, ram's horns, ice down his back.
  rareyeti: { of: ['yeti'], names: ['Grandfather Rime', 'Ramhorn', 'Hoarbeard'], moves: [
    { kind: 'charge', name: 'Horn Rush', look: 'frost', every: 13, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Icefall', look: 'frost', every: 12, time: 1.6, radius: 4.5, hit: 1.4 }] },
  // The dire hyena: wine red, a wall of quills, tusks and gold rings.
  rarehyena: { of: ['hyena'], names: ['Mother Cackle', 'Goldring', 'Quillmane'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Cackling Frenzy', look: 'blood', below: 0.4, hit: 1.3 }] },
  // Blackshell the Impenetrable: obsidian and bone, two tails.
  rarescorpid: { of: ['scorpid'], names: ['Twinsting', 'Obsidian Nettle', 'The Glass Reaver'], moves: [
    { kind: 'bolt', name: 'Burning Venom', look: 'fire', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Twin Sting', look: 'venom', every: 12, time: 1.4, radius: 4, hit: 1.4 }] },
  // The gargantuan ooze: violet, full of the bones and gear of what it has swallowed.
  rareooze: { of: ['ooze', 'tarooze', 'jadeooze'], names: ['The Glutton', 'Swallowall', 'Old Digest'], moves: [
    { kind: 'nova', name: 'Engulf', look: 'venom', every: 11, time: 1.6, radius: 4.5, hit: 1.4 },
    { kind: 'heal', name: 'Digest', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  // The elder thunder lizard (Owatanka, Thunderstomp): storm-black, tall crystals yellow as lightning.
  rarethunderlizard: { of: ['thunderlizard'], names: ['Skysplitter', 'Old Stormcrown', 'Boltspine'], moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 9, time: 1.8, hit: 1.2, shot: 'lightning', speed: 16 },
    { kind: 'nova', name: 'Thunderstomp', look: 'storm', every: 13, time: 1.5, radius: 5, hit: 1.4 }] },
} satisfies Record<string, RareForm>;
export type RareId = keyof typeof RARE_FORMS;
export const RARE_IDS = Object.keys(RARE_FORMS) as RareId[];

const FORM = new Map<EnemyType, RareId>(RARE_IDS.flatMap(id => (RARE_FORMS[id] as RareForm).of.map(t => [t, id] as [EnemyType, RareId])));
/** The form a rare elite of this kind takes, if it has one. */
export const rareForm = (t: EnemyType): RareId | undefined => FORM.get(t);
/** What a rare elite of this kind may be called (`names`: what any other is). */
export const rareNames = (t: EnemyType, names: string[]): string[] => { const f = FORM.get(t); return f ? RARE_FORMS[f].names : names; };
