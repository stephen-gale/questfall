// What the painted sheets laid over the ground share: a town's dirt and cobbles (world.ts), the worn ground under a
// landmark (footings.ts).
import * as THREE from 'three';
import { FAR_LOOK } from './farLooks';
import type { ZoneKind } from '../engine/world';

/** `computeVertexNormals` for a sheet of ground, on its arrays themselves: the same sums in the same order, several times quicker. */
export function gridNormals(geo: THREE.BufferGeometry) {
  const p = geo.getAttribute('position').array, ix = geo.index!.array, n = new Float32Array(p.length);
  for (let t = 0; t < ix.length; t += 3) {
    const a = ix[t] * 3, b = ix[t + 1] * 3, c = ix[t + 2] * 3;
    const ux = p[c] - p[b], uy = p[c + 1] - p[b + 1], uz = p[c + 2] - p[b + 2], vx = p[a] - p[b], vy = p[a + 1] - p[b + 1], vz = p[a + 2] - p[b + 2];
    const x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
    n[a] += x; n[a + 1] += y; n[a + 2] += z; n[b] += x; n[b + 1] += y; n[b + 2] += z; n[c] += x; n[c + 1] += y; n[c + 2] += z;
  }
  for (let k = 0; k < n.length; k += 3) { const l = Math.sqrt(n[k] * n[k] + n[k + 1] * n[k + 1] + n[k + 2] * n[k + 2]) || 1; n[k] /= l; n[k + 1] /= l; n[k + 2] /= l; }
  geo.setAttribute('normal', new THREE.BufferAttribute(n, 3));
}
/** A mask's edges softened, all of it at once (each stroke and dab blurred as it was drawn froze the screen for seconds:
 *  Steve 2026-12-24), as a texture. */
export function softened(c: HTMLCanvasElement, px: number): THREE.Texture {
  const o = document.createElement('canvas'); o.width = c.width; o.height = c.height;
  const g = o.getContext('2d')!;
  g.fillStyle = '#000'; g.fillRect(0, 0, o.width, o.height);
  g.filter = `blur(${px}px)`; g.drawImage(c, 0, 0);
  return new THREE.CanvasTexture(o);
}
/** Each zone's roads: its ground trodden paler, or darker where it's soft. */
export const ROAD: Record<string, string> = { forest: '#8a7450', cave: '#8a735a', swamp: '#6e6040', desert: '#dfbe84', snow: '#b8c0c8', peaks: '#655650', haunted: '#6e5e46', plains: '#a89462', jungle: '#6e6440', cove: '#ecdcac', canyons: '#d2a26c', moonwood: '#4f6a5e', crater: '#8a7448', hinterlands: '#8e8260', barrens: '#c4a676' };
/** What the brown soil tile is tinted by to come out in the zone's own road colour (`other`: its other country's). */
export function soilTint(kind: string, other = false): THREE.Color {
  const avg = new THREE.Color('#7a6044'), far = FAR_LOOK[kind as ZoneKind], road = new THREE.Color((other ? far?.patch?.road : far?.road) ?? ROAD[kind] ?? '#8a7450');
  const most = far ? 4 : 1.6;
  return new THREE.Color(Math.min(most, road.r / avg.r), Math.min(most, road.g / avg.g), Math.min(most, road.b / avg.b)).multiplyScalar(far ? 0.5 : 1); // (a far zone's blue or violet needs more of the brown tile's blue)
}
