import { expect, it } from 'vitest';
import { CAMP_OWN, OWN, PLAIN, settleOf } from './settlements';
import { pactModel } from './pactTowns';
import PLACES from '../../scripts/wow-maps/places.txt?raw';
import { isRift, MAPS } from './maps';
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
    if (line.startsWith('# ')) { k = line.slice(2) as typeof k; seen.add(k); ours = new Set([MAPS[k].sett ?? '', ...MAPS[k].marks.filter(m => m[1]).map(m => m[0])].map(key)); continue; }
    const [, name, sign, rest] = /^(.+?)(?: ([=-]) (.+))?$/.exec(line)!;
    if (sign === '-' ? !WHY.has(rest) : !ours.has(key(rest ?? name))) lost.push(`${k}: ${line}`);
  }
  expect(lost, 'build it and add it to marks.txt, or say why not in places.txt').toEqual([]);
  expect(ZONES.filter(z => !isRift(z) && !seen.has(z) && z !== 'enclave'), "a zone whose places aren't written down").toEqual([]);
});
