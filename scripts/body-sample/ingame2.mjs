import { createRequire } from 'node:module'; import { mkdirSync } from 'node:fs';
const r = createRequire('/home/user/questfall/package.json'); const { createServer } = await import(r.resolve('vite').replace(/index\.cjs$/, 'dist/node/index.js')); const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
process.chdir('/home/user/questfall'); const out = '/home/user/work/ig'; mkdirSync(out, { recursive: true });
const vite = await createServer({ root: '/home/user/questfall', server: { port: 5301, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: 'node_modules/.vite-sample' }); await vite.listen();
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
const c = await b.newContext({ viewport: { width: 393, height: 744 }, deviceScaleFactor: 2, serviceWorkers: 'block' }), p = await c.newPage(); p.on('pageerror', e => console.log('ERR', String(e).slice(0, 300)));
const nap = ms => new Promise(r => setTimeout(r, ms)), U = 'http://127.0.0.1:5301/#autotest';
await p.goto(U); await p.evaluate(() => { localStorage.setItem('laststand-character', JSON.stringify({ cls: 'knight', level: 25, cap60: true, xpScale: 10, name: 'Test', welcomed: true, questNudged: true, mogCard: true, hints: ['mash', 'move', 'smithy'] })); }); await p.reload();
await p.waitForFunction(() => document.querySelector('#go') || (window.__game && __game()), null, { timeout: 90000 }); await nap(1500); await p.evaluate(() => document.querySelector('#go')?.click()); await p.waitForFunction(() => window.__game && __game() && !document.querySelector('#overlay').classList.contains('on'), null, { timeout: 90000 }).catch(() => console.log('no start'));
await nap(3000);
await p.evaluate(()=>__fly('plains')); await p.waitForFunction(()=>__zone().kind==='plains',null,{timeout:60000}); await nap(3000);
const spots = await p.evaluate(() => { const z=__zone(), f=Object.keys(z); const c=z.camps.map(c=>({x:c.x,z:c.z})); return { f, start:z.start, c: c.slice(0,12) }; }); console.log(JSON.stringify(spots));
const today = {shoulders:[25,null,0,'blue'],chest:[25,null,0,'blue'],wrists:[25,null,0,'blue'],hands:[25,null,0,'blue'],waist:[25,null,0,'blue'],legs:[25,null,0,'blue'],feet:[25,null,0,'blue'],main:'@crusaders_glory',shield:'@draconian_deflector'};
await p.evaluate(async t=>{const m=await import('/src/gearShots.ts'); __view.dress(m.wornOf('knight',t),'shield');},today); await nap(3000);
const S=spots.start, C=spots.c[3]; const run=async tag=>{
 for (const [n,x,z,zoom] of [['open',S.x+ +(process.argv[2]||14),S.z+ +(process.argv[3]||22),1],['close',S.x+ +(process.argv[2]||14),S.z+ +(process.argv[3]||22),.42]]) {
  await p.evaluate(([x,z,zo])=>{__set(g=>{g.player.hp=g.player.maxHp=1e7;g.player.facing=0.35;g.enemies.length=0;});__tp(x,z);__set(g=>{g.player.facing=0.35});__view.zoom=zo;},[x,z,zoom]); await nap(1800); await p.screenshot({path:`${out}/${n}-${tag}.png`}); }
 await p.evaluate(([x,z])=>{__view.zoom=1;__tp(x,z);},[C.x,C.z+3]); for(let i=0;i<4;i++){await nap(700);await p.screenshot({path:`${out}/fight${i}-${tag}.png`});} };
await run('today'); await p.evaluate(async()=>{const m=await import('/src/sampleBody.ts');return m.swap('scarlet','gw_crusaders_glory','gw_draconian_deflector')}); await run('new');
await b.close(); await vite.close(); process.exit(0);
