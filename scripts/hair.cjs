// Heads dressed by hand, front and side, on the dev server (npx vite --port 5199): node scripts/hair.cjs out.jpg people.json [turns] [columns]
// (PX=600: each that many pixels; WIDE=0.8: closer, 1.75: to the feet; CLIP=Running_A AT=0.2: that far into another move) people.json: [["caption", { cls, race, sex, worn: {}, ... }], ...] (a `Person`, src/ui/costume.ts)
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [out, file, turns = '0.15,0.95', cols = '3'] = process.argv.slice(2), all = JSON.parse(fs.readFileSync(file, 'utf8')), T = turns.split(',').map(Number), N = Math.min(4, all.length), got = [];
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  await Promise.all(Array.from({ length: N }, async (_, w) => {
    const p = await b.newPage({ viewport: { width: 400, height: 400 } }); p.on('pageerror', e => console.log(String(e).slice(0, 400))); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 400)));
    await p.goto(`http://127.0.0.1:${process.env.PORT ?? 5199}/bosses.html?px=${+(process.env.PX ?? 300)}&clip=${process.env.CLIP ?? 'Idle'}&at=${process.env.AT ?? 0.3}`); await p.waitForFunction('!!window.__groomed');
    for (let i = w; i < all.length; i += N) try { got[i] = await p.evaluate(([a, t, z]) => window.__groomed(a, t, z), [all[i][1], T, +(process.env.WIDE ?? 1)]); } catch (e) { console.log('FAIL', all[i][0], String(e).slice(0, 300)); }
  }));
  const H = +(process.env.PX ?? 300), W = H * T.length, p = await b.newPage({ viewport: { width: W * cols, height: 400 } });
  await p.setContent(`<body style="margin:0;background:#2b3038;display:grid;grid-template-columns:repeat(${cols},${W}px)">${all.map(([n], i) => `<div style="position:relative;color:#fff;font:600 17px sans-serif"><img src="${got[i]}" width=${W} height=${H} style="display:block"><b style="position:absolute;left:6px;top:4px;text-shadow:0 0 4px #000">${n}</b></div>`).join('')}`);
  await p.waitForTimeout(300); await p.screenshot({ path: out, fullPage: true, type: 'jpeg', quality: 88 }); await b.close();
})();
