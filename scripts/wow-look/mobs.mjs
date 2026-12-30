// Ours beside WoW's, turned round the same way: any boss or mob with a body of its own (ours.mjs is for those dressed on the players' figure).
//
//   node scripts/wow-look/mobs.mjs <WoW's sheets, made by turn.cjs, or -> <out dir> <id ...>     id[:up|low][@clip,seconds][=another model]
//
// WoW's eight views (<WoW's sheets>/<id>-<part>.jpg) stand above ours in <out dir>/<id>.jpg, 2000 px wide. Models are read from public/ as they are now.
import { createServer } from 'vite'; import { createRequire } from 'module'; import { readFileSync, mkdirSync, existsSync } from 'fs'; import path from 'path'; import sharp from 'sharp';
const [, , theirs, out, ...ids] = process.argv; mkdirSync(out, { recursive: true });
const { chromium } = createRequire(existsSync('/opt/node22/lib/node_modules/') ? '/opt/node22/lib/node_modules/' : import.meta.url)('playwright');
// (vite lists public/ once as it starts: a model made since is read here)
const models = { name: 'models', configureServer: v => { v.middlewares.use((q, r, next) => { const u = decodeURIComponent(q.url.split('?')[0]), at = u.indexOf('/models/'), f = at < 0 ? '' : path.resolve('public' + u.slice(at)); if (f && existsSync(f)) r.end(readFileSync(f)); else next(); }); } };
const vite = await createServer({ plugins: [models], server: { port: 5800 + process.pid % 150, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: process.env.VITE_CACHE ?? 'node_modules/.vite-look' }); await vite.listen();
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
let page, n = 0; const open = async () => { await page?.close(); page = await browser.newPage(); await page.goto(`${vite.resolvedUrls.local[0]}bosses.html`); await page.waitForFunction('window.__turn', null, { timeout: 60000 }); };
for (const job of ids) {
  const [, id, part = 'whole', clip, at, model] = job.match(/^(\w+)(?::(\w+))?(?:@(\w+),([\d.]+))?(?:=(\w+))?$/), name = part === 'whole' ? id : `${id}-${part}`;
  try {
    if (!page || ++n % 15 === 0) await open();
    const ours = Buffer.from((await page.evaluate(([id, o]) => window.__turn(id, o), [id, { part, clip, at: at ? +at : 0.3, model }])).split(',')[1], 'base64'), T = path.join(theirs, `${id}-${part}.jpg`), top = existsSync(T);
    await sharp({ create: { width: 2000, height: top ? 2000 : 1000, channels: 3, background: '#59606c' } }).composite([...(top ? [{ input: T, left: 0, top: 0 }] : []), { input: ours, left: 0, top: top ? 1000 : 0 }]).jpeg({ quality: 88 }).toFile(path.join(out, `${name}.jpg`));
    console.log(name, 'ok');
  } catch (e) { page = undefined; console.log(name, 'FAILED', String(e.message).split('\n')[0].slice(0, 200)); }
}
await browser.close(); await vite.close(); process.exit();
