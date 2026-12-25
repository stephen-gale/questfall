// Doorways you can see into (Steve 2026-12-25: a tower's flat purple one looked "very cheap"). The models close each with
// one flat dark or glowing face; that face is drawn here as an opening instead: for each pixel the line of sight is
// followed in, through the thickness of the wall to a floor, walls and a back wall, painted with the buildings' own stone,
// boards and earth, daylight falling in over the sill and a light burning further back. A way to somewhere else (the Dark
// Portal) is a turning pool of light. Which faces they are, and what's in each: doorways.ts, by scripts/doorways.mjs.
import * as THREE from 'three';
import { U } from './gfx';
import { DOORWAYS } from './doorways';
import { paintTiles } from './paint';

/** The wall's thickness, how much wider and higher the room behind is, how deep (m), and how far in its light burns. */
const ROOM = { wall: 0.42, wider: 1.3, higher: 0.35, deep: 4.2, lamp: 1.5 };
/** How near (m) a face must be to its doorway to be it; a portal's (its arms stand off it). */
const NEAR = { door: 0.05, portal: 0.8 };

type Part = { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4 };

/** Take a model's doorways out of one of its meshes: the rest of it, and the doorways as a mesh of their own (none: null). */
export function splitDoorways(file: string, part: Part, burns: boolean): { rest: THREE.BufferGeometry; doors: THREE.BufferGeometry } | null {
  const list = DOORWAYS[file], pos = part.geometry.getAttribute('position'), col = part.geometry.getAttribute('color'), ix = part.geometry.index;
  if (!list || !col) return null;
  const n = ix ? ix.count : pos.count, v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()], e = new THREE.Vector3(), f = new THREE.Vector3(), keep: number[] = [];
  const P: number[] = [], N: number[] = [], A: number[] = [], L: number[] = [], light = new THREE.Color();
  for (let t = 0; t < n; t += 3) {
    const at = [0, 1, 2].map(k => ix ? ix.getX(t + k) : t + k);
    at.forEach((i, k) => v[k].fromBufferAttribute(pos, i).applyMatrix4(part.matrix));
    e.subVectors(v[1], v[0]); f.subVectors(v[2], v[0]); e.cross(f).normalize();
    const glow = burns || (col.itemSize === 4 && (col.getW(at[0]) + col.getW(at[1]) + col.getW(at[2])) / 3 < 0.5);
    const dark = at.reduce((s, i) => s + col.getX(i) * 0.3 + col.getY(i) * 0.6 + col.getZ(i) * 0.1, 0) / 3 < 0.03;
    const d = !(glow || dark) ? undefined : list.find(d => {
      const portal = d[7] === 3; if (!!d[10] !== glow) return false;
      if (!portal && e.x * d[3] + e.z * d[4] < 0.97) return false;
      return v.every(p => Math.abs((p.x - d[0]) * d[3] + (p.z - d[2]) * d[4]) < (portal ? NEAR.portal : NEAR.door) && Math.abs((p.x - d[0]) * d[4] - (p.z - d[2]) * d[3]) < d[5] / 2 + 0.05 && p.y > d[1] - 0.05 && p.y < d[1] + d[6] + 0.05);
    });
    if (!d) { keep.push(...at); continue; }
    light.setHex(d[8]).multiplyScalar(d[9]);
    for (const p of v) { P.push(p.x, p.y, p.z); N.push(d[3], 0, d[4]); A.push((p.x - d[0]) * d[4] - (p.z - d[2]) * d[3], p.y - d[1], d[5] / 2, d[6]); L.push(light.r, light.g, light.b, d[7]); }
  }
  if (!P.length) return null;
  const rest = part.geometry.clone(), doors = new THREE.BufferGeometry();
  rest.setIndex(keep);
  for (const [name, a, size] of [['position', P, 3], ['normal', N, 3], ['door', A, 4], ['doorLight', L, 4]] as const) doors.setAttribute(name, new THREE.Float32BufferAttribute(a, size));
  return { rest, doors };
}

let mat: THREE.MeshLambertMaterial | null = null;
/** What they're all drawn with (its shader needs `vSeeWorld`, the world position: `seeThrough`, world.ts). */
export function doorwayMaterial(): THREE.MeshLambertMaterial {
  if (mat) return mat;
  mat = new THREE.MeshLambertMaterial({ name: 'doorway' });
  const [a, b] = paintTiles(), f = (x: number) => x.toFixed(2);
  mat.onBeforeCompile = sh => {
    sh.uniforms.tPaintA = { value: a }; sh.uniforms.tPaintB = { value: b }; sh.uniforms.uDoorT = U.time;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 door, doorLight; varying vec4 vDoor, vDoorLight; varying vec3 vDoorN;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
  vDoor = door; vDoorLight = doorLight; vDoorN = normal;
#ifdef USE_INSTANCING
  vDoorN = mat3(instanceMatrix) * vDoorN;
#endif
  vDoorN = mat3(modelMatrix) * vDoorN;`);
    sh.fragmentShader = '#define SELF_LIT\n' + sh.fragmentShader.replace('#include <common>', `#include <common>
uniform sampler2D tPaintA, tPaintB; uniform float uDoorT; varying vec4 vDoor, vDoorLight; varying vec3 vDoorN; float selfLit = 0.0; vec3 doorGlow = vec3(0.0);`)
      .replace('#include <color_fragment>', `
  if (vDoorLight.a > 2.5) { // (a portal: its light drawn round and in to a bright middle)
    vec2 p = vec2(vDoor.x / vDoor.z, vDoor.y / vDoor.w * 2.0 - 1.0); float r = length(p);
    float turn = atan(p.y, p.x) + 2.4 * log(r + 0.14) + uDoorT * 0.9; vec2 q = vec2(cos(turn), sin(turn));
    float n1 = texture2D(tPaintB, q * 0.16 + r * 0.22).g, n2 = texture2D(tPaintB, q * 0.33 + vec2(r * 0.5 + uDoorT * 0.05, 0.4)).g;
    float arms = 0.5 + 0.5 * sin(turn * 3.0 + (n1 - 0.5) * 7.0), k = arms * 0.6 + n2 * 0.55;
    vec3 c = vDoorLight.rgb;
    doorGlow = mix(c * c * 0.1, c * 0.75, smoothstep(0.2, 0.8, k)) + mix(c, vec3(1.0), 0.6) * (smoothstep(0.72, 1.0, k) * 0.55 + exp(-r * r * 9.0) * 0.8);
    doorGlow *= 1.0 - 0.55 * smoothstep(0.7, 1.05, r);
    diffuseColor.rgb = vec3(0.0); selfLit = 0.85;
  } else {
    vec3 rd = normalize(vSeeWorld - cameraPosition), dn = normalize(vec3(vDoorN.x, 0.0, vDoorN.z));
    vec3 d = vec3(dot(rd, vec3(dn.z, 0.0, -dn.x)), rd.y, max(-dot(rd, dn), 0.04));
    vec3 o = vec3(vDoor.xy, 0.0); float hw = vDoor.z, h = vDoor.w, sx = d.x > 0.0 ? 1.0 : -1.0, ax = max(abs(d.x), 0.0001);
    // (Down to the floor, up to the ceiling, or across to a side: the wall's own thickness first, then the room's.)
    float tDown = d.y < -0.0001 ? -o.y / d.y : 1e4, tUp = d.y > 0.0001 ? (h + ${f(ROOM.higher)} - o.y) / d.y : 1e4;
    float tJamb = (hw - sx * o.x) / ax, tSide = (hw + ${f(ROOM.wider)} - sx * o.x) / ax, tBack = ${f(ROOM.deep)} / d.z;
    bool jamb = tJamb * d.z < ${f(ROOM.wall)} && tJamb < tDown;
    float side = jamb ? tJamb : tSide, t = min(min(tDown, tUp), min(side, tBack));
    vec3 p = o + d * t; bool onFloor = t == tDown, onSide = t == side;
    vec2 uv = onFloor ? p.zx : onSide ? p.zy : p.xy;
    // (What it's made of: flagstones, boards or bare earth, and walls to go with them.)
    float kind = vDoorLight.a; vec3 al; float g;
    if (kind < 0.5) { g = texture2D(tPaintA, uv / (onFloor ? 2.3 : 1.9)).r; al = vec3(0.30, 0.285, 0.27); }
    else if (kind < 1.5) { g = texture2D(tPaintA, (onFloor ? p.xz : uv) / 1.1).g; al = onFloor ? vec3(0.27, 0.165, 0.09) : vec3(0.21, 0.135, 0.08); }
    else { g = texture2D(tPaintB, uv / 2.2).r; al = vec3(0.23, 0.165, 0.11); }
    al *= clamp(1.0 + (g - 0.5) * 2.2, 0.25, 1.9) * (0.86 + 0.28 * texture2D(tPaintB, uv / 5.0).g);
    // (Daylight over the sill, dying away inside; the corners dark; the light within, a little unsteady.)
    float edge = hw + (jamb || p.z < ${f(ROOM.wall)} ? 0.0 : ${f(ROOM.wider)});
    float nook = onFloor ? smoothstep(0.0, 0.3, edge - abs(p.x)) : smoothstep(0.0, 0.35, p.y);
    nook = 0.4 + 0.6 * nook;
    float day = exp(-p.z * p.z * 1.5) * (onFloor ? 1.0 : 0.5);
    if (onFloor && p.z < 0.26) day *= 1.5 - 1.15 * smoothstep(0.2, 0.26, p.z); // (the sill's worn edge)
    // (The shadow the wall throws in from the lintel and the sides: what makes it a hole and not a picture.)
    float hood = smoothstep(0.05, 0.7, (h - o.y) / h) * smoothstep(0.0, 0.3, (hw - abs(o.x)) / hw);
    vec3 to = vec3(-hw * 0.35, 0.75, ${f(ROOM.lamp)}) - p; float near = 1.0 / (0.4 + dot(to, to) * 0.9);
    float unsteady = 0.93 + 0.07 * sin(uDoorT * 7.0 + vSeeWorld.x) * sin(uDoorT * 4.3);
    diffuseColor.rgb = al * nook * day * (0.3 + 0.7 * hood) * 0.85;
    doorGlow = al * nook * vDoorLight.rgb * near * unsteady * (0.12 + 0.88 * hood) * 1.2;
    float lum = dot(doorGlow, vec3(0.33)); selfLit = 0.8 * lum / (lum + dot(diffuseColor.rgb, vec3(0.33)) + 0.001);
  }`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n  totalEmissiveRadiance += doorGlow;');
  };
  return mat;
}
