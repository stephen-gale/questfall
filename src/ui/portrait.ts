import { dress } from './gearLook';
import { groom, type Look } from './groom';
import type { ClassId, GearSlot, Item, Style } from '../engine/loot';
// The paper doll's warrior: the real knight model in a small 3D view of its own (idle, softly lit, on a transparent
// background), made when the Character screen opens and thrown away when it closes. The game isn't drawing then, so a
// second small renderer costs little.
import * as THREE from 'three';
import { heroOf } from './physique';
import { quickShaders } from './gfx';
import { loop, freeFigure, makeFigure, shapeUnder, type ModelKey } from './models';
import { propGroup } from './world';

/** Spinning the doll: radians per pixel dragged, and how much of its spin it keeps each second after you let go. */
const SPIN = { perPx: 0.014, slow: 0.04 };
let turn = 0.45; // which way he faces, kept between visits to the screen

/** The plinth's top: a ring of cut stones round a worn middle, dark under him. */
function plinth() {
  const S = 256, H = S / 2, c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d')!; let s = 41; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  g.fillStyle = '#2c2824'; g.fillRect(0, 0, S, S);
  for (const [r0, r1, n] of [[92, 126, 18], [54, 90, 12], [0, 52, 5]] as const) for (let k = 0; k < n; k++) {
    const a = (k + (r0 ? 0 : 0.3)) / n * 6.283, b = a + 6.283 / n - 2.4 / Math.max(30, r1), v = 72 + r() * 36;
    g.beginPath(); g.arc(H, H, r1, a, b); if (r0) g.arc(H, H, r0 + 2, b, a, true); else g.lineTo(H, H); g.closePath();
    g.fillStyle = `rgb(${v},${v * 0.95},${v * 0.88})`; g.fill(); g.strokeStyle = 'rgba(255,240,215,0.16)'; g.lineWidth = 2; g.stroke();
  }
  for (let k = 0; k < 900; k++) { g.fillStyle = r() < 0.5 ? 'rgba(0,0,0,0.12)' : 'rgba(255,245,225,0.07)'; g.fillRect(r() * S, r() * S, 1 + r() * 3, 1 + r() * 2); }
  const f = g.createRadialGradient(H, H, 6, H, H, 74); f.addColorStop(0, 'rgba(0,0,0,0.78)'); f.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = f; g.fillRect(0, 0, S, S);
  return c;
}

export class Portrait {
  private renderer: THREE.WebGLRenderer;
  private scene = new THREE.Scene();
  private camera = new THREE.PerspectiveCamera(26, 1, 0.1, 50);
  private mixer: THREE.AnimationMixer;
  private raf = 0;
  private last = performance.now();

  constructor(canvas: HTMLCanvasElement, key: ModelKey = 'knight', worn: Partial<Record<GearSlot, Item>> = {}, style: Style = 'shield', cls?: ClassId, look?: Look) {
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true }); quickShaders(this.renderer);
    this.renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.2;
    const w = canvas.clientWidth || 120, h = canvas.clientHeight || 180;
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h; this.camera.updateProjectionMatrix();
    // Lit like a character sheet: a warm key light, a cool rim from behind, soft fill.
    this.scene.add(new THREE.HemisphereLight(0xc8d4e8, 0x2a2016, 1.2));
    const key1 = new THREE.DirectionalLight(0xffd8a8, 2.6); key1.position.set(2, 3, 4); this.scene.add(key1);
    const rim = new THREE.DirectionalLight(0x8ab0ff, 1.8); rim.position.set(-3, 2.5, -3); this.scene.add(rim);
    const f = makeFigure(key);
    if (/^(knight|rogue|mage)(_|$)/.test(key)) dress(groom(f, look), worn, style, cls); // (a hero, of any race)
    f.root.rotation.y = turn; // turned a little, like a character sheet (or as you last left him)
    this.scene.add(f.root);
    if (location.hash.includes('autotest')) (window as unknown as { __dollFig: unknown }).__dollFig = f; // (for checks)
    this.mixer = f.mixer;
    loop(f, f.actions.Idle_Combat ? 'Idle_Combat' : 'Idle', 0);
    // Frame the whole figure.
    const box = new THREE.Box3().setFromObject(f.root, true), size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
    const dist = (size.y * 0.62) / Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2));
    // (Across, on the spot he stands on and spins round, never the middle of him and his weapons: a long blade pushed him off centre.)
    this.camera.position.set(0, mid.y + size.y * 0.08, mid.z + dist);
    this.camera.lookAt(0, mid.y, mid.z);
    // (He stands on a round of worn stone, his shadow on it: Steve, 2026-12-23, gear that feels premium.)
    const r = Math.max(0.6, size.y * 0.35), top = new THREE.CanvasTexture(plinth()); top.colorSpace = THREE.SRGBColorSpace; top.anisotropy = 4;
    const stone = new THREE.MeshLambertMaterial({ map: top }), side = new THREE.MeshLambertMaterial({ color: 0x3e3832 });
    const base = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.06, 0.12, 48), [side, stone, side]); base.position.set(0, box.min.y - 0.06, 0); this.scene.add(base);
    // Swipe him left or right to spin him round; he carries on a little after you let go, slowing to a stop.
    let dragging = false, lastX = 0, spin = 0;
    // (caught by the canvas's parent, his column: the canvas itself reaches over the gear slots and lets taps through)
    const pad = canvas.parentElement ?? canvas;
    pad.style.touchAction = 'pan-y'; // (up and down still scrolls the page)
    pad.addEventListener('pointerdown', e => { dragging = true; lastX = e.clientX; spin = 0; pad.setPointerCapture(e.pointerId); });
    pad.addEventListener('pointermove', e => {
      if (!dragging) return;
      const dx = e.clientX - lastX; lastX = e.clientX;
      f.root.rotation.y += dx * SPIN.perPx; spin = dx * SPIN.perPx * 60;
    });
    const up = () => { dragging = false; };
    pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up);
    const tick = () => {
      const now = performance.now(), dt = Math.min(0.05, (now - this.last) / 1000); this.last = now;
      if (!dragging && Math.abs(spin) > 0.01) { f.root.rotation.y += spin * dt; spin *= Math.pow(SPIN.slow, dt); }
      turn = f.root.rotation.y;
      this.mixer.update(dt);
      this.renderer.render(this.scene, this.camera);
      this.raf = requestAnimationFrame(tick);
    };
    tick();
  }

  dispose() {
    cancelAnimationFrame(this.raf);
    this.renderer.dispose();
    this.renderer.forceContextLoss();
  }
}

/** A hero's head and shoulders in the camera. */
function frameHead(f: ReturnType<typeof makeFigure>, camera: THREE.PerspectiveCamera) {
  const head = f.root.getObjectByName('Knight_Head') ?? f.root.getObjectByName('Mage_Head') ?? [f.root.getObjectByName('Rogue_Head_Hooded'), f.root.getObjectByName('Rogue_Head')].find(o => o?.visible) ?? null;
  const box = new THREE.Box3().setFromObject(head ?? f.root, true), neck = f.root.getObjectByName('head')?.getWorldPosition(new THREE.Vector3());
  if (neck && box.min.y < neck.y - 0.3) { box.min.set(neck.x - 0.3, neck.y - 0.05, neck.z - 0.3); box.max.set(neck.x + 0.3, box.max.y, neck.z + 0.3); } // (a Tauren's hooves and tail are one mesh with the head)
  const mid = box.getCenter(new THREE.Vector3()), h = box.getSize(new THREE.Vector3()).y || 1;
  camera.position.set(mid.x + 0.25 * h, mid.y + 0.1 * h, mid.z + h * 3.6); camera.lookAt(mid.x, mid.y - 0.12 * h, mid.z);
}

/** The HUD's portrait: his head and shoulders as he's dressed, in a tiny view of its own: a still picture (Steve
 *  2026-12-20: "just have them static"), drawn again when he's dressed, a few times while his textures come in. */
export class Face {
  private gl: HTMLCanvasElement;
  private renderer: THREE.WebGLRenderer | null = null;
  private scene = new THREE.Scene();
  private camera = new THREE.PerspectiveCamera(24, 1, 0.05, 20);
  private fig: ReturnType<typeof makeFigure> | null = null;
  private left = 0; // redraws left while his textures load
  private last = performance.now(); private acc = 0;

  constructor(out: HTMLCanvasElement) {
    // (A WebGL canvas shown as it is: copying it into a 2D one read it back from the GPU, stalling the game's frame.)
    this.gl = document.createElement('canvas'); this.gl.width = this.gl.height = 128;
    out.replaceWith(this.gl); this.gl.id = out.id;
    try { this.renderer = new THREE.WebGLRenderer({ canvas: this.gl, antialias: true, alpha: true, preserveDrawingBuffer: true }); quickShaders(this.renderer); } catch { return; }
    this.gl.addEventListener('webglcontextrestored', () => { this.left = 2; }); // (drawn again after the phone drops it)
    this.renderer.outputColorSpace = THREE.SRGBColorSpace; this.renderer.toneMapping = THREE.ACESFilmicToneMapping; this.renderer.toneMappingExposure = 1.25;
    this.scene.add(new THREE.HemisphereLight(0xc8d4e8, 0x2a2016, 1.3));
    const key = new THREE.DirectionalLight(0xffd8a8, 2.8); key.position.set(2, 3, 4); this.scene.add(key);
    const rim = new THREE.DirectionalLight(0x8ab0ff, 1.6); rim.position.set(-3, 2.5, -3); this.scene.add(rim);
  }

  /** Dress him (again): a new figure in what he wears and the style he fights in. */
  dressAs(worn: Partial<Record<GearSlot, Item>>, style: Style, key: ModelKey = 'knight', cls?: ClassId, look?: Look) {
    if (!this.renderer) return;
    if (this.fig) { this.scene.remove(this.fig.root); freeFigure(this.fig.root); }
    const f = groom(makeFigure(key), look); dress(f, worn, style, cls);
    f.root.rotation.y = 0.35; this.scene.add(f.root);
    loop(f, f.actions.Idle ? 'Idle' : 'Idle_Combat', 0); f.mixer.update(0.01); f.root.updateMatrixWorld(true);
    this.fig = f;
    frameHead(f, this.camera);
    this.left = PORTRAIT.redraws; this.acc = 1; f.redressed = () => { this.left = 2; };
  }

  /** Called every frame while the game shows; draws only while he's newly dressed. */
  tick() {
    const now = performance.now(), dt = Math.min(0.2, (now - this.last) / 1000); this.last = now;
    if (!this.renderer || !this.fig || this.left <= 0) return;
    this.acc += dt; if (this.acc < PORTRAIT.every) return;
    this.acc = 0; this.left = ready(this.fig) ? Math.min(this.left - 1, 1) : this.left - 1;
    this.renderer.render(this.scene, this.camera);
  }
}

/** The home screen's portraits: every character's head and shoulders as they're dressed, each a still picture on a canvas
 *  of its own, all drawn by one renderer, drawn again while their textures and armour come in. Thrown away with the screen. */
export class Faces {
  private renderer: THREE.WebGLRenderer | null = null;
  private camera = new THREE.PerspectiveCamera(24, 1, 0.05, 20);
  private scene = new THREE.Scene();
  private sitters: { out: CanvasRenderingContext2D; fig: ReturnType<typeof makeFigure>; left: number; framed?: THREE.Matrix4 }[] = []; // (framed: where the camera stands for him, worked out once)
  private timer = 0;

  constructor(size: number) {
    try { this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); quickShaders(this.renderer); } catch { return; }
    this.renderer.setSize(size, size, false);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace; this.renderer.toneMapping = THREE.ACESFilmicToneMapping; this.renderer.toneMappingExposure = 1.25;
    this.scene.add(new THREE.HemisphereLight(0xc8d4e8, 0x2a2016, 1.3));
    const key = new THREE.DirectionalLight(0xffd8a8, 2.8); key.position.set(2, 3, 4); this.scene.add(key);
    const rim = new THREE.DirectionalLight(0x8ab0ff, 1.6); rim.position.set(-3, 2.5, -3); this.scene.add(rim);
    this.timer = window.setInterval(() => this.draw(), PORTRAIT.every * 1000);
  }

  /** One more, drawn on `canvas`. */
  add(canvas: HTMLCanvasElement, worn: Partial<Record<GearSlot, Item>>, style: Style, key: ModelKey, cls: ClassId, look?: Look) {
    const out = canvas.getContext('2d');
    if (!this.renderer || !out) return;
    canvas.width = canvas.height = this.renderer.domElement.width;
    const fig = groom(makeFigure(key), look); dress(fig, worn, style, cls);
    fig.root.rotation.y = 0.35;
    loop(fig, fig.actions.Idle ? 'Idle' : 'Idle_Combat', 0); fig.mixer.update(0.01); fig.root.updateMatrixWorld(true);
    const sitter: (typeof this.sitters)[number] = { out, fig, left: PORTRAIT.redraws };
    fig.redressed = () => { sitter.framed = undefined; sitter.left = Math.max(sitter.left, 2); };
    this.sitters.push(sitter);
  }

  private draw() {
    for (const s of this.sitters) {
      if (s.left <= 0) continue;
      s.left = ready(s.fig) ? Math.min(s.left - 1, 1) : s.left - 1;
      this.scene.add(s.fig.root);
      if (s.framed) s.framed.decompose(this.camera.position, this.camera.quaternion, this.camera.scale);
      else { frameHead(s.fig, this.camera); this.camera.updateMatrix(); s.framed = this.camera.matrix.clone(); }
      this.renderer!.render(this.scene, this.camera);
      this.scene.remove(s.fig.root);
      const { width: w, height: h } = s.out.canvas;
      s.out.clearRect(0, 0, w, h); s.out.drawImage(this.renderer!.domElement, 0, 0, w, h);
    }
  }

  dispose() {
    clearInterval(this.timer);
    for (const s of this.sitters) { s.fig.redressed = undefined; freeFigure(s.fig.root); }
    this.sitters = [];
    this.renderer?.dispose(); this.renderer?.forceContextLoss();
  }
}

/** The still portraits: redrawn every `every` s, at most `redraws` times, while their textures load (then once more). */
const PORTRAIT = { every: 0.25, redraws: 16 };
/** Whether a figure's textures are all in. */
function ready(fig: ReturnType<typeof makeFigure>) {
  let ok = true;
  fig.body.traverse(o => { const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined; const img = m?.map?.image as HTMLImageElement | undefined; if (m?.map && !(img && (img.width || (img as unknown as { complete?: boolean }).complete))) ok = false; });
  return ok;
}

/** Whose heads hang well below the bone they turn on: how far down the picture, and how much closer. */
const LOW_HEADS: Partial<Record<string, [number, number]>> = { rareogresage: [0.2, 1.45], ogremage: [0.2, 1.45] };

/** The target frame's portrait: whatever you've targeted, in a small view of its own (a still, Steve 2026-12-20),
 *  framed on its head. */
export class TargetFace {
  private left = 0; // redraws left while its textures load
  private gl = document.createElement('canvas');
  private renderer: THREE.WebGLRenderer | null = null;
  private scene = new THREE.Scene();
  private camera = new THREE.PerspectiveCamera(22, 1, 0.05, 60);
  private fig: ReturnType<typeof makeFigure> | null = null;
  private key = '';
  private last = performance.now(); private acc = 0;

  constructor(out: HTMLCanvasElement) {
    this.gl.width = this.gl.height = 112;
    out.replaceWith(this.gl); this.gl.id = out.id; // (shown as it is: copying it into a 2D canvas read it back from the GPU, stalling the game's frame)
    try { this.renderer = new THREE.WebGLRenderer({ canvas: this.gl, antialias: true, alpha: true, preserveDrawingBuffer: true }); quickShaders(this.renderer); } catch { return; }
    this.gl.addEventListener('webglcontextrestored', () => { this.left = 2; }); // (drawn again after the phone drops it)
    this.renderer.outputColorSpace = THREE.SRGBColorSpace; this.renderer.toneMapping = THREE.ACESFilmicToneMapping; this.renderer.toneMappingExposure = 1.2;
    this.scene.add(new THREE.HemisphereLight(0xc8d4e8, 0x2a2016, 1.4));
    const key = new THREE.DirectionalLight(0xffd8a8, 2.6); key.position.set(2, 3, 4); this.scene.add(key);
    const rim = new THREE.DirectionalLight(0x8ab0ff, 1.6); rim.position.set(-3, 2.5, -3); this.scene.add(rim);
  }

  /** Show this one (`key` names it; the same key keeps the figure). */
  show(key: string, make: () => ReturnType<typeof makeFigure>, idle: string) {
    if (!this.renderer || key === this.key) return;
    this.key = key;
    if (this.fig) { this.scene.remove(this.fig.root); freeFigure(this.fig.root); }
    const f = make();
    f.root.rotation.y = 0.45; this.scene.add(f.root);
    if (f.actions[idle]) loop(f, idle, 0);
    f.mixer.update(0.3); f.root.updateMatrixWorld(true);
    this.fig = f; this.acc = 1; this.left = PORTRAIT.redraws;
    this.camera.zoom = heroOf(f.key) ? 0.72 : LOW_HEADS[shapeUnder(f.key)]?.[1] ?? 1; this.camera.updateProjectionMatrix(); // (room for a hat)
    if (heroOf(f.key)) { frameHead(f, this.camera); f.redressed = () => { f.root.updateMatrixWorld(true); frameHead(f, this.camera); this.acc = 1; this.left = 2; }; return; } // (somebody on a player's figure, dressed piece by piece)
    // Framed on its head (its head bone), from in front of it and a little above: upright ones their head and shoulders,
    // beasts a little more of them; without a head bone, its top third.
    const box = new THREE.Box3().setFromObject(f.body, true), size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
    let head: THREE.Object3D | null = null;
    f.root.traverse(o => { if (!head && o.name.toLowerCase() === 'head') head = o; });
    const upright = size.y > Math.max(size.x, size.z) * 1.1;
    const span = Math.max(0.5, upright ? size.y * 0.48 : Math.max(size.y * 0.9, Math.min(size.x, size.z) * 0.6));
    const at = head ? (head as THREE.Object3D).getWorldPosition(new THREE.Vector3()).add(new THREE.Vector3(0, span * (0.12 - (LOW_HEADS[shapeUnder(f.key)]?.[0] ?? 0)), 0)) : new THREE.Vector3(mid.x, box.max.y - span * 0.5, mid.z);
    const dist = span / 2 / Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2)), turn = f.root.rotation.y - 0.25;
    this.camera.position.set(at.x + Math.sin(turn) * dist, at.y + dist * 0.18, at.z + Math.cos(turn) * dist);
    this.camera.lookAt(at);
  }

  /** Called every frame while a target is shown: a still picture, drawn when it's new (and while its textures load). */
  tick() {
    const now = performance.now(), dt = Math.min(0.2, (now - this.last) / 1000); this.last = now;
    if (!this.renderer || !this.fig || this.left <= 0) return;
    this.acc += dt; if (this.acc < PORTRAIT.every) return;
    this.acc = 0; this.left = ready(this.fig) ? Math.min(this.left - 1, 1) : this.left - 1;
    this.renderer.render(this.scene, this.camera);
  }
}

/** A building of the city in a small view of its own, turning slowly: for the talents pop-up, so you know which
 *  building to look for. Made when the pop-up
 *  opens and thrown away when it closes (the game is paused then). */
export class BuildingPortrait {
  private renderer: THREE.WebGLRenderer | null = null;
  private scene = new THREE.Scene();
  private camera = new THREE.PerspectiveCamera(30, 1, 0.1, 400);
  private raf = 0;
  private gone = false;

  constructor(canvas: HTMLCanvasElement, b: { kind: string; scale: number; sy?: number }) {
    try { this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true }); quickShaders(this.renderer); } catch { return; }
    const r = this.renderer;
    r.setPixelRatio(Math.min(devicePixelRatio, 2));
    r.outputColorSpace = THREE.SRGBColorSpace;
    r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.1;
    const w = canvas.clientWidth || 200, h = canvas.clientHeight || 150;
    r.setSize(w, h, false);
    this.camera.aspect = w / h; this.camera.updateProjectionMatrix();
    this.scene.add(new THREE.HemisphereLight(0xd8e0f0, 0x3a2a18, 1.4));
    const sun = new THREE.DirectionalLight(0xffe0b8, 2.4); sun.position.set(3, 5, 4); this.scene.add(sun);
    const spin = new THREE.Group(); this.scene.add(spin);
    void propGroup(b.kind).then(src => {
      if (this.gone) return;
      const g = new THREE.Group();
      g.add(src);
      g.scale.set(b.scale, b.scale * (b.sy ?? 1), b.scale);
      // Centred on the spot it turns round, and framed whole from a little above.
      const box = new THREE.Box3().setFromObject(g, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
      g.position.set(-mid.x, -box.min.y, -mid.z);
      spin.add(g);
      const reach = Math.max(size.x, size.z) * 0.62, tall = size.y;
      const fit = Math.max(reach / Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2)) / Math.min(1, this.camera.aspect), tall * 1.1 / Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2)));
      const look = new THREE.Vector3(0, tall * 0.42, 0);
      this.camera.position.set(0, look.y + fit * 0.26, fit * 0.6);
      this.camera.lookAt(look);
    });
    let last = performance.now();
    spin.rotation.y = -0.6;
    const tick = () => {
      if (this.gone || !this.renderer) return;
      const now = performance.now(), dt = Math.min(0.05, (now - last) / 1000); last = now;
      spin.rotation.y += dt * 0.35;
      this.renderer.render(this.scene, this.camera);
      this.raf = requestAnimationFrame(tick);
    };
    tick();
  }

  dispose() {
    this.gone = true;
    cancelAnimationFrame(this.raf);
    this.renderer?.dispose(); this.renderer?.forceContextLoss();
  }
}
