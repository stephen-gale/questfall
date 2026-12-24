// Whole dungeons and rifts: from the city's Meeting Stone or portal through to the guardian and home. (Z: these places, `all` of them, or `stone`, `raids` or `far`: each by one class, the classes in
// turn, at the first rift number that holds it unless TIERS says; a Meeting Stone dungeon at its own level, or 60 with LV=60.)
import { Play, bestFor, character, styleFor, zone, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { riftAt, stoneAt } from '../../src/engine/sim';
import { hardOf, placesAt, STONE } from '../../src/engine/rifts';
import { isRaid, isRift } from '../../src/engine/maps';
import { ZONE_LEVEL, RIFT } from '../../src/engine/tuning';
import { ZONES, type WildKind } from '../../src/engine/world';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/rift.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], T = E.TIERS ? E.TIERS.split(',').map(Number) : E.Z ? [-1] : [1, 5, 10], N = +(E.N ?? 3), HOW = E.HOW ?? '', PICK: Record<string, (k: WildKind) => boolean> = { all: isRift, stone: k => STONE.includes(k), raids: isRaid, far: k => isRift(k) && !isRaid(k) && !STONE.includes(k) }, ZN = E.Z && PICK[E.Z] ? ZONES.filter(PICK[E.Z]) : E.Z?.split(',') as WildKind[] | undefined;
const first = (k: WildKind) => STONE.includes(k) ? 0 : Array.from({ length: RIFT.tiers }, (_, i) => i + 1).find(t => placesAt(t).includes(k))!;
let n = 0;
for (let r = 0; r < N; r++) for (const c of CL) for (const ask of T) for (let z = 0; z < (ZN?.length ?? 1); z++) {
  if (ZN && CL[(z + r) % CL.length] !== c || n++ % of !== part) continue;
  const k = ZN?.[z], tier = ask < 0 ? first(k!) : ask, lv = tier || !k ? 60 : +(E.LV ?? ZONE_LEVEL[k]), how = HOW || (lv < 60 ? 'blue' : bestFor(hardOf(tier, k ?? 'town', 60))), style = styleFor(c, lv, r), s = character(c, lv, style, 900 + r * 17 + CLASSES.indexOf(c), 'town', how), row: any = { c, tier, lv, how, style, r, ...(k ? { k } : {}) };
  const P = new Play(s); s.player.pos = { ...(tier ? riftAt(s) : stoneAt(s))! };
  try {
    P.do({ rift: { tier, ...(k ? { zone: k } : {}) } }); if (!P.s.rift?.on) throw new Error('rift did not open');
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
