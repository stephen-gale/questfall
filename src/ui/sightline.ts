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

const corners = new WeakMap<THREE.BufferGeometry, Float32Array>();
/** A shape's triangles, corner by corner, in plain numbers. */
function cornersOf(g: THREE.BufferGeometry) {
  let c = corners.get(g);
  if (!c) {
    const p = g.getAttribute('position'), i = g.index, n = i ? i.count : p.count; c = new Float32Array(n * 3);
    for (let k = 0; k < n; k++) { const v = i ? i.getX(k) : k; c[k * 3] = p.getX(v); c[k * 3 + 1] = p.getY(v); c[k * 3 + 2] = p.getZ(v); }
    corners.set(g, c);
  }
  return c;
}
/** Whether that line really meets the part's own faces: a building or a ruin is mostly air, and he may stand in the middle of it. */
export function meets(inv: Float32Array, k: number, g: THREE.BufferGeometry, lift: number, p: { x: number; y: number; z: number }, cam: { x: number; y: number; z: number }) {
  const at = (x: number, y: number, z: number, w: number, c: number) => inv[k + c] * x + inv[k + 4 + c] * y + inv[k + 8 + c] * z + inv[k + 12 + c] * w;
  const py = p.y - lift, ox = at(p.x, py, p.z, 1, 0), oy = at(p.x, py, p.z, 1, 1), oz = at(p.x, py, p.z, 1, 2);
  const X = cam.x - p.x, Y = cam.y - p.y, Z = cam.z - p.z, dx = at(X, Y, Z, 0, 0), dy = at(X, Y, Z, 0, 1), dz = at(X, Y, Z, 0, 2), c = cornersOf(g);
  for (let t = 0; t < c.length; t += 9) {
    const ax = c[t], ay = c[t + 1], az = c[t + 2], ux = c[t + 3] - ax, uy = c[t + 4] - ay, uz = c[t + 5] - az, vx = c[t + 6] - ax, vy = c[t + 7] - ay, vz = c[t + 8] - az;
    const hx = dy * vz - dz * vy, hy = dz * vx - dx * vz, hz = dx * vy - dy * vx, det = ux * hx + uy * hy + uz * hz;
    if (det === 0) continue;
    const sx = ox - ax, sy = oy - ay, sz = oz - az, a = (sx * hx + sy * hy + sz * hz) / det;
    if (a < 0 || a > 1) continue;
    const qx = sy * uz - sz * uy, qy = sz * ux - sx * uz, qz = sx * uy - sy * ux, b = (dx * qx + dy * qy + dz * qz) / det;
    if (b < 0 || a + b > 1) continue;
    const d = (vx * qx + vy * qy + vz * qz) / det;
    if (d > 0.01 && d < 1) return true;
  }
  return false;
}
