// The bag's painted icons, drawn from the game's own models as they are now (gear.html, src/gearShots.ts), so run it
// again for whatever gear changes. Into public/item-icons/: a weapon, shield, quiver or orb each its own picture
// (w_<name>.webp), a set of armour one strip of its eight pieces (a_<set>.webp, in ARMOUR_SLOTS' order), 96 px a piece.
//   node scripts/item-icons.mjs                     every one (two or three minutes)
//   node scripts/item-icons.mjs plate3 knight_t9 gw_kingsbane    only these
//   node scripts/item-icons.mjs bosses              bosses' armour only
//   ONLY=legs node scripts/item-icons.mjs        one slot's pieces only, laid into the strips as they are
//   SHARD=0/3 node scripts/item-icons.mjs           a third of them (run the three side by side)
import { mkdirSync, readFileSync, readdirSync } from 'node:fs';
import { createRequire } from 'node:module';
import { createServer } from 'vite';
import sharp from 'sharp';
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');

const OUT = 'public/item-icons', SLOTS = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
// How each weapon is laid (gearShots.ts, weaponIcon): any not listed runs corner to corner; a long pole is cropped to its head.
const HOW = {
  pole: ['mire_spear', 'minuteman_pike', 'nether_trident', 'irontree_spear', 'huntmasters_halberd', 'medicine_staff', 'magician_staff', 'monks_staff', 'solstice_staff', 'magus_staff', 'gargoyles_bite', 'diabolic_skiver', 'needler', 'staff_westfall', 'crescent_staff', 'duskwood_staff', 'soulkeeper', 'hale_magefire', 'astralis', 'crimson_halberd', 'dominion_staff', 'dunebarb', 'frostbarb_spear', 'glamour_rod', 'gnarled_staff', 'lightbinder', 'scholars_charge', 'silverspire_staff', 'smiting_halberd', 'soulwick', 'stormroot', 'tribal_spear', 'worn_spear', 'corpsehewer', 'living_root', 'emberstone_staff', 'impaling_harpoon', 'odos_ley_staff', 'rod_sleepwalker', 'kams_stick', 'hydrocane', 'prophet_spine', 'stonekeeper_spire', 'vexing_cane', 'spire_hakkar', 'smoldering_claw', 'kindling_stave', 'chillpike', 'trindlehaven', 'stoneflower', 'monstrous_glaive', 'doomsaw', 'slavedriver', 'shadowstrike', 'shadow_wing', 'shadow_flame', 'fish_terminator', 'tigule_harpoon', 'jindo_judgement', 'pitchfork', 'staff_ruins', 'qiraji_prophets', 'spire_twilight', 'brimstone_staff', 'eye_nerub', 'soulseeker', 'hellreaver', 'crystalfire_staff', 'nexus_scepter', 'ironstaff', 'shadowstaff', 'serpentcrest', 'bloodfire_staff', 'hyper_scythe', 'warpstaff', 'nightstaff', 'infinite_mysteries', 'pulse_staff', 'glaive_pit', 'ethereum_staff', 'nexus_key', 'pillar_ferocity', 'apostle_argus', 'halberd_desolation', 'zhardoom', 'torrents_staff', 'sindorei_staff', 'feral_staff', 'web_staff', 'sinister_claws', 'jailers_baton', 'corroded_pike', 'wildstaff', 'lightning_staff', 'marrowstrike', 'mouldering_tower', 'gargoyle_femur', 'orca_harpoon', 'staff_restraint', 'nexus_greatstaff', 'relentless_edge', 'intensity', 'twisted_visage', 'rapture', 'dreambinder', 'withering_dreams', 'lifebinder', 'unraveling', 'endless_winter', 'lotrafen', 'devotion', 'tears_vanquished', 'enlightenment', 'archon_glaive', 'nibelung', 'maghari_staff', 'distant_land', 'greatspear', 'aether_staff', 'dying_light', 'oathbinder', 'archus'],
  bow: ['hoodoo_bow', 'foresters_bow', 'recruits_bow', 'broad_recurve', 'nightwatch_bow', 'silver_ranger_bow', 'searing_bow', 'ash_shortbow', 'bonewing_bow', 'strikeshot_bow', 'thornbough_longbow', 'thunderstring', 'venomspit_bow', 'worn_bow', 'fallenroot_bow', 'nightstalker_bow', 'baelog_bow', 'houndmaster_bow', 'satyrs_bow', 'screeching_bow', 'heartstriker', 'mandokir_sting', 'taut_sinew', 'huhuran_stinger', 'soulstring', 'warp_bow', 'hawk_bow', 'wrathtide_bow', 'twilight_bow', 'sunfury_bow', 'serpent_bow', 'bristleblitz', 'betrayer_bow', 'amani_bow', 'quelthalas_bow', 'titanium_bow', 'drakkari_bow', 'trophy_bow', 'sirens_cry', 'zods_bow'],
  shield: ['planked_shield', 'eagle_shield', 'collection_shield', 'salbac_shield', 'jade_deflector', 'ebonhold_buckler', 'overlords_shield', 'bloodlust_buckler', 'arctic_buckler', 'goldplated_buckler', 'argent_defender', 'crest_retribution', 'worn_shield', 'redmask_buckler', 'vigil_heater', 'highguard_heater', 'skullfire_shield', 'drillspike_disk', 'ashen_bulwark', 'sunward_aegis', 'kreshs_back', 'central_core', 'heart_agamaggan', 'olaf_shield', 'petrified_bark', 'draconian_deflector', 'nerubenkan', 'malistar', 'red_dragonscale', 'elementium', 'aegis_blood_god', 'buru_skull', 'wormscale', 'plague_bearer', 'deaths_bargain', 'face_death', 'blood_knight_shield', 'stormshield', 'silvermoon_shield', 'sunbird_aegis', 'flameshield', 'triptych', 'aldori_shield', 'vindicator_aegis', 'bastion_light', 'hardened_heart', 'antonidas_aegis', 'azzinoth_bulwark', 'sword_breaker', 'angelic_aegis', 'noble_bulwark', 'tharonja_aegis', 'riot_shield', 'leekas_shield', 'lordaeron_crest', 'frigid_protector', 'citadel_door', 'eternity_barricade', 'spellshield', 'algalon_bulwark', 'northern_barrier', 'bastion_purity', 'neverending_winter', 'blue_pavise', 'glacial_wall'],
  crossbow: ['stoneshatter', 'imminent_doom', 'slavemaker', 'adamantine_repeater', 'coilfang_needler', 'emberhawk', 'steelhawk', 'legionkiller', 'skullbow', 'deliverance', 'deathshead_bow', 'falinrush'],
};
const GUNS = [...readFileSync('scripts/blender/weapons_guns.py', 'utf8').matchAll(/^@weapon\ndef (\w+)/gm)].map(m => m[1]);
const how = n => n.startsWith('orb_') ? 'orb' : n.startsWith('quiver_') ? 'quiver' : n.startsWith('xbow_') ? 'crossbow' : GUNS.includes(n) ? 'gun' : Object.keys(HOW).find(k => HOW[k].includes(n)) ?? 'long';

const jobs = {};
for (const f of readdirSync('public/models/props')) { const n = /^gw_(.*)\.glb$/.exec(f)?.[1]; if (n) jobs[`gw_${n}`] = { fn: 'weaponIcon', args: [n, how(n)], out: `w_${n}` }; }
// (the greens' and blues' suits, a level inside each one's ten, on a class that wears them; then every class's own, Tier 0 to 10)
const SHARED = { // (a_<this>, by class of level: src/engine/gearNames.ts, the greens' suits and the blues')
  plate: ['knight', ['plate0', 'plate9', 'plate10', 'plate11', 'plate3', 'plate12'], ['', 'plate1', 'plate2', 'plate13', 'plate4', '']],
  leather: ['rogue', ['leather0', 'leather11', 'leather12', 'leather13', 'leather14', 'leather15'], ['', 'leather1', 'leather2', 'leather3', 'leather4', '']],
  cloth: ['mage', ['cloth0', 'cloth18', 'cloth2', 'cloth20', 'cloth21', 'cloth22'], ['', 'cloth1', 'cloth19', 'cloth3', 'cloth4', '']],
  mail: ['shaman', ['mail13', 'mail14', 'mail15', 'mail23', 'mail25', 'mail26'], ['', 'mail27', 'mail28', 'mail24', 'mail17', '']],
};
for (const [m, [cls, ...rows]] of Object.entries(SHARED)) rows.forEach((row, fine) => row.forEach((name, b) => {
  if (name) jobs[name] = { fn: 'armourIcons', args: [cls, Object.fromEntries(SLOTS.map(s => [s, [b * 10 + 5, m === 'plate' ? undefined : m, 0, fine ? 'blue' : 'green']])), cls === 'shaman' ? 'dwarf' : undefined], out: `a_${name}` };
}));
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
if (ONLY) for (const [k, j] of Object.entries(jobs)) if (j.boss ? j.boss.slot !== ONLY : j.fn !== 'armourIcons') delete jobs[k]; else if (!j.boss) j.args[1] = { [ONLY]: j.args[1][ONLY] };
const WAIST = Object.fromEntries(Object.entries(JSON.parse(readFileSync('scripts/leg-waists.json', 'utf8'))).flatMap(([w, on]) => on.split(' ').map(k => [k, w]))); // (each piece's waist, after its own icon in WoW: src/gearTrousers.ts)
for (const j of Object.values(jobs)) if (j.fn === 'armourIcons') j.args[3] = WAIST[j.out];
const [part, of] = (process.env.SHARD ?? '0/1').split('/').map(Number);
const want = (process.argv.length > 2 ? process.argv.slice(2).flatMap(k => k === 'bosses' ? Object.keys(jobs).filter(j => jobs[j].boss) : [k]) : Object.keys(jobs)).filter((_, i) => i % of === part);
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
    const got = await page.evaluate(([fn, args]) => window.gear[fn](...args), [j.fn, j.args]);
    if (ONLY) {
      const file = `${OUT}/${j.out}.webp`, was = readFileSync(file);
      await sharp(was).composite([{ input: png(got[ONLY]), left: SLOTS.indexOf(ONLY) * 96, top: 0 }]).webp({ quality: 82, effort: 6 }).toFile(file); continue;
    }
    const img = typeof got === 'string' ? sharp(png(got)) : sharp({ create: { width: 96 * SLOTS.length, height: 96, channels: 3, background: '#000' } }).composite(SLOTS.map((s, i) => ({ input: png(got[s]), left: i * 96, top: 0 })));
    await img.webp({ quality: 82, effort: 6 }).toFile(`${OUT}/${j.out}.webp`);
  }
  console.log(`${want.length} drawn`);
} finally { await browser.close(); await vite.close(); }
process.exit(0);
