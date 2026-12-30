// The Night Elves', the Draenei's and the dwarves' towns, each built whole of its own people's buildings (Steve 2026-12-30: "Any other unique
// models needed? Night elf structures for example?"), in place of the houses every town shared: which buildings WoW has in each, and the pictures:
// docs/alliance-towns.md. The models: scripts/blender/lm_elftowns.py (two coats: violet, and `d` Darkshore's teal), lm_telaar.py and
// lm_dwarftowns.py (`s` under snow, `g` under turf, `w` Shadowmoon's green stone); each town's own great building (settlements.ts, OWN) is its first.
import type { Kit } from './pactTowns';

/** How wide each thing about their yards is solid (m). */
export const ALLIANCE_YARD: Record<string, number> = {
  nepots: 0.7, necrates: 1, nelamp: 0.4, felamp: 0.4, silamp: 0.5, nestonelamp: 0.5, nebench: 1, nefount: 1.1, nerune: 1.1, netotem: 0.6, neroost: 1.2, netarget: 0.9, neruin: 2,
  telcrates: 1, telgems: 0.6, teltable: 1.1, telbrazier: 0.6, tellamp: 0.4,
  dwkegs: 1.1, dwrack: 1.1, dwbarrow: 1.1, dwcannon: 1.4, dwfences: 1.2, dwfenceg: 1.2, dwlamps: 0.4, dwlampg: 0.4, dwlampw: 0.4, dwbannerw: 0.4,
  tilamp: 0.4, tibench: 1.2, tistove: 0.8, tiwood: 1, tibanner: 0.4,
};
const pt = (id: string, r: number): [string, number] => [`lm_pt_${id}`, r];
const ELVEN = { stall: 'nestall', heart: pt('newell', 2.6), flag: 'nelamp', yard: ['nelamp', 'nebench', 'nepots', 'nelamp', 'nerune', 'necrates', 'nestonelamp', 'nebench'] };
/** An elven outpost in the wild: canvas, roosts and old stones. */
const OUTPOST = { ...ELVEN, heart: pt('newellp', 2.5), yard: ['nestonelamp', 'nerune', 'necrates', 'neroost', 'nelamp', 'nepots', 'nestonelamp'] };
const DWARVEN = { stall: 'dwstall' };
const SNOWY = { ...DWARVEN, heart: pt('dwfires', 1.6), flag: 'dwbanners', yard: ['dwlamps', 'dwkegs', 'dwfences', 'dwrack', 'dwlamps', 'dwfences', 'dwbarrow', 'dwkegs'] };
const TURFED = { ...DWARVEN, heart: pt('dwfireg', 1.6), flag: 'dwbannerg', yard: ['dwlampg', 'dwfenceg', 'dwkegs', 'dwfenceg', 'dwlampg', 'dwbarrow', 'dwrack'] };

/** The towns both sides find, or the Horde has another in place of (pactTowns.ts, PACT_KITS). */
export const ALLIANCE_KITS: Record<string, Kit> = {
  teldrassil: { ...ELVEN, halls: ['dolanaar', 'neinn'], homes: ['nehouse', 'nehouse'], about: [pt('nefount', 1.1), pt('necart', 1.8)] },
  darkshore: { ...ELVEN, halls: ['auberdine', 'neinnd'], homes: ['necrossd', 'nehoused'], about: [pt('negaz', 2.4), pt('nerune', 1.1)] },
  moonwood: { ...ELVEN, halls: ['astranaar', 'neinn'], homes: ['necross', 'nehouse', 'nehouse'], about: [pt('nemoongate', 1.8), pt('neruin', 2)] },
  moonglade: { ...ELVEN, halls: ['nighthaven', 'neinnd'], homes: ['necrossd', 'nehoused', 'nehoused', 'necrossd', 'neinnd', 'newell', 'newell'], about: [pt('negaz', 2.4), pt('nemoongate', 1.8)] },
  felwood: { ...ELVEN, heart: pt('newellp', 2.5), flag: 'felamp', halls: ['sanctuary', 'nehoused'], homes: ['netent', 'nehoused', 'netent', 'netent'], yard: ['felamp', 'neroost', 'necrates', 'felamp', 'nepots', 'neroost', 'nerune'] },
  cove: { ...OUTPOST, heart: ['lm_firepit', 0.7], flag: 'nelamp', halls: ['taltent', 'taltent'], homes: ['taltent', 'taltent', 'taltent'], about: [pt('netotem', 0.6), pt('neruin', 2)], yard: ['nelamp', 'neroost', 'nepots', 'netarget', 'nerune', 'necrates', 'neroost', 'nelamp'] },
  desolace: { ...ELVEN, halls: ['nijeltower', 'neinn'], homes: ['neoutpost', 'netent', 'netent', 'neruin', 'neruin', 'neruin', 'neruin', 'neruin', 'neruin', 'neruin', 'neruin', 'neruin'], about: [pt('neruin', 2)], yard: ['nestonelamp', 'nelamp', 'neruin', 'necrates', 'nerune', 'nelamp', 'nepots'] },
  silithus: { ...OUTPOST, flag: 'silamp', wall: 'siwall', gate: 'sigate', halls: ['cenhold', 'necrossd'], homes: ['neoutpost', 'netentw', 'netent', 'netent'], yard: ['silamp', 'necrates', 'neroost', 'silamp', 'nerune', 'nepots', 'silamp'] },
  zangarmarsh: { ...OUTPOST, halls: ['cenrefuge', 'neoutpost'], homes: ['neoutpost', 'netent', 'netent', 'netent'], about: [pt('nemoongate', 1.8), pt('nemoongate', 1.8)], yard: ['nelamp', 'necrates', 'nestonelamp', 'nelamp', 'nepots', 'neroost', 'nelamp'] },
  bladesedge: { ...ELVEN, halls: ['sylvanaar', 'necrossd'], homes: ['auberdine', 'nehoused', 'netentw'], about: [pt('neglaive', 2.3), pt('nemoongate', 1.8), pt('negaz', 2.4)] },
  nagrand: { stall: 'telstall', heart: pt('telfount', 2.2), flag: 'telbanner', halls: ['telaar', 'telsmith'], homes: ['telhut', 'telhutb', 'telhut', 'teltent'], yard: ['tellamp', 'telcrates', 'telgems', 'tellamp', 'teltable', 'telbrazier', 'telcrates', 'telgems'] },
  dunmorogh: { ...SNOWY, halls: ['thunderbrew', 'dwsmiths'], homes: ['dwhovels', 'dwtent', 'dwhovels', 'dwtent'] },
  lochmodan: { ...TURFED, halls: ['stoutlager', 'dwhouseg'], homes: ['dwhouseg', 'dwhovelg', 'dwhovelg', 'dwhovelg', 'dwhovelg'], about: [pt('dwcannon', 1.4)] },
  hinterlands: { ...TURFED, halls: ['dwkeepg', 'dwsmithg'], homes: ['dwtowerg', 'dwtowerg'], about: [pt('dwgyro', 2), pt('dwgyro', 2)] },
  shadowmoon: { ...DWARVEN, heart: pt('dwfirew', 1.6), flag: 'dwbannerw', wall: 'whwall', gate: 'whgate', corner: 'whtower', halls: ['dwkeepw', 'whinn'], homes: ['dwstablew', 'dwtowerw', 'dwhovelw'], about: [pt('dwgyro', 2)], yard: ['dwlampw', 'dwrack', 'dwkegs', 'dwlampw', 'dwcannon', 'dwbannerw', 'dwbarrow', 'dwlampw'] },
  searinggorge: { stall: 'tistall', heart: ['lm_firepit', 0.7], flag: 'tibanner', halls: ['thoriumtower', 'ticrane'], homes: ['titent', 'titent2', 'titent', 'titent2'], yard: ['tilamp', 'tibench', 'tistove', 'tiwood', 'tilamp', 'dwkegs', 'tibench', 'tiwood'] },
};
/** The Alliance's in the Horde's country (settlements.ts, CAMP_SETTLES). */
export const CAMP_KITS: Record<string, Kit> = {
  canyons: { ...ELVEN, halls: ['stonecolonnade', 'neinnd'], homes: ['nehoused', 'netent', 'nehoused', 'netent'], about: [pt('necart', 1.8)] },
  thousandneedles: { ...OUTPOST, halls: ['thalanaar', 'negaz'], homes: ['negaz', 'netent', 'netent'], yard: ['nelamp', 'nerune', 'neroost', 'necrates', 'nestonelamp', 'neroost', 'nepots'] },
  forest: { ...ELVEN, halls: ['feathermoon', 'auberdine'], homes: ['neinnd', 'necrossd'], about: [pt('negaz', 2.4), pt('negaz', 2.4)] },
};
/** Those of theirs over 6 m tall, that would hide what's behind them. */
export const ALLIANCE_TALL = ['neoutpost', 'telsmith', 'whtower'];
