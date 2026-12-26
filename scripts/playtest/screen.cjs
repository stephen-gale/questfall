// Every zone on screen: flown to, stood among each kind of mob there and its boss, landmarks passed; page errors, missing files, console errors and mobs
// that never appear noted, with the most draw calls and triangles a frame (`calls`, `tris`) and the longest wait for a mob to appear (`wait`, ms).
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const DIST = path.join(__dirname, '../../dist');
const T = { js: 'text/javascript', html: 'text/html', css: 'text/css', webp: 'image/webp', json: 'application/json' };
const srv = http.createServer((q, r) => { if (q.url === '/blank') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(); } let f = path.join(DIST, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[f.split('.').pop()] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
const [part, of] = (process.env.PART ?? '0/1').split('/').map(Number), out = process.env.OUT ?? '/tmp/screen.jsonl', CLS = process.env.CLS;
const zones = (process.env.Z ?? '').trim().split(/[\s,]+/).filter((_, i) => i % of === part);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); const c = await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: 0.6, hasTouch: true, serviceWorkers: 'block' });
  await c.addInitScript(() => { Element.prototype.setPointerCapture = () => {}; }); // (its pointers are made up, and a real one is wanted)
  const p = await c.newPage(); let errs = []; const add = e => { if (errs.length < 40 && !errs.includes(e)) errs.push(e); };
  p.on('pageerror', e => add('PAGE ' + (e.stack || e.message).slice(0, 500))); p.on('console', m => { if (m.type() === 'error' || /THREE\.|not found|missing|undefined/i.test(m.text())) add(m.type() + ' ' + m.text().slice(0, 300)); }); p.on('response', r => { if (r.status() >= 400) add(r.status() + ' ' + r.url().replace(/^http:..[^/]*/, '')); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/#autotest`); await p.waitForTimeout(1200);
  const start = async cls => {
    await p.goto(`http://127.0.0.1:${srv.address().port}/logo.webp`); // (off the game's own page, which saves the last class's world as it's left)
    await p.evaluate(([cls, race]) => { sessionStorage.setItem('laststand-home', '1'); localStorage.clear(); localStorage.setItem('laststand-character', JSON.stringify({ cls, race, level: 60, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextItem: 20, gold: 99999, welcomed: true, trainerCard: true, talentCard: true, hints: ['move', 'mash'] })); }, [cls, process.env.SIDE === 'horde' ? 'orc' : 'human']);
    await p.goto(`http://127.0.0.1:${srv.address().port}/#autotest`); await p.waitForSelector('#go', { timeout: 90000 }); await p.waitForTimeout(700); await p.click('#go'); await p.waitForTimeout(3000);
  };
  const cls = CLS ? CLS.split(',') : null;
  if (cls) for (const k of cls) { // each class: every skill it has, cast in a fight
    errs = []; await start(k); await p.evaluate("__fly('plains')"); await p.waitForTimeout(5000);
    await p.evaluate(() => { window.__casts = new Set(); });
    await p.evaluate(() => { const c = __zone().camps.filter(c => !c.boss && c.enemies.length)[6]; __tp(c.x + 3, c.z); }); await p.waitForTimeout(1500);
    let n = 0;
    for (const id of await p.evaluate(() => [...document.querySelectorAll('#buttons .ab')].map(e => e.id))) { n++; await p.evaluate(id => { __set(s => { s.player.hp = s.player.maxHp = 1e6; s.player.cds = {}; s.player.rage = 100; s.player.gcd = 0; s.player.chargeCd = 0; for (const e of s.enemies) { if (e.state !== 'dead') e.hp = e.maxHp = 1e6; } }); const el = document.getElementById(id); if (el) { const q = el.getBoundingClientRect(); for (const t of ['pointerdown', 'pointerup']) el.dispatchEvent(new PointerEvent(t, { bubbles: true, pointerId: 5, clientX: q.x + 9, clientY: q.y + 9 })); } }, id); for (let w = 0; w < 7; w++) { await p.waitForTimeout(100); await p.evaluate(() => { const q = __game().player; const a = q.action; if (a && a.kind !== 'idle' && a.kind !== 'none') __casts.add(a.id ?? a.ability ?? a.kind); for (const [k, v] of Object.entries(q.cds ?? {})) if (v > 0) __casts.add(k); if (q.chargeCd > 0) __casts.add('charge'); }); } }
    await p.screenshot({ path: `shots/cls-${k}.png` });
    fs.appendFileSync(out, JSON.stringify({ c: k, buttons: n, cast: await p.evaluate(() => [...__casts]), errs }) + '\n');
  }
  else { await start(zones.includes('enclave') && zones.length === 1 ? 'dreadknight' : 'knight'); // (only a Death Knight may go to the Enclave: run it by itself)
    await p.evaluate(b => { window.__bossOf = b; }, JSON.parse(fs.readFileSync('/tmp/playtest/boss.json', 'utf8')));
  for (const k of zones) {
    errs = []; const t0 = Date.now(); let kinds = 0, wait = 0; const heavy = { calls: 0, tris: 0 };
    try {
      await p.evaluate(k => __fly(k), k); for (let i = 0; i < 60; i++) { await p.waitForTimeout(500); if (await p.evaluate(k => __zone().kind === k && !__game().player.flight, k)) break; }
      const at = await p.evaluate(() => { const z = __zone(), seen = new Set(), l = []; for (const c of z.camps) { const n = c.enemies.filter(e => !seen.has(e)); if (n.length) { n.forEach(e => seen.add(e)); l.push([c.x + 4, c.z, n.join()]); } } for (const m of z.marks ?? []) l.push([m.x, m.z + m.r, 'mark ' + m.kind]); for (const v of Object.values(z.lairs)) l.push([v.x + 5, v.z, 'lair']); return l; });
      let i = 0; for (const [x, z, what] of at) {
        if (what === 'lair') await p.evaluate(() => __set(s => { const z = __zone(); s.quests = 9; s.level = 60; s.givers = [{ quest: window.__bossOf?.[z.kind] ?? 'guardian_' + z.kind, have: 0, need: 1, status: 'taken', at: 0, where: z.kind, step: 1 }]; })).catch(e => {});
        await p.evaluate(([x, z]) => { __set(s => { s.player.hp = s.player.maxHp = 1e6; }); __tp(x, z); }, [x, z]); await p.waitForTimeout(what.startsWith('mark') ? 350 : 700); kinds++;
        const t = Date.now(); let gone = []; // (a mob's model is fetched for its zone: every one alive near him has to be on screen soon)
        for (;;) { gone = await p.evaluate(() => { const g = __game(), v = __view.enemies; return g.enemies.filter(e => e.state !== 'dead' && Math.hypot(e.pos.x - g.player.pos.x, e.pos.z - g.player.pos.z) < 9 && !v.get(e.id)?.fig.root.visible).map(e => e.rare ?? e.type); }); if (!gone.length || Date.now() - t > 15000) break; await p.waitForTimeout(100); }
        wait = Math.max(wait, Date.now() - t); for (const g of new Set(gone)) add('UNSEEN ' + g + ' at ' + what);
        const f = await p.evaluate(() => new Promise(done => { const i = __view.renderer.info; i.autoReset = false; requestAnimationFrame(() => { i.reset(); requestAnimationFrame(() => { const r = [i.render.calls, i.render.triangles]; i.autoReset = true; done(r); }); }); }));
        heavy.calls = Math.max(heavy.calls, f[0]); heavy.tris = Math.max(heavy.tris, f[1]);
        if (++i === 2) await p.screenshot({ path: `shots/${k}.png` });
      }
    } catch (e) { add('BOT ' + e.message.slice(0, 200)); }
    fs.appendFileSync(out, JSON.stringify({ k, stops: kinds, ...heavy, wait, ms: Date.now() - t0, errs }) + '\n');
  } }
  await b.close(); srv.close();
})();
