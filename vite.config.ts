import { defineConfig, type Plugin } from 'vite';
import { createHash } from 'node:crypto';
import { readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join, relative } from 'node:path';
import { gzipSync } from 'node:zlib';

const BUILT_AT = new Date().toISOString();

/** The armour's own site (2026-12-29, Steve: "move some to a different repository": GitHub Pages holds 1 GB a site): the repo questfall-armour publishes models/wear
 *  and models/tiers of whatever game is live (scripts/armour-site.mjs, by the hour), with a list of them by their hash. A build leaves out what's there already, the
 *  same to the byte, and the game asks for it there (src/ui/asset.ts); what's new or changed comes with the game until that site has caught up, so neither waits for the other. */
const ARMOUR_SITE = process.env.ARMOUR_SITE ?? 'https://stephen-gale.github.io/questfall-armour/', there = new Set<string>();
async function armourSite(hashes: Record<string, string>) {
  if (!process.env.GITHUB_ACTIONS && !process.env.ARMOUR_SITE) return; // (a build at home holds everything)
  for (let tries = 0; tries < 4; tries++) {
    try {
      const r = await fetch(`${ARMOUR_SITE}list.json?${Date.now()}`);
      if (r.status === 404) return;
      if (!r.ok) throw new Error(`${r.status}`);
      for (const [p, h] of Object.entries(await r.json() as Record<string, string>)) if (hashes[p] === h) there.add(p);
      return console.log(`\n${there.size} files left to the armour's site`);
    } catch (e) { console.warn(`armour's site: ${e}`); await new Promise(f => setTimeout(f, 5000)); }
  }
}

/** `virtual:asset-hashes`: a short hash of every file in public/ (by its contents), built in, so the game asks for
 *  `models/knight.glb?v=1a2b3c4d` (src/ui/asset.ts) and the service worker can keep what's cached for good, fetching a
 *  file again only once it has changed (public/sw.js); `ELSEWHERE`, those on the armour's site. Empty while developing: nothing's cached then. */
function assetHashes(): Plugin {
  const ID = 'virtual:asset-hashes', RESOLVED = '\0' + ID;
  let build = false;
  return {
    name: 'asset-hashes',
    configResolved(c) { build = c.command === 'build' && !c.mode.includes('test'); },
    resolveId(id) { return id === ID ? RESOLVED : null; },
    async load(id) {
      if (id !== RESOLVED) return null;
      const out: Record<string, string> = {};
      if (build) {
        const walk = (dir: string) => {
          for (const e of readdirSync(dir, { withFileTypes: true })) {
            const p = join(dir, e.name);
            if (e.isDirectory()) walk(p);
            else out[relative('public', p).split('\\').join('/')] = createHash('sha1').update(readFileSync(p)).digest('hex').slice(0, 10);
          }
        };
        walk('public'); await armourSite(out);
      }
      return `export default ${JSON.stringify(out)}; export const ELSEWHERE = new Set(${JSON.stringify([...there])});`;
    },
  };
}

/** The built models gzipped in place, a third smaller (2026-12-26: the site was at 945 MB of GitHub Pages' 1 GB). They keep
 *  their names; src/ui/gltf.ts unpacks them. public/'s own stay as they are. */
const squeeze = (): Plugin => ({
  name: 'squeeze', apply: 'build',
  writeBundle({ dir }) {
    for (const f of there) rmSync(join(dir!, f), { force: true });
    for (const f of readdirSync(join(dir!, 'models'), { recursive: true }) as string[]) if (f.endsWith('.glb')) {
      const p = join(dir!, 'models', f);
      if (there.has(`models/${f.split('\\').join('/')}`)) continue;
      writeFileSync(p, gzipSync(readFileSync(p), { level: 9 }));
    }
  },
});

export default defineConfig({
  base: './',
  // three.js and the big tables that seldom change in files of their own, so a new version leaves them in the phone's cache.
  build: { rolldownOptions: { output: { codeSplitting: { groups: [
    { name: 'three', test: /node_modules[\\/]three/ },
    { name: 'maps', test: /src[\\/]engine[\\/]maps[\\/](data|raids|northrend|outland|zones)/ },
    { name: 'crests', test: /src[\\/]ui[\\/]crests/ },
    { name: 'lore', test: /src[\\/]ui[\\/]lore[\\/]/ },
  ] } } } },
  define: { __BUILT_AT__: JSON.stringify(BUILT_AT) },
  // version.txt: this build's time, so a game left open in the background can tell a newer one has been deployed.
  plugins: [assetHashes(), squeeze(), { name: 'version', apply: 'build', generateBundle() { this.emitFile({ type: 'asset', fileName: 'version.txt', source: BUILT_AT }); } }],
});
