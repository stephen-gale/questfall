// What the map scripts need to know of the game: its mobs, their tiers and variants, the quests, the landmarks' footings.
//   npx esbuild scripts/wow-maps/dump.ts --bundle --platform=node --outfile=/tmp/wk/dump.cjs && node /tmp/wk/dump.cjs /tmp/wk
import fs from 'node:fs';
import { markRadius, MARK_NAMES, type MarkKind } from '../../src/engine/landmarks';
import { BOSSES, ENEMIES, ENEMY_NAMES, VARIANTS } from '../../src/engine/tuning';
import { QUESTS } from '../../src/engine/talents';
import { TIER_TABLES } from '../../src/engine/world';

const out = process.argv[2];
const tiers = Object.fromEntries(Object.entries(TIER_TABLES).map(([k, t]) => [k, [...new Set(t.flat(3))]]));
fs.writeFileSync(`${out}/types.json`, JSON.stringify({ names: ENEMY_NAMES, tiers, tables: TIER_TABLES, variants: VARIANTS, bosses: BOSSES, quests: QUESTS, sizes: Object.fromEntries(Object.entries(ENEMIES).map(([k, v]) => [k, v.radius])) }));
fs.writeFileSync(`${out}/markr.json`, JSON.stringify(Object.fromEntries((Object.keys(MARK_NAMES) as MarkKind[]).map(k => [k, markRadius(k)]))));
