// What a zone's map holds: the WoW zone or dungeon it's laid out from, on our 4 m cells (data.ts; docs/zone-maps.md).
import type { People } from '../peoples';
import type { MarkKind } from '../landmarks';
import type { EnemyType } from '../tuning';
import type { GuardianId } from '../guardians';
import type { DungeonKind } from '../world';

/** How a dungeon's halls are built, where they're built at all (a cave's or a ruin's keep its look's own rock). */
export type HallStyle = 'keep' | 'gaol' | 'tinker' | 'scarlet' | 'temple' | 'blackrock' | 'scourge' | 'sunk' | 'titan' | 'elven';

export interface ZoneMap {
  /** Its name and its settlement's (a dungeon's: the camp at its way in), as close to WoW's as a small change allows. */
  name: string; sett: string;
  /** Its size in cells (both even: it's centred on the origin). */
  w: number; h: number;
  /** Whose ground, scenery, light and mobs' tables it uses; `grey`: all of it the look's second country (Desolace's). */
  look: DungeonKind; grey?: boolean; dungeon?: boolean; raid?: boolean; hall?: HallStyle;
  /** The settlement's middle and the boss's lair, in cells from the north-west corner. */
  settle: [number, number]; lair: [number, number];
  /** A raid's bosses, each standing in his own room (the last of them in the lair). */
  bosses?: [GuardianId, number, number][];
  /** Its named places: the landmark standing there ('': only the name). */
  marks: [string, MarkKind | '', number, number][];
  /** Its mobs' pockets: who, how hard (0 to 3), whether only a few lone ones, and the spots they're spread round. */
  pockets: [EnemyType, number, 0 | 1, [number, number][]][];
  /** Its small camps, a pack or two to five on the very spots WoW has them (scripts/wow-maps/camps.py): who, how hard, where. */
  bands?: [EnemyType, number, [number, number][]][];
  /** A dungeon's or raid's: every kind that may stand there (scripts/wow-maps/crowds.txt), so a room's mob brings along only those of its kind that WoW has there. */
  kinds?: EnemyType[];
  chests: [number, number][];
  /** The other side's town, as a side finds it (`mapFor`, pact.ts): its middle and its name; and its smaller places, by the
   *  landmark each stands at, with whose they are (posts.ts). */
  rival?: { at: [number, number]; name: string }; posts?: { at: string; who: People[] }[];
  /** A place in it nobody walks to (a cell of it): the other gunship, flown to by rocket pack. */
  apart?: [number, number];
  /** Its other country (Eversong's Dead Scar, the Ammen Vale's shore), row by row as `rows` is: `a` where it lies. */
  alt?: string;
  /** The ground, row by row from the north ('|' between), each run of cells its count (when over one) and its letter:
   *  `#` rock, `.` open, `w` woods, `=` road, `~` shallows, `%` a road through or over water, `v` deep water, `l` lava. */
  rows: string;
}
