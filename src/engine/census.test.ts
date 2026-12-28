import { expect, it } from 'vitest';
import { CAMP_OWN, OWN, PLAIN, settleOf } from './settlements';
import { pactModel } from './pactTowns';
import BORROWED from '../../scripts/wow-maps/borrowed.txt?raw';
import PLACES from '../../scripts/wow-maps/places.txt?raw';
import { lookOf, type MarkKind } from './landmarks';
import { BRIDGES, isRift, MAPS, type ZoneId } from './maps';
import { seedFor } from './sides';
import { zone, ZONES, zoneSeed } from './world';

// Steve 2026-12-27: "Sentinel hill is missing its iconic watch tower. Review how this slipped through and figure out a way to identify other
// missing landmarks". The towns themselves had never been on a census, only the places between them (docs/landmark-census.md).
it('every settlement has the building its WoW town is known by, or the reason it has none', () => {
  const models = import.meta.glob('../../public/models/props/lm_pt_*.glb');
  for (const k of ZONES) if (!isRift(k)) {
    const s = settleOf(k, 'alliance');
    if (!s || s.kit) continue; // (a kit is a whole town of its people's own buildings, pactTowns.ts)
    expect(!!s.own !== k in PLAIN, `${k}: settlements.ts, OWN or PLAIN`).toBe(true);
    if (s.own) expect(`../../public/models/props/lm_pt_${s.own}.glb` in models, s.own).toBe(true);
  }
});
it('and it stands there, whoever finds it', () => {
  for (const seed of [1234, 7, 99]) for (const k of new Set([...Object.keys(OWN), ...Object.keys(CAMP_OWN)])) {
    const own = settleOf(k, 'alliance')!.own!, t = zone(zoneSeed(seedFor(seed, 'alliance'), k as (typeof ZONES)[number])).town!;
    expect(t.pieces.filter(p => pactModel(p.kind) === `lm_pt_${own}`).length, `${k} ${own}`).toBe(1);
  }
}, 60000);
// From WoW's own list of each zone's places to ours, so what we never thought of is found too.
it('every place WoW names in a zone is a landmark of ours, its town, part of one, or has its reason', () => {
  const key = (n: string) => n.toLowerCase().replace(/^the /, '').replace(/[^a-z0-9]/g, '');
  const WHY = new Set([...PLACES.matchAll(/^# {5}(\w+) {2,}/gm)].map(m => m[1])), lost: string[] = [], seen = new Set<string>();
  let k = '' as (typeof ZONES)[number], ours = new Set<string>();
  for (const line of PLACES.split('\n').slice(PLACES.split('\n').findIndex(l => !l.startsWith('#')))) {
    if (!line) continue;
    if (line.startsWith('# ')) { k = line.slice(2) as typeof k; seen.add(k); ours = new Set([MAPS[k].sett ?? '', ...MAPS[k].marks.filter(m => m[1]).map(m => m[0]), ...(BRIDGES[k as ZoneId] ?? []).flatMap(b => b.name ?? [])].map(key)); continue; }
    const [, name, sign, rest] = /^(.+?)(?: ([=-]) (.+))?$/.exec(line)!;
    if (sign === '-' ? !WHY.has(rest) : !ours.has(key(rest ?? name))) lost.push(`${k}: ${line}`);
  }
  expect(lost, 'build it and add it to marks.txt, or say why not in places.txt').toEqual([]);
  expect(ZONES.filter(z => !isRift(z) && !seen.has(z) && z !== 'enclave'), "a zone whose places aren't written down").toEqual([]);
});
// Where each dungeon and raid is gone into, in the zone it's in: WoW's lists of a zone's places leave most of them out (the Blackfathom Deeps had nothing at all).
const DOORS: Record<string, [ZoneId, string]> = {
  wailingcaverns: ['barrens', 'Lushwater Oasis'], cave: ['westfall', 'Moonbrook'], shadowfang: ['silverpine', 'Shadowfang Keep'], blackfathom: ['moonwood', 'Blackfathom Deeps'], gnomeregan: ['dunmorogh', 'Gnomeregan'],
  razorfenkraul: ['barrens', 'Razorfen Kraul'], razorfendowns: ['barrens', 'Razorfen Downs'], uldaman: ['badlands', "The Maker's Terrace"], zulfarak: ['desert', "Zul'Farrak"], maraudon: ['desolace', 'Maraudon'], sunkentemple: ['swamp', "Temple of Atal'Hakkar"],
  scarletgraveyard: ['tirisfal', 'Whispering Gardens'], scarletlibrary: ['tirisfal', 'Whispering Gardens'], scarletarmoury: ['tirisfal', 'Whispering Gardens'], scarletcathedral: ['tirisfal', 'Whispering Gardens'],
  blackrockdepths: ['peaks', 'Blackrock Mountain'], lowerblackrock: ['peaks', 'Blackrock Mountain'], upperblackrock: ['peaks', 'Blackrock Mountain'], moltencore: ['peaks', 'Blackrock Mountain'], blackwinglair: ['peaks', 'Blackrock Mountain'],
  diremauleast: ['forest', 'Dire Maul'], diremaulwest: ['forest', 'Dire Maul'], diremaulnorth: ['forest', 'Dire Maul'], crypt: ['plague', 'Darrowmere Lake'], stratholmeliving: ['epl', 'Stratholme'], stratholmedead: ['epl', 'Stratholme'],
  onyxiaslair: ['dustwallow', "Onyxia's Lair"], zulgurub: ['jungle', "Zul'Gurub"], ahnruins: ['silithus', 'The Scarab Wall'], ahntemple: ['silithus', 'The Scarab Wall'], karazhan: ['deadwind', 'Karazhan'], zulaman: ['ghostlands', 'Amani Pass'],
  oldhillsbrad: ['desert', 'Caverns of Time'], blackmorass: ['desert', 'Caverns of Time'], hyjalsummit: ['desert', 'Caverns of Time'], culling: ['desert', 'Caverns of Time'],
  ramparts: ['hellfire', 'Hellfire Citadel'], bloodfurnace: ['hellfire', 'Hellfire Citadel'], shatteredhalls: ['hellfire', 'Hellfire Citadel'], magtheridonslair: ['hellfire', 'Hellfire Citadel'],
  slavepens: ['zangarmarsh', 'Coilfang Reservoir'], underbog: ['zangarmarsh', 'Coilfang Reservoir'], steamvault: ['zangarmarsh', 'Coilfang Reservoir'], serpentshrine: ['zangarmarsh', 'Coilfang Reservoir'],
  manatombs: ['terokkar', 'Auchindoun'], auchenai: ['terokkar', 'Auchindoun'], sethekk: ['terokkar', 'Auchindoun'], shadowlab: ['terokkar', 'Auchindoun'], gruulslair: ['bladesedge', "Gruul's Lair"], blacktemple: ['shadowmoon', 'The Black Temple'],
  mechanar: ['netherstorm', 'Tempest Keep'], botanica: ['netherstorm', 'Tempest Keep'], arcatraz: ['netherstorm', 'Tempest Keep'], tempestkeep: ['netherstorm', 'Tempest Keep'],
  utgardekeep: ['howlingfjord', 'Utgarde Keep'], utgardepinnacle: ['howlingfjord', 'Utgarde Keep'], nexus: ['borean', 'The Nexus'], oculus: ['borean', 'The Nexus'], eyeofeternity: ['borean', 'The Nexus'], azjolnerub: ['dragonblight', 'Azjol-Nerub'], ahnkahet: ['dragonblight', 'Azjol-Nerub'],
  naxxramas: ['dragonblight', 'Naxxramas'], obsidiansanctum: ['dragonblight', 'Wyrmrest Temple'], rubysanctum: ['dragonblight', 'Wyrmrest Temple'], draktharon: ['grizzly', "Drak'Tharon Keep"], gundrak: ['zuldrak', 'Gundrak'],
  hallsofstone: ['stormpeaks', 'Ulduar'], hallsoflightning: ['stormpeaks', 'Ulduar'], ulduar: ['stormpeaks', 'Ulduar'], archavon: ['wintergrasp', 'Wintergrasp Fortress'], trialchampion: ['icecrown', 'Argent Tournament Grounds'], trialcrusader: ['icecrown', 'Argent Tournament Grounds'],
  forgeofsouls: ['icecrown', 'Icecrown Citadel'], pitofsaron: ['icecrown', 'Icecrown Citadel'], hallsofreflection: ['icecrown', 'Icecrown Citadel'], icecrowncitadel: ['icecrown', 'Icecrown Citadel'],
};
/** Those with no way in of ours: in a city, or on the Isle of Quel'Danas, which isn't one of our zones. */
const NO_DOOR = ['ragefire', 'stockade', 'violethold', 'magisters', 'sunwell'];
it("every dungeon and raid has its way in standing in the zone it's in", () => {
  expect(ZONES.filter(z => isRift(z) && !NO_DOOR.includes(z) && !MAPS[DOORS[z]?.[0]]?.marks.some(m => m[1] && m[0] === DOORS[z][1]))).toEqual([]);
});
it("a landmark with no model of its own has been looked at beside WoW's picture", () => {
  const listed = new Set<string>(), ours: string[] = []; let k = '';
  for (const line of BORROWED.split('\n').filter(l => l && !/^# .*[ .]/.test(l))) if (line.startsWith('# ')) k = line.slice(2); else listed.add(`${k}: ${line}`);
  for (const z of ZONES) if (!isRift(z)) {
    const seen: Partial<Record<MarkKind, number>> = {};
    for (const [name, kind] of MAPS[z].marks) if (kind) { const n = seen[kind] ?? 0; seen[kind] = n + 1; if (!lookOf(kind, z, n)) ours.push(`${z}: ${name}`); }
  }
  expect(ours.filter(o => !listed.has(o)), 'look at its picture, then give it a model (DRESSED) or list it in borrowed.txt').toEqual([]);
  expect([...listed].filter(l => !ours.includes(l)), 'has a model of its own now: take it off borrowed.txt').toEqual([]);
});
