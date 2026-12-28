// WoW's critters, a row each (Steve, 2026-12-28, "1, 2, 3, 4, 6, 7, 9": gap 7): which shape it has (public/models/critters.glb, scripts/critters/critters.py), how big it's drawn and its coat, from
// its own picture (docs/critters.md). Where each lives is critterSpots.ts.

/** A coat: its back, its paler underside, what's dark on it (nose, hooves, claws), its horn, beak or bare skin, its face or second colour, its eyes. */
type Coat = readonly [number, number, number, number, number, number];
/** What lies over the coat: a cow's patches, spots, bands across it, a deer's pale dots, tabby streaks, ribs, or a shell's plates; in which colour. */
export const PATTERN = { patches: 1, spots: 2, bands: 3, dots: 4, tabby: 5, ribs: 6, plates: 7 } as const;
export interface CritterKind { shape: ShapeId; size: number; coat: Coat; pattern?: keyof typeof PATTERN; ink?: number; /** how much it glows */ glow?: number; /** how close its pattern's bands or patches lie, where it isn't as its shape has it */ every?: number; /** seen through, as a ghost */ ghost?: true }

/** How each shape goes about: how fast it ambles and bolts (m/s), its `hop` (m a bound; none walks) or its `step` (m a stride), how far its head goes down to eat, how often it sits up, how far it
 *  strays from its place (m), its shadow (half its width and length, m), how thick it is lying dead, and whether it's a crawling thing (it dies on its back) or goes into the shallows. */
export interface ShapeWay { walk: number; bolt: number; hop?: number; step?: number; eat: number; sits?: number; roam: number; shade: [number, number]; lies: number; bug?: true; wades?: true; floats?: true }
const way = (walk: number, bolt: number, gait: { hop?: number; step?: number }, eat: number, roam: number, shade: [number, number], lies: number, more: Partial<ShapeWay> = {}): ShapeWay => ({ walk, bolt, ...gait, eat, roam, shade, lies, ...more });
export const SHAPES = {
  rabbit: way(1.5, 6, { hop: 0.55 }, 0.8, 4, [0.17, 0.3], 0.11), squirrel: way(1.6, 6, { hop: 0.42 }, 0.7, 4, [0.12, 0.26], 0.07, { sits: 0.6 }), rat: way(1.1, 5, { step: 0.3 }, 0.35, 4, [0.12, 0.3], 0.08, { sits: 0.25 }),
  marmot: way(0.9, 4.5, { step: 0.3 }, 0.5, 3, [0.15, 0.3], 0.1, { sits: 0.65 }), skunk: way(0.8, 3.5, { step: 0.34 }, 0.6, 4, [0.14, 0.3], 0.09), frog: way(1.1, 4, { hop: 0.5 }, 0, 2.5, [0.2, 0.2], 0.09, { wades: true }),
  snake: way(0.6, 2.6, { step: 0.5 }, 0, 4, [0.1, 0.55], 0.03), deer: way(0.9, 7.5, { step: 1.15 }, 1.75, 6, [0.3, 0.62], 0.14), gazelle: way(0.9, 8, { step: 1.2 }, 1.8, 6, [0.28, 0.62], 0.14),
  cow: way(0.55, 3.5, { step: 1.2 }, 1.15, 4, [0.5, 1.05], 0.36), sheep: way(0.55, 4, { step: 0.7 }, 1.05, 4, [0.4, 0.58], 0.27), ram: way(0.65, 4.5, { step: 0.8 }, 1.1, 4, [0.34, 0.6], 0.2), horse: way(0.8, 8, { step: 1.7 }, 1.75, 5, [0.45, 1.1], 0.27),
  swine: way(0.7, 4, { step: 0.55 }, 0.6, 4, [0.28, 0.52], 0.17), chicken: way(0.8, 4, { step: 0.26 }, 1.75, 3, [0.16, 0.26], 0.09), turkey: way(0.6, 4, { step: 0.36 }, 1.7, 3, [0.32, 0.3], 0.16), penguin: way(0.45, 2.5, { step: 0.22 }, 0.4, 3, [0.24, 0.24], 0.16),
  cat: way(0.8, 6, { step: 0.5 }, 0.5, 4, [0.13, 0.38], 0.08), roach: way(0.9, 3, { step: 0.16 }, 0, 3, [0.16, 0.24], 0.09, { bug: true }), beetle: way(0.5, 2, { step: 0.16 }, 0, 3, [0.2, 0.24], 0.17, { bug: true }), spider: way(0.8, 3, { step: 0.26 }, 0, 3, [0.24, 0.26], 0.2, { bug: true }),
  scorpion: way(0.6, 2.4, { step: 0.22 }, 0, 3, [0.18, 0.3], 0.1, { bug: true }), maggot: way(0.18, 0.5, { step: 0.12 }, 0, 1.5, [0.12, 0.26], 0.08), crab: way(0.6, 2.4, { step: 0.26 }, 0, 3, [0.3, 0.26], 0.18, { bug: true, wades: true }),
  lizard: way(0.9, 3.5, { step: 0.26 }, 0, 3, [0.14, 0.34], 0.05), turtle: way(0.22, 0.6, { step: 0.2 }, 0.3, 2.5, [0.22, 0.28], 0.2, { bug: true, wades: true }), broom: way(0.35, 0.35, { step: 0.6 }, 0, 4, [0.2, 0.14], 0.05), wisp: way(0.6, 2, { step: 1 }, 0, 6, [0, 0], 0, { floats: true }),
} satisfies Record<string, ShapeWay>;
export type ShapeId = keyof typeof SHAPES;

const k = (shape: ShapeId, size: number, coat: Coat, more: Partial<CritterKind> = {}): CritterKind => ({ shape, size, coat, ...more });
const RAT = (back: number, skin: number, size = 1.7, eye = 0x14100e, more: Partial<CritterKind> = {}) => k('rat', size, [back, 0x9a8874, 0x2c2420, skin, back, eye], more);
const RABBIT = (back: number, under: number, ear: number, size = 1.5) => k('rabbit', size, [back, under, 0x54382c, ear, under, 0x1c1210]);
const FROG = (back: number, under: number, leg: number, ink: number | null, size = 1.75) => k('frog', size, [back, under, 0x2a2a1e, leg, leg, 0xf0c838], ink === null ? {} : { pattern: 'spots', ink });
const SNAKE = (back: number, under: number, lip: number, ink: number | null, size = 2) => k('snake', size, [back, under, 0x1c1a16, 0xb03030, lip, 0xf0c030], ink === null ? {} : { pattern: 'bands', ink });
const DEER = (back: number, under: number, size: number, ink: number | null, eye = 0x1a1210) => k('deer', size, [back, under, 0x34343e, 0xc09070, back, eye], ink === null ? {} : { pattern: 'dots', ink });
const SPIDER = (back: number, leg: number, dark: number, size = 1.65, more: Partial<CritterKind> = {}) => k('spider', size, [back, dark, dark, 0xc0a080, leg, 0xe03020], more);
const CAT = (back: number, paw: number, eye: number, more: Partial<CritterKind> = {}) => k('cat', 1.3, [back, 0xb8a894, 0x2a2024, 0xd09a90, paw, eye], more);
const CHICKEN = k('chicken', 1.3, [0xf2ead8, 0xdccdb0, 0x3a2c20, 0xe8942c, 0xc82a20, 0x140e0c]), TURKEY = k('turkey', 1.3, [0x2a2628, 0x94765a, 0x6a4c34, 0xc83a30, 0x5c88b0, 0x100c0a]);
const ROACH = (back: number, second: number) => k('roach', 1.8, [back, back, 0x2a1810, 0x6a3c1c, second, 0x100a08]);
const CRAB = (back: number, under: number, claw: number) => k('crab', 1.6, [back, under, 0x2a2420, under, claw, 0x14100e]);
const HORSE = (back: number, sock: number, mane: number, face: number) => k('horse', 0.95, [back, sock, mane, 0xc8b090, face, 0x120e0c]);

export const CRITTERS: Record<string, CritterKind> = {
  'Rabbit': RABBIT(0x8f6e4e, 0xd2b48e, 0xcf9c78), 'Hare': RABBIT(0xa88458, 0xeadfca, 0xd8a888, 1.6), 'Arctic Hare': RABBIT(0xf0eeea, 0xffffff, 0xe89a78, 1.6), 'Alpine Hare': RABBIT(0xf0eeea, 0xffffff, 0xe89a78, 1.6), 'Fluffy': RABBIT(0xf4f0ea, 0xffffff, 0xf0b0a0), 'Thudder': RABBIT(0x77706c, 0xc8c0b8, 0xd0a090, 1.5),
  'Squirrel': k('squirrel', 1.7, [0xb85a28, 0xf0dcb8, 0x40241a, 0xc08060, 0xf0dcb8, 0x120c0a]), 'Grizzly Squirrel': k('squirrel', 1.7, [0x7c5438, 0xe0ccb0, 0x34221a, 0xb08060, 0xe0ccb0, 0x120c0a]), 'Noarm': k('squirrel', 1.7, [0xb85a28, 0xf0dcb8, 0x40241a, 0xc08060, 0xf0dcb8, 0x120c0a]),
  'Infected Squirrel': k('squirrel', 1.7, [0x5a6034, 0x9a9868, 0x342c1a, 0x8a7a50, 0x9a9850, 0xf8e830]), 'Alpine Chipmunk': k('squirrel', 1.4, [0x9a5430, 0xf0e4d0, 0x3a241a, 0xc08060, 0xf0e4d0, 0x120c0a]),
  'Rat': RAT(0x7a5c42, 0xd09a84), 'Black Rat': RAT(0x3a3c46, 0xd88e84), 'Tainted Rat': RAT(0x6a745a, 0xd8cca0, 1.7, 0xf0d830), 'Fjord Rat': RAT(0x6c5a4c, 0xd09a84), "Zul'Drak Rat": RAT(0x5c5248, 0xc89080), 'Dig Rat': RAT(0x8a6a44, 0xd0a084), 'Sewer Rat': RAT(0x4c4a48, 0xc88c80),
  'Undercity Rat': RAT(0x4a4a50, 0xc88c84), 'Mouse': RAT(0xf0eeec, 0xeea6a0, 1.05, 0xc02828),
  'Prairie Dog': k('marmot', 1.65, [0xb88a50, 0xe8d0a0, 0x34241a, 0xc09070, 0x8a6238, 0x100c0a]), 'Borean Marmot': k('marmot', 1.75, [0xa27c50, 0xe0cca4, 0x2e221a, 0xc09070, 0x6e5034, 0x100c0a]), 'Brown Marmot': k('marmot', 1.75, [0x84603c, 0xd0b488, 0x2a1e16, 0xb08868, 0x5c4028, 0x100c0a]),
  'Skunk': k('skunk', 1.55, [0x24222a, 0xf2efe8, 0x18161a, 0xd8a098, 0x24222a, 0x0c0a0a]), 'Mountain Skunk': k('skunk', 1.55, [0x24222a, 0xf2efe8, 0x18161a, 0xd8a098, 0x24222a, 0x0c0a0a]), 'Flora': k('skunk', 1.55, [0x24222a, 0xf2efe8, 0x18161a, 0xe8a8a8, 0x24222a, 0x0c0a0a]),
  'Toad': FROG(0x86705e, 0xc4ae98, 0x7a6452, 0x4a3a30), 'Frog': FROG(0x4a9a34, 0xc8d890, 0xe08838, null, 1.55), 'Huge Toad': FROG(0xc8a838, 0xe8d898, 0x5c8a38, 0x54421c, 2.2), 'Biletoad': FROG(0xd07828, 0xe8c080, 0x5a5a9c, 0x7a3a1c, 2), 'Lake Frog': FROG(0x2c54b0, 0x88b0dc, 0x3050a0, 0x1a2a48, 1.55),
  'Steam Frog': FROG(0x7a8a4a, 0xd0d0a0, 0x8a7a44, 0x3c4424, 1.55), 'Borean Frog': FROG(0x5a8a70, 0xd0dcc8, 0x4c7a62, 0x2a4438, 1.55), 'Scalawag Frog': FROG(0x4a9a34, 0xc8d890, 0xe08838, null, 1.55),
  'Snake': SNAKE(0x6a7a3a, 0xc8c08a, 0x7a8a44, 0x3c4420), 'Adder': SNAKE(0x2c4a48, 0x8a9a80, 0x5c7a50, null), 'Moccasin': SNAKE(0xa8622c, 0xd8b880, 0xb87038, 0x5a6a34), 'Rattlesnake': { ...SNAKE(0x6e9a5c, 0xc8d0a8, 0x7c9c5c, 0x1c2420), every: 78 }, 'Sidewinder': SNAKE(0xc09a60, 0xe8d8b0, 0xc8a46c, 0x7a5430),
  'Deer': DEER(0xa08058, 0xe8dcc4, 1, 0xf6ecd8), 'Fawn': DEER(0xaa8c64, 0xece0ca, 0.62, 0xfaf2e0), 'Bambina': DEER(0xaa8c64, 0xece0ca, 0.62, 0xfaf2e0), 'Mother of Bambina': DEER(0xa08058, 0xe8dcc4, 1, 0xf6ecd8), 'Sickly Deer': DEER(0x6e6a48, 0xaaa27a, 1, null, 0xe8d838), 'Infected Deer': DEER(0x46462e, 0x74704e, 1, null, 0xf0e030),
  'Gazelle': k('gazelle', 0.95, [0x382c2a, 0xf0e6d4, 0x201a1a, 0xc8b890, 0x5c4a44, 0x100c0a]), 'Sickly Gazelle': k('gazelle', 0.95, [0x2c8a48, 0x18281c, 0x141814, 0x2c4434, 0x3c9a54, 0xf0e030], { pattern: 'ribs', ink: 0x123420 }),
  'Cow': k('cow', 0.95, [0xf0ebe2, 0xd8a030, 0x2a2422, 0xe0a898, 0x2c2826, 0x0e0a0a], { pattern: 'patches', ink: 0x2c2826 }), 'Bess': k('cow', 0.95, [0xf0ebe2, 0xd8a030, 0x2a2422, 0xe0a898, 0x2c2826, 0x0e0a0a], { pattern: 'patches', ink: 0x2c2826 }),
  'Spectral Bovine': k('cow', 0.95, [0x5cb0dc, 0x90d8f8, 0x3070a8, 0x80c8ec, 0x4a98cc, 0xf0ffff], { ghost: true, glow: 0.5 }),
  'Sheep': k('sheep', 1, [0xf0ece2, 0xe0d8c8, 0x26221f, 0x6a5a50, 0x54504e, 0xd8c060]), 'Ewe': k('sheep', 1, [0xf0ece2, 0xe0d8c8, 0x26221f, 0x6a5a50, 0x54504e, 0xd8c060]), 'Ram': k('ram', 1, [0xa8845c, 0xe8dcc4, 0x2e2622, 0xd8c8a0, 0x9a7850, 0xc8a030]), 'Riding Ram': k('ram', 1.35, [0xd8d4cc, 0xf0ece4, 0x2e2a28, 0xa89878, 0xc4beb4, 0xc8a030]),
  'Horse': HORSE(0x8a4e2a, 0xf0e8dc, 0x241a16, 0x9a5c34), 'Old Blanchy': HORSE(0xd0c8b8, 0xf0ece4, 0x26221f, 0x5a524e), 'Young Blanchy': HORSE(0xdcd4c4, 0xf4f0e8, 0x2a2622, 0x6a625c), 'Swine': k('swine', 1.05, [0x8a727c, 0xc0a8a8, 0x262024, 0xc88c8c, 0x7a626c, 0x100c0c]),
  'Chicken': CHICKEN, 'Chicken Escapee': CHICKEN, 'Turkey': TURKEY, 'Fjord Turkey': TURKEY, 'Cat': CAT(0x34323a, 0x44424a, 0xf0d030), 'Badluck': CAT(0x24222a, 0x2c2a32, 0xf0d030), 'Effsee': CAT(0x5c5e68, 0x74767e, 0xd8d040, { pattern: 'tabby', ink: 0x2c2c34 }),
  'Salome': CAT(0x30282a, 0x4e4440, 0xe8c030, { pattern: 'patches', ink: 0x8a4c28 }), 'Mr. Bigglesworth': CAT(0xeae4da, 0x54484a, 0x60d8ff),
  'Roach': ROACH(0x8a4c1c, 0xc89038), 'Cockroach': ROACH(0x7a421c, 0xc08a34), 'Tainted Cockroach': ROACH(0x5a6428, 0x9aa038), 'Nether Roach': ROACH(0x5a3a7a, 0xa880c8), 'Beetle': k('beetle', 1.65, [0xd8d0c4, 0x4a3a50, 0x3a2c40, 0x6a5a6a, 0x6c5080, 0x100c0c], { pattern: 'spots', ink: 0xa83a2c }), 'Dung Beetle': k('beetle', 1.7, [0xd0c8bc, 0x5a2420, 0x401c1c, 0x7a3a34, 0x94302a, 0x100c0c], { pattern: 'spots', ink: 0xb8321e }),
  'Fire Beetle': k('beetle', 1.65, [0xc0341c, 0x4a1c14, 0x28120e, 0x6a3020, 0x7a2c1a, 0xf0d040], { pattern: 'spots', ink: 0x2c5a30 }), 'Gold Beetle': k('beetle', 1.65, [0xc89a3c, 0x6a4c20, 0x3a2a18, 0x8a6a34, 0xa07c34, 0x100c0c]),
  'Spider': SPIDER(0x9a6464, 0x7c5a50, 0x3a2a28), 'Blood Spider': SPIDER(0x8a2420, 0x5a1c1c, 0x2a1010), 'Crystal Spider': SPIDER(0x5c9cd8, 0x5a9cb0, 0x2c5a90, 1.65, { glow: 0.3 }), 'Plagued Insect': SPIDER(0x4a3a2c, 0x5a4a34, 0x241c16), 'Frozen Insect': SPIDER(0x8ab4cc, 0x7098b4, 0x3a586c), 'Skittering Cavern Crawler': SPIDER(0x54504c, 0x6a6258, 0x28241f),
  'Scorpion': k('scorpion', 1.7, [0x7a3440, 0x5a2830, 0x201418, 0x8a5048, 0x4a2028, 0x0c0808]), 'Stripe-Tailed Scorpid': k('scorpion', 1.7, [0xc8ac80, 0xe8dcc0, 0x4a3424, 0xa08860, 0xb08c5c, 0x100c0a], { pattern: 'bands', ink: 0x7c5c3c }),
  'Maggot': k('maggot', 1.5, [0xe8dcb4, 0xf4ecd4, 0x3c2a1c, 0xc8a468, 0xd8c890, 0x100c0a], { pattern: 'bands', ink: 0xb8a070 }), 'Larva': k('maggot', 1.5, [0xe8dcb4, 0xf4ecd4, 0x3c2a1c, 0xc8a468, 0xd8c890, 0x100c0a], { pattern: 'bands', ink: 0xb8a070 }), 'Devouring Maggot': k('maggot', 2.4, [0xd8c8a0, 0xf0e4c4, 0x3c2418, 0xa86848, 0xc8b080, 0x100c0a], { pattern: 'bands', ink: 0x9a7c54 }),
  'Crab': CRAB(0x4c7a9c, 0xd8dcd4, 0x5c8cac), 'Shore Crab': CRAB(0x4c7a9c, 0xd8dcd4, 0x5c8cac), 'Lava Crab': CRAB(0x9a2c1c, 0xe8d8bc, 0xa83c28), 'Spiky Lizard': k('lizard', 1.9, [0x5a3424, 0xa08850, 0x2a1e18, 0xa02c20, 0x5c4a28, 0xf0b030]),
  'Sewer Crocolisk': k('lizard', 3, [0xd8d8cc, 0xf0ece0, 0x4a4844, 0xb8b4a4, 0xe0dcd0, 0xe04030]), 'Turquoise Turtle': k('turtle', 1.6, [0x7ad0c4, 0xd8d0a0, 0x2a3a34, 0x8a9a78, 0x5c9c74, 0x100c0a], { pattern: 'plates', ink: 0x1c7a78 }),
  'Glacier Penguin': k('penguin', 1.15, [0x22343c, 0xf4f4f0, 0x3a3228, 0xd8a038, 0x5a2c28, 0x100c0c]), 'Tundra Penguin': k('penguin', 1.15, [0x22343c, 0xf4f4f0, 0x3a3228, 0xd8a038, 0x5a2c28, 0x100c0c]), 'Fjord Penguin': k('penguin', 1.15, [0x26262c, 0xf4f4f0, 0x3a3228, 0xe0a038, 0xd8b848, 0x100c0c]),
  'Broom': k('broom', 1, [0x8a4c2c, 0xd8b060, 0x5a3420, 0x8a4c2c, 0xb87038, 0x000000]), 'Wisp': k('wisp', 1, [0xa8d8ff, 0xffffff, 0, 0, 0, 0], { glow: 1 }), "Shen'dralar Wisp": k('wisp', 1, [0xc0a8ff, 0xffffff, 0, 0, 0, 0], { glow: 1 }),
};
