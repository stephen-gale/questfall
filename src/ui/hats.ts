// Tall hats of the Church's, a mayor's and a captain's, which no set of the game's has (the named villains, villainPeople.ts), each after WoW's
// picture of its wearer (Steve 2026-12-28: "Add more texture to the hats"): its cloth, its embroidery and its lace are painted on one canvas laid
// round it, and its piping, its jewels and their settings are modelled. Lengths are a human head's (`toHead`, faces.ts); round it goes by the
// angle from the front, `a`.
import * as THREE from 'three';
import { headOf, onHead, toHead } from './faces';
import type { Figure } from './models';
import { keepPaint } from './paint';

const { sin, cos, abs, min, max, PI } = Math, TURN = PI * 2;
const ease = THREE.MathUtils.smoothstep, mix = THREE.MathUtils.lerp;
type Point = [x: number, y: number, z: number];
/** How far round and how high the canvas goes, and the foot of it, kept for the gold (its left half) and plain cloth (its right). */
const W = 1024, H = 512, LOW = 0.44, HIGH = 1.36, FOOT = 0.08, ROUND = 0.42;
const vOf = (y: number) => FOOT + 0.01 + (0.99 - FOOT) * (y - LOW) / (HIGH - LOW);

interface Hat {
  /** Its side: where it is at `a`, `t` of the way from its band to its edge; and how high it stands inside, for its lining. */
  side(a: number, t: number): Point; floor: number;
  /** Its lining's colour, if not its own. */
  lining?: string;
  /** How much lighter its side is drawn at `t`, where it overhangs and would be all in shadow. */
  lit?(t: number): number;
  /** Lines of gold cord, by how far up the side they lie at `a`, and how thick. */
  cords: readonly (readonly [at: (a: number) => number, thick: number])[];
  /** Stones in gold settings: where, how big and of what colour. */
  gems?: readonly (readonly [a: number, t: number, size: number, colour: string])[];
  paint(p: Brush, main: string, trim: string): void;
}
/** A point `out` from the head's middle, the head being longer than it's wide and somewhat square. */
const at = (a: number, out: number, y: number, wide = 1, deep = 1): Point => { const sq = (v: number) => Math.sign(v) * abs(v) ** 0.8; return [sq(sin(a)) * out * 0.96 * wide, y, 0.02 + sq(cos(a)) * out * 1.14 * deep]; };
/** How far `a` is from the front or the back, whichever's nearer. */
const fore = (a: number) => min(abs(a), PI - abs(a));

export const HATS = {
  // (Archbishop Landgren's: two tall panels, each to a point, with a dip between)
  mitre: {
    floor: 0.88, cords: [[() => 0.02, 0.016], [() => 0.98, 0.021]],
    side(a, t) { const f = fore(a), top = mix(0.9, 1.0 + 0.33 * max(0, 1 - sin(f) / 0.98), 1 - ease(f, 0.95, PI / 2)), y = 0.5 + (top - 0.5) * t; return at(a, 0.372 + 0.075 * ease(y, 0.5, 1.0), y, 1, 1 - 0.3 * ease(y, 0.85, 1.3)); },
    paint(p, main, trim) {
      p.cloth(main);
      for (const mid of [0, PI * ROUND, -PI * ROUND]) { // (front and back alike; the back's in two halves, at the canvas's ends)
        p.panel([[mid - 0.4, 0.45], [mid + 0.4, 0.45], [mid + 0.4, 0.62], [mid, 0.715], [mid - 0.4, 0.62]], main, 1.25);
        p.gold([[mid - 0.42, 0.615], [mid, 0.71], [mid + 0.42, 0.615]], 0.032, trim);
        const y = 0.8; // (the cross: a shaft, its arms turned down over a bud, and a crescent under them)
        p.gold([[mid, y - 0.02], [mid, y + 0.33]], 0.04, trim); p.leaf(mid, y + 0.25, 0.034, 0.055, trim);
        for (const s of [-1, 1]) { p.curl([[mid, y + 0.36], [mid + s * 0.03, y + 0.35], [mid + s * 0.085, y + 0.3], [mid + s * 0.105, y + 0.235]], 0.03, trim); p.curl([[mid, y + 0.13], [mid + s * 0.045, y + 0.095], [mid + s * 0.09, y + 0.11], [mid + s * 0.105, y + 0.15]], 0.03, trim); }
        p.leaf(mid, y + 0.36, 0.02, 0.05, trim);
        for (const s of [-1, 1]) { p.curl([[mid + s * 0.13, 0.76], [mid + s * 0.27, 0.74], [mid + s * 0.33, 0.86], [mid + s * 0.24, 0.9], [mid + s * 0.21, 0.84]], 0.011, trim, 0.5); p.curl([[mid + s * 0.33, 0.84], [mid + s * 0.36, 0.95], [mid + s * 0.26, 1.02], [mid + s * 0.2, 0.96]], 0.011, trim, 0.5); }
      }
      p.studs(0.545, 0.018, 30, trim);
    },
  },
  // (Bishop Street's: a jewelled band, and stiff flared sides split at the front over a red cap)
  crown: {
    floor: 0.8, lining: '#c8141c', cords: [[() => 0.015, 0.014], [a => 0.36 - 0.05 * min(1, abs(a) / 0.5), 0.011], [() => 0.985, 0.013]], gems: [[0, 0.17, 0.05, '#b0101c'], [0.85, 0.17, 0.026, '#b0101c'], [-0.85, 0.17, 0.026, '#b0101c'], [1.7, 0.17, 0.026, '#b0101c'], [-1.7, 0.17, 0.026, '#b0101c']],
    side(a, t) {
      const f = abs(a), n = TURN / 64, top = f <= 2 * n ? mix(0.8, 1.05, f / (2 * n)) : f < PI / 2 ? mix(1.05, 0.93, (f - 2 * n) / (PI / 2 - 2 * n)) : mix(0.93, 0.98, (f - PI / 2) / (PI / 2)), foot = 0.5 - 0.04 * max(0, 1 - f / 0.4), y = foot + (top - foot) * t;
      return at(a, 0.375 + 0.012 * ease(y, 0.5, 0.66), y, 1 + 0.55 * max(0, (y - 0.68) / 0.28) ** 1.25 * abs(sin(a)) ** 0.7, 1 + 0.22 * max(0, (y - 0.68) / 0.28));
    },
    paint(p, main, trim) {
      const dark = '#4a3416';
      p.cloth(main); p.panel([[-1.4, 0.44], [1.4, 0.44], [1.4, 0.655], [0.22, 0.665], [0, 0.7], [-0.22, 0.665], [-1.4, 0.655]], dark, 1);
      for (let i = -8; i <= 8; i++) { // (the band's scrollwork, either side of each stone)
        const x = i * 0.165, s = i % 2 ? 1 : -1; if (abs(x) < 0.12) continue;
        p.curl([[x - 0.075, 0.58 - s * 0.045], [x - 0.02, 0.58 + s * 0.05], [x + 0.045, 0.58 + s * 0.035], [x + 0.03, 0.58 - s * 0.015], [x, 0.58]], 0.013, trim); p.dot(x + 0.075, 0.58, 0.012, trim);
      }
      for (const s of [-1, 1]) { p.curl([[s * 0.075, 0.52], [s * 0.13, 0.55], [s * 0.13, 0.62], [s * 0.07, 0.655]], 0.012, trim); p.curl([[s * 0.09, 0.6], [s * 0.19, 0.63], [s * 0.2, 0.54], [s * 0.15, 0.53]], 0.01, trim); }
      for (const s of [-1, 1]) for (const [x, k] of [[0.02, 1], [0.44, 0.8], [0.86, 0.75]] as const) { // (vines climbing the sides, their leaves outward)
        p.curl([[s * (x + 0.02), 0.69], [s * (x + 0.08), 0.76], [s * (x + 0.09), 0.86], [s * (x + 0.16), 0.95 * k + 0.93 * (1 - k)], [s * (x + 0.23), 0.93], [s * (x + 0.2), 0.87]], 0.014, trim);
        p.curl([[s * (x + 0.075), 0.74], [s * (x + 0.17), 0.75], [s * (x + 0.23), 0.82], [s * (x + 0.31), 0.8], [s * (x + 0.29), 0.74]], 0.012, trim); p.curl([[s * (x + 0.09), 0.83], [s * (x + 0.15), 0.82], [s * (x + 0.18), 0.86]], 0.01, trim);
        for (const [lx, ly] of [[0.13, 0.9], [0.12, 0.785], [0.26, 0.845], [0.05, 0.8]]) p.leaf(s * (x + lx), ly, 0.012, 0.028, trim, s * 0.7);
      }
    },
  },
  // (Mayor Quimby's: a velvet band, and a broad brim of gold brocade flaring from the top of it)
  cap: {
    floor: 0.8, lit: t => 1 + 1.6 * ease(t, 0.43, 0.6), cords: [[() => 0.02, 0.013], [() => 0.43, 0.012], [() => 0.985, 0.014]],
    side(a, t) { const y = 0.5 + (0.86 + 0.02 * cos(a) ** 8 - 0.5) * min(1, t < 0.45 ? t * 1.15 : 0.5175 + (t - 0.45) * 0.877), flare = ease(t, 0.42, 1) * 0.6 + max(0, (t - 0.42) / 0.58) * 0.4; return at(a, 0.372 + 0.02 * min(1, t / 0.4) + 0.2 * flare, y, 1.04, 0.97); },
    paint(p, main, trim) {
      p.cloth(main); const from = 0.687, brown = '#94642a';
      p.panel([[-1.4, from], [1.4, from], [1.4, 0.9], [-1.4, 0.9]], brown, 1);
      for (let i = -9; i <= 9; i++) { const x = i * 0.147, s = i % 2 ? 1 : -1; if (abs(x) > 0.1) { p.curl([[x - 0.065, 0.775 - s * 0.05], [x - 0.03, 0.775 + s * 0.045], [x + 0.035, 0.775 + s * 0.05], [x + 0.03, 0.775 - s * 0.01], [x - 0.004, 0.775]], 0.016, trim); p.leaf(x + 0.07, 0.775, 0.014, 0.05, trim); } }
      p.ring(0, 0.775, 0.06, 0.02, trim); p.dot(0, 0.775, 0.03, main); for (const s of [-1, 1]) p.curl([[s * 0.075, 0.71], [s * 0.115, 0.74], [s * 0.115, 0.81], [s * 0.075, 0.845]], 0.016, trim);
      for (let i = -3; i <= 4; i++) for (const s of [-1, 1]) { const x = (i - 0.5) * 0.33; p.curl([[x, 0.53], [x + s * 0.05, 0.535], [x + s * 0.1, 0.56], [x + s * 0.1, 0.6], [x + s * 0.06, 0.6], [x + s * 0.06, 0.575]], 0.011, trim, 0.85); p.leaf(x, 0.575, 0.012, 0.045, trim); }
    },
  },
  // (Captain Brightwater's: a tall cocked hat, its brim folded up to two points and edged with pleated lace)
  cocked: {
    floor: 0.86, cords: [[() => 0.015, 0.012]],
    side(a, t) {
      const f = fore(a), top = mix(1.0, 1.24, min(1, f / 0.88)) - 0.05 * ease(f, 0.9, PI / 2), y = 0.49 + (top - 0.49) * t, lace = LACE(y) / ROUND, fold = 1 - ease(abs(f - lace), 0.04, 0.2);
      return at(a, 0.455 - 0.19 * t ** 0.8 + 0.035 * fold - 0.035 * ease(lace - f, 0, 0.2) * t, y, 1 + 0.2 * (1 - t) ** 3 + 0.12 * t, 1 + 0.08 * (1 - t) ** 3);
    },
    paint(p, main, trim) {
      p.cloth(main, 1.6);
      for (const mid of [0, PI * ROUND, -PI * ROUND]) {
        p.panel([[mid - 0.03, 0.49], [mid - 0.17, 0.8], [mid - 0.28, 1.3], [mid + 0.28, 1.3], [mid + 0.17, 0.8], [mid + 0.03, 0.49]], main, 0.72);
        for (const s of [-1, 1]) p.lace(Array.from({ length: 24 }, (_, i) => { const y = 0.47 + i * 0.036; return [mid + s * LACE(y), y] as const; }), 0.125, trim);
        p.panel([[mid - 0.26, 0.44], [mid + 0.26, 0.44], [mid + 0.15, 0.5], [mid, 0.56], [mid - 0.15, 0.5]], trim, 1);
      }
      for (const s of [-1, 1]) { const x = s * PI / 2 * ROUND; p.star(x, 0.72, 0.075, '#d8b04c'); p.leaf(x, 0.97, 0.1, 0.27, trim); p.leaf(x, 0.93, 0.04, 0.17, main); }
      p.lace(Array.from({ length: 40 }, (_, i) => [(i / 39 - 0.5) * 2.7, 0.495] as const), 0.03, trim);
    },
  },
} satisfies Record<string, Hat>;
/** How far from the middle of the captain's hat its lace lies, at each height. */
function LACE(y: number) { return 0.055 + 0.17 * ease(y, 0.5, 0.78) + 0.09 * ease(y, 0.78, 1.25); }

type Line = readonly (readonly [x: number, y: number])[];
const shade = (c: string, k: number) => { const q = new THREE.Color(c); return `#${(k <= 1 ? q.multiplyScalar(k) : q.lerp(new THREE.Color(0xffffff), min(1, (k - 1) * 0.6))).getHexString()}`; };
/** Paints a hat, by how far round from the front (in head's lengths, `ROUND` for each radian) and how high. Everything sewn on has a dark edge under it and a
 *  light one over it, so it stands off the cloth at any distance. */
class Brush {
  private seed = 7; readonly canvas = document.createElement('canvas'); private readonly g: CanvasRenderingContext2D;
  constructor() { this.canvas.width = W; this.canvas.height = H; this.g = this.canvas.getContext('2d')!; this.g.lineCap = this.g.lineJoin = 'round'; }
  private rnd() { this.seed = (this.seed * 16807) % 2147483647; return this.seed / 2147483647; }
  /** Work drawn in head's lengths. */
  private inHeads(draw: (g: CanvasRenderingContext2D) => void) { const g = this.g; g.save(); g.translate(W / 2, H * (1 - vOf(0))); g.scale(W / (TURN * ROUND), -H * (vOf(1) - vOf(0))); draw(g); g.restore(); }
  /** The whole of it in cloth: worn lighter up high, creased from its foot, with a weave. */
  cloth(c: string, creases = 1) {
    const g = this.g, down = g.createLinearGradient(0, 0, 0, H); down.addColorStop(0, shade(c, 1.22)); down.addColorStop(0.55, c); down.addColorStop(1, shade(c, 0.5)); g.fillStyle = down; g.fillRect(0, 0, W, H);
    for (let i = 0; i < 90 * creases; i++) { const x = this.rnd() * W, y = this.rnd() * H, l = 50 + this.rnd() * 160, w = 5 + this.rnd() * 16 * creases, lit = i % 3 === 0; g.globalAlpha = lit ? 0.1 : 0.14; g.strokeStyle = lit ? shade(c, 1.7) : shade(c, 0.3); g.lineWidth = w; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + (this.rnd() - 0.5) * 50, y + l / 2, x + (this.rnd() - 0.5) * 40, y + l); g.stroke(); }
    g.lineWidth = 1; g.globalAlpha = 0.13;
    for (let i = 0; i < W + H; i += 5) { g.strokeStyle = shade(c, 0.35); g.beginPath(); g.moveTo(i, 0); g.lineTo(i - H, H); g.stroke(); g.strokeStyle = shade(c, 1.8); g.beginPath(); g.moveTo(i + 2, 0); g.lineTo(i + 2 - H, H); g.stroke(); }
    g.globalAlpha = 1;
  }
  /** A piece of another cloth, or of this in shadow or light (`k`), with a dark seam round it. */
  panel(l: Line, c: string, k: number) {
    this.inHeads(g => { g.beginPath(); l.forEach(([x, y]) => g.lineTo(x, y)); g.closePath(); g.globalAlpha = 0.86; g.fillStyle = shade(c, k); g.fill(); g.globalAlpha = 0.5; g.strokeStyle = shade(c, 0.25); g.lineWidth = 0.012; g.stroke(); });
  }
  private laid(path: (g: CanvasRenderingContext2D) => void, wide: number, c: string, alpha = 1) {
    this.inHeads(g => {
      g.globalAlpha = 0.6 * alpha; g.strokeStyle = '#140a06'; g.lineWidth = wide + 0.012; g.translate(0.003, -0.006); path(g); g.stroke(); g.translate(-0.003, 0.006);
      g.globalAlpha = alpha; g.strokeStyle = shade(c, 0.72); g.lineWidth = wide; path(g); g.stroke(); g.translate(-0.0015, 0.002); g.strokeStyle = c; g.lineWidth = wide * 0.66; path(g); g.stroke();
      g.translate(-wide * 0.1, wide * 0.14); g.strokeStyle = shade(c, 1.75); g.lineWidth = wide * 0.24; path(g); g.stroke();
    });
  }
  /** A straight run of gold braid. */
  gold(l: Line, wide: number, c: string) { this.laid(g => { g.beginPath(); l.forEach(([x, y]) => g.lineTo(x, y)); }, wide, c); }
  /** A curving one. */
  curl(l: Line, wide: number, c: string, alpha = 1) { this.laid(g => { g.beginPath(); g.moveTo(l[0][0], l[0][1]); for (let i = 1; i < l.length - 1; i++) { const [x, y] = l[i], [u, v] = l[i + 1], end = i === l.length - 2; g.quadraticCurveTo(x, y, end ? u : (x + u) / 2, end ? v : (y + v) / 2); } }, wide, c, alpha); }
  ring(x: number, y: number, r: number, wide: number, c: string) { this.laid(g => { g.beginPath(); g.arc(x, y, r, 0, TURN); }, wide, c); }
  dot(x: number, y: number, r: number, c: string) { this.laid(g => { g.beginPath(); g.moveTo(x, y); g.lineTo(x + 1e-4, y); }, r * 2, c); }
  studs(y: number, r: number, n: number, c: string) { for (let i = 0; i < n; i++) this.dot(((i + 0.5) / n - 0.5) * TURN * ROUND, y, r / 2, c); }
  /** A leaf, or anything pointed at both ends, `lean` over. */
  leaf(x: number, y: number, wide: number, tall: number, c: string, lean = 0) {
    this.inHeads(g => {
      g.translate(x, y); g.rotate(-lean); const path = (k: number) => { g.beginPath(); g.moveTo(0, -tall * k); g.quadraticCurveTo(wide * 1.6 * k, 0, 0, tall * k); g.quadraticCurveTo(-wide * 1.6 * k, 0, 0, -tall * k); };
      g.globalAlpha = 0.6; g.fillStyle = '#140a06'; path(1.12); g.fill(); g.globalAlpha = 1; g.fillStyle = shade(c, 0.75); path(1); g.fill(); g.fillStyle = c; g.translate(-wide * 0.1, tall * 0.05); path(0.75); g.fill(); g.fillStyle = shade(c, 1.6); g.translate(-wide * 0.15, tall * 0.1); path(0.35); g.fill();
    });
  }
  star(x: number, y: number, r: number, c: string) {
    this.inHeads(g => { g.translate(x, y); for (const [k, col] of [[1.2, '#140a06'], [1, shade(c, 0.8)], [0.62, shade(c, 1.4)]] as const) { g.beginPath(); for (let i = 0; i < 10; i++) { const q = r * k * (i % 2 ? 0.42 : 1), w = i * PI / 5 + PI / 2; g.lineTo(cos(w) * q, sin(w) * q); } g.closePath(); g.fillStyle = col; g.fill(); } });
  }
  /** Lace in pleats, along a line. */
  lace(l: Line, wide: number, c: string) {
    this.gold(l, wide, c);
    this.inHeads(g => {
      let run = 0;
      for (let i = 1; i < l.length; i++) { const [x, y] = l[i - 1], [u, v] = l[i], d = Math.hypot(u - x, v - y), nx = -(v - y) / d, ny = (u - x) / d; for (; run < d; run += 0.016) { const k = run / d, px = x + (u - x) * k, py = y + (v - y) * k; g.strokeStyle = shade(c, 0.3); g.globalAlpha = 0.6; g.lineWidth = 0.0055; g.beginPath(); g.moveTo(px - nx * wide * 0.46, py - ny * wide * 0.46 - 0.008); g.lineTo(px + nx * wide * 0.46, py + ny * wide * 0.46 + 0.008); g.stroke(); } run -= d; }
    });
  }
  /** The foot of the canvas: gold cord, lit above and dark beneath, with its twist; and a pale cloth, to be dyed. */
  foot(trim: string) {
    const g = this.g, y = H * (1 - FOOT), h = H - y, up = g.createLinearGradient(0, y, 0, H); up.addColorStop(0, shade(trim, 0.4)); up.addColorStop(0.35, trim); up.addColorStop(0.55, shade(trim, 1.7)); up.addColorStop(0.75, trim); up.addColorStop(1, shade(trim, 0.4));
    g.fillStyle = up; g.fillRect(0, y, W / 2, h); g.strokeStyle = shade(trim, 0.3); g.lineWidth = 2; g.globalAlpha = 0.4; for (let x = 0; x < W / 2; x += 10) { g.beginPath(); g.moveTo(x, H); g.lineTo(x + 12, y); g.stroke(); } g.globalAlpha = 1;
    g.fillStyle = '#e8e8e8'; g.fillRect(W / 2, y, W / 2, h); g.globalAlpha = 0.12; g.fillStyle = '#000'; for (let i = 0; i < 160; i++) g.fillRect(W / 2 + this.rnd() * W / 2, y, 2 + this.rnd() * 5, h); g.globalAlpha = 1;
  }
}

const cloths = new Map<string, THREE.Texture>();
/** A hat's shape on this head: its side, its lining, its cords and its stones. */
function shaped(m: THREE.SkinnedMesh, h: Hat, main: string, size: number) { // (`size`: an orc's brow is lower and narrower)
  const S = 64, R = 10, pos: number[] = [], uv: number[] = [], tint: number[] = [], index: number[] = [], white = new THREE.Color(1, 1, 1), lining = new THREE.Color(h.lining ?? main);
  const add = ([x, y, z]: Point, u: number, v: number, c = white) => (pos.push(x, y, z), uv.push(u, v), tint.push(c.r, c.g, c.b), pos.length / 3 - 1);
  const net = (first: number, across: number, up: number, flip = false) => { for (let r = 0; r < up; r++) for (let k = 0; k < across; k++) { const a = first + r * (across + 1) + k, d = a + across + 1; index.push(...(flip ? [a, d, a + 1, a + 1, d, d + 1] : [a, a + 1, d, a + 1, d + 1, d])); } };
  const round = (k: number) => (k / S - 0.5) * TURN, side = (a: number, t: number) => h.side(a, t);
  const out = pos.length / 3; for (let r = 0; r <= R; r++) { const glow = white.clone().multiplyScalar(h.lit?.(r / R) ?? 1); for (let k = 0; k <= S; k++) { const a = round(k), p = side(a, r / R); add(p, k / S, vOf(p[1]), glow); } } net(out, S, R);
  // (inside: down from the edge to the lining, which rises a little to its middle; and under the band, in to the head)
  const inside = pos.length / 3, dim = lining.clone().multiplyScalar(0.45);
  for (const [k0, y] of [[0.95, 1], [0.93, 0.4], [0.9, 0], [0.45, -0.05], [0, -0.07]] as const) for (let k = 0; k <= S; k++) { const [, edge] = side(round(k), 1), foot = side(round(k), 0)[1], up = mix(h.floor, edge - 0.012, max(0, y)), [x, , z] = side(round(k), min(1, (up - foot) / (edge - foot))); add([x * k0, up - min(0, y), 0.02 + (z - 0.02) * k0], 0.52 + 0.46 * (k / S), 0.04, y > 0.5 || y === 0 ? dim : lining); } net(inside, S, 4);
  const under = pos.length / 3; for (const k0 of [0.6, 1]) for (let k = 0; k <= S; k++) { const [x, y, z] = side(round(k), 0); add([x * k0, y + 0.004, 0.02 + (z - 0.02) * k0], 0.75, 0.04, dim); } net(under, S, 1);
  const p = new THREE.Vector3(), q = new THREE.Vector3(), o = new THREE.Vector3(), n = new THREE.Vector3(), up = new THREE.Vector3(), Q = 5;
  for (const [where, thick] of h.cords) {
    const first = pos.length / 3;
    for (let k = 0; k <= S; k++) {
      const a = round(k), t = where(a); p.fromArray(side(a, t)); q.fromArray(side(a + 0.03, where(a + 0.03))).sub(p).normalize(); up.fromArray(side(a, min(1, t + 0.04))).sub(o.fromArray(side(a, max(0, min(1, t + 0.04) - 0.08)))).normalize(); n.crossVectors(q, up).normalize(); up.crossVectors(n, q).normalize();
      for (let i = 0; i <= Q; i++) { const w = i / Q * TURN, c = p.clone().addScaledVector(n, cos(w) * thick).addScaledVector(up, sin(w) * thick); add([c.x, c.y, c.z], 0.02 + 0.46 * abs(((k / S * 2) % 1) * 2 - 1), 0.012 + 0.056 * (0.5 + 0.5 * sin(w))); }
    }
    for (let k = 0; k < S; k++) for (let i = 0; i < Q; i++) { const a = first + k * (Q + 1) + i, d = a + Q + 1; index.push(a, d, a + 1, a + 1, d, d + 1); }
  }
  for (const [a, t, wide, colour] of h.gems ?? []) {
    p.fromArray(side(a, t)); q.fromArray(side(a + 0.05, t)).sub(p).normalize(); up.fromArray(side(a, t + 0.05)).sub(p).normalize(); n.crossVectors(q, up).normalize();
    const N = 14, deep = new THREE.Color(colour).multiplyScalar(0.45), stone = new THREE.Color(colour), lit = stone.clone().lerp(white, 0.55);
    const dome = (rows: readonly (readonly [r: number, out: number])[], gold: boolean) => {
      const first = pos.length / 3; rows.forEach(([r, f], j) => { for (let i = 0; i <= N; i++) { const w = i / N * TURN, c = p.clone().addScaledVector(n, f * wide).addScaledVector(q, cos(w) * r * wide).addScaledVector(up, sin(w) * r * wide * 1.05); if (gold) add([c.x, c.y, c.z], 0.02 + 0.4 * abs(i / N * 2 - 1), 0.02 + 0.045 * j / (rows.length - 1)); else add([c.x, c.y, c.z], 0.75, 0.04, j === 0 ? deep : sin(w) - cos(w) > 0.9 && j === 2 ? lit : j < 2 ? deep.clone().lerp(stone, 0.6) : stone); } }); net(first, N, rows.length - 1);
    };
    dome([[1.45, 0], [1.4, 0.3], [1.18, 0.42], [0.98, 0.2]], true); dome([[1, 0.15], [0.93, 0.42], [0.62, 0.68], [0, 0.78]], false);
  }
  const g = onHead(m, size, pos, uv, index); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(tint), 3));
  const N = g.getAttribute('normal'); for (let r = 0; r <= R; r++) { const a = out + r * (S + 1), b = a + S; p.fromBufferAttribute(N, a).add(q.fromBufferAttribute(N, b)).normalize(); N.setXYZ(a, p.x, p.y, p.z); N.setXYZ(b, p.x, p.y, p.z); } // (no crease up the back, where it meets itself)
  return g;
}
/** The leper gnomes' diving helmet (`diver`), drawn for him rather than laid round his head like the rest: a copper dome on a gold foot, a round window alight in
 *  an eight-sided ring with a grille under it, a stepped valve over each ear, a fin along the top and an aerial at the back. The window by itself, for it glows. */
function diver(m: THREE.SkinnedMesh, main: string, trim: string, glass: string): { shell: THREE.BufferGeometry; window: THREE.BufferGeometry } {
  type C = readonly [number, number, number]; const rgb = (c: string, k = 1): C => { const q = new THREE.Color(c); if (k <= 1) q.multiplyScalar(k ** 1.2); else q.lerp(new THREE.Color(c === trim ? 0xffe67a : c === glass ? 0xb8ff70 : 0xff8a4c), min(1, (k - 1) * 0.8)); return [q.r, q.g, q.b]; } /* (lit: towards its own warm light, never white) */, pos: number[] = [], tint: number[] = [], index: number[] = [];
  const red = main, gold = trim, pale = '#f4dc78', put = (p: Point, c: C) => (pos.push(...p), tint.push(...c), pos.length / 3 - 1), blend = (a: C, b: C, t: number): C => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
  const grid = (rows: number, across: number, at: (r: number, k: number) => [Point, C]) => { const first = pos.length / 3; for (let r = 0; r <= rows; r++) for (let k = 0; k <= across; k++) put(...at(r, k)); for (let r = 0; r < rows; r++) for (let k = 0; k < across; k++) { const a = first + r * (across + 1) + k, d = a + across + 1; index.push(a, a + 1, d, a + 1, d + 1, d); } };
  /** Turned round an axis from `c`: its outline as [how far along, how far out, how light], each face flat if it has few sides. */
  const turned = (c: Point, axis: Point, line: readonly (readonly [number, number, string, number])[], sides: number, twist = 0) => {
    const d = new THREE.Vector3(...axis).normalize(), u = new THREE.Vector3(0, 1, 0).addScaledVector(d, -d.y); if (u.lengthSq() < 0.01) u.set(0, 0, 1); u.normalize(); const v = new THREE.Vector3().crossVectors(d, u), q = new THREE.Vector3();
    const where = (t: number, r: number, k: number): Point => { const w = (k / sides) * TURN + twist; q.set(...c).addScaledVector(d, t).addScaledVector(u, cos(w) * r).addScaledVector(v, sin(w) * r); return [q.x, q.y, q.z]; };
    for (let i = 0; i < line.length - 1; i++) for (let k = 0; k < sides; k++) { const [t0, r0, c0, k0] = line[i], [t1, r1, c1, k1] = line[i + 1], worn = 0.9 + 0.2 * abs(sin(k * 2.4 + i)); const a = put(where(t0, r0, k), rgb(c0, k0 * worn)), b = put(where(t0, r0, k + 1), rgb(c0, k0 * worn)), e = put(where(t1, r1, k + 1), rgb(c1, k1 * worn)), f = put(where(t1, r1, k), rgb(c1, k1 * worn)); index.push(a, f, b, b, f, e); }
  };
  const S = 96, R = 56, foot = (a: number) => 0.02 + 0.09 * (1 - cos(a)) / 2, seam = (a: number) => { const back = (1 - cos(a)) / 2; return mix(0.4, 0.2, ease(back, 0.1, 0.8)) + 0.035 * cos(a * 6) * (1 - back); };
  const dome = (a: number, y: number): Point => { const h = (y - 0.52) / (y > 0.52 ? 0.56 : 0.72), out = Math.sqrt(max(0, 1 - h * h)), f = y < 0.3 ? 1 - 0.35 * ((0.3 - y) / 0.3) ** 2 : 1; return [sin(a) * out * 0.55 * f, y, 0.0 + cos(a) * out * 0.58 * f]; };
  grid(R, S, (r, k) => { // (the dome: darker round its middle, bright on the crown, streaked; below the seam gold, with a dark line and a rolled edge between)
    const a = (k / S - 0.5) * TURN, y = r <= 20 ? mix(foot(a), seam(a) - 0.05, r / 20) : r <= 28 ? seam(a) - 0.05 + 0.0125 * (r - 20) : mix(seam(a) + 0.05, 1.08, sin(((r - 28) / (R - 28)) * PI / 2)), e = y - seam(a), p = dome(a, y), streak = 0.5 + 0.5 * sin(a * 9 + 3 * sin(y * 9)) * sin(y * 13 + a * 2), up = ease(y, 0.62, 1.05);
    const cop = blend(rgb(red, 0.42 + 0.3 * streak), rgb(red, 1.0 + 0.55 * up + 0.2 * streak), 0.35 + 0.65 * up), au = blend(rgb(gold, 0.9 + 0.3 * streak), rgb(gold, 1.5), ease(e, -0.26, -0.03)), lip = max(0, 1 - abs(e + 0.02) / 0.035);
    p[0] *= 1 + 0.045 * lip + (e < 0 ? 0.02 : 0); p[2] *= 1 + 0.045 * lip + (e < 0 ? 0.02 : 0); return [p, e < -0.045 ? au : e < 0.012 ? rgb(gold, 1.5) : e < 0.05 ? rgb(red, 0.22) : cop];
  });
  grid(5, S, (r, k) => { // (its collar, flaring out over the chest, lower before than behind, and pale within)
    const a = (k / S - 0.5) * TURN, t = [0, 0.55, 1, 1, 0.55, 0][r], inner = r > 2, y0 = foot(a), [x, , z] = dome(a, y0), g = 1 + t * 0.62 - (inner ? 0.05 : 0); return [[x * g, y0 + (inner ? 0.0 : 0.015) - t * mix(0.17, 0.06, (1 - cos(a)) / 2), z * g + 0.1 * t * max(0, cos(a))], inner ? rgb(pale, 0.95 - 0.3 * (1 - t)) : rgb(gold, 0.6 + 1.0 * t)];
  });
  const eye: Point = [0, 0.6, 0.5], fwd: Point = [0, 0.02, 1];
  turned(eye, fwd, [[-0.06, 0.32, gold, 0.5], [0.07, 0.32, gold, 0.95], [0.105, 0.295, gold, 1.6], [0.105, 0.258, gold, 1.15]], 8, PI / 8);
  turned(eye, fwd, [[0.103, 0.275, gold, 1.2], [0.105, 0.246, gold, 0.9], [0.112, 0.244, '#a8aca0', 1], [0.112, 0.226, '#7c8474', 0.8], [0.06, 0.222, '#50584c', 0.6]], 28);
  turned([0, 0.225, 0.5], [0, -0.12, 1], [[-0.08, 0.15, gold, 0.45], [0.075, 0.15, gold, 0.9], [0.1, 0.13, gold, 1.7], [0.1, 0.105, gold, 1.0], [0.08, 0.1, gold, 0.4], [0.085, 0, gold, 0.55]], 10);
  for (let i = -2; i <= 2; i++) turned([0.034 * i, 0.225 - 0.08 * Math.sqrt(1 - (i / 3) ** 2), 0.59], [0, 1, 0.12], [[0, 0.011, gold, 1.1], [0.16 * Math.sqrt(1 - (i / 3) ** 2), 0.011, gold, 1.7]], 5); // (the grille's bars)
  for (const s of [-1, 1]) turned([0.5 * s, 0.58, 0.03], [s, 0, 0], [[-0.05, 0.215, gold, 0.5], [0.07, 0.215, gold, 0.9], [0.095, 0.19, gold, 1.6], [0.095, 0.16, gold, 0.8], [0.075, 0.15, red, 0.5], [0.13, 0.13, red, 1.5], [0.15, 0.095, red, 1.1], [0.15, 0.088, gold, 0.6], [0.185, 0.085, gold, 1.5], [0.19, 0.06, red, 0.9], [0.235, 0.05, red, 1.5], [0.25, 0.024, gold, 1.2], [0.275, 0.0, gold, 1.8]], 8, PI / 8);
  // (the fin: a wedge, sheer before and swept up to a point behind, edged in gold)
  const fin: readonly (readonly [z: number, y: number])[] = [[0.4, 0.9], [0.34, 1.2], [-0.14, 1.42], [0.0, 1.03]], wide = [0.075, 0.022, 0.006, 0.05];
  const lift = (i: number, s: number, k: number): Point => { const cz = 0.16, cy = 1.1; return [wide[i] * s * (k < 1 ? 1.15 : 1), cy + (fin[i][1] - cy) * k, cz + (fin[i][0] - cz) * k]; };
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { // (each side: gold round the rim, red in the middle)
    const j = (i + 1) % 4, edge = i < 2, inn = 0.84, A = lift(i, s, 1), B = lift(j, s, 1), D = lift(i, s, inn), E = lift(j, s, inn), c = edge ? rgb(gold, 1.35) : rgb(red, 0.6), q = [put(A, c), put(B, c), put(E, c), put(D, c)], w = [put(D, rgb(red, i === 1 ? 1.25 : 0.6)), put(E, rgb(red, j === 2 ? 1.35 : 0.7)), put([0.03 * s, 1.1, 0.16], rgb(red, 0.95))];
    if (s > 0) index.push(q[0], q[1], q[2], q[0], q[2], q[3], w[0], w[1], w[2]); else index.push(q[0], q[2], q[1], q[0], q[3], q[2], w[0], w[2], w[1]);
  }
  for (let i = 0; i < 2; i++) { const l = lift(i, -1, 1), r = lift(i, 1, 1), l1 = lift(i + 1, -1, 1), r1 = lift(i + 1, 1, 1), c = rgb(gold, 1.7), q = [put(l, c), put(r, c), put(r1, c), put(l1, c)]; index.push(q[0], q[1], q[2], q[0], q[2], q[3]); } // (its leading edges)
  { const l = lift(2, -1, 1), r = lift(2, 1, 1), r1 = lift(3, 1, 1), l1 = lift(3, -1, 1), c = rgb(red, 0.6), q = [put(l, c), put(r, c), put(r1, c), put(l1, c)]; index.push(q[0], q[1], q[2], q[0], q[2], q[3]); }
  const root: Point = [0.24, 0.93, -0.27], lean: Point = [0.36, 0.6, -0.72];
  turned(root, lean, [[-0.05, 0.1, gold, 0.5], [0.05, 0.1, gold, 1.3], [0.06, 0.075, gold, 0.7], [0.1, 0.06, gold, 1.5], [0.12, 0.02, gold, 0.8], [0.12, 0.024, gold, 1.2], [0.58, 0.013, gold, 1.6]], 8);
  turned(root, lean, [[0.55, 0.0, gold, 0.6], [0.565, 0.034, gold, 0.8], [0.595, 0.045, gold, 1.4], [0.625, 0.034, gold, 1.8], [0.64, 0, gold, 1.9]], 8);
  const uv = (n: number) => new Array<number>(n * 2).fill(0.5), done = (p: number[], c: number[], i: number[]) => { const g = onHead(m, 1, p, uv(p.length / 3), i); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(c), 3)); return g; };
  const shell = done(pos, tint, index); pos.length = tint.length = index.length = 0;
  grid(6, 28, (r, k) => { const w = (k / 28) * TURN, t = r / 6; return [[-sin(w) * 0.232 * t, eye[1] + cos(w) * 0.232 * t, eye[2] + 0.075 + 0.05 * (1 - t * t)], blend(rgb(glass, 1.75), rgb(glass, 0.3), t ** 1.8)]; }); // (brightest in the middle)
  return { shell, window: done(pos, tint, index) };
}
/** Puts the diving helmet on: his head's all inside it, so it isn't drawn. */
function dive(f: Figure, m: THREE.SkinnedMesh, main: string, trim: string, glass = '18c81c') {
  const bone = headOf(m);
  f.body.traverse(o => { // (by its layers, not `visible`, which would take the helmet hung under it too; whatever's all on his head's bone is his hair or his ears)
    const h = o as THREE.SkinnedMesh; if (!h.isSkinnedMesh || h.name === 'Hat') return;
    const j = h.geometry.getAttribute('skinIndex'), w = h.geometry.getAttribute('skinWeight'), its = h.skeleton.bones.indexOf(m.skeleton.bones[bone]); let all = true;
    for (let i = 0; all && i < j.count; i += 7) all = j.getX(i) === its && w.getX(i) > 0.6;
    if (all) h.layers.disableAll();
  });
  if (f.body.getObjectByName('Hat')) return;
  const { shell, window } = diver(m, `#${main}`, `#${trim}`, `#${glass}`), y = m.geometry.getAttribute('paintY');
  const metal = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, metalness: 0.15, side: THREE.DoubleSide }), lit = new THREE.MeshStandardMaterial({ vertexColors: true, color: 0x6a6a6a, emissive: `#${glass}`, emissiveIntensity: 0.28, roughness: 0.3, side: THREE.DoubleSide });
  metal.name = 'hat_metal'; lit.name = 'hat_window';
  if (y) { const n = shell.getAttribute('position').count; shell.setAttribute('paintY', new THREE.BufferAttribute(new Float32Array(n).fill(y.getX(Math.floor(y.count * 0.7))), 1)); shell.setAttribute('paintP', shell.getAttribute('position').clone()); metal.userData.fig = true; keepPaint(metal); }
  for (const [g, mat] of [[shell, metal], [window, lit]] as const) { f.materials.push(mat); const on = new THREE.SkinnedMesh(g, mat); on.name = 'Hat'; on.castShadow = mat === metal; on.frustumCulled = false; on.bind(m.skeleton, m.bindMatrix); on.position.copy(m.position); on.quaternion.copy(m.quaternion); on.scale.copy(m.scale); m.parent!.add(on); }
}
/** A hat (`mitre a01c18 d8a43c`: its shape, its colour and its trim's) on the head he has. */
export function hatted(f: Figure, hat: string) {
  let m: THREE.SkinnedMesh | undefined; f.body.traverse(o => { const h = o as THREE.SkinnedMesh; if (h.isSkinnedMesh && h.name === 'Face') m ??= h; });
  if (!m) return;
  if (hat.startsWith('diver ')) { const [, main, trim, glass] = hat.split(' '); dive(f, m, main, trim, glass); return; }
  f.body.traverse(o => { // (his hair is pressed in under its band)
    const h = o as THREE.SkinnedMesh; if (!h.isSkinnedMesh || /^(Face|Hat|Beard)$/.test(h.name) || !/_Head/.test(h.name + (h.parent?.name ?? '')) || headOf(h) < 0 || h.geometry.userData.pressed) return; // (a head put back as it was by dressing him again is pressed again)
    const P = h.geometry.getAttribute('position'), by = toHead(h), back = by.clone().invert(), v = new THREE.Vector3(), to = new Float32Array(P.count * 3);
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(by); const k = ease(v.y, 0.42, 0.52); const r = ((abs(v.x) / 0.355) ** 2.5 + (abs(v.z - 0.02) / 0.42) ** 2.5) ** 0.4, on = mix(1, min(1, 0.84 / r), k); (v.z < -0.43 ? v.set(0, 0.5, 0) /* (a tail of hair) */ : v.set(v.x * on, min(v.y, 0.56), 0.02 + (v.z - 0.02) * on)).applyMatrix4(back).toArray(to, i * 3); }
    h.geometry = h.geometry.clone(); h.geometry.setAttribute('position', new THREE.BufferAttribute(to, 3)); h.geometry.userData = { ...h.geometry.userData, pressed: true }; // (a copy's are the same as its own until then)
  });
  if (f.body.getObjectByName('Hat')) return;
  const [shape, main, trim] = hat.split(' '), h: Hat = HATS[shape as keyof typeof HATS]; let map = cloths.get(hat);
  if (!map) { const p = new Brush(); h.paint(p, `#${main}`, `#${trim}`); p.foot(`#${trim}`); map = new THREE.CanvasTexture(p.canvas); map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = 4; cloths.set(hat, map); }
  const g = shaped(m, h, `#${main}`, /orc/.test(f.key) ? 0.9 : 1), n = g.getAttribute('position').count, mat = new THREE.MeshStandardMaterial({ map, vertexColors: true, roughness: 0.75, side: THREE.DoubleSide }); mat.name = 'hat_cloth';
  const y = m.geometry.getAttribute('paintY'); // (put on a figure already painted: the grain by the face's own place, as a beard's)
  if (y) { g.setAttribute('paintY', new THREE.BufferAttribute(new Float32Array(n).fill(y.getX(Math.floor(y.count * 0.7))), 1)); g.setAttribute('paintP', g.getAttribute('position').clone()); mat.userData.fig = true; keepPaint(mat); }
  f.materials.push(mat);
  const on = new THREE.SkinnedMesh(g, mat); on.name = 'Hat'; on.castShadow = true; on.frustumCulled = false; on.bind(m.skeleton, m.bindMatrix); on.position.copy(m.position); on.quaternion.copy(m.quaternion); on.scale.copy(m.scale); m.parent!.add(on);
}
