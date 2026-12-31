import type { ModelKey } from './models';
import type { Look } from './groom';

// Which beast a Druid turns into: their people's own, in the coat WoW gives their hair (a Night Elf) or their hide (a Tauren). The numbers are
// WoW's display ids (its player_shapeshift_model), so each can be set beside its picture. Bodies: scripts/blender/druidforms.py.
export type FormKey = 'nebear' | 'tabear' | 'necat' | 'tacat';
/** The coat each body's file has on, and the four it can change into. */
export const FORM_COATS: Record<FormKey, readonly number[]> = { nebear: [29413, 29414, 29415, 29416, 29417], tabear: [29418, 29419, 29420, 29421, 2289], necat: [892, 29405, 29406, 29407, 29408], tacat: [29409, 29410, 29411, 29412, 8571] };
/** By a Night Elf's hair, in the order of HAIR_COLOURS (lookColours.ts). */
const HAIR = { nebear: [29413, 29413, 29413, 29415, 29416, 29415, 29414, 29417], necat: [29407, 29407, 29407, 29406, 29408, 29406, 892, 29405] };
/** By a Tauren's hide, in the order of SKIN_COLOURS: a man's, a woman's. */
const HIDE = {
  tabear: [[29418, 29418, 29418, 29419, 29419, 29419, 2289, 2289, 2289, 29420, 29420, 29420, 29419, 29419, 29419, 29420, 29420, 29420, 29421], [29418, 29418, 29419, 29419, 2289, 2289, 29420, 29420, 29420, 29420, 29421]],
  tacat: [[29412, 29412, 29412, 29412, 29412, 29412, 29411, 29411, 29411, 29410, 29410, 29410, 29409, 29409, 29409, 8571, 8571, 8571, 29409], [29412, 29412, 29412, 29412, 29411, 29411, 29410, 29410, 8571, 8571, 29409]],
};
/** What nobody's chosen a colour for: WoW's plain one. */
const PLAIN: Record<FormKey, number> = { nebear: 29417, tabear: 2289, necat: 892, tacat: 8571 };
export const formModel = (body: FormKey, coat: number): ModelKey => (coat === FORM_COATS[body][0] ? body : `${body}_${coat}`);
/** Whoever's drawn as `figure` (rogue_nightelf_m...), looking as `look`, in Cat Form or Bear. */
export function druidForm(figure: string, look: Look | undefined, cat: boolean): ModelKey {
  if (/tauren/.test(figure)) {
    const body = cat ? 'tacat' : 'tabear', woman = !/_m$/.test(figure); return formModel(body, HIDE[body][woman ? 1 : 0][look?.skin ?? -1] ?? PLAIN[body]);
  }
  const body = cat ? 'necat' : 'nebear'; return formModel(body, HAIR[body][look?.dye ?? -1] ?? PLAIN[body]);
}
/** How tall one stands (m), crest and horns counted: as WoW's, the bear a mountain beside whoever turned into it. */
export const formTall = (k: ModelKey) => (/^(ne|ta)cat/.test(k) ? 1.5 : 1.8);
/** A rival Druid's bear: their people's, in a coat of their own. */
export const rivalForm = (race: string, seed: number): ModelKey => { const body = race === 'tauren' ? 'tabear' : 'nebear'; return formModel(body, FORM_COATS[body][Math.abs(Math.floor(seed)) % 5]); };
