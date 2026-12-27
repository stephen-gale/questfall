// Nothing set down in the world may float over it, sink into it or be cut off by it (2026-12-26: chests, quest things and the light on bodies did all three on hills for a week, and every check looked at
// level ground). The rule (terrain.ts): each material lifts what it draws by the ground's height in its shader, so whatever stands in the scene stands at y 0, and only a point worked out
// for the screen, the camera or a mesh with its hills baked in asks `heightAt`. The pictures that go with this: scripts/playtest/things.cjs.
import * as THREE from 'three';
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { seedFor } from '../engine/sides';
import type { State } from '../engine/types';
import { zone, zoneSeed } from '../engine/world';
import { chestSpots } from '../engine/chests';

const files = import.meta.glob<string>(['./*.ts', '!./*.test.ts', '../main.ts'], { query: '?raw', import: 'default', eager: true });
const lines = Object.entries(files).flatMap(([f, src]) => src.split('\n').map((text, n) => ({ at: `${f.replace('./', '')}:${n + 1}`, text })));

describe('everything stands on the ground', () => {
  it('leaves the hills to the shader', () => {
    const placed = lines.filter(l => /heightAt\(/.test(l.text) && /(?<!camera\.)position\.set\(|\.setY\(|new THREE\.Vector3\(|\bat\(/.test(l.text) && !/\.project\(/.test(l.text)
      && !/^(terrain|world|footings|fires|cull)\.ts/.test(l.at)); // (world and footings bake the hills into their floors; fires' shader takes a height)
    expect(placed.map(l => l.at), 'the hill is added twice: stand it at y 0').toEqual([]);
  });

  it('lifts what has a shader of its own', () => {
    const level = /^(sky|halls|fires|living|gfx|terrain|world|charStage)\.ts/; // (the sky; the character screen's own level stage; dungeon floors, always level; and those that lift by hand)
    expect(lines.filter(l => /gl_Position = projectionMatrix \* modelViewMatrix/.test(l.text) && !level.test(l.at)).map(l => l.at), 'use LIFTED (glow.ts)').toEqual([]);
  });

  it('cuts what lies flat finely enough to bend to a hill', () => {
    const fans = lines.filter(l => !/charStage|gfx\.ts/.test(l.at)).flatMap(l => [...l.text.matchAll(/new THREE\.(?:Circle|Ring)Geometry\(([^)]*)\)/g)].map(m => ({ at: l.at, r: Math.max(...m[1].split(',').slice(0, 2).map(Number).filter(v => v < 8)), src: m[1] })));
    expect(fans.filter(o => !(o.r <= 1)).map(o => `${o.at} (${o.src})`), 'use flatDisc (gfx.ts)').toEqual([]);
  });

  it('stands you down in the water, and only there', async () => { // (Steve 2026-12-27: nobody walks on it)
    const { heightAt, floorAt, prepareTerrain, sunk, WADE, withTerrain } = await import('./terrain');
    const seed = zoneSeed(seedFor(4242, 'alliance'), 'plains'), d = zone(seed).dungeons[0], wet = (x: number, z: number) => d.water.has(`${x},${z}`) || d.deep.has(`${x},${z}`);
    prepareTerrain(seed, zone(seed));
    withTerrain(seed, () => {
      let mid = 0;
      for (const k of d.open) {
        const [cx, cz] = k.split(',').map(Number), x = (cx + 0.5) * 4, z = (cz + 0.5) * 4;
        if (!wet(cx, cz)) { expect(sunk(x, z, 1.9)).toBe(0); expect(floorAt(x, z)).toBe(heightAt(x, z)); } else if (sunk(x, z, 1.9) > WADE.deep * 0.9) mid++;
      }
      expect(mid).toBeGreaterThan(d.water.size * 0.8);
    });
  });

  beforeAll(() => { // (enough of a page for the glows' little painted textures)
    const g = new Proxy({}, { get: () => () => ({ addColorStop() {} }), set: () => true });
    vi.stubGlobal('document', { createElement: () => ({ getContext: () => g, style: {} }) });
  });
  it('stands chests and quest things at the foot of the hill\'s own lift', async () => {
    const { Chests } = await import('./chests'), { QuestThings } = await import('./questThings'), { heightAt, prepareTerrain, withTerrain } = await import('./terrain');
    const seed = zoneSeed(seedFor(4242, 'alliance'), 'westfall'), spots = chestSpots(seed), glow = new THREE.Texture();
    prepareTerrain(seed, zone(seed));
    withTerrain(seed, () => {
      expect(Math.max(...spots.map(p => Math.abs(heightAt(p.x, p.z))))).toBeGreaterThan(1); // (some are on hills, or this proves nothing)
      spots.forEach((_, at) => {
        const c = new Chests(new THREE.Scene(), glow); c.sync({ worldSeed: seed, chests: { westfall: { at } } } as unknown as State, 0, 0);
        expect(c.group.children[0].position.y).toBe(0);
      });
      const t = new QuestThings(new THREE.Scene(), glow);
      t.sync({ worldSeed: seed, nodes: { seed, list: spots.map((pos, id) => ({ id, quest: 'holywater', pos, done: false })) } } as unknown as State, 0);
      expect(t.group.children).toHaveLength(spots.length);
      for (const o of t.group.children) expect(o.position.y).toBe(0);
    });
  });
});
