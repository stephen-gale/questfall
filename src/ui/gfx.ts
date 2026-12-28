// Cheap graphics: the touches that make the world feel alive for next to nothing on a phone, and the Graphics settings
// that trade looks for speed (Steve, 2026-12-17: "what other low demand techniques and effects can we apply?").
//
// - Wind: trees, bushes, grass and flowers sway in the vertex shader (no extra draws), each tree as one, gusting.
// - Rim light: a soft edge of light round every character and mob (skinned figures), so they stand out from the scenery.
// - Ambient particles: each zone its own (leaves, pollen, fireflies, snow, dust, embers, spores), one draw of a few
//   hundred points that wrap round the camera, moved wholly on the GPU.
// - A colour grade and vignette per zone: the grade folded into every material's last line (no post-processing pass,
//   too slow on phones), the vignette a CSS gradient over the canvas.
// - Settings → Graphics: shadows (off, low, high) and their distance, resolution, a 30/60 fps cap, ground cover density,
//   particles and anti-aliasing. With shadows off, every figure's soft blob under it darkens to stand in for them.
// - Mobs stand out from the landscape (Steve, 2026-12-17: "why are mobs harder to spot against the landscape in our game,
//   easier in WoW?"): as WoW does, figures are lit apart from the world. A brighter, whiter rim, a fill light so their
//   shadowed sides don't sink into the ground, a touch more colour, less of the distance haze, a darker contact shadow,
//   and a thin dark outline round every mob (STANDOUT; the outline can be turned off in Settings → Graphics).
import * as THREE from 'three';
import type { DungeonKind, Scene } from '../engine/world';
import { lookOf } from '../engine/maps';
import { HAZE, HAZE_GLSL, lightUp, setNight } from './light';
import { TREAD_GLSL, treadUniforms } from './tread';

// ---- the settings ----

export type ShadowQ = 'off' | 'low' | 'high';
export type ResQ = 'auto' | 'high' | 'medium' | 'low';
export interface Gfx { shadows: ShadowQ; shadowDist: 'near' | 'normal' | 'far'; res: ResQ; fps: 30 | 60; cover: 'off' | 'low' | 'medium' | 'full'; particles: boolean; outline: boolean; aa: boolean }
const KEY = 'laststand-gfx';
// Shadows are off unless picked (Steve 2026-12-19, after tablet lag). Settings saved before then (no `v`) had High
// stored with the rest, so their shadows setting is dropped once, back to the default. Anti-aliasing likewise off
// (Steve 2026-12-19: no difference he could see, and it costs frame rate): saved before `v` 3, it's dropped once.
// A tablet (a touch screen whose short side is 600 CSS px or more: Steve's Galaxy Tab A8, a much weaker chip than his
// phone's) grows less ground cover by default (Steve 2026-12-20, "really laggy compared to my phone"): saved before `v` 4
// on one, it's dropped once to that.
export const TABLET = typeof screen !== 'undefined' && Math.min(screen.width, screen.height) >= 600 && matchMedia('(pointer: coarse)').matches;
export const GFX_DEFAULT: Gfx = { shadows: 'off', shadowDist: 'normal', res: 'auto', fps: 60, cover: TABLET ? 'medium' : 'full', particles: true, outline: false, aa: false };
export const GFX: Gfx = (() => {
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) ?? '{}') as Partial<Gfx> & { v?: number };
    if (!saved.v) delete saved.shadows;
    if ((saved.v ?? 0) < 3) delete saved.aa;
    if ((saved.v ?? 0) < 4 && TABLET) delete saved.cover;
    delete saved.v;
    return { ...GFX_DEFAULT, ...saved };
  } catch { return { ...GFX_DEFAULT }; }
})();
export const saveGfx = () => { try { localStorage.setItem(KEY, JSON.stringify({ ...GFX, v: 4 })); } catch { /* (private mode) */ } };
/** What each setting's choices are called and are, in the order a tap goes round them. */
export const GFX_CHOICES = {
  shadows: [['off', 'Off'], ['low', 'Low'], ['high', 'High']],
  shadowDist: [['near', 'Near'], ['normal', 'Normal'], ['far', 'Far']],
  res: [['auto', 'Auto'], ['high', 'High'], ['medium', 'Medium'], ['low', 'Low']],
  fps: [[30, '30 fps'], [60, '60 fps']],
  cover: [['off', 'Off'], ['low', 'Low'], ['medium', 'Medium'], ['full', 'Full']],
  particles: [[false, 'Off'], [true, 'On']],
  outline: [[false, 'Off'], [true, 'On']],
  aa: [[false, 'Off'], [true, 'On']],
} as const satisfies { [K in keyof Gfx]: readonly (readonly [Gfx[K], string])[] };
/** How much of the ground cover is drawn. */
export const COVER_DENSITY: Record<Gfx['cover'], number> = { off: 0, low: 0.35, medium: 0.65, full: 1 };
/** The shadow map's size and how far round you it reaches (× the normal box). */
export const SHADOW_MAP: Record<Exclude<ShadowQ, 'off'>, number> = { low: 512, high: 1024 };
export const SHADOW_REACH: Record<Gfx['shadowDist'], number> = { near: 0.65, normal: 1, far: 1.5 };
/** Fixed resolutions (pixel ratio, at most the screen's own); Auto follows the frame rate (view.ts adapt). */
export const RES_RATIO: Record<Exclude<ResQ, 'auto'>, number> = { high: 1.75, medium: 1.25, low: 1 };

/** The soft shadow under every figure: how dark with the sun's shadows on (a contact shadow) and off (standing in). */
export const BLOB = { on: 0.5, off: 0.85 }; // (Last Stand: darker, for the high camera; was 0.46, 0.66)
export const BLOB_MAT = (() => {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d')!, r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, '#fff'); r.addColorStop(0.55, '#d8d8d8'); r.addColorStop(1, '#000'); // (an alpha map: its grey is the opacity)
  g.fillStyle = '#000'; g.fillRect(0, 0, 64, 64); g.fillStyle = r; g.fillRect(0, 0, 64, 64);
  return new THREE.MeshBasicMaterial({ color: 0x000000, alphaMap: new THREE.CanvasTexture(c), transparent: true, opacity: BLOB.on, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }); // (pulled forward: from the high camera, 1.5 cm over the ground was lost in it)
})();
/** A flat disc of radius `r` (or a slice of one, `from` round by `arc`; or a rim, its middle cut out to `inner`), lying down and cut about a metre fine, so the
 *  hills bend it to the ground: in one fan from its middle, a big one is sliced through by the slope it lies on (2026-12-26). */
export function flatDisc(r: number, from = 0, arc = Math.PI * 2, inner = 0) {
  const g = new THREE.RingGeometry(inner, r, Math.max(16, Math.ceil(r * arc / 0.7)), Math.max(1, Math.ceil((r - inner) / 0.8)), from, arc).rotateX(-Math.PI / 2);
  g.computeBoundingSphere(); g.boundingSphere!.radius += 10; return g; // (the hills lift it in the shader)
}
/** How warnings and the like lie on the ground: clear of the paving, and pulled forward of the ground's own coarser squares. */
export const ON_GROUND = { y: 0.09, mat: { transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 } } as const;
/** The blobs' shapes, one a size, shared (one each used to stay on the graphics chip after its mob had gone). */
const blobs = new Map<number, THREE.CircleGeometry>();
const blobGeo = (r: number) => { let g = blobs.get(r); if (!g) blobs.set(r, g = new THREE.CircleGeometry(r * 2, 24)); return g; };
/** A blob shadow of radius about `r` (m), lying flat; place it at the figure's feet. */
export function blobMesh(r: number) {
  const m = new THREE.Mesh(blobGeo(r), BLOB_MAT);
  m.rotation.x = -Math.PI / 2; m.position.y = 0.015; m.renderOrder = 2; // (after the paving and dirt sheets, renderOrder -0.5, or they hide it)
  m.geometry.computeBoundingSphere(); m.geometry.boundingSphere!.radius += 10; // (the hills lift it in the shader: it blinked out near the screen's edge)
  return m;
}

// ---- how each zone looks ----

/** A zone's look: its grade (saturation, contrast, a tint multiplied in and a lift added to the shadows), its vignette
 *  (how dark, in what colour, from how far out) and rim light, its particles, how much night there is (0, broad day,
 *  unless it says: the pool of light round you is smaller and the lamps brighter: light.ts) and how `bright` it's lit. */
interface Look {
  sat: number; contrast: number; gain: [number, number, number]; lift: [number, number, number];
  vig: [colour: string, alpha: number, from: number]; rim: [number, number, number];
  motes: Motes; night: number; bright: number;
}
/** Ambient particles: how many, their colour and size (m), how they move (fall m/s, side drift m/s, how much they
 *  wander), whether they glow (added light, twinkling), their shape, and the height band (m over the ground) they fill. */
interface Motes { n: number; colour: number; colour2: number; size: number; fall: number; drift: [number, number]; wander: number; glow: boolean; shape: 'dot' | 'leaf' | 'flake'; band: [number, number]; alpha: number }
const motes = (m: Partial<Motes>): Motes => ({ n: 160, colour: 0xffffff, colour2: 0xffffff, size: 0.12, fall: 0, drift: [0, 0], wander: 0.4, glow: false, shape: 'dot', band: [0.2, 6], alpha: 0.8, ...m });
const look = (l: Partial<Omit<Look, 'motes'>> & { motes: Motes }): Look => ({ sat: 1, contrast: 1, gain: [1, 1, 1], lift: [0, 0, 0], vig: ['#000', 0.38, 55], rim: [0.3, 0.28, 0.24], night: 0, bright: 1, ...l });
const pollen = motes({ n: 110, colour: 0xfff4c0, colour2: 0xe8ffb0, size: 0.11, fall: -0.04, drift: [0.25, 0.1], wander: 0.6, band: [0.3, 5], alpha: 0.75 });
export const LOOKS: Record<DungeonKind, Look> = {
  // Feralas (and the city): golden afternoon, leaves drifting down.
  forest: look({ bright: 1.2, sat: 1.06, contrast: 1.0, gain: [1.03, 1.0, 0.94], vig: ['#1a1408', 0.38, 55], rim: [0.36, 0.3, 0.2], motes: motes({ n: 90, colour: 0x9ab040, colour2: 0xd0a040, size: 0.3, fall: 0.45, drift: [0.35, 0.15], wander: 1.1, shape: 'leaf', band: [0.1, 9], alpha: 0.95 }) }),
  cave: look({ night: 1, gain: [1.04, 1.0, 0.92], vig: ['#000', 0.55, 45], rim: [0.3, 0.24, 0.16], motes: motes({ n: 140, colour: 0xd8c0a0, size: 0.08, fall: 0.03, wander: 0.3, alpha: 0.5 }) }),
  crypt: look({ night: 1, sat: 0.9, gain: [0.94, 1.0, 1.06], vig: ['#000', 0.55, 45], rim: [0.2, 0.3, 0.34], motes: motes({ n: 140, colour: 0xc0d8e0, size: 0.08, fall: 0.02, wander: 0.3, alpha: 0.45 }) }),
  swamp: look({ night: 0.3, bright: 1.35, sat: 0.92, contrast: 1.04, gain: [0.97, 1.02, 0.9], vig: ['#0a1408', 0.5, 50], rim: [0.24, 0.3, 0.2], motes: motes({ n: 70, colour: 0xd8ff60, colour2: 0xa0ff80, size: 0.19, fall: 0, wander: 0.8, glow: true, band: [0.3, 3.5] }) }),
  desert: look({ sat: 1.04, contrast: 1.05, gain: [1.06, 1.0, 0.88], vig: ['#2a1404', 0.32, 58], rim: [0.4, 0.3, 0.18], motes: motes({ n: 170, colour: 0xe8c890, size: 0.09, fall: 0.05, drift: [1.6, 0.4], wander: 0.4, band: [0.1, 4], alpha: 0.55 }) }),
  snow: look({ sat: 0.9, gain: [0.95, 1.0, 1.06], lift: [0.0, 0.01, 0.025], vig: ['#0a1428', 0.32, 58], rim: [0.3, 0.34, 0.4], motes: motes({ n: 260, colour: 0xffffff, size: 0.09, fall: 0.9, drift: [0.3, 0.1], wander: 0.5, shape: 'flake', band: [0, 12], alpha: 0.9 }) }),
  peaks: look({ night: 0.45, bright: 1.1, contrast: 1.06, gain: [1.08, 0.96, 0.88], vig: ['#200400', 0.48, 50], rim: [0.45, 0.22, 0.1], motes: motes({ n: 110, colour: 0xffa030, colour2: 0xff5010, size: 0.14, fall: -0.7, drift: [0.2, 0.1], wander: 0.6, glow: true, band: [0, 10] }) }),
  haunted: look({ night: 1, sat: 0.8, contrast: 1.05, gain: [0.95, 0.92, 1.08], lift: [0.01, 0.0, 0.025], vig: ['#0c0618', 0.55, 48], rim: [0.26, 0.24, 0.4], motes: motes({ n: 80, colour: 0xb8a8ff, colour2: 0x90ffd0, size: 0.17, fall: -0.08, wander: 0.7, glow: true, band: [0.3, 4], alpha: 0.7 }) }),
  plains: look({ sat: 1.08, contrast: 1.03, gain: [1.03, 1.01, 0.95], vig: ['#100c04', 0.3, 60], rim: [0.36, 0.32, 0.24], motes: pollen }),
  jungle: look({ night: 0.3, sat: 1.12, contrast: 1.04, gain: [0.98, 1.03, 0.94], vig: ['#041004', 0.45, 52], rim: [0.28, 0.34, 0.2], motes: motes({ n: 90, colour: 0xe0ff90, colour2: 0xfff0a0, size: 0.12, fall: 0.02, wander: 0.7, glow: true, band: [0.3, 5], alpha: 0.7 }) }),
  cove: look({ sat: 1.1, contrast: 1.03, gain: [0.98, 1.0, 1.04], vig: ['#041420', 0.28, 60], rim: [0.36, 0.36, 0.32], motes: motes({ n: 90, colour: 0xf0fcff, size: 0.09, fall: -0.03, drift: [0.6, -0.3], wander: 0.5, band: [0.2, 4], alpha: 0.55 }) }),
  canyons: look({ contrast: 1.05, gain: [1.06, 0.98, 0.9], vig: ['#200a04', 0.36, 56], rim: [0.42, 0.28, 0.18], motes: motes({ n: 150, colour: 0xd89870, size: 0.09, fall: 0.04, drift: [1.4, 0.5], wander: 0.4, band: [0.1, 4], alpha: 0.5 }) }),
  moonwood: look({ night: 0.9, sat: 0.95, contrast: 1.04, gain: [0.93, 0.94, 1.08], lift: [0.01, 0.0, 0.03], vig: ['#080420', 0.5, 50], rim: [0.26, 0.28, 0.46], motes: motes({ n: 110, colour: 0xc8b0ff, colour2: 0x90e8ff, size: 0.17, fall: 0, wander: 0.8, glow: true, band: [0.3, 5] }) }),
  crater: look({ sat: 1.08, gain: [1.02, 1.02, 0.92], vig: ['#101004', 0.36, 56], rim: [0.36, 0.34, 0.2], motes: motes({ n: 90, colour: 0xf0ffc0, colour2: 0xfff0a0, size: 0.11, fall: -0.05, drift: [0.2, 0.2], wander: 0.6, band: [0.3, 5], alpha: 0.65 }) }),
  plague: look({ night: 0.3, sat: 0.85, contrast: 1.04, gain: [1.02, 1.02, 0.86], vig: ['#141004', 0.48, 50], rim: [0.3, 0.3, 0.18], motes: motes({ n: 130, colour: 0xd8e070, colour2: 0xa8c050, size: 0.11, fall: -0.05, drift: [0.3, 0.1], wander: 0.6, band: [0.2, 5], alpha: 0.6 }) }),
  hinterlands: look({ sat: 1.06, contrast: 1.03, gain: [1.0, 1.01, 0.98], vig: ['#081010', 0.3, 60], rim: [0.32, 0.34, 0.3], motes: pollen }),
  barrens: look({ sat: 1.02, contrast: 1.04, gain: [1.05, 1.0, 0.9], vig: ['#1a1004', 0.32, 58], rim: [0.4, 0.32, 0.2], motes: motes({ n: 120, colour: 0xe8d8a0, size: 0.09, fall: 0.03, drift: [1.1, 0.3], wander: 0.4, band: [0.1, 4], alpha: 0.5 }) }),
  felwood: look({ night: 0.4, bright: 1.45, sat: 0.9, contrast: 1.05, gain: [0.95, 1.05, 0.88], vig: ['#041004', 0.52, 48], rim: [0.2, 0.36, 0.14], motes: motes({ n: 100, colour: 0x80ff40, colour2: 0xc0ff60, size: 0.15, fall: -0.1, wander: 0.7, glow: true, band: [0.2, 5] }) }),
};

/** What sets a zone apart from the others with its look (Steve, 2026-12-23: "Even zones that are similar should be split
 *  out"), after the zone it stands for in WoW: Westfall Elwynn's fields gone gold, Desolace the canyons gone grey. `ground`
 *  multiplies the ground's colour, `gain` and `sat` the look's own grade over everything; `night` and `bright` stand in for the look's, `dim` is the cast of what no light reaches (light.ts). */
interface Tone { rim?: number; ground?: [number, number, number]; gain?: [number, number, number]; sat?: number; night?: number; bright?: number; dim?: [number, number, number] }
export const TONES: Partial<Record<Scene, Tone>> = {
  // The capitals (their grounds and light: farLooks.ts): Ironforge lit by its forge, Darnassus' violet night, the Exodar's pink crystal light, the Undercity's green gloom, Silvermoon's gold afternoon, Shattrath under a teal haze, Dalaran's clear cold day.
  kingsreach: { bright: 1.02, gain: [1.02, 1.0, 0.98], sat: 1.04 },
  ironforge: { night: 0.6, bright: 1.0, gain: [1.0, 0.97, 0.95], dim: [1.2, 1.0, 0.86] }, darnassus: { night: 0.55, bright: 1.05, gain: [0.98, 0.96, 1.08], sat: 1.08 }, exodar: { night: 0.6, bright: 0.95, gain: [1.0, 0.95, 1.08], sat: 1.05, dim: [1.1, 0.92, 1.2] },
  thunderbluff: { gain: [1.03, 1.0, 0.95] }, undercity: { night: 0.7, bright: 1.05, gain: [1.0, 1.0, 1.0], sat: 0.98, dim: [0.88, 0.94, 1.14] }, silvermoon: { bright: 0.98, gain: [1.0, 1.0, 1.0], sat: 0.92 }, shattrath: { night: 0.15, bright: 1.1, gain: [1.0, 1.01, 0.97] }, dalaran: { gain: [1.03, 0.98, 1.03], sat: 1.02 },
  westfall: { gain: [1.04, 1, 0.9] },
  redridge: { gain: [1.03, 0.98, 0.94] },
  arathi: { gain: [1.02, 1, 0.94] },
  silverpine: { night: 0.7, gain: [0.94, 1.06, 0.92] },
  tirisfal: { night: 0.55, gain: [1.02, 1.06, 0.84] },
  haunted: { gain: [0.94, 1.12, 0.94] },
  deadwind: { night: 0.8, gain: [0.96, 1.08, 0.96], sat: 0.6 },
  plague: { gain: [1.04, 0.95, 1.0] },
  epl: { gain: [1.08, 0.94, 0.9] },
  blastedlands: { gain: [1.08, 0.92, 0.88] },
  durotar: { gain: [1.03, 0.98, 0.92] },
  thousandneedles: { gain: [1.04, 1.04, 1.0], sat: 0.85 },
  felwood: { gain: [1.12, 0.94, 0.98] },
  desolace: { ground: [0.92, 0.95, 0.98], gain: [0.96, 0.98, 1.02], sat: 0.5 },
  searinggorge: { night: 0.4, gain: [0.98, 0.95, 0.95], sat: 0.8 },
  wetlands: { bright: 1.1, gain: [1.02, 1.08, 0.95], sat: 1.12 },
  dustwallow: { bright: 1.12, night: 0.35, gain: [1.02, 1.0, 0.95], sat: 0.85 },
  teldrassil: { night: 0.75, gain: [0.98, 0.96, 1.06], sat: 1.1 },
  darkshore: { night: 0.42, gain: [0.94, 1, 1.03], sat: 0.7 },
  moonglade: { night: 0.65, gain: [0.95, 1.06, 0.98], sat: 1.05 },
  silithus: { gain: [0.98, 0.98, 0.86], sat: 0.9 },
  snow: { ground: [0.95, 0.96, 1.08], gain: [0.97, 0.95, 1.07] },
  // Northrend's (their grounds and light: farLooks.ts).
  borean: { gain: [0.99, 0.99, 1.03], sat: 0.88 },
  howlingfjord: { gain: [0.97, 1.0, 1.03], sat: 0.98 },
  dragonblight: { gain: [0.96, 1.0, 1.03], sat: 0.9 },
  grizzly: { gain: [1.05, 0.99, 0.9] },
  zuldrak: { night: 0.25, gain: [0.97, 0.99, 1.03], sat: 0.9 },
  sholazar: { night: 0.1, bright: 1, gain: [0.99, 1.0, 0.97], sat: 0.95 },
  stormpeaks: { night: 0.15, gain: [0.95, 0.97, 1.08] },
  icecrown: { night: 0.45, bright: 1.2, gain: [0.9, 0.99, 1.08], sat: 0.85 },
  crystalsong: { night: 0.25, bright: 1.2, gain: [1.04, 0.98, 1.03], sat: 0.88 },
  wintergrasp: { gain: [1.02, 0.98, 1.0], sat: 0.92 },
  // Round Silvermoon, and the draenei's isles (farLooks.ts).
  eversong: { bright: 1.02, gain: [1.02, 1.0, 0.98], sat: 1.04 },
  enclave: { bright: 1.05, gain: [1.03, 1, 0.94], sat: 0.9 },
  ghostlands: { night: 0.6, bright: 1.18, gain: [0.93, 1.02, 1.05], sat: 0.92 },
  azuremyst: { night: 0.2, bright: 1.12, gain: [0.99, 1.0, 1.02], sat: 0.98 },
  bloodmyst: { night: 0.18, bright: 1.12, gain: [1.06, 0.97, 0.94], sat: 1.02 },
  // Outland's (their grounds and light: farLooks.ts): Hellfire red under a black sky, the marsh in blue dusk, Terokkar's teal gloom, Nagrand's gold-green afternoon, orange-brown Blade's Edge, violet Netherstorm, black Shadowmoon under a green sky.
  hellfire: { gain: [1.0, 0.98, 0.98], night: 0.2, bright: 1.1, sat: 0.88 },
  zangarmarsh: { night: 0.35, bright: 1.35, gain: [0.96, 1.0, 1.08], sat: 1.05 },
  terokkar: { night: 0.25, bright: 1.1, gain: [0.92, 1.0, 1.02], sat: 0.95 },
  nagrand: { ground: [1.18, 1.05, 0.62], gain: [1.05, 1.02, 0.9], sat: 1.1 },
  bladesedge: { ground: [0.98, 0.86, 0.72], gain: [1.05, 0.98, 0.88], sat: 0.9 },
  netherstorm: { night: 0.35, bright: 1.2, gain: [0.95, 0.96, 1.12], sat: 0.95 },
  shadowmoon: { night: 0.45, bright: 1.3, gain: [0.98, 1.03, 0.97], sat: 0.85 },
  // Outland's dungeons: Hellfire Citadel (open ramparts under a violet dusk, the furnace's green, the halls' red), Coilfang (violet-blue, warm murk, teal steam), Auchindoun (teal, violet-blue, violet, green), old Hillsbrad's autumn day, the Morass, Tempest Keep's violet, the Terrace's gold.
  ramparts: { night: 0.6, bright: 1.15, gain: [1.03, 0.97, 0.98], sat: 0.9, dim: [1.2, 0.92, 0.98] }, bloodfurnace: { night: 0.8, bright: 1.15, gain: [0.97, 1.03, 0.99], sat: 0.95, dim: [0.86, 1.14, 0.95] }, shatteredhalls: { ground: [0.78, 0.96, 1.0], night: 0.75, bright: 1.1, gain: [1.05, 0.97, 0.92], sat: 0.56, dim: [1.32, 0.94, 0.8] },
  slavepens: { night: 0.6, bright: 1.25, gain: [1.0, 1.0, 1.02], sat: 0.95, dim: [1.05, 1.02, 1.08] }, underbog: { night: 0.65, bright: 1.2, gain: [1.05, 0.98, 0.95], sat: 0.95, dim: [1.18, 0.94, 0.94] }, steamvault: { night: 0.65, bright: 1.1, gain: [0.97, 1.02, 1.01], sat: 0.78, dim: [0.8, 1.12, 1.02] },
  manatombs: { night: 0.75, bright: 1.15, gain: [0.95, 1.02, 1.03], sat: 0.82, dim: [0.72, 1.12, 1.04] }, auchenai: { night: 0.7, bright: 1.15, gain: [0.98, 1.01, 1.01], sat: 0.9, dim: [0.95, 1.04, 1.02] }, sethekk: { night: 0.75, bright: 1.2, gain: [0.98, 1.0, 1.04], sat: 0.85, dim: [0.9, 1.04, 1.08] }, shadowlab: { night: 0.75, bright: 1.15, gain: [0.93, 1.06, 0.97], sat: 0.78, dim: [0.6, 1.3, 0.9] },
  oldhillsbrad: { ground: [1.04, 1.0, 0.78], gain: [1.03, 1.0, 0.94], sat: 0.95 }, blackmorass: { night: 0.55, bright: 1.15, ground: [1.02, 0.92, 0.8], gain: [1.03, 1.0, 0.92], sat: 0.9, dim: [1.1, 1.0, 0.75] },
  mechanar: { ground: [0.9, 1.0, 0.76], night: 0.55, bright: 1.15, gain: [0.99, 0.97, 1.06], sat: 0.52, dim: [1.02, 0.94, 1.14] }, botanica: { ground: [0.9, 1.0, 0.78], night: 0.5, bright: 1.15, gain: [1.0, 0.98, 1.04], sat: 0.6, dim: [1.03, 0.95, 1.12] }, arcatraz: { ground: [0.88, 1.0, 0.76], night: 0.65, bright: 1.15, gain: [1.02, 0.96, 1.05], sat: 0.5, dim: [1.05, 0.93, 1.14] },
  magisters: { night: 0.3, bright: 0.88, gain: [1.05, 1.0, 0.93], sat: 0.82, dim: [1.3, 1.02, 0.72] },
  // The old world's raids: the Molten Core by its own lava, Blackwing Lair's red lamps in the dark, Onyxia's charred cave.
  moltencore: { night: 0.7, bright: 1.2, gain: [1.02, 0.98, 0.9], sat: 0.95, dim: [1.42, 0.92, 0.62] }, blackwinglair: { night: 0.6, bright: 1.15, gain: [1.05, 0.98, 0.92], sat: 0.95, dim: [1.45, 0.95, 0.68] }, onyxiaslair: { night: 0.6, bright: 1.15, gain: [1.05, 0.98, 0.91], sat: 0.95, dim: [1.5, 0.95, 0.62] },
  zulgurub: { gain: [0.99, 1.03, 0.94], sat: 0.98 }, ahnruins: { night: 0.15, bright: 1.0, gain: [1.05, 0.97, 0.98], sat: 0.98, dim: [1.25, 0.95, 1.05] }, ahntemple: { night: 0.55, bright: 1.15, gain: [1.03, 0.97, 1.0], sat: 0.98, dim: [1.25, 0.85, 1.15] },
  icecrowncitadel: { rim: 0.45, night: 0.45, bright: 1.15, gain: [0.95, 1.02, 1.04], sat: 0.95, dim: [0.78, 1.06, 1.08] },
  trialcrusader: { rim: 0.4, night: 0.35, bright: 1.05, gain: [1.03, 1.0, 0.96], sat: 0.95, dim: [1.12, 1.02, 0.9] },
  ulduar: { rim: 0.4, night: 0.35, bright: 1.1, gain: [1.0, 1.0, 1.0], sat: 1.0, dim: [1.0, 1.0, 1.06] },
  obsidiansanctum: { night: 0.45, bright: 1.1, gain: [1.02, 0.98, 0.97], sat: 1.0, dim: [1.25, 0.94, 0.86] }, eyeofeternity: { night: 0.5, bright: 1.15, gain: [0.98, 0.98, 1.04], sat: 0.9, dim: [0.94, 0.98, 1.14] }, archavon: { rim: 0.4, night: 0.35, bright: 1.1, gain: [1.0, 1.02, 0.95], sat: 1.0, dim: [1.04, 1.08, 0.86] }, rubysanctum: { rim: 0.6, night: 0.05, bright: 1.0, gain: [1.03, 0.98, 1.0], sat: 1.0 },
  zulaman: { night: 0.15, bright: 1.2, gain: [0.98, 1.01, 0.98], sat: 0.95 }, sunwell: { night: 0.12, bright: 1.08, gain: [1.05, 1.0, 0.93], sat: 1.0, dim: [1.2, 1.0, 0.8] },
  blacktemple: { rim: 0.4, night: 0.5, bright: 1.15, gain: [1.02, 0.98, 0.99], sat: 0.95, dim: [1.15, 0.98, 0.98] },
  serpentshrine: { night: 0.55, bright: 1.15, gain: [0.99, 1.03, 0.95], sat: 1.0, dim: [1.02, 1.12, 0.88] }, tempestkeep: { night: 0.35, bright: 1.12, gain: [1.04, 0.98, 1.0], sat: 0.9, dim: [1.2, 0.92, 1.06] }, hyjalsummit: { night: 0.35, bright: 1.2, gain: [0.99, 1.02, 0.95], sat: 0.95 },
  karazhan: { night: 0.5, bright: 1.1, gain: [1.01, 0.99, 1.02], sat: 0.95, dim: [1.05, 0.98, 1.08] }, gruulslair: { night: 0.4, bright: 1.1, gain: [1.03, 0.99, 0.95], sat: 0.85, dim: [1.22, 0.97, 0.82] }, magtheridonslair: { night: 0.5, bright: 1.12, gain: [0.97, 1.03, 0.99], sat: 0.82, dim: [0.88, 1.14, 1.0] },
  naxxramas: { night: 0.55, bright: 1.12, gain: [1.02, 0.98, 1.03], sat: 0.95, dim: [1.05, 0.94, 1.12] }, // (violet stone, green slime, small yellow lanterns)
  // Northrend's dungeons: Utgarde's firelit stone and its cold crown, the Nexus's blue ice, the Oculus over the violet void, the nerubians' teal and green dark, the Drakkari's brown and green, the Hold's brown, Ulduar's steel (blue, then gold), Stratholme in the smoke, the Tournament's bright day, Icecrown's violet, grey and steel blue.
  utgardekeep: { night: 0.75, bright: 1.15, gain: [1.02, 0.99, 0.97], sat: 0.95, dim: [1.18, 0.98, 0.94] }, utgardepinnacle: { night: 0.65, bright: 1.15, gain: [1.02, 0.97, 1.03], sat: 0.95, dim: [1.12, 0.92, 1.14] },
  nexus: { night: 0.4, bright: 1.05, gain: [0.94, 0.99, 1.07], sat: 1.0, dim: [0.8, 1.0, 1.15] }, oculus: { night: 0.55, bright: 1.15, gain: [0.95, 0.98, 1.08], sat: 0.74, dim: [0.8, 0.95, 1.25] },
  azjolnerub: { night: 0.75, bright: 1.2, gain: [0.95, 1.01, 1.04], sat: 1.0, dim: [0.8, 1.05, 1.1] }, ahnkahet: { ground: [0.92, 1.0, 0.8], night: 0.7, bright: 1.2, gain: [1.02, 0.96, 1.06], sat: 0.58, dim: [1.08, 0.9, 1.14] },
  draktharon: { night: 0.7, bright: 1.15, gain: [1.04, 0.98, 0.98], sat: 0.95, dim: [1.15, 0.94, 1.0] }, gundrak: { night: 0.65, bright: 1.15, gain: [1.02, 0.96, 1.05], sat: 1.0, dim: [1.1, 0.88, 1.2] }, violethold: { night: 0.65, bright: 1.15, gain: [1.03, 0.98, 0.98], sat: 1.0, dim: [1.14, 0.94, 1.06] },
  hallsofstone: { night: 0.6, bright: 1.15, gain: [1.02, 1.01, 0.94], sat: 0.98, dim: [1.0, 1.1, 0.85] }, hallsoflightning: { night: 0.6, bright: 1.15, gain: [1.01, 1.0, 0.94], sat: 0.96, dim: [1.05, 1.08, 0.82] },
  culling: { night: 0.35, bright: 1.2, ground: [1.0, 0.92, 0.86], gain: [1.05, 0.99, 0.93], sat: 0.72 }, trialchampion: { night: 0.45, bright: 1.05, gain: [1.0, 1.0, 0.99], sat: 0.95, dim: [1.02, 1.0, 0.98] },
  forgeofsouls: { night: 0.65, bright: 1.2, gain: [0.95, 1.03, 1.02], sat: 0.98, dim: [0.68, 1.12, 1.02] }, pitofsaron: { night: 0.5, bright: 1.15, gain: [0.94, 1.02, 1.03], sat: 1.0, dim: [0.7, 1.12, 1.08] }, hallsofreflection: { night: 0.65, bright: 1.2, gain: [0.93, 1.02, 1.05], sat: 1.0, dim: [0.66, 1.08, 1.12] },
  ragefire: { night: 0.85, bright: 1.1, gain: [1.0, 0.99, 0.92], dim: [1.4, 1.0, 0.66] },
  wailingcaverns: { bright: 1.1, night: 0.75, ground: [1.12, 0.98, 0.86], gain: [1.02, 0.99, 0.95], dim: [0.98, 1.08, 0.92] },
  shadowfang: { bright: 1.1, gain: [1.04, 0.99, 0.95], dim: [1.45, 1.04, 0.76] },
  blackfathom: { night: 0.8, ground: [0.62, 0.82, 0.95], gain: [0.66, 0.78, 0.92], dim: [0.62, 0.85, 1.15] },
  stockade: { bright: 1.1, gain: [1.06, 1, 0.92], dim: [1.5, 1.05, 0.62] },
  gnomeregan: { bright: 1.15, gain: [1.02, 1.02, 0.96], dim: [1.0, 1.14, 0.78] },
  scarletlibrary: { night: 0.7, gain: [1.06, 0.99, 0.92], dim: [1.45, 1.02, 0.66] }, scarletarmoury: { night: 0.7, gain: [1.06, 0.98, 0.92], dim: [1.45, 1.02, 0.66] }, scarletcathedral: { night: 0.6, gain: [1.06, 0.99, 0.92], dim: [1.4, 1.02, 0.7] },
  razorfendowns: { night: 0.7, bright: 1.1, gain: [0.94, 1.02, 0.98], sat: 0.95, dim: [0.75, 1.12, 1.02] },
  uldaman: { night: 0.9, bright: 1.1, gain: [1.06, 1, 0.9], dim: [1.45, 0.98, 0.62] },
  maraudon: { night: 0.7, gain: [0.98, 1, 1.02], dim: [1.0, 1.05, 0.95] },
  sunkentemple: { bright: 1.1, gain: [1, 1.02, 0.96], sat: 0.95, dim: [1.15, 1.08, 0.8] },
  blackrockdepths: { ground: [0.86, 0.98, 1.06], bright: 1.1, gain: [1.08, 0.97, 0.86], dim: [1.6, 0.94, 0.52] }, lowerblackrock: { gain: [1.06, 0.98, 0.9], dim: [1.55, 0.96, 0.58] }, upperblackrock: { gain: [1.08, 0.97, 0.88], dim: [1.55, 0.94, 0.56] },
  crypt: { gain: [0.98, 1, 1], dim: [1.25, 0.95, 0.98] },
  stratholmeliving: { night: 0.75, bright: 1.15, sat: 0.88, gain: [1.03, 0.98, 0.92], dim: [1.6, 0.9, 0.64] }, stratholmedead: { night: 0.75, bright: 1.35, sat: 0.95, gain: [1.05, 0.98, 0.93], dim: [1.6, 0.88, 0.68] },
  diremauleast: { night: 0.45, gain: [1.02, 0.99, 0.96], sat: 0.85, dim: [1.1, 1.02, 0.86] }, diremaulwest: { night: 0.6, bright: 1.05, sat: 0.9, dim: [1.1, 1.0, 0.98] }, diremaulnorth: { night: 0.5, gain: [1.02, 0.99, 0.96], sat: 0.88, dim: [1.12, 1.0, 0.86] },
  scarletgraveyard: { night: 0.75, dim: [1.05, 1.02, 0.95] },
};
/** The zone's tone over the look last applied. */
export function applyTone(k: Scene) {
  const t = TONES[k] ?? {}, look = lookOf(k), L = LOOKS[look === 'town' ? 'forest' : look], one: [number, number, number] = [1, 1, 1];
  U.groundTint.value.set(...(t.ground ?? one)); U.gradeGain.value.multiply(new THREE.Vector3(...(t.gain ?? one))); U.gradeSat.value *= t.sat ?? 1; U.rim.value.multiplyScalar(t.rim ?? 1);
  setNight(t.night ?? L.night, t.bright ?? L.bright, t.dim ?? one);
}

// ---- the shared uniforms (every lifted shader holds the same objects, so setting them costs nothing) ----

export const U = {
  time: { value: 0 },
  gradeSat: { value: 1 }, gradeContrast: { value: 1 }, gradeGain: { value: new THREE.Vector3(1, 1, 1) }, gradeLift: { value: new THREE.Vector3() },
  rim: { value: new THREE.Vector3(0.3, 0.28, 0.24) },
  /** The figures' look (STANDOUT): rim, fill, saturation, haze; and the rim's whitening and where it starts. */
  stand: { value: new THREE.Vector4() }, stand2: { value: new THREE.Vector4() },
  /** The ground: how bright (× its colour) and how patchy (STANDOUT.ground, .mottle). */
  groundTone: { value: new THREE.Vector2(1, 0) },
  /** The zone's own cast on its ground (TONES). */
  groundTint: { value: new THREE.Vector3(1, 1, 1) },
};
/** Put STANDOUT's numbers into the shaders (again after changing them). */
export function applyStandout() { const S = STANDOUT; U.stand.value.set(S.rim, S.fill, S.sat, S.haze); U.stand2.value.set(S.rimWhite, S.rimFrom, S.top, S.pop); U.groundTone.value.set(S.ground, S.mottle); }

/** Set the grade, rim and vignette for a zone. Returns the grade as a function, for the sky colour behind the haze. */
let vigEl: HTMLElement | null = null;
export function applyLook(kind: DungeonKind) {
  const l = LOOKS[kind];
  U.gradeSat.value = l.sat; U.gradeContrast.value = l.contrast; U.gradeGain.value.set(...l.gain); U.gradeLift.value.set(...l.lift); U.rim.value.set(...l.rim);
  setNight(l.night, l.bright);
  vigEl ??= document.getElementById('vignette');
  if (vigEl) { vigEl.style.setProperty('--vig', l.vig[0] + Math.round(l.vig[1] * 255).toString(16).padStart(2, '0')); vigEl.style.setProperty('--vig-from', `${l.vig[2]}%`); }
}
/** The grade, in JS (the same as the shader's): for the sky behind the haze, which no shader draws. */
export function gradeColour(c: THREE.Color): THREE.Color {
  const s = { r: 0, g: 0, b: 0 }; c.getRGB(s, THREE.SRGBColorSpace);
  let v = [s.r, s.g, s.b].map(x => (x - 0.5) * U.gradeContrast.value + 0.5);
  const l = v[0] * 0.2126 + v[1] * 0.7152 + v[2] * 0.0722;
  v = v.map(x => l + (x - l) * U.gradeSat.value);
  const g = U.gradeGain.value, f = U.gradeLift.value;
  return c.setRGB(Math.min(1, Math.max(0, v[0] * g.x + f.x)), Math.min(1, Math.max(0, v[1] * g.y + f.y)), Math.min(1, Math.max(0, v[2] * g.z + f.z)), THREE.SRGBColorSpace);
}

// ---- how figures stand out from the world ----

/** Mobs (marked by markMob; you, your pet and the townsfolk keep a faint rim only) lit apart from the world, as WoW does, so a mob is easy to spot
 *  against the ground: a rim of light (the zone's rim colour, whitened by `rimWhite`, from `rimFrom` of the way to the
 *  edge, `rim` strong), a fill (their own colour added back, so the side away from the sun isn't lost in the ground's
 *  shadow) and a soft light from above on their tops (`top`), their colour richer (`sat`) and its lights and darks
 *  pushed apart (`pop`), and only `haze` of the distance fog. The ground under them a step darker (`ground`, × its
 *  colour; snow less) and patchier (`mottle`), as WoW's is (Steve picked both, 2026-12-17, from WoW screenshots). A thin
 *  dark outline round every mob (`outline` CSS px wide, in `outlineColour`) is an option, off by default: Steve found
 *  it cel-shaded, like a cartoon game. Calmer since 2026-12-23 (the premium look): pale fur and shell had burnt out to
 *  white, and the pool of light now does part of the work; `sheen` is a small shine on every figure's upper left. */
export const STANDOUT = { rim: 0.5, rimFrom: 0.5, rimWhite: 0.2, fill: 0.06, top: 0.16, pop: 1.12, sat: 1.12, haze: 0.8, sheen: 0.7, ground: 0.66, mottle: 0.3, outline: 1.6, outlineColour: 0x1a120c };
applyStandout();

/** The mob you're targeting, outlined in red as Diablo Immortal's is (Steve, 2026-12-23: "especially with packs getting
 *  bigger"): CSS px wide at any distance. */
export const AIM = { width: 2.4, colour: 0xff2418 };

/** An outline's material: a shell pushed out along the normals by a fixed width on screen (`w`), and drawn a little
 *  deeper (`back` m) so the figure itself always covers it but for the rim round its edge. (Both sides, set back,
 *  rather than back faces only: many mobs are double-sided with mixed winding, and their back faces would cover them.) */
function shell(key: string, colour: number, w: { value: number }, back: number) {
  const m = new THREE.MeshBasicMaterial({ color: colour, side: THREE.DoubleSide });
  m.onBeforeCompile = (sh, r) => {
    THREE.Material.prototype.onBeforeCompile.call(m, sh, r); // (the hills: terrain.ts lift, put on every material's prototype after this module loads)
    sh.uniforms.uOutlineW = w;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float uOutlineW;')
      .replace('gl_Position = projectionMatrix * mvPosition;', `#ifdef USE_SKINNING
vec3 outN = objectNormal;
#else
vec3 outN = normal;
#endif
mvPosition.xy += normalize((viewMatrix * vec4(normalize(mat3(modelMatrix) * outN), 0.0)).xyz).xy * uOutlineW * max(-mvPosition.z, 1.0);
gl_Position = projectionMatrix * mvPosition;
{ vec4 pBack = projectionMatrix * vec4(mvPosition.xy, mvPosition.z - ${back.toFixed(2)}, 1.0); gl_Position.z = pBack.z / pBack.w * gl_Position.w; }`);
  };
  m.customProgramCacheKey = () => THREE.Material.prototype.customProgramCacheKey.call(m) + key; // (with the world's hills in the key: terrain.ts)
  return m;
}
const OUTLINE_W = { value: 0.0023 }, AIM_W = { value: 0.0035 };
const OUTLINE_MAT = shell('outline', STANDOUT.outlineColour, OUTLINE_W, 0.35);
const AIM_MAT = shell('aim', AIM.colour, AIM_W, 0.3); // (nearer than the dark one, so it covers it)
// (Only outside the figure, never along a folded wing or an arm across it: the figure marks its pixels in the stencil as
// it's drawn, and the red keeps off them.)
Object.assign(AIM_MAT, { stencilWrite: true, stencilRef: 1, stencilFunc: THREE.NotEqualStencilFunc });
/** Light a mob's materials apart from the world (STANDOUT): only mobs, not you, your pet or the townsfolk (Steve,
 *  2026-12-17: the glow round him and the NPCs made them look like things to click). */
export function markMob(mats: THREE.Material[]) { for (const m of mats) { m.defines = { ...m.defines, MOB: '' }; m.needsUpdate = true; } }
/** Size the outlines for the camera: their CSS pixels at any distance. */
export function outlineFor(cam: THREE.PerspectiveCamera, cssHeight: number) {
  const px = 2 * Math.tan(cam.fov * Math.PI / 360) / Math.max(1, cssHeight);
  OUTLINE_W.value = STANDOUT.outline * px; AIM_W.value = AIM.width * px;
}
/** A live build doesn't ask the graphics chip whether each new shader came out well: the asking makes the game stand still
 *  until it's built, where otherwise the chip builds it alongside. */
export const quickShaders = (r: THREE.WebGLRenderer) => { r.debug.checkShaderErrors = !import.meta.env.PROD; };
/** A shell over each part of a figure that `wanted` lets through (sharing its geometry and bones). */
function shells(body: THREE.Object3D, mat: THREE.Material, wanted: (m: THREE.Mesh, mats: THREE.Material[]) => boolean) {
  const add: [THREE.Object3D, THREE.Mesh][] = [];
  body.traverse(o => {
    const m = o as THREE.SkinnedMesh;
    if (!m.isMesh || !m.parent || !m.visible || m.userData.shell || !wanted(m, Array.isArray(m.material) ? m.material : [m.material])) return;
    const o2 = m.isSkinnedMesh ? new THREE.SkinnedMesh(m.geometry, mat) : new THREE.Mesh(m.geometry, mat);
    if (m.isSkinnedMesh) (o2 as THREE.SkinnedMesh).bind(m.skeleton, m.bindMatrix);
    o2.position.copy(m.position); o2.quaternion.copy(m.quaternion); o2.scale.copy(m.scale);
    o2.frustumCulled = false; o2.castShadow = false; o2.receiveShadow = false;
    o2.userData.shell = true;
    add.push([m.parent, o2]);
  });
  for (const [p, o2] of add) p.add(o2);
  return add.map(([, o2]) => o2);
}
/** Give a figure its dark outline, shown while Settings → Graphics → Outlines is on. See-through and self-lit parts
 *  (ghosts, glows) go without. */
export function outline(body: THREE.Object3D) {
  for (const o of shells(body, OUTLINE_MAT, (m, mats) => (m as THREE.SkinnedMesh).isSkinnedMesh && !mats.some(x => x.transparent || /_(glow|lit)$/.test(x.name)))) { o.userData.outline = true; o.visible = GFX.outline; }
}
/** Outline a figure in red, or stop: every part of it, what it holds, ghosts and living flames too (built the first
 *  time it's targeted, so the rest of a pack costs nothing). */
export function aimAt(body: THREE.Object3D, on: boolean) {
  const had = body.userData.aim as THREE.Mesh[] | undefined;
  if (!had && !on) return;
  for (const o of had ?? (body.userData.aim = shells(body, AIM_MAT, () => true))) { o.visible = on; o.renderOrder = 0.5; } // (after the figure)
  body.traverse(o => {
    const m = o as THREE.Mesh;
    if (!m.isMesh || m.userData.shell) return;
    for (const x of Array.isArray(m.material) ? m.material : [m.material]) { x.stencilWrite = on; x.stencilRef = 1; x.stencilZPass = THREE.ReplaceStencilOp; }
  });
}
/** Show or hide every outline under `root` (Settings → Graphics). */
export function showOutlines(root: THREE.Object3D) { root.traverse(o => { if (o.userData.outline) o.visible = GFX.outline; }); }

// ---- the grade and the rim light, in every material of the game's renderer (called from terrain.ts's lift) ----

const GRADE_GLSL = `uniform float uGradeSat; uniform float uGradeContrast; uniform vec3 uGradeGain; uniform vec3 uGradeLift;
vec3 gradeCol(vec3 c) { c = (c - 0.5) * uGradeContrast + 0.5; float l = dot(c, vec3(0.2126, 0.7152, 0.0722)); c = mix(vec3(l), c, uGradeSat); return clamp(c * uGradeGain + uGradeLift, 0.0, 1.0); }`;
export function effects(sh: { vertexShader: string; fragmentShader: string; uniforms?: Record<string, THREE.IUniform> }) {
  if (sh.fragmentShader.includes('gradeCol')) return;
  const u = sh.uniforms;
  let f = sh.fragmentShader, v = sh.vertexShader;
  // The grade: last, after the haze (so the haze is graded too, and matches the graded sky).
  if (u && f.includes('#include <fog_fragment>')) {
    u.uGradeSat = U.gradeSat; u.uGradeContrast = U.gradeContrast; u.uGradeGain = U.gradeGain; u.uGradeLift = U.gradeLift; u.uHazeOn = HAZE.on;
    f = f.replace('#include <common>', `#include <common>${HAZE_GLSL}${GRADE_GLSL}`).replace('#include <fog_fragment>', `#include <fog_fragment>
#ifdef USE_FOG
gl_FragColor.rgb = mix(gl_FragColor.rgb, gradeCol(gl_FragColor.rgb), mix(GRADE_K, 1.0, fogFactor * uHazeOn)); // (far off, the haze graded as the sky is)
#else
gl_FragColor.rgb = mix(gl_FragColor.rgb, gradeCol(gl_FragColor.rgb), GRADE_K);
#endif`);
    if (!f.includes('#define GRADE_K')) f = '#define GRADE_K 1.0\n' + f; // (the ground, painted to look right without it, takes less: ground.ts)
  }
  // The pool of light, the patches and the lamps, over all of it (light.ts).
  const lit = { vertexShader: v, fragmentShader: f, uniforms: u }; lightUp(lit); v = lit.vertexShader; f = lit.fragmentShader;
  // The rim light: only on skinned figures (characters, mobs, the pet), lit materials, as added light at grazing angles.
  if (u && f.includes('#include <emissivemap_fragment>') && f.includes('#include <normal_fragment_begin>') && f.includes('vViewPosition') && v.includes('#include <skinning_vertex>')) {
    u.uRim = U.rim; u.uStand = U.stand; u.uStand2 = U.stand2;
    v = v.replace('#include <common>', '#include <common>\nvarying float vRimOn;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n#ifdef USE_SKINNING\n  vRimOn = 1.0;\n#else\n  vRimOn = 0.0;\n#endif');
    f = f.replace('#include <common>', '#include <common>\nvarying float vRimOn;\nuniform vec3 uRim;\nuniform vec4 uStand;\nuniform vec4 uStand2;')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  if (vRimOn > 0.5) {
    totalEmissiveRadiance += diffuseColor.rgb * pow(max(dot(normalize(normal), normalize(vec3(-0.45, 0.75, 0.5))), 0.0), 14.0) * ${STANDOUT.sheen.toFixed(2)}; // (a small shine, up and to the left)
    float rimF = 1.0 - clamp(dot(normalize(normal), normalize(vViewPosition)), 0.0, 1.0);
#ifdef MOB
    totalEmissiveRadiance += mix(uRim, vec3(dot(uRim, vec3(0.3333))), uStand2.x) * smoothstep(uStand2.y, 1.0, rimF) * uStand.x * min(1.0, 0.3 + 3.0 * max(diffuseColor.r, max(diffuseColor.g, diffuseColor.b))); // (less on dark hide and plate, which it turned white)
    totalEmissiveRadiance += diffuseColor.rgb * (uStand.y + uStand2.z * max(dot(normalize(normal), normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz)), 0.0)); // (the fill, and a soft light from above on their tops)
#else
    totalEmissiveRadiance += uRim * smoothstep(0.45, 1.0, rimF) * 1.6; // (you, your pet and the townsfolk: just the faint rim)
#endif
  }`)
      // (more colour, and less of the haze: they read as near as they are)
      .replace('#include <fog_fragment>', `#ifndef MOB
  #define uStandHaze 1.0
#else
  #define uStandHaze uStand.w
#endif
#ifdef MOB
if (vRimOn > 0.5) { float sL = dot(gl_FragColor.rgb, vec3(0.2126, 0.7152, 0.0722)); gl_FragColor.rgb = max(mix(vec3(sL), gl_FragColor.rgb, uStand.z), 0.0); gl_FragColor.rgb = max((gl_FragColor.rgb - 0.35) * uStand2.w + 0.35, 0.0); float sM = max(gl_FragColor.r, max(gl_FragColor.g, gl_FragColor.b)); if (sM > 0.55) gl_FragColor.rgb *= (0.55 + 0.33 * (1.0 - exp((0.55 - sM) / 0.33))) / sM; } // (richer colour, its lights and darks pushed apart, and the brightest eased off short of white, so pale fur keeps its shading)
#endif
#ifdef USE_FOG
  #ifdef FOG_EXP2
    float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
  #else
    float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
  #endif
  gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor * (vRimOn > 0.5 ? uStandHaze : 1.0) );
#endif`);
  }
  sh.fragmentShader = f; sh.vertexShader = v;
}

// ---- wind ----

/** How much a prop sways (per metre of height, squared), by its model's file: trees a little, bushes, grass and flowers
 *  more; anything else (rocks, buildings, gear) not at all. */
export function windOf(file: string): number {
  if (/^(sw_grass|ds_grass|f_grass|sw_flower|sw_reed|lm_field_wheat|lm_fern_low)/.test(file)) return 0.09;
  if (/^(f_bush|sw_bush|sn_bush|sw_vine)/.test(file)) return 0.035;
  if (/^(sw_bamboo)/.test(file)) return 0.01;
  if (/^(un_dead|hw_dead|sn_dead|f_tree_bare|un_willow_dead)/.test(file)) return 0.0015;
  if (/^(lm_ft_(terok|blade|nagra_[ab]|fjord|blightpine|griz|zul|shol|storm|song_gold)|lm_giant_tree|lm_moon_tree|lm_feltree|lm_mangrove|lm_tree_shrine)/.test(file)) return 0.0012;
  if (/^(f_tree|un_oak|un_pine|un_willow|un_birch|sn_oak|sn_pine|sn_birch|hw_pine|sw_palm|pk_palm|lm_tree_fern|tree_a|tree_b|trees_)/.test(file)) return 0.005;
  return 0;
}
/** Make a prop's material sway (after the hills are put in: in world space, each instance by its own root, so a tree
 *  bends as one). */
export function windy(mat: THREE.Material, k: number) {
  const before = mat.onBeforeCompile.bind(mat);
  const kU = { value: k }, low = k > 0.02; // (low: what you can push through)
  mat.onBeforeCompile = (sh, r) => {
    before(sh, r);
    if (!sh.vertexShader.includes('tWorld.y += terrainH(tWorld.xz);')) return;
    sh.uniforms.uWindT = U.time; sh.uniforms.uWindK = kU; if (low) treadUniforms(sh);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\nuniform float uWindT;\nuniform float uWindK;\n${low ? TREAD_GLSL : ''}`)
      .replace('tWorld.y += terrainH(tWorld.xz);', `{
#ifdef USE_INSTANCING
  vec3 wRoot = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
#else
  vec3 wRoot = modelMatrix[3].xyz;
#endif
  float wH = max(tWorld.y - wRoot.y, 0.0), wB = min(uWindK * wH * wH, 0.6);
  float wP = uWindT * 1.15 + wRoot.x * 0.11 + wRoot.z * 0.07;
  float wGust = 0.65 + 0.35 * sin(uWindT * 0.31 + wRoot.x * 0.02 + wRoot.z * 0.015);
  float wFl = 0.25 * sin(uWindT * 3.7 + tWorld.x * 1.9 + tWorld.y * 1.3 + tWorld.z * 1.7);
  tWorld.x += wB * wGust * (0.8 * sin(wP) + 0.35 + wFl);
  tWorld.z += wB * wGust * (0.5 * cos(wP * 0.83) + 0.15 + wFl * 0.6);${low ? `
  vec2 wTrod = treadOf(tWorld.xz); float wUp = min(1.0, wH * 1.1); tWorld.xz += wUp * (wTrod * 0.42 + vec2(0.13, 0.06) * gustOf(wRoot.xz)); tWorld.y -= wH * 0.35 * min(1.0, length(wTrod));` : ''}
}
tWorld.y += terrainH(tWorld.xz);`);
  };
  const key = mat.customProgramCacheKey.bind(mat);
  mat.customProgramCacheKey = () => key() + (low ? 'windlow' : 'wind');
  mat.needsUpdate = true;
}

// ---- ambient particles ----

/** A zone's drifting particles: a box of points round the camera's target, wrapping as you move (so they never run out
 *  and stay put in the world), all motion in the vertex shader. One draw call. */
export class Ambient {
  readonly points: THREE.Points;
  private mat: THREE.ShaderMaterial;
  private kind: DungeonKind | null = null;
  private static MAX = 300;
  private static BOX = new THREE.Vector3(34, 1, 34); // (y: the zone's band)
  constructor() {
    const n = Ambient.MAX, seed = new Float32Array(n * 4);
    let s = 12345; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    for (let i = 0; i < n * 4; i++) seed[i] = r();
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); // (unused: placed by aSeed)
    g.setAttribute('aSeed', new THREE.BufferAttribute(seed, 4));
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
    this.mat = new THREE.ShaderMaterial({
      transparent: true, depthWrite: false,
      uniforms: {
        uTime: U.time, uCentre: { value: new THREE.Vector3() }, uBox: { value: Ambient.BOX.clone() }, uBand: { value: new THREE.Vector2(0, 6) },
        uFall: { value: 0 }, uDrift: { value: new THREE.Vector2() }, uWander: { value: 0.5 }, uSize: { value: 0.1 }, uScale: { value: 400 },
        uColour: { value: new THREE.Color() }, uColour2: { value: new THREE.Color() }, uAlpha: { value: 0.8 }, uGlow: { value: 0 }, uShape: { value: 0 }, uFade: { value: 30 },
      },
      vertexShader: `#include <common>
attribute vec4 aSeed;
uniform float uTime; uniform vec3 uCentre; uniform vec3 uBox; uniform vec2 uBand; uniform float uFall; uniform vec2 uDrift;
uniform float uWander; uniform float uSize; uniform float uScale; uniform float uFade;
varying float vA; varying float vMix; varying float vTurn;
void main() {
  float h = uBand.y - uBand.x;
  vec3 p = vec3(aSeed.x * uBox.x, aSeed.y * h, aSeed.z * uBox.z);
  float t = uTime * (0.7 + aSeed.w * 0.6);
  p.x += uDrift.x * t + sin(t * 0.9 + aSeed.w * 40.0) * uWander;
  p.z += uDrift.y * t + cos(t * 0.7 + aSeed.x * 40.0) * uWander;
  p.y -= uFall * t; p.y += sin(t * 1.3 + aSeed.z * 30.0) * uWander * 0.4;
  // (wrap into the box round the centre)
  vec3 lo = uCentre - vec3(uBox.x * 0.5, 0.0, uBox.z * 0.5);
  p.x = lo.x + mod(p.x - lo.x, uBox.x); p.z = lo.z + mod(p.z - lo.z, uBox.z); p.y = uBand.x + mod(p.y, h);
  vec3 transformed = p;
  #include <project_vertex>
  float d = -mvPosition.z;
  vA = (1.0 - smoothstep(uFade * 0.6, uFade, d)) * smoothstep(1.0, 3.0, d) * smoothstep(0.0, 0.08, min(mod(p.y - uBand.x, h), h - mod(p.y - uBand.x, h)) / h);
  vMix = fract(aSeed.w * 7.3); vTurn = t * (0.8 + aSeed.x) + aSeed.y * 6.28;
  gl_PointSize = uSize * uScale / max(d, 0.5);
}`,
      fragmentShader: `uniform vec3 uColour; uniform vec3 uColour2; uniform float uAlpha; uniform float uGlow; uniform float uShape; uniform float uTime;
varying float vA; varying float vMix; varying float vTurn;
void main() {
  vec2 q = gl_PointCoord - 0.5;
  float a;
  if (uShape > 1.5) { a = 1.0 - smoothstep(0.25, 0.5, length(q)); } // (a snowflake: a soft round flake)
  else if (uShape > 0.5) { // (a leaf: a turning almond, tumbling)
    float c = cos(vTurn), s = sin(vTurn); vec2 r = vec2(c * q.x - s * q.y, s * q.x + c * q.y);
    r.y *= 0.5 + 0.5 * abs(sin(vTurn * 1.3));
    a = 1.0 - smoothstep(0.16, 0.22, length(vec2(r.x * 0.55, r.y * 1.6)));
  } else { a = pow(max(0.0, 1.0 - length(q) * 2.0), 1.6); }
  float tw = uGlow > 0.5 ? 0.45 + 0.55 * sin(uTime * (1.5 + vMix * 2.0) + vTurn * 3.0) : 1.0;
  vec3 col = mix(uColour, uColour2, vMix);
  gl_FragColor = vec4(col * (uGlow > 0.5 ? 1.6 : 1.0), a * vA * uAlpha * max(tw, 0.0));
  if (gl_FragColor.a < 0.01) discard;
}`,
    });
    this.points = new THREE.Points(g, this.mat);
    this.points.frustumCulled = false; this.points.renderOrder = 5;
  }
  /** Set the zone's particles (once per zone change). */
  setKind(kind: DungeonKind) {
    if (kind === this.kind) return;
    this.kind = kind;
    const m = LOOKS[kind].motes, u = this.mat.uniforms;
    this.points.geometry.setDrawRange(0, Math.min(Ambient.MAX, m.n));
    u.uBand.value.set(m.band[0], m.band[1]); u.uFall.value = m.fall; u.uDrift.value.set(...m.drift); u.uWander.value = m.wander; u.uSize.value = m.size;
    u.uColour.value.setHex(m.colour); u.uColour2.value.setHex(m.colour2); u.uAlpha.value = m.alpha; u.uGlow.value = m.glow ? 1 : 0;
    u.uShape.value = m.shape === 'flake' ? 2 : m.shape === 'leaf' ? 1 : 0;
    this.mat.blending = m.glow ? THREE.AdditiveBlending : THREE.NormalBlending; this.mat.needsUpdate = true;
  }
  /** Centre the box on where you are; `px`: the canvas's height in device pixels (point sizes follow it). */
  update(x: number, z: number, camera: THREE.PerspectiveCamera, px: number) {
    this.points.visible = GFX.particles;
    const u = this.mat.uniforms;
    u.uCentre.value.set(x, 0, z);
    u.uScale.value = px / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2));
  }
}
