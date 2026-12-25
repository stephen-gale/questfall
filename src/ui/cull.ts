// Draw only what's on the screen (Steve, 2026-12-23: "Why is ours laggy despite being low poly?"). Measured at a camp in
// the Elwynn Forest, 900,000 triangles went to the GPU each frame and about 140,000 of them were in view: the whole zone's
// ground (and the next zone's), every mob within reach on every side, and scenery in 48 m chunks drawn whole if a corner
// showed. The high camera sees a strip about 25 m wide and 45 m long, so:
// - the ground is cut into tiles, each left out when it's off the screen (`tiles`);
// - figures (mobs, townsfolk) off the screen aren't drawn, posed or animated (`Eye.figure`);
// - scenery is one instanced mesh per kind for the whole zone, holding only the pieces in view (`Pool`).
import * as THREE from 'three';
import { heightAt } from './terrain';

/** What the camera sees, with a little to spare (`pad` m: things may move a frame before they're looked at again; more
 *  with the sun's shadows on, as what's just off the screen can cast onto it). */
export class Eye {
  private frustum = new THREE.Frustum();
  private m = new THREE.Matrix4();
  private ball = new THREE.Sphere();
  private pad = 1;
  private seen = new THREE.Matrix4();
  /** Changes whenever the view has moved enough for the scenery to be looked at again. */
  stamp = 0;
  look(camera: THREE.Camera, shadows: boolean) {
    camera.updateMatrixWorld();
    this.m.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse);
    this.frustum.setFromProjectionMatrix(this.m);
    this.pad = shadows ? 9 : 1;
    const a = camera.matrixWorld.elements, b = this.seen.elements;
    let turned = 0; for (let k = 0; k < 11; k++) turned = Math.max(turned, Math.abs(a[k] - b[k]));
    if (turned > 0.004 || Math.hypot(a[12] - b[12], a[13] - b[13], a[14] - b[14]) > Eye.STEP) { this.seen.copy(camera.matrixWorld); this.stamp++; }
  }
  /** How far the camera goes (m) between looks at the scenery (less than the padding, so nothing's missing at an edge). */
  private static STEP = 0.5;
  /** Look at the scenery again whatever the camera's done (the screen's shape, zoom or settings changed). */
  again() { this.stamp++; }
  sees(x: number, y: number, z: number, r: number) {
    this.ball.center.set(x, y, z); this.ball.radius = r + this.pad;
    return this.frustum.intersectsSphere(this.ball);
  }
  /** The view from behind him sees 140 m out, where the high one's furthest is 60: a piece of scenery `r` m round is left out
   *  once it's so far off it's a few pixels in the haze. */
  small = false;
  tiny(x: number, y: number, z: number, r: number) { const e = this.seen.elements; return this.small && Math.hypot(x - e[12], y - e[13], z - e[14]) > 25 + r * 45; }
  /** Whether a point is within `r` m of the camera. */
  within(x: number, y: number, z: number, r: number) { const e = this.seen.elements; return r > 0 && Math.hypot(x - e[12], y - e[13], z - e[14]) < r - Eye.STEP; }
  /** Show or hide a figure by whether it's in view. Hidden, its bones aren't worked out either. Returns whether it shows. */
  figure(root: THREE.Object3D, reach: number) {
    const p = root.position, on = this.sees(p.x, p.y + heightAt(p.x, p.z) + reach * 0.4, p.z, reach);
    if (root.updateMatrixWorld === THREE.Object3D.prototype.updateMatrixWorld) root.updateMatrixWorld = whenShown;
    root.visible = on;
    return on;
  }
}
/** An object's own matrices worked out only while it shows (three.js does every hidden object's too). */
function whenShown(this: THREE.Object3D, force?: boolean) { if (this.visible) THREE.Object3D.prototype.updateMatrixWorld.call(this, force); }

/** A big flat grid (a `PlaneGeometry` `nx` by `nz` squares, already shaped) cut into tiles of `n` squares, each with its
 *  own bounds, so those off the screen aren't drawn. `keep`: whether a tile (its box in the grid's own x, z) is wanted. */
export function tiles(geo: THREE.BufferGeometry, nx: number, nz: number, n = 16, keep: (x0: number, z0: number, x1: number, z1: number) => boolean = () => true): THREE.BufferGeometry[] {
  const out: THREE.BufferGeometry[] = [], names = ['position', 'normal', 'uv'], row = nx + 1;
  const pos = geo.getAttribute('position');
  for (let j0 = 0; j0 < nz; j0 += n) for (let i0 = 0; i0 < nx; i0 += n) {
    const w = Math.min(n, nx - i0), h = Math.min(n, nz - j0), a = j0 * row + i0, b = (j0 + h) * row + i0 + w;
    if (!keep(pos.getX(a), pos.getZ(a), pos.getX(b), pos.getZ(b))) continue;
    const g = new THREE.BufferGeometry();
    for (const name of names) {
      const from = geo.getAttribute(name), size = from.itemSize, data = new Float32Array((w + 1) * (h + 1) * size);
      for (let j = 0, k = 0; j <= h; j++) for (let i = 0; i <= w; i++, k++) for (let c = 0; c < size; c++) data[k * size + c] = from.getComponent((j0 + j) * row + i0 + i, c);
      g.setAttribute(name, new THREE.BufferAttribute(data, size));
    }
    // (The same two triangles to a square, cut the same way, as PlaneGeometry's.)
    const idx = new Uint16Array(w * h * 6);
    for (let j = 0, k = 0; j < h; j++) for (let i = 0; i < w; i++, k += 6) {
      const p = j * (w + 1) + i, q = p + w + 1;
      idx.set([p, q, p + 1, q, q + 1, p + 1], k);
    }
    g.setIndex(new THREE.BufferAttribute(idx, 1)); g.computeBoundingSphere();
    out.push(g);
  }
  geo.dispose();
  return out;
}

/** The kinds of scenery laid since last asked, their shaders still to be built (warm.ts). */
export const newPools: THREE.InstancedMesh[] = [];
/** At most how many of a kind have their lids drawn at once. */
const LIDS = 32;
/** One part of one kind of scenery, over the whole zone: every piece's place, by the chunk that brought it, and an
 *  instanced mesh holding only those in view. One draw for the kind, however many chunks it's spread over. */
export class Pool {
  mesh: THREE.InstancedMesh;
  private chunks = new Map<string, { at: Float32Array; ball: Float32Array }>();
  private total = 0;
  /** When it's drawn among the see-through things (three.js's renderOrder). */
  order = 0;
  /** Whether it fades away close to the camera (world.ts SEE_RING): then what's wholly within that isn't drawn at all. */
  fades = false;
  private stamp = -1;
  private shown = '';
  /** The lids on the pieces he's fighting among, where they're cut away (world.ts `seeThrough`), drawn after everything
   *  that stands in front of them, so only the pixels that show are worked out. */
  private lid: THREE.InstancedMesh | null = null;
  private lidShown = '';
  private reach = 0;
  constructor(private geometry: THREE.BufferGeometry, private material: THREE.Material, private kind: string, private group: THREE.Group, private shadows: { cast: boolean; receive: boolean }) {
    if (!geometry.boundingSphere) geometry.computeBoundingSphere();
    this.mesh = this.make(16); newPools.push(this.mesh);
  }
  private make(room: number) {
    const m = new THREE.InstancedMesh(this.geometry, this.material, room);
    m.name = this.kind; m.count = 0; m.visible = false; m.frustumCulled = false; // (looked at piece by piece here)
    m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    m.castShadow = this.shadows.cast; m.receiveShadow = this.shadows.receive;
    this.group.add(m);
    return m;
  }
  /** Lay lids of this shape on the pieces that a cut `ring` m round him can reach. */
  lids(geometry: THREE.BufferGeometry, ring: number) {
    if (this.lid) return;
    const front = this.material, mat = front.clone(); mat.side = THREE.FrontSide;
    mat.onBeforeCompile = front.onBeforeCompile; mat.customProgramCacheKey = front.customProgramCacheKey;
    mat.defines = { ...front.defines, CUT_LID: '' };
    mat.polygonOffset = true; mat.polygonOffsetFactor = 1; mat.polygonOffsetUnits = 1; // (its sides lie behind the piece's own)
    const m = this.lid = new THREE.InstancedMesh(geometry, mat, LIDS);
    m.name = `${this.kind} (lid)`; m.count = 0; m.visible = false; m.frustumCulled = false; m.renderOrder = 0.5;
    m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.receiveShadow = this.shadows.receive;
    this.reach = ring + 2; this.group.add(m); newPools.push(m);
  }
  private cullLids(pick: [Float32Array, number][], him: { x: number; z: number } | null) {
    const m = this.lid!, r = this.reach, near = him ? pick.filter(([at, n]) => {
      const wide = Math.min(6, (this.geometry.boundingSphere!.radius) * Math.hypot(at[n * 16], at[n * 16 + 1], at[n * 16 + 2]));
      return Math.hypot(at[n * 16 + 12] - him.x, at[n * 16 + 14] - him.z) < r + wide;
    }).slice(0, LIDS) : [];
    const key = near.map(([at, n]) => `${at[n * 16 + 12]},${at[n * 16 + 14]}`).join();
    if (key === this.lidShown) return;
    this.lidShown = key;
    near.forEach(([at, n], k) => (m.instanceMatrix.array as Float32Array).set(at.subarray(n * 16, n * 16 + 16), k * 16));
    m.count = near.length; m.visible = near.length > 0; m.instanceMatrix.needsUpdate = true;
  }
  /** A chunk's pieces of this kind. `cast`: whether they're tall enough to cast shadows. */
  add(chunk: string, matrices: THREE.Matrix4[], cast: boolean) {
    const at = new Float32Array(matrices.length * 16), ball = new Float32Array(matrices.length * 4), s = new THREE.Sphere();
    matrices.forEach((m, n) => {
      m.toArray(at, n * 16); s.copy(this.geometry.boundingSphere!).applyMatrix4(m);
      ball.set([s.center.x, s.center.y, s.center.z, s.radius], n * 4);
    });
    this.drop(chunk); this.chunks.set(chunk, { at, ball }); this.total += matrices.length;
    if (cast) this.shadows.cast = this.mesh.castShadow = true;
    if (this.total > this.mesh.instanceMatrix.count) { this.free(); this.mesh = this.make(Math.ceil(this.total * 1.5)); }
    this.stamp = -1; this.shown = '';
  }
  drop(chunk: string) {
    const c = this.chunks.get(chunk);
    if (!c) return;
    this.chunks.delete(chunk); this.total -= c.at.length / 16; this.stamp = -1; this.shown = '';
  }
  get empty() { return !this.total; }
  /** Fill the mesh with the pieces in view. */
  cull(eye: Eye, him: { x: number; z: number } | null = null, near = 0) {
    if (this.stamp === eye.stamp) return;
    this.stamp = eye.stamp;
    const pick: [Float32Array, number][] = []; let key = '';
    for (const [name, { at, ball }] of this.chunks) for (let n = 0; n < ball.length / 4; n++) {
      const x = ball[n * 4], z = ball[n * 4 + 2];
      // (Lifted by the hills under it in the shader: terrain.ts; and swayed a little by the wind.)
      if (eye.sees(x, ball[n * 4 + 1] + heightAt(x, z), z, ball[n * 4 + 3] + 0.6) && !eye.tiny(x, ball[n * 4 + 1], z, ball[n * 4 + 3]) && !(near && eye.within(x, ball[n * 4 + 1] + heightAt(x, z), z, near - ball[n * 4 + 3] - 0.6))) { pick.push([at, n]); key += `${name}/${n},`; }
    }
    if (this.lid) this.cullLids(pick, him);
    if (key === this.shown) return;
    this.shown = key;
    const to = this.mesh.instanceMatrix.array as Float32Array;
    pick.forEach(([at, n], k) => { for (let i = 0; i < 16; i++) to[k * 16 + i] = at[n * 16 + i]; });
    this.mesh.renderOrder = this.order; this.mesh.count = pick.length; this.mesh.visible = pick.length > 0;
    this.mesh.instanceMatrix.clearUpdateRanges(); this.mesh.instanceMatrix.addUpdateRange(0, pick.length * 16); this.mesh.instanceMatrix.needsUpdate = true;
  }
  free() { this.group.remove(this.mesh); this.mesh.dispose(); }
  /** Let go altogether. */
  close() { this.free(); if (this.lid) { this.group.remove(this.lid); this.lid.dispose(); (this.lid.material as THREE.Material).dispose(); this.lid = null; } }
}
