// What every ability sounds like (Steve 2026-12-24: "ensure everything has coverage"): the cues of the sprite
// (scripts/build-sfx.py) each plays as it's cast, as it lands and at each tick of its ground. A blow's hit and a shot's
// flight have their own sounds already (`hit`, and the missiles in audio.ts), so what's here goes with those.
import type { AbilityId } from '../engine/tuning';
import type { SkillId } from '../engine/skills';
import type { Missile } from './audio';

/** `shot`: what it looses, for its cast and landing. `pet`: his pet's own cry. */
export interface Sound { shot?: Missile; cast?: string; land?: string; tick?: string; pet?: true }

/** The later skills (skills.ts), every one of them. */
export const SKILL_SOUNDS: Record<SkillId, Sound> = {
  // (Those that began as another class's move in new clothes.)
  rapidfire: { cast: 'cast_bow' }, scatter: { shot: 'bow', land: 's_stun' }, icelance: { shot: 'iceLance' }, pyroblast: { shot: 'pyroblast' },
  eviscerate: { land: 'p_crit' }, fanofknives: { cast: 's_fan' },
  smite: { shot: 'holy' }, pwshield: { land: 's_ward' }, holynova: { cast: 'cast_holy', land: 's_light' }, psychicscream: { cast: 's_scream' }, mindflay: { cast: 's_drain' }, holyfire: { shot: 'holy' },
  deathcoil: { shot: 'shadow', land: 's_heal' }, shadowburn: { shot: 'shadow' }, howl: { cast: 's_howl' },
  earthshock: { shot: 'rock' }, stormstrike: { cast: 's_steel', land: 'land_lightning' }, earthbind: { cast: 's_totem', tick: 's_quake' }, elemastery: { cast: 's_charge' },
  sealcommand: { cast: 'cast_holy' }, holywrath: { land: 's_light' },
  roar: { cast: 's_roar' }, bite: { land: 's_bite' }, shred: { land: 's_bleed' }, bash: { land: 's_stun' },
  whirlwind: { cast: 'p_whirlwind' }, victoryrush: { land: 's_heal' }, mortalstrike: { land: 'p_crit' }, heroicleap: { land: 'p_thunderclap' }, intimidatingshout: { cast: 's_shout' },
  concussionblow: { land: 's_stun' }, bladestorm: { cast: 'p_whirlwind', tick: 'p_whirlwind' },
  aimedshot: { shot: 'killShot' }, explosiveshot: { shot: 'explosive' }, killcommand: { pet: true }, volley: { cast: 'cast_bow', tick: 'land_bow' }, disengage: { shot: 'bow', cast: 's_leap' }, bestialwrath: { pet: true, cast: 's_roar' },
  chimerashot: { shot: 'killShot', land: 's_poison' },
  coneofcold: { land: 's_freeze' }, manashield: { land: 's_ward' }, blizzard: { cast: 'cast_frostbolt', tick: 'land_iceLance' }, scorch: { shot: 'fireBlast' }, blink: { cast: 's_blink' }, flamestrike: { cast: 'cast_fireBlast', land: 'land_fireBlast' },
  presence: { cast: 's_blink' }, meteor: { cast: 'cast_pyroblast', land: 's_meteor' },
  vanish: { cast: 's_step' }, instantpoison: { cast: 's_poison' }, ambush: { cast: 's_step', land: 'p_crit' }, envenom: { land: 's_poison' }, gouge: { land: 's_stun' }, shadowstep: { cast: 's_step' }, sliceanddice: { cast: 's_steel' }, killingspree: { cast: 's_step', land: 's_fan' },
  devouringplague: { shot: 'curse' }, flashheal: { land: 's_heal' }, swdeath: { shot: 'curse', land: 'p_crit' }, mindsear: { cast: 's_drain', tick: 'land_shadow' }, penance: { shot: 'holy' }, powerinfusion: { cast: 's_wings' }, halo: { land: 's_light' },
  immolate: { shot: 'ignite' }, drainlife: { cast: 's_drain' }, curseofagony: { shot: 'curse' }, seedofcorruption: { shot: 'shadow' }, chaosbolt: { shot: 'pyroblast' }, soulfire: { shot: 'pyroblast' }, inferno: { cast: 's_curse', land: 's_meteor' },
  magmatotem: { cast: 's_totem', tick: 'land_ignite' }, healingstream: { cast: 's_totem', tick: 's_healWater' }, lavaburst: { shot: 'pyroblast' }, windfury: { cast: 's_charge' }, thunderstorm: { land: 's_storm' }, healingwave: { land: 's_healWater' },
  earthquake: { cast: 's_quake', tick: 's_quake' },
  flashoflight: { land: 's_heal' }, divinestorm: { cast: 'p_whirlwind', land: 's_light' }, avengersshield: { cast: 's_shieldThrow', land: 'p_block' }, exorcism: { cast: 'cast_holy', land: 's_light' }, crusaderstrike: { land: 'land_holy' },
  divineshield: { land: 's_ward' }, avengingwrath: { cast: 's_wings' },
  gravehunger: { land: 's_drain' }, defiledground: { cast: 's_curse', tick: 'land_shadow' }, boneward: { land: 's_ward' }, hoarblast: { cast: 'cast_frostbolt', land: 's_freeze' }, runebreaker: { land: 'p_crit' }, plaguebolt: { shot: 'curse', land: 's_poison' },
  barrowlegion: { cast: 's_howl', tick: 'land_shadow' },
  mangle: { land: 's_bleed' }, rip: { land: 's_bleed' }, frenziedregeneration: { land: 's_regrow' }, thrash: { cast: 'p_whirlwind', land: 's_bleed' }, wildcharge: { land: 's_bleed' }, savageroar: { cast: 's_roar' }, berserk: { cast: 's_roar' },
};

/** The first eight of each class that aren't only a blow or a shot: by its own name for each (`ownMove`). Charge and its
 *  kin, Thunder Clap's and Frost Trap's sound as they go off (view.ts); the rest as they're used. */
export const MOVE_SOUNDS: Partial<Record<AbilityId, string>> = {
  gravegrip: 's_curse', gravechill: 's_freeze', rimestrike: 's_steel', marrowcleave: 's_steel', blightstrike: 's_poison', reap: 'p_crit',
  charge: 'p_charge', cheapshot: 's_step', pounce: 's_leap',
  thunderclap: 'p_thunderclap',
  trap: 's_freeze', nova: 's_freeze',
  heroic: 's_steel', cleave: 's_steel', sinister: 's_steel', bladeflurry: 's_steel', judgement: 'cast_holy', claw: 's_bleed', swipe: 's_bleed',
  rend: 's_bleed', garrote: 's_bleed', rake: 's_bleed', consecration: 's_light',
  drainsoul: 's_drain',
  execute: 'p_crit', hammerwrath: 'p_hammerJustice',
};
