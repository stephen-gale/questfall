// The armour's own site: questfall-armour's workflow runs this from the live game's commit (docs/armour-site.md).
//   node scripts/armour-site.mjs <out dir>     models/wear and models/tiers gzipped into it, and list.json, each one's hash as vite.config.ts makes them
import { createHash } from 'node:crypto';
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
const out = process.argv[2], list = {}; let bytes = 0;
for (const dir of ['models/wear', 'models/tiers']) {
  mkdirSync(`${out}/${dir}`, { recursive: true });
  for (const f of readdirSync(`public/${dir}`)) {
    const b = readFileSync(`public/${dir}/${f}`), z = f.endsWith('.glb') ? gzipSync(b, { level: 9 }) : b;
    list[`${dir}/${f}`] = createHash('sha1').update(b).digest('hex').slice(0, 10); bytes += z.length;
    writeFileSync(`${out}/${dir}/${f}`, z);
  }
}
writeFileSync(`${out}/list.json`, JSON.stringify(list));
writeFileSync(`${out}/index.html`, '<!doctype html><title>Questfall</title><a href="../questfall/">Questfall</a>');
console.log(`${Object.keys(list).length} files, ${Math.round(bytes / 1e6)} MB`);
if (bytes > 950e6) { console.error('Over what GitHub Pages holds: move some to another site.'); process.exit(1); }
