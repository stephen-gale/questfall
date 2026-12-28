// Ours beside WoW's: node sheet.cjs <out dir> [dir of WoW's pictures, <Name>.jpg.png] [name ...], with `npx vite --port 5199` running. Each row: WoW's, ours stood, from the side, walking, eating or sat up, dead.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [out, pics = '', ...only] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), pg = await b.newPage({ viewport: { width: 1500, height: 1000 } });
  pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => m.type() === 'error' && console.log(m.text()));
  await pg.goto('http://localhost:5199/critters.html'); await pg.waitForFunction(() => window.__ready, null, { timeout: 60000 });
  const names = only.length ? only : await pg.evaluate(() => __names), rows = [];
  for (const n of names) {
    const shots = []; for (const [pose, turn] of [['stand', 0.7], ['stand', 1.57], ['walk', 1.2], ['eat', 1.2], ['sit', 0.9], ['dead', 0.7]]) shots.push(await pg.evaluate(([n, p, t]) => __shoot(n, p, t), [n, pose, turn]));
    const f = ['.jpg.png', '.png.png'].map(e => path.join(pics, n.replace(/ /g, '_').replace(/'/g, '') + e)).find(f => pics && fs.existsSync(f)); rows.push([n, f ? `data:image/png;base64,${fs.readFileSync(f).toString('base64')}` : '', shots]);
  }
  const per = 6; for (let i = 0; i < rows.length; i += per) {
    await pg.setContent(`<style>body{margin:0;background:#8d9a86;font:14px sans-serif;width:1470px}div{display:flex;height:205px;border-bottom:1px solid #444;align-items:center}img{width:205px;height:203px;object-fit:contain}b{width:30px;writing-mode:vertical-rl}</style>` + rows.slice(i, i + per).map(([n, w, s]) => `<div><b>${n}</b>${w ? `<img src="${w}">` : '<img>'}${s.map(x => `<img src="${x}">`).join('')}</div>`).join(''));
    await pg.screenshot({ path: `${out}/sheet${i / per}.jpg`, type: 'jpeg', quality: 85, fullPage: true });
  }
  await b.close(); console.log(rows.length, 'critters');
})();
