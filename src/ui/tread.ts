// What presses the grass down (Steve, 2026-12-27: "Grass swaying for example", "Do all 7"): it bends away from whoever goes through it and springs back up
// behind them, and a great blow flattens it outwards in a ring. One small map of the ground round you, kept here and read once by each corner of a
// blade, so it costs the same however many are treading. The wind's gusts, rolling over a field in waves, are here too: the grass (cover.ts) and the
// tall grass, corn and bushes (gfx.ts `windy`) both take `TREAD_GLSL`.
import * as THREE from 'three';

/** `n` squares of `size` m each way, wrapped round you as you go; `near`, `far`: where it fades out (m from you); `spring`, `damp`: how it comes back up (it
 *  bounces a little); `press`: how fast it goes down; `wave`: how fast a blow's ring goes out (m/s) and how wide it is. */
const TREAD = { n: 64, size: 0.5, near: 11, far: 15, spring: 62, damp: 7.5, press: 16, wave: { speed: 15, wide: 1.3, k: 11 } } as const;
const { n: N, size: S } = TREAD, SPAN = N * S;

const px = new Float32Array(N * N), pz = new Float32Array(N * N), vx = new Float32Array(N * N), vz = new Float32Array(N * N), stirred = new Uint8Array(N * N);
let live: number[] = [];
const data = new Uint8Array(N * N * 4).fill(128);
const map = new THREE.DataTexture(data, N, N, THREE.RGBAFormat);
map.magFilter = map.minFilter = THREE.LinearFilter; map.wrapS = map.wrapT = THREE.RepeatWrapping; map.generateMipmaps = false; map.needsUpdate = true;
const U = { map: { value: map }, at: { value: new THREE.Vector2(1e6, 1e6) }, t: { value: 0 } };
export const treadUniforms = (sh: { uniforms: Record<string, THREE.IUniform> }) => { sh.uniforms.tTread = U.map; sh.uniforms.uTreadAt = U.at; sh.uniforms.uGustT = U.t; };

/** `treadOf(xz)`: which way what grows there is pressed and how hard (0 to 1). `gustOf(xz)`: how much of a gust is on it (0 to 1), long fronts going over the ground, uneven along them. */
export const TREAD_GLSL = `uniform sampler2D tTread; uniform vec2 uTreadAt; uniform float uGustT;
vec2 treadOf(vec2 q) {
  float k = 1.0 - smoothstep(${TREAD.near.toFixed(1)}, ${TREAD.far.toFixed(1)}, distance(q, uTreadAt));
  return k > 0.0 ? (texture2D(tTread, q / ${SPAN.toFixed(1)}).rg * 255.0 - 128.0) / 127.0 * k : vec2(0.0);
}
float gustOf(vec2 q) {
  float a = q.x * 0.27 + q.y * 0.13 - uGustT * 1.25 + 1.3 * sin(q.y * 0.11 - q.x * 0.05 + uGustT * 0.13), b = 0.5 + 0.5 * sin(q.x * 0.045 - q.y * 0.085 + uGustT * 0.21);
  return smoothstep(0.35, 1.0, sin(a)) * (0.35 + 0.65 * b);
}
`;

const cell = (x: number, z: number) => (((Math.floor(z / S) % N) + N) % N) * N + ((Math.floor(x / S) % N) + N) % N;
const wake = (k: number) => { if (!stirred[k]) { stirred[k] = 1; live.push(k); } };
/** Each square within `r` of a point that the map holds: which it is, how far off and which way. */
function round(x: number, z: number, r: number, each: (k: number, d: number, dx: number, dz: number) => void) {
  for (let j = Math.floor((z - r) / S); j <= (z + r) / S; j++) for (let i = Math.floor((x - r) / S); i <= (x + r) / S; i++) {
    const wx = (i + 0.5) * S, wz = (j + 0.5) * S, dx = wx - x, dz = wz - z, d = Math.hypot(dx, dz);
    if (d < r && Math.abs(wx - U.at.value.x) < SPAN / 2 && Math.abs(wz - U.at.value.y) < SPAN / 2) each(cell(wx, wz), d, d > 1e-3 ? dx / d : 0, d > 1e-3 ? dz / d : 0);
  }
}
/** Someone stands or goes here this frame, `r` m across what they press down, going `gx`, `gz` m/s: it's laid over away from them and the way they go. */
export function tread(x: number, z: number, r: number, gx: number, gz: number, dt: number) {
  if (Math.hypot(x - U.at.value.x, z - U.at.value.y) > TREAD.far + r) return;
  const go = Math.hypot(gx, gz), lay = Math.min(0.55, go * 0.12), hx = go > 0.1 ? gx / go * lay : 0, hz = go > 0.1 ? gz / go * lay : 0, by = 1 - Math.exp(-dt * TREAD.press);
  round(x, z, r, (k, d, dx, dz) => {
    const u = 1 - (d / r) ** 2; wake(k);
    px[k] += ((dx + hx) * u - px[k]) * by * u; pz[k] += ((dz + hz) * u - pz[k]) * by * u; vx[k] *= 1 - by * u; vz[k] *= 1 - by * u;
  });
}
let waves: { x: number; z: number; r: number; to: number; k: number }[] = [];
/** A great blow on the ground here: what grows within `r` m is thrown flat outwards as its ring goes over (`k` how hard). */
export function flatten(x: number, z: number, r: number, k = 1) {
  if (waves.length > 7) waves.shift();
  waves.push({ x, z, r: 0, to: Math.min(9, r * 1.25), k });
}

let last = 0;
/** Each frame, once everyone treading has been told of; `x`, `z` where you are. */
export function updateTread(x: number, z: number, dt: number) {
  U.t.value += dt; dt = Math.min(dt, 1 / 20);
  if (Math.hypot(x - U.at.value.x, z - U.at.value.y) > SPAN / 4) { for (const k of live) { px[k] = pz[k] = vx[k] = vz[k] = 0; } waves = []; } // (somewhere else altogether)
  U.at.value.set(x, z);
  waves = waves.filter(w => {
    const r0 = w.r; w.r += TREAD.wave.speed * dt; const r1 = Math.min(w.r, w.to);
    round(w.x, w.z, r1 + TREAD.wave.wide, (k, d, dx, dz) => {
      if (d < r0 - TREAD.wave.wide) return;
      const f = w.k * (1 - 0.6 * d / w.to) * TREAD.wave.k * dt * 9; wake(k); vx[k] += dx * f; vz[k] += dz * f;
    });
    return w.r < w.to;
  });
  if (!live.length && !last) return;
  last = live.length;
  live = live.filter(k => {
    vx[k] -= (px[k] * TREAD.spring + vx[k] * TREAD.damp) * dt; vz[k] -= (pz[k] * TREAD.spring + vz[k] * TREAD.damp) * dt;
    px[k] += vx[k] * dt; pz[k] += vz[k] * dt;
    const l = Math.hypot(px[k], pz[k]); if (l > 1) { px[k] /= l; pz[k] /= l; vx[k] *= 0.5; vz[k] *= 0.5; }
    const on = l > 0.006 || Math.abs(vx[k]) + Math.abs(vz[k]) > 0.03;
    if (!on) { px[k] = pz[k] = vx[k] = vz[k] = 0; stirred[k] = 0; }
    data[k * 4] = 128 + Math.round(px[k] * 127); data[k * 4 + 1] = 128 + Math.round(pz[k] * 127);
    return on;
  });
  map.needsUpdate = true;
}
