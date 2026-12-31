// WoW's own model of anything, turned right round: eight views, large, on one picture. The way to look at whatever is made after WoW
// (docs/expansions.md, Looking): never one picture from the front, never an icon or a thumbnail.
//
//   node scripts/wow-look/turn.cjs <out dir> <jobs.json> [port]
//
// jobs.json is a list of { name, what, id, race, items, zoom, part }:
//   what: 'npc'      id its display id (cmangos's creature_template, DisplayId1 to 4)
//         'item'     a weapon or shield, id its display id
//         'helm' or 'shoulder', by itself
//         'worn'     items on a black figure: items [[slot, display id], ...] (1 head, 3 shoulders, 5 chest, 20 robe, 6 waist, 7 legs, 8 feet, 9 wrists, 10 hands),
//                    id its race and sex (1 a Human man, 2 woman, 3 Orc man ... : (race - 1) * 2 + 1, + 1 for a woman)
//   part: 'whole' (the default), 'up' (head to belt), 'low' (belt to boots), 'top' (head and shoulders), or a list of them: a picture each.
// An NPC is shown as they were up to Wrath: today's WoW has remade many (Hogger, gnolls, dragons) in a later look we don't follow (NEW=1 shows that one).
// Made as <out dir>/<name>-<part>.jpg, 2000 by 1000. What's fetched is kept in /tmp/wow-look-old (CACHE), so a second look is quick; a picture that's there already isn't taken again (AGAIN=1 does).
// WoW's pictures never go into this repo. Three of these at once is as many as four cores bear.
const fs = require('fs'), http = require('http'), path = require('path'), { execFile, execFileSync } = require('child_process');
const { chromium } = require('module').createRequire(fs.existsSync('/opt/node22/lib/node_modules/') ? '/opt/node22/lib/node_modules/' : __filename)('playwright');
const [, , out, jobs, port = '5431'] = process.argv, OLD = !process.env.NEW, CACHE = process.env.CACHE ?? (OLD ? '/tmp/wow-look-old' : '/tmp/wow-look');
fs.mkdirSync(CACHE, { recursive: true }); fs.mkdirSync(out, { recursive: true });
const jq = path.join(CACHE, 'jquery.js');
if (!fs.existsSync(jq)) { execFileSync('npm', ['pack', '--silent', 'jquery@3.7.1'], { cwd: CACHE }); execFileSync('tar', ['xzf', 'jquery-3.7.1.tgz', '--strip-components=2', 'package/dist/jquery.min.js'], { cwd: CACHE }); fs.renameSync(path.join(CACHE, 'jquery.min.js'), jq); }
const KIND = { npc: 8, item: 3, shoulder: 4, helm: 2, worn: 16 }, TYPES = { js: 'text/javascript', json: 'application/json', webp: 'image/webp', png: 'image/png' };
const PAGE = `<!doctype html><body style="margin:0;background:#59606c"><div id=v style="width:1000px;height:1000px"></div><script src=/jq.js></script><script>
window.WH={debug(){},defaultAnimation:'Stand',WebP:{getImageExtension:()=>'.webp'},Wow:{Item:{}}};window.CONTENT='/modelviewer/live/'</script><script src=/modelviewer/live/viewer/viewer.min.js></script>`;
const waiting = {};
http.createServer((q, r) => {
  const u = q.url.split('?')[0];
  if (u === '/') return r.end(PAGE);
  if (u === '/jq.js') return r.end(fs.readFileSync(jq));
  const file = path.join(CACHE, u.replace(/[^\w.]/g, '_'));
  const send = () => { if (fs.existsSync(file)) { r.setHeader('content-type', TYPES[u.split('.').pop()] ?? 'application/octet-stream'); r.end(fs.readFileSync(file)); } else { r.statusCode = 404; r.end(); } };
  if (fs.existsSync(file)) return send();
  // (an old model may be in one of the viewer's other branches only)
  (waiting[u] ??= (async () => {
    for (const branch of [...(OLD && /meta\/npc/.test(u) ? ['wrath', 'classic'] : []), u.split('/')[2], 'live', 'wrath', 'classic', 'tbc', 'cata']) {
      const from = u.replace(/^\/modelviewer\/[^/]+/, '/modelviewer/' + branch), part = `${file}.${port}`;
      if (await new Promise(ok => execFile('curl', ['-sf', '--retry', '2', '-o', part, 'https://wow.zamimg.com' + from], e => ok(!e)))) { fs.renameSync(part, file); break; }
    }
  })()).then(send);
}).listen(+port);
const ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
(async () => {
  let browser = await chromium.launch({ args: ARGS });
  for (const { name, what = 'npc', id, items, zoom = 1, part = 'whole' } of JSON.parse(fs.readFileSync(jobs))) {
    if ([part].flat().every(p => fs.existsSync(path.join(out, `${name}-${p}.jpg`))) && !process.env.AGAIN) { console.log(name, 'have'); continue; }
    if (!browser.isConnected()) browser = await chromium.launch({ args: ARGS });
    const page = await browser.newPage({ viewport: { width: 1000, height: 1000 } });
    try {
      await page.goto(`http://localhost:${port}/`);
      await page.evaluate(([type, id, items]) => { window.mv = new ZamModelViewer({ type: 2, contentPath: '/modelviewer/live/', container: $('#v'), aspect: 1, hd: true, background: '', models: { id, type }, ...(items ? { items, charCustomization: { options: [] } } : {}) }); }, [KIND[what], id, items]);
      await page.waitForFunction(() => { try { return mv.method('isLoaded'); } catch { return false; } }, { timeout: 120000 }); await page.waitForTimeout(2000);
      const [far, up] = await page.evaluate(() => [mv.renderer.distance, mv.renderer.target[2]]);
      for (const p of [part].flat()) {
        const views = [];
        for (let i = 0; i < 8; i++) {
          await page.evaluate(([a, d, z]) => { const r = mv.renderer; r.azimuth = a; r.zenith = 1.45; r.distance = d; r.target[2] = z; }, [(4.712 + i * Math.PI / 4) % (2 * Math.PI), far * ({ up: 0.6, low: 0.6, top: 0.46 }[p] ?? 1) / zoom, up + far * ({ up: 0.115, low: -0.115, top: 0.165 }[p] ?? 0)]);
          await page.waitForTimeout(180); views.push((await page.screenshot({ type: 'png' })).toString('base64'));
        }
        const sheet = await browser.newPage({ viewport: { width: 2000, height: 1000 } });
        await sheet.setContent('<body style="margin:0;font-size:0">' + views.map(v => `<img width=500 height=500 src="data:image/png;base64,${v}">`).join('')); await sheet.waitForTimeout(300);
        await sheet.screenshot({ path: path.join(out, `${name}-${p}.jpg`), type: 'jpeg', quality: 90 }); await sheet.close();
      }
      console.log(name, 'ok');
    } catch (e) { console.log(name, 'FAILED', String(e).split('\n')[0].slice(0, 160)); }
    await page.close().catch(() => {});
  }
  await browser.close(); process.exit();
})();
