// Companions at your side in the game, a picture each: node scripts/companions/ingame.cjs <out> <zone> <id ...>   (PORT=: a Vite dev server running)
const { chromium } = require('playwright'), fs = require('fs'); const [out, zone, ...ids] = process.argv.slice(2), port = process.env.PORT || 5199, sleep = ms => new Promise(r => setTimeout(r, ms)); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] }), pg = await (await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: 3, serviceWorkers: 'block' })).newPage();
  pg.on('pageerror', e => console.log('ERR', e.message)); await pg.goto(`http://127.0.0.1:${port}/logo.webp`);
  await pg.evaluate(() => { sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls: 'knight', race: 'human', level: 60, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {} })); });
  await pg.goto(`http://127.0.0.1:${port}/#autotest`); await pg.waitForSelector('#go', { timeout: 90000 }); await sleep(400); await pg.click('#go');
  await pg.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 });
  await pg.evaluate(k => __fly(k), zone); await pg.waitForFunction(k => __zone().kind === k && !__game().player.flight, zone, { timeout: 60000 }); await sleep(2500);
  await pg.addStyleTag({ content: 'body > *:not(canvas):not(:has(canvas)), #hud, #banner, .pop, .banner { visibility: hidden !important } body * { visibility: hidden !important } canvas#game { visibility: visible !important }' });
  for (const id of ids) {
    await pg.evaluate(id => { __set(g => { g.player.hp = g.player.maxHp = 99999; g.enemies = []; }); __view.companionOut = id; }, id); await sleep(2600);
    await pg.screenshot({ path: `${out}/${id}.png`, clip: { x: 104, y: 235, width: 170, height: 170 } });
  }
  await b.close();
})();
