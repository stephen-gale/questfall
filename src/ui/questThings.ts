// The things in the world for gather and use quests (Steve, 2026-12-17): crates, herbs, cargo, a command tent,
// each where the engine laid it (State.nodes), glittering gold just as a lootable body does (Steve 2026-12-19: "twinkle
// like a corpse": the same halo, dozen glints and pulsing glow on the thing itself), so it reads as something to click; tapped (or Loot pressed beside it), it's picked up or used and goes.
import * as THREE from 'three';
import { heightAt } from './terrain';
import { blobMesh } from './gfx';
import { propGroup } from './world';
import { QUESTS } from '../engine/talents';
import type { State } from '../engine/types';

/** How big each thing is drawn (its largest side, in metres), and how it's turned. */
const SIZE: Record<string, number> = {
  mk_crate: 1.0, sw_flower_1: 0.7, sw_flower_2: 0.7, sw_flower_3: 0.75, sw_flower_4: 0.75, sw_mush_1: 0.7, sw_mush_3: 0.7,
  sw_vine: 0.9, pk_barrel: 1.0, tent: 2.6, hw_dirt_grave: 1.9, mk_cauldron: 1.1, rb_stone_l: 1.5, flag: 2.2, mk_chain: 0.9, lm_q_poster: 2.2, lm_q_spot: 1.35, // (these two our own: scripts/blender/lm_quest.py)
};

/** Quest items' gold, as on a body with quest loot in it (view.lootColour). */
const GOLD = 0xffd040;

interface One { root: THREE.Group; glow: THREE.Sprite; glints: THREE.Sprite[]; quest: string; done: boolean; mats: THREE.MeshStandardMaterial[]; wide: number }

const planted = (quest: string) => QUESTS.find(o => o.id === quest)?.fx === 'plant';

/** A prop's own copies of its materials, lit from within in `colour`, so it can glow without lighting up every other of its kind in the world. */
export function ownGlow(g: THREE.Object3D, colour: number) {
  const mats: THREE.MeshStandardMaterial[] = [];
  g.traverse(c => {
    const mesh = c as THREE.Mesh;
    if (!mesh.isMesh) return;
    const own = (Array.isArray(mesh.material) ? mesh.material : [mesh.material]).map(mt => {
      const cp = mt.clone() as THREE.MeshStandardMaterial;
      cp.onBeforeCompile = mt.onBeforeCompile; cp.customProgramCacheKey = mt.customProgramCacheKey; // (the hills, paint and wind)
      if (cp.emissive) { cp.emissive.setHex(colour); mats.push(cp); }
      return cp;
    });
    mesh.material = Array.isArray(mesh.material) ? own : own[0];
  });
  return mats;
}

export class QuestThings {
  readonly group = new THREE.Group();
  private list = new Map<number, One>();
  private seed = -1;

  constructor(scene: THREE.Scene, private glowTex: THREE.Texture) { scene.add(this.group); }

  /** The things out in the world just now, as the engine has them (new ones made, gone ones taken away). */
  sync(s: State, time: number) {
    // (A planted thing (a waymarker, a snare) is drawn once it's planted, standing, with no glitter; before, only the
    // glittering spot it goes in. Anything else is drawn until it's used or picked up.)
    const want = s.nodes?.seed === s.worldSeed ? s.nodes.list.filter(n => (!n.done || planted(n.quest)) && QUESTS.find(o => o.id === n.quest)?.kind !== 'explore') : []; // (a place to scout has nothing drawn: the maps and arrow lead there)
    if (this.seed !== s.worldSeed) { for (const id of [...this.list.keys()]) this.drop(id); this.seed = s.worldSeed; }
    for (const id of [...this.list.keys()]) { const n = want.find(o => o.id === id); if (!n || !!n.done !== this.list.get(id)!.done) this.drop(id); }
    for (const n of want) if (!this.list.has(n.id)) this.make(n.id, n.quest, n.pos.x, n.pos.z, !!n.done);
    // A soft halo pulsing over each, a dozen glints twinkling and drifting up off it, and the thing itself glowing gold
    // in time with the halo: as a body with loot in it (view.drawSparkle and its shine), so the two read alike.
    for (const [id, o] of this.list) {
      if (o.done) continue;
      const m = o.glow.material, pulse = Math.sin(time * 3.5 + id);
      m.opacity = 0.32 + pulse * 0.14; o.glow.scale.setScalar(o.wide * (1 + pulse * 0.13)); // (no wider than suits it: a flower was lost in its own light)
      for (const mat of o.mats) mat.emissiveIntensity = 0.1 + pulse * 0.06; // (fainter than a body's: a flat-coloured prop washes out to a yellow block at its strength)
      o.glints.forEach((g, n) => {
        const k = n + 1, tw = Math.max(0, Math.sin(time * (3.1 + k * 0.37) + k * 1.7 + id)), rise = (time * 0.45 + k * 0.23 + id * 0.17) % 1;
        g.scale.setScalar((0.18 + tw * 0.6) * (1 - rise * 0.5) * Math.min(1, o.wide / 2.2));
        g.position.y = 0.15 + rise * 1.5;
        g.material.opacity = Math.min(1, (1 - rise) * 1.6);
      });
    }
  }

  private make(id: number, quest: string, x: number, z: number, done = false) {
    const q = QUESTS.find(o => o.id === quest), kind = q?.thing ?? 'mk_crate';
    const root = new THREE.Group();
    root.position.set(x, 0, z); root.rotation.y = ((x * 12.9898 + z * 78.233) % 6.28) * (kind === 'poster' ? 0.12 : 1); // (a notice faces you, more or less)
    if (done || planted(quest)) {
      if (!done) { this.glitter(id, root, quest, done); return this.model(id, root, 'lm_q_spot'); } // (the bare spot, to plant it in)
      this.group.add(root); this.list.set(id, { root, glow: new THREE.Sprite(), glints: [], quest, done, mats: [], wide: 0 });
      return this.model(id, root, kind);
    }
    this.glitter(id, root, quest, done);
    this.model(id, root, kind === 'poster' ? 'lm_q_poster' : kind);
  }

  private glitter(id: number, root: THREE.Group, quest: string, done: boolean) {
    const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: GOLD, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false }));
    glow.position.y = 0.45; glow.scale.setScalar(2.4); glow.renderOrder = 5; root.add(glow);
    const glints: THREE.Sprite[] = [];
    for (let n = 0; n < 12; n++) {
      const k = n + 1, a = k * 2.4, r = 0.2 + (k % 4) * 0.2;
      const g = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.glowTex, color: (k - 1) % 3 ? GOLD : 0xfffbe0, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false }));
      g.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); g.renderOrder = 6; root.add(g); glints.push(g);
    }
    this.group.add(root);
    this.list.set(id, { root, glow, glints, quest, done, mats: [], wide: 2.2 });
  }

  private model(id: number, root: THREE.Group, kind: string) {
    void propGroup(kind).then(g => {
      if (this.list.get(id)?.root !== root) return; // (gone meanwhile)
      const box = new THREE.Box3().setFromObject(g), size = box.getSize(new THREE.Vector3());
      const k = (SIZE[kind] ?? 1) / Math.max(0.01, size.x, size.y, size.z);
      g.scale.setScalar(k); g.position.y = -box.min.y * k;
      const o = this.list.get(id)!;
      if (!o.done) { o.mats = ownGlow(g, GOLD); o.wide = Math.max(1.3, Math.min(2.2, (SIZE[kind] ?? 1) * 1.8)); }
      root.add(g); if (size.y * k > 0.35) root.add(blobMesh(Math.max(size.x, size.z) * k * 0.45)); // (nothing under what lies flat)
    }).catch(() => { /* (no model: the glitter alone) */ });
  }

  private drop(id: number) {
    const o = this.list.get(id);
    if (!o) return;
    this.group.remove(o.root);
    this.list.delete(id);
  }

  /** The thing drawn nearest a point on the screen (within 56 px of it), for tapping one. */
  nodeAt(x: number, y: number, camera: THREE.Camera, w: number, h: number): number | null {
    let best: number | null = null, bd = 56;
    for (const [id, o] of this.list) {
      for (const up of [0.3, 0.9]) {
        const p = o.root.position.clone(); p.y += up + heightAt(p.x, p.z); p.project(camera);
        if (p.z > 1) continue;
        const d = Math.hypot((p.x + 1) / 2 * w - x, (1 - p.y) / 2 * h - y);
        if (d < bd) { bd = d; best = id; }
      }
    }
    return best;
  }

  /** Where a thing stands (for its going's effect), if it's drawn. */
  at(id: number) { return this.list.get(id)?.root.position.clone() ?? null; }
}
