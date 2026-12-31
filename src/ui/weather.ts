// Weather that comes and goes (Steve, 2026-12-27: "Do all"), only for the eye and ear: rain, snow and blowing sand, each only where WoW has it (Steve, 2026-12-28: "Take a look at which
// zones get which weather in real wow"; docs/environment.md, Weather), and between times the shadows of clouds going over (light.ts draws them). It eases in and out, and nothing in the game goes by it. Two draws while it's on, none when it isn't.
import * as THREE from 'three';
import { isRift, type ZoneId } from '../engine/maps';
import { outdoors } from '../engine/outdoors';
import { sceneKind, zoneKind, type Scene } from '../engine/world';
import { setWeatherSound, thunder } from './audio';
import { GFX, OUT, U } from './gfx';
import { DAYLIGHT, setSky } from './light';
import { wavesTex } from './water';

export type Kind = 'rain' | 'snow' | 'sand' | 'blood' | 'arcane' | 'lightning';
/** `spell`, `clear`: how long it lasts and how long between (s); `ease`: how long it takes to come on or go; `door`: and as you go in or out under a roof; `under`: how often you come to a place with it on already. */
const TIMES = { spell: [80, 170], clear: [150, 330], ease: 14, door: 1.2, under: 0.3, bolt: [14, 34] } as const;
/** How the clouds' shadows go: how fast (m/s, x and z) and how dark. */
const CLOUDS = { drift: [1.5, 0.55], dark: 0.3, over: 520 } as const;
/** How each looks: `light` what it does to the light, `veil` how thick what blows along the ground is, `bed` its sound and how loud; `bolts`: lightning and its thunder, there all the time. */
const LOOK: Record<Kind, { light: readonly number[]; veil: number; veilColour: number; n: number; flake: number; vel: [number, number, number]; size: [number, number]; high: number; colour: number; alpha: number; bed: 'rain' | 'gale' | null; loud: number; bolts?: true }> = {
  rain: { light: [0.7, 0.77, 0.87], veil: 0, veilColour: 0, n: 1, flake: 0, vel: [2.2, -17, 1], size: [0.032, 0.7], high: 13, colour: 0xd4e4f0, alpha: 0.6, bed: 'rain', loud: 0.8 },
  snow: { light: [0.88, 0.94, 1], veil: 0.42, veilColour: 0xe6eef6, n: 1, flake: 1, vel: [6.5, -2.6, 2.2], size: [0.085, 0.085], high: 9, colour: 0xffffff, alpha: 0.85, bed: 'gale', loud: 0.85 },
  sand: { light: [0.98, 0.88, 0.72], veil: 0.5, veilColour: 0xd8b078, n: 0.8, flake: 0, vel: [13, -0.5, 4], size: [0.035, 1], high: 3.6, colour: 0xffeec8, alpha: 0.6, bed: 'gale', loud: 0.8 },
  blood: { light: [0.86, 0.68, 0.68], veil: 0, veilColour: 0, n: 1, flake: 0, vel: [2.2, -17, 1], size: [0.036, 0.7], high: 13, colour: 0xc02020, alpha: 0.7, bed: 'rain', loud: 0.7 },
  arcane: { light: [0.92, 0.86, 1.06], veil: 0, veilColour: 0, n: 0.3, flake: 0, vel: [4, -9, 1.5], size: [0.06, 0.55], high: 12, colour: 0xc890ff, alpha: 0.85, bed: null, loud: 0 },
  lightning: { light: [1, 1, 1], veil: 0, veilColour: 0, n: 0, flake: 0, vel: [0, -1, 0], size: [0, 0], high: 1, colour: 0, alpha: 0, bed: null, loud: 0, bolts: true },
};
/** What each place under the sky has, as WoW has it there (its list: docs/environment.md, Weather); null, none. A new zone, city or open-air dungeon needs its row (weather.test.ts). */
export const WEATHER: Partial<Record<Scene, Kind | null>> = {
  // The old world: rain, snow, sand, and those with none.
  plains: 'rain', westfall: 'rain', redridge: 'rain', haunted: 'rain', deadwind: 'rain', lochmodan: 'rain', wetlands: 'rain', arathi: 'rain', hillsbrad: 'rain', hinterlands: 'rain', silverpine: 'rain', tirisfal: 'rain', epl: 'rain', jungle: 'rain', teldrassil: 'rain', darkshore: 'rain', moonwood: 'rain', cove: 'rain', durotar: 'rain', mulgore: 'rain', desolace: 'rain', forest: 'rain', dustwallow: 'rain', crater: 'rain',
  dunmorogh: 'snow', alterac: 'snow', snow: 'snow', badlands: 'sand', desert: 'sand', silithus: 'sand', blastedlands: 'lightning', enclave: 'blood', azuremyst: 'arcane',
  canyons: null, barrens: null, thousandneedles: null, felwood: null, moonglade: null, plague: null, searinggorge: null, peaks: null, swamp: null, eversong: null, ghostlands: null, bloodmyst: null,
  // Outland and Northrend.
  zangarmarsh: 'rain', netherstorm: 'arcane', hellfire: null, terokkar: null, nagrand: null, bladesedge: null, shadowmoon: null,
  sholazar: 'rain', dragonblight: 'snow', stormpeaks: 'snow', borean: null, howlingfjord: null, grizzly: null, zuldrak: null, icecrown: null, crystalsong: null, wintergrasp: null,
  // The cities: Orgrimmar has Durotar's, Stormwind (`town`, `kingsreach`) rain (Steve, 2026-12-28: "Have rain in stormwind").
  town: 'rain', kingsreach: 'rain', darnassus: 'rain', thunderbluff: 'rain', ironforge: null, undercity: null, exodar: null, silvermoon: null, shattrath: null, dalaran: null,
  // Dungeons, wherever in them you're under the sky (outdoors.ts).
  scarletgraveyard: 'rain', scarletlibrary: 'rain', scarletcathedral: 'rain', stratholmeliving: 'rain', stratholmedead: 'rain', zulgurub: 'rain', ahnruins: 'sand', ahntemple: 'sand',
  razorfenkraul: null, razorfendowns: null, zulfarak: null, diremauleast: null, diremaulwest: null, diremaulnorth: null, ramparts: null, oldhillsbrad: null, blackmorass: null, zulaman: null, sunwell: null, hyjalsummit: null, oculus: null, culling: null, trialchampion: null, pitofsaron: null, eyeofeternity: null, rubysanctum: null,
};
const SUNLESS = new Set(['ironforge', 'undercity', 'exodar', 'netherstorm', 'shadowmoon']);
/** The weather a place has: null if it has none. */
export const weatherOf = (seed: number): Kind | null => WEATHER[sceneKind(seed)] ?? null;

const FALLING = 560, SPLASHES = 200, BOX = [32, 42] as const;
const between = ([a, b]: readonly [number, number]) => a + Math.random() * (b - a);
const BLEND = { transparent: true, depthWrite: false, side: THREE.DoubleSide } as const;
const HASH = 'float wH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }\n';

export class Weather {
  /** How much of it there is (0 to 1), and which. */
  amount = 0; kind: Kind | null = null;
  /** How far out from under a roof you are (1: in the open), and when that's next asked, in a dungeon. */
  private open = 1; private under = false; private roofs = false; private ask = 0;
  private seed = -1; private on = false; private left = 0; private sunless = false; private bolt = 0; private flash = 0; private strikes: { t: number; k: number }[] = []; private drift = Math.random() * 400; private rumble: { t: number; vol: number }[] = [];
  private u = { uT: U.time, uOut: OUT, uAt: { value: new THREE.Vector2() }, uN: { value: 0 }, uFlake: { value: 0 }, uVel: { value: new THREE.Vector3() }, uSize: { value: new THREE.Vector2() }, uHigh: { value: 10 }, uTint: { value: new THREE.Color() }, uAlpha: { value: 0 }, uDay: DAYLIGHT };
  private v = { uT: U.time, uOut: OUT, uAt: this.u.uAt, uAlpha: { value: 0 }, uTint: { value: new THREE.Color() }, uDay: DAYLIGHT, tWaves: { value: null as THREE.Texture | null } };
  private falling: THREE.Mesh; private splashes: THREE.Mesh; private veil: THREE.Mesh;

  constructor(scene: THREE.Scene) {
    const cards = (n: number) => {
      const p = new THREE.PlaneGeometry(2, 2), g = new THREE.InstancedBufferGeometry(); g.setIndex(p.index); g.setAttribute('position', p.getAttribute('position')); g.instanceCount = n;
      g.setAttribute('aSeed', new THREE.InstancedBufferAttribute(Float32Array.from({ length: n * 4 }, Math.random), 4)); return g;
    };
    const add = (g: THREE.BufferGeometry, m: THREE.ShaderMaterialParameters, order: number) => { const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ ...BLEND, ...m })); o.frustumCulled = false; o.visible = false; o.renderOrder = order; scene.add(o); return o; };
    // What falls or blows: in a box round you, wrapped as you go, so it stays put in the world.
    this.falling = add(cards(FALLING), {
      uniforms: this.u, vertexShader: `#include <common>
attribute vec4 aSeed; uniform float uT, uN, uFlake, uHigh, uOut; uniform vec2 uAt, uSize; uniform vec3 uVel; varying vec2 vQ; varying float vA;
void main() {
  vQ = position.xy; float fast = 0.85 + 0.3 * aSeed.w, t = uT * fast; vec3 box = vec3(${BOX[0]}.0 * uOut, uHigh, ${BOX[1]}.0 * uOut), p = aSeed.xyz * box + uVel * t;
  if (uFlake > 0.5) p.xz += vec2(sin(t * 1.9 + aSeed.w * 40.0), cos(t * 1.6 + aSeed.x * 40.0)) * 0.5;
  vec2 lo = uAt - vec2(box.x * 0.5, box.z * 0.66); p.xz = lo + mod(p.xz - lo, box.xz); p.y = mod(p.y, uHigh);
  vA = step(aSeed.w * 0.999, uN) * smoothstep(0.0, 0.1, p.y / uHigh) * smoothstep(1.0, 0.86, p.y / uHigh);
  vec3 way = normalize(uVel), side = normalize(cross(way, cameraPosition - p));
  vec3 out1 = uFlake > 0.5 ? (vec3(viewMatrix[0][0], viewMatrix[1][0], viewMatrix[2][0]) * position.x + vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]) * position.y) * uSize.x * (0.6 + 0.9 * aSeed.y) : side * position.x * uSize.x + way * position.y * uSize.y * (0.7 + 0.6 * aSeed.y);
  vec3 transformed = p + out1 * uOut * step(0.01, vA);
#include <project_vertex>
}`, fragmentShader: `uniform float uFlake, uAlpha; uniform vec3 uTint, uDay; varying vec2 vQ; varying float vA;
void main() { float a = uFlake > 0.5 ? smoothstep(1.0, 0.35, length(vQ)) : (1.0 - vQ.x * vQ.x) * (1.0 - vQ.y * vQ.y); gl_FragColor = vec4(uTint * (0.35 + 0.65 * uDay), a * vA * uAlpha); if (gl_FragColor.a < 0.01) discard; }`,
    }, 6);
    // Rain landing: small rings opening on the ground and on the water, each somewhere new every time.
    this.splashes = add(cards(SPLASHES), {
      uniforms: this.u, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, vertexShader: `#include <common>
attribute vec4 aSeed; uniform float uT, uN, uOut; uniform vec2 uAt; varying vec2 vQ; varying float vAge;
${HASH}void main() {
  vQ = position.xy; float t = uT * (1.5 + aSeed.w) + aSeed.z, turn = floor(t); vAge = fract(t); vec2 box = vec2(${BOX[0]}.0, ${BOX[1]}.0) * uOut, lo = uAt - box * vec2(0.5, 0.66);
  vec2 p = vec2(wH(vec2(aSeed.x, turn)), wH(vec2(aSeed.y + 3.0, turn))) * box; p = lo + mod(p - lo, box);
  vec3 transformed = vec3(p.x, 0.08, p.y) + vec3(position.x, 0.0, -position.y) * (0.08 + 0.3 * vAge) * uOut * step(aSeed.w * 0.999, uN);
#include <project_vertex>
}`, fragmentShader: `uniform vec3 uTint, uDay; varying vec2 vQ; varying float vAge;
void main() { float d = length(vQ), a = exp(-pow((d - 0.72) / 0.16, 2.0)) * (1.0 - vAge) + smoothstep(0.3, 0.0, d) * smoothstep(0.35, 0.0, vAge); gl_FragColor = vec4(uTint * (0.35 + 0.65 * uDay), a * 0.75); if (gl_FragColor.a < 0.02) discard; }`,
    }, 4);
    // What blows along the ground: long thin drifts of it, thin about you so nothing's hidden.
    this.veil = add(new THREE.PlaneGeometry(BOX[0] + 8, BOX[1] + 8, 20, 25).rotateX(-Math.PI / 2), {
      uniforms: this.v, vertexShader: `#include <common>
uniform vec2 uAt; uniform float uOut; varying vec2 vP, vD;
void main() { vec3 transformed = position * vec3(uOut, 1.0, uOut) + vec3(uAt.x, 0.7, uAt.y - 7.0 * uOut); vP = transformed.xz; vD = vP - uAt;
#include <project_vertex>
}`, fragmentShader: `uniform float uT, uAlpha; uniform vec3 uTint, uDay; uniform sampler2D tWaves; varying vec2 vP, vD;
void main() {
  vec2 w = vec2(0.955, 0.296), q = vec2(dot(vP, w), dot(vP, vec2(-w.y, w.x))); // (along the wind, and across it)
  float a = texture2D(tWaves, vec2(q.x / 34.0 - uT * 0.23, q.y / 9.0 + 0.04 * sin(q.x * 0.2 + uT))).a, b = texture2D(tWaves, vec2(q.x / 17.0 - uT * 0.5, q.y / 5.0)).a;
  float k = smoothstep(0.3, 0.62, a * 0.62 + b * 0.38) * uAlpha * (0.35 + 0.65 * smoothstep(3.0, 12.0, length(vD))); if (k < 0.01) discard;
  gl_FragColor = vec4(uTint * (0.3 + 0.7 * uDay), k);
}`,
    }, 5);
  }

  /** Another place: its weather, now and then on already. */
  private settle(seed: number) {
    this.seed = seed; this.kind = weatherOf(seed); this.roofs = isRift(zoneKind(seed) as ZoneId); this.open = 1; this.ask = 0; this.sunless = this.roofs || SUNLESS.has(sceneKind(seed)); this.on = !!this.kind && Math.random() < TIMES.under; this.amount = this.on ? 1 : 0; this.left = between(this.on ? TIMES.spell : TIMES.clear) * (0.3 + Math.random() * 0.7);
    this.bolt = between(TIMES.bolt); this.strikes = []; this.rumble = []; this.flash = 0;
    if (!this.kind) return;
    const L = LOOK[this.kind], u = this.u; u.uFlake.value = L.flake; u.uVel.value.set(...L.vel); u.uSize.value.set(...L.size); u.uHigh.value = L.high; u.uTint.value.setHex(L.colour, THREE.LinearSRGBColorSpace); this.v.uTint.value.setHex(L.veilColour, THREE.LinearSRGBColorSpace);
  }

  /** Whether it's raining where you are, enough to go in out of (folkLife.ts). */
  raining(seed: number) { if (seed !== this.seed) this.settle(seed); return !!this.kind && LOOK[this.kind].bed === 'rain' && this.amount > 0.2; }

  /** Each frame, round where you are. */
  update(seed: number, x: number, z: number, dt: number) {
    if (seed !== this.seed) this.settle(seed);
    this.drift += dt;
    const L = this.kind && LOOK[this.kind];
    if (L) {
      if (this.roofs) { const first = !this.ask; if ((this.ask -= dt) <= 0) { this.ask = 0.25; this.under = !outdoors(seed, { x, z }); } this.open = first ? +!this.under : Math.max(0, Math.min(1, this.open + (this.under ? -dt : dt) / TIMES.door)); }
      if ((this.left -= dt) < 0) { this.on = !this.on; this.left = between(this.on ? TIMES.spell : TIMES.clear); }
      this.amount = Math.max(0, Math.min(1, this.amount + (this.on ? dt : -dt) / TIMES.ease));
      // Lightning, soft and seldom: a flicker or two, and its thunder after.
      if (L.bolts && (this.bolt -= dt) < 0) { const near = Math.random(); this.bolt = between(TIMES.bolt); this.strikes.push({ t: 0, k: 0.35 + near * 0.3 }, { t: -0.16 - Math.random() * 0.1, k: 0.25 + near * 0.2 }); this.rumble.push({ t: 2.6 - near * 1.9, vol: 0.22 + near * 0.22 }); }
    }
    let f = 0; for (const s of this.strikes) { s.t += dt; if (s.t >= 0) f += s.k * Math.min(1, s.t / 0.04) * Math.exp(-Math.max(0, s.t - 0.04) * 7); } this.strikes = this.strikes.filter(s => s.t < 0.8); this.flash = f < 0.01 ? 0 : f;
    for (const r of this.rumble) if ((r.t -= dt) <= 0) thunder(r.vol); this.rumble = this.rumble.filter(r => r.t > 0);
    const a = L?.n ? this.amount * this.amount * (3 - 2 * this.amount) * this.open : 0, show = a > 0 && GFX.particles;
    setSky(a, L ? L.light : CLEAR, this.flash, (this.drift * CLOUDS.drift[0] / CLOUDS.over) % 1, (this.drift * CLOUDS.drift[1] / CLOUDS.over) % 1, this.sunless ? 0 : CLOUDS.dark * (1 - a));
    this.u.uAt.value.set(x, z); this.u.uN.value = a * (L ? L.n : 0); this.u.uAlpha.value = L ? L.alpha : 0;
    this.falling.visible = show; this.splashes.visible = show && !!L && L.bed === 'rain'; this.veil.visible = show && !!L && L.veil > 0;
    if (this.veil.visible) { this.v.tWaves.value ??= wavesTex(); this.v.uAlpha.value = a * L!.veil; }
  }
  /** What it sounds like now (each frame, by main.ts). */
  sound(ducked: boolean, off: boolean) { const L = this.kind && LOOK[this.kind]; setWeatherSound(L && this.amount > 0 && !off ? L.bed : null, L ? this.amount * this.open * L.loud : 0, ducked); }
}
const CLEAR = [1, 1, 1] as const;
