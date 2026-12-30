// Worn ground under the zones' landmarks (Steve, 2026-12-25: "the tower sitting on grass with no texture change looks
// cheap"). Round the foot of everything solid in a landmark the grass gives way to bare earth in the zone's road colour,
// broken at its edge; a trodden path runs out from each door; stone buildings stand in a ragged skirt of old flagstones;
// and where something burns, it's scorched. One small sheet a landmark over the ground there, all of a zone's sharing one
// mask and one material.
import * as THREE from 'three';
import { zone, zoneKind, CELL, type Prop, type Zone } from '../engine/world';
import type { Mark } from '../engine/landmarks';
import { DOORWAYS } from './doorways';
import { cobbleStones, cobbleTile, soilTile } from './tiles';
import { effects } from './gfx';
import { hillAt } from './terrain';
import { gridNormals, soilTint, softened } from './sheets';

/** How far the earth is worn past what's solid, and the flagstones (m); a door's path; the mask's pixels a metre and its
 *  edge's softness (m); how far past the landmark's own ground a sheet reaches (m). */
const FOOT = { earth: 1.25, stone: 0.55, path: 1.5, px: 6, edge: 0.5, past: 2.5 };
/** Which stand in or over water, or are a pool or a pit of their own: no earth. */
export const AFLOAT = /pool|lake|fentree|stillwater|oasis|helmsbed|watering|jetty|boat|dock|wreck$|ship|sunken|stilt|mangrove|ooze_pit|tar_pit|float|naga|moon_bridge|thandol|dam$|geyser|waterfall|shark|slag_pit|void_rift/;
/** Built of stone, so with old paving round their feet. */
const PAVED = /tower|azora|ilgalar|keep|abbey|chapel|cemetery|mausoleum|monastery|lordaeron|hearthglen|shadowfang|karazhan|stromgarde|alterac_ruins|remembrance|gate|wall|dalaran|temple|ruin|altar|terrace|dun_garok|marble|columns|isildien|statue|kings|watchers|obelisk|shrine|fortress|citadel|light$|town_gate|portal|tomb|library|spire|hall/;
/** Where the ground is burnt black. */
const BURNT = /firepit|forge|infernal|fire_plume|ember|fel_|demon|blackrock|ash_pillar|meteor|crater|reaver/;

interface Spot { x: number; z: number; r: number }
/** What a landmark's made of that wears the ground (a village's: `houses`, each with its own path): its solid parts, and anything big set round it (not its bushes). */
function solids(z: Zone, m: Mark): { spots: Spot[]; model?: Prop; houses?: Prop[]; fires: Spot[] } {
  const spots: Spot[] = [], fires: Spot[] = []; let model: Prop | undefined; const houses: Prop[] | undefined = m.look?.startsWith('vg_') ? [] : undefined;
  const R = m.r + 1;
  for (let cx = Math.floor((m.x - R) / CELL); cx <= Math.floor((m.x + R) / CELL); cx++) for (let cz = Math.floor((m.z - R) / CELL); cz <= Math.floor((m.z + R) / CELL); cz++) for (const p of z.siteCells.get(`${cx},${cz}`) ?? []) {
    const d = Math.hypot(p.x - m.x, p.z - m.z); if (d > R) continue;
    if (!houses && d < 0.01 && !p.kind.startsWith('_')) model = p; else if (houses && !p.kind.startsWith('_')) houses.push(p);
    if (p.kind === 'lm_firepit') fires.push({ x: p.x, z: p.z, r: 1.1 });
    if (p.kind === '_block' || p.r > 0.5 || p.kind === 'lm_firepit') spots.push({ x: p.x, z: p.z, r: Math.max(p.r, 0.5) });
  }
  return { spots, model, ...(houses ? { houses } : {}), fires };
}

/** Whether a spot lies on the worn earth round a landmark (nothing grows there: cover.ts). */
export function worn(z: Zone, x: number, zz: number): boolean {
  for (const m of z.marks ?? []) {
    if (Math.hypot(m.x - x, m.z - zz) > m.r + 4) continue;
    let list = wornOf.get(m); if (!list) { const s = solids(z, m); list = [...s.spots, ...(s.houses ?? [s.model]).flatMap(h => doorPaths(m, h))]; wornOf.set(m, list); }
    if (!list.length || list.some(p => Math.hypot(p.x - x, p.z - zz) < p.r + 0.8)) return true;
  }
  return false;
}
const wornOf = new WeakMap<Mark, Spot[]>();

/** The steps trodden out from each door at the ground's level, as spots: past the landmark's edge and thinning. */
function doorPaths(m: Mark, model?: Prop): (Spot & { a: number })[] {
  const out: (Spot & { a: number })[] = [], file = model?.kind.split('~')[0];
  if (!model || !file) return out;
  const c = Math.cos(model.rot), s = Math.sin(model.rot), k = model.scale;
  for (const [x, y, z, nx, nz, w] of DOORWAYS[file] ?? []) {
    if (y > 2.2 || w < 0.5) continue; // (an upper door)
    const lx = x * k, lz = z * k, px = model.x + lx * c + lz * s, pz = model.z - lx * s + lz * c, dx = nx * c + nz * s, dz = -nx * s + nz * c;
    const out0 = m.look?.startsWith('vg_') ? 3 : Math.max(2, m.r + 2 - Math.hypot(px - m.x, pz - m.z)), long = dz > 0.2 ? out0 : Math.min(3, out0); // (out to the edge from those that face you)
    for (let d = 0.3; d < long; d += 0.45) { const bend = Math.sin(d * 0.7 + m.x) * 0.25; out.push({ x: px + dx * d - dz * bend, z: pz + dz * d + dx * bend, r: Math.min(FOOT.path, w * k * 0.75) * (0.75 + 0.25 * Math.sin(d * 2.3 + m.z)), a: Math.min(1, (long - d) / 2.5) }); }
  }
  return out;
}

/** The sheets for a zone's landmarks, a step at a time (`layGround`, world.ts). */
export function* footingSheets(seed: number): Generator<void, THREE.Mesh[]> {
  const z = zone(seed), dg = z.dungeons[0];
  const marks = (z.marks ?? []).map(m => ({ m, ...solids(z, m) })).filter(({ m, model, spots }) => spots.length && !AFLOAT.test(model?.kind ?? m.kind) && !dg.water.has(`${Math.floor(m.x / CELL)},${Math.floor(m.z / CELL)}`));
  if (!marks.length) return [];
  // One mask for them all, a square each: red how worn, green how paved, blue how burnt.
  const P = FOOT.px, side = Math.ceil(Math.max(...marks.map(k => k.m.r)) + FOOT.past) * 2, across = Math.ceil(Math.sqrt(marks.length)), down = Math.ceil(marks.length / across), S = side * P;
  const c = document.createElement('canvas'); c.width = across * S; c.height = down * S;
  const g = c.getContext('2d')!;
  g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height);
  g.globalCompositeOperation = 'lighten';
  const geos: THREE.BufferGeometry[] = [];
  for (const [i, { m, model, houses, spots, fires }] of marks.entries()) {
    yield;
    const ox = (i % across) * S, oy = Math.floor(i / across) * S, kind = model?.kind ?? m.kind, paved = PAVED.test(kind) && !/demon|dream|fel_/.test(kind);
    let s = (Math.round(m.x * 31 + m.z * 17) >>> 0) % 2147483646 + 1; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const dab = (x: number, zz: number, rad: number, colour: string, a = 1) => { g.globalAlpha = a; g.fillStyle = colour; g.beginPath(); g.arc(ox + (x - m.x + side / 2) * P, oy + (zz - m.z + side / 2) * P, rad * P, 0, Math.PI * 2); g.fill(); };
    g.save(); g.beginPath(); g.rect(ox + 8, oy + 8, S - 16, S - 16); g.clip(); // (never into its neighbour's square, softened)
    for (const p of spots) {
      dab(p.x, p.z, p.r + FOOT.earth, '#f00', 0.8); dab(p.x, p.z, p.r + 0.35, '#f00');
      // (Its edge wanders: earth pushed out here and there.)
      for (let k = 0, n = Math.ceil((p.r + 1) * 3); k < n; k++) { const a = r() * 6.28, d = p.r + FOOT.earth * (0.7 + r() * 0.6); dab(p.x + Math.cos(a) * d, p.z + Math.sin(a) * d, 0.25 + r() * 0.7, '#f00', 0.4 + r() * 0.5); }
      if (paved) dab(p.x, p.z, p.r + FOOT.stone, '#0f0', 0.75);
      if (BURNT.test(kind)) dab(p.x, p.z, p.r + 0.8, '#00f', 0.8);
    }
    for (const f of fires) dab(f.x, f.z, f.r, '#00f', 0.9);
    for (const h of houses ?? [model]) for (const p of doorPaths(m, h)) { dab(p.x, p.z, p.r, '#f00', p.a * 0.9); if (paved) dab(p.x, p.z, p.r * 0.8, '#0f0', p.a * p.a * 0.62); }
    g.restore();
    const n = side / 2, geo = new THREE.PlaneGeometry(side, side, n, n); // (2 m squares, as the ground's)
    geo.rotateX(-Math.PI / 2); geo.translate(m.x, 0, m.z);
    const gp = geo.getAttribute('position'), uv = geo.getAttribute('uv');
    for (let k = 0; k < gp.count; k++) {
      gp.setY(k, hillAt(gp.getX(k), gp.getZ(k)) + 0.05);
      uv.setXY(k, (ox + uv.getX(k) * S) / c.width, 1 - (oy + (1 - uv.getY(k)) * S) / c.height);
    }
    gridNormals(geo);
    geos.push(geo);
  }
  yield;
  const mask = softened(c, FOOT.edge * P);
  const tint = soilTint(zoneKind(seed)), grey = (tint.r + tint.g + tint.b) / 3;
  tint.lerp(new THREE.Color(grey, grey, grey), 0.3); // (a little greyer than the road: it's shaded, and lies against stone)
  const mat = new THREE.MeshLambertMaterial({ color: tint, alphaMap: mask, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { uEarth: { value: soilTile() }, uCobble: { value: cobbleTile() }, uStones: { value: cobbleStones() } });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vOn;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvOn = position.xz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vOn;\nuniform sampler2D uEarth, uCobble, uStones;').replace('#include <alphamap_fragment>', `{
  vec3 m = texture2D(alphaMap, vAlphaMapUv).rgb;
  vec3 soil = texture2D(uEarth, vOn / 3.0).rgb;
  // (Its edge broken up by patches and by the soil's own light and dark, so it thins into the grass and isn't cut out of it.)
  float st = texture2D(uStones, vOn / 2.7).r, p = texture2D(uStones, vOn * 0.13 + 0.17).r, q = texture2D(uEarth, vOn / 1.1 + 0.3).g;
  float edge = m.r + (p - 0.4) * 0.35 + (q - 0.4) * 0.5;
  float earth = smoothstep(0.22, 0.62, edge) * smoothstep(0.02, 0.2, m.r);
  // (The paving: whole near the walls, a stone at a time further out, sunk in the earth.)
  float thr = st < 0.1 ? 0.8 : 0.72 - st * 0.4, stone = smoothstep(thr - 0.04, thr + 0.04, m.g);
  vec3 flag = texture2D(uCobble, vOn / 2.7).rgb;
  diffuseColor.rgb = mix(soil * diffuseColor.rgb * mix(1.0, 0.8, smoothstep(0.6, 1.0, m.r)), mix(flag, soil * diffuseColor.rgb, 0.3) * vec3(0.66, 0.66, 0.68), stone);
  diffuseColor.rgb *= 1.0 - 0.72 * smoothstep(0.1, 0.8, m.b + (q - 0.4) * 0.4);
  diffuseColor.a = max(earth * 0.92, stone);
}`);
    effects(sh); // (the zone's grade and light; its heights are in it already)
  };
  mat.customProgramCacheKey = () => 'footing';
  return geos.map(geo => {
    const mesh = new THREE.Mesh(geo, mat);
    mesh.receiveShadow = true; mesh.renderOrder = -0.5; // (over the ground, under everything else see-through)
    return mesh;
  });
}
