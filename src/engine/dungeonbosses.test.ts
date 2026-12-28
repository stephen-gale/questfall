import { expect, it } from 'vitest';
import LIST from '../../scripts/wow-maps/dungeonbosses.txt?raw';
import { GUARDIANS, guardianIn, type GuardianId } from './guardians';
import { isRaid, isRift, MAPS } from './maps';
import { ENEMY_NAMES } from './tuning';
import { zone, ZONES, zoneSeed } from './world';

// Steve 2026-12-28, of the bosses the smaller dungeons were without: "Yes do all". dungeonbosses.txt is WoW's own list for each.
type Dungeon = (typeof ZONES)[number];
/** Those whose other bosses are still to be built: take one out as it's done. A new dungeon never goes in. */
const OWED = `scarletgraveyard scarletlibrary scarletarmoury scarletcathedral razorfendowns uldaman zulfarak maraudon sunkentemple blackrockdepths lowerblackrock upperblackrock
  diremauleast diremaulwest diremaulnorth crypt stratholmeliving stratholmedead utgardekeep utgardepinnacle nexus oculus azjolnerub ahnkahet
  draktharon violethold gundrak hallsofstone hallsoflightning culling trialchampion forgeofsouls pitofsaron hallsofreflection ramparts bloodfurnace
  shatteredhalls slavepens underbog steamvault manatombs auchenai sethekk shadowlab mechanar botanica arcatraz oldhillsbrad
  blackmorass magisters`;
const listed = new Map(LIST.split('\n@').slice(1).map(p => p.trim().split('\n')).map(([k, ...l]) => [k as Dungeon, l]));

it('every dungeon has every boss WoW has there, each in his own place, or says why not', () => {
  const wrong: string[] = [];
  for (const k of ZONES.filter(z => isRift(z) && !isRaid(z))) {
    const rows = listed.get(k);
    if (!rows) { if (!OWED.split(/\s+/).includes(k)) wrong.push(`${k}: no list`); continue; }
    if (OWED.split(/\s+/).includes(k)) wrong.push(`${k}: listed, so no longer owed`);
    for (const l of rows.filter(l => l.startsWith('- '))) if (!/^- .+: .{8,}/.test(l)) wrong.push(`${k}: no reason given, ${l}`);
    const want = rows.filter(l => !l.startsWith('- ')).map(l => l.replace(/^last /, '').split(' ')[0] as GuardianId), z = zone(zoneSeed(7, k));
    const there = z.camps.filter(c => c.boss).map(c => c.enemies[0] as GuardianId);
    for (const id of want) {
      if (!there.includes(id)) wrong.push(`${k}: ${id} isn't there`);
      if (GUARDIANS[id]?.zone !== k) wrong.push(`${k}: ${id} belongs elsewhere`);
      if (!ENEMY_NAMES[id]) wrong.push(`${k}: ${id} has no name`);
    }
    for (const id of there) if (!want.includes(id)) wrong.push(`${k}: ${id} isn't on WoW's list`);
    if (want.at(-1) !== guardianIn(k)) wrong.push(`${k}: ${guardianIn(k)} should be last`);
  }
  for (const k of listed.keys()) if (!MAPS[k as keyof typeof MAPS]) wrong.push(`${k}: no such dungeon`);
  expect(wrong, 'scripts/wow-maps/dungeonbosses.txt, then bosses.mjs').toEqual([]);
});
