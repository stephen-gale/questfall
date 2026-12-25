// The bag's painted icons, drawn from the game's own models as they are now (gear.html, src/gearShots.ts), so run it
// again for whatever gear changes. Into public/item-icons/: a weapon, shield, quiver or orb each its own picture
// (w_<name>.webp), a set of armour one strip of its eight pieces (a_<set>.webp, in ARMOUR_SLOTS' order), 96 px a piece.
//   node scripts/item-icons.mjs                     every one (two or three minutes)
//   node scripts/item-icons.mjs plate3 knight_t9 gw_kingsbane    only these
//   node scripts/item-icons.mjs bosses              bosses' armour only
//   SHARD=0/3 node scripts/item-icons.mjs           a third of them (run the three side by side)
import { mkdirSync, readFileSync, readdirSync } from 'node:fs';
import { createRequire } from 'node:module';
import { createServer } from 'vite';
import sharp from 'sharp';
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');

const OUT = 'public/item-icons', SLOTS = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
// How each weapon is laid (gearShots.ts, weaponIcon): any not listed runs corner to corner; a long pole is cropped to its head.
const HOW = {
  pole: ['astralis', 'crimson_halberd', 'dominion_staff', 'dunebarb', 'frostbarb_spear', 'glamour_rod', 'gnarled_staff', 'lightbinder', 'scholars_charge', 'silverspire_staff', 'smiting_halberd', 'soulwick', 'stormroot', 'tribal_spear', 'worn_spear', 'corpsehewer', 'living_root', 'emberstone_staff', 'impaling_harpoon', 'odos_ley_staff', 'rod_sleepwalker', 'kams_stick', 'hydrocane', 'prophet_spine', 'stonekeeper_spire', 'vexing_cane', 'spire_hakkar', 'smoldering_claw', 'kindling_stave', 'chillpike', 'trindlehaven', 'stoneflower', 'monstrous_glaive', 'doomsaw', 'slavedriver', 'shadowstrike', 'shadow_wing', 'shadow_flame', 'fish_terminator', 'tigule_harpoon', 'jindo_judgement', 'pitchfork', 'staff_ruins', 'qiraji_prophets', 'spire_twilight', 'brimstone_staff', 'eye_nerub', 'soulseeker', 'hellreaver', 'crystalfire_staff', 'nexus_scepter', 'ironstaff', 'shadowstaff', 'serpentcrest', 'bloodfire_staff', 'hyper_scythe', 'warpstaff', 'nightstaff', 'infinite_mysteries', 'pulse_staff', 'glaive_pit', 'ethereum_staff', 'nexus_key', 'pillar_ferocity', 'apostle_argus', 'halberd_desolation', 'zhardoom', 'torrents_staff', 'sindorei_staff', 'feral_staff', 'web_staff', 'sinister_claws', 'jailers_baton', 'corroded_pike', 'wildstaff', 'lightning_staff', 'marrowstrike', 'mouldering_tower', 'gargoyle_femur', 'orca_harpoon', 'staff_restraint', 'nexus_greatstaff', 'relentless_edge', 'intensity', 'twisted_visage', 'rapture', 'dreambinder', 'withering_dreams', 'lifebinder', 'unraveling', 'endless_winter', 'lotrafen', 'devotion', 'tears_vanquished', 'enlightenment', 'archon_glaive', 'nibelung', 'maghari_staff', 'distant_land', 'greatspear', 'aether_staff', 'dying_light', 'oathbinder', 'archus'],
  bow: ['ash_shortbow', 'bonewing_bow', 'strikeshot_bow', 'thornbough_longbow', 'thunderstring', 'venomspit_bow', 'worn_bow', 'fallenroot_bow', 'nightstalker_bow', 'baelog_bow', 'houndmaster_bow', 'satyrs_bow', 'screeching_bow', 'heartstriker', 'mandokir_sting', 'taut_sinew', 'huhuran_stinger', 'soulstring', 'warp_bow', 'hawk_bow', 'wrathtide_bow', 'twilight_bow', 'sunfury_bow', 'serpent_bow', 'bristleblitz', 'betrayer_bow', 'amani_bow', 'quelthalas_bow', 'titanium_bow', 'drakkari_bow', 'trophy_bow', 'sirens_cry', 'zods_bow'],
  shield: ['worn_shield', 'redmask_buckler', 'vigil_heater', 'highguard_heater', 'skullfire_shield', 'drillspike_disk', 'ashen_bulwark', 'sunward_aegis', 'kreshs_back', 'central_core', 'heart_agamaggan', 'olaf_shield', 'petrified_bark', 'draconian_deflector', 'nerubenkan', 'malistar', 'red_dragonscale', 'elementium', 'aegis_blood_god', 'buru_skull', 'wormscale', 'plague_bearer', 'deaths_bargain', 'face_death', 'blood_knight_shield', 'stormshield', 'silvermoon_shield', 'sunbird_aegis', 'flameshield', 'triptych', 'aldori_shield', 'vindicator_aegis', 'bastion_light', 'hardened_heart', 'antonidas_aegis', 'azzinoth_bulwark', 'sword_breaker', 'angelic_aegis', 'noble_bulwark', 'tharonja_aegis', 'riot_shield', 'leekas_shield', 'lordaeron_crest', 'frigid_protector', 'citadel_door', 'eternity_barricade', 'spellshield', 'algalon_bulwark', 'northern_barrier', 'bastion_purity', 'neverending_winter', 'blue_pavise', 'glacial_wall'],
  crossbow: ['stoneshatter', 'imminent_doom', 'slavemaker', 'adamantine_repeater', 'coilfang_needler', 'emberhawk', 'steelhawk', 'legionkiller', 'skullbow', 'deliverance', 'deathshead_bow', 'falinrush'],
};
const how = n => n.startsWith('orb_') ? 'orb' : n.startsWith('quiver_') ? 'quiver' : n.startsWith('xbow_') ? 'crossbow' : Object.keys(HOW).find(k => HOW[k].includes(n)) ?? 'long';

const jobs = {};
for (const f of readdirSync('public/models/props')) { const n = /^gw_(.*)\.glb$/.exec(f)?.[1]; if (n) jobs[`gw_${n}`] = { fn: 'weaponIcon', args: [n, how(n)], out: `w_${n}` }; }
// (the shared sets, a level inside each one's ten, on a class that wears them; then every class's own, Tier 0 to 10)
const SHARED = { plate: ['knight', 0], leather: ['rogue', 0], cloth: ['mage', 0], mail: ['shaman', 13] };
for (const [m, [cls, from]] of Object.entries(SHARED)) for (let b = 0; b < 5; b++)
  jobs[`${m}${from + b}`] = { fn: 'armourIcons', args: [cls, Object.fromEntries(SLOTS.map(s => [s, m === 'plate' ? [b * 10 + 5] : [b * 10 + 5, m]]))], out: `a_${m}${from + b}` };
// (no human is a Hunter, a Druid or a Shaman, so their later sets are on another race's body only)
const RACE = { archer: 'dwarf', druid: 'nightelf', shaman: 'dwarf' };
for (const cls of ['knight', 'paladin', 'archer', 'rogue', 'druid', 'mage', 'priest', 'warlock', 'shaman', 'dreadknight']) for (let t = 0; t < 13; t++) if (cls !== 'dreadknight' || !t || t > 8) // (the Dread Knight's: the suit he starts in, then Tiers 7 to 10)
  jobs[`${cls}_t${t}`] = { fn: 'armourIcons', args: [cls, Object.fromEntries(SLOTS.map(s => [s, `t${t}`])), RACE[cls]], out: `a_${cls}_t${t}` };

// (bosses' armour of no set, src/engine/bossArmour.ts: b_<its look>, eight different pieces drawn on one hero at a time)
const ON = { plate: ['knight'], leather: ['rogue'], cloth: ['mage'], mail: ['shaman', 'dwarf'] }, looks = {};
for (const [, slot, material, skin, name] of readFileSync('src/engine/bossArmour.ts', 'utf8').matchAll(/^  \['(\w+) (\w+) ?(\w*)', '((?:[^'\\]|\\.)+)'/gm)) {
  const id = name.replace(/\\'/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '_'); looks[skin || id] ??= { slot, material, id };
}
for (const [skin, l] of Object.entries(looks)) jobs[`b_${skin}`] = { boss: l };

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
    const [cls, race] = ON[material], got = await page.evaluate(([c, w, r]) => window.gear.armourIcons(c, w, r), [cls, Object.fromEntries(Object.entries(of).map(([s, k]) => [s, `@${jobs[k].boss.id}`])), race]);
    for (const [s, k] of Object.entries(of)) await sharp(png(got[s])).webp({ quality: 82, effort: 6 }).toFile(`${OUT}/${k}.webp`);
  }
  for (const k of want) {
    if (jobs[k]?.boss) continue;
    const j = jobs[k]; if (!j) throw new Error(`no such gear: ${k}`);
    const got = await page.evaluate(([fn, args]) => window.gear[fn](...args), [j.fn, j.args]);
    const img = typeof got === 'string' ? sharp(png(got)) : sharp({ create: { width: 96 * SLOTS.length, height: 96, channels: 3, background: '#000' } }).composite(SLOTS.map((s, i) => ({ input: png(got[s]), left: i * 96, top: 0 })));
    await img.webp({ quality: 82, effort: 6 }).toFile(`${OUT}/${j.out}.webp`);
  }
  console.log(`${want.length} drawn`);
} finally { await browser.close(); await vite.close(); }
process.exit(0);
