// The character select's stage, as WoW's: the chosen character standing on a dais of their own people's making, in front of
// their homeland. Everything that stands still (the place, the dais, the sky and their light) is one picture, filmed from
// exactly this camera (public/dais/<race>.webp, made by scripts/dais/); what's live is the character and their shadow, lit as
// the picture is, the flames, what drifts on the air, the ring in their class's colour, and the picture's own small
// movements: leaves sway, water ripples, lamps flicker and mist goes by, told where by the picture's map (<race>-map.webp).
// Picking another character swaps the figure (a short fade), and the picture if their race's differs. Swipe to spin them.
// The game isn't drawing while the home screen is up, so a renderer of its own costs little; thrown away when it goes.
import { groom, type Look } from './groom';
import { Grip } from './ik';
import * as THREE from 'three';
import { asset } from './asset';
import { dress } from './gearLook';
import { loop, makeFigure, request, type Figure, type ModelKey } from './models';
import { fireMeshes } from './fires';
import { U, quickShaders } from './gfx';
import { heightAt } from './terrain';
import type { Ground } from './soundscape';
import type { ClassId, GearSlot, Item, Style } from '../engine/loot';
import type { RaceId } from './races';
import { COMPANION_LOOK, companionFigure } from './companion';
import type { CompanionId } from '../engine/companions';

type Lamp = [colour: number, power: number, x: number, y: number, z: number];
/** A race's homeland: its sky (CSS, top and horizon, till the picture's in), the light on the character (the picture's: `hemi` from
 *  the sky, from the ground and how strong; `key` a soft light from the front; `sun` the sun or moon behind them, which throws
 *  their shadow), its mist, what's on the air, its flames ([x, y, z, size]) and its ambience (unused since 2026-12-17: the home
 *  screens only crackle with a fire). The scenery is in scripts/dais/scenes.py, laid out in these same metres. */
export interface RaceScene {
  sky: [string, string]; hemi: [number, number, number]; key: Lamp; sun: Lamp; mist: [number, number];
  air: keyof typeof AIR; fires?: [number, number, number, number][]; amb: Ground;
}
export const RACE_SCENE: Record<RaceId, RaceScene> = {
  // Stormwind's canal walk at golden hour, the cathedral in the haze.
  human: { sky: ['#4a6a9c', '#d8b48c'], hemi: [0xb4c4e4, 0x9a6034, 1.25], key: [0xffe4c8, 2.1, -2.6, 3.4, 5], sun: [0xffc078, 6.3, 4.6, 5, -5.6], mist: [0xffe2b8, 0.12], air: 'dust', amb: 'forest' },
  // Dun Morogh, before Ironforge's gate, snow falling.
  dwarf: { sky: ['#3c5c94', '#c0bccc'], hemi: [0xa8c4f0, 0xa4b0cc, 1.35], key: [0xe0ecff, 1.9, 2.2, 3.4, 5], sun: [0xffe0d0, 5.1, -4.6, 4.6, -5], mist: [0xe4ecff, 0.35], air: 'snow', fires: [[-1.2, 0.6, -2.16, 0.36], [1.2, 0.6, -2.16, 0.36]], amb: 'snow' },
  // Dun Morogh's gnomish side: Gnomeregan's works in the snow.
  gnome: { sky: ['#2a6470', '#c4b48c'], hemi: [0x9adce4, 0x9aa8a4, 1.3], key: [0xe0fbff, 1.9, -2.2, 3.4, 5], sun: [0xffd49c, 5.4, 4.6, 4.2, -5.4], mist: [0xd8f4f4, 0.4], air: 'snow', amb: 'snow' },
  // Teldrassil by night: a moonwell, an arch and the moon.
  nightelf: { sky: ['#080c28', '#1c3c60'], hemi: [0x5c78d0, 0x1c4454, 1.5], key: [0xb4c4ff, 1.7, -2.2, 3, 5], sun: [0x9cc0ff, 6.3, 1.4, 5.4, -4.6], mist: [0x6aa4d8, 0.4], air: 'flies', amb: 'moonwood' },
  // Tirisfal: a crypt and its graves in a green murk.
  deathless: { sky: ['#0c2422', '#2c5442'], hemi: [0x78b4a0, 0x344028, 1.45], key: [0xd8f0dc, 1.6, 2.2, 3, 5], sun: [0xa8ecc8, 4.8, -3.4, 5.2, -5], mist: [0x86b89c, 0.6], air: 'ash', amb: 'haunted' },
  // A crag over Durotar under a burning sky.
  orc: { sky: ['#4c1c2c', '#d87838'], hemi: [0xd08078, 0x8a4020, 1.25], key: [0xffdcc0, 2, 2.4, 3.2, 5], sun: [0xff8438, 7.5, -4.8, 3.6, -5.6], mist: [0xffa060, 0.22], air: 'embers', fires: [[-1.02, 0.1, -1.72, 0.22]], amb: 'canyons' },
  // The Echo Isles at sundown.
  troll: { sky: ['#24526c', '#e8a464'], hemi: [0x84bcc8, 0x9a6c3c, 1.25], key: [0xffe8d0, 2, -2.4, 3.2, 5], sun: [0xffa050, 7.2, 4.4, 3.8, -5.8], mist: [0xffd8a4, 0.25], air: 'flies', fires: [[1.2, 1.62, -2.2, 0.3], [-2, 1.62, -5.4, 0.3]], amb: 'cove' },
  // Mulgore at the day's end, gold grass and red bluffs.
  tauren: { sky: ['#34408c', '#e4a478'], hemi: [0x98a4e0, 0xa87430, 1.25], key: [0xffe8d0, 2, 2.4, 3.4, 5], sun: [0xffb060, 7.2, -4.8, 4, -5.4], mist: [0xffd8a0, 0.2], air: 'seeds', fires: [[0.95, 0.3, -7.15, 0.55]], amb: 'plains' },
  // Azuremyst by the Exodar's wreck.
  draenei: { sky: ['#181c5c', '#8c609c'], hemi: [0x8478dc, 0x3c3a64, 1.5], key: [0xdcd4ff, 1.8, 2.2, 3.2, 5], sun: [0xe0b0ff, 5.7, -4, 4.8, -5], mist: [0xb48ce0, 0.4], air: 'sparks', amb: 'moonwood' },
  // Silvermoon at dusk, rose clouds over white and gold.
  bloodelf: { sky: ['#7c4078', '#e8b08c'], hemi: [0xe0a0c4, 0xb07458, 1.3], key: [0xffeade, 2, -2.4, 3.4, 5], sun: [0xffb478, 6.3, 4.6, 4.2, -5.6], mist: [0xffd4c8, 0.1], air: 'petals', amb: 'plains' },
};

/** What drifts on the air: how many, how big (m), how it goes (m a second: across, up), how far it sways, its colours, whether it
 *  glows, whether it's a leaf or a petal turning over, and whether it blinks. */
const AIR = {
  dust: { n: 60, size: 0.022, go: [0.05, 0.05], sway: 0.25, colour: [0xffdca0, 0xfff0d0], glow: true },
  snow: { n: 170, size: 0.032, go: [-0.12, -0.5], sway: 0.2, colour: [0xffffff, 0xdce8ff] },
  flies: { n: 34, size: 0.036, go: [0, 0.02], sway: 0.7, colour: [0xd8ff80, 0xa0ffd0], glow: true, blink: true },
  ash: { n: 80, size: 0.024, go: [0.1, -0.16], sway: 0.35, colour: [0xa8b8a0, 0x788478] },
  embers: { n: 80, size: 0.022, go: [0.3, 0.42], sway: 0.35, colour: [0xff8020, 0xffc050], glow: true, blink: true },
  seeds: { n: 60, size: 0.026, go: [0.4, 0.03], sway: 0.35, colour: [0xffe8a8, 0xffc870], glow: true },
  sparks: { n: 60, size: 0.028, go: [0.02, 0.16], sway: 0.3, colour: [0xff90e8, 0xa8a0ff], glow: true, blink: true },
  petals: { n: 46, size: 0.05, go: [0.28, -0.22], sway: 0.5, colour: [0xf07890, 0xf0b850], leaf: true },
} satisfies Record<string, { n: number; size: number; go: [number, number]; sway: number; colour: [number, number]; glow?: boolean; leaf?: boolean; blink?: boolean }>;

/** How the stage is seen (m, radians, seconds). `eye`, `wide` and `up` are the camera the pictures were filmed with (CAM in
 *  scripts/dais/kit.py): how high it stands and how far back, and what of the plane the character stands on they hold. */
const STAGE = { eye: [1.55, 8.2], wide: [-2.45, 2.45], up: [-1.7, 4.4], show: 2.52, tall: 2.9, foot: 0.3, pet: [-0.62, -0.75] as const, companion: [0.66, 0.1] as const, turn: 0.42, turnTwo: -0.6, /** close to: how many of their heights across and down, and how far over the neck its middle is */ head: [0.62, 0.5, 0.09] as const, zoom: 0.45, perPx: 0.014, slow: 0.04, fade: 0.28 };

const at = (race: RaceId, map = '') => asset(`dais/${race}${map}.webp`);
/** Fetch a race's picture ahead of its being looked at. */
export function stageAhead(races: Iterable<RaceId>) { for (const r of new Set(races)) for (const m of ['', '-map']) new Image().src = at(r, m); }

const NOISE = `float hh(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float nn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hh(i), hh(i + vec2(1.0, 0.0)), f.x), mix(hh(i + vec2(0.0, 1.0)), hh(i + vec2(1.0, 1.0)), f.x), f.y); }`;
const BACK_VERT = 'uniform vec4 uBox; varying vec2 vP; varying vec2 vS; void main() { vS = position.xy * 0.5 + 0.5; vP = mix(uBox.xy, uBox.zw, vS); gl_Position = vec4(position.xy, 1.0, 1.0); }';
const BACK_FRAG = `uniform sampler2D uPic, uMap; uniform float uT, uFoot, uShown; uniform vec4 uMist; uniform vec3 uTop, uLow; varying vec2 vP; varying vec2 vS;
${NOISE}
void main() {
  // (Past its sides on a wide screen the picture folds back, out of focus and into the dark.)
  vec2 p = vP; float past = max(0.0, abs(p.x - 0.5) - 0.5); p.x = 1.0 - abs(1.0 - abs(p.x)); p.y = 1.0 - abs(1.0 - abs(p.y));
  vec3 m = texture2D(uMap, p).rgb; float sway = max(0.0, m.b - 0.56) * 2.27, wet = max(0.0, 0.44 - m.b) * 2.27;
  vec2 q = p;
  q.x += sin(uT * 1.1 + p.x * 23.0 + p.y * 17.0) * (0.6 + 0.4 * sin(uT * 0.37 + p.x * 5.0)) * 0.0016 * sway + sin(uT * 0.23) * 0.0022 * m.r;
  q.y += sin(uT * 1.7 + p.y * 140.0 + nn(vec2(p.x * 30.0, uT * 0.4)) * 6.0) * 0.0016 * wet;
  vec3 c = texture2D(uPic, q, min(6.5, past * 60.0)).rgb;
  float flick = 0.94 + 0.06 * sin(uT * 7.3) * sin(uT * 4.1 + p.x * 9.0) + 0.05 * sin(uT * 1.9 + p.x * 14.0);
  c *= mix(1.0, flick, min(1.0, m.g * 1.3));
  c += c * wet * 0.16 * smoothstep(0.5, 0.95, nn(vec2(p.x * 60.0, p.y * 150.0 - uT * 0.4)));
  float fog = nn(vec2(p.x * 3.2 - uT * 0.045, p.y * 9.0 + uT * 0.02)) * 0.65 + nn(vec2(p.x * 7.0 - uT * 0.09, p.y * 19.0)) * 0.35;
  c = mix(c, uMist.rgb, uMist.a * smoothstep(0.38, 0.85, fog) * smoothstep(0.02, 0.3, m.r) * smoothstep(0.62, 0.36, p.y));
  // Darker behind the buttons and at the very top.
  c *= mix(0.22, 1.0, smoothstep(0.1, 0.85, vS.y / max(uFoot, 0.01))) * (1.0 - 0.3 * smoothstep(0.9, 1.0, vS.y)) * exp(-past * 3.0);
  gl_FragColor = vec4(mix(mix(uLow, uTop, smoothstep(uFoot, 1.0, vS.y)) * smoothstep(0.0, uFoot, vS.y), c, uShown), 1.0);
}`;
const AIR_VERT = `uniform float uT, uPx, uSize, uSway; uniform vec2 uGo; attribute vec4 aSeed; varying float vA; varying vec2 vR;
void main() {
  vec3 p = vec3((aSeed.x - 0.5) * 5.0, aSeed.y * 5.0 - 1.2, mix(-4.5, 1.8, aSeed.z)); float k = 0.6 + aSeed.w * 0.8;
  p.x = mod(p.x + uGo.x * uT * k + 2.5, 5.0) - 2.5; p.y = mod(p.y + uGo.y * uT * k + 1.2, 5.0) - 1.2;
  p.x += sin(uT * (0.5 + aSeed.w * 0.7) + aSeed.x * 40.0) * uSway; p.y += sin(uT * (0.4 + aSeed.z * 0.6) + aSeed.y * 40.0) * uSway * 0.4;
  p.z += cos(uT * 0.4 + aSeed.w * 40.0) * uSway * 0.6;
  vec4 v = viewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * v; gl_PointSize = uPx * uSize * k / -v.z;
  vA = smoothstep(-1.2, -0.7, p.y) * smoothstep(3.8, 3.0, p.y) * smoothstep(2.5, 2.1, abs(p.x)); vR = vec2(aSeed.w * 6.3 + uT * (0.8 + aSeed.x), aSeed.w);
}`;
const AIR_FRAG = `uniform vec3 uA, uB; uniform float uT, uGlow, uLeaf, uBlink; varying float vA; varying vec2 vR;
void main() {
  vec2 p = gl_PointCoord * 2.0 - 1.0; float a;
  if (uLeaf > 0.5) { float s = sin(vR.x), c = cos(vR.x); p = vec2(p.x * c - p.y * s, p.x * s + p.y * c); p.y /= 0.25 + 0.75 * abs(sin(vR.x * 1.3)); a = smoothstep(1.0, 0.7, abs(p.y) * 2.2 + p.x * p.x); }
  else { float d = length(p); a = uGlow > 0.5 ? pow(max(0.0, 1.0 - d), 2.2) + smoothstep(0.35, 0.1, d) * 0.7 : smoothstep(1.0, 0.25, d) * 0.85; }
  a *= vA * mix(1.0, 0.25 + 0.75 * max(0.0, sin(uT * (0.7 + vR.y) + vR.y * 60.0)), uBlink); if (a < 0.01) discard;
  gl_FragColor = vec4(mix(uA, uB, vR.y) * a, uGlow > 0.5 ? 0.0 : a);
}`;
// The class's ring of light round their feet: a fine line, brighter where two glints go round it, in its own soft glow.
const RING_FRAG = `uniform vec3 uC; uniform float uT; varying vec2 vUv;
void main() { vec2 p = vUv * 2.0 - 1.0; float r = length(p) * 1.12, a = atan(p.y, p.x), d = abs(r - 0.8);
  float glint = pow(0.5 + 0.5 * cos(a * 2.0 - uT * 0.5), 10.0), k = smoothstep(0.02, 0.006, d) * (0.75 + glint * 0.9) + exp(-d * 16.0) * (0.3 + glint * 0.25) + smoothstep(0.8, 0.1, r) * 0.05;
  gl_FragColor = vec4(uC * k * (0.88 + 0.12 * sin(uT * 1.4)) * smoothstep(1.12, 0.95, r), 0.0); }`;
const ADD = { transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor } as const;
/** A colour as the screen has it (these shaders write straight to it). */
const shown = (hex: number) => new THREE.Color().setHex(hex, THREE.LinearSRGBColorSpace);

export class CharStage {
  private renderer: THREE.WebGLRenderer;
  private scene = new THREE.Scene();
  private camera = new THREE.PerspectiveCamera(30, 1, 0.1, 60);
  private fig: Figure | null = null;
  private old: Figure | null = null;
  private fadeT = 0;
  private hemi = new THREE.HemisphereLight();
  private key = new THREE.DirectionalLight();
  private sun = new THREE.DirectionalLight();
  private glow = new THREE.PointLight(0xffffff, 1.1, 2.6, 1.6);
  private back: THREE.ShaderMaterial;
  private ring: THREE.ShaderMaterial;
  private air: THREE.ShaderMaterial;
  private motes: THREE.Points;
  private shade: THREE.ShadowMaterial;
  private fires = new THREE.Group();
  private torches: { light: THREE.PointLight; phase: number }[] = [];
  private race: RaceId | null = null;
  private seen = 0;
  private raf = 0;
  private last = performance.now();
  private spin = 0;
  private dragging = false;
  private turn = STAGE.turn;
  private near = 0; private nearer = 0; private size: { w: number; h: number; foot: number; top: number } | null = null;
  private gone = false;
  /** Each figure's pet at their side (the Hunter's beast, the Warlock's demon), standing in their root so it turns and fades with them. */
  private pets = new Map<Figure, Figure>(); private companions = new Map<Figure, { fig: Figure; after: () => void }>();

  /** `canvas` fills the screen; the character stands in the part of it that `box` (its parent) covers, `under` pixels left below for the name. */
  constructor(private canvas: HTMLCanvasElement, private under = 62, private box = canvas.parentElement ?? canvas) {
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true }); quickShaders(this.renderer);
    this.renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.1;
    this.renderer.shadowMap.enabled = true; this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    // The picture, behind everything.
    this.back = new THREE.ShaderMaterial({ vertexShader: BACK_VERT, fragmentShader: BACK_FRAG, depthTest: false, depthWrite: false, uniforms: {
      uPic: { value: null }, uMap: { value: null }, uT: U.time, uBox: { value: new THREE.Vector4(0, 0, 1, 1) }, uFoot: { value: 0.2 }, uShown: { value: 0 }, uMist: { value: new THREE.Vector4() }, uTop: { value: new THREE.Color() }, uLow: { value: new THREE.Color() } } });
    const back = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.back); back.frustumCulled = false; back.renderOrder = -10; this.scene.add(back);
    // The light on the character: the sky's, a soft one from the front, the sun behind them, and the ring's.
    this.glow.position.set(0, 0.3, 0.35);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(1024, 1024); this.sun.shadow.radius = 5; this.sun.shadow.bias = -0.002; this.sun.shadow.normalBias = 0.02;
    Object.assign(this.sun.shadow.camera, { left: -2.2, right: 2.2, top: 2.6, bottom: -2.2, near: 1, far: 16 });
    this.scene.add(this.hemi, this.key, this.sun, this.glow);
    // Their shadow falls on the dais, down its steps and over the ground, none of which is drawn here (the picture has them).
    this.shade = new THREE.ShadowMaterial({ opacity: 0.5 });
    const falls = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [1.07, 0], [1.08, -0.2], [1.42, -0.2], [1.43, -0.42], [6, -0.42]].map(([x, y]) => new THREE.Vector2(x, y)), 48), this.shade);
    this.shade.side = THREE.DoubleSide; falls.receiveShadow = true; falls.renderOrder = -9; this.scene.add(falls);
    const dark = document.createElement('canvas'); dark.width = dark.height = 64;
    const g2 = dark.getContext('2d')!, gr = g2.createRadialGradient(32, 32, 2, 32, 32, 32); gr.addColorStop(0, '#000c'); gr.addColorStop(0.45, '#0006'); gr.addColorStop(1, '#0000'); g2.fillStyle = gr; g2.fillRect(0, 0, 64, 64);
    const foot = new THREE.Mesh(new THREE.PlaneGeometry(1.15, 0.95), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(dark), transparent: true, depthWrite: false }));
    foot.rotation.x = -Math.PI / 2; foot.position.y = 0.012; foot.renderOrder = -8; this.scene.add(foot);
    this.ring = new THREE.ShaderMaterial({ vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }', fragmentShader: RING_FRAG, uniforms: { uC: { value: new THREE.Color(1, 1, 1) }, uT: U.time }, ...ADD });
    const ring = new THREE.Mesh(new THREE.PlaneGeometry(2.24, 2.24), this.ring); ring.rotation.x = -Math.PI / 2; ring.position.y = 0.016; ring.renderOrder = -7; this.scene.add(ring);
    // What drifts on the air, moved by its shader.
    const most = Math.max(...Object.values(AIR).map(a => a.n)), g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(most * 3), 3)); g.setAttribute('aSeed', new THREE.BufferAttribute(Float32Array.from({ length: most * 4 }, () => Math.random()), 4));
    this.air = new THREE.ShaderMaterial({ vertexShader: AIR_VERT, fragmentShader: AIR_FRAG, ...ADD, uniforms: { uT: U.time, uPx: { value: 1 }, uSize: { value: 0.03 }, uSway: { value: 0 }, uGo: { value: new THREE.Vector2() },
      uA: { value: shown(0xffffff) }, uB: { value: shown(0xffffff) }, uGlow: { value: 0 }, uLeaf: { value: 0 }, uBlink: { value: 0 } } });
    this.motes = new THREE.Points(g, this.air); this.motes.frustumCulled = false; this.motes.renderOrder = 5;
    this.scene.add(this.motes, this.fires);
    this.fit();
    // Swipe left or right to spin them round; they carry on a little after you let go, slowing to a stop.
    canvas.style.touchAction = 'none';
    let lastX = 0;
    canvas.addEventListener('pointerdown', e => { this.dragging = true; lastX = e.clientX; this.spin = 0; canvas.setPointerCapture(e.pointerId); });
    canvas.addEventListener('pointermove', e => {
      if (!this.dragging) return;
      const dx = e.clientX - lastX; lastX = e.clientX;
      this.turn += dx * STAGE.perPx; this.spin = dx * STAGE.perPx * 60;
    });
    const up = () => { this.dragging = false; };
    canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
    addEventListener('resize', this.fit);
    this.tick();
  }

  /** Seen close to, their head filling what's above the buttons (`on`), or whole: the same camera, so the picture behind goes with them. */
  close(on: boolean) { this.nearer = on ? 1 : 0; }
  get closer() { return this.nearer === 1; }
  private fit = () => {
    const w = this.canvas.clientWidth || 300, h = this.canvas.clientHeight || 400, all = this.canvas.getBoundingClientRect(), b = this.box.getBoundingClientRect();
    this.renderer.setSize(w, h, false);
    // Their feet stand above the name, with the dais's front in view under them; the tallest just fit between there and the
    // top, so the smaller races stand smaller. `px`: how many pixels a metre is, where they stand.
    this.size = { w, h, foot: b.bottom - all.top - this.under, top: Math.max(0, b.top - all.top) + 34 }; this.frame();
  };
  /** How tall whoever's seen close to is, and how high their head: one height, not where it is as they breathe, so what's behind them keeps still. */
  private aim = { tall: 2, up: 1.4 }; private want = this.aim; private readonly heads = new Map<ModelKey, { tall: number; up: number }>();
  private headOf(f: Figure) {
    let h = this.heads.get(f.key); if (!h) { f.root.updateMatrixWorld(true); this.heads.set(f.key, h = { tall: f.tall, up: f.body.getObjectByName('head')?.getWorldPosition(new THREE.Vector3()).y ?? f.tall * 0.7 }); }
    return h;
  }
  private frame() {
    if (!this.size) return;
    const { w, h, foot, top } = this.size;
    let px = Math.min(w / STAGE.show, (foot - top) / (STAGE.tall + STAGE.foot)); let y = foot - STAGE.foot * px;
    if (this.near > 0 && this.fig) { // (their head in the middle of it)
      const e = this.near * this.near * (3 - 2 * this.near), { tall, up } = this.aim, to = Math.min(w / (tall * STAGE.head[0]), (foot - top) / (tall * STAGE.head[1]));
      const was = px; px = was * (to / was) ** e; y += ((foot + top) / 2 + (up + tall * STAGE.head[2]) * px - y) * e;
    }
    const [eye, back] = STAGE.eye, near = this.camera.near, k = near / back, left = -w / 2 / px, up = y / px, down = (y - h) / px;
    this.camera.position.set(0, eye, back); this.camera.rotation.set(0, 0, 0); this.camera.updateMatrixWorld();
    this.camera.projectionMatrix.makePerspective(left * k, -left * k, (up - eye) * k, (down - eye) * k, near, this.camera.far);
    this.camera.projectionMatrixInverse.copy(this.camera.projectionMatrix).invert();
    const share = (v: number, [a, z]: number[]) => (v - a) / (z - a);
    this.back.uniforms.uBox.value.set(share(left, STAGE.wide), share(down, STAGE.up), share(-left, STAGE.wide), share(up, STAGE.up));
    this.back.uniforms.uFoot.value = 1 - (foot + 8) / h;
    this.air.uniforms.uPx.value = px * back * this.renderer.getPixelRatio();
  }

  /** A race's homeland (its picture fetched the first time it's wanted, and faded in). */
  setRace(race: RaceId) {
    if (race === this.race) return;
    this.race = race;
    const sc = RACE_SCENE[race], u = this.back.uniforms, a: typeof AIR[keyof typeof AIR] & { glow?: boolean; leaf?: boolean; blink?: boolean } = AIR[sc.air];
    this.hemi.color.setHex(sc.hemi[0]); this.hemi.groundColor.setHex(sc.hemi[1]); this.hemi.intensity = sc.hemi[2];
    for (const [l, [colour, power, x, y, z]] of [[this.key, sc.key], [this.sun, sc.sun]] as const) { l.color.setHex(colour); l.intensity = power; l.position.set(x, y, z); }
    this.shade.color.setHex(sc.hemi[1]).multiplyScalar(0.12);
    const m = shown(sc.mist[0]); u.uMist.value.set(m.r, m.g, m.b, sc.mist[1]);
    const raw = (css: string) => shown(parseInt(css.slice(1), 16)); u.uTop.value = raw(sc.sky[0]); u.uLow.value = raw(sc.sky[1]);
    this.motes.geometry.setDrawRange(0, a.n);
    const v = this.air.uniforms; v.uSize.value = a.size * 2; v.uSway.value = a.sway; v.uGo.value.set(...a.go); v.uA.value = shown(a.colour[0]); v.uB.value = shown(a.colour[1]); v.uGlow.value = a.glow ? 1 : 0; v.uLeaf.value = a.leaf ? 1 : 0; v.uBlink.value = a.blink ? 1 : 0;
    // Its flames (as the zones' torches burn: fires.ts), each with its light.
    this.fires.clear(); this.torches = [];
    if (sc.fires) {
      this.fires.add(...fireMeshes(sc.fires.map(([x, y, z, size]) => ({ x, y: y - heightAt(x, z), z, size, colour: 0xff9034, flame: true })), [], new THREE.Texture()));
      for (const [x, y, z, size] of sc.fires) { const light = new THREE.PointLight(0xff8a30, 1, 4.5, 1.4); light.position.set(x, y + size, z + 0.3); this.torches.push({ light, phase: x * 1.7 }); this.fires.add(light); }
    }
    u.uShown.value = this.seen = 0; u.uPic.value?.dispose(); u.uMap.value?.dispose(); u.uPic.value = u.uMap.value = null;
    const load = (map = '') => new THREE.TextureLoader().loadAsync(at(race, map)).then(t => { t.colorSpace = THREE.NoColorSpace; t.minFilter = THREE.LinearMipmapLinearFilter; return t; });
    void Promise.all([load(), load('-map')]).then(([pic, map]) => {
      if (this.gone || this.race !== race) { pic.dispose(); map.dispose(); return; }
      u.uPic.value = pic; u.uMap.value = map; this.seen = 0.001;
    }).catch(() => { /* (offline and never fetched: they stand before the plain sky) */ });
  }

  /** Put a character on the dais (the last one fades out as they fade in), with their class's colour on the ring, and
   *  their pet, if they have one out, beside them (once its model is in). */
  show(key: ModelKey, worn: Partial<Record<GearSlot, Item>>, style: Style, colour: string, race: RaceId, cls?: ClassId, pet?: { model: ModelKey; height: number; idle: string }, companion?: CompanionId, look?: Look) {
    const f = groom(makeFigure(key), look), turn = ++this.asked, coming = f.body.getObjectByName('Face')?.userData.coming as Promise<unknown> | undefined;
    // (A face still being fetched is waited for, a moment at most, the last one standing there till then.)
    if (coming && this.fig) { void Promise.race([coming.catch(() => {}), new Promise(done => setTimeout(done, 1500))]).then(() => { if (!this.gone && this.asked === turn) this.put(f, worn, style, colour, race, cls, pet, companion, look); }); return; }
    this.put(f, worn, style, colour, race, cls, pet, companion, look);
  }
  private asked = 0;
  private put(f: Figure, worn: Partial<Record<GearSlot, Item>>, style: Style, colour: string, race: RaceId, cls?: ClassId, pet?: { model: ModelKey; height: number; idle: string }, companion?: CompanionId, look?: Look) {
    if (this.old) { this.scene.remove(this.old.root); this.pets.delete(this.old); this.companions.delete(this.old); this.old = null; }
    const was = this.fig, clip = was?.current?.getClip().name;
    if (was?.key === f.key && look) { this.scene.remove(was.root); this.pets.delete(was); this.companions.delete(was); this.fig = null; } // (the same one with another look: swapped at once)
    this.old = this.fig;
    f.redressed = () => { if (!this.gone && this.fig === f) this.setOpacity(f, this.fadeT / STAGE.fade); };
    dress(f, worn, style, cls);
    if (!this.old && style === 'two') this.turn = STAGE.turnTwo; // (faced so that what they hold is in view)
    f.root.rotation.y = this.turn;
    loop(f, style === 'two' && f.actions['2H_Melee_Idle'] ? '2H_Melee_Idle' : f.actions.Idle_Combat ? 'Idle_Combat' : 'Idle', 0); // (a two-hander held ready, as in the world: not through the dais)
    const grip = new Grip(f.body); this.grips.set(f, grip); f.mixer.update(0); this.want = this.headOf(f); if (!was || !this.near) this.aim = this.want;
    if (was && f.current && f.current.getClip().name === clip) { f.current.time = was.current!.time; const held = this.grips.get(was); if (held) grip.as(held); f.mixer.update(0); } // (breathing on from where the last one was: from the start of it, they jolted at every choice)
    this.scene.add(f.root);
    this.fig = f; this.fadeT = this.old ? 0 : STAGE.fade;
    this.setOpacity(f, this.old ? 0 : 1);
    if (pet) void request([pet.model]).then(() => {
      if (this.gone || this.fig !== f) return;
      const p = makeFigure(pet.model, pet.height);
      p.root.position.set(STAGE.pet[0], 0, STAGE.pet[1]);
      loop(p, p.actions[pet.idle] ? pet.idle : Object.keys(p.actions)[0], 0);
      f.root.add(p.root); this.pets.set(f, p);
      this.setOpacity(f, this.fadeT / STAGE.fade);
    }).catch(() => { /* (its model missing: they stand alone) */ });
    // (Their companion at the other side.)
    if (companion) void request([COMPANION_LOOK[companion].model]).then(() => {
      if (this.gone || this.fig !== f) return;
      const L = COMPANION_LOOK[companion], { fig: c, after } = companionFigure(companion);
      c.root.position.set(STAGE.companion[0], L.up ?? 0, STAGE.companion[1]);
      loop(c, L.idle, 0);
      f.root.add(c.root); this.companions.set(f, { fig: c, after });
      this.setOpacity(f, this.fadeT / STAGE.fade);
    }).catch(() => { /* (as the pet's) */ });
    this.glow.color.set(colour); this.ring.uniforms.uC.value.setHex(this.glow.color.getHex(), THREE.LinearSRGBColorSpace);
    this.setRace(race);
  }

  private setOpacity(f: Figure, a: number) {
    f.root.traverse(o => {
      const m = o as THREE.Mesh;
      if (!m.isMesh) return;
      if (!m.userData.shell) m.castShadow = true;
      for (const mat of Array.isArray(m.material) ? m.material : [m.material]) {
        mat.userData.baseOpacity ??= mat.opacity; mat.userData.baseTransparent ??= mat.transparent;
        mat.transparent = a < 1 || mat.userData.baseTransparent; mat.opacity = mat.userData.baseOpacity * a;
      }
    });
  }

  private readonly grips = new WeakMap<Figure, Grip>(); // (a two-handed weapon in both hands)
  private tick = () => {
    const now = performance.now(), dt = Math.min(0.05, (now - this.last) / 1000); this.last = now;
    if (!this.dragging && Math.abs(this.spin) > 0.01) { this.turn += this.spin * dt; this.spin *= Math.pow(STAGE.slow, dt); }
    if (this.aim !== this.want) { // (from one figure's height to another's, man to woman)
      const k = 1 - Math.exp(-dt * 9), { tall, up } = this.aim, to = this.want; this.aim = Math.abs(to.up - up) + Math.abs(to.tall - tall) < 0.002 ? to : { tall: tall + (to.tall - tall) * k, up: up + (to.up - up) * k };
      if (this.near) this.frame();
    }
    if (this.near !== this.nearer) { const d = dt / STAGE.zoom; this.near = this.near < this.nearer ? Math.min(1, this.near + d) : Math.max(0, this.near - d); this.frame(); }
    if (this.fadeT < STAGE.fade) {
      this.fadeT = Math.min(STAGE.fade, this.fadeT + dt);
      const k = this.fadeT / STAGE.fade;
      if (this.fig) this.setOpacity(this.fig, k);
      if (this.old) { this.setOpacity(this.old, 1 - k); if (k >= 1) { this.scene.remove(this.old.root); this.pets.delete(this.old); this.companions.delete(this.old); this.old = null; } }
    }
    for (const f of [this.fig, this.old]) if (f) { f.root.rotation.y = this.turn; const g = this.grips.get(f) ?? new Grip(f.body); this.grips.set(f, g); g.before(); f.mixer.update(dt); g.after(f.current?.getClip().name === '2H_Melee_Idle', dt); this.pets.get(f)?.mixer.update(dt); const c = this.companions.get(f); c?.fig.mixer.update(dt); c?.after(); }
    U.time.value = now / 1000;
    if (this.seen > 0 && this.seen < 1) { this.seen = Math.min(1, this.seen + dt / 0.35); this.back.uniforms.uShown.value = this.seen; }
    for (const t of this.torches) t.light.intensity = 2.6 * (0.85 + Math.sin(now / 90 + t.phase) * 0.08 + Math.sin(now / 37 + t.phase * 3) * 0.06);
    this.renderer.render(this.scene, this.camera);
    this.raf = requestAnimationFrame(this.tick);
  };

  dispose() {
    this.gone = true;
    cancelAnimationFrame(this.raf);
    removeEventListener('resize', this.fit);
    this.back.uniforms.uPic.value?.dispose(); this.back.uniforms.uMap.value?.dispose();
    this.renderer.dispose();
    this.renderer.forceContextLoss();
  }
}
