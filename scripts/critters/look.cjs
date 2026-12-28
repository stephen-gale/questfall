// The critters in the game: node look.cjs <dist> <out dir> [--time] <place ...>. At each place it stands where most of them are about and takes a picture; `--time` draws 60 frames with them and 60 without, turn
// about, and says how long each took and how many draw calls. CLS=, RACE= who looks.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const args = process.argv.slice(2), time = args.includes('--time'), [dist, out, ...places] = args.filter(a => a !== '--time'), { CLS: cls = 'knight', RACE: race = 'human' } = process.env; fs.mkdirSync(out, { recursive: true });
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(dist, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] ?? 'application/octet-stream' }); r.end(d); }); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port, b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const pg = await (await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: time || process.env.SMALL ? 1 : 2, serviceWorkers: 'block' })).newPage(); pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => /shader|THREE/i.test(m.text()) && console.log(m.text().slice(0, 600)));
  await pg.goto(`http://127.0.0.1:${port}/logo.webp`);
  await pg.evaluate(([cls, race]) => { sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls, race, level: 60, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextId: 1 })); }, [cls, race]);
  await pg.goto(`http://127.0.0.1:${port}/#autotest`); await pg.waitForSelector('#go', { timeout: 90000 }); await sleep(400); await pg.evaluate(() => document.querySelector('#go').click());
  await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 });
  await pg.addStyleTag({ content: 'body > *:not(canvas):not(:has(canvas#c)), #vignette ~ *, #hud, #hud * { visibility: hidden !important } canvas#game, #vignette { visibility: visible !important }' });
  for (const k of places) try {
    if (k !== 'here') { await pg.evaluate(k => __fly(k), k); await pg.waitForFunction(k => __view.critters.place === k && !__game().player.flight, k, { timeout: 40000 }); }
    await sleep(1200);
    const spot = await pg.evaluate(() => { const c = __view.critters, all = c.all; let best = null, most = -1; for (const a of all.slice(0, 400)) { const s = new Set(), n = all.filter(o => Math.abs(o.x - a.x) < 8 && o.z - a.z > -13 && o.z - a.z < 5).map(o => (s.add(o.name), o)).length + s.size * 2; if (n > most) { most = n; best = a; } } let lost = 0; for (const a of all) if (!a.set && !c.found(a)) lost++; const names = {}; for (const a of all) names[a.name] = (names[a.name] ?? 0) + 1; return { x: best?.x, z: best?.z + 1.5, n: all.length, lost, names }; });
    if (!spot.n) { console.log(k, 'none'); continue; }
    await pg.evaluate(p => { __tp(p.x, p.z); }, spot); await pg.evaluate(() => __set(g => { g.player.hp = g.player.maxHp = 99999; const p = g.player.pos; g.enemies = g.enemies.filter(e => Math.hypot(e.pos.x - p.x, e.pos.z - p.z) > 30); })); await sleep(time ? 1500 : 2600);
    const near = await pg.evaluate(() => { const c = __view.critters, o = {}; for (const a of c.near) o[a.name] = (o[a.name] ?? 0) + 1; return o; });
    if (!time) await pg.screenshot({ path: `${out}/${k}.jpg`, type: 'jpeg', quality: 88 });
    else console.log(k, await pg.evaluate(() => {
      const v = __view, g = __game(), c = v.critters, R = v.renderer, gl = R.getContext(), px = new Uint8Array(4), up = c.update.bind(c), off = () => { for (const h of c.herds.values()) h.done(); c.shade.visible = false; };
      const ms = [[], []], calls = [0, 0]; let draws = 0; const D = ['drawElements', 'drawArrays', 'drawElementsInstanced', 'drawArraysInstanced'], was = D.map(d => gl[d]); D.forEach((d, i) => { gl[d] = (...a) => { draws++; return was[i].apply(gl, a); }; });
      for (let i = 0; i < 68; i++) { const w = i % 2; c.update = w ? off : up; draws = 0; const t = performance.now(); v.render(g, g, 1, 1 / 60, 1 / 60); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); if (i > 7) ms[w].push(performance.now() - t); calls[w] = draws; }
      delete c.update; D.forEach((d, i) => { gl[d] = was[i]; }); const mid = a => a.sort((x, y) => x - y)[a.length >> 1].toFixed(1); let t = performance.now(); for (let i = 0; i < 200; i++) c.update(g.worldSeed, g.player.pos.x, g.player.pos.z, false, undefined, 1 / 60); 
      return `with ${mid(ms[0])} ms ${calls[0]} draws, without ${mid(ms[1])} ms ${calls[1]} draws; moving them ${((performance.now() - t) / 200).toFixed(3)} ms`;
    }));
    console.log(k, spot.n, 'no room for', spot.lost, JSON.stringify(spot.names), 'near', JSON.stringify(near));
  } catch (e) { console.log('!!', k, String(e).split('\n')[0], await pg.evaluate(() => JSON.stringify([__zone().kind, __game().player.flight, __view.critters.seed, __game().worldSeed, __game().player.hp, __view.critters.due.length])).catch(() => '')); await pg.screenshot({ path: `${out}/fail-${k}.jpg`, type: 'jpeg' }); }
  await b.close(); srv.close();
})();
