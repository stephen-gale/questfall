// node shot.mjs <out dir> <json list of [name, fn, args]>
import { createRequire } from 'node:module'; import { writeFileSync, readFileSync } from 'node:fs';
const r = createRequire('/home/user/questfall/package.json'); const { createServer } = await import(r.resolve('vite').replace(/index\.cjs$/, 'dist/node/index.js'));
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
process.chdir('/home/user/questfall');
const [, , out, list, pageName = 'gear.html', g = 'gear'] = process.argv;
const vite = await createServer({ root: '/home/user/questfall', server: { port: 5300, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: 'node_modules/.vite-sample' }); await vite.listen();
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage(); p.on('pageerror', e => console.error('ERR', e.message)); p.on('console', m => m.type() !== 'debug' && console.log(m.text().slice(0, 400)));
await p.goto(`http://127.0.0.1:5300/${pageName}`); await p.waitForFunction(`window.${g}`, null, { timeout: 90000 });
for (const [name, fn, args] of JSON.parse(readFileSync(list, 'utf8'))) {
  const url = await p.evaluate(([g, fn, args]) => window[g][fn](...args), [g, fn, args]); if (typeof url === 'string' && url.startsWith('data:')) writeFileSync(`${out}/${name}.png`, Buffer.from(url.split(',')[1], 'base64')); else console.log(name, JSON.stringify(url));
}
await b.close(); await vite.close(); process.exit(0);
