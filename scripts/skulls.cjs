// Each race's bare head measured (`Skull`, src/ui/hairdo.ts) into src/ui/skulls.ts, on the dev server (npx vite --port 5199): run again after a change to a race's face or head.
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader'] }), out = [], all = 'human orc dwarf nightelf deathless tauren gnome troll bloodelf draenei'.split(' ').flatMap(r => [[r, false], [r, true]]);
  await Promise.all([0, 1, 2, 3].map(async w => { const p = await b.newPage(); p.on('pageerror', e => console.log(String(e))); await p.goto(`http://127.0.0.1:${process.env.PORT ?? 5199}/bosses.html`); await p.waitForFunction('!!window.__skull'); for (let i = w; i < all.length; i += 4) out[i] = await p.evaluate(([r, s]) => window.__skull(r, s), all[i]); }));
  await b.close(); fs.writeFileSync(`${__dirname}/../src/ui/skulls.ts`, `// How far each race's bare head goes from its middle, measured by scripts/skulls.cjs: never by hand.\nimport type { Skull } from './hairdo';\nexport const SKULLS: Record<string, Skull> = {\n${all.map(([r, s], i) => `  ${r}_${s ? 'f' : 'm'}: { mid: ${out[i].mid}, r: [${out[i].r.join(', ')}] },\n`).join('')}};\n`);
})();
