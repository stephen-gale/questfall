import { defineConfig, type Plugin } from 'vite';
import { createHash } from 'node:crypto';
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, relative } from 'node:path';
import { gzipSync } from 'node:zlib';

const BUILT_AT = new Date().toISOString();

/** `virtual:asset-hashes`: a short hash of every file in public/ (by its contents), built in, so the game asks for
 *  `models/knight.glb?v=1a2b3c4d` (src/ui/asset.ts) and the service worker can keep what's cached for good, fetching a
 *  file again only once it has changed (public/sw.js). Empty while developing: nothing's cached then. */
function assetHashes(): Plugin {
  const ID = 'virtual:asset-hashes', RESOLVED = '\0' + ID;
  let build = false;
  return {
    name: 'asset-hashes',
    configResolved(c) { build = c.command === 'build' && !c.mode.includes('test'); },
    resolveId(id) { return id === ID ? RESOLVED : null; },
    load(id) {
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
        walk('public');
      }
      return `export default ${JSON.stringify(out)};`;
    },
  };
}

/** The built models gzipped in place, a third smaller (2026-12-26: the site was at 945 MB of GitHub Pages' 1 GB). They keep
 *  their names; src/ui/gltf.ts unpacks them. public/'s own stay as they are. */
const squeeze = (): Plugin => ({
  name: 'squeeze', apply: 'build',
  writeBundle({ dir }) {
    for (const f of readdirSync(join(dir!, 'models'), { recursive: true }) as string[]) if (f.endsWith('.glb')) {
      const p = join(dir!, 'models', f);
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
