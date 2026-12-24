// Whole rifts: from the city's portal through a dungeon to its guardian and home. (Z: these dungeons, `all` of them, each by one class, the classes in turn.)
import { Play, bestFor, character, styleFor, zone, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { riftAt } from '../../src/engine/sim';
import { riftSpot } from '../../src/engine/rifts';
import { isRift } from '../../src/engine/maps';
import { ZONES, zoneSeed } from '../../src/engine/world';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/rift.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], T = (E.TIERS ?? '1,5,10').split(',').map(Number), N = +(E.N ?? 3), HOW = E.HOW ?? '', ZN = E.Z === 'all' ? ZONES.filter(isRift) as string[] : E.Z?.split(',');
let n = 0;
for (let r = 0; r < N; r++) for (const c of CL) for (const tier of T) for (let z = 0; z < (ZN?.length ?? 1); z++) {
  if (ZN && CL[(z + r) % CL.length] !== c || n++ % of !== part) continue;
  const how = HOW || bestFor(tier), style = styleFor(c, 60, r), s = character(c, 60, style, 900 + r * 17 + CLASSES.indexOf(c), 'town', how), row: any = { c, tier, how, style, r };
  const P = new Play(s); s.player.pos = { ...riftAt(s)! };
  try {
    P.do({ rift: tier }); if (!P.s.rift?.on) throw new Error('rift did not open');
    if (ZN) { // (a dungeon asked for: that one in place of the one drawn)
      const k = ZN[z] as any; Object.assign(row, { k }); P.s.worldSeed = zoneSeed(P.s.townSeed, 'town'); const sp = riftSpot(zone(zoneSeed(P.s.townSeed, k)), 7 + r); P.s.rift = { tier, zone: k, fill: 0, at: sp.at, face: sp.face };
      P.s.player.pos = { ...riftAt(P.s)! }; P.do({ rift: 'in' }); if (!P.s.rift?.on) throw new Error('rift did not open');
    }
    const t = P.ticks; row.k = P.s.rift.zone;
    // The bar, by the arrow; then the guardian, four falls at most.
    const full = P.play(+(E.MAX ?? 1500), () => !P.s.rift?.on || P.s.boss !== null, undefined, e => true);
    Object.assign(row, { bar: Math.round((P.ticks - t) * TICK), barDeaths: P.deaths, fill: Math.round(P.s.rift?.fill ?? 0) });
    if (!full) P.note('bar never filled', P.s.rift?.zone ?? '');
    if (P.s.boss !== null && P.s.rift?.on) {
      const id = P.s.boss, tb = P.ticks, db = P.deaths; let lowest = 1; row.guardian = P.s.enemies.find(e => e.id === id)?.type;
      P.play(600, () => { const e = P.s.enemies.find(e => e.id === id); if (e) lowest = Math.min(lowest, e.hp / e.maxHp); return !!P.s.rift?.home || P.deaths > db + 3; }, undefined, e => true);
      row.first = P.deaths === db && !!P.s.rift?.home; row.boss = { boss: row.guardian, t: Math.round((P.ticks - tb) * TICK), deaths: P.deaths - db, won: !!P.s.rift?.home, left: +lowest.toFixed(2) };
    }
    if (P.s.rift?.home) { P.play(60, () => !P.foe()); const h = P.s.rift?.home; if (h) for (let i = 0; i < 6 / TICK && D(P.s.player.pos, h) < 4; i++) P.do({ move: { x: 1, z: 0 } }); P.play(60, () => zone(P.s.worldSeed).kind === 'town', () => P.s.rift?.home ?? null); if (zone(P.s.worldSeed).kind !== 'town') P.note('portal home did not take'); }
    row.t = Math.round((P.ticks - t) * TICK);
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 600); }
  Object.assign(row, { deaths: P.deaths, notes: P.notes.filter(x => !x.what.startsWith('=')), killers: P.killers, casts: P.casts });
  appendFileSync(out, JSON.stringify(row) + '\n');
}
