// How a player's own character looks, as chosen when they were made (Steve 2026-12-28: "Get the real customisation options from wow"): skin, hair, its
// colour, what's on the face and horns, each one of WoW's by its own name (docs/customisation.md). What isn't chosen stays as the figure was modelled,
// so a character from before there was a choice looks as it did.
import * as THREE from 'three';
import { complexion } from './faces';
import { wearFacial } from './facial';
import { FACIAL } from './facialStyles';
import { dressHair, dressHorns } from './hairdo';
import { HAIRSTYLES, HORNS } from './hairStyles';
import { HAIR_COLOURS, SKIN_COLOURS } from './lookColours';
import type { Figure } from './models';
import { keepPaint } from './paint';
import { heroOf } from './physique';

/** `skin`, `dye` and `horn`: which of their people's colours; the rest, a style's name. */
export interface Look { skin?: number; hair?: string; dye?: number; face?: string; horns?: string; horn?: number }
/** What each people calls what's on their faces, as WoW does. */
export const FACE_WORD: Record<string, string> = { human_f: 'Piercings', orc_f: 'Piercings', dwarf_f: 'Piercings', gnome_f: 'Piercings', nightelf_f: 'Markings', troll_m: 'Tusks', troll_f: 'Tusks', draenei_m: 'Tendrils', deathless_m: 'Features', deathless_f: 'Features' };

/** Which of a kind there are to choose from. */
export const choicesOf = (who: string) => ({ skins: SKIN_COLOURS[who] ?? [], hairs: Object.keys(HAIRSTYLES[who] ?? {}), dyes: HAIR_COLOURS[who] ?? [], faces: Object.keys(FACIAL[who] ?? {}), horns: Object.keys(HORNS[who] ?? {}), horn: /^tauren/.test(who) ? 3 : 0 });
/** One of each at random (`r`: 0 to 1), as WoW makes a new character. */
export function randomLook(who: string, r: () => number): Look {
  const c = choicesOf(who), n = (of: number) => Math.floor(r() * of), one = (l: readonly string[]) => (l.length ? l[n(l.length)] : undefined);
  return tidy({ skin: c.skins.length ? n(c.skins.length) : undefined, hair: one(c.hairs), dye: c.dyes.length ? n(c.dyes.length) : undefined, face: one(c.faces), horns: one(c.horns), horn: c.horn ? n(c.horn) : undefined });
}
/** Only what's chosen. */
export const tidy = (l: Look): Look => Object.fromEntries(Object.entries(l).filter(([, v]) => v !== undefined)) as Look;
/** Only what this people has (a character whose race or sex was changed keeps the colours' places, not a style they haven't got). */
export function fitting(look: Look | undefined, who: string): Look | undefined {
  if (!look) return undefined;
  const c = choicesOf(who), at = (n: number | undefined, of: number) => (n === undefined || !of ? undefined : Math.min(n, of - 1)), one = (s: string | undefined, l: readonly string[]) => (s !== undefined && l.includes(s) ? s : undefined);
  const l = tidy({ skin: at(look.skin, c.skins.length), hair: one(look.hair, c.hairs), dye: at(look.dye, c.dyes.length), face: one(look.face, c.faces), horns: one(look.horns, c.horns), horn: at(look.horn, c.horn) });
  return Object.keys(l).length ? l : undefined;
}
/** A colour of WoW's as it must be painted to look the same here: our light and paint deepen it (`k`: how much of its strength is kept; `dim`: the Orcs' and Tauren's faces are painted lighter than their skin). */
function asLit(hex: number, k: number, dim = 1): number { const c = [hex >> 16, (hex >> 8) & 255, hex & 255], m = light(c[0], c[1], c[2]); return c.reduce((n, v) => n * 256 + Math.round((m + (v - m) * k) * dim), 0); }
/** Hair's: the fairer it is, the more our light washes it out, so the deeper it's painted. */
const hairLit = (hex: number) => { const pale = Math.min(1, Math.max(0, (light(hex >> 16, (hex >> 8) & 255, hex & 255) - 90) / 90)); return asLit(hex, 0.75 + 0.25 * pale, 1 - 0.24 * pale); };
export const whoOf = (race: string | undefined, woman: boolean) => `${race ?? 'human'}_${woman ? 'f' : 'm'}`;

/** Give a hero just made the look chosen for them. Before they're dressed. */
export function groom(f: Figure, look: Look | undefined): Figure {
  const hero = heroOf(f.key), who = whoOf(hero?.race, !!hero?.woman), l = hero ? fitting(look, who) : undefined; if (!hero || !l) return f;
  const race = hero.race ?? 'human', skin = l.skin === undefined ? undefined : asLit(SKIN_COLOURS[who][l.skin], 0.82, race === 'orc' ? 0.84 : race === 'tauren' ? 0.9 : 1), hair = l.dye === undefined ? undefined : hairLit(HAIR_COLOURS[who][l.dye]);
  if (l.hair !== undefined) dressHair(f, race, hero.woman, HAIRSTYLES[who][l.hair]);
  if (l.face !== undefined) wearFacial(f, race, hero.woman, FACIAL[who][l.face]);
  if (l.horns !== undefined || l.horn !== undefined && race === 'tauren') dressHorns(f, race, hero.woman, HORNS[who][l.horns ?? Object.keys(HORNS[who])[0]], l.horn, skin);
  dyed(f, { race, sex: hero.woman ? 'she' : 'he', hair, skin }, true);
  if (skin !== undefined) f.body.userData.ownSkin = skin;
  if (hair !== undefined) f.body.userData.dyedHair = true;
  return f;
}

/** Whose beard or moustache, and whose brow and jaw, have squares of their own on the atlas's last row. */
const BEARD = new Set(['dwarf', 'gnome']), BROW = new Set(['orc', 'troll']);
const dyes = new Map<string, THREE.Texture>();
/** Their hair (and skin) in colours of their own: the head's squares of the atlas painted over. `exact`: however little it differs from their people's. */
export function dyed(f: Figure, p: { race: string; sex: string; hair?: number; skin?: number; eyes?: number; paint?: number }, exact = false, again = false) {
  if (p.hair === undefined && p.skin === undefined && p.eyes === undefined) return;
  let skin: THREE.Texture | undefined; const faces: THREE.Mesh[] = [];
  f.body.traverse(o => {
    const m = o as THREE.Mesh, mat = m.material as THREE.MeshStandardMaterial;
    if (m.name === 'Face') { faces.push(m); return; }
    if (m.name === 'Hat' || m.name === 'Beard') return;
    if (!m.isMesh || Array.isArray(m.material) || !/_Head|^Race_|^Hairdo|^Facial|^Scalp/.test(m.name + (m.parent?.name ?? '')) || !mat.map || m.userData.dyed && !again) return;
    const src = mat.map, img = src.image as (CanvasImageSource & { width: number; height: number }) | undefined; if (!img?.width) return;
    const fur = /Tail/.test(m.name + (m.parent?.name ?? '')) ? p.skin : p.paint ?? p.skin; // (war paint is on his head alone)
    const key = `${src.uuid} ${p.hair} ${fur}`; let t = dyes.get(key);
    if (!t) {
      const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d')!; g.drawImage(img, 0, 0);
      const w = c.width / 8, h = c.height / 4, css = (n: number) => `#${n.toString(16).padStart(6, '0')}`;
      if (p.hair !== undefined) { g.fillStyle = css(p.hair); g.fillRect(w, 0, w, h); if (BEARD.has(p.race)) g.fillRect(0, h * 3, w * 2, h); }
      if (fur !== undefined && p.race === 'tauren') furred(g, fur, w, h);
      else if (fur !== undefined) { g.fillStyle = css(fur); g.fillRect(0, 0, w, h); if (BROW.has(p.race)) g.fillRect(0, h * 3, w, h); g.globalAlpha = 0.85; g.fillRect(w * 3, h * 3, w, h); g.globalAlpha = 1; }
      t = new THREE.CanvasTexture(c); t.flipY = src.flipY; t.colorSpace = src.colorSpace; t.magFilter = src.magFilter; t.minFilter = src.minFilter; t.wrapS = src.wrapS; t.wrapT = src.wrapT; dyes.set(key, t);
    }
    skin = t;
    const own = mat.clone(); own.map = t; own.userData.hair = mat.userData.hair; keepPaint(own); m.material = own; m.userData.dyed = true; f.materials.push(own);
  });
  if (skin) for (const m of faces) if (!m.userData.dyed || again) { // (his painted face, brought to that skin, and its brows to his hair)
    const own = (m.material as THREE.MeshStandardMaterial).clone(); own.userData.face = { ...own.userData.face }; if (p.skin !== undefined) { if (p.race === 'tauren') { own.userData.face.own = new THREE.Color(p.paint ?? p.skin).toArray().map(k => k / PAINTED); own.userData.face.by = undefined; } else complexion(own, skin, exact); } if (p.hair !== undefined) { const plate = p.race === 'draenei' && p.sex !== 'she'; own.userData.face.brow = (plate ? new THREE.Color(p.skin ?? 0x8c96cc).multiplyScalar(0.6) : new THREE.Color(p.hair)).toArray(); } // (a Draenei man has plates there, no hair)
    if (p.eyes !== undefined) { own.userData.face.shine = true; own.userData.face.eyes = new THREE.Color(p.eyes).toArray(); }
    keepPaint(own); m.material = own; m.userData.dyed = true; f.materials.push(own);
  }
}
/** A Tauren's fur: every shade of it on the head (brow, ears, muzzle) as light or dark beside this as it is beside his coat's main one, so its markings
 *  stay. `COAT`: that one on the atlas; `PAINTED`: how light it is on the face's painting. */
const FUR = [0, 3, 4, 5, 7], light = (r: number, g: number, b: number) => 0.2126 * r + 0.7152 * g + 0.0722 * b, COAT = light(123, 76, 44), PAINTED = light(...(new THREE.Color(0x9b5e37).toArray() as [number, number, number]));
function furred(g: CanvasRenderingContext2D, to: number, w: number, h: number) {
  const as = [to >> 16, (to >> 8) & 255, to & 255];
  for (const x of FUR) { const d = g.getImageData(x * w, h * 3, w, h); for (let i = 0; i < d.data.length; i += 4) { const k = light(d.data[i], d.data[i + 1], d.data[i + 2]) / COAT; for (let j = 0; j < 3; j++) d.data[i + j] = Math.min(255, as[j] * k); } g.putImageData(d, x * w, h * 3); }
}
