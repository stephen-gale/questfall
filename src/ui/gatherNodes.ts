// Veins, herbs and schools of fish out in the zones (professions; nothing till PROFESSIONS.on): those near you, of the tier
// the zone gives, glittering as something to pick does; run up to, they burst in their own colour and are gone.
import * as THREE from 'three';
import { gatherSpots, type GatherSpot } from '../engine/gather';
import { tierHere } from '../engine/professions';
import { PROFESSIONS } from '../engine/tuning';
import type { State } from '../engine/types';
import { zoneKind } from '../engine/world';
import { blobMesh } from './gfx';
import { propGroup } from './world';

/** How near one is before it's drawn, how high its glitter climbs, and how long it takes to go (s). */
const SIGHT = 46, CLIMB = { ore: 2.1, herb: 1.8, fish: 1 }, GOING = 0.45;
/** Drawn bigger than life, to be picked out from the camera's height, and how far a pool's fish show over the water. */
const SIZE = { ore: 1.15, herb: 1.55, fish: 1.7 }, LEAP = 0.2;
/** Each kind's glitter by tier: the metal's, the flower's, and the water's. */
const SHINE = {
  ore: [0xffa860, 0xffd8b0, 0x9fd0ff, 0xa8e8b0, 0x70f0a0, 0xa8b0ff], herb: [0xfff0c0, 0xff8a70, 0xffd860, 0xc8a0ff, 0xb0f060, 0xd8b0ff], fish: [0xc8f0ff, 0xc8f0ff, 0xc8f0ff, 0xb0d0ff, 0xffe080, 0xb8e0ff],
};
interface One { at: number; spot: GatherSpot; root: THREE.Group; body: THREE.Group; halo: THREE.Sprite; glints: THREE.Sprite[]; rings: THREE.Mesh[]; gone: number | null }

export class GatherNodes {
  private group = new THREE.Group();
  private here = new Map<number, One>();
  private going: One[] = [];
  private key = '';
  private ringShape = new THREE.RingGeometry(0.9, 1, 28).rotateX(-Math.PI / 2);
  /** The models in use (letGoProps leaves them be). */
  readonly kinds = new Set<string>();

  constructor(scene: THREE.Scene, private glowTex: THREE.Texture) { scene.add(this.group); }

  sync(s: State, time: number, dt: number) {
    if (!PROFESSIONS.on) return;
    const zone = zoneKind(s.worldSeed), tier = tierHere(zone, s.level), key = `${s.worldSeed}:${tier}`, down = s.picked?.[zone], p = s.player.pos;
    if (key !== this.key) { for (const o of [...this.here.values(), ...this.going]) this.drop(o); this.here.clear(); this.going = []; this.kinds.clear(); this.key = key; }
    gatherSpots(s.worldSeed).forEach((spot, at) => {
      const near = down?.[at] === undefined && Math.hypot(spot.x - p.x, spot.z - p.z) < SIGHT, had = this.here.get(at);
      if (near && !had) this.here.set(at, this.make(at, spot, tier));
      else if (!near && had) { this.here.delete(at); if (down?.[at] === undefined) this.drop(had); else { had.gone = 0; this.going.push(had); } }
    });
    for (const o of this.here.values()) this.live(o, time);
    this.going = this.going.filter(o => {
      const f = (o.gone! += dt) / GOING;
      if (f >= 1) { this.drop(o); return false; }
      o.body.scale.setScalar(SIZE[o.spot.kind] * (1 - f * f)); for (const g of [o.halo, ...o.glints, ...o.rings]) g.visible = false;
      return true;
    });
  }

  private live(o: One, time: number) {
    const climb = CLIMB[o.spot.kind], pulse = Math.sin(time * 2.6 + o.at);
    o.halo.material.opacity = 0.3 + pulse * 0.1;
    o.glints.forEach((g, n) => {
      const rise = (time * 0.35 + n * 0.27 + o.at * 0.13) % 1;
      g.position.y = 0.25 + rise * climb; g.scale.setScalar(0.32 * (1 - rise * 0.5) * (0.4 + Math.max(0, Math.sin(time * 4 + n * 2.1))));
      g.material.opacity = Math.min(1, (1 - rise) * 1.6);
    });
    if (o.spot.kind !== 'fish') return;
    o.body.rotation.y = -time * 0.7;
    o.rings.forEach((r, n) => { const f = (time * 0.4 + n / o.rings.length) % 1; r.scale.setScalar(0.5 + f * 1.7); (r.material as THREE.MeshBasicMaterial).opacity = Math.sin(f * Math.PI) * 0.5; });
  }

  private make(at: number, spot: GatherSpot, tier: number): One {
    const root = new THREE.Group(), body = new THREE.Group(), glints: THREE.Sprite[] = [], rings: THREE.Mesh[] = [], fish = spot.kind === 'fish';
    root.position.set(spot.x, fish ? 0.06 : -0.04, spot.z); root.add(body); if (!fish) root.add(blobMesh(0.45));
    body.rotation.y = Math.sin(spot.x * 12.9898 + spot.z * 78.233) * 0.6; body.position.y = fish ? LEAP : 0; body.scale.setScalar(SIZE[spot.kind]); // (its best side to the camera)
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: SHINE[spot.kind][tier - 1], transparent: true, opacity: 0.3, blending: THREE.AdditiveBlending, depthWrite: false }));
    halo.position.y = fish ? 0.25 : 0.8; halo.scale.setScalar(fish ? 3 : 2.8); halo.renderOrder = 5; root.add(halo);
    for (let n = 0; n < 3; n++) {
      const g = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: n ? SHINE[spot.kind][tier - 1] : 0xffffff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false }));
      g.position.set(Math.cos(n * 2.1) * 0.5, 0, Math.sin(n * 2.1) * 0.5); g.renderOrder = 6; root.add(g); glints.push(g);
    }
    if (fish) for (let n = 0; n < 2; n++) {
      const r = new THREE.Mesh(this.ringShape, new THREE.MeshBasicMaterial({ color: 0xe8f8ff, transparent: true, depthWrite: false }));
      r.renderOrder = 3; root.add(r); rings.push(r);
    }
    this.group.add(root);
    const model = fish ? 'gn_fish' : `gn_${spot.kind}_${tier}`;
    this.kinds.add(model);
    void propGroup(model).then(g => body.add(g)).catch(() => { /* (no model: the glitter alone) */ });
    return { at, spot, root, body, halo, glints, rings, gone: null };
  }

  /** The colour of a zone's veins, herbs or pools, for the burst as one's picked. */
  static shine = (kind: GatherSpot['kind'], tier: number) => SHINE[kind][tier - 1];

  private drop(o: One) {
    this.group.remove(o.root);
    for (const g of [o.halo, ...o.glints]) g.material.dispose();
    for (const r of o.rings) (r.material as THREE.Material).dispose();
  }
}
