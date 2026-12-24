// Every kind of enemy's moves measured, and drawn as the game plays them (a row each: standing, running, striking, hurt,
// falling), for scripts/clipAudit.mjs: feet that slide, blows that land off their beat, bodies left hanging in the air,
// clips that jump as they loop. Opened as clipaudit.html on the dev server. Not part of the game's build.
import * as THREE from 'three';
import { ENEMIES, UAL_ATTACKS, type EnemyType } from './engine/tuning';
import { rollItem, type ClassId, type GearSlot, type Item } from './engine/loot';
import { CLASS_ABILITIES, type Style } from './engine/tuning';
import { actOf } from './ui/skillMoves';
import { dress } from './ui/gearLook';
import { guardianOf } from './engine/guardians';
import { CLIPS, enemyModel, walkOf } from './ui/view';
import { BEATS, blowOf, goAt, dipAt, gaitOf, moveOf, onBeat, turnsOf, type Gait } from './ui/moves';
import { figureOf, loadModels, makeFigure, type Figure, type ModelKey } from './ui/models';

const CELL = 120, COLS = 16;
let r: THREE.WebGLRenderer;
const scene = new THREE.Scene();
scene.add(new THREE.HemisphereLight(0xffffff, 0x556655, 2.4));
const sun = new THREE.DirectionalLight(0xffffff, 2); sun.position.set(-3, 6, 5); scene.add(sun);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshLambertMaterial({ color: 0x59604f })); floor.rotation.x = -Math.PI / 2; scene.add(floor);

/** Some of a figure's points (those shown), to be read wherever its bones have put them. */
function points(f: Figure, most = 700) {
  const meshes: THREE.Mesh[] = [];
  const walk = (o: THREE.Object3D) => { if (!o.visible) return; if ((o as THREE.Mesh).isMesh && !o.userData.outline && !o.userData.shell) meshes.push(o as THREE.Mesh); o.children.forEach(walk); };
  walk(f.body);
  const n = meshes.reduce((s, m) => s + m.geometry.attributes.position.count, 0), step = Math.max(1, Math.floor(n / most));
  const at: [THREE.Mesh, number][] = [];
  let k = 0;
  for (const m of meshes) for (let i = 0; i < m.geometry.attributes.position.count; i++) if (k++ % step === 0) at.push([m, i]);
  const v = new THREE.Vector3();
  return () => { f.root.updateMatrixWorld(true); const out = new Float32Array(at.length * 3); at.forEach(([m, i], j) => { m.getVertexPosition(i, v).applyMatrix4(m.matrixWorld); out[j * 3] = v.x; out[j * 3 + 1] = v.y; out[j * 3 + 2] = v.z; }); return out; };
}
const pose = (f: Figure, clip: string, t: number) => {
  const a = moveOf(f, clip); if (!a) return false;
  f.mixer.stopAllAction(); a.reset().setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; a.play(); a.time = Math.max(0, Math.min(t, a.getClip().duration - 0.001)); f.mixer.update(0); return true;
};
const apart = (a: Float32Array, b: Float32Array) => { let s = 0; for (let i = 0; i < a.length; i += 3) s += Math.hypot(a[i] - b[i], a[i + 1] - b[i + 1], a[i + 2] - b[i + 2]); return s / (a.length / 3); };
const low = (p: Float32Array) => { let m = 1e9; for (let i = 1; i < p.length; i += 3) m = Math.min(m, p[i]); return m; };
const high = (p: Float32Array) => { let m = -1e9; for (let i = 1; i < p.length; i += 3) m = Math.max(m, p[i]); return m; };
const fore = (p: Float32Array) => { const z: number[] = []; for (let i = 2; i < p.length; i += 3) z.push(p[i]); z.sort((a, b) => b - a); const n = Math.max(3, Math.round(z.length * 0.03)); return z.slice(0, n).reduce((s, x) => s + x, 0) / n; };
const two = (n: number) => Math.round(n * 100) / 100;

function measure(id: EnemyType, f: Figure) {
  const c = CLIPS[id], d = ENEMIES[id], read = points(f), out: Record<string, unknown> = { id, model: enemyModel(id)[0], boss: !!guardianOf(id) };
  const len = (n: string) => moveOf(f, n)?.getClip().duration ?? 0;
  const missing = [c.idle, c.run, c.hurt, c.stun, c.death, d.clipAttack].filter(n => !f.actions[n]); if (missing.length) out.missing = missing;
  pose(f, c.idle, 0); const rest = read(), h = high(rest) - Math.min(0, low(rest)); out.h = two(h); out.foot = two(low(rest) / h);
  // Standing: how much it stirs, and the jump as it loops beside its usual step.
  const cyc = (n: string, N = 24) => { const ps: Float32Array[] = []; for (let k = 0; k < N; k++) { pose(f, n, len(n) * k / N); ps.push(read()); } pose(f, n, len(n)); const end = read(); let most = 0, step = 0; for (let k = 0; k < N; k++) { most = Math.max(most, apart(ps[0], ps[k])); if (k) step += apart(ps[k - 1], ps[k]) / (N - 1); } return { ps, most, seam: apart(end, ps[0]) / Math.max(1e-4, step), step }; };
  if (f.actions[c.idle]) { const i = cyc(c.idle); out.idleMove = two(i.most / h * 100); out.idleSeam = i.most / h > 0.004 ? two(i.seam) : 0; out.idleLen = two(len(c.idle)); }
  if (f.actions[c.run]) {
    const N = 32, i = cyc(c.run, N), dt = len(c.run) / N; out.runMove = two(i.most / h * 100); out.runSeam = two(i.seam); out.runLen = two(len(c.run));
    const lows = i.ps.map(low); out.runFoot = two(Math.min(...lows) / h); out.runLift = two(Math.max(...lows) / h);
    // The feet on the ground: how fast they go back under it. (Lowest points at each instant.)
    const v: number[] = []; const ground = Math.min(...lows);
    for (let k = 0; k < N; k++) { const a = i.ps[k], b = i.ps[(k + 1) % N]; for (let j = 0; j < a.length; j += 3) if (a[j + 1] < ground + h * 0.035 && b[j + 1] < ground + h * 0.035) v.push((a[j + 2] - b[j + 2]) / dt); }
    v.sort((a, b) => a - b); if (v.length > 5) { const stride = v[Math.floor(v.length * 0.6)]; out.stride = two(stride * c.runScale); out.speed = two(d.speed); out.slide = two(stride * c.runScale / d.speed); }
    out.runScale = c.runScale;
  }
  const blow = (k: { clip: string; from: number; impact: number; to: number }) => {
    const N = 40, L = len(k.clip), ps: number[] = [], qs: Float32Array[] = []; if (!L) return null;
    for (let j = 0; j <= N; j++) { pose(f, k.clip, L * j / N); const p = read(); ps.push(fore(p)); qs.push(p); }
    let best = 0; ps.forEach((x, j) => { const t = L * j / N; if (t >= k.from && t <= Math.max(k.to, k.from + 0.01) && x > ps[best]) best = j; if (ps[best] === undefined) best = j; });
    let fast = 1, sp = 0; for (let j = 1; j <= N; j++) { const t = L * j / N; if (t < k.from || t > k.to) continue; const s = apart(qs[j - 1], qs[j]); if (s > sp) { sp = s; fast = j; } }
    return { clip: k.clip, len: two(L), from: k.from, impact: k.impact, to: k.to, reachAt: two(L * best / N), fastAt: two(L * (fast - 0.5) / N), reach: two((Math.max(...ps) - ps[0]) / h), move: two(Math.max(...qs.map(q => apart(q, qs[0]))) / h * 100) };
  };
  out.blow = blow(onBeat({ clip: d.clipAttack, from: d.clipFrom, impact: d.clipImpact, to: d.clipTo })); out.set = d.clipAttack in BEATS; out.turns = turnsOf(id).filter(k => moveOf(f, k)).length;
  out.alts = (UAL_ATTACKS[d.clipAttack] ?? []).filter(k => f.actions[k.clip]).length;
  if (f.actions[c.hurt]) { let m = 0; for (let j = 0; j <= 12; j++) { pose(f, c.hurt, len(c.hurt) * j / 12); m = Math.max(m, apart(rest, read())); } out.hurtMove = two(m / h * 100); }
  if (f.actions[c.death]) {
    const L = len(c.death), at = (t: number) => { pose(f, c.death, t); return read(); }, e = at(L);
    out.deathLen = two(L); out.lieHigh = two(high(e) / h); out.lieLow = two(low(e) / h);
    let sunk = 0; for (let j = 0; j <= 12; j++) sunk = Math.min(sunk, low(at(L * j / 12))); out.deathSunk = two(sunk / h);
  }
  pose(f, c.idle, 0); out.held = two(held(f, h));
  const g = gait(f, id, read, h); out.gait = g;
  const own = out.blow as { move: number } | null, armed = out.held as number; g.lean = own ? two(Math.min(0.2, 0.04 + Math.max(0, 9 - own.move) * 0.03)) : 0;
  if (armed >= 0 && armed <= 0.24 && (d.clipAttack === 'Spellcast_Shoot' ? !!own && own.move < 9.5 : d.clipAttack.startsWith('1H_Melee'))) g.bare = true; // (a harpy's own cast is all her wings) out.go = goAt(g, f.tall, d.speed); out.spd = d.speed;
  out.wind = d.windup; out.rec = two(d.active + d.recover);
  return out;
}

/** How far what's in its right hand reaches past the hand, in shares of its height: little, and it's a bare hand. */
function held(f: Figure, h: number) {
  const hand = f.body.getObjectByName('handr') ?? f.body.getObjectByName('handslotr'); if (!hand) return -1;
  f.root.updateMatrixWorld(true);
  const at = hand.getWorldPosition(new THREE.Vector3()), v = new THREE.Vector3(); let far = 0;
  f.body.traverseVisible(o => {
    const m = o as THREE.SkinnedMesh; if (!m.isMesh || o.userData.outline || o.userData.shell) return;
    const n = m.geometry.attributes.position.count, sk = m.geometry.attributes.skinIndex, w = m.geometry.attributes.skinWeight;
    let on = false; for (let p: THREE.Object3D | null = o; p; p = p.parent) if (/^hand(slot)?r$/.test(p.name)) on = true;
    if (!on && !m.isSkinnedMesh) return;
    for (let i = 0; i < n; i++) {
      if (!on) { let b = 0; for (let k = 1; k < 4; k++) if (w.getComponent(i, k) > w.getComponent(i, b)) b = k; if (!/^hand(slot)?r$/.test(m.skeleton.bones[sk.getComponent(i, b)]?.name ?? '')) continue; }
      m.getVertexPosition(i, v).applyMatrix4(m.matrixWorld); far = Math.max(far, v.distanceTo(at));
    }
  });
  return far / h;
}

/** How it covers the ground and lies on it (Gait, moves.ts). */
function gait(f: Figure, id: EnemyType, read: () => Float32Array, h: number): Gait & { sure: number[] } {
  const c = CLIPS[id], feet = ['footl', 'footr', 'toesl', 'toesr'].map(n => f.body.getObjectByName(n)).filter(o => !!o), tall = f.tall;
  const hips = f.actions.Hit_A?.getClip().tracks.find(t => t.name === 'hips.quaternion')?.values, man = feet.length === 4 && !!hips && Math.abs(hips[3]) > 0.9;
  const v = new THREE.Vector3(), N = 40, sure: number[] = [];
  // The points on the ground at each instant: the pace they go back at (the middle of them all).
  const pace = (clip: string) => {
    const L = moveOf(f, clip)?.getClip().duration; if (!L) return 0;
    const at: Float32Array[] = [];
    for (let k = 0; k < N; k++) { pose(f, clip, L * k / N); if (man) { f.root.updateMatrixWorld(true); at.push(Float32Array.from(feet.flatMap(o => o!.getWorldPosition(v).toArray()))); } else at.push(read()); }
    const out: number[] = [], n = at[0].length / 3, floors = at.map(p => { const y: number[] = []; for (let i = 1; i < p.length; i += 3) y.push(p[i]); y.sort((a, b) => a - b); return y[Math.floor(y.length * 0.01)]; }), least = Math.min(...floors);
    for (let j = 0; j < n; j++) {
      const zs = at.map(p => p[j * 3 + 2]), ys = at.map(p => p[j * 3 + 1]);
      if (Math.max(...zs) - Math.min(...zs) < h * 0.08 || (!man && Math.max(...ys) - Math.min(...ys) < h * 0.03)) continue; // (a tail or a hem that only drags)
      const own = Math.min(...ys);
      for (let k = 0; k < N; k++) {
        const a = at[k], b = at[(k + 1) % N], floor = man ? own : Math.min(floors[k], least + h * 0.1), near = h * (man ? 0.03 : 0.035);
        if (a[j * 3 + 1] < floor + near && b[j * 3 + 1] < floor + near + h * 0.01 && (!man || own < least + h * 0.06)) { const s = (a[j * 3 + 2] - b[j * 3 + 2]) / (L / N); if (s > 0.05 * h) out.push(s); }
      }
    }
    out.sort((a, b) => a - b);
    if (out.length < 4) return 0;
    const q = (x: number) => out[Math.floor(out.length * x)];
    sure.push(two(q(0.75) / q(0.25)));
    if (q(0.75) / q(0.25) > 4) return 0; // (no two points agree: a flier, or a gallop all in the air. Its own pace stands)
    return q(0.55) / tall;
  };
  const r3 = (n: number) => Math.round(n * 1000) / 1000 || 0;
  const under = (clip: string, u: number, share: number) => { const L = moveOf(f, clip)?.getClip().duration; if (!L) return 0; pose(f, clip, L * u); const p = read(), y: number[] = []; for (let i = 1; i < p.length; i += 3) y.push(p[i]); y.sort((a, b) => a - b); return -y[Math.floor(y.length * share)] / tall; };
  const dips = Array.from({ length: 12 }, (_, k) => Math.min(0.1, Math.max(0, r3(under(c.run, k / 12, 0.01) - 0.015)))), rest = (n: string) => { const all = under(n, 1, 0.04); return all < 0 ? all : Math.max(0, under(n, 1, 0.15)); }, // (hung in the air: down till it lies; sunk: up till most of it's out, its limbs and wings left trailing)
    lie = rest(c.death), lie2 = f.actions.UAL_Death ? rest('UAL_Death') : 0;
  const legs = !/Fly|Flying|Crawl|Slither|Creep|Jump/.test(c.run), walk = walkOf(f, c);
  return { walk: legs && walk !== c.run ? r3(pace(walk)) : 0, jog: legs && man && /^Running_/.test(c.run) ? r3(pace('Jogging')) : 0, run: legs ? r3(pace(c.run)) : 0, dips: Math.max(...dips) > 0.03 ? dips : null, lie: Math.abs(lie) > 0.015 ? r3(lie) : 0, lie2: Math.abs(lie2) > 0.015 ? r3(lie2) : 0, lean: 0, sure };
}

/** Its row of pictures: stood (2), running (4), striking (6), hurt (1), falling (3). */
function row(id: EnemyType, f: Figure, y: number) {
  const c = CLIPS[id], d = ENEMIES[id], g = gaitOf(id), go = g && goAt(g, f.tall, d.speed), way = !go || go.way === 'run' ? c.run : go.way === 'jog' ? 'Jogging' : walkOf(f, c), foot = f.body.position.y, L = (n: string) => moveOf(f, n)?.getClip().duration ?? 0;
  const { clip: blow, from: w, impact: i, to: t } = blowOf(id);
  const cells: [string, number][] = [[c.idle, 0], [c.idle, L(c.idle) / 2], ...[0, 0.25, 0.5, 0.75].map(k => [way, L(way) * k] as [string, number]),
    [blow, w], [blow, (w + i) / 2], [blow, i - 0.04], [blow, i], [blow, i + (t - i) * 0.3], [blow, t],
    [c.hurt, L(c.hurt) * 0.35], [c.death, L(c.death) * 0.3], [c.death, L(c.death) * 0.6], [c.death, L(c.death)]];
  pose(f, c.idle, 0); f.root.rotation.y = 0.95; f.root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(f.body, true), s = box.getSize(new THREE.Vector3()), big = Math.max(s.y, s.x * 0.8, s.z * 0.8);
  const cam = new THREE.PerspectiveCamera(26, 1, 0.1, 200); cam.position.set(0, big * 1.1, big * 3.1); cam.lookAt(0, big * 0.42, 0);
  floor.scale.setScalar(big * 2);
  scene.add(f.root);
  cells.forEach(([n, at], k) => { if (!pose(f, n, at)) return; f.body.position.y = foot + (n === c.death ? (g?.lie ?? 0) * (at / L(n)) ** 2 : n === c.run && g ? dipAt(g, at / L(n)) : 0) * f.tall; const Y = r.domElement.height - (y + 1) * CELL; r.setViewport(k * CELL, Y, CELL, CELL); r.setScissor(k * CELL, Y, CELL, CELL); r.render(scene, cam); });
  scene.remove(f.root); f.root.rotation.y = 0; f.body.position.y = foot;
}

async function audit(ids: EnemyType[], draw: boolean) {
  const keys = [...new Set(ids.map(i => enemyModel(i)[0]))] as ModelKey[];
  await loadModels(import.meta.env.BASE_URL, undefined, keys);
  document.querySelectorAll('.l').forEach(l => l.remove());
  if (draw) { r.setSize(CELL * COLS, CELL * ids.length); r.setScissorTest(false); r.clear(); r.setScissorTest(true); }
  return ids.map((id, y) => {
    try {
      const f = makeFigure(...enemyModel(id)), m = measure(id, f);
      if (draw) { row(id, f, y); const l = document.createElement('div'); l.className = 'l'; l.style.top = `${y * CELL + 2}px`; l.textContent = `${id}  ${blowOf(id).clip}`; document.body.appendChild(l); }
      return m;
    } catch (e) { return { id, error: String(e) }; }
  });
}

/** Every skill of a class that has a move of its own, as rows for `heroes`: from its start to its end, in twelve. */
const skillRows = (cls: ClassId, style: Style) => CLASS_ABILITIES[cls].flatMap(id => {
  const k = actOf(cls, id, style); if (!k) return [];
  return [{ cls, style, label: `${cls} ${style} ${id}: ${k.clip}`, cells: Array.from({ length: 12 }, (_, i): [string, number, number] => { const u = i / 11; return [k.clip, k.from + (k.to - k.from) * u, -(k.turns ?? 0) * Math.PI * 2 * u * u * (3 - 2 * u)]; }) }];
});

/** Level 45 gear for a class in a style (a Hunter's a bow, a caster's a staff). */
function kitOf(cls: ClassId, style: Style) {
  const worn: Partial<Record<GearSlot, Item>> = {}; let seed = 7;
  for (let k = 0; k < 900; k++) {
    let it: Item; [it, seed] = rollItem(seed, 30, k, 'green', 48, cls);
    if (it.kind === 'ranged' && it.weapon !== (cls === 'archer' ? 'bow' : 'staff')) continue;
    const slot = (it.kind === 'one' ? (worn.main && style === 'dual' ? 'off' : 'main') : it.kind === 'orb' ? 'quiver' : it.kind) as GearSlot;
    if ((it.kind === 'two') !== (style === 'two') && (it.kind === 'one' || it.kind === 'two')) continue;
    if (it.kind === 'shield' && style !== 'shield') continue;
    worn[slot] ??= it;
  }
  return worn;
}

/** A class's figure in its gear, one row for each set of poses asked for: for choosing and checking its skills' moves (skillMoves.ts). */
async function heroes(rows: { cls: ClassId; style: Style; label: string; cells: [string, number, number?][] }[], cell = CELL) {
  await loadModels(import.meta.env.BASE_URL, undefined, [...new Set(rows.map(x => figureOf(x.cls)))]);
  document.querySelectorAll('.l').forEach(l => l.remove());
  r.setSize(1920, cell * rows.length); r.setScissorTest(false); r.clear(); r.setScissorTest(true);
  const made = new Map<string, Figure>();
  rows.forEach(({ cls, style, label, cells }, y) => {
    let f = made.get(cls + style);
    if (!f) { made.set(cls + style, f = makeFigure(figureOf(cls))); dress(f, kitOf(cls, style), style, cls); }
    const cam = new THREE.PerspectiveCamera(30, 1, 0.1, 50); cam.position.set(0, 2.9, 4.9); cam.lookAt(0, 1.05, 0); floor.scale.setScalar(5); scene.add(f.root);
    cells.forEach(([n, at, yaw], k) => { f!.root.rotation.y = 0.95 + (yaw ?? 0); if (!pose(f!, n, at)) return; const Y = r.domElement.height - (y + 1) * cell; r.setViewport(k * cell, Y, cell, cell); r.setScissor(k * cell, Y, cell, cell); r.render(scene, cam); });
    scene.remove(f.root);
    const l = document.createElement('div'); l.className = 'l'; l.style.top = `${y * cell + 2}px`; l.textContent = label; document.body.appendChild(l);
  });
}
r = new THREE.WebGLRenderer({ canvas: document.getElementById('c') as HTMLCanvasElement, antialias: true, preserveDrawingBuffer: true });
r.setPixelRatio(1); r.outputColorSpace = THREE.SRGBColorSpace; r.setClearColor(0x3a3f48); r.autoClear = true;
Object.assign(window, { __audit: audit, __heroes: heroes, __skillRows: skillRows, __ids: Object.keys(ENEMIES), __ready: true });
