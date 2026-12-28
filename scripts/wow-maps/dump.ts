// What the map scripts need to know of the game: its mobs, their tiers and variants, the quests, the landmarks' footings.
//   npx esbuild scripts/wow-maps/dump.ts --bundle --platform=node --outfile=/tmp/wk/dump.cjs && node /tmp/wk/dump.cjs /tmp/wk
import fs from 'node:fs';
import { markRadius, MARK_NAMES, type MarkKind } from '../../src/engine/landmarks';
import { BOSSES, ENEMIES, ENEMY_NAMES, lives, VARIANTS } from '../../src/engine/tuning';
import { QUESTS } from '../../src/engine/talents';
import { guardianIn } from '../../src/engine/guardians';
import { isRift, MAPS } from '../../src/engine/maps';
import { LOCAL_NAMES } from '../../src/ui/localNames';

const out = process.argv[2];
// (Which mobs a look has: those of the zones sharing it.)
const tiers: Record<string, string[]> = {};
for (const m of Object.values(MAPS)) tiers[m.look] = [...new Set([...(tiers[m.look] ?? []), ...m.pockets.map(p => p[0])])];
const kin = Object.fromEntries(VARIANTS.flatMap(v => [...v.kinds, ...(v.lead ?? [])].map(k => [k, v.kinds[0]])).reverse());
// (What crowds.py needs of the dungeons and raids as they stand.)
fs.writeFileSync(`${out}/ours.json`, JSON.stringify({ kin, names: ENEMY_NAMES, local: LOCAL_NAMES, maps: Object.fromEntries(Object.entries(MAPS).filter(([k]) => isRift(k as keyof typeof MAPS)).map(([k, m]) => [k, { settle: m.settle, lair: m.lair, bosses: m.bosses, last: guardianIn(k as keyof typeof MAPS), marks: m.marks, pockets: m.pockets, rows: m.rows }])) }));
fs.writeFileSync(`${out}/types.json`, JSON.stringify({ names: ENEMY_NAMES, tiers, variants: VARIANTS, bosses: BOSSES, quests: QUESTS, 
  kin, lives: Object.fromEntries((Object.keys(ENEMY_NAMES) as (keyof typeof ENEMY_NAMES)[]).map(k => [k, lives(k)])),
  sizes: Object.fromEntries(Object.entries(ENEMIES).map(([k, v]) => [k, v.radius])) }));
fs.writeFileSync(`${out}/markr.json`, JSON.stringify(Object.fromEntries((Object.keys(MARK_NAMES) as MarkKind[]).map(k => [k, markRadius(k)]))));
