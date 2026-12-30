// node banner.cjs <dist> <out>: Pathfinder earned by finding Black Channel Marsh; logs what the banner says and pictures it.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const [dist, out] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(dist, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': T[path.extname(f)] ?? 'application/octet-stream' }); r.end(d); } }); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const pg = await (await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: 1, serviceWorkers: 'block' })).newPage();
  pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto(`http://127.0.0.1:${port}/logo.webp`);
  await pg.evaluate(() => { sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls: 'knight', race: 'human', level: 25, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextId: 1, welcomed: true, questNudged: true, mogCard: true, trainerCard: true, talentCard: true, hints: ['mash', 'move', 'smithy', 'tavern'], townSeed: 4242 })); localStorage.setItem('laststand-gfx', JSON.stringify({ v: 4, res: 'low' })); localStorage.setItem('laststand-stats', JSON.stringify({ discovered: 48 })); });
  await pg.goto(`http://127.0.0.1:${port}/#autotest`); await pg.waitForSelector('#go', { timeout: 90000 }); await sleep(400); await pg.click('#go');
  await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 }); await sleep(1000);
  await pg.evaluate(() => { const n = document.querySelector('#banner'), t0 = performance.now(); window.__log = []; new MutationObserver(() => { const s = n.innerText.replace(/\s+/g, ' ').trim(), l = __log.at(-1); if (!l || l[1] !== s) __log.push([Math.round(performance.now() - t0), s]); }).observe(n, { childList: true, subtree: true, attributes: true }); });
  await pg.evaluate(() => __fly('wetlands')); await pg.waitForFunction(() => __zone().kind === 'wetlands' && !__game().player.flight, null, { timeout: 60000 }); await sleep(5000);
  const to = await pg.evaluate(() => { const l = __zone().dungeons[0].places, p = l.find(p => /Black Channel/.test(p.name)); __set(g => { g.enemies = []; g.player.hp = g.player.maxHp = 99999; }); __tp(p.x ?? p.pos?.x ?? p.at?.x, p.z ?? p.pos?.z ?? p.at?.z); return p; }); console.log(JSON.stringify(to));
  for (let i = 0; i < 12; i++) { await sleep(700); await pg.screenshot({ path: `${out}/${i}.png` }); }
  await sleep(1500); for (const l of await pg.evaluate(() => __log)) console.log(l.join('  '));
  await b.close(); srv.close();
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
