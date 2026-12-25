// node ingame3.mjs <out> <figure> <what,...>: bandits | town | doll | face
import { createRequire } from 'node:module'; import { mkdirSync } from 'node:fs';
const r = createRequire('/home/user/questfall/package.json'); const { createServer } = await import(r.resolve('vite').replace(/index\.cjs$/, 'dist/node/index.js')); const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
const [, , name, which, what] = process.argv; process.chdir('/home/user/questfall'); const out = `/home/user/work/${name}`; mkdirSync(out, { recursive: true });
const port = 5400 + Math.floor(Math.random() * 500), vite = await createServer({ root: '/home/user/questfall', server: { port, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: 'node_modules/.vite-sample' }); await vite.listen();
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
const c = await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: 2, serviceWorkers: 'block' }), p = await c.newPage(); p.on('pageerror', e => console.log('ERR', String(e).slice(0, 300)));
const nap = ms => new Promise(r => setTimeout(r, ms)), snap = n => p.screenshot({ path: `${out}/${n}.png` });
await p.goto(`http://127.0.0.1:${port}/#autotest`); await p.evaluate(() => localStorage.setItem('laststand-character', JSON.stringify({ cls: 'knight', level: 25, cap60: true, xpScale: 10, name: 'Test', welcomed: true, questNudged: true, mogCard: true, trainerCard: true, talentCard: true, hints: ['mash', 'move', 'smithy', 'tavern'] }))); await p.reload();
await p.waitForFunction(() => document.querySelector('#go') || (window.__game && __game()), null, { timeout: 60000 }); await nap(1200); await p.evaluate(() => document.querySelector('#go')?.click()); await p.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 60000 }).catch(() => console.log('no start'));
await nap(1500); await p.evaluate(() => __fly('plains')); await p.waitForFunction(() => __zone().kind === 'plains', null, { timeout: 60000 }); await nap(2500);
if (which === 'today') { await p.evaluate(async () => { const m = await import('/src/gearShots.ts'), T = {}; for (const s of ['shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet']) T[s] = [25, null, 0, 'blue']; __view.dress(m.wornOf('knight', { ...T, main: '@crusaders_glory', shield: '@draconian_deflector' }), 'shield'); }); await nap(2500); }
else await p.evaluate(async w => (await import('/src/sampleBody.ts')).swap(w, 'gw_crusaders_glory', 'gw_draconian_deflector'), which);
await p.evaluate(() => __set(g => { g.player.hp = g.player.maxHp = 1e6; g.player.rage = 100; }));
const go = (x, z, f, zoom = 1) => p.evaluate(([x, z, f, zoom]) => { __tp(x, z); __set(g => { g.player.facing = f; }); __view.zoom = zoom; }, [x, z, f, zoom]);
const S = await p.evaluate(() => __zone().start);
if (what.includes('face')) { await go(S.x + 14, S.z + 22, .35, .30); await nap(1500); await snap('face'); await go(S.x + 14, S.z + 22, 3.6, .30); await nap(900); await snap('back'); }
if (what.includes('town')) { for (const [i, dx, dz, z] of [[0, 4, 5, .8], [1, -6, 9, .6], [2, 8, -4, .6]]) { await go(S.x + dx, S.z + dz, .5, z); await nap(1500); await snap(`town${i}`); } }
if (what.includes('bandits')) {
  const B = await p.evaluate(async () => { const z = __zone(); return z.camps.map((c, i) => ({ i, x: c.x, z: c.z, k: JSON.stringify(c).includes('woodbandit') })).filter(c => c.k); }); console.log(JSON.stringify(B.slice(0, 6)));
  if (which !== 'today') console.log('mobs', await p.evaluate(async () => (await import('/src/sampleBody.ts')).mobs(['woodbandit', 'banditmage'], 'defias_loose', 'gw_merc_sword', undefined, 60)));
  for (const [k, zoom] of [[4, 1], [4, .42], [5, .6]]) { const c = B[k]; if (!c) continue; await go(c.x - 1, c.z + 3.5, 0, zoom); for (let i = 0; i < 7; i++) { await nap(550); await snap(`fight${k}${zoom * 100}_${i}`); if (i % 2) await p.evaluate(i => { try { __cast(['thunderclap', 'cleave', 'cleave'][i % 3]); } catch { } }, i); } }
}
if (what.includes('doll')) { await p.evaluate(() => __char()); await nap(2500); console.log('doll', await p.evaluate(async w => (await import('/src/sampleBody.ts')).doll(w, 'gw_crusaders_glory', 'gw_draconian_deflector'), which)); await nap(700); await snap('doll'); }
if (what.includes('bandits') && which !== 'today') console.log('short of', await p.evaluate(() => __short()));
await b.close(); await vite.close(); process.exit(0);
