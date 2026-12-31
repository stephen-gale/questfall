// Hair a player chooses (Steve 2026-12-28: "Get the real customisation options from wow"; "I don't want you to make up hair styles. See what the
// real ones look like an emulate"). Every style is one of WoW's, by its own name, modelled after its picture (docs/customisation.md); which there are
// and what each is made of is hairStyles.ts. This is the kit that makes them: the figure's own hair is taken off, and a style laid on its bare
// head, measured for each race (skulls.ts), as a cap of hair to a hairline with locks, braids, knots and bands over it.
import * as THREE from 'three';
import { coloursAt, headOf, onHead, toHead } from './faces';
import type { Strand } from './drape';
import type { Figure } from './models';
import { keepPaint } from './paint';
import { heroOf } from './physique';
import { SKULLS } from './skulls';

/** A place by the head: round it from the front (degrees, his left; -: his right), up it from its middle (degrees), and how far off its skin
 *  (shares of a human head's height, about 0.7 m to 1). */
export type At = readonly [round: number, up: number, off: number];
export interface Lock {
  /** Its way from root to tip. `to`: another the same length; `n` of them are laid between the two. */
  p: readonly At[]; to?: readonly At[]; n?: number;
  /** Half its width at its widest; `d`: how thick beside that; `tip`: how wide its end is (0: a point); `root`: and its beginning. */
  w: number; d?: number; tip?: number; root?: number;
  /** The same on his other side. */
  both?: true;
  /** Turned edge on: a crest's. `braid`: plaited. `rag`: how unevenly long a row is (0.15). */
  edge?: true; braid?: true; rag?: number;
  /** Not hair but horn: a Draenei man's brow, which grows with the style. */
  skin?: true; horn?: true; gold?: true; dye?: number;
  /** Its places are across, up and forward of the head's own middle line, for what stands clear of it. */
  clear?: true;
}
export interface Style {
  /** The cap's hairline, up from the head's middle (degrees): at the front, the temples (45), above the ears (85), behind them (120) and the nape; and how thick it lies. */
  cap?: readonly [front: number, temple: number, ear: number, behind: number, nape: number]; thick?: number;
  /** Combed back: lying flat to a clean hairline. */
  sleek?: true;
  /** Bald on top: how high the hair starts (degrees up), at the same places. */
  top?: readonly [number, number, number, number, number];
  /** Its hairline and lengths on his right, if not as his left's. */
  right?: { cap?: Style['cap']; hang?: Style['hang'] };
  /** How far it hangs below that line, at the same five places; `flare`: how far out it goes as it falls; `ends`: how ragged. */
  hang?: readonly [number, number, number, number, number]; flare?: number; ends?: number;
  /** Where it's parted (degrees round at the hairline). */
  part?: number;
  locks?: readonly Lock[];
  /** Knots and buns: where, how big, how flat (1: round). */
  knots?: readonly { at: At; r: number; flat?: number; both?: true }[];
  /** Ties: where, how big round, `way` the hair runs through it (from this place toward that). */
  ties?: readonly { at: At; way: At; r: number; clear?: true; /** How thick it is for its size (0.28): a ring's. */ fine?: number; both?: true; gold?: true; dye?: number }[];
  /** A band round the head: how high it runs before and behind, how broad, how many stones are set in its front, and the colours of its cloth and of them. */
  band?: { front: number; back: number; w: number; off?: number; gold?: true; stones?: number; dye?: number; gem?: number };
}

const RAD = Math.PI / 180, HAIR: [number, number] = [0.1875, 0.1], TIE: [number, number] = [0.3125, 0.8], GOLD: [number, number] = [0.3125, 0.9], SKIN: [number, number] = [0.05, 0.08], HORN: [number, number] = [0.8125, 0.875];
/** How far the head goes from its middle each way, by race and sex: `SKULLS` has a row every 10 degrees up from -60, a column every 15 round to the back. */
export interface Skull { mid: number; r: readonly number[] }
export const ROWS = 16, COLS = 13;
export function reach(s: Skull, round: number, up: number): number {
  const c = Math.min(COLS - 1.001, Math.abs(((round + 540) % 360) - 180) / 15), r = Math.min(ROWS - 1.001, Math.max(0, (up + 60) / 10)), i = Math.floor(r), j = Math.floor(c), a = r - i, b = c - j, at = (y: number, x: number) => s.r[y * COLS + x];
  return (at(i, j) * (1 - b) + at(i, j + 1) * b) * (1 - a) + (at(i + 1, j) * (1 - b) + at(i + 1, j + 1) * b) * a;
}
const place = (s: Skull, [round, up, off]: At, to = new THREE.Vector3()) => { const r = reach(s, round, up) + off, a = round * RAD, e = up * RAD; return to.set(Math.sin(a) * Math.cos(e) * r, s.mid + Math.sin(e) * r, Math.cos(a) * Math.cos(e) * r); };
const wild = (n: number) => { const q = Math.sin(n * 127.1 + 3.7) * 43758.5453; return q - Math.floor(q); };
const STOPS = [0, 45, 85, 120, 180];
/** Between the five places of a hairline or its lengths. */
const along = (five: readonly number[], round: number) => { const a = Math.abs(((round + 540) % 360) - 180); let i = 0; while (i < 3 && a > STOPS[i + 1]) i++; const t = Math.min(1, (a - STOPS[i]) / (STOPS[i + 1] - STOPS[i])), k = t * t * (3 - 2 * t); return five[i] * (1 - k) + five[i + 1] * k; };

/** Where the collar behind stands high or wide: its top, and how far back it reaches. */
const COLLAR: Record<string, readonly [top: number, reach: number]> = { draenei_m: [0.16, 0.74], troll_m: [0.12, 0.62], troll_f: [-0.02, 0.66] };
let collar: readonly [number, number] = [0.02, 0.46];

export interface Made { pos: number[]; uv: number[]; run: number[]; index: number[]; dyes: [from: number, to: number, colour: number][]; /** What it's made of, to be laid over what's worn (drape.ts). */ strands?: Strand[]; chin?: number }
/** The hair over the head, and what of it hangs. */
function capOf(s: Skull, st: Style, m: Made) {
  const T = st.thick ?? 0.05, S = 84, N = 11, H = st.hang ? 9 : 0, W = N + H + 1, first = m.pos.length / 3, p = new THREE.Vector3(), q = new THREE.Vector3(), none: boolean[] = [];
  for (let layer = 0; layer < (H ? 2 : 1); layer++) for (let k = 0; k <= S; k++) {
    const round = (k / S) * 360 - 180, line = round < 0 && st.right?.cap || st.cap!, lengths = round < 0 && st.right?.hang || st.hang, from = st.top ? along(st.top, round) + (wild(k) - 0.5) * 4 : 90, lock = Math.floor((k % S) / 3), mid = 1 - Math.abs(((k % S) % 3) - 1), low = along(line, round), falls = lengths ? along(lengths, round) : 0, raised = falls > 0.12 && Math.abs(round) > 95 ? Math.max(0, -12 - low) : 0, foot = low + raised + (st.sleek ? 0 : (wild(lock) - 0.5) * 5 * (st.hang ? 0.4 : 1) + (mid - 0.5) * -3), len = lengths ? (falls + raised * 0.0075) * (1 - (st.ends ?? 0.12) * wild(lock * 7 + 1) - (1 - mid) * 0.06) : 0;
    none[k] = !!st.top && along(st.top, round) < low + 5;
    const parted = st.part === undefined ? 0 : Math.max(0, 1 - Math.abs(round - st.part) / 9);
    for (let i = 0; i < W; i++) {
      const t = Math.min(1, i / N), up = from - Math.max(0, from - foot) * t, lay = T * (0.82 + 0.18 * mid * t + 0.1 * (wild(lock * 3) - 0.5)) * (1 - 0.75 * parted * Math.min(1, t * 2));
      const end = (len > 0.02 ? 1 : st.sleek ? 0.3 + 0.7 * Math.min(1, (1 - t) * 2.2) : Math.sqrt(Math.max(0, 1 - t ** 7))) * (st.top ? Math.sqrt(Math.min(1, t * 4)) : 1); place(s, [round, up, lay * end - (1 - end) * 0.012], p);
      let down = 0;
      if (i > N) { // (it hangs: straight down from the hairline, out over the shoulders)
        const f = (i - N) / H; down = len * f; const out = Math.hypot(p.x, p.z) || 1, keep = out + (st.flare ?? 0.02) * Math.min(1.6, down / 0.4) + 0.012 * mid * f; p.x *= keep / out; p.z *= keep / out; p.y -= down;
        // (kept off the head and neck it hangs by)
        const u = Math.asin(Math.max(-1, Math.min(1, (p.y - s.mid) / Math.max(0.2, p.distanceTo(q.set(0, s.mid, 0)))))) / RAD, need = (reach(s, round, Math.max(-35, u)) + T * 0.8) * Math.cos(Math.max(-35, u) * RAD), now = Math.hypot(p.x, p.z); const clear = Math.max(need, p.y < collar[0] ? Math.min(Math.max(0.66, collar[1] + 0.12), collar[1] + (collar[0] - p.y) * 0.75) * (0.75 + 0.25 * Math.min(1, Math.max(0, (Math.abs(round) - 70) / 40))) : 0); if (now < clear && len > 0.02) { p.x *= clear / now; p.z *= clear / now; }
      }
      if (layer) { const o = Math.hypot(p.x, p.z), k2 = Math.max(0.5, (o - T * 0.55 * (1 - 0.7 * Math.max(0, (i - N) / (H || 1)))) / (o || 1)); p.x *= k2; p.z *= k2; }
      m.pos.push(p.x, p.y, p.z); m.uv.push(...HAIR);
      const over = (90 - up) * RAD; m.run.push(Math.sin(round * RAD), Math.cos(round * RAD), over * 0.4 + down + 0.55, 3);
    }
  }
  const half = (S + 1) * W, hangs = (k: number) => { const r = ((k + 0.5) / S) * 360 - 180; return along(r < 0 && st.right?.hang || st.hang!, r) > 0.02; };
  for (let k = 0; k < S; k++) for (let i = 0; i < W - 1; i++) {
    const a = first + k * W + i, b = a + 1, c = a + W, d = c + 1; if (i >= N && !hangs(k) || none[k] && none[k + 1]) continue;
    m.index.push(a, b, c, b, d, c); if (H && i >= N - 1) m.index.push(half + a, half + c, half + b, half + b, half + c, half + d);
  }
  if (H) for (let k = 0; k < S; k++) { const a = first + k * W + W - 1, c = a + W; if (hangs(k)) m.index.push(a, half + a, c, c, half + a, half + c); }
}
/** WoW's three horn colours, the dark and the light of their grain: black, brown and bone. */
export const HORN_COLOURS: readonly (readonly [dark: number, light: number])[] = [[0x17171a, 0x77777c], [0x5e3a1c, 0xc9935a], [0x80766a, 0xefe6d6]];
let horns = HORN_COLOURS[2], dusk = 0;
const grainAt = new THREE.Color(), light = new THREE.Color();
/** A corner of a horn's grain, which runs along it, broken here and there. */
function streak(m: Made, k: number, t: number, seed: number) { const i = m.pos.length / 3 - 1, g = 0.45 + 0.4 * (wild(k * 7 + seed + Math.floor(t * 5 + wild(k + seed) * 2) * 31) - 0.5) * 2 + 0.15 * Math.sin(t * 9 + k); m.dyes.push([i, i + 1, grainAt.set(horns[0]).lerp(light.set(horns[1]), Math.min(1, Math.max(0, g))).multiplyScalar(1 - dusk * t ** 2).getHex()]); }
/** One lock along its way: a flattened strand, or a plait. */
function lockOf(s: Skull, way: readonly At[], l: Lock, m: Made, side: number, seed: number) {
  const paint = l.dye !== undefined ? TIE : l.skin ? SKIN : l.horn ? HORN : l.gold ? GOLD : HAIR;
  const line = new THREE.CatmullRomCurve3(way.map(a => { const v = l.clear ? new THREE.Vector3(...a) : place(s, a); v.x *= side; return v; }), false, 'centripetal'), long = line.getLength(), N = l.braid ? Math.max(10, Math.round(long / 0.028)) : l.horn ? 18 : Math.max(6, Math.min(14, Math.round(long / 0.05))), S = l.horn || l.gold ? 14 : l.braid ? 8 : 6, first = m.pos.length / 3;
  const mid = new THREE.Vector3(0, s.mid, 0), p = new THREE.Vector3(), d = new THREE.Vector3(), out = new THREE.Vector3(), flat = new THREE.Vector3(), q = new THREE.Vector3(), was = new THREE.Vector3(); const thick = l.d ?? (l.braid ? 0.85 : 0.42), tip = l.tip ?? (l.braid ? 0.45 : 0), root = l.root ?? 0.75;
  for (let i = 0; i <= N; i++) {
    const t = i / N; line.getPoint(t, p); line.getTangent(t, d); out.copy(p).sub(mid); if (l.edge) { out.set(side, 0, 0); } out.addScaledVector(d, -d.dot(out)); if (out.lengthSq() < 1e-4) { out.copy(was); if (!i) out.set(0, 0, 1).addScaledVector(d, -d.z); } out.normalize(); if (i && out.dot(was) < 0.3 && !l.edge) out.lerp(was, 0.7).addScaledVector(d, -d.dot(out)).normalize(); was.copy(out); flat.crossVectors(d, out).normalize();
    const plait = l.braid ? 0.78 + 0.3 * Math.abs(Math.sin(t * long / 0.075 * Math.PI)) : 1, body = t < 0.35 ? root + (1 - root) * Math.sin((t / 0.35) * Math.PI / 2) : 1 - (1 - tip) * Math.pow((t - 0.35) / 0.65, l.dye !== undefined ? 6 : l.braid ? 2.4 : 1.7), wide = l.w * Math.max(0.03, body) * plait, sway = l.braid ? 0.12 * l.w * Math.sin(t * long / 0.075 * Math.PI) : 0;
    for (let k = 0; k <= S; k++) { const a = (k / S) * Math.PI * 2, c = Math.cos(a), n = Math.sin(a); q.copy(p).addScaledVector(flat, c * wide + sway).addScaledVector(out, n * wide * thick); m.pos.push(q.x, q.y, q.z); if (l.horn) streak(m, k % S, t, seed); m.uv.push(...paint); m.run.push(Math.sin(a), Math.cos(a), t * long * 1.2 + wild(seed) * 3 + (l.braid ? 0.12 * c : 0), 1); }
  }
  for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a = first + i * (S + 1) + k, b = a + 1, c = a + S + 1, e = c + 1; m.index.push(a, b, c, b, e, c); }
  if (l.dye !== undefined) for (let i = 0; i <= N; i++) for (let k = 0; k <= S; k++) { const a = first + i * (S + 1) + k; m.dyes.push([a, a + 1, light.set(l.dye).multiplyScalar(0.62 + 0.38 * Math.abs(Math.cos((k / S) * Math.PI * 2)) + 0.12 * (i / N)).getHex()]); } // (a tongue's: a dark furrow down its middle)
  const c = m.pos.length / 3; if (l.dye !== undefined) m.dyes.push([c, c + 1, l.dye]); line.getPoint(1, p); m.pos.push(p.x, p.y, p.z); if (l.horn) streak(m, 0, 1, seed); m.uv.push(...paint); m.run.push(0, 1, long * 1.2, 1); for (let k = 0; k < S; k++) m.index.push(first + N * (S + 1) + k, first + N * (S + 1) + k + 1, c);
}
/** A bun, its hair wound round it. */
function knotOf(s: Skull, at: At, r: number, flat: number, m: Made, side: number) {
  const mid = place(s, at); mid.x *= side; const out = mid.clone().sub(new THREE.Vector3(0, s.mid, 0)).normalize(), e = new THREE.Vector3(0, 1, 0).addScaledVector(out, -out.y), f = new THREE.Vector3(); if (e.lengthSq() < 0.02) e.set(0, 0, 1).addScaledVector(out, -out.z); e.normalize(); f.crossVectors(e, out);
  const first = m.pos.length / 3, N = 10, S = 16;
  for (let i = 0; i <= N; i++) for (let k = 0; k <= S; k++) { const b = (i / N) * Math.PI, a = (k / S) * Math.PI * 2, w = r * Math.sin(b) * (1 + 0.07 * Math.sin(a * 3 + b * 5)), h = r * flat * Math.cos(b); const p = mid.clone().addScaledVector(e, Math.cos(a) * w).addScaledVector(f, Math.sin(a) * w).addScaledVector(out, h); m.pos.push(p.x, p.y, p.z); m.uv.push(...HAIR); m.run.push(Math.sin(b * 2), Math.cos(b * 2), a * 0.12 + b * 0.1, 2); }
  for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a = first + i * (S + 1) + k, b = a + 1, c = a + S + 1, d = c + 1; m.index.push(a, c, b, b, c, d); }
}
function tieOf(s: Skull, at: At, way: At, r: number, clear: boolean, of: [number, number], m: Made, side: number, dye?: number, fine = 0.28) {
  const a = clear ? new THREE.Vector3(...at) : place(s, at), d = (clear ? new THREE.Vector3(...way) : place(s, way)).sub(a).normalize(); a.x *= side; d.x *= side; const e = new THREE.Vector3(1, 0, 0).addScaledVector(d, -d.x); if (e.lengthSq() < 0.1) e.set(0, 0, 1).addScaledVector(d, -d.z); e.normalize(); const f = new THREE.Vector3().crossVectors(d, e), first = m.pos.length / 3, S = 14, N = 6;
  for (let i = 0; i <= N; i++) for (let k = 0; k <= S; k++) { const b = (i / N) * Math.PI * 2, t = (k / S) * Math.PI * 2, w = r + r * fine * Math.cos(b), h = r * fine * 1.29 * Math.sin(b), p = a.clone().addScaledVector(e, Math.cos(t) * w).addScaledVector(f, Math.sin(t) * w).addScaledVector(d, h); m.pos.push(p.x, p.y, p.z); m.uv.push(of[0], of[1] + 0.03 * Math.cos(b)); m.run.push(0, 1, 0, 1); }
  if (dye !== undefined) m.dyes.push([first, m.pos.length / 3, dye]);
  for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const u = first + i * (S + 1) + k, b = u + 1, c = u + S + 1, g = c + 1; m.index.push(u, c, b, b, c, g); }
}
/** A band round the head, and its stones. */
function bandOf(s: Skull, b: NonNullable<Style['band']>, m: Made) {
  const first = m.pos.length / 3, S = 48, N = 6, off = b.off ?? 0.07, at = b.gold ? GOLD : TIE;
  for (let k = 0; k <= S; k++) { const round = (k / S) * 360 - 180, t = (1 - Math.cos(round * RAD)) / 2, up = b.front + (b.back - b.front) * t; for (let i = 0; i <= N; i++) { const f = (i / N) * 2 - 1, p = place(s, [round, up + f * b.w, off + 0.018 * (1 - f ** 4)]); m.pos.push(p.x, p.y, p.z); const [u, v] = b.dye !== undefined && Math.abs(f) < 0.9 ? TIE : at; m.uv.push(u, v + (Math.abs(f) > 0.6 ? 0.05 : 0)); m.run.push(0, 1, 0, 1); } }
  // (its cloth between gilt edges, with a row of lozenges woven in)
  if (b.dye !== undefined) for (let k = 0; k <= S; k++) { const j = k % 4, wide = j === 2 ? 1 : j === 0 ? -1 : 0, dark = new THREE.Color(b.dye).multiplyScalar(0.3).getHex(); for (let i = 1; i < N; i++) m.dyes.push([first + k * (N + 1) + i, first + k * (N + 1) + i + 1, Math.abs(i - 3) <= wide ? dark : b.dye]); }
  for (let k = 0; k < S; k++) for (let i = 0; i < N; i++) { const a = first + k * (N + 1) + i, c = a + 1, d = a + N + 1; m.index.push(a, d, c, c, d, d + 1); }
  for (let i = 0; i < (b.stones ?? 0); i++) { const g = m.pos.length / 3, mid = place(s, [((i - (b.stones! - 1) / 2) * 15), b.front, off + 0.02]), r = 0.03 * (i === (b.stones! - 1) / 2 ? 1.35 : 1); for (let y = 0; y <= 5; y++) for (let x = 0; x <= 8; x++) { const e = (y / 5) * Math.PI, a = (x / 8) * Math.PI * 2; m.pos.push(mid.x + r * Math.sin(e) * Math.cos(a), mid.y + r * 1.2 * Math.cos(e), mid.z + r * Math.sin(e) * Math.sin(a)); m.uv.push(...TIE); m.run.push(0, 1, 0, 1); } m.dyes.push([g, m.pos.length / 3, b.gem ?? 0xb01c1c]); for (let y = 0; y < 5; y++) for (let x = 0; x < 8; x++) { const a = g + y * 9 + x; m.index.push(a, a + 1, a + 9, a + 1, a + 10, a + 9); } }
}
/** A style made for this head, in a human head's measure. */
export function made(s: Skull, st: Style, horn?: number): Made { if (horn !== undefined) horns = HORN_COLOURS[horn];
  const m: Made = { pos: [], uv: [], run: [], index: [], dyes: [], strands: [] }; let seed = 1, from = 0; const strand = (o: Partial<Strand> = {}) => { const to = m.pos.length / 3; if (to > from) m.strands!.push({ from, to, ...o }); from = to; };
  if (st.cap) { capOf(s, st, m); strand({ cap: st.hang ? 21 : 12, layers: st.hang ? 2 : 1 }); }
  for (const l of st.locks ?? []) { const n = l.to ? l.n ?? 2 : 1; for (let i = 0; i < n; i++) {
    const f = n > 1 ? i / (n - 1) : 0, cut = 1 - (l.rag ?? (n > 1 ? 0.15 : 0)) * wild(seed * 3 + i), way = l.p.map((a, k): At => { const b = l.to?.[k] ?? a, g = k && cut < 1 ? cut : 1, now: At = [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f]; if (g === 1) return now; const r0 = l.p[0], r1 = l.to?.[0] ?? r0, z = (j: 0 | 1 | 2) => { const base = r0[j] + (r1[j] - r0[j]) * f; return base + (now[j] - base) * g; }; return [z(0), z(1), z(2)]; });
    for (const side of l.both ? [1, -1] : [1]) { lockOf(s, way, l, m, side, seed++); strand({ ring: (l.horn || l.gold ? 14 : l.braid ? 8 : 6) + 1 }); }
  } }
  for (const k of st.knots ?? []) for (const side of k.both ? [1, -1] : [1]) { knotOf(s, k.at, k.r, k.flat ?? 0.85, m, side); strand(); }
  for (const t of st.ties ?? []) for (const side of t.both ? [1, -1] : [1]) { tieOf(s, t.at, t.way, t.r, !!t.clear, t.gold ? GOLD : TIE, m, side, t.dye, t.fine); strand(); }
  if (st.band) bandOf(s, st.band, m);
  return m;
}

/** The figure's bare heads: every one but a hood's. */
const headsOf = (f: Figure) => { const l: THREE.SkinnedMesh[] = []; f.body.traverse(o => { const m = o as THREE.SkinnedMesh, n = m.name + (m.parent?.name ?? ''); if (m.isSkinnedMesh && !/^(Face|Beard|Locks|Scalp|Hairdo|Facial|Horns)$/.test(m.name) && /_Head/.test(n) && !/Hooded/.test(n) && headOf(m) >= 0 && m.geometry.getAttribute('uv')) l.push(m); }); return l; };
const bares = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
/** A head with none of its hair: its own squares of the atlas, and the beads and ties in it. */
export function bared(m: THREE.SkinnedMesh, race: string, woman: boolean): THREE.BufferGeometry {
  const from = m.geometry, had = bares.get(from); if (had) return had;
  const g = from.clone(), uv = g.getAttribute('uv'), p = g.getAttribute('position'), x = g.getIndex(), n = x ? x.count : p.count, at = (i: number) => (x ? x.getX(i) : i), keep: number[] = [], by = toHead(m), v = new THREE.Vector3();
  const beads = race === 'orc' || race === 'troll' || (race === 'tauren' && woman), old = !/^(orc|troll|tauren)$/.test(race);
  // (its own skin where the painted face and the scalp lie over it, which came through them)
  const s = skullOf(race, woman), covered = (i: number) => [0, 1, 2].every(k => underScalp(s, v.fromBufferAttribute(p, at(i + k)).applyMatrix4(by)));
  for (let i = 0; i < n; i += 3) {
    const a = at(i), cx = Math.floor(uv.getX(a) * 8), cy = Math.floor(uv.getY(a) * 4);
    if ([0, 1, 2].some(k => Math.floor(uv.getX(at(i + k)) * 8) === 1 && Math.floor(uv.getY(at(i + k)) * 4) === 0) || beads && cy === 3 && cx === 2 || old && cy === 0 && cx === 2 || old && cy === 0 && cx === 0 && [0, 1, 2].every(k => { v.fromBufferAttribute(p, at(i + k)).applyMatrix4(by); return v.z > 0.28 && v.y > 0.5; }) || old && covered(i)) continue;
    keep.push(a, at(i + 1), at(i + 2));
  }
  g.setIndex(keep); bares.set(from, g); return g;
}
export const skullOf = (race: string, woman: boolean): Skull => SKULLS[`${race}_${woman ? 'f' : 'm'}`] ?? SKULLS.human_m;

/** Something modelled on a figure put by, for under a helm (`underHelm`). */
const stow = (f: Figure, name: string) => { const o = f.body.getObjectByName(name); if (o) { o.userData.stowed = true; o.visible = false; } };
/** Whether a helm goes over the crown of the head (a circlet, crown or mask leaves the hair as it is). */
const crowns = new WeakMap<THREE.BufferGeometry, boolean>();
function crowned(f: Figure): boolean {
  let over = false;
  const seen = (o: THREE.Object3D | null): boolean => !o || o === f.body || o.visible && seen(o.parent); // (the figure itself may be hidden till it's dressed)
  f.body.traverse(o => {
    const m = o as THREE.SkinnedMesh; if (over || !seen(o) || !m.isSkinnedMesh || !/^Tier_head$|\d_head$|^Knight_Helmet|^Mage_Hat/.test(m.name + (/^(Knight_Helmet|Mage_Hat)/.test(m.parent?.name ?? '') ? 'x' : '')) && !/^(Knight_Helmet|Mage_Hat)/.test(m.parent?.name ?? '') || headOf(m) < 0) return;
    let c = crowns.get(m.geometry);
    if (c === undefined) {
      const by = toHead(m), p = m.geometry.getAttribute('position'), x = m.geometry.getIndex(), n = x ? x.count : p.count, t = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()], hit = new THREE.Vector3(), rays = [-0.12, 0, 0.12].map(z => new THREE.Ray(new THREE.Vector3(0.013, 3, z), new THREE.Vector3(0, -1, 0))), got = new Set<number>();
      for (let i = 0; i < n; i += 3) { t.forEach((v, k) => v.fromBufferAttribute(p, x ? x.getX(i + k) : i + k).applyMatrix4(by)); rays.forEach((r, k) => { if (r.intersectTriangle(t[0], t[1], t[2], false, hit) && hit.y > 0.35) got.add(k); }); }
      crowns.set(m.geometry, c = got.size >= 2);
    }
    over = c;
  });
  return over;
}
/** A style of one's own under what's on the head: what every helm was fitted over is the hair the figure was modelled with, so under one that's
 *  closed on top it's that, in one's own colour (nothing, if bald; braids and tails modelled hanging out of it stay put by). `hair`, `ears`, `nose`: what else it covers (gearLook.ts). True if the hair modelled is what's showing. */
export function underHelm(f: Figure, race: string | undefined, hair: boolean, ears: boolean, nose: boolean): boolean {
  const kind = f.body.userData.hairdo as 'hair' | 'bald' | undefined, face = f.body.getObjectByName('Facial'), woman = heroOf(f.key)?.woman;
  if (face) face.visible = /^(troll|draenei|dwarf)$/.test(race ?? '') ? !hair : woman ? !ears && !nose : !hair && !nose;
  if (!kind) return true;
  const over = kind === 'hair' && (hair || crowned(f)), as = over && !/^(orc|troll)$/.test(race ?? ''); // (as modelled; an Orc's or Troll's stood up through it, so theirs is all inside)
  for (const h of headsOf(f)) if (h.userData.bare && h.userData.as !== as) { h.userData.as = as; h.geometry = as ? h.userData.full : h.userData.bare; delete h.userData.whole; delete h.userData.knotted; }
  for (const n of ['Hairdo', 'Scalp']) { const o = f.body.getObjectByName(n); if (o) o.visible = !over; }
  return as;
}
/** Take off the hair a figure was modelled with and give them this style (null: none). Before they're dressed. */
export function dressHair(f: Figure, race: string, woman: boolean, style: Style | null) {
  const [m] = headsOf(f).sort((a, b) => b.geometry.getAttribute('position').count - a.geometry.getAttribute('position').count); if (!m) return;
  for (const h of headsOf(f)) { h.userData.full = h.geometry; h.geometry = h.userData.bare = bared(h, race, woman); }
  f.body.userData.hairdo = style ? 'hair' : 'bald';
  for (const n of woman ? ['Race_Beard', 'Race_Hair'] : race === 'gnome' ? [] : ['Race_Hair']) if (!(woman && race === 'draenei' && n === 'Race_Beard')) stow(f, n); // (her braids; not a Draenei woman's tendrils, nor a Gnome man's moustache)
  if (race === 'draenei' && !woman) stow(f, 'Race_Crest'); // (each style has plates of its own)
  const s = skullOf(race, woman), add = (made: Made, name: string) => hung(f, m, made, name, name !== 'Scalp');
  if (!/^(orc|troll|tauren)$/.test(race)) { const tall = race === 'deathless' && !style, key = `${race}${woman}${tall}`; let skin = scalps.get(key); if (!skin) scalps.set(key, skin = scalp(s, f.body.getObjectByName('Face') as THREE.SkinnedMesh | undefined, tall ? 0.468 : 0)); add(skin, 'Scalp'); }
  if (style) { collar = COLLAR[`${race}_${woman ? 'f' : 'm'}`] ?? [0.02, 0.46]; add(made(s, style), 'Hairdo'); }
}
/** What a race's face was modelled with, taken off for a style of its own: beards and tendrils, a Troll's tusks, a Tauren's beard (and his ring, unless it's kept). */
const cleared = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
export function dressFace(f: Figure, race: string, woman: boolean, m: Made, ring = false) {
  if (!woman) f.body.getObjectByName('Race_Beard')?.removeFromParent();
  if (race === 'gnome' && !woman) f.body.getObjectByName('Race_Hair')?.removeFromParent();
  const [head] = headsOf(f).sort((a, b) => b.geometry.getAttribute('position').count - a.geometry.getAttribute('position').count); if (!head) return;
  if (race === 'troll' || !woman && (race === 'tauren' || race === 'gnome') || woman) {
    const strip = (from: THREE.BufferGeometry) => {
    let g = cleared.get(from);
    if (!g) {
      g = from.clone(); const uv = g.getAttribute('uv'), p = g.getAttribute('position'), x = g.getIndex()!, keep: number[] = [], by = toHead(head), v = new THREE.Vector3();
      for (let i = 0; i < x.count; i += 3) { const a = x.getX(i), cell = `${Math.floor(uv.getX(a) * 8)},${Math.floor(uv.getY(a) * 4)}`; v.fromBufferAttribute(p, a).applyMatrix4(by); if (race === 'troll' ? cell === '6,3' : race === 'gnome' && !woman ? /^[01],3$/.test(cell) && v.y < 0.4 && v.z > 0.1 : woman ? cell === '3,0' /* (the studs she was modelled with) */ : (cell === '2,3' && (!ring || v.y < -0.12)) || cell === '1,0' && v.y < 0.12 && v.z > 0.1 && Math.abs(v.x) < 0.25) continue; keep.push(a, x.getX(i + 1), x.getX(i + 2)); }
      g.setIndex(keep); if (!ring) cleared.set(from, g);
    }
    return g;
    };
    const now = head.geometry; head.geometry = strip(now); if (head.userData.bare) { head.userData.bare = head.geometry; head.userData.full = strip(head.userData.full as THREE.BufferGeometry); }
  }
  if (m.index.length) hung(f, head, m, 'Facial');
}
/** A Tauren's horns, in place of those the figure was modelled with. */
const hornless = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
export function dressHorns(f: Figure, race: string, woman: boolean, style: Style, colour = 2, skin = 0x9fb0e4) {
  const [m] = headsOf(f).sort((a, b) => b.geometry.getAttribute('position').count - a.geometry.getAttribute('position').count); if (!m) return;
  if (race === 'draenei') { // (hers are of her own skin, dark at the tips)
    f.body.getObjectByName('Race_Horns')?.removeFromParent(); const c = new THREE.Color(skin); horns = [c.clone().multiplyScalar(0.42).getHex(), c.clone().multiplyScalar(0.95).getHex()]; dusk = 0.75;
    hung(f, m, made(skullOf(race, woman), style), 'Horns', false); dusk = 0; return;
  }
  horns = HORN_COLOURS[colour] ?? HORN_COLOURS[2];
  const strip = (from: THREE.BufferGeometry) => {
  let g = hornless.get(from);
  if (!g) { g = from.clone(); const uv = g.getAttribute('uv'), x = g.getIndex()!, keep: number[] = []; for (let i = 0; i < x.count; i += 3) if (Math.floor(uv.getX(x.getX(i)) * 8) !== 6 || Math.floor(uv.getY(x.getX(i)) * 4) !== 3) keep.push(x.getX(i), x.getX(i + 1), x.getX(i + 2)); g.setIndex(keep); hornless.set(from, g); }
  return g;
  };
  m.geometry = strip(m.geometry); if (m.userData.bare) { m.userData.bare = m.geometry; m.userData.full = strip(m.userData.full as THREE.BufferGeometry); }
  hung(f, m, made(skullOf('tauren', woman), style), 'Horns', false);
}
/** What's been made for a head, hung on it. */
function hung(f: Figure, m: THREE.SkinnedMesh, made: Made, name: string, hair = true) {
    const g = onHead(m, 1, made.pos, made.uv, made.index), n = made.pos.length / 3; g.setAttribute('hairAt', new THREE.BufferAttribute(new Float32Array(made.run), 4));
  const face = f.body.getObjectByName('Face') as THREE.SkinnedMesh | undefined, y = face?.geometry.getAttribute('paintY'); if (y) { g.setAttribute('paintY', new THREE.BufferAttribute(new Float32Array(n).fill(y.getX(Math.floor(y.count * 0.3))), 1)); g.setAttribute('paintP', g.getAttribute('position').clone()); }
  const from = m.material as THREE.MeshStandardMaterial, mat = from.clone(); mat.userData.hair = hair;
  if (made.dyes.length) { const c = new Float32Array(n * 3).fill(1), of = new THREE.Color(), under = new THREE.Color(), bases = new Map<string, number[]>();
    for (const [a, b, hex] of made.dyes) { // (the atlas's own colour there taken out)
      of.set(hex); const u = made.uv[a * 2], v = made.uv[a * 2 + 1], cell = `${Math.floor(u * 8)},${Math.floor(v * 4)}`; let base = bases.get(cell); if (!base) { const [q] = coloursAt(from.map, [u, v]); under.setRGB((q?.[0] ?? 255) / 255, (q?.[1] ?? 255) / 255, (q?.[2] ?? 255) / 255, THREE.SRGBColorSpace); bases.set(cell, base = under.toArray().map(k => 1 / Math.max(0.03, k))); }
      of.setRGB(of.r * base[0], of.g * base[1], of.b * base[2]); for (let i = a; i < b; i++) of.toArray(c, i * 3);
    } g.setAttribute('color', new THREE.BufferAttribute(c, 3)); mat.vertexColors = true; }
  mat.side = THREE.DoubleSide; keepPaint(mat); f.materials.push(mat);
  const mesh = new THREE.SkinnedMesh(g, mat); mesh.name = name; mesh.bind(m.skeleton, m.bindMatrix); mesh.position.copy(m.position); mesh.quaternion.copy(m.quaternion); mesh.scale.copy(m.scale); mesh.castShadow = true; mesh.frustumCulled = m.frustumCulled; mesh.userData.strands = made.strands; mesh.userData.chin = made.chin; m.parent!.add(mesh); return mesh;
}
/** Skin over the top, back and sides of a head that had none under its hair: it runs on from the painted face's own edge, and dips under it. */
const footOf = (a: number) => (a < 60 ? 30 : a < 90 ? 30 - (a - 60) * 2.1 : -33 - (a - 90) * 0.13);
/** Whether a place on the old head is under the painted face and the scalp. */
export const underScalp = (s: Skull, v: THREE.Vector3) => { if (v.y > 0.46 && Math.abs(v.x) < 0.3) return true; v.y -= s.mid; const r = v.length(), up = Math.asin(v.y / r) / RAD, round = Math.atan2(v.x, v.z) / RAD; return up > footOf(Math.abs(round)) + 6 && r < reach(s, round, up) + 0.035; };
const scalps = new Map<string, Made>();
export function scalp(s: Skull, face?: THREE.SkinnedMesh, dome = 0): Made {
  const m: Made = { pos: [], uv: [], run: [], index: [], dyes: [] }, S = 72, N = 30, W = S + 1, p = new THREE.Vector3(), way: THREE.Vector3[] = [], far: number[] = [], under: boolean[] = [], edge: number[][] = [], within = new Map<number, number>(), cell = (x: number, y: number, z: number) => Math.round((Math.atan2(x, z) / RAD) / 6) * 100 + Math.round(Math.asin(y) / RAD / 6);
  if (face) { // (its grid of points: which way each lies, and the outermost of them)
    const at = face.geometry.getAttribute('position'), uv = face.geometry.getAttribute('uv'), by = toHead(face);
    for (let i = 0; i < at.count; i++) { p.fromBufferAttribute(at, i).applyMatrix4(by); p.y -= s.mid; const r = p.length(), u = uv.getX(i), v = uv.getY(i); p.divideScalar(r); { const c = cell(p.x, p.y, p.z); within.set(c, Math.min(within.get(c) ?? 9, r)); } if (u < 0.001 || u > 0.999 || v < 0.001 || v > 0.999) edge.push([p.x, p.y, p.z, r]); }
  }
  for (let i = 0; i <= N; i++) for (let k = 0; k <= S; k++) {
    const round = (k / S) * 360 - 180, a = Math.abs(round), foot = footOf(a), up = 90 - (90 - foot) * (i / N); let r = Math.max(reach(s, round, up), dome * Math.min(1, Math.max(0, (up - 25) / 20)) * (1 - 0.09 * (up / 90) ** 3)) - 0.008; place(s, [round, up, -reach(s, round, up) + 1], p); p.y -= s.mid;
    if (edge.length) { let best = -2, rim = r, ahead = 0; for (const e of edge) { const d = p.x * e[0] + p.y * e[1] + p.z * e[2]; if (d > best) { best = d; rim = e[3]; ahead = e[2]; } } const off = Math.acos(Math.min(1, best)) / RAD, k = Math.min(1, off / (dome ? 30 : 24)), low = p.z > ahead ? within.get(cell(p.x, p.y, p.z)) : undefined; if (low !== undefined) under[far.length] = true; r = low !== undefined ? Math.min(low, rim) - Math.min(0.07, 0.008 + off * 0.01) : rim - 0.008 + (r + 0.008 - rim) * k * k * (3 - 2 * k); }
    way.push(p.clone()); far.push(r);
  }
  // (evened out: from one point of the face's edge to the next it stepped, and the steps showed as scratches; under the face only ever lower)
  for (let n = 0; n < 4; n++) { const was = far.slice(); for (let j = W; j < far.length - W; j++) { const x = j % W, l = was[x ? j - 1 : j + S - 1], q = was[x < S ? j + 1 : j - S + 1], even = (was[j - W] + was[j + W] + l + q + was[j] * 2) / 6; far[j] = under[j] ? Math.min(was[j], even) : even; } }
  const top = far.slice(0, W).reduce((a, r) => a + r, 0) / W; for (let k = 0; k < W; k++) far[k] = top;
  way.forEach((d, j) => { d.multiplyScalar(far[j]); m.pos.push(d.x, d.y + s.mid, d.z); m.uv.push(...SKIN); m.run.push(0, 1, 0, 1); });
  for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a = i * (S + 1) + k, b = a + 1, c = a + S + 1, d = c + 1; m.index.push(a, c, b, b, c, d); }
  return m;
}
