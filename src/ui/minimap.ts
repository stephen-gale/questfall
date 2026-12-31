// The mini map: a round window in the top-right corner, north always up, the warrior a dot in the middle with an
// arrow the way he faces, showing the paths, the town and the areas round him. The whole world is drawn once per
// world (2 px a metre) and the window just shows the part round him each frame.
import { FAR_LOOK } from './farLooks';
import { CELL, WORLD, sceneKind, townsIn, type Zone, tarOf } from '../engine/world';
import { footprint, type Side, type Town } from '../engine/town';
import { outOfCapital, poolOf } from '../engine/capitals';
import { isCapital } from '../engine/maps';
import { outOf } from '../engine/orgrimar';
import { CAPITAL_LOOKS } from './capitalLook';
import type { Vec } from '../engine/types';
import { GAME_ICONS } from './gameIcons';
import { markTexture } from './folk';
import { pinOf, soft, type MapIcon } from './mapPins';

/** Something else worth going to: loot lying about (its rarity's colour), a quest giver, the bounty board with a quest to hand in, a flight master, a rare elite, a named villain or one of a dungeon's bosses before its last (both 'boss', told by colour). */
export interface Mark { x: number; z: number; kind: 'loot' | 'giver' | 'board' | 'flight' | 'rare' | 'boss' | 'gather' | 'building'; colour: string; glyph?: string; icon?: MapIcon; name?: string; edge?: boolean } // (edge: past the mini map's window, it sits at its edge; icon: a building's picture, on a medal; name: what a tap on the zone's map says)
/** An objective: where to go (a quest giver's shows their ! or ? in place of the sword). */
export type Goal = Vec & { glyph?: string; name?: string }; // (name: a dungeon's last boss's)
/** The medals of a zone's named villains, and of a dungeon's bosses: those before its last, and the last. */
export const VILLAIN = '#c3ccd8', SUB_BOSS = '#d08a3c', LAST_BOSS = '#d8482e';

const PX = 2; // map pixels a metre
const CLOCK = 0.83; // how far down the window the clock starts (#clock in style.css), from its middle (0) to its edge (1)
const SPAN = 126; // metres from the middle to the window's edge (zoomed out: most of the world at a glance)
const FOREST = '#24361f', TOWN = '#b3a78c', WALL = '#4a4236', STREET = '#d2c4a0', ROOF = { shade: '#3c3026', city: '#4f7096', blue: '#5b7898', red: '#9a5440', green: '#6c8450', yellow: '#a88444' }, CANYON = { open: '#c98a5c', edge: '#4e2414', rock: '#7c3e24' };
export const AREA: Record<string, { open: string; shut: string }> = {
  forest: { open: '#5e7a3c', shut: '#24361f' },
  cave: { open: '#77746c', shut: '#26241f' },
  crypt: { open: '#6a7a64', shut: '#1c2420' },
  swamp: { open: '#66753d', shut: '#1e2916' },
  desert: { open: '#d4b26c', shut: '#6e5630' },
  snow: { open: '#e6edf1', shut: '#7d8a93' },
  peaks: { open: '#6a5a52', shut: '#1e1412' },
  haunted: { open: '#5c5468', shut: '#1c1824' },
  plains: { open: '#9cb468', shut: '#3e4e2a' },
  jungle: { open: '#4e6e38', shut: '#14240f' },
  cove: { open: '#e0cc94', shut: '#6a7a40' },
  moonwood: { open: '#4e6a66', shut: '#1c2438' },
  plague: { open: '#6a6448', shut: '#24221a' },
  hinterlands: { open: '#7a9a58', shut: '#3a4634' },
  felwood: { open: '#4a5a2c', shut: '#141a10' },
  canyons: { open: '#c08a58', shut: '#6e321c' },
  crater: { open: '#7e8a44', shut: '#2a2014' },
  barrens: { open: '#c8b070', shut: '#6e5a2a' },
};

/** A road's colour on ground of colour `hex`: a pale dusty track on dark ground, a darker trodden one on pale ground. */
const roadOn = (hex: string) => { const n = parseInt(hex.slice(1), 16), l = 0.3 * (n >> 16) + 0.59 * (n >> 8 & 255) + 0.11 * (n & 255); return l > 150 ? '#8a6a40' : '#b89c68'; };

/** How far the window reaches in a zone with bounds (the city): it's small, so closer in. */
const SPAN_SMALL = 50;

/** A town from above, in metres on `g`: its ground, streets and lanes, the roofs of whatever's too big to walk through, and its walls, open at the gates (2026-12-26: it was one blank box). */
function paintTown(g: CanvasRenderingContext2D, t: Town) {
  const w = t.wide / 2, d = t.deep / 2, walled = t.pieces.some(p => p.kind.startsWith('t_wall')), city = t.wide > 70;
  g.save(); g.lineCap = g.lineJoin = 'round';
  g.fillStyle = TOWN; g.globalAlpha = walled ? 1 : 0.75; g.beginPath(); g.roundRect(t.x - w, t.z - d, t.wide, t.deep, walled ? 0 : 8); g.fill(); g.globalAlpha = 1; g.save(); g.clip();
  g.strokeStyle = STREET;
  for (const [ways, wide] of [[t.lanes, 1.6], [t.streets, 3.4]] as const) { g.lineWidth = wide; g.beginPath(); for (const [a, b] of ways) { g.moveTo(a.x, a.z); g.lineTo(b.x, b.z); } g.stroke(); }
  // (The buildings: the homes and the tavern by their own footprints, the rest by where they're solid; a dark edge under all, then the roofs.)
  const homes = t.pieces.flatMap(p => { const f = footprint(p.kind); return f ? [{ p, f }] : []; }), inHome = (q: Vec) => homes.some(({ p, f }) => Math.hypot(q.x - p.x, q.z - p.z) < Math.max(...f));
  const round = t.pieces.filter(p => p.r >= 1.15 && !/^lm_(kr_bed|roost)/.test(p.kind) && !inHome(p));
  for (const [grow, colour] of [[0.45, ROOF.shade], [0, city ? ROOF.city : ROOF[t.colour]]] as const) {
    g.fillStyle = colour;
    for (const { p, f } of homes) { g.save(); g.translate(p.x, p.z); g.rotate(-p.rot); g.fillRect(-f[0] - grow, -f[1] - grow, (f[0] + grow) * 2, (f[1] + grow) * 2); g.restore(); }
    for (const p of round) { g.beginPath(); g.arc(p.x, p.z, p.r + grow, 0, Math.PI * 2); g.fill(); }
  }
  g.restore(); // (the walls run on past its edge into a harbour)
  if (walled) {
    g.strokeStyle = WALL; g.lineWidth = 3; g.beginPath();
    // (None where it meets the water, a harbour's running on out into it.)
    const open = (s: Side) => !!t.front?.sides.includes(s), on = (s: Side) => (open(s) ? t.front!.arm : 0), x0 = t.x - w, x1 = t.x + w, z0 = t.z - d, z1 = t.z + d;
    for (const [s, z] of [['n', z0], ['s', z1]] as const) if (!open(s)) { g.moveTo(x0 - on('w'), z); g.lineTo(x1 + on('e'), z); }
    for (const [s, x] of [['w', x0], ['e', x1]] as const) if (!open(s)) { g.moveTo(x, z0 - on('n')); g.lineTo(x, z1 + on('s')); }
    g.stroke();
    g.strokeStyle = STREET; g.lineWidth = 3.2; g.lineCap = 'butt';
    for (const { side, at } of t.gates) { const o = side === 'n' || side === 's'; g.beginPath(); g.moveTo(at.x - (o ? 2 : 0), at.z - (o ? 0 : 2)); g.lineTo(at.x + (o ? 2 : 0), at.z + (o ? 0 : 2)); g.stroke(); }
  }
  g.restore();
}

export class MiniMap {
  private map = document.createElement('canvas');
  private seed = -1;
  bounds: { x0: number; z0: number; x1: number; z1: number } = { x0: -WORLD.hw, z0: -WORLD.hh, x1: WORLD.hw, z1: WORLD.hh };
  private span = SPAN;
  private g: CanvasRenderingContext2D;
  constructor(private el: HTMLCanvasElement) { this.g = el.getContext('2d')!; new ResizeObserver(() => { this.wide = el.clientWidth; }).observe(el); }

  /** Draw the world (once per world). */
  setWorld(seed: number, z: Zone) {
    if (seed === this.seed) return;
    this.seed = seed; this.sites = [];
    const W = WORLD.hw * 2, H = WORLD.hh * 2, m = this.map;
    m.width = W * PX; m.height = H * PX;
    const g = m.getContext('2d')!;
    const at = (x: number, zz: number) => [(x + WORLD.hw) * PX, (zz + WORLD.hh) * PX] as const;
    const box = z.dungeons[0]?.box; this.bounds = z.bounds ?? (box ? { x0: box.cx0 * CELL, z0: box.cz0 * CELL, x1: (box.cx1 + 1) * CELL, z1: (box.cz1 + 1) * CELL } : undefined) ?? { x0: -WORLD.hw, z0: -WORLD.hh, x1: WORLD.hw, z1: WORLD.hh }; this.span = z.bounds ? SPAN_SMALL : SPAN;
    // (A zone with bounds, the city: only its stretch of forest; the rest dark, as off the edge of the map.)
    g.fillStyle = '#0d0c0a'; g.fillRect(0, 0, m.width, m.height);
    { const b = this.bounds, [bx, by] = at(b.x0, b.z0); g.fillStyle = FOREST; g.fillRect(bx, by, (b.x1 - b.x0) * PX, (b.z1 - b.z0) * PX); }
    // The areas: rock (or their own ground) with their open cells lighter, the swamp's water blue.
    for (const d of z.dungeons) {
      const c = FAR_LOOK[d.zone]?.map ?? AREA[d.kind], other = FAR_LOOK[d.zone]?.patch?.map;
      const [bx, by] = at(d.box.cx0 * CELL, d.box.cz0 * CELL);
      g.fillStyle = c.shut; g.fillRect(bx, by, (d.box.cx1 - d.box.cx0 + 1) * CELL * PX, (d.box.cz1 - d.box.cz0 + 1) * CELL * PX);
      for (const k of d.open) {
        const [cx, cz] = k.split(',').map(Number);
        const [px, py] = at(cx * CELL, cz * CELL);
        g.fillStyle = d.water.has(k) ? (tarOf(d).has(k) ? '#141010' : d.kind === 'cove' ? '#8ccfc8' : '#4f8496') : other && d.patch?.has(k) ? other : c.open; g.fillRect(px, py, CELL * PX + 0.5, CELL * PX + 0.5);
      }
      // (Woods you can walk through: between the two.)
      g.fillStyle = c.open; g.globalAlpha = 0.4;
      for (const k of d.woods ?? []) { const [cx, cz] = k.split(',').map(Number), [px, py] = at(cx * CELL, cz * CELL); g.fillRect(px, py, CELL * PX, CELL * PX); }
      g.globalAlpha = 1;
      // The roads (Steve 2026-12-18: "Shows paths on zone map"): earth-brown, lighter than dark ground, darker than pale.
      if (d.road) { g.fillStyle = roadOn(c.open); for (const k of d.road) { if (d.water.has(k) && !d.deck?.has(k)) continue; const [cx, cz] = k.split(',').map(Number), [px, py] = at(cx * CELL, cz * CELL); g.fillRect(px, py, CELL * PX + 0.5, CELL * PX + 0.5); } }
      // (Deep water, and lava.)
      for (const k of d.lava) { if (d.gully?.has(k)) continue; const [cx, cz] = k.split(',').map(Number), [px, py] = at(cx * CELL, cz * CELL); g.fillStyle = d.deep.has(k) ? '#2a6a88' : d.kind === 'felwood' || d.zone === 'shadowmoon' || d.zone === 'naxxramas' ? '#5cc83a' : '#d8601e'; g.fillRect(px, py, CELL * PX + 0.5, CELL * PX + 0.5); }
    }
    // The town, walled (Orgrimmar: its valleys, the rock dark between them).
    const t = z.town;
    const scene = sceneKind(seed), capital = isCapital(scene) ? scene : null, ink: { open: string; edge: string; rock: string; water?: string } = capital ? CAPITAL_LOOKS[capital].map : CANYON;
    if (t?.canyon) for (let x = -t.wide / 2 - 2; x < t.wide / 2 + 2; x += 0.5) for (let zz = -t.deep / 2 - 2; zz < t.deep / 2 + 2; zz += 0.5) { const [px, py] = at(t.x + x, t.z + zz), d = capital ? outOfCapital(capital, x, zz) : outOf(x, zz); g.fillStyle = d < 0 ? ink.open : ink.water && poolOf(capital!, x, zz) ? ink.water : d < 1 ? ink.edge : ink.rock; g.fillRect(px, py, PX / 2 + 0.5, PX / 2 + 0.5); }
    if (t?.canyon) return;
    this.sites = townsIn(z);
    g.save(); g.scale(PX, PX); g.translate(WORLD.hw, WORLD.hh); for (const t of this.sites) paintTown(g, t); g.restore();
  }
  /** The towns on it (not those cut into rock), drawn again at the screen's own sharpness on the full map. */
  private sites: Town[] = [];

  /** How wide the window is on the page (px), kept as it changes: asked at each painting, it laid the page out again. */
  private wide = 0;

  /** The window round him, him in the middle. `up`: the way (as the engine's angles: 0 = south, π = north) that's up
   *  the window: north for a fixed map, or the camera's way so it turns as he does. The arrow is his facing. */
  draw(p: Vec, facing: number, up = Math.PI, goals: Goal[] = [], marks: Mark[] = []) {
    const el = this.el, g = this.g, dpr = Math.min(devicePixelRatio, 2), size = this.wide;
    if (!size) return;
    if (el.width !== Math.round(size * dpr)) { el.width = el.height = Math.round(size * dpr); }
    const S = el.width, r = S / 2, k = S / (this.span * 2 * PX);
    const turn = -Math.PI / 2 - Math.atan2(Math.cos(up), Math.sin(up)); // (rotates the way `up` onto the window's up)
    g.clearRect(0, 0, S, S);
    g.save();
    g.beginPath(); g.arc(r, r, r, 0, Math.PI * 2); g.clip();
    g.fillStyle = '#0d0c0a'; g.fillRect(0, 0, S, S);
    g.translate(r, r); g.rotate(turn); g.scale(k, k);
    const reach = this.span * 1.45 * PX; // (a little past the corners, as it turns)
    g.drawImage(this.map, (p.x + WORLD.hw) * PX - reach, (p.z + WORLD.hh) * PX - reach, reach * 2, reach * 2, -reach, -reach, reach * 2, reach * 2);
    g.restore();
    // The quest's objectives: the gold sword (as by the quest's mobs' health bars), the three nearest only (the full map
    // has them all); if none is in the window, the nearest sits right on its edge with a pointer beyond it, the way to go.
    const c = Math.cos(turn), sn = Math.sin(turn), rim = r - 9 * S / 100;
    // A mark past the window sits at its edge with a pointer in its colour beyond it, as an objective's: `beyond` is which way it lies, if it's past.
    // (Edges are the round window's, or the clock's top where it lies over the foot of it: `edgeAt`.)
    const beyond = (m: Mark) => {
      const d = Math.hypot(m.x - p.x, m.z - p.z) || 1, dx = (m.x - p.x) / d, dz = (m.z - p.z) / d, ux = dx * c - dz * sn, uy = dx * sn + dz * c;
      return d * PX * k >= edgeAt(r, uy) - 9 * S / 100 ? { ux, uy } : null;
    };
    const atEdge = (m: Mark, { ux, uy }: { ux: number; uy: number }) => {
      const e = edgeAt(r, uy) - 19 * S / 100; // (further in than a sword: these are bigger)
      mark(g, r + ux * e, r + uy * e, 10 * S / 100, m);
      pointer(g, S, ux, uy, m.colour);
    };
    const inWindow = (m: Mark) => {
      const dx = m.x - p.x, dz = m.z - p.z, x = (dx * c - dz * sn) * PX * k, y = (dx * sn + dz * c) * PX * k;
      if (Math.hypot(x, y) < rim) mark(g, r + x, r + y, 10 * S / 100, m);
    };
    // The nearest rare elite and the nearest of a dungeon's bosses or a zone's villains, if none is in the window (under the quest's mark, if they're the same way).
    const afar = (m: Mark) => Math.hypot(m.x - p.x, m.z - p.z), edged: Mark[] = [];
    for (const kind of ['rare', 'boss']) {
      const m = marks.filter(m => m.kind === kind).sort((a, b) => afar(a) - afar(b))[0], way = m && beyond(m);
      if (way) { atEdge(m, way); edged.push(m); }
    }
    // Loot to pick up, givers and the like, where they're in the window.
    for (const m of marks) {
      if (edged.includes(m) || m.kind === 'board' || m.edge) continue;
      inWindow(m);
    }
    const near = goals.map(o => ({ o, d: Math.hypot(o.x - p.x, o.z - p.z) })).sort((a, b) => a.d - b.d).slice(0, 3);
    const inside = near.filter(n => n.d * PX * k < edgeAt(r, ((n.o.x - p.x) * sn + (n.o.z - p.z) * c) / (n.d || 1)) - 9 * S / 100);
    for (const { o } of inside.length ? inside : near.slice(0, 1)) {
      const dx = o.x - p.x, dz = o.z - p.z;
      let x = (dx * c - dz * sn) * PX * k, y = (dx * sn + dz * c) * PX * k;
      const d = Math.hypot(x, y), edge = edgeAt(r, y / (d || 1));
      const far = d > edge - 9 * S / 100;
      if (far) { const e = edge - (o.name ? 20 : 15) * S / 100; x *= e / d; y *= e / d; }
      if (o.glyph) glyphMark(g, r + x, r + y, 19 * S / 100, o.glyph); else if (o.name) mark(g, r + x, r + y, 12 * S / 100, { ...o, kind: 'boss', colour: LAST_BOSS }); else questMark(g, r + x, r + y, 14 * S / 100);
      if (far) pointer(g, S, x / Math.hypot(x, y), y / Math.hypot(x, y), o.name ? LAST_BOSS : '#ffd24a');
    }
    // The bounty board with a quest to hand in and the city's buildings with something for you, however far (Steve 2026-12-28 and 31): over all the rest.
    for (const m of marks) if (m.kind === 'board' || m.edge) { const b = beyond(m); if (b) atEdge(m, b); else inWindow(m); }
    arrow(g, r, r, S / 100, facing, turn);
    // N on the rim, wherever north is.
    const n = Math.PI * 3 / 2 + turn, nx = r + Math.cos(n) * r * 0.8, ny = r + Math.sin(n) * r * 0.8;
    g.font = `700 ${11 * S / 100}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.save(); soft(g, 4 * S / 100); g.fillStyle = '#f2d48a'; g.fillText('N', nx, ny); g.restore();
  }

  /** For the zone's map (zoneMap.ts): the land as the mini map has it (a city's), and the towns at the screen's own sharpness. */
  ground(g: CanvasRenderingContext2D, x: number, y: number, w: number, h: number) { const b = this.bounds; g.drawImage(this.map, (b.x0 + WORLD.hw) * PX, (b.z0 + WORLD.hh) * PX, (b.x1 - b.x0) * PX, (b.z1 - b.z0) * PX, x, y, w, h); }
  towns(g: CanvasRenderingContext2D, x: number, y: number, k: number) { g.save(); g.translate(x, y); g.scale(k, k); for (const t of this.sites) paintTown(g, t); g.restore(); }
}

/** How far the window `r` in radius can be seen the way `uy` (1: straight down): to its rim, or the top of the clock over its foot. */
const edgeAt = (r: number, uy: number) => uy > CLOCK ? r * CLOCK / uy : r;

/** Beyond a mark at the window's edge (the window `S` across), a pointer out to the rim along ux, uy, so it reads as far off that way, not near. */
function pointer(g: CanvasRenderingContext2D, S: number, ux: number, uy: number, colour: string) {
  const r = S / 2, w = 5 * S / 100, e = edgeAt(r, uy) - 3 * S / 100, tx = r + ux * e, ty = r + uy * e, bx = tx - ux * 7 * S / 100, by = ty - uy * 7 * S / 100;
  g.save(); g.beginPath(); g.moveTo(tx, ty); g.lineTo(bx - uy * w, by + ux * w); g.lineTo(bx + uy * w, by - ux * w); g.closePath();
  soft(g, 4 * S / 100); g.fillStyle = colour; g.fill(); g.restore();
}

/** Him on a map: a white arrow (u: its scale) pointing his way, on a map turned by `turn`. */
export function arrow(g: CanvasRenderingContext2D, x: number, y: number, u: number, facing: number, turn: number) {
  g.save(); g.translate(x, y); g.rotate(Math.atan2(Math.sin(facing), -Math.cos(facing)) + turn);
  g.beginPath(); g.moveTo(0, -9 * u); g.lineTo(6 * u, 6 * u); g.lineTo(0, 3 * u); g.lineTo(-6 * u, 6 * u); g.closePath();
  soft(g, 3 * u); g.fillStyle = '#ffffff'; g.fill();
  g.restore();
}

/** The quest's mark: the gold sword the quest's mobs have by their health bars, `size` across, centred on x, y. */
const SWORD = new Path2D(GAME_ICONS.strike);
export function questMark(g: CanvasRenderingContext2D, x: number, y: number, size: number) {
  g.save(); g.translate(x - size / 2, y - size / 2); g.scale(size / 512, size / 512);
  soft(g, size * 0.3); g.fillStyle = '#ffd24a'; g.fill(SWORD); g.fill(SWORD);
  g.restore();
}

/** A quest giver's ! or ? (gold; grey for a quest of theirs not yet done); the trainer's +, the Meeting Stone's ◆. */
export function glyphMark(g: CanvasRenderingContext2D, x: number, y: number, size: number, glyph: string, colour = '#ffd200') {
  if (glyph === '!' || glyph === '?') { // (the same mark as over the board, dot and all, without its glow)
    const img = markTexture(glyph === '!' ? '!' : colour === '#ffd200' ? '?' : 'grey?').image as HTMLCanvasElement, w = size * 0.95, h = w * 1.5;
    g.drawImage(img, x - w / 2, y - h * 0.47, w, h); return;
  }
  // (anything else, the trainer's + and the like, in its own colour from the font)
  g.save(); g.font = `900 ${size}px "Arial Black", Impact, system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.lineJoin = 'round'; g.lineWidth = size * 0.1; g.strokeStyle = colour;
  soft(g, size * 0.25); g.fillStyle = colour; for (let i = 0; i < 2; i++) { g.strokeText(glyph, x, y); g.fillText(glyph, x, y); }
  g.restore();
}

/** A rare elite's mark: a star of cut silver, each point two facets lit from the top left, in a bevelled steel rim
 *  (painted once a size, `px` across with its shadow). */
const STAR_RAMP = [[92, 106, 132], [146, 160, 184], [208, 218, 233], [255, 255, 255]]; // (a facet's silver, turned from the light to full in it)
const stars = new Map<number, HTMLCanvasElement>();
function rareStar(px: number) {
  let cv = stars.get(px);
  if (cv) return cv;
  cv = document.createElement('canvas'); cv.width = cv.height = px; stars.set(px, cv);
  const g = cv.getContext('2d')!, R = px * 0.36;
  const at = (i: number, k = 1) => { const a = i * Math.PI / 5 - Math.PI / 2, l = (i % 2 ? R * 0.46 : R) * k; return [Math.cos(a) * l, Math.sin(a) * l] as const; };
  g.translate(px / 2, px / 2 + R * 0.05);
  // The rim, bright along the top, with the star's soft shadow.
  const rim = g.createLinearGradient(0, -R, 0, R); rim.addColorStop(0, '#c4cfe0'); rim.addColorStop(0.5, '#6f7e98'); rim.addColorStop(1, '#3c475c');
  g.beginPath(); for (let i = 0; i < 10; i++) g.lineTo(...at(i, 1.15)); g.closePath();
  g.save(); soft(g, px * 0.12); g.fillStyle = rim; g.fill(); g.restore();
  // The facets, from the raised middle out to each edge.
  for (let i = 0; i < 10; i++) {
    const a = at(i), b = at(i + 1), nx = b[1] - a[1], ny = a[0] - b[0];
    const lit = Math.max(0, Math.min(2.999, ((nx * -0.55 + ny * -0.84) / Math.hypot(nx, ny) + 1) * 1.5)), q = Math.floor(lit);
    g.beginPath(); g.moveTo(0, 0); g.lineTo(...a); g.lineTo(...b); g.closePath();
    g.fillStyle = g.strokeStyle = `rgb(${STAR_RAMP[q].map((v, n) => Math.round(v + (STAR_RAMP[q + 1][n] - v) * (lit - q))).join()})`;
    g.lineWidth = px * 0.006; g.fill(); g.stroke(); // (the hairline closes the seams)
  }
  return cv;
}

/** Loot: a cut gem in its rarity's colour (as the gem in its beam). */
export function mark(g: CanvasRenderingContext2D, x: number, y: number, size: number, m: Mark) {
  if (m.kind === 'giver' || m.kind === 'board') { glyphMark(g, x, y, size * 1.9, m.glyph ?? '!', m.colour); return; }
  if (m.kind === 'flight') {
    // The flight master: a gold wing, its feathers fanning down and back.
    g.save(); g.translate(x - size * 0.45, y - size * 0.4); g.lineJoin = 'round';
    const fs = [[1.35, 0.7], [0.95, 0.85], [0.55, 0.95], [0.15, 1]] as const;
    const feather = (a: number, l: number) => { g.save(); g.rotate(a); g.beginPath(); g.ellipse(l * size / 2, 0, l * size / 2, size * 0.16, 0, 0, Math.PI * 2); g.restore(); };
    soft(g, size * 0.3); g.fillStyle = m.colour;
    for (const [a, l] of fs) { feather(a, l); g.fill(); }
    g.shadowColor = 'transparent'; g.strokeStyle = '#00000040'; g.lineWidth = Math.max(1, size * 0.05); // (the feathers parted by a faint line)
    for (const [a, l] of fs) { feather(a, l); g.fill(); g.stroke(); }
    g.restore(); return;
  }
  if (m.kind === 'boss' || m.icon) { const S = Math.round(size * 1.7); g.drawImage(pinOf(m.icon ?? 'boss', m.colour, S), Math.round(x - S / 2), Math.round(y - S / 2)); return; }
  if (m.kind === 'gather') { g.fillStyle = m.colour; g.strokeStyle = '#20160a'; g.lineWidth = Math.max(1, size * 0.12); g.beginPath(); g.arc(x, y, size * 0.36, 0, Math.PI * 2); g.fill(); g.stroke(); return; } // (as WoW's: a small gold dot)
  if (m.kind === 'rare') { const S = size * 2.35; g.imageSmoothingEnabled = true; g.drawImage(rareStar(Math.round(S)), x - S / 2, y - S / 2, S, S); return; }
  const h = size / 2;
  g.save(); g.translate(x, y); g.lineJoin = 'round';
  g.shadowColor = m.colour; g.shadowBlur = size * 0.6;
  g.beginPath();
  { g.moveTo(0, -h); g.lineTo(h * 0.75, 0); g.lineTo(0, h); g.lineTo(-h * 0.75, 0); g.closePath(); }
  g.fillStyle = m.colour; g.fill();
  g.shadowBlur = 0; g.lineWidth = Math.max(1, size * 0.08); g.strokeStyle = '#ffffff55'; g.stroke(); // (a light facet edge, not a black outline)
  g.fillStyle = '#ffffffcc'; g.beginPath(); g.arc(-h * 0.2, -h * 0.25, h * 0.22, 0, Math.PI * 2); g.fill();
  g.restore();
}
