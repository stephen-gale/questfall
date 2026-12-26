// Every kind of enemy's moves measured and drawn (src/clipAudit.ts): shots/clipaudit/audit.json and a sheet of pictures
// for every 12 kinds.   node scripts/clipAudit.mjs [id,id,...]    (NODRAW=1: only the figures; PORT=: a dev server already running)
// GAITS=1: how each covers the ground and lies on it written into src/ui/gaits.ts, for the kinds asked for (all, if none).
import { spawn } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:net';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');

const out = process.env.OUT ?? 'shots/clipaudit', draw = !process.env.NODRAW, PER = 12;
mkdirSync(out, { recursive: true });
const port = process.env.PORT ?? await new Promise(res => { const s = createServer().listen(0, () => { const p = s.address().port; s.close(() => res(p)); }); });
const vite = process.env.PORT ? null : spawn('npx', ['vite', '--port', String(port), '--strictPort', '--host', '127.0.0.1'], { detached: true, stdio: 'ignore' });
try {
  for (let i = 0; i < 120; i++) { try { await fetch(`http://127.0.0.1:${port}/`); break; } catch { await new Promise(r => setTimeout(r, 500)); } }
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const open = async () => { const pg = await b.newPage({ viewport: { width: 1920, height: 120 * PER } }); pg.on('pageerror', e => console.error(String(e))); await pg.goto(`http://127.0.0.1:${port}/clipaudit.html`); await pg.waitForFunction('window.__ready', null, { timeout: 180000 }); return pg; };
  const first = await open(), ids = process.argv[2] ? process.argv[2].split(',') : await first.evaluate('window.__ids'), done = [], jobs = [];
  await first.close();
  for (let i = 0; i < ids.length; i += PER) jobs.push(i);
  // (A few pages side by side, each a fresh one now and then, for its memory.)
  const work = async () => {
    let pg = null, n = 0;
    for (let i; (i = jobs.shift()) !== undefined; n++) {
      if (n % 6 === 0) { await pg?.close(); pg = await open(); }
      done[i / PER] = await pg.evaluate(([p, d]) => window.__audit(p, d), [ids.slice(i, i + PER), draw]);
      if (draw) await pg.screenshot({ path: `${out}/sheet-${String(i / PER).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 82 });
    }
    await pg?.close();
  };
  await Promise.all([work(), work(), work()]);
  const all = done.flat();
  writeFileSync(`${out}/audit.json`, JSON.stringify(all, null, 1));
  if (process.env.GAITS) {
    const file = 'src/ui/gaits.ts', was = readFileSync(file, 'utf8'), rows = new Map([...was.matchAll(/^  (\w+): (\{.*\}),$/gm)].map(m => [m[1], m[2]]));
    for (const x of all) if (x.gait) rows.set(x.id, `{ walk: ${x.gait.walk}, jog: ${x.gait.jog}, run: ${x.gait.run}, dips: ${x.gait.dips ? `[${x.gait.dips.join(', ')}]` : 'null'}, lie: ${x.gait.lie}, lie2: ${x.gait.lie2}, lean: ${x.gait.lean}${x.gait.bare ? ', bare: true' : ''} }`);
    writeFileSync(file, `${was.slice(0, was.indexOf('= {') + 3)}\n${[...rows].sort().map(([k, v]) => `  ${k}: ${v},`).join('\n')}\n};\n`);
  }
  for (const x of all) if (x.error) console.error(x.id, x.error);
  console.log(`${all.length} kinds in ${out}`);
  await b.close();
} finally { if (vite) process.kill(-vite.pid); }
