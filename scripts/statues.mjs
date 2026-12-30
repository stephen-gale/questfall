// The Valley of Heroes' five (docs/capitals.md), stood from the players' own bodies, faces and armour (`statue`, src/gearShots.ts) after WoW's statues, for scripts/blender/capital_stormwind.py to carve
// in stone: a triangle list and its colours each.
//   node scripts/statues.mjs <out dir> [name ...]      then   STATUES=<out dir> python scripts/blender/capital_stormwind.py <out> turalyon khadgar danath alleria kurdran champions
import { mkdirSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { createServer } from 'vite';
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');

const ALL = ['shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'], suit = (...of) => Object.fromEntries(ALL.map(s => [s, of]));
/** Who, in what, and how they stand (shares of their height). */
export const HEROES = {
  // Lost in thought: his sword's hilt held up at his breast, his book in the crook of the other arm.
  turalyon: [{ cls: 'paladin', worn: { ...suit(45), shoulders: [25, undefined, 0, 'blue'] } }, { arms: [[0.17, 0.42, 0.2], [-0.03, 0.54, 0.25]], elbows: [[1, -0.5, -0.4], [-1, -0.5, 0]], feet: [[0.03, 0, 0.02], [-0.03, 0, -0.02]], look: [0.22, 0, 0], head: 0.86, cape: true }],
  // A hood and a long beard, his staff planted at arm's length.
  khadgar: [{ cls: 'mage', sex: 'm', race: 'human', worn: suit(45, 'cloth') }, { arms: [[0.36, 0.7, 0.2], [-0.2, 0.36, 0.1]], elbows: [[1, -0.6, -0.2], [-1, -0.4, -0.5]], look: [0.05, 0.12, 0], head: 0.88 }],
  // Bald and square, a fist at his hip, his great sword on his back.
  danath: [{ cls: 'knight', worn: { ...suit(35, undefined, 0, 'blue'), legs: [45], hands: [45], wrists: [25, undefined, 0, 'blue'] } }, { bald: true, arms: [[0.3, 0.33, 0.06], [-0.21, 0.42, 0.13]], elbows: [[1, -0.4, -0.4], [-1, 0.1, -0.3]], feet: [[0.06, 0, 0.04], [-0.06, 0, -0.02]], look: [-0.04, -0.3, 0], head: 0.82 }],
  // Striding, her bow low in one hand, a hawk alighting on the other.
  alleria: [{ cls: 'archer', race: 'bloodelf', sex: 'f', worn: { ...suit(35, 'leather'), shoulders: undefined } }, { arms: [[0.32, 0.36, 0.02], [-0.34, 0.74, 0.18]], elbows: [[1, 0, -0.6], [-1, -0.7, -0.1]], feet: [[0.1, 0, -0.06], [-0.1, 0, 0.08]], chest: [0, 0.12, 0], look: [-0.06, -0.3, 0], head: 0.84 }],
  // Feet wide, his hammer swung up over his head, the other fist thrust out.
  kurdran: [{ cls: 'knight', race: 'dwarf', worn: { ...suit(15, undefined, 0, 'blue'), shoulders: [25, undefined, 0, 'blue'] } }, { arms: [[0.44, 0.92, 0.1], [-0.42, 0.55, 0.26]], elbows: [[1, -0.3, -0.3], [-1, 0, -0.3]], feet: [[0.12, 0, -0.03], [-0.12, 0, 0.06]], chest: [0, 0.15, 0.06], look: [-0.12, 0, 0], head: 0.95 }],
  // Bare-headed, his sword held low across him, the other hand at his side, feet planted wide (Valiance Keep, scripts/blender/lm_townmore.py).
  varian: [{ cls: 'knight', worn: { ...suit(35, undefined, 0, 'blue'), shoulders: [25, undefined, 0, 'blue'] } }, { arms: [[0.2, 0.36, 0.2], [-0.24, 0.34, 0.08]], elbows: [[1, -0.4, -0.5], [-1, -0.4, -0.5]], feet: [[0.05, 0, 0.02], [-0.05, 0, 0.0]], look: [-0.08, -0.12, 0], head: 0.8 }],
  // The knights by Champions' Hall, both hands on their swords.
  knight: [{ cls: 'knight', worn: { ...suit(35, undefined, 0, 'blue'), head: [35, undefined, 0, 'blue'], shoulders: [25, undefined, 0, 'blue'] } }, { arms: [[0.03, 0.46, 0.24], [-0.03, 0.47, 0.25]], elbows: [[1, -0.3, -0.2], [-1, -0.3, -0.2]], head: 0.9 }],
};
const [out, ...names] = process.argv.slice(2); mkdirSync(out, { recursive: true });
const vite = await createServer({ server: { port: 5230, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: 'node_modules/.vite-statues' }); await vite.listen();
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
try {
  const page = await browser.newPage(); page.on('pageerror', e => console.error(e.message));
  await page.goto(`${vite.resolvedUrls.local[0]}gear.html`); await page.waitForFunction('window.gear', null, { timeout: 60000 });
  for (const [k, args] of Object.entries(HEROES)) if (!names.length || names.includes(k)) { const r = await page.evaluate(a => gear.statue(...a), args); writeFileSync(`${out}/${k}.json`, JSON.stringify(r)); console.log(k, r.paint.length / 3, 'triangles', r.tall.toFixed(2), 'tall'); }
} finally { await browser.close(); await vite.close(); }
