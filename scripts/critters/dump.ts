// The ground of every zone, dungeon and capital as laid out, for census.py.   npx esbuild scripts/critters/dump.ts --bundle --platform=node --outfile=/tmp/w/cdump.cjs && node /tmp/w/cdump.cjs /tmp/w/ground.json
import fs from 'node:fs';
import { MAPS, isRift } from '../../src/engine/maps';
fs.writeFileSync(process.argv[2], JSON.stringify(Object.fromEntries(Object.entries(MAPS).map(([k, m]) => [k, { name: m.name, rift: isRift(k as keyof typeof MAPS), rows: m.rows, settle: m.settle, w: m.w, h: m.h }]))));
