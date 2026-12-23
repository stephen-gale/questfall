// How the later skills (engine/skills.ts) look and sound: what falls out of the sky, the ground they leave burning,
// the totems, and the flash as each lands, each in its own colour (its button's, ARCHER_GLYPH). What falls is one pair
// of instanced meshes for all of them and each patch of ground one disc and a rim, so a pack under a storm stays cheap.
import * as THREE from 'three';
import { BONUSES } from '../engine/sets';
import { SKILLS, SKILL_FALL, type Skill, type SkillId } from '../engine/skills';
import type { GameEvent, State } from '../engine/types';
import { buzz, sfx, type Missile } from './audio';
import type { Fx } from './fx';
import { burnMat, tint } from './glow';
import { ARCHER_GLYPH } from './layout';
import { propGroup } from './world';

/** What falls for each: how many to a cast (or a storm's tick), how wide and long each is, and `one` for a single great one on the spot. */
const SKY: Partial<Record<SkillId, { n: number; wide: number; long: number; one?: number; colour?: number; core?: number }>> = {
  volley: { n: 9, wide: 0.18, long: 0.5, colour: 0xe8d8a0, core: 0xfff4d0 },
  blizzard: { n: 8, wide: 0.42, long: 0.55, colour: 0x80d0ff, core: 0xf0fcff },
  flamestrike: { n: 7, wide: 0.8, long: 0.9, core: 0xffd070 },
  meteor: { n: 3, wide: 0.6, long: 0.7, one: 3.2, core: 0xffc060 },
  mindsear: { n: 6, wide: 0.45, long: 0.8, core: 0xf0d8ff },
  inferno: { n: 3, wide: 0.6, long: 0.7, one: 2.8, colour: 0x60e030, core: 0xe0ffa0 },
};
/** What each sounds like as it's cast, where it isn't a bow, a bolt or a blow (those have their own already), or lands. */
const CASTS: Partial<Record<SkillId, Missile>> = {
  volley: 'bow', bestialwrath: 'shadow', blizzard: 'frostbolt', flamestrike: 'fireBlast', meteor: 'pyroblast', mindsear: 'shadow', inferno: 'pyroblast', presence: 'missiles', manashield: 'arcaneBolt',
  windfury: 'lightning', curseofagony: 'shadow', drainlife: 'shadow', powerinfusion: 'holy', magmatotem: 'fireBlast', healingstream: 'waterbolt',
};
const LANDS: Partial<Record<SkillId, 'blast' | 'thunderclap' | 'holy' | 'whirl' | Missile>> = {
  whirlwind: 'whirl', heroicleap: 'thunderclap', intimidatingshout: 'hex', explosiveshot: 'fireBlast', coneofcold: 'frostbolt', flamestrike: 'fireBlast', meteor: 'thunderclap', inferno: 'thunderclap',
  flashheal: 'holy', halo: 'holy', seedofcorruption: 'shadow', thunderstorm: 'lightning', healingwave: 'waterbolt', earthquake: 'thunderclap',
  flashoflight: 'holy', divinestorm: 'whirl', avengersshield: 'hammer', avengingwrath: 'holy', thrash: 'whirl', killingspree: 'whirl', frenziedregeneration: 'moonfire', savageroar: 'hex',
};
const TOTEMS: readonly string[] = ['magmatotem', 'healingstream'];
const look = (id: SkillId) => SKILLS[id] as Skill;
/** A skill's colour, by its button's. */
export const skillColour = (id: string): number => parseInt((ARCHER_GLYPH[id as SkillId]?.[0] ?? '#ffe0a0').slice(1), 16);

const FALLS = { most: 40, from: new THREE.Vector3(-3.2, 11, -2.4) };
const v = new THREE.Vector3(), UP = new THREE.Vector3(0, 0.9, 0);

interface Patch { group: THREE.Group; burn: THREE.ShaderMaterial; at: THREE.Vector3; r: number; colour: number; seen: boolean }

export class SkillFx {
  private core: THREE.InstancedMesh; private tail: THREE.InstancedMesh;
  private falls: { x: number; z: number; t: number; wide: number; long: number; colour: number; core: number }[] = [];
  private patches = new Map<number, Patch>();
  private m4 = new THREE.Matrix4(); private p = new THREE.Vector3(); private s = new THREE.Vector3(); private c = new THREE.Color();
  private q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), FALLS.from.clone().normalize());
  private patchGeo = (() => { const g = new THREE.PlaneGeometry(2, 2, 8, 8); g.rotateX(-Math.PI / 2); g.computeBoundingSphere(); g.boundingSphere!.radius += 10; return g; })(); // (cut up small, to lie on the hills)

  constructor(private scene: THREE.Scene, private fx: Fx) {
    const flame = new THREE.ConeGeometry(0.5, 3.4, 8, 3, true); flame.translate(0, 1.6, 0); // (its point trailing up the way it came)
    const at = flame.attributes.position, shade = new Float32Array(at.count * 4);
    for (let k = 0; k < at.count; k++) shade.set([1, 1, 1, 0.9 * (1 - (at.getY(k) + 0.1) / 3.4)], k * 4);
    flame.setAttribute('color', new THREE.BufferAttribute(shade, 4));
    this.core = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.4, 1), new THREE.MeshBasicMaterial(), FALLS.most);
    this.tail = new THREE.InstancedMesh(flame, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide }), FALLS.most);
    for (const m of [this.core, this.tail]) {
      m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(FALLS.most * 3), 3);
      m.count = 0; m.frustumCulled = false; scene.add(m);
    }
  }

  /** What a skill drops, scattered within `radius` m of `at`, landing over `over` s. */
  private drop(id: SkillId, at: { x: number; z: number }, radius: number, over: number, one = true) {
    const k = SKY[id]; if (!k) return;
    const colour = k.colour ?? skillColour(id), core = k.core ?? 0xffffff;
    if (k.one && one) this.falls.push({ x: at.x, z: at.z, t: SKILL_FALL, wide: k.one, long: k.one * 0.7, colour, core });
    for (let n = 0; n < k.n && this.falls.length < FALLS.most; n++) {
      const a = Math.random() * Math.PI * 2, r = radius * Math.sqrt(Math.random());
      this.falls.push({ x: at.x + Math.sin(a) * r, z: at.z + Math.cos(a) * r, t: SKILL_FALL + over * n / k.n, wide: k.wide, long: k.long, colour, core });
    }
  }

  /** Light rising off someone: a heal, or a blow readied. */
  private rise(at: { x: number; z: number }, colour: number, n = 14) {
    for (let k = 0; k < n; k++) {
      const a = Math.random() * Math.PI * 2;
      this.fx.sparksAt(v.set(at.x + Math.sin(a) * 0.6, 0.2 + Math.random() * 1.2, at.z + Math.cos(a) * 0.6), UP, 1, colour);
    }
  }

  event(e: GameEvent, me: { x: number; z: number }) {
    switch (e.type) {
      case 'ability': { const m = CASTS[e.id as SkillId]; if (m) sfx.cast(m); break; }
      case 'falling':
        this.fx.ring(v.set(e.pos.x, 0, e.pos.z), e.radius * 0.45, skillColour(e.id), SKILL_FALL, 0.12, 0.6);
        this.drop(e.id, e.pos, e.radius, 0.25);
        break;
      case 'ground': {
        const colour = skillColour(e.id), k = SKILLS[e.id as SkillId] as Skill | undefined;
        if (k?.ground?.follow) { // (Bladestorm, Berserk: round and round him)
          const a = Math.random() * Math.PI * 2;
          for (const turn of [0, Math.PI]) this.fx.slash(v.set(me.x, 0, me.z), a + turn, 2.6, e.radius * 0.8, colour, (Math.random() - 0.5) * 0.3);
          sfx.whirlwind(0); buzz(8);
        } else if (e.id === 'earthquake') {
          this.fx.kick(0.25); buzz(12); this.fx.scorch(e.pos.x + (Math.random() - 0.5) * e.radius, e.pos.z + (Math.random() - 0.5) * e.radius, e.radius * 0.5, colour);
          for (let n = 0; n < 7; n++) { const a = Math.random() * 6.28, r = e.radius * Math.sqrt(Math.random()); this.fx.sparksAt(v.set(e.pos.x + Math.sin(a) * r, 0.2, e.pos.z + Math.cos(a) * r), UP, 3, colour); }
        } else if (TOTEMS.includes(e.id)) this.fx.ring(v.set(e.pos.x, 0, e.pos.z), e.radius * 0.42, colour, 0.5, 0.14, 0.7);
        else this.drop(e.id as SkillId, e.pos, e.radius, 0.5, false);
        break;
      }
      case 'setBonus': // (the class set's part in a skill: sets.ts)
        this.fx.ring(v.set(e.pos.x, 0, e.pos.z), e.radius * 0.42, e.colour, 0.5, 0.3);
        if (e.radius < 2) { this.rise(me, 0x90ff80); break; }
        for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, x = Math.sin(a) * e.radius * 0.8, z = Math.cos(a) * e.radius * 0.8; if (e.pull) { if (k % 2) this.fx.streak(new THREE.Vector3(e.pos.x + x, 0.8, e.pos.z + z), new THREE.Vector3(e.pos.x + x * 0.2, 0.8, e.pos.z + z * 0.2), e.colour); } else this.fx.sparksAt(v.set(e.pos.x + x, 0.4, e.pos.z + z), UP, 2, e.colour); }
        this.fx.embers(e.pos.x, e.pos.z, e.radius * 0.8, 10, e.colour); this.fx.kick(0.3); buzz(22);
        break;
      case 'jump': this.fx.streak(v.set(e.from.x, 1, e.from.z), new THREE.Vector3(e.to.x, 1, e.to.z), 0x90ff50); break;
      case 'skill': {
        const k = look(e.id), colour = skillColour(e.id), big = (k.damage ?? 0) >= 2 || e.id === 'heroicleap', sound = LANDS[e.id];
        if (sound === 'blast') sfx.blast(); else if (sound === 'thunderclap') sfx.thunderclap(); else if (sound === 'holy') sfx.holy(); else if (sound === 'whirl') sfx.whirlwind(0); else if (sound) sfx.land(sound);
        if (e.to) { // (from one to the next)
          let from = new THREE.Vector3(me.x, 1.1, me.z);
          for (const o of e.to) {
            const to = new THREE.Vector3(o.x, 1.1, o.z);
            if (e.id === 'killingspree') this.fx.slash(to, Math.random() * 6.28, 2.4, 1.6, colour, (Math.random() - 0.5) * 1.2);
            this.fx.streak(from, to, colour); from = to;
          }
          this.fx.kick(0.3); buzz(25);
        } else if (e.radius && !k.ground) {
          if (k.fall || !k.damage || k.move || k.aim === 'target') this.fx.ring(v.set(e.pos.x, 0, e.pos.z), e.radius * 0.42, colour, 0.45, 0.35);
          else for (const turn of [0, 2.1, 4.2]) this.fx.slash(v.set(e.pos.x, 0, e.pos.z), turn + Math.random(), 2.4, e.radius * 0.85, colour);
          this.fx.sparksAt(v.set(e.pos.x, 0.5, e.pos.z), UP, big ? 26 : 16, colour);
          if (big || k.fall || e.id === 'explosiveshot') this.fx.scorch(e.pos.x, e.pos.z, e.radius * 0.8, colour); else this.fx.embers(e.pos.x, e.pos.z, e.radius * 0.8, 10, colour);
          this.fx.kick(big ? 0.6 : 0.3); buzz(big ? 40 : 22);
        } else if (k.damage || k.dot || k.stun) {
          this.fx.ring(v.set(e.pos.x, 0, e.pos.z), big ? 1.6 : 1, colour, 0.35, big ? 0.24 : 0.14);
          this.fx.sparksAt(v.set(e.pos.x, 1.1, e.pos.z), UP, big ? 18 : 8, colour);
          if (big) { this.fx.kick(0.3); buzz(20); this.fx.scorch(e.pos.x, e.pos.z, 1.7, colour); }
        }
        if (k.heal && !k.ground) this.rise(me, 0x90ff80);
        if (k.next || k.petNext) { this.rise(me, colour, 18); this.fx.ring(v.set(me.x, 0, me.z), 1.3, colour, 0.5, 0.2); buzz(15); }
        break;
      }
    }
  }

  private patch(id: string, radius: number, colour = skillColour(id)): Patch {
    const group = new THREE.Group(), burn = burnMat(), o = new THREE.Mesh(this.patchGeo, burn);
    tint(burn, colour); burn.uniforms.a.value = 0; o.position.y = 0.05; o.scale.setScalar(radius); o.renderOrder = 1; group.add(o);
    if (TOTEMS.includes(id)) void propGroup('lm_totem').then(m => { m.scale.setScalar(0.42); group.add(m); });
    this.scene.add(group);
    return { group, burn, at: group.position, r: radius, colour, seen: true };
  }

  /** The light its burning ground and what's falling throw round them, this frame. */
  *lights() {
    for (const o of this.patches.values()) yield { x: o.at.x, z: o.at.z, r: o.r * 1.9, colour: o.colour };
    for (const o of this.falls) if (o.wide > 2) yield { x: o.x, z: o.z, r: 9, colour: o.colour };
  }

  update(s: State, dt: number) {
    // The ground each leaves, till its last tick (what goes about with you has none: its blades show it).
    for (const o of this.patches.values()) o.seen = false;
    for (const g of s.grounds ?? []) {
      if (g.land || g.follow || g.set) continue;
      let o = this.patches.get(g.key);
      if (!o) this.patches.set(g.key, o = this.patch(g.id, g.radius, BONUSES.flatMap(b => b[s.cls]).find(b => b.skill === g.id && b.ground)?.colour));
      o.seen = true; o.at.set(g.pos.x, 0, g.pos.z);
      const a = o.burn.uniforms.a; a.value += ((TOTEMS.includes(g.id) ? 0.4 : 0.9) - a.value) * Math.min(1, dt * 8);
      if (Math.random() < dt * 9) this.fx.embers(g.pos.x, g.pos.z, g.radius * 0.9, 1, o.colour);
    }
    for (const [key, o] of this.patches) {
      o.burn.uniforms.t.value += dt;
      if (!o.seen && (o.burn.uniforms.a.value -= dt * 1.6) <= 0) { this.scene.remove(o.group); o.burn.dispose(); this.patches.delete(key); }
    }
    let n = 0;
    if (this.falls.length) this.falls = this.falls.filter(o => {
      if ((o.t -= dt) <= 0) { this.fx.sparksAt(v.set(o.x, 0.3, o.z), UP, o.wide > 2 ? 30 : 4, o.colour); return false; }
      if (o.t > SKILL_FALL || n >= FALLS.most) return true;
      this.p.copy(FALLS.from).multiplyScalar(o.t / SKILL_FALL); this.p.x += o.x; this.p.y += 0.4; this.p.z += o.z;
      this.m4.compose(this.p, this.q, this.s.set(o.wide, o.long, o.wide));
      this.core.setMatrixAt(n, this.m4); this.core.setColorAt(n, this.c.setHex(o.core));
      this.tail.setMatrixAt(n, this.m4); this.tail.setColorAt(n++, this.c.setHex(o.colour));
      return true;
    });
    for (const m of [this.core, this.tail]) { m.visible = n > 0; m.count = n; if (n) { m.instanceMatrix.needsUpdate = true; m.instanceColor!.needsUpdate = true; } }
  }
}
