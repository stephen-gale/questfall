// What a zone's map holds: the WoW zone or dungeon it's laid out from, on our 4 m cells (data.ts; docs/zone-maps.md).
import type { GuardianId } from '../guardians';
import type { MarkKind } from '../landmarks';
import type { Side } from '../town';
import type { EnemyType } from '../tuning';
import type { DungeonKind, ZoneKind } from '../world';

/** How a dungeon's halls are built, where they're built at all (a cave's or a ruin's keep its look's own rock). */
export type HallStyle = 'keep' | 'gaol' | 'tinker' | 'scarlet' | 'temple' | 'blackrock' | 'scourge' | 'sunk' | 'titan' | 'elven';

export interface ZoneMap {
  /** Its name and its settlement's (a dungeon's: the camp at its way in), as close to WoW's as a small change allows. */
  name: string; sett: string;
  /** Its size in cells (both even: it's centred on the origin). */
  w: number; h: number;
  /** Whose ground, scenery, light and mobs' tables it uses; `grey`: all of it the look's second country (Desolace's). */
  look: DungeonKind; grey?: boolean; dungeon?: boolean; hall?: HallStyle;
  /** The settlement's middle and the boss's lair, in cells from the north-west corner. */
  settle: [number, number]; lair: [number, number];
  /** The ways on foot to its neighbours: the side, and how far along it (cells). */
  exits: [ZoneKind, Side, number][];
  /** Its named places: the landmark standing there ('': only the name). */
  marks: [string, MarkKind | '', number, number][];
  /** Its mobs' pockets: who, how hard (0 to 3), whether only a few lone ones, and the spots they're spread round. */
  pockets: [EnemyType, number, 0 | 1, [number, number][]][];
  chests: [number, number][];
  /** A raid's captains: bosses short of its last, each standing in a hall of his own (cells), down till you next come in. */
  captains?: [GuardianId, number, number][];
  /** The ground, row by row from the north ('|' between), each run of cells its count (when over one) and its letter:
   *  `#` rock, `.` open, `w` woods, `=` road, `~` shallows, `%` a road through or over water, `v` deep water, `l` lava. */
  rows: string;
}
