// What the census needs of ours: npx esbuild scripts/junk/dump.ts --bundle --platform=node --define:import.meta.env='{}' --outfile=<work>/dump.cjs && WORK=<work> node <work>/dump.cjs
import fs from 'node:fs';
import { GUARDIANS } from '../../src/engine/guardians';
import { DUNGEON_BOSSES } from '../../src/engine/dungeonBosses';
import { ENEMY_NAMES } from '../../src/engine/tuning';
import { MAPS } from '../../src/engine/maps';
import { LOCAL_NAMES } from '../../src/ui/localNames';
const of = (o: object) => Object.fromEntries(Object.entries(o).map(([k, v]: [string, { base?: string; zone?: string }]) => [k, [v.base, v.zone]]));
fs.writeFileSync(`${process.env.WORK}/ours.json`, JSON.stringify({ bosses: { ...of(DUNGEON_BOSSES), ...of(GUARDIANS) }, names: ENEMY_NAMES, local: LOCAL_NAMES,
  maps: Object.fromEntries(Object.entries(MAPS).map(([k, m]) => [k, [...new Set([...(m.pockets ?? []), ...(m.bands ?? [])].map(p => (p as unknown as string[])[0]).concat((m.kinds ?? []).map(q => typeof q === 'string' ? q : (q as unknown as string[])[0])))]])) }));
