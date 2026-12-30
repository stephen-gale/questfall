// Ours beside WoW's, turned round the same way: anyone drawn on the players' figure (a villain, a champion, a crew, a boss drawn as a person), or a player in anything.
//
//   node scripts/wow-look/ours.mjs <WoW's sheets, made by turn.cjs> <out dir> <jobs.json>
//   node scripts/wow-look/ours.mjs serve [port]        stays up, so each look takes a few seconds; the first form uses it by itself if it's there
//
// jobs.json: a list of { name, person } (person: their WoW name, as in villainPeople.ts or foePeople.ts, or a whole Person of costume.ts) or { name, hero: { cls, race, sex, worn: { slot: '=plate205' }, style } }
// (what gear.html's `gear.hero` takes: src/gearShots.ts). WoW's 8 views stand above ours in <out dir>/<name>.jpg, 2000 px wide, if <WoW's sheets>/<name>-whole.jpg is there.
// `front: true`: ours alone, from in front and behind. `fresh: true` on the first job reads every model again (after one has been made anew).
import { createServer } from 'vite'; import { createRequire } from 'module'; import http from 'http'; import { readFileSync, mkdirSync, existsSync } from 'fs'; import path from 'path'; import sharp from 'sharp';
const [, , a, b, c] = process.argv, PORT = +(process.env.LOOK ?? (a === 'serve' && b) ?? 0) || 5790, GREY = '#59606c';

async function studio(port) {
  const { chromium } = createRequire(existsSync('/opt/node22/lib/node_modules/') ? '/opt/node22/lib/node_modules/' : import.meta.url)('playwright');
  const vite = await createServer({ server: { port, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: 'node_modules/.vite-look' }); await vite.listen();
  const { VILLAIN_PEOPLE } = await vite.ssrLoadModule('/src/ui/villainPeople.ts'), { FOE_PEOPLE } = await vite.ssrLoadModule('/src/ui/foePeople.ts');
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  let page, drawn = 0;
  const open = async () => { await page?.close(); page = await browser.newPage(); drawn = 0; await page.goto(`${vite.resolvedUrls.local[0]}gear.html`); await page.waitForFunction('window.gear', null, { timeout: 60000 }); };
  const one = async (theirs, out, { name, person, hero, front, fresh }) => {
    try {
      if (!page || fresh || ++drawn > 60) await open();
      const p = typeof person === 'string' ? VILLAIN_PEOPLE[person] ?? FOE_PEOPLE[person] : person; if (person && !p) throw new Error('nobody called that');
      const turns = front ? [Math.PI] : [1, 2, 3, 4, 5, 6, 7].map(i => i * Math.PI / 4), n = turns.length + 1;
      const args = { ...(p ? { cls: p.cls, race: p.race, sex: p.sex, person: p, worn: {} } : hero), w: 700, h: 700, yaw: 0, turns };
      const strip = Buffer.from((await page.evaluate(o => window.gear.hero(o), args)).split(',')[1], 'base64'), T = path.join(theirs, `${name}-whole.jpg`), top = !front && existsSync(T) ? 1000 : 0, put = top ? [{ input: T, left: 0, top: 0 }] : [];
      for (let i = 0; i < n; i++) put.push({ input: await sharp(strip).extract({ left: i * 700, top: 0, width: 700, height: 700 }).resize(500, 500).toBuffer(), left: i % 4 * 500, top: top + Math.floor(i / 4) * 500 });
      await sharp({ create: { width: Math.min(4, n) * 500, height: top + Math.ceil(n / 4) * 500, channels: 3, background: GREY } }).composite(put).jpeg({ quality: 88 }).toFile(path.join(out, `${name}.jpg`));
      return `${name} ok`;
    } catch (e) { page = undefined; return `${name} FAILED ${e.message.split('\n')[0].slice(0, 200)}`; }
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
