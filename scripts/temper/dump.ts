// What temper.py and sizes.py need of the game: every mob by its name in each place, the rares and the villains, and how tall ours are drawn.
//   npx esbuild scripts/temper/dump.ts --bundle --platform=node --define:import.meta.env='{}' --outfile=/tmp/temper/dump.cjs && node /tmp/temper/dump.cjs /tmp/temper
import fs from 'node:fs';
import { ZONE_RARES } from '../../src/engine/rareList';
import { PASSIVE } from '../../src/engine/tuning';
import { ZONE_VILLAINS } from '../../src/engine/villainList';
import { COAT_NAMES, LOCAL_NAMES } from '../../src/ui/localNames';

fs.writeFileSync(`${process.argv[2]}/ours.json`, JSON.stringify({ local: LOCAL_NAMES, coats: COAT_NAMES, passive: PASSIVE,
  rares: Object.fromEntries(Object.entries(ZONE_RARES).map(([z, l]) => [z, l.map(r => [r.as ?? r.of, r.name])])), villains: Object.fromEntries(Object.entries(ZONE_VILLAINS).map(([z, l]) => [z, l.map(v => [v.type, v.name])])) }));
