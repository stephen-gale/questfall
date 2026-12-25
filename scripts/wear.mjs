// Takes the armour sets out of the heroes' files (2026-12-24: all eighteen of the Mage's came down with her, over 4 MB, to
// show the one she wears): each set (plate<N>, leather<N>, cloth<N>) goes into a file of its own on that race's bones,
// public/models/wear/<set>[_<race>].glb, its painted atlas once for every race beside it (<set>.webp). The game fetches
// a set the first time it's worn (src/ui/tierSets.ts). build-models.mjs runs it on every hero it builds.
//
//   node scripts/wear.mjs [hero ...]   (default: every hero in public/models; one with no sets left in it is let be)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { prune } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
import { mkdirSync, readdirSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { save } from './pack.mjs';

const OUT = 'public/models/wear', PIECE = /^((?:plate|leather|cloth)\d+)_/, KEEP = { keepAttributes: true, keepLeaves: true };

/** How low and high the whole model reaches as it rests, every set on: the painted grain is laid by it (figureHeights in
 *  src/ui/paint.ts), so each part carries it and is painted as it was. */
function span(doc) {
  let lo = Infinity, hi = -Infinity; const e = [], j = [], w = [];
  const up = (m, [x, y, z]) => m[1] * x + m[5] * y + m[9] * z + m[13];
  for (const n of doc.getRoot().listNodes()) {
    if (!n.getMesh()) continue;
    const skin = n.getSkin(), own = n.getWorldMatrix(), inv = skin?.getInverseBindMatrices();
    const rows = skin?.listJoints().map((b, i) => { const a = b.getWorldMatrix(), c = inv.getElement(i, []); return [0, 1, 2, 3].map(k => a[1] * c[k * 4] + a[5] * c[k * 4 + 1] + a[9] * c[k * 4 + 2] + a[13] * c[k * 4 + 3]); });
    for (const p of n.getMesh().listPrimitives()) {
      const pos = p.getAttribute('POSITION'), J = p.getAttribute('JOINTS_0'), W = p.getAttribute('WEIGHTS_0');
      for (let i = 0; i < pos.getCount(); i++) {
        pos.getElement(i, e); let y = 0;
        if (rows) { J.getElement(i, j); W.getElement(i, w); for (let c = 0; c < 4; c++) if (w[c]) { const r = rows[j[c]]; y += w[c] * (r[0] * e[0] + r[1] * e[1] + r[2] * e[2] + r[3]); } }
        else y = up(own, e);
        lo = Math.min(lo, y); hi = Math.max(hi, y);
      }
    }
  }
  return [lo, hi];
}

/** The skins no part wears any more. */
const bare = doc => { for (const s of doc.getRoot().listSkins()) if (!s.listParents().some(p => p.propertyType === 'Node')) s.dispose(); };

let io;
/** One hero's file split. How many sets came out of it. */
export async function split(hero) {
  if (!io) { await MeshoptDecoder.ready; io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }); }
  mkdirSync(OUT, { recursive: true });
  const file = `public/models/${hero}.glb`, race = hero.split('_')[1], doc = await io.read(file), setOf = n => PIECE.exec(n.getName())?.[1];
  const sets = [...new Set(doc.getRoot().listNodes().map(setOf).filter(Boolean))];
  if (!sets.length) return 0;
  const reach = span(doc);
  for (const set of sets) {
    const d = await io.read(file), root = d.getRoot();
    for (const a of root.listAnimations()) { for (const c of a.listChannels()) c.dispose(); for (const c of a.listSamplers()) c.dispose(); a.dispose(); }
    for (const n of root.listNodes()) if (n.getMesh() && setOf(n) !== set) n.dispose();
    bare(d);
    // (Its atlas is taken off and put back on by the game: `atlas` in each material's extras says where it goes.)
    for (const m of root.listMaterials()) {
      const on = [m.getBaseColorTexture() && 'map', m.getEmissiveTexture() && 'emissiveMap'].filter(Boolean), t = m.getBaseColorTexture();
      if (t && m.listParents().some(p => p.propertyType === 'Primitive' && p.listParents().some(q => q.listParents().some(n => n.propertyType === 'Node')))) writeFileSync(`${OUT}/${set}.webp`, t.getImage());
      m.setExtras({ ...m.getExtras(), atlas: on }).setBaseColorTexture(null).setEmissiveTexture(null);
    }
    root.getDefaultScene().setExtras({ span: reach });
    await d.transform(prune(KEEP));
    await save(`${OUT}/${set}${race ? `_${race}` : ''}.glb`, d);
  }
  for (const n of doc.getRoot().listNodes()) if (setOf(n)) n.dispose();
  bare(doc);
  (doc.getRoot().getDefaultScene() ?? doc.getRoot().listScenes()[0]).setExtras({ span: reach });
  await doc.transform(prune(KEEP));
  await save(file, doc);
  return sets.length;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const heroes = process.argv.length > 2 ? process.argv.slice(2) : readdirSync('public/models').filter(f => /^(knight|rogue|mage)(_[a-z]+)?\.glb$/.test(f)).map(f => f.slice(0, -4));
  for (const h of heroes) console.log(h, await split(h), 'sets');
}
