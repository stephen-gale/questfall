// What the body does for each skill (the effects are skillFx.ts's): which move, from where to where in it, and when the
// blow lands. The engine says when that is; a skill it gives no time of its own (a bolt loosed as it's pressed, a heal, a
// kick at a caster) is played over `time` seconds, begun close to its blow so it answers the thumb at once.
import type { ClassId } from '../engine/loot';
import type { AbilityId, Clip, Style } from '../engine/tuning';
import { skillOf } from '../engine/skills';
import { BEATS } from './moves';

/** `turns`: how many times it spins round on its heel through it. `lean`: how far it throws its body into it (rad). `slow`: all of it
 *  seen, though its work is done at once (hands raised to a sky that takes its time). */
export interface Act extends Clip { time: number; turns?: number; lean?: number; slow?: true }
const of = (clip: keyof typeof BEATS, time = 0.6, over: Partial<Act> = {}): Act => ({ clip, ...BEATS[clip], time, ...over });

// A caster's: a bolt off the hand, one thrown with the whole arm, hands raised to the sky or in prayer, and a crouch that
// bursts open (a ring of frost, a scream).
const bolt = of('Spellcast_Shoot', 0.55, { from: 0.16, lean: 0.1 }), hurl = of('Throw', 0.6, { from: 0.56 });
/** A spell from the empty hand, held out at its target a moment: what's struck where it stands, not thrown at. */
const palm = of('Cast_Hand', 0.7, { from: 0.16, lean: 0.1 });
const raise = of('Spellcast_Raise', 0.95, { from: 0.2, to: 1.5, slow: true }), burst: Act = { clip: 'Summon', from: 2.6, impact: 3.05, to: 3.7, time: 0.7 };
// The melee classes': their style's blows, and a few of the body's own.
const SLASH: Record<Style, Act> = { shield: of('1H_Melee_Attack_Slice_Horizontal'), two: of('2H_Melee_Attack_Slice'), dual: of('Dualwield_Melee_Attack_Slice') };
const CHOP: Record<Style, Act> = { shield: of('1H_Melee_Attack_Chop'), two: of('2H_Melee_Attack_Chop'), dual: of('Dualwield_Melee_Attack_Chop') };
const STAB: Record<Style, Act> = { shield: of('1H_Melee_Attack_Stab'), two: of('2H_Melee_Attack_Stab'), dual: of('Dualwield_Melee_Attack_Stab') };
const whirl = (s: Style): Act => ({ ...SLASH[s], turns: 1 }), leap = of('1H_Melee_Attack_Jump_Chop'), punch = of('Unarmed_Melee_Attack_Punch_B', 0.5, { from: 0.2 }), kick = of('Unarmed_Melee_Attack_Kick', 0.45, { from: 0.25 }),
  bash = of('Block_Attack', 0.45, { from: 0.3 }), shout: Act = { clip: 'Taunt', from: 0.1, impact: 0.5, to: 1, time: 0.8 }, flourish: Act = { clip: 'Cheer', from: 0.12, impact: 0.4, to: 1.1, time: 0.7 };

type Move = Act | ((s: Style) => Act);
const MOVES: Partial<Record<AbilityId, Move>> = {
  // The Warrior.
  thunderclap: s => (s === 'two' ? CHOP.two : leap), pummel: s => (s === 'shield' ? bash : punch),
  victoryrush: s => SLASH[s], mortalstrike: s => CHOP[s], intimidatingshout: shout, concussionblow: s => (s === 'shield' ? bash : CHOP[s]),
  // The Rogue.
  whirlwind: s => whirl(s), fanofknives: s => whirl(s), kick, vanish: flourish, instantpoison: flourish, ambush: s => STAB[s], envenom: s => CHOP[s], gouge: s => (s === 'dual' ? STAB.shield : STAB[s]),
  shadowstep: s => STAB[s], sliceanddice: flourish, killingspree: s => whirl(s),
  // The Paladin.
  hammerjustice: hurl, consecration: { ...CHOP.shield, time: 0.55, from: 0.4 }, holywrath: burst, rebuke: s => (s === 'shield' ? bash : punch), flashoflight: raise, divinestorm: s => whirl(s),
  avengersshield: hurl, exorcism: hurl, crusaderstrike: s => SLASH[s], divineshield: raise, avengingwrath: burst,
  // The Death Knight.
  gravegrip: hurl, marrowcleave: s => SLASH[s], gravechill: burst, throttle: punch, gravehunger: s => STAB[s], defiledground: burst, boneward: raise, hoarblast: hurl, runebreaker: s => CHOP[s], plaguebolt: hurl, barrowlegion: raise,
  // The Mage.
  frostbolt: hurl, pyroblast: hurl, nova: burst, counterspell: bolt, coneofcold: burst, manashield: raise, blizzard: raise, flamestrike: raise, presence: raise, meteor: raise, blink: bolt,
  // The Priest.
  smite: palm, holyfire: hurl, holynova: raise, psychicscream: burst, flashheal: raise, mindsear: raise, swdeath: hurl, powerinfusion: raise, halo: burst,
  // The Warlock.
  shadowbolt: hurl, rainoffire: raise, howl: burst, drainsoul: raise, seedofcorruption: hurl, chaosbolt: hurl, soulfire: hurl, inferno: raise,
  // The Shaman.
  chainlightning: raise, earthbind: burst, elemastery: hurl, magmatotem: burst, healingstream: raise, lavaburst: hurl, windfury: raise, thunderstorm: burst, healingwave: raise, earthquake: burst,
};
/** What a class's body does for one of its own skills. Null: its style's own swing, or (the Hunter) a shot. */
export function actOf(cls: ClassId, id: AbilityId, style: Style): Act | null {
  const m = MOVES[id];
  if (m) return typeof m === 'function' ? m(style) : m;
  if (cls === 'archer') return HUNTER[id] ?? null;
  if (cls === 'mage' || cls === 'priest' || cls === 'warlock' || cls === 'shaman') return bolt;
  return null;
}
/** The Hunter's: how far she leans back into a heavy shot (rad), and what isn't a shot at all: a trap set at her feet,
 *  her pet sent in or roused. */
export const RECOIL: Partial<Record<AbilityId, number>> = { killshot: 0.16, aimedshot: 0.16, explosiveshot: 0.12, chimerashot: 0.2, volley: 0.32, multishot: 0.08 };
const HUNTER: Partial<Record<AbilityId, Act>> = { trap: { clip: 'Summon', from: 2.35, impact: 2.7, to: 3, time: 0.6 }, killcommand: of('Throw', 0.55, { from: 0.5 }), bestialwrath: flourish };

/** A Druid's beast has one bite of its own: the rest is its whole body. `turns` round, `rears` up (rad), `springs` into the air (m). */
export interface BeastAct { bites?: true; turns?: number; rears?: number; springs?: number; time: number }
const maul: BeastAct = { bites: true, time: 0.45 }, bellow: BeastAct = { rears: 0.8, time: 0.8 };
const BEAST: Partial<Record<AbilityId, BeastAct>> = {
  swipe: { bites: true, turns: 1, time: 0.42 }, thrash: { bites: true, turns: 1, time: 0.7 }, mangle: { bites: true, rears: 0.3, time: 0.42 }, bite: { bites: true, springs: 0.5, time: 0.42 }, shred: { bites: true, rears: 0.2, time: 0.42 },
  roar: bellow, savageroar: bellow, frenziedregeneration: bellow, bash: { bites: true, rears: 0.25, time: 0.42 }, pounce: { springs: 0.9, time: 0.4 }, wildcharge: { springs: 1.4, time: 0.45 },
};
export const beastActOf = (id: AbilityId): BeastAct => BEAST[id] ?? maul;

/** The storms that go with you (Whirlwind, Bladestorm, Berserk): how long you spin, s. */
export const stormOf = (id: AbilityId): number => { const g = skillOf(id)?.ground; return g?.follow ? g.ticks * g.every : 0; };
/** Turns a second in one, and the pose held through it. */
export const STORM = { rate: 2.4, pose: { shield: ['1H_Melee_Attack_Slice_Horizontal', 0.36], two: ['2H_Melee_Attack_Slice', 0.42], dual: ['Dualwield_Melee_Attack_Slice', 0.6] } as Record<Style, [string, number]> };
