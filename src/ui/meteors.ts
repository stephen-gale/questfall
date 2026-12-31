// Rain of Fire's fireballs coming down out of the sky (Steve 2026-12-23): one on each enemy it hits (the engine's shots
// with a `fall`), and a few more on the ground between them so it looks a downpour with only one or two there. All of
// them are drawn with the other spells in flight (burst.ts Comets), so a whole pack costs one draw call.
import * as THREE from 'three';
import type { Shot, Vec } from '../engine/types';
import type { Fx } from './fx';

/** `drop`: s from first seen to landing; `from`: where that is, from where it lands (m); `total`: fireballs to a cast,
 *  the ground's making up what the enemies' don't (never fewer than `ground`), landing `first` to `last` s after it. */
const RAIN = { most: 48, drop: 0.42, from: new THREE.Vector3(-3.2, 11, -2.4), total: 11, ground: 4, first: 0.35, last: 0.95 };

export class Meteors {
  private strays: { x: number; z: number; t: number }[] = [];
  private p = new THREE.Vector3(); private down = RAIN.from.clone().negate();

  constructor(private fx: Fx) {}

  /** A cast at `c`: the ground's share of the fireballs, scattered within `radius` m. */
  rain(c: Vec, radius: number, hits: number) {
    const n = Math.max(RAIN.ground, RAIN.total - hits);
    for (let k = 0; k < n && this.strays.length < RAIN.most; k++) {
      const a = Math.random() * Math.PI * 2, r = radius * Math.sqrt(0.08 + Math.random() * 0.92);
      this.strays.push({ x: c.x + Math.sin(a) * r, z: c.z + Math.cos(a) * r, t: RAIN.first + (RAIN.last - RAIN.first) * (k + Math.random()) / n });
    }
  }

  update(shots: readonly Shot[], dt: number) {
    const put = (x: number, z: number, t: number) => {
      if (t > RAIN.drop) return;
      this.p.copy(RAIN.from).multiplyScalar(Math.max(0, t) / RAIN.drop); this.p.x += x; this.p.y += 0.4; this.p.z += z;
      this.fx.comets.put(this.p, this.down, 0.6, 0xff6a10, 0xffe9a8, 5.5);
    };
    for (const sh of shots) if (sh.fall !== undefined && !sh.direct) put(sh.pos.x, sh.pos.z, sh.fall);
    if (this.strays.length) this.strays = this.strays.filter(o => {
      if ((o.t -= dt) > 0) { put(o.x, o.z, o.t); return true; }
      this.fx.sparksAt(this.p.set(o.x, 0.3, o.z), UP, 5, 0xff5a10); this.fx.smoke.puff(o.x, o.z, 0.2, 1, 0x4a3a32, { size: 0.9, up: 1.2, alpha: 0.4 });
      return false;
    });
  }
}
const UP = new THREE.Vector3(0, 0.9, 0);
