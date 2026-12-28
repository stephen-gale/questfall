// Heads close up, side by side: node scripts/heads.cjs out.jpg model ... (a rare as kind/Name; each from the front and the side, on the dev server: npx vite --port 5199)
const { chromium } = require('playwright');
(async () => {
  const [out, ...ids] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  p.on('pageerror', e => console.error(String(e))); await p.goto(`http://127.0.0.1:${process.env.PORT ?? 5199}/bosses.html`); await p.waitForFunction('!!window.__head');
  const shots = []; for (const id of ids) for (const t of [0.15, 0.95]) try { shots.push([id, await p.evaluate(([i, t]) => window.__head(i, t), [id, t])]); } catch (e) { console.log('FAIL', id, String(e).slice(0, 200)); }
  await p.setContent(`<body style="margin:0;background:#444;display:grid;grid-template-columns:repeat(4,400px)">${shots.map(([n, u]) => `<div style="position:relative;color:#fff;font:14px sans-serif"><img src="${u}" width=400 height=400><b style="position:absolute;left:6px;top:4px">${n}</b></div>`).join('')}`);
  await p.waitForTimeout(300); await p.screenshot({ path: out, fullPage: true, type: 'jpeg', quality: 88 }); await b.close();
})();
