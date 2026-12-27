// What mobs do when they're left alone, as contact sheets (habits.html, src/habits.ts), for checking by eye.
//   node scripts/habits.mjs audit        -> every kind that has any put through all of its own; notes what it can't do, or what goes into the ground
//   OUT=<dir> node scripts/habits.mjs [type:habit,type:habit ...] [frames]      -> <dir>/habits-<n>.png, eight rows to a sheet
import { spawn } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import { createServer } from 'node:net';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright'); // (the one installed globally, with its browser)

const rows = process.argv[2].split(','), frames = process.argv[3] ?? '7', out = process.env.OUT ?? 'shots/habits', tag = process.env.TAG ?? 'habits'; mkdirSync(out, { recursive: true });
const port = await new Promise(res => { const s = createServer().listen(0, () => { const p = s.address().port; s.close(() => res(p)); }); });
const vite = spawn('npx', ['vite', '--port', String(port), '--strictPort', '--host', '127.0.0.1'], { detached: true, stdio: 'ignore' });
try {
  for (let i = 0; i < 120; i++) { try { await fetch(`http://127.0.0.1:${port}/`); break; } catch { await new Promise(r => setTimeout(r, 500)); } }
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  if (rows[0] === 'audit') await Promise.all([0, 1, 2].map(async k => { const pg = await b.newPage(); await pg.goto(`http://127.0.0.1:${port}/habits.html?audit=${k}/3`); await pg.waitForFunction('window.__ready || window.__error', null, { timeout: 240000 }); console.log((await pg.evaluate('window.__note')).join('\n'), await pg.evaluate('window.__error') ?? ''); }));
  else for (let i = 0; i < rows.length; i += 8) {
    const l = rows.slice(i, i + 8), pg = await b.newPage({ viewport: { width: 190 * Number(frames), height: 190 * l.length } });
    await pg.goto(`http://127.0.0.1:${port}/habits.html?who=${l}&frames=${frames}&turn=${process.env.TURN ?? 0.75}&n=${process.env.N ?? 4}&high=${process.env.HIGH ?? 0.45}`);
    await pg.waitForFunction('window.__ready || window.__error', null, { timeout: 240000 });
    const err = await pg.evaluate('window.__error'); if (err) throw new Error(err);
    console.log((await pg.evaluate('window.__note')).join('\n')); const path = `${out}/${tag}-${i / 8}.png`; await pg.screenshot({ path }); console.log(path); await pg.close();
  }
  await b.close();
} finally { try { process.kill(-vite.pid); } catch { /* gone already */ } }
