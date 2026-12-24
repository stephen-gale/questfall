// Buildings you can use (Steve, 2026-12-17: "Buildings should show visually when they can be interacted. A subtle glow
// maybe"): your class's trainer, the merchant, the Meeting Stone till you've been to it since a dungeon opened, the tavern till first used, and the blacksmith from your first set look till you've been to it, get a soft warm sheen over them, brightest at their
// edges (a fresnel rim), breathing slowly, and a little stronger as you come within reach of their door. A shell of the
// building's own meshes, pushed out a hair along their normals and drawn additively over it with no depth written, so
// it never hides the building or anything in front of it, a band of brighter shimmer rising up it now and then (Steve:
// "Needs to be more obvious"); and a halo round its outline (the same meshes' back faces,
// pushed further out, so only their rim shows past the building's edges). The terrain's lift (terrain.ts) applies through the shared
// `project_vertex` chunk, so the shell sits on the building wherever the ground rises.
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { propParts } from './world';

export interface UsablePiece { kind: string; x: number; z: number; rot: number; scale: number; sy?: number }

/** How it looks: colour, the faint sheen all over and the rim's strength, how far from the building it's brightest. */
const GLOW = { colour: 0xffc860, sheen: 0.34, rim: 1.2, halo: 1.3, out: 0.3, near: 14, far: 40, breathe: 0.35, period: 2.6,
  band: 0.55, bandEvery: 6, bandSpeed: 2.2 }; // (a bright band of shimmer rising up it: its strength, every so many metres, metres a second)

/** Pieces with a glow of their own: the pale Meeting Stone's, blue as its rune and stronger, since gold is lost on it. `whole`: its
 *  corners joined first, so the halo of a rough, flat-faced thing doesn't come apart at its edges. */
const OWN: Record<string, { colour: number; power: number; whole?: boolean }> = { t_meeting_stone: { colour: 0x2f9dff, power: 1.9, whole: true } };
const joined = (g: THREE.BufferGeometry) => {
  const bare = new THREE.BufferGeometry(); bare.setAttribute('position', g.getAttribute('position')); if (g.index) bare.setIndex(g.index);
  const m = mergeVertices(bare, 0.01); m.computeVertexNormals(); return m;
};

const vertex = /* glsl */ `
#include <common>
uniform float uPush;
varying vec3 vN;
varying vec3 vV;
varying float vY;
void main() {
  vec3 transformed = position;
  #include <project_vertex>
  vN = normalize(normalMatrix * normal);
  mvPosition.xyz += vN * uPush; // (out a little, so it never fights the building's own surface)
  vV = normalize(-mvPosition.xyz);
  vY = (modelMatrix * vec4(position, 1.0)).y;
  gl_Position = projectionMatrix * mvPosition;
}`;
const fragment = /* glsl */ `
uniform vec3 uColour;
uniform float uSheen;
uniform float uRim;
uniform float uStrength;
uniform float uBand;
uniform float uTime;
varying vec3 vN;
varying vec3 vV;
varying float vY;
void main() {
  float f = 1.0 - abs(dot(normalize(vN), normalize(vV)));
  float d = fract((vY - uTime) / ${GLOW.bandEvery.toFixed(1)}) - 0.5;
  float a = uStrength * (uSheen + uRim * f * f * f + uBand * exp(-d * d * 220.0));
  gl_FragColor = vec4(uColour * a, a);
}`;

export class Usable {
  readonly group = new THREE.Group();
  private key = '';
  private mats: { mat: THREE.ShaderMaterial; x: number; z: number; power: number }[] = [];
  private gen = 0;

  constructor(scene: THREE.Scene) { scene.add(this.group); }

  /** Which buildings glow (cheap to call every frame: it only rebuilds when the list changes). */
  set(list: UsablePiece[]) {
    const key = list.map(p => `${p.kind}@${p.x.toFixed(1)},${p.z.toFixed(1)}`).join('|');
    if (key === this.key) return;
    this.key = key;
    const gen = ++this.gen;
    for (const o of [...this.group.children]) { this.group.remove(o); if (o.userData.own) (o as THREE.Mesh).geometry.dispose(); }
    for (const m of this.mats) m.mat.dispose();
    this.mats = [];
    const q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    for (const p of list) void propParts(p.kind).then(parts => {
      if (gen !== this.gen) return; // (the list changed while it loaded)
      const own = OWN[p.kind];
      const glow = (side: THREE.Side, push: number, sheen: number, rim: number, band: number) => {
        const mat = new THREE.ShaderMaterial({
          vertexShader: vertex, fragmentShader: fragment, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side,
          uniforms: { uColour: { value: new THREE.Color(own?.colour ?? GLOW.colour) }, uSheen: { value: sheen }, uRim: { value: rim }, uBand: { value: band }, uTime: { value: 0 }, uStrength: { value: 0 }, uPush: { value: push } },
        });
        this.mats.push({ mat, x: p.x, z: p.z, power: own?.power ?? 1 });
        return mat;
      };
      const shell = glow(THREE.FrontSide, 0.05, GLOW.sheen, GLOW.rim, GLOW.band), halo = glow(THREE.BackSide, GLOW.out, 0, GLOW.halo, 0);
      q.setFromAxisAngle(up, p.rot);
      const at = new THREE.Matrix4().compose(new THREE.Vector3(p.x, 0, p.z), q, new THREE.Vector3(p.scale, p.scale * (p.sy ?? 1), p.scale));
      for (const part of parts) for (const mat of [halo, shell]) {
        const m = new THREE.Mesh(own?.whole ? joined(part.geometry) : part.geometry, mat);
        m.matrixAutoUpdate = false; m.matrix.copy(at).multiply(part.matrix);
        m.userData.own = !!own?.whole; m.renderOrder = 2; m.frustumCulled = false;
        this.group.add(m);
      }
    });
  }

  /** Every frame: breathe, and brighten as you near each one. */
  update(time: number, px: number, pz: number) {
    const b = 1 - GLOW.breathe * (0.5 + 0.5 * Math.cos(time * Math.PI * 2 / GLOW.period));
    for (const { mat, x, z, power } of this.mats) {
      const d = Math.hypot(x - px, z - pz), near = 1 - Math.min(1, Math.max(0, (d - GLOW.near) / (GLOW.far - GLOW.near)));
      mat.uniforms.uStrength.value = power * b * (0.7 + 0.3 * near);
      mat.uniforms.uTime.value = time * GLOW.bandSpeed;
    }
  }
}
