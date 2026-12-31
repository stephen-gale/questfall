// Our companions under WoW's own models of them, both turned right round in eight views:   node scripts/companions/look.cjs <out dir> <WoW's turns dir> <pet>[=<body>[:<coat>[:<clip>[:<share of it>]]]] ...
// The turns are <pet>.jpg there (turn.cjs). Needs the dev server: npx vite --port 5199 (PORT=). A row of four views a line: WoW's two lines, then ours.
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'); const [, , out, wow, ...jobs] = process.argv;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage(), q = await b.newPage({ viewport: { width: 1600, height: 1600 } }); p.on('pageerror', e => console.log('page:', String(e).slice(0, 300)));
  await p.goto(`http://127.0.0.1:${process.env.PORT || 5199}/companions.html?turn`); await p.waitForFunction(() => !!window.__turn, null, { timeout: 90000 });
  for (const j of jobs) {
    const [pet, what = ''] = j.split('='), [body = '', coat = '', clip = 'Idle', at = '0.2'] = what.split(':');
    try {
      const r = await p.evaluate(a => window.__turn(...a), [body || `comp_${pet}`, coat, clip || 'Idle', +at]), f = path.join(wow, `${pet}.jpg`), ref = fs.existsSync(f) ? `data:image/jpeg;base64,${fs.readFileSync(f).toString('base64')}` : '';
      await q.setContent('<body style="margin:0;background:#59606c"></body>');
      // (each cut to what's drawn, all eight views alike, so a small figure in a wide picture is seen as large as ours)
      await q.evaluate(async ([ref, ours]) => {
        const load = s => new Promise(k => { const i = new Image(); i.onload = () => k(i); i.src = s; });
        const put = async (src, at) => {
          if (!src) return; const i = await load(src), c = document.createElement('canvas'), n = at ? 8 : 4, W = i.width / n; c.width = i.width; c.height = i.height; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(i, 0, 0);
          let x0 = W, x1 = 0, y0 = W, y1 = 0; for (let v = 0; v < 8; v++) { const ox = at ? v * W : (v % 4) * W, oy = at ? 0 : (v >> 2) * W, d = g.getImageData(ox, oy, W, W).data; for (let y = 2; y < W - 2; y += 2) for (let x = 2; x < W - 2; x += 2) { const k = (y * W + x) * 4; if (Math.abs(d[k] - 89) + Math.abs(d[k + 1] - 96) + Math.abs(d[k + 2] - 108) > 60) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } } }
          const s = Math.max(x1 - x0, y1 - y0) * 1.04, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2; const o = document.createElement('canvas'); o.width = 1600; o.height = 800; o.style.display = 'block'; const h = o.getContext('2d'); h.fillStyle = '#59606c'; h.fillRect(0, 0, 1600, 800);
          for (let v = 0; v < 8; v++) { const ox = at ? v * W : (v % 4) * W, oy = at ? 0 : (v >> 2) * W, sx = Math.max(0, cx - s / 2), sy = Math.max(0, cy - s / 2), w = Math.min(s, W - sx), t = Math.min(s, W - sy); h.drawImage(c, ox + sx, oy + sy, w, t, (v % 4) * 400 + (sx - cx + s / 2) / s * 400, (v >> 2) * 400 + (sy - cy + s / 2) / s * 400, w / s * 400, t / s * 400); }
          h.fillStyle = '#fff'; h.font = '18px sans-serif'; h.fillText(at ? 'ours' : 'WoW', 8, 20); document.body.append(o);
        }; await put(ref, 0); await put(ours, 1);
      }, [ref, r.png]);
      await q.screenshot({ path: path.join(out, `${pet}${clip && clip !== 'Idle' ? '-' + clip + at : ''}.jpg`), type: 'jpeg', quality: 88, fullPage: true, clip: ref ? undefined : { x: 0, y: 0, width: 1600, height: 800 } }); console.log(pet, r.tris, 'tris', r.clips.join(' '), 'size', r.size.join(' x '));
    } catch (e) { console.log('FAIL', j, String(e).slice(0, 300)); }
  }
  await b.close();
})();
