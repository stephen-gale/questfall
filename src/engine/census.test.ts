import { expect, it } from 'vitest';
import { isRift } from './maps';
import { CAMP_OWN, OWN, PLAIN, settleOf } from './settlements';
import { pactModel } from './pactTowns';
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
