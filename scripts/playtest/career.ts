// The whole road of dungeons and raids from level 60, in only what it gives: a character in the greens it levelled in (HOW=blue: Tier 0) takes each place in turn, wears whatever's
// better, trades its tokens, and goes on as soon as a place is beaten; after a boss it can't beat (four falls) it goes back to the last place it beat without a fall (or, failing there, the one before), then
// tries again. How many runs and minutes each place and set takes, and where a class sticks. CL= classes, SEED=, MAX= seconds for each class, FROM= a step, OUT=.
import { Play, character, styleFor, wornFor, tal, D, TICK } from './lib';
import { newGame, setStyle, stoneAt } from '../../src/engine/sim';
import { mods } from '../../src/engine/talents';
import { zoneSeed } from '../../src/engine/world';
import { CLASSES, SETS, setTier, setOf, hasSet, type ClassId } from '../../src/engine/loot';
import { RIFT_LOOT } from '../../src/engine/tuning';
import { ROAD } from '../../src/engine/rifts';
import { parseProfile, buildOf, compare, equip, worth, addItem, sellJunk } from '../../src/ui/profile';
import { appendFileSync } from 'fs';
const E = process.env, out = E.OUT ?? '/tmp/career.jsonl', MAX = +(E.MAX ?? 3000) * 1000, ORDERED = ROAD.filter(st => st.set !== null);
void character;
for (const cls of (E.CL ?? CLASSES.join()).split(',') as ClassId[]) {
  const style = E.STYLE ?? styleFor(cls, 60, 0) ?? 'two', t0 = Date.now(), kinds = style === 'two' ? ['one', 'shield'] : ['two'];
  const pr: any = { ...parseProfile(null), cls, level: 60, style, talents: tal(cls, 60), trained: undefined, worn: wornFor(cls, 60, style, E.HOW ?? 'green'), bag: [], bags: 4, gold: 0, nextItem: 1e6, recent: { rifts: ROAD.filter(st => st.set === null).map(st => st.id) } };
  if (cls === 'archer') pr.pet = 'wolf';
  let n = 0, mins = 0;
  const run = (id: string) => {
    const s = newGame(900 + n * 13 + 1000 * +(E.SEED ?? 1), zoneSeed(7, 'town'), { ...buildOf(pr), level: 60, xp: 0, opened: true } as any); s.opened = true; setStyle(s, style as any); s.player.hp = s.player.maxHp = mods(s).maxHp; s.player.pos = { ...stoneAt(s)! };
    const P = new Play(s), got: string[] = [], orig = P.do.bind(P); (P as any).do = (i: any) => { const ev = orig(i) as any[]; for (const e of ev) if (e.type === 'pickup' && e.item.kind !== 'junk') { got.push(e.item); } return ev; };
    P.do({ rift: { id, reset: true } }); if (!P.s.rift?.on) throw new Error(`${id} did not open`);
    P.play(1500, () => !P.s.rift?.on || P.s.boss !== null, undefined, () => true); const falls = P.deaths;
    P.play(1500, () => !!P.s.rift?.home || P.deaths > falls + 3, undefined, () => true); const won = !!P.s.rift?.home;
    const near = () => P.s.loot.filter(l => l.item.kind !== 'junk' && D(l.pos, P.s.player.pos) < 40).sort((a, b) => D(a.pos, P.s.player.pos) - D(b.pos, P.s.player.pos))[0];
    if (won) { P.play(60, () => !P.foe()); P.wait(3); for (let k = 0; k < 30 / TICK && near() && P.s.rift; k++) P.toward(near()!.pos, k, { loot: k % 30 === 0 }); if (near()) P.note('left on the ground', P.s.loot.map(l => `${l.item.name} ${D(l.pos, P.s.player.pos).toFixed(1)} m off, lie ${l.lie}`).join()); }
    // What came, on if it's better; the rest sold; tokens for the missing piece worth most.
    pr.recent = P.s.recent; let up = 0;
    const wear = () => { for (let again = true; again;) { again = false; for (const it of pr.bag) if (!kinds.includes(it.kind) && compare(pr, it) === 'up') { equip(pr, it.id); up++; again = true; break; } } };
    for (const it of got as any[]) { if (kinds.includes(it.kind)) continue; if (addItem(pr, it) === 'lost') P.note('no room in the bag'); wear(); } sellJunk(pr); pr.bag = pr.bag.filter((i: any) => compare(pr, i) === 'up');
    const bought: string[] = [];
    for (let set = 12; set >= 0; set--) while ((pr.recent.tokens?.[set] ?? 0) >= RIFT_LOOT.price && hasSet(cls, set as 0)) {
      const want = Object.keys(SETS[set][cls].pieces).filter(k => !kinds.includes(k) && !Object.values(pr.worn).some((w: any) => w && w.kind === k && setOf(w) === cls && setTier(w)! >= set)); if (!want.length) break;
      const w = newGame(5, zoneSeed(7, 'town'), { ...buildOf(pr), level: 60, xp: 0, opened: true } as any); w.opened = true; w.player.pos = { ...stoneAt(w)! }; const Q = new Play(w), k = want.sort((a, b) => low(a) - low(b))[0];
      const ev = Q.do({ trade: { set, kind: k } }) as any[], it = ev.find(e => e.type === 'pickup')?.item; if (!it) { P.note('trade gave nothing', `${set} ${k}`); break; }
      addItem(pr, it); wear(); pr.recent = Q.s.recent; bought.push(k);
    }
    n++; const m = P.ticks * TICK / 60; mins += m;
    return { won, first: won && P.deaths === falls, falls, boss: P.deaths - falls, m: +m.toFixed(1), up, bought, notes: P.notes.filter(x => !x.what.startsWith('=') && x.what !== 'died'), got: got.length };
  };
  const low = (kind: string) => Math.min(...Object.values(pr.worn).filter((w: any) => w.kind === kind).map((w: any) => worth(cls, w)), 1e9) % 1e9;
  const wearing = () => { const c: Record<string, number> = {}; for (const w of Object.values(pr.worn) as any[]) { const k = setOf(w) === cls ? 't' + setTier(w) : w.rarity ?? 'grey'; c[k] = (c[k] ?? 0) + 1; } return c; };
  const beaten: string[] = []; const from = E.FROM ? ORDERED.findIndex(st => st.id === E.FROM) : 0;
  try {
    for (let i = Math.max(0, from); i < ORDERED.length; i++) {
      const st = ORDERED[i], row: any = { c: cls, id: st.id, set: st.set, tries: 0, farmed: 0, start: wearing(), m0: +mins.toFixed(0) }; let won = false;
      while (!won && row.tries < 8 && Date.now() - t0 < MAX) {
        const r = run(st.id); row.tries++; won = r.won; row.first ??= r.first; row.fellBar = (row.fellBar ?? 0) + r.falls; row.fellBoss = (row.fellBoss ?? 0) + r.boss; (row.mins ??= []).push(r.m); row.ups = (row.ups ?? 0) + r.up; if (r.notes.length) row.notes = [...(row.notes ?? []), ...r.notes].slice(0, 6);
        if (won) row.got = r.got; else if (beaten.length) { const f = run(beaten[beaten.length - 1]); row.farmed++; if (!f.won && beaten.length > 1) beaten.pop(); if (f.notes.length) row.notes = [...(row.notes ?? []), ...f.notes].slice(0, 6); }
      }
      appendFileSync(out, JSON.stringify({ ...row, won, runs: n, total: +mins.toFixed(0), ms: Date.now() - t0 }) + '\n');
      if (Date.now() - t0 > MAX) break;
      if (!won) pr.recent.rifts = [...(pr.recent.rifts ?? []), st.id]; else if (row.first || !beaten.length) beaten.push(st.id); // (stuck: noted, and on to the next)
    }
  } catch (e: any) { appendFileSync(out, JSON.stringify({ c: cls, error: String(e.stack ?? e).slice(0, 600) }) + '\n'); }
}
