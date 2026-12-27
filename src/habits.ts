// What each mob does when it's left alone, as a contact sheet: a row of frames a habit, for checking by eye. Opened as habits.html?who=<type>:<habit>,...&frames=<n>[&turn=<rad>]
// on the dev server; scripts/habits.mjs screenshots it. Not part of the game's build.
import * as THREE from 'three';
import { ENEMIES, type EnemyType } from './engine/tuning';
import { loadModels } from './ui/models';
import { enemyFigure, enemyModel, idleClip } from './ui/view';
import { HABITUAL, begin, bubbleAt, clipFor, habitsOf, pose, unpose, waysOf, type HabitId, type Round } from './ui/habits';
import { loop } from './ui/models';
import { Poser } from './ui/poser';

declare global { interface Window { __ready?: boolean; __error?: string; __note?: string[] } }
const q = new URLSearchParams(location.search), frames = Number(q.get('frames') ?? 7), turn = Number(q.get('turn') ?? 0.75), high = Number(q.get('high') ?? 0.45);
/** audit=<part>/<of>: no pictures, every kind that has habits put through each it can do; whatever has none, comes apart or goes into the ground is noted. */
async function audit() {
  const [part, of] = q.get('audit')!.split('/').map(Number), l = HABITUAL.filter((_, i) => i % of === part) as EnemyType[]; window.__note = []; await loadModels(import.meta.env.BASE_URL, undefined, [], l.map(t => enemyModel(t)[0]));
  let ms = 0, n = 0, built = 0; for (const type of l) {
    if (!ENEMIES[type]) { window.__note.push(`${type}: no such kind`); continue; }
    const f = enemyFigure(type); loop(f, idleClip(type), 0); f.mixer.update(0.3); const t0 = performance.now(), h = waysOf(type, 4); if (!h) { window.__note.push(`${type}: a boss, with nothing of his kind's that suits him`); continue; } h.poser = new Poser(f); built = Math.max(built, performance.now() - t0);
    const list = [...new Set(habitsOf(type))], round: Round = { calm: true, wet: false, away: 20, keeps: 60, fire: 0, other: () => null }, can = new Set<HabitId>();
    for (let i = 0; i < 40; i++) { h.now = undefined; h.wait = 0; h.still = 9; pose(h, f, 0, 0, round); unpose(h); if (h.can) for (const c of h.can) can.add(c); }
    window.__note.push(`${type}: ${[...can].join(' ') || 'NOTHING'}${list.length > can.size ? `  (not ${list.filter(x => !can.has(x)).join(' ')})` : ''}  armed ${h.poser.shape.armed.map(Number).join('')}`);
    for (const id of can) { begin(h, id, 6, null); let low = 9e9; const box = new THREE.Vector3(); for (let t = 0; t < 7; t += 0.05) { unpose(h); f.mixer.update(0.05); const a = performance.now(); pose(h, f, 0.05, 0, round); ms += performance.now() - a; n++; f.root.updateMatrixWorld(true);
      if (h.posed && t > 1.6 && t < 5) { low = Math.min(low, h.poser.chin() - h.poser.shape.foot); f.body.traverse(o => { if ((o as THREE.Bone).isBone && !Number.isFinite(box.setFromMatrixPosition(o.matrixWorld).y)) low = NaN; }); } } unpose(h); if (Number.isNaN(low) || low < -0.03 * h.poser.T) window.__note.push(`   ${type} ${id}: head ${(low / h.poser.T).toFixed(2)} below`); }
  }
  window.__note.push(`a pose ${(ms / n).toFixed(3)} ms, the most to measure one ${built.toFixed(1)} ms`); window.__ready = true;
}
const rows = (q.get('who') ?? '').split(',').map(x => x.split(':') as [EnemyType, HabitId]);

async function main() {
  window.__note = []; await loadModels(import.meta.env.BASE_URL, undefined, [], [...new Set(rows.map(r => enemyModel(r[0])[0]))]);
  const cell = 190, W = cell * frames, H = cell * rows.length, r = new THREE.WebGLRenderer({ canvas: document.getElementById('c') as HTMLCanvasElement, antialias: true, preserveDrawingBuffer: true });
  r.setPixelRatio(devicePixelRatio); r.setSize(W, H); r.outputColorSpace = THREE.SRGBColorSpace; r.setClearColor(0x3a3f48); r.setScissorTest(true);
  const scene = new THREE.Scene(), sun = new THREE.DirectionalLight(0xffffff, 2); sun.position.set(-3, 6, 5); scene.add(sun, new THREE.HemisphereLight(0xffffff, 0x445544, 2.2));
  const floor = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshLambertMaterial({ color: 0x59604f })); floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const gas = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshLambertMaterial({ color: 0x80d040, transparent: true, opacity: 0.6 })); scene.add(gas);
  rows.forEach(([type, id], row) => {
    const f = enemyFigure(type); scene.add(f.root); loop(f, idleClip(type), 0); f.mixer.update(0.3);
    const h = waysOf(type, 4) ?? { id: 4, can: null, list: [id], still: 0, wait: 0, n: 4, yaw: 0, posed: false }; h.poser = new Poser(f); const s = h.poser.shape;
    window.__note!.push(`${type}:${id} armed ${s.armed} low ${(s.low / h.poser.T).toFixed(2)} foot ${(s.foot / h.poser.T).toFixed(2)} hand ${(s.hand / h.poser.T).toFixed(3)} trunk ${s.trunk.length} head ${s.head.length} arms ${h.poser.arms.length} legs ${h.poser.legs.length}`);
    const long = id === 'lieDown' || id === 'sit' ? 9 : id === 'gasBubble' ? 6 : id === 'talk' ? 6 : 3.6, dt = 1 / 30; begin(h, id, long, null, undefined, Number(q.get('n') ?? 4));
    const round: Round = { calm: true, wet: false, away: 20, keeps: null, fire: null, other: () => null };
    const box = new THREE.Box3().setFromObject(f.body, true), size = box.getSize(new THREE.Vector3()), big = Math.max(f.tall, size.x * 0.7, size.z * 0.75), cam = new THREE.PerspectiveCamera(30, 1, 0.1, 200);
    cam.position.set(0, big * (0.42 + high), big * 2.75); cam.lookAt(0, big * 0.42, 0); floor.scale.setScalar(big * 0.8);
    let t = 0, shot = 0; while (shot < frames) {
      const want = long * (shot + 0.35) / frames; while (t < want) { unpose(h); loop(f, clipFor(h) ?? idleClip(type), 0.2); f.mixer.update(dt); f.root.rotation.y = turn + pose(h, f, dt, 0, round); t += dt; }
      const g = id === 'gasBubble' ? bubbleAt(t, f.tall) : null; gas.visible = !!g; if (g) { gas.position.set(g.x, g.y, g.z).applyAxisAngle(new THREE.Vector3(0, 1, 0), f.root.rotation.y); gas.scale.setScalar(g.r); }
      const x = shot * cell, y = H - (row + 1) * cell; r.setViewport(x, y, cell, cell); r.setScissor(x, y, cell, cell); r.render(scene, cam); shot++;
    }
    f.root.visible = false; const l = document.createElement('div'); l.className = 'l'; l.style.top = `${row * cell + 4}px`; l.textContent = `${type}: ${id}`; document.body.appendChild(l);
  });
  void ENEMIES; window.__ready = true;
}
(q.get('audit') ? audit() : main()).catch(e => { window.__error = String(e?.stack ?? e); console.error(e); });
