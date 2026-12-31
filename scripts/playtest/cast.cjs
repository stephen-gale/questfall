// How each ability looks: node cast.cjs <dist> <outdir> <class,..> [ability,..|all] [scale] [zone] [frames between pictures,..]. WIDE=1 the whole width; TURN=<rad> how far round to the right of straight up the screen they stand; X, Y, W, H the part of the screen.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const [dist, out, clsL, idsL, dprA, zoneA, stepsA] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const T = { '.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.glb':'model/gltf-binary','.webp':'image/webp','.png':'image/png','.woff2':'font/woff2','.svg':'image/svg+xml','.mp3':'audio/mpeg','.ogg':'audio/ogg' };
const srv = http.createServer((q, r) => { const f = path.join(dist, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': T[path.extname(f)] ?? 'application/octet-stream' }); r.end(d); } }); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const STEPS = (stepsA || '3,4,4,6,8').split(',').map(Number);
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const one = async clsS => {
    const [cls, style] = clsS.split(':');
    const ctx = await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: +(dprA || 1), serviceWorkers: 'block' });
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) errs.push(m.text()); });
    await pg.addInitScript(() => {
      let s = 1234567; Math.random = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; window.__seed = n => { s = n; };
      const raf = window.requestAnimationFrame.bind(window); let q = [], clock = 0, manual = false; const now0 = performance.now.bind(performance);
      window.__manual = () => { clock = now0(); manual = true; };
      performance.now = () => manual ? clock : now0();
      window.requestAnimationFrame = f => { if (!manual) return raf(t => manual ? q.push(f) : f(t)); q.push(f); return 0; };
      window.__step = ms => { clock += ms; const l = q.splice(0); for (const f of l) f(clock); };
    });
    await pg.goto(`http://127.0.0.1:${port}/#autotest`);
    await pg.evaluate(([cls, style]) => { localStorage.setItem('laststand-character', JSON.stringify({ cls, level: 60, cap60: true, xpScale: 10, name: 'Test', welcomed: true, questNudged: true, mogCard: true, hints: ['mash', 'move', 'smithy', 'tavern'], townSeed: 4242, trained: ['x', 'pet', 'demon', 'searing', 'mark'], ...(style ? { style } : {}) })); localStorage.setItem('laststand-gfx', JSON.stringify({ v: 4, res: 'high' })); }, [cls, style]);
    await pg.reload(); await pg.waitForFunction(() => document.querySelector('#go') || (window.__game && __game() && !document.querySelector('#overlay').classList.contains('on')), null, { timeout: 60000 }); await sleep(500);
    await pg.evaluate(() => document.querySelector('#go')?.click());
    await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 60000 }).catch(() => {});
    const zone = zoneA || 'plains';
    await pg.evaluate(k => __fly(k), zone); await pg.waitForFunction(k => __zone().kind === k, zone, { timeout: 60000 }).catch(() => errs.push('no fly')); await sleep(2500);
    await pg.evaluate(() => __manual());
    await pg.addStyleTag({ content: 'body > *:not(canvas):not(:has(canvas#c)), .pop, #vignette ~ *, #hud { visibility: hidden !important } canvas#game, #vignette { visibility: visible !important }' });
    const q = async (n, ms = 33) => { await pg.evaluate(([n, ms]) => { const r = __view.renderer, o = r.render; r.render = () => {}; try { for (let k = 0; k < n; k++) __step(ms); } finally { r.render = o; } }, [n, ms]); };
    // A flat open camp; five of its mobs round you.
    await pg.evaluate(() => { const z = __zone(), c = z.camps[Math.min(3, z.camps.length - 1)]; __tp(c.x, c.z + 5); window.__spot = { x: c.x, z: c.z + 5 }; __set(g => { g.player.hp = g.player.maxHp = 1e7; if (g.cls === 'archer') g.petFamily = 'wolf'; }); });
    await q(5); await sleep(2500); await q(20); await sleep(1500);
    const ids = idsL && idsL !== 'all' ? idsL.split(',') : await pg.evaluate(() => [...__moves]);
    const ranged = ['archer', 'mage', 'priest', 'warlock', 'shaman'].includes(cls);
    for (const id of ids) {
      const know = await pg.evaluate(id => __moves.includes(id), id); if (!know) continue;
      await pg.evaluate(([id, ranged, turn]) => {
        __seed(4242);
        __set(s => {
          const p = s.player, live = s.enemies.filter(e => e.state !== 'dead' && !e.owner); s.shots = []; s.grounds = []; s.trap = null; p.pos = { ...__spot }; p.vel = { x: 0, z: 0 }; p.shield = 0; p.boost = undefined; p.hp = p.maxHp = 1e7;
          if (['flashheal','healingwave','flashoflight','frenziedregeneration','manashield','divineshield'].includes(id)) p.hp = 5e6;
          const rush = ['charge', 'gravegrip', 'cheapshot', 'pounce', 'heroicleap', 'wildcharge', 'shadowstep', 'hammerjustice', 'avengersshield', 'exorcism', 'hammerwrath', 'plaguebolt', 'hoarblast'].includes(id);
          const far = ranged && !['coneofcold', 'thunderstorm', 'nova', 'halo', 'psychicscream', 'howl', 'earthbind', 'trap'].includes(id) ? 6 : rush ? 7 : 1.7;
          const c = far > 3 ? { x: p.pos.x, z: p.pos.z - far } : p.pos, spots = far > 3 ? [[0, 0], [-2, -.6], [2, -.4], [-1, -2.2], [1.3, -2.4]] : [[0, -far], [-1.9, -.7], [1.9, -.7], [-1.3, 1.6], [1.4, 1.6]];
          live.sort((a, b) => Math.hypot(a.home.x - __spot.x, a.home.z - __spot.z) - Math.hypot(b.home.x - __spot.x, b.home.z - __spot.z));
          const round = (x, z) => ({ x: p.pos.x + x * Math.cos(turn) - z * Math.sin(turn), z: p.pos.z + x * Math.sin(turn) + z * Math.cos(turn) }); s.enemies = live.slice(0, 5); s.enemies.forEach((e, k) => { e.pos = round(c.x - p.pos.x + spots[k][0], c.z - p.pos.z + spots[k][1]); e.home = { ...e.pos }; e.knock = { x: 0, z: 0 }; e.maxHp = 1e7; e.hp = ['execute','eviscerate','killshot','pyroblast','holyfire','drainsoul','elemastery','hammerwrath','bite','reap'].includes(id) ? 1.5e6 : 1e7; e.state = 'circle'; e.t = 9; e.cd = 9; e.token = false; e.dots = []; e.bleed = 0; e.slow = 0; e.sunderT = 0; e.markT = 0; });
          p.target = s.enemies[0].id; p.facing = Math.PI - turn; p.swingT = 9; p.shotT = 9; p.auto = false;
          if (['pummel','kick','rebuke','bash','scatter','counterspell','silence','spelllock','windshear','throttle'].includes(id)) { const e = s.enemies[0]; e.state = 'windup'; e.t = 2; e.bolting = true; e.castT = 2; }
        });
      }, [id, ranged, +(process.env.TURN || 0)]);
      await q(14); // (the last one's effects gone)
      await q(70); await pg.evaluate(id => { __set(s => { s.player.target = s.enemies[0]?.id ?? null; s.player.swingT = s.player.shotT = 9; s.shots = []; for (const e of s.enemies) { e.cd = 9; } if (['pummel','kick','rebuke','bash','scatter','counterspell','silence','spelllock','windshear','throttle'].includes(id)) { const e = s.enemies[0]; e.state = 'windup'; e.t = 2; e.bolting = true; e.castT = 2; } }); __cast(id); }, id);
      for (const [i, n] of STEPS.entries()) {
        await q(n - 1); await pg.evaluate(() => __step(33));
        await pg.screenshot({ path: `${out}/${cls}-${id}-${i}.jpg`, quality: 90, type: 'jpeg', clip: process.env.WIDE ? { x: 0, y: 130, width: 393, height: 420 } : { x: +(process.env.X||66), y: +(process.env.Y||175), width: +(process.env.W||261), height: +(process.env.H||279) } });
      }
    }
    if (errs.length) console.log(cls, 'ERR', [...new Set(errs)].slice(0, 4)); console.log(cls, 'done'); await ctx.close();
  };
  const L = clsL.split(','); let i = 0;
  await Promise.all(Array.from({ length: 3 }, async () => { while (i < L.length) { const l = L[i++]; try { await one(l); } catch (e) { console.log(l, 'FAIL', String(e).slice(0, 400)); } } }));
  await b.close(); srv.close();
})();
