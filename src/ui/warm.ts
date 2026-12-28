// The shaders of what's about to be met, built before it's on the screen (2026-12-24: ten to twenty-five a zone were still
// being built as a new kind of mob, tree or rock first came into sight, each a hitch): the scenery's as each kind is laid,
// a mob's as its model comes in, a few a frame, and whatever's round you on arrival behind the loading screen. The graphics
// chip builds them alongside the game (quickShaders in gfx.ts), so asking early is what takes the wait away.
import * as THREE from 'three';
import { critterSamples } from './critters';
import { newPools } from './cull';
import { aimAt, markMob, outline } from './gfx';
import { freeFigure, makeFigure, ready, type ModelKey } from './models';
import { seaMat, wetSheet } from './water';

export class Warmer {
  /** Mobs' models whose shaders are asked for (or on their way: the model isn't in yet). */
  private asked = new Set<ModelKey>();
  private mobs: ModelKey[] = [];
  private done = new WeakSet<THREE.Material>();
  private wait = 0;
  /** Things to go through a few a frame. */
  private queue: THREE.Object3D[] = [];
  constructor(private renderer: THREE.WebGLRenderer, private scene: THREE.Scene, private camera: THREE.Camera) {}

  /** Everything in the zone ahead (its ground, water and grass; its scenery comes with the pools). */
  later(root: THREE.Object3D) { root.traverse(o => { if (materialsOf(o).length) this.queue.push(o); }); }

  /** The mobs of a zone, each as its model comes in. */
  expect(keys: ModelKey[]) { this.mobs = [...new Set(keys)].filter(k => !this.asked.has(k)); }

  /** Everything under this, seen or not. */
  all(root: THREE.Object3D) {
    this.renderer.compile(root, this.camera, this.scene);
    root.traverse(o => { for (const m of materialsOf(o)) this.done.add(m); });
  }

  /** What's laid and in already, all at once (behind the loading screen). */
  now() {
    // (What every mob carries: its bar, its level and the ground it's about to strike.)
    const g = new THREE.Group(), o = { transparent: true, depthWrite: false }, geo = new THREE.PlaneGeometry(), map = new THREE.Texture();
    map.colorSpace = THREE.SRGBColorSpace;
    for (const m of [new THREE.MeshBasicMaterial(o), new THREE.MeshBasicMaterial({ ...o, map })]) g.add(new THREE.Mesh(geo, m));
    // (And the waters, one of each: they're the same in every zone but for their colours.)
    const cell = new Set([-1, 0, 1].flatMap(x => [-1, 0, 1].map(z => `${x},${z}`))), look = { shallow: 0, deep: 0, glow: 0, bank: 0, glint: 0, foam: 0, murk: 1 };
    g.add(wetSheet('water', cell, cell, look, 0, 0), wetSheet('lava', cell, cell, look, 0, 0), new THREE.Mesh(geo, seaMat(look)));
    g.add(...critterSamples());
    this.all(g);
    newPools.length = 0;
    this.all(this.scene);
    for (const k of this.mobs.filter(ready)) this.mob(k);
  }

  /** Each frame: a couple of kinds of scenery, or a mob now and then. */
  step(dt: number) {
    for (let n = 0; n < 2;) {
      const m = newPools.shift() ?? this.queue.shift();
      if (!m) break;
      if (!m.parent || materialsOf(m).every(x => this.done.has(x))) continue;
      this.all(m); n++;
    }
    if ((this.wait -= dt) > 0 || newPools.length || this.queue.length) return;
    const k = this.mobs.find(ready);
    if (k) { this.mob(k); this.wait = 0.15; }
  }

  /** A mob as it will be drawn: lit apart, its outline, and the red one it has as your target. */
  private mob(k: ModelKey) {
    this.asked.add(k); this.mobs = this.mobs.filter(x => x !== k);
    const f = makeFigure(k);
    markMob(f.materials); outline(f.body); aimAt(f.body, true);
    this.renderer.compile(f.root, this.camera, this.scene);
    freeFigure(f.root);
  }
}
const materialsOf = (o: THREE.Object3D): THREE.Material[] => { const m = (o as THREE.Mesh).material; return !m ? [] : Array.isArray(m) ? m : [m]; };
