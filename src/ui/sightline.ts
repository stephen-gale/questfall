import type * as THREE from 'three';

/** Whether the line from `p` towards the camera goes through a part's own box, `inv` the way into the part's space from
 *  the world's (`lift`: the hill under it), `slim` how much of the box across is really filled. */
export function between(inv: Float32Array, k: number, box: THREE.Box3, lift: number, slim: number, p: { x: number; y: number; z: number }, cam: { x: number; y: number; z: number }) {
  let t0 = 0, t1 = 1;
  const px = p.x, py = p.y - lift, pz = p.z, dx = cam.x - p.x, dy = cam.y - p.y, dz = cam.z - p.z;
  for (let c = 0; c < 3; c++) {
    const o = inv[k + c] * px + inv[k + 4 + c] * py + inv[k + 8 + c] * pz + inv[k + 12 + c], d = inv[k + c] * dx + inv[k + 4 + c] * dy + inv[k + 8 + c] * dz;
    const lo = box.min.getComponent(c), hi = box.max.getComponent(c), mid = (lo + hi) / 2, half = (hi - lo) / 2 * slim;
    if (Math.abs(d) < 1e-9) { if (Math.abs(o - mid) > half) return false; continue; }
    const a = (mid - half - o) / d, b = (mid + half - o) / d;
    t0 = Math.max(t0, Math.min(a, b)); t1 = Math.min(t1, Math.max(a, b));
    if (t0 > t1) return false;
  }
  return t1 > 0.01; // (not what he's only standing against)
}
