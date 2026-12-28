// The mount under you (src/engine/mounts.ts says which there are): its looks, and how you sit it. A kind is one model
// (scripts/blender/mounts.py) with both its sets of tack in it, the plain and the swift ones' finery; the colours of the
// tack are painted here, a mount at a time, onto a small strip of a texture its corners pick from.
import * as THREE from 'three';
import { FIRST_MOUNT, isMount, mountDef, type MountId, type MountKind } from '../engine/mounts';
import { loop, makeFigure, ready, request, type Figure } from './models';
import { BROWN, MOUNT_LOOK, STEEL, wornBy, type Tack } from './mountLooks';
import { asset } from './asset';
export { MOUNT_LOOK };

/** A kind's own ways. `at`: the middle of its saddle on the model (its own measure); `high`: how high that is in the game
 *  (m), which sets its size; `run`: its running clip, at `pace` × the ground covered; `astride`: how far your thighs go out
 *  round it from hanging straight (radians), or `crossed` under you; `foot`: what it's heard going on. */
interface Kind { at: [number, number, number]; high: number; idle?: string; run: string; pace: number; astride: number; crossed?: boolean; foot: 'hoof' | 'paw' | 'cog'; shadow: number }
export const KINDS: Record<MountKind, Kind> = {
  horse: { at: [0, 3.45, 0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  ram: { at: [0, 3.564, -0.193], high: 1.4, run: 'Gallop', pace: 1.1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  sabre: { at: [0, 1.888, -0.112], high: 1.3, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'paw', shadow: 1.5 },
  wolf: { at: [0, 2.333, -0.164], high: 1.4, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'paw', shadow: 1.5 },
  raptor: { at: [0, 1.194, 0.288], high: 1.55, run: 'Run', pace: 1.1, astride: 1.15, foot: 'paw', shadow: 1.4 },
  strider: { at: [0, 1.791, -0.058], high: 1.6, run: 'Run', pace: 1.1, astride: 1.15, foot: 'cog', shadow: 1.3 },
  charger: { at: [0, 3.45, 0.223], high: 1.55, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  fel: { at: [0, 3.367, -0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  bones: { at: [0, 3.275, 0.216], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  kodo: { at: [0, 4.51, 0.398], high: 1.85, run: 'Gallop', pace: 0.9, astride: 1.25, foot: 'hoof', shadow: 2 },
  tank: { at: [0, 1.4, 0.06], high: 1.35, idle: 'Silithid_Idle', run: 'Silithid_Walk', pace: 1.6, astride: 1.15, foot: 'paw', shadow: 1.8 },
  hawkstrider: { at: [0, 1.719, 0.297], high: 1.75, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  elekk: { at: [0, 4.311, -0.58], high: 2.05, run: 'Gallop', pace: 0.9, astride: 1.25, foot: 'hoof', shadow: 2.1 },
  talbuk: { at: [0, 2.937, -0.014], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  mammoth: { at: [0, 4.104, -0.605], high: 2.35, run: 'Gallop', pace: 0.9, astride: 1.25, foot: 'hoof', shadow: 2.1 },
  bear: { at: [0, 1.874, -0.179], high: 1.45, run: 'Gallop', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  warbear: { at: [0, 1.938, -0.261], high: 1.45, run: 'Gallop', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  dreadhorse: { at: [0, 3.451, 0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  invincible: { at: [0, 3.451, 0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  celestial: { at: [0, 3.451, 0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  zhevra: { at: [0, 3.396, 0.017], high: 1.45, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  rhino: { at: [0, 4.223, -0.542], high: 1.9, run: 'Gallop', pace: 0.9, astride: 1.25, foot: 'hoof', shadow: 2.1 },
  rooster: { at: [0, 1.37, 0.22], high: 1.45, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  ravenlord: { at: [0, 1.327, 0.159], high: 1.5, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  turtle: { at: [0, 2.548, -0.202], high: 1.2, run: 'Gallop', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  gryphon: { at: [0, 1.384, -0.2], high: 1.45, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  wyvern: { at: [0, 1.379, -0.2], high: 1.45, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  hippogryph: { at: [0, 1.588, -0.175], high: 1.55, run: 'Run', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  dragonhawk: { at: [0, 1.047, -0.163], high: 1.25, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  netherray: { at: [0, 2.058, 0.096], high: 1.35, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  netherdrake: { at: [0, 1.776, -0.082], high: 1.65, run: 'Run', pace: 0.9, astride: 1.25, foot: 'paw', shadow: 2.1 },
  drake: { at: [0, 1.776, -0.082], high: 1.65, run: 'Run', pace: 0.9, astride: 1.25, foot: 'paw', shadow: 2.1 },
  protodrake: { at: [0, 1.994, -0.278], high: 1.75, run: 'Run', pace: 0.9, astride: 1.25, foot: 'paw', shadow: 2.1 },
  frostwyrm: { at: [0, 1.398, -0.196], high: 1.65, run: 'Run', pace: 0.9, astride: 1.25, foot: 'paw', shadow: 2.1 },
  scourgegryphon: { at: [0, 1.382, -0.2], high: 1.45, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  alar: { at: [0, 2.022, -0.255], high: 1.6, run: 'Run', pace: 0.9, astride: 1.25, foot: 'paw', shadow: 2.1 },
  bike: { at: [0, 1.09, -0.16], high: 0.85, run: 'Run', pace: 1, astride: 1.15, foot: 'cog', shadow: 1.5 },
  rocket: { at: [0, 1.62, 0.12], high: 1.25, run: 'Run', pace: 1, astride: 1.15, foot: 'cog', shadow: 1.5 },
  shark: { at: [0, 1.43, 0.38], high: 1.15, run: 'Run', pace: 1, astride: 1.15, foot: 'cog', shadow: 1.5 },
  copter: { at: [0, 1.68, 0.03], high: 1.4, run: 'Run', pace: 1, astride: 1.15, foot: 'cog', shadow: 1.5 },
  carpet: { at: [0, 0.67, -0.1], high: 0.75, run: 'Run', pace: 1, astride: 1.15, crossed: true, foot: 'paw', shadow: 1.5 },
  broom: { at: [0, 0.93, 0.12], high: 1, run: 'Run', pace: 1, astride: 1.15, foot: 'paw', shadow: 1.5 },
  mimiron: { at: [0, 2.11, 0.05], high: 2, run: 'Run', pace: 0.9, astride: 1.25, foot: 'cog', shadow: 2.1 },
};
/** A swift one stands a little taller. */
const SWIFT_TALL = 1.08;
/** How far your hips' bone is over the beast's back: the saddle, and yourself (m). */
const SEAT = 0.11;

/** The strip its tack's corners pick from: a column a colour (mounts.py: cloth, trim, leather, metal, dark, gem, fleece, spare),
 *  dark at the foot to light at the top. */
function tackTexture(t: Tack): THREE.CanvasTexture {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d')!, css = (x: THREE.Color) => `#${x.getHexString()}`;
  [t.cloth, t.trim, t.leather ?? BROWN, t.metal ?? STEEL, 0x34343c, t.gem ?? 0x5ab0ff, t.fleece ?? 0xe4d6bc, t.spare ?? 0x34343c].forEach((hex, k) => {
    const base = new THREE.Color(hex), ramp = g.createLinearGradient(0, 0, 0, 64);
    ramp.addColorStop(0, css(base.clone().lerp(new THREE.Color(0xfff4e0), 0.3))); ramp.addColorStop(0.4, css(base)); ramp.addColorStop(1, css(base.clone().multiplyScalar(0.22)));
    g.fillStyle = ramp; g.fillRect(k * 8, 0, 8, 64);
  });
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.flipY = false; tex.generateMipmaps = false; tex.minFilter = THREE.LinearFilter;
  return tex;
}
const strips = new Map<MountId, THREE.CanvasTexture>();

/** The flames on the warlocks' (and on the rare of the Felsteed's kind, Shleipnarr), as WoW's burn: where each rises from (the bone it goes with, the place on the model in its own
 *  measure), how far up it licks, and how many tongues. */
type Fire = readonly [bone: string, at: readonly [number, number, number], rise: number, n: number];
const HOOVES: Fire[] = (['L', 'R'] as const).flatMap((n, i): Fire[] => [[`FF.${n}`, [i ? -0.42 : 0.42, 0.22, 1.42], 0.9, 8], [`FFB.${n}`, [i ? -0.42 : 0.42, 0.22, -1.7], 0.9, 8]]);
/** The skeletal warhorses' stand clear of the hoof, before it and outside it. */
const PASTERNS: Fire[] = [1, -1].flatMap((s): Fire[] => { const e = s > 0 ? '.L' : '.R'; return [[`FF${e}`, [0.74 * s, 0.25, 1.42], 0.6, 5], [`FF${e}`, [0.42 * s, 0.25, 1.85], 0.6, 5], [`FFB${e}`, [0.74 * s, 0.25, -1.7], 0.6, 5], [`FFB${e}`, [0.42 * s, 0.25, -1.3], 0.6, 5]]; });
const WARBONES = ['greenwarbones', 'purplewarbones', 'ochrewarbones', 'whitewarbones', 'bluewarbones', 'redwarhorse', 'forsakenwarhorse'] as const;
const FIRES: Partial<Record<MountId, Fire[]>> = {
  felsteed: HOOVES, fierywarhorse: HOOVES, headlesshorse: HOOVES, acherus: HOOVES, crimsoncharger: HOOVES,
  dreadsteed: [...HOOVES, ['Head', [0, 4.5, 2.35], 0.9, 4], ['Neck3', [0, 4.4, 2.1], 0.95, 5], ['Neck2', [0, 4.1, 1.8], 0.95, 5], ['Neck1', [0, 3.8, 1.45], 0.85, 5], ['Torso3', [0, 3.5, 1.1], 0.6, 3]],
  // (Al'ar trails fire off both wings, crest and tail, gold near the body to violet; the Blazing Hippogryph burns at the hind hooves, tail and back; the skeletal warhorses only smoulder at the hooves)
  alar: [...[1, -1].flatMap((s): Fire[] => { const e = s > 0 ? '.L' : '.R'; return [[`wing${e}`, [0.45 * s, 2.1, 0.12], 0.5, 6], [`wing${e}`, [0.85 * s, 2.25, 0.05], 0.55, 6], [`tip${e}`, [1.35 * s, 2.4, 0.02], 0.55, 6], [`tip${e}`, [1.9 * s, 2.45, -0.1], 0.5, 5]]; }), ['head', [0, 2.3, 0.6], 0.45, 5], ['hips', [0, 2.0, -0.3], 0.5, 6], ['tail_0', [0, 1.75, -0.8], 0.5, 6], ['tail_1', [0, 1.6, -1.35], 0.5, 6], ['tail_2', [0, 1.5, -1.9], 0.5, 6]],
  blazinghippogryph: [...[1, -1].flatMap((s): Fire[] => { const e = s > 0 ? '.L' : '.R'; return [[`toe${e}`, [0.31 * s, 0.1, -0.68], 0.42, 8], [`shin${e}`, [0.31 * s, 0.55, -0.5], 0.3, 4], [`finger2${e}`, [0.45 * s, 1.5, -0.9], 0.3, 4]]; }), ['tail_1', [0, 1.15, -1.1], 0.35, 5], ['tail_2', [0, 1.05, -1.45], 0.4, 7], ['hips', [0, 1.45, -0.55], 0.3, 5]],
  // (the Celestial Steed's stars, one at each joint, twinkling where they stand)
  celestialsteed: [['Head', [0, 4.35, 2.75], 0.02, 2], ['Neck2', [0, 3.6, 1.9], 0.02, 2], ['Torso3', [0, 2.75, 1.45], 0.02, 3], ['Torso', [0, 2.75, 0], 0.02, 2], ['Back', [0, 2.9, -1.5], 0.02, 2], ...[1, -1].flatMap((s): Fire[] => { const e = s > 0 ? '.L' : '.R'; return [[`FrontUpperLeg${e}`, [0.45 * s, 2.3, 1.42], 0.02, 2], [`FrontLowerLeg${e}`, [0.45 * s, 1.2, 1.5], 0.02, 2], [`FF${e}`, [0.42 * s, 0.3, 1.6], 0.02, 2], [`BackUpperLeg${e}`, [0.5 * s, 2.2, -1.1], 0.02, 2], [`BackLowerLeg${e}`, [0.45 * s, 1.3, -1.8], 0.02, 2], [`FFB${e}`, [0.42 * s, 0.3, -1.6], 0.02, 2]]; })],
  ...Object.fromEntries(WARBONES.map(id => [id, PASTERNS])),
};
/** Mobs that burn as well: the rare ones, by name (their models' own measure). `wide`: a great fire's, how broad a tongue is beside a horse's. */
export const BURNING: Record<string, { fires: Fire[]; wide?: number }> = {
  Shleipnarr: { fires: HOOVES },
  Kraator: { wide: 0.62, fires: [...[1, -1].flatMap((s): Fire[] => { const x = s > 0 ? '.l' : '.r'; return [[`upperarm${x}`, [0.3 * s, 1.42, 0.06], 0.36, 11], [`lowerarm${x}`, [0.74 * s, 1.36, 0.1], 0.28, 8], [`lowerleg${x}`, [0.2 * s, 0.5, 0.06], 0.28, 9]]; }), ['chest', [0, 1.52, -0.04], 0.3, 6], ['chest', [0, 1.0, -0.1], 0.2, 4]] },
};
/** The mechanostriders' exhausts smoke, a puff at a time: the same table, drawn grey. */
const PIPES: Fire[] = [['tail', [0, 1.97, -1.15], 0.95, 5], ['tail', [0.38, 1.81, -1.04], 0.95, 4], ['tail', [-0.38, 1.81, -1.04], 0.95, 4]];
const BANKS: Fire[] = [1, -1].flatMap((s): Fire[] => [['hips', [0.82 * s, 1.84, -0.95], 1.05, 6], ['hips', [0.77 * s, 1.55, -0.82], 1.05, 4]]);
const smokeOf = (id: MountId): Fire[] | undefined => mountDef(id).kind !== 'strider' ? undefined : mountDef(id).swift ? BANKS : PIPES;
interface Tongue { bone: THREE.Object3D; at: THREE.Vector3; rise: number; off: number; pace: number; x: number; z: number }
export interface Blaze { points: THREE.Points; tongues: Tongue[]; smoke?: boolean; bold?: boolean; tint?: Tint }
/** A flame's colour at its foot and at its tip (0 to 1 each); the warlocks' burn yellow to red. */
type Tint = readonly [foot: readonly [number, number, number], tip: readonly [number, number, number]];
const EMBER: Tint = [[1, 0.52, 0.12], [1, 0.18, 0]], WITCH: Tint = [[0.62, 0.9, 0.12], [0.15, 0.6, 0.1]], COLD: Tint = [[0.55, 0.8, 1], [0.1, 0.3, 0.9]], DUSK: Tint = [[0.7, 0.09, 0.07], [0.14, 0.01, 0.3]], PHOENIX: Tint = [[1, 0.34, 0.01], [0.95, 0.01, 0.16]], STAR: Tint = [[0.8, 0.95, 1], [0.7, 0.9, 1]];
/** Those whose tongues aren't a horse's: `bold`, ragged ones that hold their colour by day; `wide`, how broad beside a horse's; `glass`, how solid its body is. */
const FLARE: Partial<Record<MountId, { bold?: boolean; wide: number; glass?: number }>> = {
  alar: { bold: true, wide: 0.5 }, blazinghippogryph: { bold: true, wide: 0.38 }, celestialsteed: { wide: 0.42, glass: 0.5 },
  ...Object.fromEntries(WARBONES.map(id => [id, { bold: true, wide: 0.85 }])),
};
const TINTS: Partial<Record<MountId, Tint>> = { fierywarhorse: WITCH, headlesshorse: WITCH, acherus: COLD, crimsoncharger: COLD, alar: PHOENIX, celestialsteed: STAR, ...Object.fromEntries(WARBONES.map(id => [id, DUSK])) };
/** How wide a tongue is on a horse you ride (m), and that horse's size (its model's scale): a bigger one's are as much wider. */
const FLAME = 0.42, RIDDEN = 0.445;
let flameLook: THREE.PointsMaterial | null = null;
function flameMaterial() {
  if (flameLook) return flameLook;
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d')!, r = g.createRadialGradient(32, 36, 0, 32, 36, 28);
  r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.35, 'rgba(255,255,255,0.55)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64);
  return flameLook = new THREE.PointsMaterial({ map: new THREE.CanvasTexture(c), size: FLAME, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
}
let boldLook: THREE.PointsMaterial | null = null;
/** A great fire's tongues: ragged and pointed, laid over what's behind them, so they burn as strongly by day. */
function boldMaterial() {
  if (boldLook) return boldLook;
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d')!;
  const tongue = (x: number, foot: number, top: number, w: number, a: number) => { g.filter = 'blur(2.5px)'; g.fillStyle = `rgba(255,255,255,${a})`; g.beginPath(); g.moveTo(x, top); g.bezierCurveTo(x + w * 0.3, top + 14, x + w, foot - 16, x + w * 0.55, foot); g.quadraticCurveTo(x, foot + 5, x - w * 0.55, foot); g.bezierCurveTo(x - w, foot - 16, x - w * 0.1, top + 16, x, top); g.fill(); };
  tongue(32, 55, 5, 21, 0.75); tongue(21, 53, 20, 12, 0.6); tongue(44, 53, 16, 12, 0.6); tongue(33, 54, 24, 13, 1);
  return boldLook = new THREE.PointsMaterial({ map: new THREE.CanvasTexture(c), size: FLAME, vertexColors: true, transparent: true, depthWrite: false, toneMapped: false });
}
let smokeLook: THREE.PointsMaterial | null = null;
/** A puff: wide (m), soft and grey. */
const PUFF = 0.6;
const smokeMaterial = () => smokeLook ??= new THREE.PointsMaterial({ map: flameMaterial().map, size: PUFF, vertexColors: true, transparent: true, depthWrite: false });
function light(fires: Fire[], fig: Figure, scale: number, smoke = false, wider = 0, bold = wider > 0): Blaze {
  fig.root.updateMatrixWorld(true);
  const tongues = fires.flatMap(([name, at, rise, n]) => {
    const bone = boneOf(fig, name) ?? fig.body.getObjectByName(name.replace('.', '')); if (!bone) return [];
    const local = bone.worldToLocal(fig.body.localToWorld(new THREE.Vector3(...at)));
    return Array.from({ length: n }, (_, i): Tongue => ({ bone, at: local, rise: rise * scale, off: (i + (at[0] * 7.3 + at[2] * 3.1) % 1) / n, pace: 1.1 + 0.25 * ((i * 0.618) % 1), x: Math.sin(i * 2.4 + at[2]) * 0.12 * scale, z: Math.cos(i * 2.4 + at[2]) * 0.12 * scale }));
  });
  const g = new THREE.BufferGeometry(), n = tongues.length, wide = smoke ? PUFF : FLAME * (wider || 1) * scale / RIDDEN, look = smoke ? smokeMaterial() : bold ? boldMaterial() : flameMaterial();
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 4), 4));
  const points = new THREE.Points(g, look); points.frustumCulled = false; points.renderOrder = 2; points.onBeforeRender = (_r, _s, camera) => { look.size = wide * camera.projectionMatrix.elements[5]; }; fig.root.add(points);
  return { points, tongues, smoke, bold };
}
/** What burns is drawn after the shadow under it on the ground, not dimmed by it. */
function overShadow(fig: Figure) {
  fig.body.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh) for (const x of Array.isArray(m.material) ? m.material : [m.material]) if (x.name === 'mount_fel_glow') { x.transparent = true; m.renderOrder = 1; } });
}
/** A rare set alight, as the Felsteed is, if it burns (once it's at its size). */
export function burning(fig: Figure, rare?: string): Blaze | undefined { const b = BURNING[rare ?? '']; if (!b) return; overShadow(fig); return light(b.fires, fig, fig.body.scale.y, false, b.wide); }
const flameAt = new THREE.Vector3();
/** The flames this frame, once its bones have moved: each tongue rises, streams back as it runs, and burns down from yellow to red. */
export function blaze(s: { fig: Figure; speed: number; blaze?: Blaze }, now = performance.now() / 1000) {
  const b = s.blaze; if (!b) return;
  const p = b.points.geometry.getAttribute('position') as THREE.BufferAttribute, c = b.points.geometry.getAttribute('color') as THREE.BufferAttribute;
  s.fig.root.updateWorldMatrix(true, false);
  let bone: THREE.Object3D | null = null;
  b.tongues.forEach((f, i) => {
    if (f.bone !== bone) (bone = f.bone).updateWorldMatrix(true, false);
    const t = (now * f.pace * (b.smoke ? 0.5 : 1) + f.off) % 1, heat = Math.min(1, t * 6) * (1 - t);
    s.fig.root.worldToLocal(f.bone.localToWorld(flameAt.copy(f.at)));
    p.setXYZ(i, flameAt.x + f.x * (1 - t * 0.5) + Math.sin(now * 5 + i * 1.7) * 0.03 * t, flameAt.y + f.rise * t, flameAt.z + f.z * (1 - t * 0.5) - s.speed * (b.smoke ? 0.09 : 0.035) * t);
    if (b.smoke) { const grey = 0.08 + 0.2 * t; c.setXYZW(i, grey, grey, grey * 1.04, 0.85 * heat); } else if (b.bold && !b.tint) c.setXYZW(i, 1, 0.72 - 0.66 * Math.min(1, t * 1.25), 0.1 * (1 - t), Math.min(1, heat * 1.25)); else { const [f0, f1] = b.tint ?? EMBER; c.setXYZW(i, f0[0] + (f1[0] - f0[0]) * t, f0[1] + (f1[1] - f0[1]) * t, f0[2] + (f1[2] - f0[2]) * t, b.bold ? Math.min(1, heat * 1.25) : heat); }
  });
  p.needsUpdate = c.needsUpdate = true;
}

/** A mount's figure, in its own tack and at its own size; `seat`: the bone the saddle rides on, and where on it. */
export interface Steed { id: MountId; kind: Kind; fig: Figure; seat: { bone: THREE.Object3D; at: THREE.Vector3 }; speed: number; blaze?: Blaze }
export const mountReady = (id: MountId) => ready(MOUNT_LOOK[id].model);
export const requestMount = (id: MountId) => request([MOUNT_LOOK[id].model]);
export function makeMount(id: MountId): Steed {
  const def = mountDef(id), look = MOUNT_LOOK[id], kind = KINDS[def.kind], worn = wornBy(id), fig = makeFigure(look.model);
  const k = kind.high * (def.swift ? SWIFT_TALL : 1) / kind.at[1];
  fig.body.scale.multiplyScalar(k); fig.reach *= k;
  let map = strips.get(id); if (!map) strips.set(id, map = tackTexture(look.tack));
  let coat: THREE.SkinnedMesh | null = null;
  fig.body.traverse(o => {
    const set = /^tack_([a-z]+)/.exec(o.name)?.[1]; // (a set in two materials comes in as a group and its parts, named alike)
    if (set) o.visible = set === 'both' || worn.includes(set);
    const m = o as THREE.SkinnedMesh; if (!m.isMesh) return;
    if (!coat && m.isSkinnedMesh && (m.name === 'coat' || m.parent?.name === 'coat')) coat = m;
    const list = (Array.isArray(m.material) ? m.material : [m.material]) as THREE.MeshStandardMaterial[];
    for (const x of list) if (x.name.startsWith('mount_tack')) {
      x.map = map!; x.emissiveMap = null; x.needsUpdate = true;
      if (x.name.endsWith('_glow')) { x.emissive = new THREE.Color(look.tack.gem ?? 0x5ab0ff); x.emissiveIntensity = 0.45; }
    }
  });
  // The bone under the saddle: the one that has most say over the skin nearest its middle.
  fig.root.updateMatrixWorld(true);
  const at = fig.body.localToWorld(new THREE.Vector3(...kind.at)), v = new THREE.Vector3();
  let bone: THREE.Object3D = fig.body, best = Infinity;
  const c = coat as THREE.SkinnedMesh | null;
  if (c) {
    const ix = c.geometry.getAttribute('skinIndex'), w = c.geometry.getAttribute('skinWeight');
    c.skeleton.update();
    for (let i = 0; i < ix.count; i++) {
      const d = c.localToWorld(c.getVertexPosition(i, v)).distanceToSquared(at);
      if (d >= best) continue;
      best = d; let top = 0; for (let j = 1; j < 4; j++) if (w.getComponent(i, j) > w.getComponent(i, top)) top = j;
      bone = c.skeleton.bones[ix.getComponent(i, top)];
    }
  }
  const seat = { bone, at: bone.worldToLocal(at) }, fires = FIRES[id], flare = FLARE[id], pipes = smokeOf(id), fire = fires ? Object.assign(light(fires, fig, k, false, flare?.wide, flare?.bold ?? false), { tint: TINTS[id] }) : pipes && light(pipes, fig, k, true); overShadow(fig);
  if (flare?.glass) fig.body.traverse(o => { const m = (o as THREE.Mesh).material as THREE.Material | undefined; if (m && !Array.isArray(m) && m.name.endsWith('_ghost')) { m.opacity = flare.glass!; m.depthWrite = false; } });
  loop(fig, kind.idle ?? 'Idle', 0);
  return { id, kind, fig, seat, speed: 0, blaze: fire };
}
/** Its legs: running at this speed (m/s), or stood. */
export function strideMount(s: Steed, speed: number) {
  s.speed = speed;
  if (speed > 0.6) loop(s.fig, s.kind.run, 0.15, Math.max(0.7, speed / 9) * s.kind.pace); else loop(s.fig, s.kind.idle ?? 'Idle', 0.2);
}

const hipsAt = new THREE.Vector3(), seatAt = new THREE.Vector3(), from = new THREE.Vector3(), to = new THREE.Vector3(), way = new THREE.Vector3(), turn = new THREE.Quaternion(), up = new THREE.Quaternion();
const boneOf = (f: Figure, name: string) => f.body.getObjectByName(name) ?? f.body.getObjectByName(name.replace(/(l|r)$/, '.$1'));
/** Turn a bone so its child lies this way from it, as `root` has it. */
function aim(bone: THREE.Object3D, child: THREE.Object3D, root: THREE.Object3D) {
  child.updateWorldMatrix(true, false);
  root.worldToLocal(from.setFromMatrixPosition(bone.matrixWorld)); root.worldToLocal(to.setFromMatrixPosition(child.matrixWorld));
  turn.setFromUnitVectors(to.sub(from).normalize(), way.normalize());
  up.identity(); for (let o = bone.parent; o && o !== root; o = o.parent) up.premultiply(o.quaternion);
  turn.multiply(up); bone.quaternion.premultiply(turn.premultiply(up.invert()));
}
/** A bone turned here after its clip: the mixer only sets one its clip has moved on, so in a held pose last frame's aim would
 *  still be on it. The clip's own turn is put back first. */
interface Held { was: THREE.Quaternion; now: THREE.Quaternion }
function unheld(b: THREE.Object3D) {
  const h = b.userData.astride as Held | undefined;
  if (h && b.quaternion.equals(h.now)) b.quaternion.copy(h.was);
  return b.quaternion.clone();
}

/** Sit the rider in the saddle, both their clips having moved them this frame: hips to the saddle as it rises and falls, a
 *  leg down either side. The mount and the rider's body share a parent, `root`. */
export function sit(s: Steed, rider: Figure, root: THREE.Object3D) {
  blaze(s);
  const hips = boneOf(rider, 'hips'); if (!hips) return;
  root.updateWorldMatrix(true, false); s.seat.bone.updateWorldMatrix(true, false); hips.updateWorldMatrix(true, false);
  root.worldToLocal(s.seat.bone.localToWorld(seatAt.copy(s.seat.at))); root.worldToLocal(hipsAt.setFromMatrixPosition(hips.matrixWorld));
  rider.body.position.add(seatAt).sub(hipsAt); rider.body.position.x = 0; rider.body.position.y += SEAT;
  for (const [end, side] of [['l', 1], ['r', -1]] as const) {
    const thigh = boneOf(rider, `upperleg${end}`), shin = boneOf(rider, `lowerleg${end}`), foot = boneOf(rider, `foot${end}`);
    if (!thigh || !shin || !foot) continue;
    const was = [unheld(thigh), unheld(shin)];
    if (s.kind.crossed) way.set(side * 0.7, 0, 0.7); else way.set(side * Math.sin(s.kind.astride), -Math.cos(s.kind.astride), 0.45);
    aim(thigh, shin, root);
    if (s.kind.crossed) way.set(-side * 0.85, -0.05, 0.15); else way.set(side * 0.22, -1, -0.12);
    aim(shin, foot, root);
    [thigh, shin].forEach((b, i) => { b.userData.astride = { was: was[i], now: b.quaternion.clone() } satisfies Held; });
  }
}
/** The one ridden: that of the game's state, or the first. */
export const riddenOf = (s: { mount?: string }): MountId => isMount(s.mount) ? s.mount : FIRST_MOUNT;
/** Its picture, for Collections, the market and the trainer (scripts/companion_icons.py). */
export const mountIcon = (id: MountId) => `<img class="paint" src="${asset(`mounts/${id}.webp`)}" alt="" draggable="false">`;
