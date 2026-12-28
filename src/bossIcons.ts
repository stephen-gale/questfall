// The bosses' pictures for the Lore Library (public/bosses/*.webp), as the companions' (companionIcons.ts): bosses.html on the
// dev server, opened by scripts/companion_icons.py bosses, which calls `__shoot(id)` for each (any mob works, `__shoot(id, 0)` head on, `__shoot(id, 0, name)` in a rare's coat). Not part of the game's build.
import * as THREE from 'three';
import { GUARDIAN_IDS, GUARDIANS, type GuardianId } from './engine/guardians';
import { wearBeard, type Beard } from './ui/beards';
import { loadFolk, loop, makeFigure, request, type FolkKey, type ModelKey } from './ui/models';
import { enemyFigure, enemyModel, idleClip } from './ui/view';
import { FOES } from './engine/encounters';
import { blaze, burning } from './ui/mounts';
import { propGroup } from './ui/world';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 200);

async function shoot(id: GuardianId, turn = 0.5, rare = '') {
  if (id === 'valithria') return still('dg_icc_dream', -0.75); // (she lies where she is: a piece of her room)
  const [model, height] = enemyModel(id, 0, rare || undefined); await request([model]);
  const fig = makeFigure(model, height), fire = burning(fig, rare); fig.root.rotation.y = turn;
  loop(fig, GUARDIANS[id]?.idle ?? idleClip(id), 0); fig.mixer.update(0.3); if (fire) blaze({ fig, speed: 0, blaze: fire }, 3);
  return photo(fig.root);
}
/** A piece of the scenery, the same way. */
async function still(prop: string, turn: number) { const g = await propGroup(prop); g.rotation.y = turn; return photo(g); }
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

/** One of the raids' fights' own, as he's drawn there (encounters.ts): `__foe('Maz\'dinah')`, twice, the second once his armour's in. */
async function foe(name: string, turn = 0.35, own = false) { // (`own`: a Druid as himself, not his beast)
  const f = FOES[name], t = own ? f.type : f.form ?? f.type; await request([enemyModel(t, 0, undefined, name)[0]]);
  const fig = enemyFigure(t, 0, undefined, 60, undefined, name); fig.root.rotation.y = turn; await new Promise(f => setTimeout(f, 2500));
  loop(fig, idleClip(t), 0); fig.mixer.update(0.3); return photo(fig.root);
}
Object.assign(window, { __foes: Object.keys(FOES), __foe: foe });

/** Everyone on one body in a row beside whose it is, at the size the game draws them (`node scripts/kin.mjs sheet <dir>`). */
async function row(body: ModelKey, ids: ModelKey[]) {
  const W = 300 * (ids.length + 1), scene = new THREE.Scene(), step = 3.4, cam = new THREE.OrthographicCamera(); await request([body, ...ids]);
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
async function head(who: string, turn = 0.5) { // (`knight:goatee:#803010`: a hero given a beard)
  const [name, beard, colour] = who.split(':'), id = name as ModelKey;
  await (/^folk_/.test(id) ? loadFolk('', [id as FolkKey]) : request([id])); const fig = makeFigure(id); if (beard) await wearBeard(fig.body, beard as Beard, colour); fig.root.rotation.y = turn; loop(fig, 'Idle', 0); fig.mixer.update(0.3);
  const scene = new THREE.Scene(), sun = new THREE.DirectionalLight(0xffe0b8, 2.8), rim = new THREE.DirectionalLight(0x9abcff, 2); sun.position.set(2, 3, 4); rim.position.set(-3, 2.5, -3); scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7), sun, rim, fig.root); fig.root.updateMatrixWorld(true);
  const at = fig.body.getObjectByName('head')!.getWorldPosition(new THREE.Vector3()), r = 0.42 * fig.tall / 1.9; at.y += r * 0.45;
  camera.position.set(at.x, at.y + r, at.z + r / Math.tan(THREE.MathUtils.degToRad(12))); camera.lookAt(at); await new Promise(f => setTimeout(f, 60)); renderer.setClearColor(0x606a76, 1); renderer.render(scene, camera); const u = canvas.toDataURL('image/png'); renderer.setClearColor(0, 0); return u;
}
Object.assign(window, { __head: head });
