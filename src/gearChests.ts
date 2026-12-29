// The picture of a chest piece. WoW shows it empty and square on, from its shoulders to its waist, dark at the neck and the armholes (Steve 2026-12-29:
// "check other slots how they do theirs too"); the models' is a barrel with the wearer's neck left in it and no shoulders, those being part of the arms. So the
// neck is taken out, and shoulders made here in the piece's own colours. For gearShots.ts; not part of the game's build.
import * as THREE from 'three';
import { css, type RGB, type Stuff, type Worn } from './gearTrousers';
import { corners, still, twoOf, tailored } from './gearBoots';

/** The chest, and the square of it to picture: its middle and half its width. */
export function chest(worn: Worn[], stuff: Stuff, inks: { set: RGB[]; leg: RGB[] }, rnd: () => number): { chest: THREE.Group; at: THREE.Vector3; half: number } {
  const out = new THREE.Group(), all = worn.flatMap(w => corners(still(w, () => false))), body = worn.filter(w => w.bare).flatMap(w => corners(still(w, () => false))), b = new THREE.Box3().setFromPoints(body.length ? body : all), tall = b.max.y - b.min.y;
  const ring = new THREE.Box3().setFromPoints((body.length ? body : all).filter(p => p.y > b.min.y + tall * 0.5 && p.y < b.min.y + tall * 0.85)), X = (ring.max.x - ring.min.x) / 2, Z = (ring.max.z - ring.min.z) / 2, x0 = (ring.min.x + ring.max.x) / 2, z0 = (ring.min.z + ring.max.z) / 2;
  const inside = (p: THREE.Vector3, k: number) => ((p.x - x0) / X) ** 2 + ((p.z - z0) / Z) ** 2 < k * k;
  // (the collar: the highest thing round the neck, where the neck itself isn't)
  const rim = Math.max(...all.filter(p => !inside(p, 0.72) && inside(p, 1.15)).map(p => p.y)), neck = rim - X * 0.16;
  const cut = tailored(worn); // (whole by itself: the plain clothes under it, a mage's belt and pouches, are left out)
  for (const w of worn) { if (cut && w.bare) continue; const m = still(w, (...c) => c.every(p => inside(p, 0.74) && p.y > neck - X * 0.5)); if (m) out.add(m); }
  const well = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ color: 0x0b0806 })); well.scale.set(X * 0.8, Z * 0.8, 1); well.rotation.x = -Math.PI / 2; well.position.set(x0, neck - X * 0.1, z0); out.add(well);
  const { main, trim } = twoOf(cut ? { set: inks.set, leg: [] } : inks), c = Object.assign(document.createElement('canvas'), { width: 256, height: 256 }), g = c.getContext('2d')!, metal = stuff === 'plate' && !cut;
  const f = g.createLinearGradient(0, 0, 256, 0); for (const [at, k] of metal ? [[0, 1.1], [0.3, 1.45], [0.5, 0.8], [0.75, 1.3], [1, 1.1]] : [[0, 1], [0.5, 0.9], [1, 1]]) f.addColorStop(at, css(main, cut ? k * 0.95 : k)); g.fillStyle = f; g.fillRect(0, 0, 256, 256);
  if (stuff === 'mail' && !cut) for (let r = 0, y = 0; y < 270; y += 13, r++) for (let x = r % 2 * 8; x < 260; x += 16) { g.lineWidth = 3.5; g.strokeStyle = css(main, 0.4); g.beginPath(); g.arc(x, y, 8, 0.1, 3); g.stroke(); g.lineWidth = 2; g.strokeStyle = css(main, 1.45); g.beginPath(); g.arc(x, y - 2, 7.5, 0.5, 2.6); g.stroke(); }
  for (let k = 0; k < 170; k++) { const x = rnd() * 256, y = rnd() * 256; g.lineWidth = 1 + rnd() * 5; g.strokeStyle = rnd() < 0.5 ? 'rgb(255 255 255 / 0.08)' : 'rgb(0 0 0 / 0.1)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rnd() - 0.5) * 16, y + 8 + rnd() * 34); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const skin = new THREE.MeshLambertMaterial({ map: t, side: THREE.DoubleSide }), edge = new THREE.MeshLambertMaterial({ color: new THREE.Color(...(cut ? main.map(v => v * 0.5) : trim).map(v => v / 255) as RGB).convertSRGBToLinear() }), dark = new THREE.MeshBasicMaterial({ color: 0x0b0806 });
  if (stuff !== 'plate') { const hem = new THREE.Mesh(new THREE.TorusGeometry(1, 0.075, 10, 48), edge); hem.rotation.x = Math.PI / 2; hem.scale.set(X * 0.76, Z * 0.76, X * 0.8); hem.position.set(x0, neck - X * 0.04, z0); out.add(hem); } // (the neck's hem; armour has a collar of its own)
  const open = 0.95; // (rad: how wide the armhole is)
  for (const s of [-1, 1]) {
    const arm = new THREE.Group(), cap = new THREE.Mesh(new THREE.SphereGeometry(1, 36, 24, 0, Math.PI * 2, open, Math.PI - open), skin); arm.add(cap);
    const hem = new THREE.Mesh(new THREE.TorusGeometry(Math.sin(open), 0.075, 10, 40), edge); hem.rotation.x = Math.PI / 2; hem.position.y = Math.cos(open); arm.add(hem);
    const hole = new THREE.Mesh(new THREE.CircleGeometry(Math.sin(open), 36), dark); hole.rotation.x = -Math.PI / 2; hole.position.y = Math.cos(open) - 0.03; arm.add(hole);
    arm.scale.set(X * 0.52, X * 0.66, Z * 0.66); const lean = new THREE.Group(); lean.add(arm); lean.rotation.z = -s * 1.75; lean.position.set(x0 + s * X * 0.92, rim - X * 0.68, z0); out.add(lean);
  }
  const half = X * 1.5, foot = cut ? Math.min(...worn.filter(w => !w.bare).flatMap(w => corners(still(w, () => false))).map(p => p.y)) : -Infinity; return { chest: out, at: new THREE.Vector3(x0, Math.max(rim - half * 0.86, (rim + foot) / 2), z0), half }; // (a short one stands in the middle)
}
