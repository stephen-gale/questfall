// Pictures of what stands by the roads (docs/wayside.md) as the game shows it: node wayside.cjs <dist> <outdir> [zone:what ...], `what` one of yard, ghost (the graveyard, you risen in it), sign, rise (in a dungeon:
// fallen a way in and released, by the Spirit Healer at its way in), or a landmark's kind (fjordlift). SIDE=horde; ALL=1 every one the zone has, not only the first; WIDE=1 from further off; DPR=1 quicker, for many places.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const [dist, out, ...zones] = process.argv.slice(2), { SIDE: side = 'alliance' } = process.env; fs.mkdirSync(out, { recursive: true });
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(dist, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': T[path.extname(f)] ?? 'application/octet-stream' }); r.end(d); } }); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const pg = await (await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: +(process.env.DPR ?? 1.5), serviceWorkers: 'block' })).newPage();
  pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => m.type() === 'error' && console.log('CONSOLE', m.text().slice(0, 400)));
  await pg.goto(`http://127.0.0.1:${port}/logo.webp`);
  await pg.evaluate(race => { sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls: 'knight', race, level: 60, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextId: 1, welcomed: true, questNudged: true, mogCard: true, trainerCard: true, talentCard: true, hints: ['mash', 'move', 'smithy', 'tavern'], townSeed: 4242 })); localStorage.setItem('laststand-gfx', JSON.stringify({ v: 4, res: 'high' })); }, side === 'horde' ? 'orc' : 'human');
  await pg.goto(`http://127.0.0.1:${port}/#autotest`); await pg.waitForSelector('#go', { timeout: 90000 }); await sleep(400); await pg.click('#go');
  await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 }); await sleep(1000);
  await pg.addStyleTag({ content: 'body > *:not(canvas):not(:has(canvas#c)), .pop, #vignette ~ *, #hud { visibility: hidden !important } canvas#game, #vignette { visibility: visible !important }' });
  for (const it of zones) try {
    const [zone, what] = it.split(':');
    if (await pg.evaluate(() => __zone().kind) !== zone) { await pg.evaluate(k => __fly(k), zone); await pg.waitForFunction(k => __zone().kind === k && !__game().player.flight, zone, { timeout: 150000 }); await sleep(1500); }
    const all = await pg.evaluate(w => { const z = __zone(); return w === 'yard' || w === 'ghost' ? (z.graveyards ?? []).map(g => g.at) : w === 'rise' ? [__game().rift.at] : w === 'sign' ? (z.signs ?? []).map(q => ({ x: q.x, z: q.z + 2.5 })) : (z.marks ?? []).filter(m => m.kind === w).map(m => ({ x: m.x, z: m.z + 5.5 })); }, what);
    if (!all.length) console.log('none', it);
    for (const [i, p] of (process.env.ALL ? all : all.slice(0, 1)).entries()) {
      const clear = () => pg.evaluate(() => __set(g => { g.player.hp = g.player.maxHp = 99999; g.enemies = []; }));
      await clear(); await pg.evaluate(([p, wide]) => { __tp(p.x, p.z); if (wide) __view.zoom = 1.45; }, [p, !!process.env.WIDE]);
      if (what === 'ghost') await pg.evaluate(p => __set(g => { g.phase = 'ghost'; g.corpse = { x: p.x + 30, z: p.z }; }), p);
      if (what === 'rise') { await pg.evaluate(() => __set(g => { g.player.hp = 0; g.phase = 'dead'; g.corpse = { ...g.player.pos }; })); await pg.waitForSelector('#deathbox button', { state: 'attached', timeout: 60000 }); for (let n = 0; n < 40 && await pg.evaluate(() => __game().phase) !== 'ghost'; n++) { await pg.evaluate(() => { if (__game().phase === 'dead') document.querySelector('#deathbox button')?.click(); }); await sleep(1500); } await pg.waitForFunction(() => __view.healers.on, null, { timeout: 60000 }); }
      await sleep(3500); await clear(); await sleep(250); const g = await pg.evaluate(() => __game().player.pos), off = Math.hypot(g.x - p.x, g.z - p.z); console.log(it, i, off > 1 ? `PUSHED OFF ${off.toFixed(1)} m` : 'ok');
      await pg.screenshot({ path: `${out}/${zone}-${side[0]}-${what}${i}.jpg`, type: 'jpeg', quality: 88 });
      if (what === 'ghost' || what === 'rise') { await pg.evaluate(() => __set(g => { g.phase = 'fight'; g.corpse = null; })); await sleep(300); }
    }
  } catch (e) { console.log('!!', it, String(e).split('\n')[0]); await pg.evaluate(() => __set(g => { g.phase = 'fight'; g.corpse = null; })).catch(() => {}); }
  await b.close(); srv.close();
})();
