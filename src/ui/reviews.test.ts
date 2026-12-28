// No place skips a review (Steve, 2026-12-28: "if we introduce a new expansion later we don't remake all the same mistakes again. Ensure reviews would be as thorough as they are now").
// docs/reviews.csv has a row for every zone, dungeon, raid and city and a column for every review; what each asks is in docs/expansions.md.
import { expect, it, vi } from 'vitest';
import SHEET from '../../docs/reviews.csv?raw';
import GUIDE from '../../docs/expansions.md?raw';
import { dressOf } from '../engine/dungeons';
import { guardianIn } from '../engine/guardians';
import { HOME_SCENERY } from '../engine/homeScenery';
import { LAIRS } from '../engine/lairs';
import { isRift, MAPS, type ZoneId } from '../engine/maps';
import { CAMPS, PACT_TOWNS } from '../engine/maps/pact';
import { flierOf, peoplesOf } from '../engine/peoples';
import { ZONE_RARES } from '../engine/rareList';
import { FAR_SCENERY } from '../engine/scenery';
import { settleOf } from '../engine/settlements';
import { CITIES } from '../engine/sides';
import { LIES } from '../engine/townLies';

// (These paint their tiles as they load: a canvas that takes anything.)
vi.hoisted(() => {
  const any: unknown = new Proxy(() => 0, { get: (_, k) => (k === 'data' ? new Uint8ClampedArray(4 * 512 * 512) : k === Symbol.toPrimitive ? () => 0 : any), apply: () => any, set: () => true });
  vi.stubGlobal('document', { createElement: () => any });
});
import { COVER } from './cover';
import { FAR_LOOK } from './farLooks';
import { TONES } from './gfx';
import { MIX } from './ground';
import { LOCAL_NAMES } from './localNames';
import { LAIN } from './slabs';

/** The day the sheet was begun: a place live by then may still owe a review (`?`); one added since may not. */
const BEGUN = '2026-12-28';
const [HEAD, ...ROWS] = SHEET.trim().split(/\r?\n/).map(l => l.split(',')), REVIEWS = HEAD.slice(3, -1);
const sheet = ROWS.map(r => ({ place: r[0], kind: r[1], live: r[2], cells: r.slice(3, 3 + REVIEWS.length), note: r.slice(3 + REVIEWS.length).join(',') }));
/** Which reviews a kind of place has nothing for. */
const NOT_FOR: Record<string, string[]> = { zone: ['bosses', 'rooms'], dungeon: ['town', 'villains'], city: ['mobs', 'looks', 'villains', 'rares', 'bosses', 'rooms'] };

/** What is wrong with a place's row. */
function wrong(r: (typeof sheet)[number]): string[] {
  const out = /^\d{4}-\d\d-\d\d$/.test(r.live) ? [] : ['no day it went live'];
  REVIEWS.forEach((name, i) => {
    const c = r.cells[i] ?? '';
    if (c === '?') { if (!(r.live <= BEGUN)) out.push(`${name} not done`); }
    else if (c === '-') { if (!NOT_FOR[r.kind]?.includes(name) && !r.note) out.push(`${name}: "-" with no reason in its note`); }
    else if (!/^\d{4}-\d\d-\d\d$/.test(c)) out.push(`${name}: "${c}" is no day`);
  });
  return out;
}
/** The tables that fall back on another place's look, name or people when a place has no row of its own, so nothing else tells you one was forgotten. */
function bare(k: ZoneId): string[] {
  const need: Record<string, unknown> = isRift(k)
    ? { TONES: TONES[k], FAR_LOOK: FAR_LOOK[k], LOCAL_NAMES: LOCAL_NAMES[k], LAIN: LAIN[dressOf(k)?.code ?? ''], "DRESS's own": dressOf(k)?.own, LAIRS: LAIRS[guardianIn(k)!] }
    : { TONES: TONES[k], FAR_LOOK: FAR_LOOK[k], LOCAL_NAMES: LOCAL_NAMES[k], MIX: MIX[k], COVER: COVER[k], scenery: HOME_SCENERY[k] ?? FAR_SCENERY[k as keyof typeof FAR_SCENERY], SETTLES: settleOf(k, 'alliance'), LIES: LIES[k],
      PEOPLES: peoplesOf(k, 'alliance'), FLIERS: flierOf(k, 'alliance'), "the Horde's landing": PACT_TOWNS[k] ?? CAMPS[k], ZONE_RARES: ZONE_RARES[k] };
  return Object.keys(need).filter(t => !need[t]);
}

it('every zone, dungeon, raid and city has its row, of its own kind', () => {
  const kinds = new Map<string, string>([...(Object.keys(MAPS) as ZoneId[]).map(k => [k, isRift(k) ? 'dungeon' : 'zone'] as const), ...Object.values(CITIES).flat().map(c => [c, 'city'] as const)]);
  expect(sheet.map(r => r.place).sort(), 'docs/reviews.csv').toEqual([...kinds.keys()].sort());
  expect(sheet.filter(r => kinds.get(r.place) !== r.kind).map(r => r.place)).toEqual([]);
});
it('every review is done for it, or not for its kind; only what was live before the sheet may owe one', () => {
  expect(sheet.flatMap(r => wrong(r).map(w => `${r.place}: ${w}`)), 'docs/expansions.md, The reviews').toEqual([]);
});
it('a new place with a review missed is caught', () => {
  const done = { place: 'gilneas', kind: 'zone', live: '2027-03-01', cells: REVIEWS.map(n => (n === 'rooms' ? '-' : '2027-02-20')), note: '' };
  expect(wrong(done)).toEqual([]);
  expect(wrong({ ...done, cells: REVIEWS.map(n => (n === 'rooms' ? '-' : n === 'mobs' ? '?' : '2027-02-20')) })).toEqual(['mobs not done']);
  expect(wrong({ ...done, cells: REVIEWS.map(n => (n === 'rooms' || n === 'mobs' ? '-' : '2027-02-20')) }).length).toBe(1);
});
it('every review is explained in the guide', () => {
  expect(REVIEWS.filter(n => !GUIDE.includes(`| \`${n}\` |`))).toEqual([]);
});
it("a place added since has a row of its own in every table that would quietly lend it another's, or its note names the table and why", () => {
  expect(sheet.filter(r => r.live > BEGUN && r.kind !== 'city').flatMap(r => bare(r.place as ZoneId).filter(t => !r.note.includes(t)).map(t => `${r.place}: ${t}`))).toEqual([]);
  expect(bare('westfall')).toEqual([]); expect(bare('moonwood')).toContain('scenery'); // (it does tell: Ashenvale has kept its look's own trees)
});
