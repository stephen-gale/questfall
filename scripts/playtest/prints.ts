// What each check depends on, boiled down to a print: when a zone's or class's print differs from the one in log.json, it
// has changed since it was tested.
import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { zone, zoneSeed, ZONES, type ZoneKind } from '../../src/engine/world';
import { hasQuests, isRift } from '../../src/engine/maps';
import { ROAD } from '../../src/engine/rifts';
import { GUARDIANS } from '../../src/engine/guardians';
import { ABILITIES, CLASS_ABILITIES, ENEMIES, MAX_LEVEL, PASSIVES, RESOURCES, RIFT, ZONE_LEVEL } from '../../src/engine/tuning';
import { IDENTITY } from '../../src/engine/skills';
import { CLASSES, EPIC, SETS, type ClassId } from '../../src/engine/loot';
import { CLASS_TALENTS, mobScale } from '../../src/engine/talents';
import { zoneQuests } from '../../src/engine/sim';
import { character } from './lib';

const flat = (_: string, v: unknown) => v instanceof Map ? [...v] : v instanceof Set ? [...v] : typeof v === 'function' ? String(v) : typeof v === 'number' ? +v.toFixed(3) : v;
const hash = (...v: unknown[]) => createHash('sha1').update(JSON.stringify(v, flat)).digest('hex').slice(0, 10);
const file = (f: string) => existsSync(f) ? createHash('sha1').update(readFileSync(f)).digest('hex') : '';

const wild = (k: string) => zone(zoneSeed(7, k as ZoneKind));
const guardians = (k: string) => Object.entries(GUARDIANS).filter(([, g]) => g.zone === k);
const mobs = (k: string) => [...new Set([...wild(k).camps.flatMap(c => c.enemies), ...guardians(k).flatMap(([id, g]) => [id, g.escort])])].sort() as (keyof typeof ENEMIES)[];
const level = (k: string) => Math.max(4, Math.min(MAX_LEVEL, (ZONE_LEVEL as Record<string, number>)[k]));

/** Where everything is and what stands in the way. */
const layout = (k: string) => { const z = wild(k); return hash(z.start, z.flight, z.camps, z.paths, z.marks, z.lairs, z.exits, z.ridges, z.townCells, z.siteCells, z.dungeons); };
let any: ReturnType<typeof character>;
/** A zone's fights: its layout, mobs, guardian and quests, and how hard its level is. */
const fights = (k: string) => hash(layout(k), mobs(k).map(m => [m, ENEMIES[m]]), guardians(k), zoneQuests(any ??= character('knight', 60, 'shield', 1), k as ZoneKind), mobScale(level(k)));
/** What a zone shows: its layout, its mobs' and scenery's models. */
const looks = (k: string) => { const z = wild(k), kinds = new Set([...z.townCells.values(), ...z.siteCells.values()].flat().map(p => p.kind)); return hash(layout(k), mobs(k).map(m => [m, file(`public/models/${m}.glb`)]), [...kinds].sort().map(p => [p, file(`public/models/props/${p}.glb`)])); };
const kit = (c: string) => { const ids = [...CLASS_ABILITIES[c as ClassId], ...PASSIVES[c as ClassId]]; return hash(ids.map(i => [i, ABILITIES[i]]), CLASS_TALENTS[c as ClassId], RESOURCES, ...(['knight', 'paladin', 'rogue', 'druid'].includes(c) ? [IDENTITY.close] : [])); };

/** Each check: what it's logged by, and its print. */
export const CHECKS: Record<string, { by: 'zone' | 'class'; only?: (k: string) => boolean; print: (k: string) => string }> = {
  walk: { by: 'zone', print: layout },
  play: { by: 'zone', only: k => hasQuests(k as ZoneKind), print: fights },
  dungeon: { by: 'zone', only: k => isRift(k as ZoneKind), print: k => hash(fights(k), RIFT, ROAD.filter(st => st.zone === k)) },
  screen: { by: 'zone', print: looks },
  classPlay: { by: 'class', print: kit },
  rift: { by: 'class', print: c => hash(kit(c), SETS.map(s => s[c as ClassId]), RIFT, EPIC.budget) },
  buttons: { by: 'class', print: kit },
};
const NAMES = { zone: ZONES as string[], class: CLASSES as readonly string[] };
/** What a check is logged for: every zone or class, or those it's `only` for. */
export const namesOf = (c: string) => NAMES[CHECKS[c].by].filter(CHECKS[c].only ?? (() => true));

/** Code every zone and class goes through. A change here can't be pinned on one, so it asks for a sample. */
export const SHARED = { play: ['src/engine/sim.ts', 'src/engine/nav.ts', 'src/engine/tuning.ts', 'src/engine/skills.ts'], screen: ['src/ui/view.ts', 'src/ui/world.ts', 'src/ui/gfx.ts', 'src/ui/models.ts'] };
export const sharedPrint = (files: string[]) => hash(files.map(file));
