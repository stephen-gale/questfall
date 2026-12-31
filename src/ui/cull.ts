// Draw only what's on the screen (Steve, 2026-12-23: "Why is ours laggy despite being low poly?"). Measured at a camp in
// the Elwynn Forest, 900,000 triangles went to the GPU each frame and about 140,000 of them were in view: the whole zone's
// ground (and the next zone's), every mob within reach on every side, and scenery in 48 m chunks drawn whole if a corner
// showed. The high camera sees a strip about 25 m wide and 45 m long, so:
// - the ground is cut into tiles, each left out when it's off the screen (`tiles`);
// - figures (mobs, townsfolk) off the screen aren't drawn, posed or animated (`Eye.figure`);
// - scenery is one instanced mesh per kind for the whole zone, holding only the pieces in view (`Pool`).
import * as THREE from 'three';
import type { Bit } from './apart';
import { BEHIND, type Glass, type Seen } from './behind';
import { between, meets } from './sightline';
import { OUT } from './gfx';
import { heightAt } from './terrain';

/** What the camera sees, with a little to spare (`pad` m: things may move a frame before they're looked at again; more
 *  with the sun's shadows on, as what's just off the screen can cast onto it). */
export class Eye {
  private frustum = new THREE.Frustum();
  private m = new THREE.Matrix4();
  private ball = new THREE.Sphere();
  private pad = 1;
  private seen = new THREE.Matrix4();
  /** Where the camera is. */
  readonly at = new THREE.Vector3();
  /** Changes whenever the view has moved enough for the scenery to be looked at again. */
  stamp = 0;
  look(camera: THREE.Camera, shadows: boolean) {
    camera.updateMatrixWorld(); this.at.setFromMatrixPosition(camera.matrixWorld);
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
  /** Show or hide a figure by whether it's in view. Hidden, its bones aren't worked out either. Returns whether it shows. */
  figure(root: THREE.Object3D, reach: number) {
    const p = root.position, on = this.sees(p.x, p.y + heightAt(p.x, p.z) + reach * 0.4, p.z, reach);
    if (root.updateMatrixWorld === THREE.Object3D.prototype.updateMatrixWorld) root.updateMatrixWorld = whenShown;
    root.visible = on;
    return on;
  }
}
/** An object's own matrices worked out only while it shows (three.js does every hidden object's too). */
/** One of a crowd standing just as it was drawn last (`held`): neither moved nor its bones worked out again this frame. */
export function holds(root: THREE.Object3D) {
  root.traverse(o => { const k = (o as THREE.SkinnedMesh).skeleton; if (k && k.update === THREE.Skeleton.prototype.update) k.update = function () { if (!root.userData.held) THREE.Skeleton.prototype.update.call(this); }; });
}
function whenShown(this: THREE.Object3D, force?: boolean) { if (this.visible && !this.userData.held) THREE.Object3D.prototype.updateMatrixWorld.call(this, force); }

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
/** At most how many of a kind are glass at once (any more stay whole). */
const PANES = 48;
/** What a kind that can hide someone (behind.ts) is like: whether it's built, and how much of its box across is really filled. */
export interface Hides { built: boolean; slim: number; bits?: (Bit | null)[] }
/** One part of one kind of scenery, over the whole zone: every piece's place, by the chunk that brought it, and an
 *  instanced mesh holding only those in view. One draw for the kind, however many chunks it's spread over. */
export class Pool {
  mesh: THREE.InstancedMesh;
  private chunks = new Map<string, { at: Float32Array; ball: Float32Array; into?: Float32Array; hill?: Float32Array; glass?: Glass[] }>();
  private total = 0;
  /** When it's drawn (three.js's renderOrder). */
  order = 0;
  private stamp = -1;
  private shown = '?'; // ('?': to be filled again, whatever's in view)
  private pick: { chunk: string; n: number }[] = [];
  /** What's turned to glass (behind.ts): first its depth alone, then its colour over it, so only its nearest face shows. */
  private panes: THREE.InstancedMesh[] = [];
  private left: THREE.InstancedBufferAttribute | null = null;
  private bits: THREE.InstancedBufferAttribute[] | null = null; // (how much is left of each of a village's houses: apart.ts)
  constructor(private geometry: THREE.BufferGeometry, private material: THREE.Material, private kind: string, private group: THREE.Group, private shadows: { cast: boolean; receive: boolean }, private hides: Hides | null = null, private fades = false) {
    if (!geometry.boundingSphere) geometry.computeBoundingSphere();
    if (!geometry.boundingBox) geometry.computeBoundingBox();
    this.mesh = this.make(16); newPools.push(this.mesh);
    if (hides) this.glaze();
  }
  private make(room: number) {
    const m = new THREE.InstancedMesh(this.geometry, this.material, room);
    m.name = this.kind; m.count = 0; m.visible = false; m.frustumCulled = false; // (looked at piece by piece here)
    m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    m.castShadow = this.shadows.cast; m.receiveShadow = this.shadows.receive;
    this.group.add(m);
    return m;
  }
  /** The two it's drawn with as glass: the same shape and material, `aLeft` how much of each piece is left. */
  private glaze() {
    const g = new THREE.BufferGeometry(), own = this.material;
    for (const [name, a] of Object.entries(this.geometry.attributes)) g.setAttribute(name, a);
    g.setIndex(this.geometry.index); g.boundingSphere = this.geometry.boundingSphere;
    this.left = new THREE.InstancedBufferAttribute(new Float32Array(PANES), 1); this.left.setUsage(THREE.DynamicDrawUsage); g.setAttribute('aLeft', this.left);
    if (this.hides?.bits) this.bits = ['aBits', 'aBitsB'].map(name => { const a = new THREE.InstancedBufferAttribute(new Float32Array(PANES * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(name, a); return a; });
    this.panes = [0, 1].map(k => {
      const mat = own.clone(); mat.onBeforeCompile = own.onBeforeCompile; mat.customProgramCacheKey = own.customProgramCacheKey;
      mat.defines = { ...own.defines, GLASS: k, ...(g.getAttribute('crown') ? { CROWN: '' } : null), ...(this.bits ? { BITS: '' } : null) }; mat.transparent = true; mat.depthWrite = !k; mat.colorWrite = !!k;
      const m = new THREE.InstancedMesh(g, mat, PANES);
      m.name = `${this.kind} (glass)`; m.count = 0; m.visible = false; m.frustumCulled = false; m.renderOrder = 30 + k; // (over all that's see-through behind it)
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.castShadow = !k && this.shadows.cast; m.receiveShadow = this.shadows.receive;
      this.group.add(m);
      return m;
    });
    this.panes[1].instanceMatrix = this.panes[0].instanceMatrix;
    newPools.push(this.panes[1]);
  }
  /** A chunk's pieces of this kind. `cast`: whether they're tall enough to cast shadows. `glass`: each piece's, shared with its other parts. */
  add(chunk: string, matrices: THREE.Matrix4[], cast: boolean, glass?: Glass[]) {
    const at = new Float32Array(matrices.length * 16), ball = new Float32Array(matrices.length * 4), s = new THREE.Sphere(), hides = this.hides && glass, inv = new THREE.Matrix4();
    const into = hides ? new Float32Array(at.length) : undefined, hill = hides ? new Float32Array(matrices.length) : undefined;
    matrices.forEach((m, n) => {
      m.toArray(at, n * 16); s.copy(this.geometry.boundingSphere!).applyMatrix4(m);
      ball.set([s.center.x, s.center.y, s.center.z, s.radius], n * 4);
      if (into) { inv.copy(m).invert().toArray(into, n * 16); hill![n] = heightAt(at[n * 16 + 12], at[n * 16 + 14]); }
    });
    this.drop(chunk); this.chunks.set(chunk, { at, ball, into, hill, glass: hides || this.fades ? glass : undefined }); this.total += matrices.length;
    if (cast) { this.shadows.cast = this.mesh.castShadow = true; if (this.panes[0]) this.panes[0].castShadow = true; }
    if (this.total > this.mesh.instanceMatrix.count) { this.free(); this.mesh = this.make(Math.ceil(this.total * 1.5)); }
    this.stamp = -1; this.shown = '?';
  }
  drop(chunk: string) {
    const c = this.chunks.get(chunk);
    if (!c) return;
    this.chunks.delete(chunk); this.total -= c.at.length / 16; this.stamp = -1; this.shown = '?'; this.pick = this.pick.filter(p => p.chunk !== chunk);
  }
  get empty() { return !this.total; }
  /** Which pieces are in view. */
  cull(eye: Eye) {
    if (this.stamp === eye.stamp) return;
    this.stamp = eye.stamp; this.pick = [];
    for (const [chunk, { ball }] of this.chunks) for (let n = 0; n < ball.length / 4; n++) {
      const x = ball[n * 4], z = ball[n * 4 + 2];
      // (Lifted by the hills under it in the shader: terrain.ts; and swayed a little by the wind.)
      if (eye.sees(x, ball[n * 4 + 1] + heightAt(x, z), z, ball[n * 4 + 3] + 0.6) && !eye.tiny(x, ball[n * 4 + 1], z, ball[n * 4 + 3])) this.pick.push({ chunk, n });
    }
  }
  /** Which of those hide anyone (`seen`), and which rise right up to the camera: those are to be glass, whole. `turned`
   *  gathers them, with any still turning. */
  look(seen: Seen[], cam: THREE.Vector3, turned: Set<Glass>) {
    const h = this.hides; if (!h) return;
    const box = this.geometry.boundingBox!, [high, wide] = BEHIND.small;
    for (const { chunk, n } of this.pick) {
      const c = this.chunks.get(chunk)!, g = c.glass?.[n]; if (!g || g.tall < BEHIND.head) continue;
      if (h.built && !this.kind.startsWith('dg_') && g.tall <= high && g.wide <= wide) continue; // (a dungeon's bookcase isn't a place to find: it turns)
      const left = h.built ? BEHIND.house : BEHIND.glass;
      if (h.bits && g.bits) { // (each house by itself)
        h.bits.forEach((b, k) => {
          const one = g.bits![k]; if (!b) return;
          if (one.to > left && one.tall >= BEHIND.head && seen.some(p => between(c.into!, n * 16, b.box, c.hill![n], h.slim, p, cam) && meets(c.into!, n * 16, b.shape, c.hill![n], p, cam))) one.to = left;
          if (one.to < 1 || one.a < 1) turned.add(one);
        });
        continue;
      }
      if (g.to > left && seen.some(p => between(c.into!, n * 16, box, c.hill![n], h.slim, p, cam) && (!h.built || meets(c.into!, n * 16, this.geometry, c.hill![n], p, cam)))) g.to = left;
      if (!h.built) {
        const up = Math.min(cam.y, c.ball[n * 4 + 1] + c.ball[n * 4 + 3] + c.hill![n]); // (the nearest it comes)
        const near = BEHIND.near + Math.max(0, OUT.value - 1 / 0.7) * 38; // (zoomed out past 70%, as far as the camera's gone up)
        if (up > cam.y - near && Math.hypot(c.ball[n * 4] - cam.x, up - cam.y, c.ball[n * 4 + 2] - cam.z) < near) g.to = Math.min(g.to, BEHIND.crown);
      }
      if (g.to < 1 || g.a < 1) turned.add(g);
    }
  }
  /** Fill the meshes with the pieces in view, the whole ones and the glass. */
  fill() {
    const whole: [Float32Array, number][] = [], glass: [Float32Array, number, number][] = [], fade: number[] = []; let key = '';
    for (const { chunk, n } of this.pick) {
      const c = this.chunks.get(chunk)!, own = c.glass?.[n], a = this.bits && own?.bits ? Math.min(...own.bits.map(b => b.a)) : own?.a ?? 1;
      if (this.fades) { whole.push([c.at, n]); fade.push(a); key += `${chunk}/${n}${a < 1 ? a.toFixed(2) : ''},`; continue; } // (a contact sheet, going with what stands on it: feet.ts)
      if (a < 1 && glass.length < PANES) { if (this.bits) own!.bits!.forEach((b, k) => this.bits![k >> 2].setComponent(glass.length, k & 3, b.a)); glass.push([c.at, n, a]); } else { whole.push([c.at, n]); key += `${chunk}/${n},`; }
    }
    if (this.panes.length && (glass.length || this.panes[0].count)) {
      const to = this.panes[0].instanceMatrix;
      glass.forEach(([at, n, a], k) => { (to.array as Float32Array).set(at.subarray(n * 16, n * 16 + 16), k * 16); this.left!.setX(k, a); });
      to.needsUpdate = this.left!.needsUpdate = true; for (const b of this.bits ?? []) b.needsUpdate = true;
      for (const m of this.panes) { m.count = glass.length; m.visible = glass.length > 0; }
    }
    if (key === this.shown) return;
    this.shown = key;
    const to = this.mesh.instanceMatrix.array as Float32Array;
    whole.forEach(([at, n], k) => { for (let i = 0; i < 16; i++) to[k * 16 + i] = at[n * 16 + i]; if (fade.length) to[k * 16 + 5] += (1 - fade[k]) * 0.9; });
    this.mesh.renderOrder = this.order; this.mesh.count = whole.length; this.mesh.visible = whole.length > 0;
    this.mesh.instanceMatrix.clearUpdateRanges(); this.mesh.instanceMatrix.addUpdateRange(0, whole.length * 16); this.mesh.instanceMatrix.needsUpdate = true;
  }
  free() { this.group.remove(this.mesh); this.mesh.dispose(); }
  /** Let go altogether. */
  close() {
    this.free();
    if (!this.panes.length) return;
    const g = this.panes[0].geometry; for (const name of Object.keys(g.attributes)) if (!/^a(Left|Bits)/.test(name)) g.deleteAttribute(name); // (the shape is the whole ones' too)
    g.setIndex(null); g.dispose();
    for (const m of this.panes) { this.group.remove(m); m.dispose(); (m.material as THREE.Material).dispose(); }
    this.panes = [];
  }
}
