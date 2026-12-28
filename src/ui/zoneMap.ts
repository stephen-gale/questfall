// The zone's map (Steve 2026-12-26: "see how Questie does it"): the land painted as WoW's own maps are, its town
// named (the rest as you tap them: Steve 2026-12-27, "All the names makes it look very busy"), and over it what Questie puts there: a small picture at each stand of a quest's mobs or things, by what you do
// (a sword to slay, a bag to collect, a cog to use, a glass to find, a skull for a boss), a colour to each quest. Tapping one
// says what it's for; picking a quest in the list under it fades the others.
import { FAR_LOOK } from './farLooks';
import { AREA, glyphMark, mark, arrow, soft, type Goal, type Mark, type MiniMap } from './minimap';
import { asset } from './asset';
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
  const land = field(W, H, (i, j) => { const k = key(i, j); return (d.open.has(k) || d.water.has(k) || d.lava.has(k) || d.road?.has(k) === true) && !(d.gully?.has(k) && d.lava.has(k)); }, r);
  const hot = d.gully ? new Set([...d.lava].filter(k => !d.gully!.has(k))) : d.lava;
  const water = of(new Set([...d.water, ...hot]), r), deep = of(hot, built ? 3 : 4), road = built ? null : of(d.road, 3), deck = of(d.deck, 3), woods = of(d.woods, 4), patch = other ? of(d.patch, 5) : null;
  const wet = tar.size ? WET.tar : d.kind === 'cove' ? WET.cove : WET.shallow, far = d.deep.size ? WET.deep : d.kind === 'felwood' || d.zone === 'shadowmoon' || d.zone === 'naxxramas' ? WET.fel : WET.lava;
  const open = rgb(c.open), shut = rgb(c.shut), two = rgb(other ?? c.open), wetC = rgb(wet), farC = rgb(far), pale = lum(c.open) > 150, track = rgb(pale ? '#8f6c42' : '#d3b680'), shore = rgb(pale ? '#fff2d0' : '#d9c890');
  // Broad light and dark over the ground, and a fine grain.
  const rnd = dice(7), gw = Math.ceil((w + h) / 40) + 3, lie = Float32Array.from({ length: gw * gw }, rnd); // (its lattice lies askew, so it never shows)
  const o = canvas(w, h), g = o.getContext('2d')!, im = g.createImageData(w, h), px = im.data;
  for (let y = 0, n = 0; y < h; y++) for (let x = 0; x < w; x++, n++) {
    const fx = (x * 0.8 + y * 0.6) / 40, fy = (y * 0.8 - x * 0.6 + w * 0.6) / 40, i = fx | 0, j = fy | 0, u = ease(fx - i, 0, 1), v = ease(fy - j, 0, 1), q = j * gw + i;
    const wide = lie[q] * (1 - u) * (1 - v) + lie[q + 1] * u * (1 - v) + lie[q + gw] * (1 - u) * v + lie[q + gw + 1] * u * v;
    const isLand = ease(land[n], 0.42, 0.56), wo = woods ? ease(woods[n], 0.35, 0.65) * 0.55 : 0, pa = patch ? ease(patch[n], 0.35, 0.65) : 0;
    const over = deck ? 1 - ease(deck[n], 0.3, 0.45) : 1, wa = over * (water ? ease(water[n], 0.44, 0.56) : 0), sh = water && !built ? ease(water[n], 0.12, 0.46) * 0.55 : 0, de = deep ? over * ease(deep[n], 0.45, built ? 0.55 : 0.9) : 0, ro = road ? ease(road[n], 0.26, 0.42) * (1 - wa) : 0;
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

/** The painted pictures (public/map/, scripts/icons/mapmarks.py), asked for as the map's first made. */
export const MAP_ICONS = ['slay', 'loot', 'use', 'find', 'boss', 'flight', 'stone', 'learn'] as const;
export type MapIcon = (typeof MAP_ICONS)[number];
const pictures = new Map<MapIcon, HTMLImageElement>();
/** Once they're all here (the list under the map keeps copies of its medals). */
let ready: Promise<unknown> | null = null;
export const mapIcons = () => ready ??= Promise.all(MAP_ICONS.map(k => { const i = new Image(); i.src = asset(`map/${k}.webp`); pictures.set(k, i); return i.decode().catch(() => { /* offline and never fetched: its medal shows bare */ }); }));

/** A picture on a medal of its quest's colour in a bright rim, lit from the upper left, `px` across (painted once a size and colour). */
const pins = new Map<string, HTMLCanvasElement>();
export function pinOf(kind: MapIcon, colour: string, px: number) {
  const id = `${kind}${colour}${px}`, held = pins.get(id);
  if (held) return held;
  const c = canvas(px, px), g = c.getContext('2d')!, pic = pictures.get(kind); g.scale(px / 64, px / 64);
  const disc = (r: number, fill: string | CanvasGradient) => { g.fillStyle = fill; g.beginPath(); g.arc(32, 31, r, 0, Math.PI * 2); g.fill(); };
  const rim = g.createLinearGradient(14, 8, 50, 56); rim.addColorStop(0, '#fff8e2'); rim.addColorStop(0.45, colour); rim.addColorStop(1, shade(colour, 0.5));
  g.save(); soft(g, px * 0.09); disc(28, rim); g.restore();
  const face = g.createRadialGradient(26, 22, 3, 32, 32, 26); face.addColorStop(0, shade(colour, 0.62)); face.addColorStop(1, shade(colour, 0.24)); disc(24, face);
  if (pic?.naturalWidth) { g.imageSmoothingQuality = 'high'; g.save(); soft(g, px * 0.06); g.drawImage(pic, 12.5, 11.5, 39, 39); /* (clear of the rim all round: Steve 2026-12-27) */ g.restore(); pins.set(id, c); }
  return c;
}

const PIN = 29, NAME = 14; // css px
const boxes = (a: number[], b: number[]) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));

export class ZoneMap {
  private land: { seed: number; img: HTMLCanvasElement } | null = null;
  private under: { id: string; img: HTMLCanvasElement } | null = null;
  private taken: number[][] = []; // (the town's name, its box, for the pictures to keep off)
  /** What was last drawn, for a tap. */
  spots: Spot[] = [];
  constructor(private el: HTMLCanvasElement, private mini: MiniMap) { void mapIcons(); }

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
    const put = (kind: MapIcon, colour: string, x: number, y: number) => g.drawImage(pinOf(kind, colour, Math.round(PIN * dpr)), x - PIN / 2, y - PIN / 2, PIN, PIN);
    for (const m of marks) {
      let x = X(m.x), y = Y(m.z);
      if (m.kind === 'board') { // (a hand-in's ?: bigger, and clear of the flight master's medal, which stands a few px off)
        const f = marks.find(o => o.kind === 'flight'), dx = f ? x - X(f.x) : 0, dy = f ? y - Y(f.z) : 0, clear = PIN * 0.85;
        if (f && Math.hypot(dx, dy) < clear) x += (dx > 0 ? 1 : -1) * (Math.sqrt(clear ** 2 - dy ** 2) - Math.abs(dx));
        mark(g, x, y - 3, 15, m); this.spots.push({ x, y, mark: m }); continue;
      }
      const kind = m.kind === 'flight' ? 'flight' : m.glyph === '◆' ? 'stone' : m.glyph === '+' ? 'learn' : null;
      if (kind) put(kind, kind === 'flight' && m.colour === '#ffd200' ? '#b9a88a' : m.colour, x, y); else mark(g, x, y, 13, m);
      this.spots.push({ x, y, mark: m });
    }
    for (const o of goals) {
      if (o.glyph) { glyphMark(g, X(o.x), Y(o.z), 24, o.glyph); continue; }
      put('boss', '#d8482e', X(o.x), Y(o.z));
    }
    arrow(g, X(p.x), Y(p.z), 1.5, facing, 0);
  }

  /** What stays put: the land, what's not been found, the towns and the town's name (drawn again only when one of them changes). */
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
    // (The town's name alone, under it; a dungeon's way in needs none.)
    const q = d && !d.dungeon ? fog.all[0] : undefined;
    if (q) {
      const half = g.measureText(q.name).width / 2 + 2, tall = NAME * 0.6, x = Math.max(half + 3, Math.min(w / dpr - half - 3, X(q.x))), y = Y(q.z) + (Y(q.z) + 24 + tall > h / dpr ? -24 : 24);
      this.taken.push([x - half, y - tall, x + half, y + tall]);
      g.save(); g.shadowColor = '#000'; g.shadowBlur = 4 * dpr; g.fillStyle = '#f0cf80'; for (let m = 0; m < 3; m++) g.fillText(q.name, x, y); g.restore();
    }
    return o;
  }

  /** The place under a tap, if it's been found (none in a city). */
  placeUnder(x: number, y: number, fog: { all: Place[]; hidden: Place[] }): Place | null {
    const b = this.mini.bounds, k = this.el.clientWidth / (b.x1 - b.x0), at = { x: b.x0 + x / k, z: b.z0 + y / k };
    const near = fog.all.reduce<Place | null>((a, q) => !a || Math.hypot(q.x - at.x, q.z - at.z) < Math.hypot(a.x - at.x, a.z - at.z) ? q : a, null);
    return near && !fog.hidden.includes(near) ? near : null;
  }

  /** What's under a tap there (px of the page from the canvas's corner), nearest first. */
  at(x: number, y: number): Spot[] { return this.spots.map(s => ({ s, d: Math.hypot(s.x - x, s.y - y) })).filter(q => q.d < 24).sort((a, b) => a.d - b.d).map(q => q.s); }
}
