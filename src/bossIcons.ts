// The bosses' pictures for the Lore Library (public/bosses/*.webp), as the companions' (companionIcons.ts): bosses.html on the
// dev server, opened by scripts/companion_icons.py bosses, which calls `__shoot(id)` for each (any mob works, `__shoot(id, 0)` head on, `__shoot(id, 0, name)` in a rare's coat). Not part of the game's build.
import * as THREE from 'three';
import { GUARDIAN_IDS, GUARDIANS, type GuardianId } from './engine/guardians';
import { wearBeard, type Beard } from './ui/beards';
import { loadFolk, loop, makeFigure, rareModel, request, type FolkKey, type ModelKey } from './ui/models';
import { enemyFigure, enemyModel, idleClip } from './ui/view';
import { FOES } from './engine/encounters';
import { BOSS_PEOPLE } from './ui/foePeople';
import { blaze, burning } from './ui/mounts';
import { headOf, toHead } from './ui/faces';
import { bared } from './ui/hairdo';
import { dressPerson, personModel, type Person } from './ui/costume';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 200);

/** How he's pictured: standing, but for Valithria, who sleeps. */
const restClip = (id: GuardianId) => id === 'valithria' ? 'Sleep' : GUARDIANS[id]?.idle ?? idleClip(id);

async function shoot(id: GuardianId, turn = 0.5, rare = '') {
  const [model, height] = enemyModel(id, 0, rare || undefined); await request([model]);
  const dressed = !rare && !!BOSS_PEOPLE[id], fig = dressed ? enemyFigure(id) : makeFigure(model, height), fire = burning(fig, rare); fig.root.rotation.y = turn;
  if (dressed) await new Promise(f => setTimeout(f, 2500)); // (his armour comes piece by piece)
  loop(fig, restClip(id), 0); fig.mixer.update(0.3); if (fire) blaze({ fig, speed: 0, blaze: fire }, 3);
  return photo(fig.root);
}
async function photo(root: THREE.Object3D) {
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8); key.position.set(2, 3, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0x9abcff, 2); rim.position.set(-3, 2.5, -3); scene.add(rim);
  scene.add(root); root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(root, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  // (Room all round: scripts/companion_icons.py trims it to what's drawn.)
  const r = Math.max(size.y, size.x * 0.88) * 0.85, d = r / Math.tan(THREE.MathUtils.degToRad(12));
  await new Promise(f => setTimeout(f, 60)); // (its textures up on the card)
  camera.position.set(mid.x, mid.y + d * 0.12, mid.z + d); camera.lookAt(mid);
  renderer.render(scene, camera);
  return canvas.toDataURL('image/png');
}
Object.assign(window, { __ids: GUARDIAN_IDS, __shoot: shoot });

/** One of the raids' fights' own (encounters.ts), or any boss by his id, or a mob by its model's, looked over from every side: `__round('Maz\'dinah')`: front, three-quarter, side,
 *  behind, the game's own view, and his head twice, `px` each. (`own`: a Druid as himself, not his beast.) */
async function round(name: string, px = 600, own = false) {
  const f = FOES[name], t = f ? own ? f.type : f.form ?? f.type : name as GuardianId, who = f && name, [model, height] = enemyModel(t, 0, undefined, who); await request([model]);
  const fig = f || BOSS_PEOPLE[t] ? enemyFigure(t, 0, undefined, 60, undefined, f && name) : makeFigure(model, height), root = fig.root; await new Promise(f => setTimeout(f, 2500)); // (his armour comes piece by piece)
  loop(fig, f ? idleClip(t) : GUARDIAN_IDS.includes(t as GuardianId) ? restClip(t as GuardianId) : 'Idle', 0); fig.mixer.update(0.3);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x596270); scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8); key.position.set(2, 3, 4); scene.add(key); const rim = new THREE.DirectionalLight(0x9abcff, 2); rim.position.set(-3, 2.5, -3); scene.add(rim);
  scene.add(root); root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(root, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3()), r = Math.max(size.y, size.x, size.z) * 0.56;
  const skull = root.getObjectByName('head')?.getWorldPosition(new THREE.Vector3()) ?? mid.clone(), at = skull.clone(); at.y += size.y * 0.09;
  const out = document.createElement('canvas'), views: [turn: number, up: number, THREE.Vector3, number][] = [[0, 0.1, mid, r], [0.75, 0.1, mid, r], [Math.PI / 2, 0.1, mid, r], [Math.PI, 0.1, mid, r], [0.35, 1.2, mid, r], [0, 0.05, at, size.y * 0.2], [0.75, 0.05, at, size.y * 0.2]];
  out.width = px * views.length; out.height = px; renderer.setSize(px, px, false); renderer.render(scene, camera); await new Promise(f => setTimeout(f, 60));
  for (const [i, [turn, up, to, half]] of views.entries()) {
    const d = half / Math.tan(THREE.MathUtils.degToRad(12)), a = -turn; camera.position.set(to.x + d * Math.sin(a) * Math.cos(up), to.y + d * Math.sin(up), to.z + d * Math.cos(a) * Math.cos(up)); camera.lookAt(to);
    key.position.set(camera.position.x + 2, camera.position.y + 3, camera.position.z); renderer.render(scene, camera); out.getContext('2d')!.drawImage(canvas, px * i, 0);
  }
  return out.toDataURL('image/jpeg', 0.9);
}
Object.assign(window, { __foes: Object.keys(FOES), __round: round });

/** Any boss or mob turned round in the eight views WoW's models are looked at in (scripts/wow-look/mobs.mjs), each `px` square, cropped to fit: `part` 'up' is his top half,
 *  twice as large. `clip` and `at` for another pose. */
async function turnRound(id: GuardianId, { px = 500, part = 'whole', clip = '', at = 0.3, rare = '', model: other = '' } = {}) {
  const [model, height] = other ? [other as ModelKey, undefined] : enemyModel(id, 0, rare || undefined); await request([model]);
  const dressed = !rare && !other && !!BOSS_PEOPLE[id], fig = dressed ? enemyFigure(id) : makeFigure(model, height), root = fig.root, fire = burning(fig, rare); await new Promise(f => setTimeout(f, dressed ? 2500 : 250));
  loop(fig, clip || (GUARDIAN_IDS.includes(id) ? restClip(id) : idleClip(id)), 0); fig.mixer.update(at); if (fire) blaze({ fig, speed: 0, blaze: fire }, 3);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x59606c); scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8), rim = new THREE.DirectionalLight(0x9abcff, 2); key.position.set(2, 3, 4); rim.position.set(-3, 2.5, -3); scene.add(key, rim, root); root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(root, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3()), wide = Math.hypot(size.x, size.z) * 0.86;
  const half = part === 'whole' ? Math.max(size.y, wide) * 0.53 : size.y * 0.3; if (part === 'up') mid.y = box.max.y - half * 0.95; if (part === 'low') mid.y = box.min.y + half * 0.95;
  const out = document.createElement('canvas'), d = half / Math.tan(THREE.MathUtils.degToRad(12)); out.width = px * 4; out.height = px * 2; renderer.setSize(px, px, false); renderer.render(scene, camera); await new Promise(f => setTimeout(f, 60));
  for (let i = 0; i < 8; i++) {
    const a = i * Math.PI / 4; camera.position.set(mid.x + d * Math.sin(a), mid.y + d * 0.12, mid.z + d * Math.cos(a)); camera.lookAt(mid);
    key.position.set(camera.position.x + 2 * Math.cos(a), camera.position.y + 3, camera.position.z - 2 * Math.sin(a)); key.target.position.copy(mid); key.target.updateMatrixWorld();
    renderer.render(scene, camera); out.getContext('2d')!.drawImage(canvas, px * (i % 4), px * Math.floor(i / 4));
  }
  return out.toDataURL('image/jpeg', 0.92);
}
Object.assign(window, { __turn: turnRound });

/** Everyone on one body in a row beside whose it is, at the size the game draws them (`node scripts/kin.mjs sheet <dir>`). */
async function row(body: ModelKey, ids: ModelKey[], step = 3.4) {
  const W = 300 * (ids.length + 1), scene = new THREE.Scene(), cam = new THREE.OrthographicCamera(), all = [body, ...ids], folk = all.filter(k => /^folk_/.test(k)); await request(all.filter(k => !folk.includes(k))); if (folk.length) await loadFolk('', folk as FolkKey[]);
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7)); const sun = new THREE.DirectionalLight(0xffe0b8, 2.8); sun.position.set(2, 3, 4); scene.add(sun);
  let far = 0, top = 0;
  [body, ...ids].forEach((k, i) => {
    const f = makeFigure(k); f.root.rotation.y = 0.35; f.root.position.x = i * step; f.body.traverse(o => { if (/^(knight|rogue|mage)_(cape|helmet|hat|.*sword|.*shield|.*axe|.*bow|spellbook.*|.*staff|.*wand|throwable|knife.*|mug)/i.test(o.name) || /1h_|2h_|shield|spellbook/i.test(o.name)) o.visible = false; });
    loop(f, 'Idle', 0); f.mixer.update(0.3); scene.add(f.root); far = i * step; top = Math.max(top, f.tall * 1.1);
  });
  const w = far + step, h = Math.max(3.2, top); renderer.setSize(W, Math.round(W * h / w), false); renderer.setClearColor(0x55606e, 1);
  Object.assign(cam, { left: -step / 2, right: far + step / 2, top: h, bottom: -0.15, near: -50, far: 50 }); cam.position.set(0, 0, 10); cam.updateProjectionMatrix();
  await new Promise(f => setTimeout(f, 80)); renderer.render(scene, cam); return canvas.toDataURL('image/jpeg', 0.88);
}
Object.assign(window, { __row: row });

/** A head close up, for checking a face, hair or beard (`node scripts/heads.cjs out.jpg [turn] model ...`). */
async function head(who: string, turn = 0.5) { // (`knight:goatee:#803010`: a hero given a beard; `ironguard/Bolgaff`: a rare in its coat)
  const [name, beard, colour] = who.split(':'), [kind, rare] = name.split('/'), id = rare ? rareModel(kind as ModelKey, rare) : name as ModelKey;
  await (/^folk_/.test(id) ? loadFolk('', [id as FolkKey]) : request([id])); const fig = makeFigure(id); if (beard) await wearBeard(fig.body, beard as Beard, colour); fig.root.rotation.y = turn; loop(fig, 'Idle', 0); fig.mixer.update(0.3);
  const scene = new THREE.Scene(), sun = new THREE.DirectionalLight(0xffe0b8, 2.8), rim = new THREE.DirectionalLight(0x9abcff, 2); sun.position.set(2, 3, 4); rim.position.set(-3, 2.5, -3); scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7), sun, rim, fig.root); fig.root.updateMatrixWorld(true);
  const at = fig.body.getObjectByName('head')!.getWorldPosition(new THREE.Vector3()), r = 0.42 * fig.tall / 1.9; at.y += r * 0.45;
  camera.position.set(at.x, at.y + r, at.z + r / Math.tan(THREE.MathUtils.degToRad(12))); camera.lookAt(at); await new Promise(f => setTimeout(f, 60)); renderer.setClearColor(0x606a76, 1); renderer.render(scene, camera); const u = canvas.toDataURL('image/png'); renderer.setClearColor(0, 0); return u;
}
Object.assign(window, { __head: head });

/** Anyone dressed by hand, his head close up from several sides, for checking hair (`node scripts/hair.cjs`). */
async function groomed(p: Person, turns: number[] = [0.15, 0.95], wide = 1) {
  const id = personModel(p); await request([id]); const fig = makeFigure(id); dressPerson(fig, p); for (let i = 0; i < 80 && !fig.body.visible; i++) await new Promise(f => setTimeout(f, 25));
  await fig.body.getObjectByName('Face')?.userData.coming;
  const ask = new URLSearchParams(location.search), clip = ask.get('clip') ?? 'Idle'; loop(fig, fig.actions[clip] ? clip : 'Idle', 0); fig.mixer.update(+(ask.get('at') ?? 0.3));
  const scene = new THREE.Scene(), sun = new THREE.DirectionalLight(0xffe0b8, 2.8), rim = new THREE.DirectionalLight(0x9abcff, 2); sun.position.set(2, 3, 4); rim.position.set(-3, 2.5, -3); scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7), sun, rim, fig.root);
  const out = document.createElement('canvas'), px = +(new URLSearchParams(location.search).get('px') ?? 300); out.width = px * turns.length; out.height = px; renderer.setSize(px, px, false); renderer.setClearColor(0x606a76, 1);
  for (const [i, t] of turns.entries()) {
    fig.root.rotation.y = t; fig.root.updateMatrixWorld(true); const at = fig.body.getObjectByName('head')!.getWorldPosition(new THREE.Vector3()), r = 0.46 * wide * fig.tall / 1.9; at.y += r * (wide > 1.7 ? -0.45 : 0.45);
    camera.position.set(at.x, at.y + r * 0.7, at.z + r / Math.tan(THREE.MathUtils.degToRad(12))); camera.lookAt(at); if (!i) { renderer.render(scene, camera); await new Promise(f => setTimeout(f, 40)); }
    renderer.render(scene, camera); out.getContext('2d')!.drawImage(canvas, px * i, 0);
  }
  renderer.setClearColor(0, 0); return out.toDataURL('image/jpeg', 0.9);
}
Object.assign(window, { __groomed: groomed });

/** How far each race's bare head goes from its middle, every way (`node scripts/skulls.cjs` writes src/ui/skulls.ts from it). */
async function skull(race: string, woman: boolean) {
  const id = `knight_${race}_${woman ? 'f' : ''}`.replace('_human', '').replace(/_$/, '') as ModelKey; await request([id]); const fig = makeFigure(id), big = race === 'gnome' ? 1.25 : 1, own = /^(orc|troll|tauren)$/.test(race), mid = own ? (race === 'tauren' ? 0.3 : 0.26) : 0.3 * big;
  const heads: THREE.SkinnedMesh[] = [], faces: THREE.SkinnedMesh[] = []; fig.body.traverse(o => { const m = o as THREE.SkinnedMesh; if (!m.isSkinnedMesh) return; if (m.name === 'Face') faces.push(m); else if (/_Head/.test(m.name + m.parent?.name) && !/Hooded/.test(m.name + m.parent?.name) && headOf(m) >= 0) heads.push(m); });
  const tris: THREE.Vector3[] = [], take = (g: THREE.BufferGeometry, by: THREE.Matrix4, skip: boolean) => { const p = g.getAttribute('position'), uv = g.getAttribute('uv'), x = g.getIndex()!; for (let i = 0; i < x.count; i += 3) { const a = x.getX(i), c = Math.floor(uv.getX(a) * 8) + 8 * Math.floor(uv.getY(a) * 4); if (skip && [27, 30, 29, 26, 3].includes(c) && !(race === 'tauren' && c === 27)) continue; const t = [0, 1, 2].map(k => new THREE.Vector3().fromBufferAttribute(p, x.getX(i + k)).applyMatrix4(by)); if (skip && race === 'tauren' && t.some(v => Math.abs(v.x) > 0.33 || v.y < -0.1)) continue; tris.push(...t); } };
  take(faces[0].geometry, toHead(heads[0]), false); if (own) for (const m of heads) take(bared(m, race, woman), toHead(m), true);
  const ray = new THREE.Ray(new THREE.Vector3(0, mid, 0)), hit = new THREE.Vector3(), q = 2.8, r: number[] = [], seen: boolean[] = [], ell = (a: number, e: number) => ((Math.abs(Math.sin(a) * Math.cos(e)) / 0.33) ** q + (Math.abs(Math.sin(e)) / 0.42) ** q + (Math.abs(Math.cos(a) * Math.cos(e)) / 0.438) ** q) ** (-1 / q) * big;
  for (let up = -60; up <= 90; up += 10) for (let c = 0; c <= 180; c += 15) { const a = c * Math.PI / 180, e = up * Math.PI / 180; ray.direction.set(Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)); let far = 0; for (let i = 0; i < tris.length; i += 3) if (ray.intersectTriangle(tris[i], tris[i + 1], tris[i + 2], false, hit)) far = Math.max(far, hit.distanceTo(ray.origin)); seen.push(far > 0.05); r.push(far > 0.05 ? far : ell(a, e)); }
  // (what the face doesn't cover starts as far out as its edge, and comes to the plain skull past it)
  const C = 13, R = 16, base = r.map((_, i) => ell((i % C) * 15 * Math.PI / 180, (Math.floor(i / C) * 10 - 60) * Math.PI / 180)), k = r.map((v, i) => (seen[i] ? v / base[i] : 1)), fixed = seen.slice(); if (!own) for (let n = 0; n < 6; n++) { const was = k.slice(); for (let i = 0; i < k.length; i++) if (!fixed[i]) { const y = Math.floor(i / C), x = i % C, l = [[y, x - 1], [y, x + 1], [y - 1, x], [y + 1, x]].filter(([a]) => a >= 0 && a < R).map(([a, b]) => was[a * C + Math.abs(b > 12 ? 24 - b : b)]); k[i] = 0.12 + 0.88 * l.reduce((s, v) => s + v, 0) / l.length; } }
  const top = Array.from({ length: C }, (_, x) => k[(R - 1) * C + x] * base[(R - 1) * C + x]).reduce((s, v) => s + v, 0) / C; return { mid: +mid.toFixed(3), r: k.map((v, i) => +(i >= (R - 1) * C ? top : v * base[i]).toFixed(3)) };
}
Object.assign(window, { __skull: skull });
