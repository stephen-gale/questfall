// Screen effects: sparks, slash arcs, ground rings, floating damage numbers and camera shake.
import * as THREE from 'three';
import { Comets, Rubble, Smoke } from './burst';
import { Ripples } from './ripples';
import { Beams, Marks } from './marks';
import { heightAt } from './terrain';
import { bubbleMat, burnMat, LIFTED, ringMat, scorchMat, sparkTexture, sweepMat, tint, veinMat } from './glow';
import { flatDisc, ON_GROUND } from './gfx';
import { flashLight } from './light';

interface Spark { pos: THREE.Vector3; vel: THREE.Vector3; life: number; max: number; colour: THREE.Color; float?: boolean; ember?: true }
interface Fade { mesh: THREE.Mesh; life: number; max: number; grow: number; opacity: number; spin?: number; key: string; keepGeo: boolean; still?: true }
/** A glowing shape (glow.ts): its shader fades it by `t`. */
interface Glow { mesh: THREE.Mesh; mat: THREE.ShaderMaterial; life: number; max: number; grow: number; key: string }

/** Most sparks alive at once (all drawn in one go). */
const MAX_SPARKS = 320;
/** Scorched ground at once (the oldest goes), and how long each lasts (s). */
const SCORCH = { most: 8, life: 3.2 };

// Speed: nothing here is made and thrown away per effect. Sparks are one instanced mesh (one draw call however many),
// and every material goes back to a pool when its effect ends instead of being disposed: once the last material
// using a shader is disposed, three.js deletes the shader, and the next effect has to compile it again mid-fight
// (the stutter on every Thunderclap). Ring and slash shapes are made once per size and kept.
const mixed = (a: number, b: number, k: number) => [16, 8, 0].reduce((o, s) => o | Math.round((a >> s & 255) * (1 - k) + (b >> s & 255) * k) << s, 0);
export class Fx {
  private sparks: Spark[] = [];
  private fades: Fade[] = [];
  private glows: Glow[] = [];
  private sparkMesh: THREE.InstancedMesh;
  private pool = new Map<string, THREE.Material[]>();
  private geos = new Map<string, THREE.BufferGeometry>();
  private trauma = 0;
  /** What a blow throws about, and spells in flight: burst.ts. */
  readonly smoke: Smoke; readonly rubble: Rubble; readonly comets: Comets;
  /** The shapes moves strike with, and what runs from one to another: marks.ts. */
  readonly marks: Marks; readonly beams: Beams;
  /** What the water does round whoever's in it. */
  readonly ripples: Ripples;
  shake = new THREE.Vector3();
  private m4 = new THREE.Matrix4(); private v3 = new THREE.Vector3(); private s3 = new THREE.Vector3(); private c3 = new THREE.Color();
  private up = new THREE.Vector3(0, 1, 0); private along = new THREE.Vector3(); private side = new THREE.Vector3(); private eye = new THREE.Vector3();

  constructor(private scene: THREE.Scene, private camera: THREE.Camera, private layer: HTMLElement) {
    this.sparkMesh = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.34, 1.05),
      new THREE.MeshBasicMaterial({ map: sparkTexture(), side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }), MAX_SPARKS);
    this.sparkMesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(MAX_SPARKS * 3), 3);
    this.sparkMesh.count = 0; this.sparkMesh.frustumCulled = false;
    this.scene.add(this.sparkMesh);
    this.smoke = new Smoke(scene, camera); this.rubble = new Rubble(scene, this.smoke); this.comets = new Comets(scene, camera); this.marks = new Marks(scene, camera); this.beams = new Beams(scene, camera); this.ripples = new Ripples(scene);
  }

  /** Compile the effects' shaders up front (while loading), so the first hit or Thunderclap doesn't stall to do it. */
  warm(renderer: THREE.WebGLRenderer) {
    const tmp: { mesh: THREE.Mesh; m: THREE.Material; key: string }[] = [THREE.FrontSide, THREE.DoubleSide].map(side => { const { m, key } = this.basic(0xffffff, 0, side); const mesh = new THREE.Mesh(this.geo('warm', () => new THREE.PlaneGeometry(0.01, 0.01)), m); mesh.position.y = -50; this.scene.add(mesh); return { mesh, m, key }; });
    for (const [key, make] of [['sweep', sweepMat], ['ringGlow', ringMat], ['scorch', scorchMat], ['burn', burnMat], ['vein', veinMat], ['bubble', bubbleMat]] as const) { const m = this.mat(key, make), mesh = new THREE.Mesh(this.geo('warm', () => new THREE.PlaneGeometry(0.01, 0.01)), m); mesh.position.y = -50; this.scene.add(mesh); tmp.push({ mesh, m, key }); }
    const once = [this.smoke, this.rubble, this.comets, this.marks, this.beams, this.ripples].map(o => (o as unknown as { mesh: THREE.InstancedMesh }).mesh); for (const m of once) m.visible = true;
    renderer.compile(this.scene, this.camera);
    for (const m of once) m.visible = false;
    for (const { mesh, m, key } of tmp) { this.scene.remove(mesh); this.done(key, m); }
  }

  /** A material from the pool (or a new one), for an effect; `done` puts it back. */
  private mat<M extends THREE.Material>(key: string, make: () => M): M {
    const free = this.pool.get(key);
    return (free?.pop() as M | undefined) ?? make();
  }
  private done(key: string, m: THREE.Material) { (this.pool.get(key) ?? this.pool.set(key, []).get(key)!).push(m); }
  private basic(colour: number, opacity: number, side: THREE.Side = THREE.FrontSide) {
    const key = `basic${side}`;
    const m = this.mat(key, () => new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side }));
    m.color.setHex(colour); m.opacity = opacity;
    return { m, key };
  }
  private geo(key: string, make: () => THREE.BufferGeometry) { let g = this.geos.get(key); if (!g) this.geos.set(key, g = make()); return g; }

  /** One spark, flying off from `pos` at `vel` (drawn with all the others). */
  private spark(pos: THREE.Vector3, vel: THREE.Vector3, life: number, max: number, colour: number, float = false, ember = false) {
    if (this.sparks.length >= MAX_SPARKS) this.sparks.shift();
    this.sparks.push({ pos: pos.clone(), vel, life, max, colour: new THREE.Color(colour), float, ...(ember ? { ember: true as const } : {}) });
  }

  /** A burst of sparks flying away from a hit. */
  sparksAt(pos: THREE.Vector3, dir: THREE.Vector3, count: number, colour = 0xfff0b0) {
    for (let k = 0; k < count; k++) {
      const v = new THREE.Vector3(dir.x + (Math.random() - 0.5) * 1.6, 0.4 + Math.random() * 1.2, dir.z + (Math.random() - 0.5) * 1.6).normalize().multiplyScalar(4 + Math.random() * 5);
      const life = 0.18 + Math.random() * 0.18;
      this.spark(pos, v, life, life, colour);
    }
  }

  /** Something going into the water: rings on it, and drops flung up. */
  splash(x: number, z: number, size: number, tar = false) {
    this.ripples.ring(x, z, size * 2.6, 1, tar); this.ripples.ring(x, z, size * 1.5, 0.8, tar);
    if (!tar) this.drops(x, z, size * 0.5, Math.round(6 + size * 8), 1.5);
  }
  /** Drops of water thrown up within `r` m, falling back. */
  drops(x: number, z: number, r: number, n: number, k = 1) {
    for (let j = 0; j < n; j++) {
      const a = Math.random() * 6.283, d = r * (0.6 + Math.random() * 0.5), out = 0.5 + Math.random() * 0.9, life = 0.22 + Math.random() * 0.2;
      this.spark(new THREE.Vector3(x + Math.sin(a) * d, 0.12, z + Math.cos(a) * d), new THREE.Vector3(Math.sin(a) * out, (1.1 + Math.random() * 1.5) * k, Math.cos(a) * out), life, life, 0x5f8890, false, true);
    }
  }

  /** A band round part of a circle, lying flat with its middle towards +Z: u along it, v across (1 outside). */
  private band(inner: number, outer: number, arc: number, n: number) {
    return this.geo(`band${inner.toFixed(2)}|${outer.toFixed(2)}|${arc.toFixed(2)}`, () => {
      const rows = 3, pos: number[] = [], uv: number[] = [], idx: number[] = [];
      for (let i = 0; i <= n; i++) for (let j = 0; j < rows; j++) { const a = (i / n - 0.5) * arc, v = j / (rows - 1), r = inner + (outer - inner) * v; pos.push(Math.sin(a) * r, 0, Math.cos(a) * r); uv.push(i / n, v); }
      for (let i = 0; i < n; i++) for (let j = 0; j < rows - 1; j++) { const k = i * rows + j; idx.push(k, k + 1, k + rows, k + 1, k + rows + 1, k + rows); }
      const g = new THREE.BufferGeometry(); g.setIndex(idx); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
      g.computeBoundingSphere(); g.boundingSphere!.radius += 10; // (the hills lift it in the shader)
      return g;
    });
  }
  private glow(key: string, make: () => THREE.ShaderMaterial, geo: THREE.BufferGeometry, colour: number, opacity: number, life: number, grow: number) {
    const mat = this.mat(key, make), mesh = new THREE.Mesh(geo, mat);
    tint(mat, colour); mat.uniforms.t.value = 0; mat.uniforms.a.value = opacity;
    this.scene.add(mesh); this.glows.push({ mesh, mat, life, max: life, grow, key });
    return mesh;
  }

  /** The sword's sweep: a glowing crescent in front of the warrior, white-hot along its edge. */
  slash(pos: THREE.Vector3, facing: number, arc: number, radius: number, colour = 0xffffff, tilt = 0) {
    const mesh = this.glow('sweep', sweepMat, this.band(Math.max(radius * 0.25, radius - 2.8), radius * 1.08, arc, 28), colour, 1, 0.34, 0.1);
    mesh.position.set(pos.x, 0.9, pos.z); mesh.rotation.order = 'YXZ'; mesh.rotation.y = facing; mesh.rotation.z = tilt; mesh.renderOrder = 5;
    flashLight(pos.x + Math.sin(facing) * radius * 0.5, pos.z + Math.cos(facing) * radius * 0.5, radius * 1.8, colour, 0.25);
  }

  /** A flat ring that grows and fades (impacts, parries, charges), its light on the ground round it. */
  ring(pos: THREE.Vector3, radius: number, colour: number, life = 0.35, width = 0.12, opacity = 0.9) {
    const w = Math.min(radius, width * 2.6 + 0.12);
    const mesh = this.glow('ringGlow', ringMat, this.band(radius - w, radius + width * 0.4, Math.PI * 2, 44), colour, Math.min(1, opacity * 1.1), life, 1.4);
    mesh.position.set(pos.x, 0.06, pos.z); mesh.renderOrder = 3;
    if (radius >= 0.9) flashLight(pos.x, pos.z, Math.min(9, 2 + radius * 2.4), colour, life);
  }

  /** The mark a big blow leaves: scorched ground `radius` m round, cracked, the cracks glowing in its colour as they
   *  cool, and embers rising off it. (Pale skills, frost and holy, hardly darken the ground.) */
  scorch(x: number, z: number, radius: number, colour: number) {
    const old = this.glows.filter(g => g.key === 'scorch');
    if (old.length >= SCORCH.most) old[0].life = 0;
    const geo = this.geo('scorch', () => { const g = new THREE.PlaneGeometry(2, 2, 8, 8); g.rotateX(-Math.PI / 2); g.computeBoundingSphere(); g.boundingSphere!.radius += 10; return g; });
    const mesh = this.glow('scorch', scorchMat, geo, colour, 1, SCORCH.life, 0), pale = Math.min(colour >> 16, colour >> 8 & 255, colour & 255) / 255, cold = (colour & 255) > (colour >> 16);
    (mesh.material as THREE.ShaderMaterial).uniforms.dark.value = cold ? 0.3 : 0.75 - pale * 0.5;
    mesh.position.set(x, 0.045, z); mesh.rotation.y = Math.random() * 6.28; mesh.scale.setScalar(radius * 1.15); mesh.renderOrder = 1;
    this.embers(x, z, radius * 0.8, Math.round(6 + radius * 3), colour);
    this.smoke.puff(x, z, radius * 0.5, Math.min(6, 2 + Math.round(radius)), cold || pale > 0.55 ? mixed(colour, 0xe8f0f8, 0.6) : 0x3a322e, { size: 0.55 + radius * 0.28, up: 1.3, out: 0.35, alpha: cold ? 0.34 : 0.42, life: 1.3 });
    flashLight(x, z, 3 + radius * 1.8, colour, 0.6);
  }

  /** A bubble gone pop: drops flung out from it, and a breath of what was in it. */
  pop(pos: THREE.Vector3, r: number, colour: number) {
    for (let k = 0; k < 14; k++) { const d = new THREE.Vector3(Math.random() - 0.5, Math.random() - 0.35, Math.random() - 0.5).normalize(), life = 0.25 + Math.random() * 0.25; this.spark(this.v3.copy(pos).addScaledVector(d, r), d.clone().multiplyScalar(1.6 + Math.random() * 1.6), life, life, colour, true); }
    this.smoke.puff(pos.x, pos.z, r * 0.4, 3, colour, { size: 0.5 + r, up: 0.7, out: 0.4, alpha: 0.3, y: pos.y });
  }
  /** Embers rising slowly off the ground within `radius` m, drifting and winking out. */
  embers(x: number, z: number, radius: number, n: number, colour: number) {
    for (let k = 0; k < n; k++) {
      const a = Math.random() * 6.28, r = radius * Math.sqrt(Math.random()), life = 0.7 + Math.random() * 1.1;
      this.spark(this.v3.set(x + Math.sin(a) * r, 0.1 + Math.random() * 0.3, z + Math.cos(a) * r), new THREE.Vector3((Math.random() - 0.5) * 0.7, 0.8 + Math.random() * 1.5, (Math.random() - 0.5) * 0.7), life, life, colour, true, true);
    }
  }

  /** A floating number (or word) over a point in the world, pinned there as the camera moves. With `over`, it rides
   *  above that object instead (a hit's number over the enemy's health bar, following him as WoW's do). */
  text(pos: THREE.Vector3, label: string, cls: string, over?: THREE.Object3D) {
    const v = pos.clone(); if (!over) v.y += 1.9 + heightAt(v.x, v.z); // (on the hills: terrain.ts)
    const el = document.createElement('div');
    el.className = `pop ${cls}`;
    el.textContent = label;
    el.style.setProperty('--dx', `${(Math.random() - 0.5) * (over ? 70 : 40)}px`);
    const pop = { el, pos: v, over };
    this.place(pop);
    this.layer.appendChild(el); this.pops.add(pop);
    const gone = () => { el.remove(); this.pops.delete(pop); };
    el.addEventListener('animationend', gone); setTimeout(gone, 3200); // (each lasts as long as its animation)
  }

  /** The same at a set place on the screen, over whatever card is up: `y` px down, in the middle. */
  textOver(y: number, label: string, cls: string) {
    const el = document.createElement('div');
    el.className = `pop over ${cls}`; el.textContent = label; el.style.top = `${y}px`;
    document.body.appendChild(el);
    el.addEventListener('animationend', () => el.remove()); setTimeout(() => el.remove(), 3200);
  }

  private pops = new Set<{ el: HTMLElement; pos: THREE.Vector3; over?: THREE.Object3D }>();
  private place(p: { el: HTMLElement; pos: THREE.Vector3; over?: THREE.Object3D }) {
    const v = this.v3;
    if (p.over) { p.over.getWorldPosition(v); v.y += 0.4 + heightAt(v.x, v.z); } else v.copy(p.pos); // (over: clear of the target's nameplate; figures stand at 0, the ground's height added in their shader)
    v.project(this.camera);
    p.el.style.left = `${(v.x * 0.5 + 0.5) * 100}%`;
    p.el.style.top = `${(-v.y * 0.5 + 0.5) * 100}%`;
    p.el.style.visibility = v.z > 1 ? 'hidden' : ''; // (behind the camera)
  }

  /** The level-up "ding": a golden pillar of light round the warrior, a burst ring and sparks drifting up. */
  /** The level-up: a towering column of golden light bursting up from the ground, a second brighter core inside it,
   *  sparks spiralling up round you, three shockwave rings, and a flash of warm light over everything near. */
  levelUp(pos: THREE.Vector3) {
    const column = (radius: number, height: number, life: number, colour: number, swirl: number) => {
      const geo = this.geo(`col${radius}|${height}`, () => { const g = new THREE.CylinderGeometry(radius, radius * 1.15, height, 40, 1, true); g.translate(0, height / 2, 0); return g; });
      const key = `column${swirl}`;
      const mat = this.mat(key, () => new THREE.ShaderMaterial({
        uniforms: { t: { value: 0 }, c: { value: new THREE.Color(colour) } },
        vertexShader: LIFTED,
        fragmentShader: `uniform float t; uniform vec3 c; varying vec2 vUv; void main() {
          float rise = smoothstep(0.0, 0.12, t);                         // shoots up fast
          float fade = 1.0 - smoothstep(0.45, 1.0, t);
          float bands = 0.6 + 0.4 * sin(vUv.x * ${swirl.toFixed(1)} + vUv.y * 8.0 - t * 26.0);
          float a = pow(clamp(1.0 - vUv.y, 0.0, 1.0), 1.3) * step(vUv.y, rise) * fade * bands;
          gl_FragColor = vec4(c * a * 1.6, a); }`,
        transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
      }));
      mat.uniforms.t.value = 0; (mat.uniforms.c.value as THREE.Color).setHex(colour);
      const m = new THREE.Mesh(geo, mat);
      m.position.set(pos.x, 0, pos.z);
      this.scene.add(m);
      const start = performance.now();
      const tick = () => {
        const t = (performance.now() - start) / (life * 1000);
        mat.uniforms.t.value = t;
        m.rotation.y += 0.04;
        m.scale.set(1 + t * 0.35, 1, 1 + t * 0.35);
        if (t < 1) requestAnimationFrame(tick); else { this.scene.remove(m); this.done(key, mat); }
      };
      requestAnimationFrame(tick);
    };
    flashLight(pos.x, pos.z, 13, 0xffc850, 1.8);
    column(1.3, 16, 2.2, 0xffc850, 30);
    column(0.6, 18, 1.8, 0xfff4d0, 18);
    // A warm glow on the ground round the warrior (a lit disc, not a real light: adding a light makes every material
    // recompile, which stalls the game).
    const { m: glowMat, key: gk } = this.basic(0xffc860, 0);
    const disc = new THREE.Mesh(this.geo('disc4.5', () => flatDisc(4.5)), glowMat);
    disc.position.set(pos.x, ON_GROUND.y, pos.z);
    this.scene.add(disc);
    const t0 = performance.now();
    const glow = () => {
      const t = (performance.now() - t0) / 1600;
      glowMat.opacity = 0.55 * Math.max(0, t < 0.08 ? t / 0.08 : 1 - (t - 0.08) / 0.92);
      if (t < 1) requestAnimationFrame(glow); else { this.scene.remove(disc); this.done(gk, glowMat); }
    };
    requestAnimationFrame(glow);
    // Three shockwave rings, one after another.
    this.ring(pos, 3.2, 0xffd060, 0.7, 0.35);
    setTimeout(() => this.ring(pos, 2.4, 0xfff2b0, 0.6, 0.25), 120);
    setTimeout(() => this.ring(pos, 4.2, 0xffb840, 0.9, 0.3), 260);
    // Sparks spiralling up round you.
    for (let k = 0; k < 60; k++) {
      const a = (k / 60) * Math.PI * 6, r = 0.7 + (k % 5) * 0.15;
      const at = new THREE.Vector3(pos.x + Math.sin(a) * r, 0.1 + (k / 60) * 1.2, pos.z + Math.cos(a) * r);
      const v = new THREE.Vector3(Math.cos(a) * 1.6, 4 + (k % 7) * 0.7, -Math.sin(a) * 1.6);
      this.spark(at, v, 1.2 + (k % 4) * 0.25, 2, k % 3 ? 0xffd870 : 0xfff6d8, true);
    }
    this.kick(0.6);
  }

  ding(pos: THREE.Vector3, colour = 0xffd060) {
    const geo = this.geo('ding', () => { const g = new THREE.CylinderGeometry(1.1, 1.1, 7, 32, 1, true); g.translate(0, 3.5, 0); return g; });
    const mat = this.mat('ding', () => new THREE.ShaderMaterial({
      uniforms: { t: { value: 0 }, c: { value: new THREE.Color() } },
      vertexShader: LIFTED,
      fragmentShader: 'uniform float t; uniform vec3 c; varying vec2 vUv; void main() { float a = (1.0 - vUv.y) * (1.0 - t) * (0.55 + 0.45 * sin(vUv.x * 40.0 + t * 20.0)); gl_FragColor = vec4(c * a, a); }',
      transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
    }));
    mat.uniforms.t.value = 0; (mat.uniforms.c.value as THREE.Color).setHex(colour).lerp(new THREE.Color(0xffffff), 0.25);
    const pillar = new THREE.Mesh(geo, mat);
    pillar.position.set(pos.x, 0, pos.z);
    this.scene.add(pillar);
    const start = performance.now();
    const tick = () => {
      const t = (performance.now() - start) / 1400;
      mat.uniforms.t.value = t;
      pillar.scale.set(1 + t * 0.6, 1, 1 + t * 0.6);
      if (t < 1) requestAnimationFrame(tick); else { this.scene.remove(pillar); this.done('ding', mat); }
    };
    requestAnimationFrame(tick);
    flashLight(pos.x, pos.z, 9, colour, 1.1);
    this.ring(pos, 2.2, colour, 0.6, 0.25);
    this.ring(pos, 1.2, 0xfff2b0, 0.45, 0.15);
    for (let k = 0; k < 24; k++) {
      const a = Math.random() * Math.PI * 2, r = 0.4 + Math.random() * 0.8;
      const at = new THREE.Vector3(pos.x + Math.sin(a) * r, 0.2 + Math.random() * 1.5, pos.z + Math.cos(a) * r);
      const v = new THREE.Vector3(Math.sin(a) * 0.4, 3 + Math.random() * 3, Math.cos(a) * 0.4);
      this.spark(at, v, 1 + Math.random() * 0.5, 1.5, colour, true);
    }
  }

  /** A jagged bolt of lightning between two points, gone in a blink (a shockwave's crackle). */
  bolt(from: THREE.Vector3, to: THREE.Vector3) {
    const pts: THREE.Vector3[] = [], n = 7;
    for (let k = 0; k <= n; k++) {
      const p = from.clone().lerp(to, k / n);
      if (k > 0 && k < n) p.add(new THREE.Vector3((Math.random() - 0.5) * 0.6, (Math.random() - 0.5) * 0.6, (Math.random() - 0.5) * 0.6));
      pts.push(p);
    }
    const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0), 16, 0.05, 4);
    const { m: mat, key } = this.basic(0xd8c0ff, 1);
    const mesh = new THREE.Mesh(geo, mat);
    this.scene.add(mesh);
    this.fades.push({ mesh, life: 0.14, max: 0.14, grow: 0, opacity: 1, key, keepGeo: false });
    const { m: soft, key: k2 } = this.basic(0x7a70ff, 0.45), halo = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0), 16, 0.17, 5), soft); // (its glow)
    this.scene.add(halo); this.fades.push({ mesh: halo, life: 0.2, max: 0.2, grow: 0, opacity: 0.45, key: k2, keepGeo: false });
    flashLight(to.x, to.z, 5, 0xc8b0ff, 0.2);
    this.sparksAt(to, new THREE.Vector3(0, 0.5, 0), 5, 0xd8c0ff);
  }

  /** A straight streak of light from one spot to another (what leaps from foe to foe). */
  streak(from: THREE.Vector3, to: THREE.Vector3, colour: number) {
    const len = from.distanceTo(to); if (len < 0.1) return;
    const { m: mat, key } = this.basic(colour, 0.9);
    const mesh = new THREE.Mesh(this.geo('streak', () => new THREE.CylinderGeometry(0.15, 0.04, 1, 6)), mat);
    mesh.position.copy(from).lerp(to, 0.5); mesh.quaternion.setFromUnitVectors(this.up, this.v3.copy(to).sub(from).normalize());
    mesh.scale.y = len; this.scene.add(mesh);
    this.fades.push({ mesh, life: 0.22, max: 0.22, grow: 0, opacity: 0.9, key, keepGeo: true, still: true });
    this.sparksAt(to, new THREE.Vector3(0, 0.5, 0), 6, colour);
  }

  /** Camera shake: trauma decays, and the shake is its square, so big hits jolt and small ones tick. */
  kick(amount: number) { this.trauma = Math.min(1, this.trauma + amount); }

  update(dt: number) {
    for (const p of this.pops) this.place(p);
    this.sparks = this.sparks.filter(s => (s.life -= dt) > 0);
    let n = 0;
    for (const s of this.sparks) {
      if (!s.float) s.vel.y -= 14 * dt;
      s.pos.addScaledVector(s.vel, dt);
      // Along its flight, turned flat to the eye; fading (it's drawn additively, so a darker colour is a fainter spark).
      const k = Math.max(0, s.life / s.max);
      if (s.ember) { s.vel.x += Math.sin(s.life * 9 + s.pos.z * 7) * dt * 2.5; this.along.set(0, 1, 0); } else this.along.copy(s.vel).normalize();
      this.eye.copy(this.camera.position).sub(s.pos).normalize(); this.side.crossVectors(this.along, this.eye).normalize(); this.eye.crossVectors(this.side, this.along);
      const wide = (0.6 + 0.4 * k) * (s.ember ? 0.7 + 0.3 * Math.sin(s.life * 23 + s.pos.x) : 1);
      this.m4.makeBasis(this.side, this.along, this.eye).scale(this.s3.set(wide, wide * (s.ember ? 0.32 : 1), wide)).setPosition(s.pos);
      this.sparkMesh.setMatrixAt(n, this.m4);
      this.sparkMesh.setColorAt(n, this.c3.copy(s.colour).multiplyScalar(k));
      n++;
    }
    this.sparkMesh.count = n;
    if (n) { this.sparkMesh.instanceMatrix.needsUpdate = true; this.sparkMesh.instanceColor!.needsUpdate = true; }
    for (const f of this.fades) {
      f.life -= dt;
      const k = 1 - f.life / f.max;
      if (!f.still) f.mesh.scale.setScalar(1 + k * f.grow);
      (f.mesh.material as THREE.MeshBasicMaterial).opacity = f.opacity * Math.max(0, 1 - k * k);
      if (f.life <= 0) { this.scene.remove(f.mesh); if (!f.keepGeo) f.mesh.geometry.dispose(); this.done(f.key, f.mesh.material as THREE.Material); }
    }
    this.fades = this.fades.filter(f => f.life > 0);
    for (const g of this.glows) {
      g.life -= dt;
      const k = Math.min(1, 1 - g.life / g.max);
      g.mat.uniforms.t.value = k; if (g.grow) g.mesh.scale.setScalar(1 + k * g.grow);
      if (g.life <= 0) { this.scene.remove(g.mesh); this.done(g.key, g.mat); }
    }
    this.glows = this.glows.filter(g => g.life > 0);
    this.rubble.update(dt); this.smoke.update(dt); this.comets.update(dt); this.marks.update(dt); this.beams.update(dt);
    this.trauma = Math.max(0, this.trauma - dt * 1.8);
    const a = this.trauma * this.trauma * 0.35, t = performance.now() / 1000;
    this.shake.set(Math.sin(t * 61) * a, Math.sin(t * 47 + 1) * a * 0.6, Math.sin(t * 53 + 2) * a);
  }
}
