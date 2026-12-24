// Which version of each shared body everyone who stands on it was built from (src/ui/kin.ts, checked by kin.test.ts).
//   node scripts/kin.mjs           says whose body has changed since, and everyone to be built again from it
//   node scripts/kin.mjs sheet <dir> [body ...]   pictures of everyone on a body beside whose it is, as the game draws them
//   node scripts/kin.mjs seal      once they are: writes the bodies' versions into src/ui/kin.json
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
const src = readFileSync('src/ui/kin.ts', 'utf8'), file = 'src/ui/kin.json';
const of = {};
for (const block of src.matchAll(/(?:WEARS|KIN): Record<string, string\[\]> = \{([\s\S]*?)\n\};/g)) for (const [, body, ids] of block[1].matchAll(/(\w+): \[([^\]]*)\]/g)) (of[body] ??= []).push(...ids.match(/\w+/g));
for (const [, id, body] of src.match(/RIDES[^{]*\{([^}]*)\}/)[1].matchAll(/(\w+): '(\w+)'/g)) (of[body] ??= []).push(id);
const now = Object.fromEntries(Object.keys(of).sort().map(b => [b, createHash('sha256').update(readFileSync(`public/models/${b}.glb`)).digest('hex').slice(0, 16)]));
if (process.argv[2] === 'seal') { writeFileSync(file, JSON.stringify(now, null, 1) + '\n'); console.log(`${Object.keys(now).length} bodies, ${Object.values(of).flat().length} on them`); }
else if (process.argv[2] === 'sheet') {
  const { spawn } = await import('node:child_process'), { createRequire } = await import('node:module'), { mkdirSync } = await import('node:fs');
  const { chromium } = createRequire(import.meta.url)('playwright'), [dir, ...only] = process.argv.slice(3), port = 5231; mkdirSync(dir, { recursive: true });
  const vite = spawn('npx', ['vite', '--port', String(port), '--strictPort', '--host', '127.0.0.1'], { detached: true, stdio: 'ignore' });
  try {
    for (let i = 0; i < 120; i++) { try { await fetch(`http://127.0.0.1:${port}/`); break; } catch { await new Promise(r => setTimeout(r, 500)); } }
    const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
    for (const [body, ids] of Object.entries(of).filter(([k]) => !only.length || only.includes(k))) for (let i = 0; i < ids.length; i += 8) {
      const p = await b.newPage(); p.on('pageerror', e => console.error(String(e))); await p.goto(`http://127.0.0.1:${port}/bosses.html`); await p.waitForFunction('!!window.__row');
      writeFileSync(`${dir}/${body}-${i / 8 + 1}.jpg`, Buffer.from((await p.evaluate(([k, l]) => window.__row(k, l), [body, ids.slice(i, i + 8)])).split(',')[1], 'base64')); await p.close();
    }
    await b.close();
  } finally { try { process.kill(-vite.pid); } catch { /* (gone already) */ } }
}
else {
  const was = JSON.parse(readFileSync(file, 'utf8')), changed = Object.keys(now).filter(b => was[b] !== now[b]);
  for (const b of changed) console.log(`${b} has changed: build again ${of[b].join(' ')}`);
  if (!changed.length) console.log('All up to date'); else process.exitCode = 1;
}
