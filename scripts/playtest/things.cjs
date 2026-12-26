// Pictures of everything the game sets down by itself, on a hill and in a hollow, where a fault shows: node things.cjs <dist> <outdir> [zone]. CLS=, RACE=, LV= who looks (the
// Scarlet Enclave: CLS=dreadknight LV=55). Chests, every kind of quest thing, health globes, loot's beam, a boss's warning circle, what's thrown; then the quest list, the board
// and the maps as the screen shows them. Prints whatever runs off the screen. (src/ui/grounded.test.ts holds the code to it; this is for the eye.)
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const [dist, out, zone = 'westfall'] = process.argv.slice(2), { CLS: cls = 'knight', RACE: race = 'human', LV: level = '60' } = process.env; fs.mkdirSync(out, { recursive: true });
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(dist, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': T[path.extname(f)] ?? 'application/octet-stream' }); r.end(d); } }); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const THINGS = ['holywater', 'proclamations', 'snares', 'felcauldrons', 'stolencrates', 'driftcargo', 'charges', 'starlilies', 'meadowbloom', 'frostbloom', 'sunthistle', 'mirecaps', 'gravemoss', 'bloodvine', 'torchtents', 'redcrystals'];
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const pg = await (await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: 2, serviceWorkers: 'block' })).newPage();
  pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('response', r => r.status() >= 400 && console.log(r.status(), r.url()));
  await pg.goto(`http://127.0.0.1:${port}/logo.webp`);
  await pg.evaluate(([cls, race, level]) => { sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls, race, level, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextId: 1, welcomed: true, questNudged: true, mogCard: true, trainerCard: true, talentCard: true, hints: ['mash', 'move', 'smithy', 'tavern'], townSeed: 4242 })); localStorage.setItem('laststand-gfx', JSON.stringify({ v: 4, res: 'high' })); }, [cls, race, +level]);
  await pg.goto(`http://127.0.0.1:${port}/#autotest`); await pg.waitForSelector('#go', { timeout: 90000 }); await sleep(400); await pg.click('#go');
  await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 }); await sleep(1500);
  const shot = (n, clip) => pg.screenshot({ path: `${out}/${n}.png`, clip }), step = async (n, f) => { try { await f(); } catch (e) { console.log('!!', n, String(e).split('\n')[0]); } };
  const map = n => step(n, async () => { await pg.evaluate(() => document.querySelector('#minimap').click()); await sleep(700); await shot(n); await pg.evaluate(() => document.querySelector('#worldmap .close').click()); });
  await map('map-city');
  await pg.evaluate(k => __fly(k), zone); await pg.waitForFunction(k => __zone().kind === k && !__game().player.flight, zone, { timeout: 60000 }); await sleep(3000);
  // The screen: the landing, the board, three quests taken, and whether every line of the list is on it.
  await shot('landing');
  await step('list', async () => {
    await pg.evaluate(() => { __board(); }); await sleep(600); await shot('board-card'); await pg.evaluate(() => document.querySelector('.take')?.click()); await sleep(700); await pg.evaluate(() => document.querySelector('#questcard:not([hidden]) .x')?.click()); await sleep(900); await shot('list');
    const off = await pg.evaluate(() => [...document.querySelectorAll('#quests .ct, #quests .zhead b, #hud *, .slot')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > innerWidth + 0.5 || r.left < -0.5); }).map(e => `${e.className || e.tagName}: ${e.textContent.slice(0, 40)}`));
    console.log(off.length ? `OFF THE SCREEN: ${off.join(' | ')}` : 'nothing off the screen');
  });
  await map('map-zone');
  // The world: only the scene, no mobs near.
  await pg.addStyleTag({ content: 'body > *:not(canvas):not(:has(canvas#c)), .pop, #vignette ~ *, #hud { visibility: hidden !important } canvas#game, #vignette { visibility: visible !important }' });
  const spots = await pg.evaluate(() => {
    const th = __view.things, sync = th.sync.bind(th), ch = __view.chests, cs = ch.sync.bind(ch); window.__nodes = []; window.__chest = null;
    th.sync = (s, t) => sync({ ...s, nodes: { seed: s.worldSeed, list: __nodes } }, t);
    ch.sync = (s, t, d) => cs(__chest === null ? s : { ...s, chests: { ...s.chests, [__zone().kind]: { ...s.chests?.[__zone().kind], at: __chest } } }, t, d);
    const all = __chests().map((p, at) => ({ at, x: p.x, z: p.z, h: __h(p.x, p.z) })).sort((a, b) => b.h - a.h);
    return { hill: all[0], hollow: all[all.length - 1] };
  });
  console.log('hill', spots.hill.h.toFixed(1), 'hollow', spots.hollow.h.toFixed(1));
  const clear = p => pg.evaluate(p => __set(g => { g.player.hp = g.player.maxHp = 99999; g.enemies = g.enemies.filter(e => Math.hypot(e.pos.x - p.x, e.pos.z - p.z) > 18); }), p);
  const look = (n, p, js, arg, near = [1.8, 1.2]) => step(n, async () => { await clear(p); await pg.evaluate(([p, js, arg, near]) => { __tp(p.x + near[0], p.z + near[1]); __nodes = []; __chest = null; new Function('p', 'arg', js)(p, arg); }, [p, js, arg, near]); await sleep(2300); await clear(p); await sleep(300); await shot(n, { x: 20, y: 130, width: 353, height: 460 }); });
  for (const w of ['hill', 'hollow']) {
    const p = spots[w];
    await look(`chest-${w}`, p, '__chest = p.at');
    for (const half of [0, 1]) await look(`things-${w}-${half + 1}`, p, '__nodes = arg.map((quest, i) => ({ id: 9000 + i + Math.floor(Math.random() * 900) * 20, quest, pos: { x: p.x - 3.3 + (i % 4) * 2.4, z: p.z - 3 + Math.floor(i / 4) * 3.6 } }))', THINGS.slice(half * 8, half * 8 + 8), [0.4, -1.2]);
    await look(`thrown-${w}`, p, `const v = __view; for (const o of window.__put ?? []) v.scene.remove(o); window.__put = ['hammer', 'rock', 'spear'].map((kind, i) => { const o = v.makeShot({ kind, mine: true }); o.position.set(p.x - 1.6 + i * 1.8, 1.1, p.z - 1); o.rotation.y = 1.1; v.scene.add(o); return o; });
      __set(g => { g.globes = [{ id: 1, pos: { x: p.x - 2, z: p.z + 1.6 } }]; }); v.addBeam(990, p.x + 3.4, p.z - 1, 'blue');`);
    await look(`warning-${w}`, p, `const v = __view, f = {}; for (const o of window.__put ?? []) v.scene.remove(o); v.novaZone(f, { type: 'krush', state: 'windup', move: 0, t: .35, windT: 1 }, p.x, p.z); for (let m = 1; !f.nova && m < 9; m++) v.novaZone(f, { type: 'krush', state: 'windup', move: m, t: .35, windT: 1 }, p.x, p.z);`, null, [1.5, 3]);
  }
  await b.close(); srv.close();
})();
