// The zone's map (Steve 2026-12-26: "see how Questie does it"): the land painted as WoW's own maps are, its found places
// named, and over it what Questie puts there: a small picture at each stand of a quest's mobs or things, by what you do
// (a sword to slay, a bag to collect, a cog to use, a glass to find, a skull for a boss), a colour to each quest. Tapping one
// says what it's for; picking a quest in the list under it fades the others.
import { FAR_LOOK } from './farLooks';
import { AREA, glyphMark, mark, arrow, soft, type Goal, type Mark, type MiniMap } from './minimap';
import { stands } from './stands';
import { CELL, tarOf, type Cave, type DungeonKind, type Zone } from '../engine/world';
import type { Place } from '../engine/explore';
import type { Vec } from '../engine/types';

export type PinKind = 'slay' | 'loot' | 'use' | 'find' | 'boss';
/** A quest's places on the map: `k` its giver's index. */
export interface QuestPins { k: number; kind: PinKind; colour: string; spots: Vec[] }
/** What's drawn where, in px of the page from the canvas's corner, for a tap to find. */
export interface Spot { x: number; y: number; k?: number; mark?: Mark }

/** A colour to each quest on the map, in the list's order. */
export const QUEST_COLOURS = ['#f0b93c', '#59b4f0', '#d987ea', '#6fd68a', '#f08a5a', '#e6dcc0'];

const S = 8; // painted px a cell
const WET = { shallow: '#6aa9b0', cove: '#8ccfc8', deep: '#2f6f92', tar: '#141010', lava: '#d8601e', fel: '#5cc83a' };
/** Whose edges are bare rock; the rest are wooded. */
const ROCKY = new Set<DungeonKind>(['cave', 'crypt', 'desert', 'snow', 'peaks', 'canyons', 'barrens', 'crater']);

const rgb = (h: string) => { const n = parseInt(h.slice(1, 7), 16); return [n >> 16, n >> 8 & 255, n & 255] as const; };
const lum = (h: string) => { const [r, g, b] = rgb(h); return 0.3 * r + 0.59 * g + 0.11 * b; };
const shade = (h: string, by: number) => `rgb(${rgb(h).map(v => Math.max(0, Math.min(255, Math.round(v * by)))).join()})`;
const ease = (v: number, a: number, b: number) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
/** The same scatter every time. */
const dice = (seed: number) => () => (seed = seed * 16807 % 2147483647) / 2147483647;

/** Cells as a soft field, 0 to 1, a value a painted px: their steps rounded off by `r` px (twice). */
function field(W: number, H: number, test: (i: number, j: number) => boolean, r: number) {
  const w = W * S, h = H * S; let a = new Float32Array(w * h), b = new Float32Array(w * h);
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (test(i, j)) for (let y = j * S; y < (j + 1) * S; y++) a.fill(1, y * w + i * S, y * w + (i + 1) * S);
  const run = (n: number, len: number, step: number, line: number) => {
    for (let l = 0; l < n; l++) {
      const o = l * line, at = (i: number) => a[o + Math.max(0, Math.min(len - 1, i)) * step]; let sum = 0;
      for (let i = -r; i <= r; i++) sum += at(i);
      for (let i = 0; i < len; i++) { b[o + i * step] = sum / (2 * r + 1); sum += at(i + r + 1) - at(i - r); }
    }
    [a, b] = [b, a];
  };
  for (let n = 0; n < 2; n++) { run(h, w, 1, w); run(w, h, w, 1); }
  return a;
}
const canvas = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

/** A tree's crown, or a crag, from above: drawn once a zone and stamped over what can't be walked. */
function stamp(rock: boolean, colour: string) {
  const c = canvas(48, 48), g = c.getContext('2d')!, l = Math.max(0.9, 34 / Math.max(20, lum(colour)));
  if (rock) {
    const face = (pts: number[][], by: number) => { g.fillStyle = shade(colour, by * l); g.beginPath(); for (const [x, y] of pts) g.lineTo(x, y); g.fill(); };
    face([[4, 42], [22, 6], [27, 24], [24, 42]], 1.75); face([[22, 6], [45, 42], [24, 42], [27, 24]], 0.8);
  } else {
    const r = g.createRadialGradient(18, 15, 1, 24, 24, 21); r.addColorStop(0, shade(colour, 2.1 * l)); r.addColorStop(0.6, shade(colour, 1.3 * l)); r.addColorStop(1, shade(colour, 0.7 * l));
    g.fillStyle = r; g.beginPath(); g.arc(24, 24, 20, 0, Math.PI * 2); g.fill();
  }
  return c;
}

/** A zone's land from above, painted: `S` px to every cell of its box. */
function paintLand(d: Cave) {
  const W = d.box.cx1 - d.box.cx0 + 1, H = d.box.cz1 - d.box.cz0 + 1, w = W * S, h = H * S, built = !!d.dungeon, tar = tarOf(d);
  const key = (i: number, j: number) => `${i + d.box.cx0},${j + d.box.cz0}`, of = (set: Set<string> | undefined, r: number) => set?.size ? field(W, H, (i, j) => set.has(key(i, j)), r) : null;
  const c = FAR_LOOK[d.zone]?.map ?? AREA[d.kind], other = FAR_LOOK[d.zone]?.patch?.map, r = built ? 3 : 5;
  const land = field(W, H, (i, j) => { const k = key(i, j); return d.open.has(k) || d.water.has(k) || d.lava.has(k) || d.road?.has(k) === true; }, r);
  const water = of(new Set([...d.water, ...d.lava]), r), deep = of(d.lava, built ? 3 : 4), road = built ? null : of(d.road, 3), woods = of(d.woods, 4), patch = other ? of(d.patch, 5) : null;
  const wet = tar.size ? WET.tar : d.kind === 'cove' ? WET.cove : WET.shallow, far = d.deep.size ? WET.deep : d.kind === 'felwood' || d.zone === 'shadowmoon' ? WET.fel : WET.lava;
  const open = rgb(c.open), shut = rgb(c.shut), two = rgb(other ?? c.open), wetC = rgb(wet), farC = rgb(far), pale = lum(c.open) > 150, track = rgb(pale ? '#8f6c42' : '#d3b680'), shore = rgb(pale ? '#fff2d0' : '#d9c890');
  // Broad light and dark over the ground, and a fine grain.
  const rnd = dice(7), gw = Math.ceil((w + h) / 40) + 3, lie = Float32Array.from({ length: gw * gw }, rnd); // (its lattice lies askew, so it never shows)
  const o = canvas(w, h), g = o.getContext('2d')!, im = g.createImageData(w, h), px = im.data;
  for (let y = 0, n = 0; y < h; y++) for (let x = 0; x < w; x++, n++) {
    const fx = (x * 0.8 + y * 0.6) / 40, fy = (y * 0.8 - x * 0.6 + w * 0.6) / 40, i = fx | 0, j = fy | 0, u = ease(fx - i, 0, 1), v = ease(fy - j, 0, 1), q = j * gw + i;
    const wide = lie[q] * (1 - u) * (1 - v) + lie[q + 1] * u * (1 - v) + lie[q + gw] * (1 - u) * v + lie[q + gw + 1] * u * v;
    const isLand = ease(land[n], 0.42, 0.56), wo = woods ? ease(woods[n], 0.35, 0.65) * 0.55 : 0, pa = patch ? ease(patch[n], 0.35, 0.65) : 0;
    const wa = water ? ease(water[n], 0.44, 0.56) : 0, sh = water && !built ? ease(water[n], 0.12, 0.46) * 0.55 : 0, de = deep ? ease(deep[n], 0.45, built ? 0.55 : 0.9) : 0, ro = road ? ease(road[n], 0.26, 0.42) * (1 - wa) : 0;
    const light = (0.84 + wide * 0.32) * (0.97 + rnd() * 0.06) * (built ? 1 : 0.8 + 0.2 * ease(land[n], 0.5, 0.95));
    for (let k = 0; k < 3; k++) {
      let on = open[k] + (two[k] - open[k]) * pa; on += (shut[k] - on) * wo; on *= light;
      on += (shore[k] - on) * sh; on += (track[k] - on) * ro;
      on += (wetC[k] * (0.94 + wide * 0.12) - on) * wa; on += (farC[k] * (0.9 + wide * 0.2) - on) * de;
      px[n * 4 + k] = shut[k] * (0.9 + wide * 0.2) + (on - shut[k] * (0.9 + wide * 0.2)) * isLand;
    }
    px[n * 4 + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  if (built) return o;
  // What grows or stands where you can't walk (and, thinner, in the woods you can).
  const rock = ROCKY.has(d.kind), one = stamp(rock, c.shut);
  for (let y = 8; y < h; y += 13) for (let x = 6; x < w; x += 13) {
    const a = x + (rnd() - 0.5) * 9, b = y + (rnd() - 0.5) * 8, size = 14 + rnd() * 9, n = Math.min(h - 1, Math.max(0, b | 0)) * w + Math.min(w - 1, Math.max(0, a | 0));
    if (land[n] < 0.14 || woods && woods[n] > 0.6 && rnd() < 0.5) g.drawImage(one, a - size / 2, b - size / 2, size, size);
  }
  return o;
}

/** What's not been found yet, dimmed (as WoW's unexplored map; the marks still show on it): three cells to a px, scaled up soft. */
function paintFog(d: Cave, all: Place[], hidden: Place[]) {
  const by = 3, W = Math.ceil((d.box.cx1 - d.box.cx0 + 1) / by), H = Math.ceil((d.box.cz1 - d.box.cz0 + 1) / by), o = canvas(W, H), g = o.getContext('2d')!, dark = new Set(hidden);
  g.fillStyle = '#4a4b48b8';
  for (let i = 0; i < W; i++) for (let j = 0; j < H; j++) {
    const x = (d.box.cx0 + (i + 0.5) * by) * CELL, z = (d.box.cz0 + (j + 0.5) * by) * CELL; let best = all[0], bd = Infinity;
    for (const q of all) { const e = (q.x - x) ** 2 + (q.z - z) ** 2; if (e < bd) { bd = e; best = q; } }
    if (dark.has(best)) g.fillRect(i, j, 1, 1);
  }
  return o;
}

/** A quest's picture, `px` across, on a soft light of its colour (painted once a size and colour). */
const pins = new Map<string, HTMLCanvasElement>();
export function pinOf(kind: PinKind, colour: string, px: number) {
  const id = `${kind}${colour}${px}`; let c = pins.get(id);
  if (c) return c;
  c = canvas(px, px); pins.set(id, c);
  const g = c.getContext('2d')!; g.scale(px / 32, px / 32);
  const glow = g.createRadialGradient(16, 16, 5, 16, 16, 16); glow.addColorStop(0, colour); glow.addColorStop(0.45, `${colour}d0`); glow.addColorStop(1, `${colour}00`);
  g.fillStyle = glow; g.fillRect(0, 0, 32, 32);
  const metal = (a: string, b: string, y0 = 4, y1 = 28) => { const m = g.createLinearGradient(6, y0, 26, y1); m.addColorStop(0, a); m.addColorStop(1, b); return m; };
  const poly = (fill: string | CanvasGradient, ...p: [number, number][]) => { g.fillStyle = fill; g.beginPath(); for (const [x, y] of p) g.lineTo(x, y); g.closePath(); g.fill(); };
  g.lineCap = g.lineJoin = 'round';
  // (Its shape's shadow first, whole, so the parts over it lie clean.)
  const paint = () => {
    if (kind === 'slay') {
      poly('#f4f8ff', [26.5, 5], [20.5, 7], [10, 18.5], [12, 20.2]); poly('#8296b4', [26.5, 5], [25, 11.5], [13.8, 22], [12, 20.2]);
      g.strokeStyle = metal('#ffe08a', '#a8701c'); g.lineWidth = 3; g.beginPath(); g.moveTo(8.2, 16.6); g.lineTo(15.6, 23.8); g.stroke();
      g.strokeStyle = '#6e3a1c'; g.beginPath(); g.moveTo(11, 21); g.lineTo(7.6, 24.4); g.stroke();
      g.fillStyle = '#ffd76a'; g.beginPath(); g.arc(6.6, 25.4, 2.1, 0, 7); g.fill();
    } else if (kind === 'loot') {
      const b = g.createRadialGradient(13, 16, 1, 16, 19, 10); b.addColorStop(0, '#d39a5e'); b.addColorStop(1, '#6b3d1c');
      g.fillStyle = b; g.beginPath(); g.moveTo(13, 11.5); g.bezierCurveTo(4, 17, 5, 27.5, 16, 27.5); g.bezierCurveTo(27, 27.5, 28, 17, 19, 11.5); g.closePath(); g.fill();
      poly('#a8703e', [11, 5.5], [14, 7], [16, 5], [18.4, 7], [21, 5.5], [19.4, 11], [12.6, 11]);
      g.strokeStyle = '#f0cf72'; g.lineWidth = 2; g.beginPath(); g.moveTo(12.2, 11.2); g.lineTo(19.8, 11.2); g.stroke();
    } else if (kind === 'use') {
      g.fillStyle = metal('#ffdf90', '#8a5a1e'); g.beginPath();
      for (let i = 0; i < 32; i++) { const a = i / 32 * Math.PI * 2, r = i % 4 < 2 ? 11 : 8; g.lineTo(16 + Math.cos(a) * r, 16 + Math.sin(a) * r); }
      g.arc(16, 16, 3.4, 0, Math.PI * 2, true); g.fill('evenodd');
    } else if (kind === 'find') {
      g.strokeStyle = '#8a5426'; g.lineWidth = 4; g.beginPath(); g.moveTo(12, 20); g.lineTo(6.5, 25.5); g.stroke();
      g.fillStyle = metal('#e8f6ff', '#6fa4c4', 6, 20); g.beginPath(); g.arc(18.5, 13, 7, 0, 7); g.fill();
      g.strokeStyle = metal('#ffe39a', '#a06c22'); g.lineWidth = 2.6; g.beginPath(); g.arc(18.5, 13, 7.4, 0, 7); g.stroke();
    } else {
      g.fillStyle = metal('#fffaf0', '#b3a78e'); g.beginPath(); g.arc(16, 13.5, 8.6, 0, 7); g.fill(); g.beginPath(); g.roundRect(11.2, 18, 9.6, 8, 2.5); g.fill();
      g.fillStyle = '#4a1512'; for (const x of [12.4, 19.6]) { g.beginPath(); g.ellipse(x, 14, 2.5, 2.9, 0, 0, 7); g.fill(); }
      poly('#4a1512', [16, 16.6], [17.4, 19.4], [14.6, 19.4]); g.fillRect(13.4, 22, 1, 4); g.fillRect(15.5, 22, 1, 4); g.fillRect(17.6, 22, 1, 4);
    }
  };
  const flat = canvas(px, px), f = flat.getContext('2d')!, over = c.getContext('2d')!; const back = over.getImageData(0, 0, px, px); over.save(); over.setTransform(1, 0, 0, 1, 0, 0); over.clearRect(0, 0, px, px); over.restore();
  paint(); f.drawImage(c, 0, 0); over.putImageData(back, 0, 0);
  over.save(); over.setTransform(1, 0, 0, 1, 0, 0); soft(over, px * 0.12); over.drawImage(flat, 0, 0); over.restore();
  return c;
}

const PIN = 25, NAME = 12.5; // css px
const boxes = (a: number[], b: number[]) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));

export class ZoneMap {
  private land: { seed: number; img: HTMLCanvasElement } | null = null;
  private under: { id: string; img: HTMLCanvasElement } | null = null;
  private taken: number[][] = []; // (the names' boxes, for the pictures to keep off)
  /** What was last drawn, for a tap. */
  spots: Spot[] = [];
  constructor(private el: HTMLCanvasElement, private mini: MiniMap) {}

  /** Its shape, wide to high. */
  shape() { const b = this.mini.bounds; return (b.x1 - b.x0) / (b.z1 - b.z0); }

  draw(seed: number, z: Zone, p: Vec, facing: number, goals: Goal[], marks: Mark[], quests: QuestPins[], pick: number | null, fog: { all: Place[]; hidden: Place[] }) {
    const el = this.el, dpr = Math.min(devicePixelRatio, 2), wide = el.clientWidth, high = el.clientHeight, w = Math.round(wide * dpr), h = Math.round(high * dpr);
    if (!w || !h) return;
    if (el.width !== w || el.height !== h) { el.width = w; el.height = h; }
    const b = this.mini.bounds, k = Math.min(wide / (b.x1 - b.x0), high / (b.z1 - b.z0)), ox = (wide - (b.x1 - b.x0) * k) / 2, oy = (high - (b.z1 - b.z0) * k) / 2;
    const X = (x: number) => ox + (x - b.x0) * k, Y = (y: number) => oy + (y - b.z0) * k;
    const g = el.getContext('2d')!, id = `${seed}:${w}:${h}:${fog.hidden.length}`;
    if (this.under?.id !== id) this.under = { id, img: this.lay(seed, z, w, h, dpr, k, X, Y, fog) };
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, w, h); g.drawImage(this.under.img, 0, 0); g.scale(dpr, dpr);
    this.spots = [];
    // The quests' pictures, the one picked last and the others faded, each kept off the names and one another.
    const boxed = [...this.taken]; const order = pick === null ? quests : [...quests.filter(q => q.k === pick), ...quests.filter(q => q.k !== pick)], drawn: [QuestPins, number, number][] = [];
    for (const q of order) for (const s of stands(q.spots, (PIN + 3) / k)) {
      let best = [X(s.x), Y(s.z)], cost = Infinity;
      for (const [dx, dy] of [[0, 0], [0, -9], [0, 9], [-9, 0], [9, 0], [-13, -13], [13, -13], [-13, 13], [13, 13], [0, -20], [0, 20], [-20, 0], [20, 0]]) {
        const x = Math.max(PIN / 2, Math.min(wide - PIN / 2, X(s.x) + dx)), y = Math.max(PIN / 2, Math.min(high - PIN / 2, Y(s.z) + dy)), r = PIN * 0.4, c = boxed.reduce((t, o) => t + boxes([x - r, y - r, x + r, y + r], o), 0) + Math.hypot(dx, dy) * 1.5;
        if (c < cost) { cost = c; best = [x, y]; }
      }
      const r = PIN * 0.4; boxed.push([best[0] - r, best[1] - r, best[0] + r, best[1] + r]); drawn.push([q, best[0], best[1]]);
    }
    g.imageSmoothingQuality = 'high';
    for (const [q, x, y] of drawn.reverse()) {
      g.globalAlpha = pick === null || pick === q.k ? 1 : 0.3; g.drawImage(pinOf(q.kind, q.colour, Math.round(PIN * dpr)), x - PIN / 2, y - PIN / 2, PIN, PIN); g.globalAlpha = 1;
      this.spots.push({ x, y, k: q.k });
    }
    for (const m of marks) { const x = X(m.x), y = Y(m.z); mark(g, x, y, 13, m); this.spots.push({ x, y, mark: m }); }
    for (const o of goals) {
      if (o.glyph) { glyphMark(g, X(o.x), Y(o.z), 24, o.glyph); continue; }
      // (A boss: above his room's name, if he's standing on it.)
      const x = X(o.x), y = Y(o.z), name = this.taken.find(e => boxes([x - 8, y - 8, x + 8, y + 8], e));
      g.drawImage(pinOf('boss', QUEST_COLOURS[0], Math.round(PIN * dpr)), x - PIN / 2, (name ? Math.max(PIN / 2, name[1] - PIN * 0.4) : y) - PIN / 2, PIN, PIN);
    }
    arrow(g, X(p.x), Y(p.z), 1.5, facing, 0);
  }

  /** What stays put: the land, what's not been found, the towns and the names (drawn again only when one of them changes). */
  private lay(seed: number, z: Zone, w: number, h: number, dpr: number, k: number, X: (x: number) => number, Y: (y: number) => number, fog: { all: Place[]; hidden: Place[] }) {
    const o = canvas(w, h), g = o.getContext('2d')!, d = z.dungeons[0], b = this.mini.bounds, box = [X(b.x0), Y(b.z0), (b.x1 - b.x0) * k, (b.z1 - b.z0) * k] as const;
    g.scale(dpr, dpr); g.imageSmoothingQuality = 'high';
    if (d) {
      if (this.land?.seed !== seed) this.land = { seed, img: paintLand(d) };
      g.drawImage(this.land.img, ...box);
    } else this.mini.ground(g, ...box);
    this.mini.towns(g, X(0), Y(0), k);
    if (d && fog.hidden.length) g.drawImage(paintFog(d, fog.all, fog.hidden), ...box);
    this.taken = [];
    g.font = `${NAME}px Marcellus, serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
    fog.all.forEach((q, n) => {
      if (fog.hidden.includes(q)) return;
      // (On two lines if it's long; moved a little if it would lie over another.)
      const words = q.name.split(' '), cut = words.length > 1 && q.name.length > 10 ? words.slice(1).reduce((a, _, i) => { const l = (m: number) => Math.max(words.slice(0, m).join(' ').length, words.slice(m).join(' ').length); return l(i + 1) < l(a) ? i + 1 : a; }, 1) : 0;
      const lines = cut ? [words.slice(0, cut).join(' '), words.slice(cut).join(' ')] : [q.name], half = Math.max(...lines.map(l => g.measureText(l).width)) / 2 + 2, tall = lines.length * NAME * 0.55 + 1;
      let at = [0, 0], cost = Infinity;
      for (const dy of n ? [0, 12, -12, 24, -24] : [22, -22, 30]) for (const dx of [0, 14, -14, 28, -28]) {
        const x = Math.max(half + 3, Math.min(w / dpr - half - 3, X(q.x) + dx)), y = Math.max(tall + 3, Math.min(h / dpr - tall - 3, Y(q.z) + dy)), c = this.taken.reduce((t, e) => t + boxes([x - half, y - tall, x + half, y + tall], e), 0) * 4 + Math.hypot(dx, dy);
        if (c < cost) { cost = c; at = [x, y]; }
      }
      this.taken.push([at[0] - half, at[1] - tall, at[0] + half, at[1] + tall]);
      g.save(); g.shadowColor = '#000'; g.shadowBlur = 4 * dpr; g.fillStyle = n ? '#f6ecd2' : '#f0cf80';
      lines.forEach((l, i) => { for (let m = 0; m < 3; m++) g.fillText(l, at[0], at[1] + (i - (lines.length - 1) / 2) * NAME * 1.05); }); g.restore();
    });
    return o;
  }

  /** What's under a tap there (px of the page from the canvas's corner), nearest first. */
  at(x: number, y: number): Spot[] { return this.spots.map(s => ({ s, d: Math.hypot(s.x - x, s.y - y) })).filter(q => q.d < 24).sort((a, b) => a.d - b.d).map(q => q.s); }
}
