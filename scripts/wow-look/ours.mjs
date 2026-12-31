// Ours beside WoW's, turned round the same way: anyone drawn on the players' figure (a villain, a champion, a crew, a boss drawn as a person), or a player in anything.
//
//   node scripts/wow-look/ours.mjs <WoW's sheets, made by turn.cjs> <out dir> <jobs.json>
//   node scripts/wow-look/ours.mjs serve [port]        stays up, so each look takes a few seconds; the first form uses it by itself if it's there
//
// jobs.json: a list of { name, person } (person: their WoW name, as in villainPeople.ts or foePeople.ts, or a whole Person of costume.ts) or { name, hero: { cls, race, sex, worn: { slot: '=plate205' }, style } }
// (what gear.html's `gear.hero` takes: src/gearShots.ts). WoW's 8 views stand above ours in <out dir>/<name>.jpg, 2000 px wide, if <WoW's sheets>/<name>-whole.jpg is there.
// `up: true`: the head and shoulders, larger, under <name>-top.jpg (turn.cjs's `part: ['top']`): for a helm or a pair of shoulders.
// `held: true`: with what they hold too, which leaves less room for them. `front: true`: ours alone, from in front and behind. `fresh: true` on the first job reads every model again (after one has been made anew).
import { createServer } from 'vite'; import { createRequire } from 'module'; import http from 'http'; import { readFileSync, mkdirSync, existsSync } from 'fs'; import path from 'path'; import sharp from 'sharp';
const [, , a, b, c] = process.argv, PORT = +(process.env.LOOK ?? (a === 'serve' && b) ?? 0) || 5790, GREY = '#59606c';

async function studio(port) {
  const { chromium } = createRequire(existsSync('/opt/node22/lib/node_modules/') ? '/opt/node22/lib/node_modules/' : import.meta.url)('playwright');
  // (vite lists public/ once as it starts: a model made since is read here)
  const models = { name: 'models', configureServer: v => { v.middlewares.use((q, r, next) => { const u = decodeURIComponent(q.url.split('?')[0]), at = u.indexOf('/models/'), f = at < 0 ? '' : path.resolve('public' + u.slice(at)); if (f && existsSync(f)) r.end(readFileSync(f)); else next(); }); } };
  const vite = await createServer({ plugins: [models], server: { port, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: 'node_modules/.vite-look' }); await vite.listen();
  const { VILLAIN_PEOPLE } = await vite.ssrLoadModule('/src/ui/villainPeople.ts'), { FOE_PEOPLE } = await vite.ssrLoadModule('/src/ui/foePeople.ts');
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  let page, drawn = 0;
  const open = async () => { await page?.close(); page = await browser.newPage(); drawn = 0; await page.goto(`${vite.resolvedUrls.local[0]}gear.html`); await page.waitForFunction('window.gear', null, { timeout: 60000 }); };
  const one = async (theirs, out, { name, person, hero, front, fresh, held, up }) => {
    try {
      if (!page || fresh || ++drawn > 20) await open();
      let p = typeof person === 'string' ? VILLAIN_PEOPLE[person] ?? FOE_PEOPLE[person] : person; if (person && !p) throw new Error('nobody called that');
      if (p && !held) p = { ...p, worn: Object.fromEntries(Object.entries(p.worn).filter(([k]) => !['main', 'off', 'two', 'ranged', 'shield', 'quiver'].includes(k))) };
      const turns = front ? [Math.PI] : [1, 2, 3, 4, 5, 6, 7].map(i => i * Math.PI / 4), n = turns.length + 1, W = up ? 1000 : 700;
      const args = { ...(p ? { cls: p.cls, race: p.race, sex: p.sex, person: p, worn: {} } : hero), w: W, h: W, yaw: 0, turns };
      const strip = Buffer.from((await page.evaluate(o => window.gear.hero(o), args)).split(',')[1], 'base64'), T = path.join(theirs, `${name}-${up ? 'top' : 'whole'}.jpg`), top = !front && existsSync(T) ? 1000 : 0, put = top ? [{ input: T, left: 0, top: 0 }] : [];
      // (as large as they'll go: the same square cut out of every view)
      const { data, info } = await sharp(strip).extractChannel(3).raw().toBuffer({ resolveWithObject: true }); let [x0, x1, y0, y1] = [W, 0, W, 0];
      for (let y = 0; y < info.height; y += 2) for (let x = 0; x < info.width; x += 2) if (data[y * info.width + x] > 40) { x0 = Math.min(x0, x % W); x1 = Math.max(x1, x % W); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
      const side = Math.min(W, Math.max((y1 - y0) * (up ? 0.55 : 1), 2 * Math.max(W / 2 - x0, x1 - W / 2)) + 16), S = Math.round(side), L = Math.round((W - S) / 2), top_ = Math.max(0, Math.min(W - S, up ? y0 - 8 : Math.round((y0 + y1 - S) / 2)));
      for (let i = 0; i < n; i++) put.push({ input: await sharp(strip).extract({ left: i * W + L, top: top_, width: S, height: S }).resize(500, 500).toBuffer(), left: i % 4 * 500, top: top + Math.floor(i / 4) * 500 });
      await sharp({ create: { width: Math.min(4, n) * 500, height: top + Math.ceil(n / 4) * 500, channels: 3, background: GREY } }).composite(put).jpeg({ quality: 88 }).toFile(path.join(out, `${name}.jpg`));
      return `${name} ok`;
    } catch (e) { await page?.close().catch(() => {}); page = undefined; return `${name} FAILED ${e.message.split('\n')[0].slice(0, 200)}`; }
  };
  let line = Promise.resolve();
  return { look: (theirs, out, jobs) => { mkdirSync(out, { recursive: true }); return line = line.then(async () => { const said = []; for (const j of jobs) said.push(await one(theirs, out, j)); return said.join('\n'); }); }, close: async () => { await browser.close(); await vite.close(); } };
}

if (a === 'serve') {
  const s = await studio(PORT + 1);
  http.createServer((q, r) => { let t = ''; q.on('data', d => t += d); q.on('end', async () => { try { const { theirs, out, jobs } = JSON.parse(t); r.end(await s.look(theirs, out, jobs)); } catch (e) { r.end(String(e)); } }); }).listen(PORT, '127.0.0.1', () => console.log('ready'));
} else {
  const jobs = JSON.parse(readFileSync(c)), body = JSON.stringify({ theirs: path.resolve(a), out: path.resolve(b), jobs });
  const said = await new Promise(ok => { const q = http.request({ host: '127.0.0.1', port: PORT, method: 'POST' }, r => { let t = ''; r.on('data', d => t += d); r.on('end', () => ok(t)); }); q.on('error', () => ok(null)); q.end(body); });
  if (said !== null) console.log(said); else { const s = await studio(PORT + 5); console.log(await s.look(path.resolve(a), path.resolve(b), jobs)); await s.close(); }
}
