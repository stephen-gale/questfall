// The maps' pictures on their medals: a quest's places, the flight master, a dungeon's bosses, a city's buildings (zoneMap.ts, minimap.ts).
import { asset } from './asset';

export const rgb = (h: string) => { const n = parseInt(h.slice(1, 7), 16); return [n >> 16, n >> 8 & 255, n & 255] as const; };
export const shade = (h: string, by: number) => `rgb(${rgb(h).map(v => Math.max(0, Math.min(255, Math.round(v * by)))).join()})`;
export const canvas = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

/** A soft dark shadow under what's drawn next, lifting it off the map (Steve 2026-12-18: no black outlines). */
export function soft(g: CanvasRenderingContext2D, blur: number) { g.shadowColor = '#000000d8'; g.shadowBlur = blur; g.shadowOffsetX = 0; g.shadowOffsetY = blur * 0.25; }

/** The painted pictures (public/map/, scripts/icons/mapmarks.py), asked for as the map's first made. */
export const MAP_ICONS = ['slay', 'loot', 'use', 'find', 'boss', 'flight', 'stone', 'learn', 'market', 'smithy', 'library'] as const;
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
