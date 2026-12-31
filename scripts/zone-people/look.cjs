// WoW's well-known people as they stand in the game: node scripts/zone-people/look.cjs <dist> <out dir> <zone, or zone/part of a name ...>. A picture of each from close by, and how far (m) they're off WoW's spot.
// CLS=, RACE= who looks (the Scarlet Enclave: CLS=dreadknight; a zone only the Horde flies to: RACE=orc); SMALL=1 at the screen's own size; WAIT= ms before each picture.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const args = process.argv.slice(2), [dist, out, ...places] = args, { CLS: cls = 'knight', RACE: race = 'human' } = process.env; fs.mkdirSync(out, { recursive: true });
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(dist, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] ?? 'application/octet-stream' }); r.end(d); }); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port, b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const pg = await (await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: process.env.SMALL ? 1 : 1.5, serviceWorkers: 'block' })).newPage(); pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => /shader|THREE/i.test(m.text()) && console.log(m.text().slice(0, 600)));
  await pg.goto(`http://127.0.0.1:${port}/logo.webp`);
  await pg.evaluate(([cls, race]) => { sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls, race, level: 60, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextId: 1 })); }, [cls, race]);
  await pg.goto(`http://127.0.0.1:${port}/#autotest`); await pg.waitForSelector('#go', { timeout: 90000 }); await sleep(400); await pg.evaluate(() => document.querySelector('#go').click());
  await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 });
  await pg.addStyleTag({ content: 'body > *:not(canvas):not(:has(canvas#c)), #vignette ~ *, #hud, #hud * { visibility: hidden !important } canvas#game, #vignette { visibility: visible !important }' });
  for (const k of places) try {
    const [zone, only] = k.split('/');
    if (zone !== 'here') { await pg.evaluate(k => __fly(k), zone); await pg.waitForFunction(() => __game().player.flight || __zone().kind !== 'town', null, { timeout: 60000 }).catch(() => { throw 'this side has no flight master there: try RACE=orc'; }); await pg.waitForFunction(k => __view.critters.place === k && !__game().player.flight, zone, { timeout: 110000 }); }
    await sleep(800);
    const who = await pg.evaluate(() => __view.wellKnown.list.map(o => ({ name: o.who.name, ...o.who.at, off: Math.hypot(o.who.at.x - o.who.want.x, o.who.at.z - o.who.want.z).toFixed(1) })));
    for (const w of who) {
      if (only && !new RegExp(only).test(w.name)) continue;
      await pg.evaluate(p => { __tp(p.x + 0.4, p.z + 2.6); __set(g => { g.player.hp = g.player.maxHp = 99999; const q = g.player.pos; g.enemies = g.enemies.filter(e => Math.hypot(e.pos.x - q.x, e.pos.z - q.z) > 24); }); }, w);
      const ok = await pg.waitForFunction(n => { const o = __view.wellKnown.list.find(o => o.who.name === n); return o?.fig?.body.visible && __view.ready !== false; }, w.name, { timeout: 25000 }).then(() => 1, () => 0);
      await sleep(+process.env.WAIT || 900); const f = `${out}/${zone}_${w.name.toLowerCase().replace(/[^a-z0-9]+/g, '_')}.jpg`; await pg.screenshot({ path: f, type: 'jpeg', quality: 88 }); console.log(zone, w.name, w.off, ok ? '' : '!! NOT DRAWN');
    }
  } catch (e) { console.log('!!', k, String(e).split('\n')[0]); }
  await b.close(); srv.close();
})();
