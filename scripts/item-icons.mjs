// The bag's painted icons, drawn from the game's own models as they are now (gear.html, src/gearShots.ts), so run it
// again for whatever gear changes. Into public/item-icons/: a weapon, shield, quiver or orb each its own picture
// (w_<name>.webp), a set of armour one strip of its eight pieces (a_<set>.webp, in ARMOUR_SLOTS' order), 96 px a piece.
//   node scripts/item-icons.mjs                     every one (two or three minutes)
//   node scripts/item-icons.mjs plate3 knight_t9 gw_kingsbane    only these
//   node scripts/item-icons.mjs weapons             weapons, shields, quivers and orbs only (how each kind's laid: src/gearArms.ts)
//   node scripts/item-icons.mjs bosses              bosses' armour only
//   FLAT=<dir> node scripts/item-icons.mjs weapons  each whole on nothing, into <dir>, to set beside WoW's own model of it
//   ONLY=legs node scripts/item-icons.mjs        one slot's pieces only, laid into the strips as they are
//   SHARD=0/3 node scripts/item-icons.mjs           a third of them (run the three side by side)
import { mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { createServer } from 'vite';
import sharp from 'sharp';
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');

const OUT = process.env.OUT ?? 'public/item-icons', SLOTS = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
const jobs = {};
for (const f of readdirSync('public/models/props')) { const n = /^gw_(.*)\.glb$/.exec(f)?.[1]; if (n) jobs[`gw_${n}`] = { fn: 'weaponIcon', args: [n], out: `w_${n}` }; }
// (the greens' and blues' suits, a level inside each one's ten, on a class that wears them; then every class's own, Tier 0 to 10)
const SHARED = { // (a_<this>, by class of level: src/engine/gearNames.ts, the greens' suits and the blues')
  plate: ['knight', ['plate20', 'plate21', 'plate22', 'plate23', 'plate24', 'plate25'], ['', 'plate26', 'plate27', 'plate28', 'plate29', '']],
  leather: ['rogue', ['leather20', 'leather21', 'leather22', 'leather23', 'leather24', 'leather25'], ['', 'leather26', 'leather27', 'leather28', 'leather29', '']],
  cloth: ['mage', ['cloth30', 'cloth31', 'cloth32', 'cloth33', 'cloth34', 'cloth35'], ['', 'cloth36', 'cloth37', 'cloth38', 'cloth39', '']],
  mail: ['shaman', ['mail40', 'mail41', 'mail42', 'mail43', 'mail44', 'mail45'], ['', 'mail46', 'mail47', 'mail48', 'mail49', '']],
};
for (const [m, [cls, ...rows]] of Object.entries(SHARED)) rows.forEach((row, fine) => row.forEach((name, b) => {
  if (name) jobs[name] = { fn: 'armourIcons', args: [cls, Object.fromEntries(SLOTS.map(s => [s, [b * 10 + 5, m === 'plate' ? undefined : m, 0, fine ? 'blue' : 'green']]))], out: `a_${name}` };
}));
// (and each level's second suit, a piece by its name: some have no helm or shoulders)
const NAMES = await (await createServer({ server: { middlewareMode: true, hmr: false, watch: null }, appType: 'custom', logLevel: 'error', optimizeDeps: { noDiscovery: true } })).ssrLoadModule('/src/engine/gearNames.ts');
for (const [fine, suits] of [[false, NAMES.MORE_GREEN], [true, NAMES.MORE_BLUE]]) for (const [m, six] of Object.entries(suits)) six.forEach((s, b) => {
  const has = SLOTS.flatMap(x => { const n = NAMES.pieceName(s, x); return n ? [[x, [b * 10 + 5, m === 'plate' ? undefined : m, 0, fine ? 'blue' : 'green', n]]] : []; });
  jobs[`${m}${s.set}`] ??= { fn: 'armourIcons', args: [SHARED[m][0], Object.fromEntries(has)], out: `a_${m}${s.set}` };
});
// (no human is a Hunter, a Druid or a Shaman, so their later sets are on another race's body only)
const RACE = { archer: 'dwarf', druid: 'nightelf', shaman: 'dwarf' };
for (const cls of ['knight', 'paladin', 'archer', 'rogue', 'druid', 'mage', 'priest', 'warlock', 'shaman', 'dreadknight']) for (let t = 0; t < 13; t++) if (cls !== 'dreadknight' || !t || t > 8) // (the Death Knight's: the suit he starts in, then Tiers 7 to 10)
  jobs[`${cls}_t${t}`] = { fn: 'armourIcons', args: [cls, Object.fromEntries(SLOTS.map(s => [s, cls === 'dreadknight' && !t ? [55] : `t${t}`])), RACE[cls]], out: `a_${cls}_t${t}` };

// (bosses' armour of no set, src/engine/bossArmour.ts: b_<its look>, eight different pieces drawn on one hero at a time)
const ON = { plate: ['knight'], leather: ['rogue'], cloth: ['mage'], mail: ['shaman', 'dwarf'] }, looks = {};
for (const [, slot, material, skin, name] of readFileSync('src/engine/bossArmour.ts', 'utf8').matchAll(/^  \['(\w+) (\w+) ?(\w*)', '((?:[^'\\]|\\.)+)'/gm)) {
  const id = name.replace(/\\'/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '_'); looks[skin || id] ??= { slot, material, id };
}
for (const [skin, l] of Object.entries(looks)) jobs[`b_${skin}`] = { boss: l };

const ONLY = process.env.ONLY;
if (ONLY) for (const [k, j] of Object.entries(jobs)) if (j.boss ? j.boss.slot !== ONLY : j.fn !== 'armourIcons') delete jobs[k]; else if (!j.boss) { if (j.args[1][ONLY]) j.args[1] = { [ONLY]: j.args[1][ONLY] }; else delete jobs[k]; }
const WAIST = Object.fromEntries(Object.entries(JSON.parse(readFileSync('scripts/leg-waists.json', 'utf8'))).flatMap(([w, on]) => on.split(' ').map(k => [k, w]))); // (each piece's waist, after its own icon in WoW: src/gearTrousers.ts)
for (const j of Object.values(jobs)) if (j.fn === 'armourIcons') j.args[3] = WAIST[j.out];
const [part, of] = (process.env.SHARD ?? '0/1').split('/').map(Number);
const want = (process.argv.length > 2 ? process.argv.slice(2).flatMap(k => k === 'bosses' ? Object.keys(jobs).filter(j => jobs[j].boss) : k === 'weapons' ? Object.keys(jobs).filter(j => jobs[j].fn === 'weaponIcon') : [k]) : Object.keys(jobs)).filter((_, i) => i % of === part);
mkdirSync(OUT, { recursive: true });
const vite = await createServer({ server: { port: 5200 + part, host: '127.0.0.1', hmr: false, watch: null }, logLevel: 'error', cacheDir: `node_modules/.vite-icons-${part}` }); await vite.listen();
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
try {
  const page = await browser.newPage();
  page.on('pageerror', e => console.error(e.message));
  await page.goto(`${vite.resolvedUrls.local[0]}gear.html`); await page.waitForFunction('window.gear', null, { timeout: 60000 });
  const png = url => Buffer.from(url.split(',')[1], 'base64');
  const bosses = want.filter(k => jobs[k]?.boss), groups = [];
  for (const k of bosses) { const b = jobs[k].boss, g = groups.find(g => g.material === b.material && !g.of[b.slot]) ?? groups[groups.push({ material: b.material, of: {} }) - 1]; g.of[b.slot] = k; }
  for (const { material, of } of groups) {
    const [cls, race] = ON[material], got = await page.evaluate(([c, w, r, t]) => window.gear.armourIcons(c, w, r, t), [cls, Object.fromEntries(Object.entries(of).map(([s, k]) => [s, `@${jobs[k].boss.id}`])), race, WAIST[of.legs]]);
    for (const [s, k] of Object.entries(of)) await sharp(png(got[s])).webp({ quality: 82, effort: 6 }).toFile(`${OUT}/${k}.webp`);
  }
  for (const k of want) {
    if (jobs[k]?.boss) continue;
    const j = jobs[k]; if (!j) throw new Error(`no such gear: ${k}`);
    if (process.env.FLAT) { writeFileSync(`${process.env.FLAT}/${j.args[0]}.png`, png(await page.evaluate(n => window.gear.weaponFlat(n), j.args[0]))); continue; }
    const got = await page.evaluate(([fn, args]) => window.gear[fn](...args), [j.fn, j.args]);
    if (ONLY) {
      const file = `${OUT}/${j.out}.webp`, was = readFileSync(file);
      await sharp(was).composite([{ input: png(got[ONLY]), left: SLOTS.indexOf(ONLY) * 96, top: 0 }]).webp({ quality: 82, effort: 6 }).toFile(file); continue;
    }
    const img = typeof got === 'string' ? sharp(png(got)) : sharp({ create: { width: 96 * SLOTS.length, height: 96, channels: 3, background: '#000' } }).composite(SLOTS.flatMap((s, i) => got[s] ? [{ input: png(got[s]), left: i * 96, top: 0 }] : []));
    await img.webp({ quality: 82, effort: 6 }).toFile(`${OUT}/${j.out}.webp`);
  }
  console.log(`${want.length} drawn`);
} finally { await browser.close(); await vite.close(); }
process.exit(0);
