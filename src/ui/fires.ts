// Fires and lights standing in the world (Steve, 2026-12-23): torches, camp fires and glowing toadstools were each a soft
// round glow. A fire now has tongues of flame licking up out of it, white-hot at the root, with sparks going up, in a
// halo of its own light. All of a zone's are one draw (and the light on the ground under them one more), however many.
import * as THREE from 'three';
import { U } from './gfx';
import { heightAt } from './terrain';

export interface Fire { x: number; y: number; z: number; size: number; colour: number; flame: boolean }
export interface GroundGlow { x: number; z: number; r: number; colour: number; k: number }

const FLAME_VERT = `attribute vec4 aAt; attribute vec4 aTint; uniform float uT; varying vec2 vP; varying vec4 vC; varying float vS;
void main() {
  vP = position.xy; vC = aTint; vS = fract(aAt.x * 0.137 + aAt.z * 0.731);
  vec3 right = vec3(viewMatrix[0][0], viewMatrix[1][0], viewMatrix[2][0]), up = normalize(vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]) + vec3(0.0, 0.8, 0.0));
  gl_Position = projectionMatrix * viewMatrix * vec4(aAt.xyz + (right * position.x + up * position.y) * aAt.w, 1.0);
}`;
// (vP: 1 is the flame's own size; the quad's 1.6 each way holds the halo.)
const FLAME_FRAG = `uniform float uT; varying vec2 vP; varying vec4 vC; varying float vS;
float fH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float fN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(fH(i), fH(i + vec2(1.0, 0.0)), f.x), mix(fH(i + vec2(0.0, 1.0)), fH(i + vec2(1.0, 1.0)), f.x), f.y); }
void main() {
  float t = uT + vS * 40.0, flick = 0.86 + 0.14 * sin(t * 9.0) * sin(t * 5.3);
  float d = length(vP) / 1.6; if (d > 1.0) discard;
  float halo = pow(max(0.0, 1.0 - d), 2.4);
  vec3 c = vC.rgb * halo * 0.55 * flick; float a = 0.0;
  if (vC.a > 0.5 && abs(vP.x) < 0.85 && vP.y > -0.8) { // (nothing of the flame or its sparks lies outside this)
    float h = (vP.y + 0.55) / 1.7; // 0 its root, 1 its tip
    vec2 q = vec2(vP.x + (fN(vec2(vP.y * 2.2 - t * 2.6, vS * 9.0)) - 0.5) * 0.7 * h, vP.y);
    float n = fN(vec2(q.x * 3.6 + vS * 30.0, q.y * 2.4 - t * 3.4)) * 0.6 + fN(vec2(q.x * 8.0, q.y * 5.0 - t * 5.6)) * 0.4;
    float wide = 0.44 * sqrt(max(0.0, 1.0 - h)) * smoothstep(-0.12, 0.2, h);
    float k = (1.0 - abs(q.x) / max(wide, 0.001)) * 0.9 + (n - 0.5) * 1.5 - h * 0.35;
    float body = smoothstep(0.0, 0.3, k) * step(0.0, 1.0 - h), hot = smoothstep(0.35, 0.95, k - h * 0.5);
    c += (vC.rgb * vC.rgb * vec3(1.0, 0.7, 0.6) * 0.8 + vC.rgb * smoothstep(0.1, 0.5, k) * 0.6 + vec3(0.6, 0.55, 0.4) * hot) * body; a = body * 0.55;
    // (Sparks going up out of it.)
    for (int i = 0; i < 3; i++) { float s = fract(t * 0.45 + float(i) * 0.37 + vS), x = (fH(vec2(floor(t * 0.45 + float(i) * 0.37 + vS), float(i))) - 0.5) * (0.5 + s) ; c += vC.rgb * smoothstep(0.045, 0.0, distance(vP, vec2(x + sin(s * 9.0 + float(i)) * 0.08, -0.3 + s * 1.8))) * (1.0 - s) * 1.4; }
  }
  gl_FragColor = vec4(c, a);
}`;

/** All of a zone's fires and glows, in two meshes. */
export function fireMeshes(fires: Fire[], glows: GroundGlow[], glowTex: THREE.Texture): THREE.Object3D[] {
  const out: THREE.Object3D[] = [], c = new THREE.Color();
  if (fires.length) {
    const g = new THREE.InstancedBufferGeometry(), at = new Float32Array(fires.length * 4), tint = new Float32Array(fires.length * 4);
    g.setAttribute('position', new THREE.Float32BufferAttribute([-1.6, -1.6, 0, 1.6, -1.6, 0, 1.6, 1.6, 0, -1.6, 1.6, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
    fires.forEach((f, k) => { at.set([f.x, f.y + heightAt(f.x, f.z), f.z, f.size], k * 4); c.setHex(f.colour, THREE.LinearSRGBColorSpace); tint.set([c.r, c.g, c.b, f.flame ? 1 : 0], k * 4); });
    g.setAttribute('aAt', new THREE.InstancedBufferAttribute(at, 4)); g.setAttribute('aTint', new THREE.InstancedBufferAttribute(tint, 4)); g.instanceCount = fires.length;
    const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: { uT: U.time }, vertexShader: FLAME_VERT, fragmentShader: FLAME_FRAG, transparent: true, depthWrite: false, side: THREE.DoubleSide,
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor }));
    m.frustumCulled = false; m.renderOrder = 4; out.push(m);
  }
  if (glows.length) {
    const g = new THREE.PlaneGeometry(2, 2, 4, 4).rotateX(-Math.PI / 2); // (cut up small, to lie on the hills)
    const m = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ map: glowTex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), glows.length), m4 = new THREE.Matrix4();
    glows.forEach((f, k) => { m.setMatrixAt(k, m4.makeScale(f.r, 1, f.r).setPosition(f.x, 0.05, f.z)); m.setColorAt(k, c.setHex(f.colour).multiplyScalar(f.k)); });
    m.frustumCulled = false; m.renderOrder = 1; out.push(m);
  }
  return out;
}
