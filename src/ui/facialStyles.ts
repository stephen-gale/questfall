// WoW's facial hair, tusks, tendrils and rings, by race and by its own names (docs/customisation.md has the pictures' names).
import type { Facial, Mark, On } from './facial';

type FLock = NonNullable<Facial['locks']>[number];
const HELD = 0xc6ccd4, LEATHER = 0xc4622a, TAN = 0xc79a63;
/** One on each side; one in the middle; a row between two ways. */
const T = (p: readonly On[], w: number, o: Partial<FLock> = {}): FLock => ({ p, w, both: true, ...o }), M = (p: readonly On[], w: number, o: Partial<FLock> = {}): FLock => ({ p, w, ...o });
const ring = (at: On, way: On, r: number, dye: number, both?: true) => ({ at, way, r, dye, both });
/** A dwarf's great moustache as far as the mouth's corners. */
const LIP = (w = 0.06): FLock => T([[0.6, 25.9, 0.035], [6, 26.5, 0.055], [12, 28, 0.055]], w, { root: 0.8, tip: 0.8, d: 0.6 });
/** A tongue lolling over the chin. */
const TONGUE = (dye: number): FLock => M([[0, 28, -0.05, 0, 0.005], [0, 28, 0.01, 0, -0.03], [0, 28, 0.035, 0, -0.075, 0.012], [0, 28, 0.03, 0, -0.15, 0.015], [0, 28, 0.02, 0, -0.225, 0.005]], 0.05, { dye, d: 0.3, root: 0.8, tip: 0.25 });
/** The straps crossed on the nose, on round the head to its back. */
const STRAPS: NonNullable<Facial['wraps']> = [{ p: [[37, 33, 0.0], [56, 41, 0.012], [80, 44, 0.03], [110, 43, 0.012], [145, 34, 0.012], [180, 24, 0.012]], both: true, w: 0.024, d: 0.3, dye: 0x3a261c, root: 1, tip: 1 }, { p: [[42, -20, 0.004], [62, -26, 0.004], [90, -30, 0.004], [135, -26, 0.012], [180, -20, 0.012]], both: true, w: 0.024, d: 0.3, dye: 0x3a261c, root: 1, tip: 1 }];
const NOSE = { on: [0, 27, 0.02, 0, -0.045, 0.0] as On, r: 0.07, dye: 0xc58a3a, fine: 0.16 };
const TUSK = (p: readonly On[], w: number): FLock => T(p, w, { horn: true, d: 1, root: 1, tip: 0.05 });
/** A Draenei's tendril: skin, thick at the jaw, to a point. */
const TENDRIL = (p: readonly On[], w: number, o: Partial<FLock> = {}): FLock => T(p, w, { skin: true, d: 0.95, root: 0.9, tip: 0.12, ...o });

const TROLL: Record<string, Facial> = {
  Tusked: { locks: [TUSK([[8, 27.4, -0.02], [13, 27.6, 0.06, 0.06, -0.04, 0.05], [15, 27, 0.06, 0.16, 0.02, 0.05], [15, 26, 0.06, 0.18, 0.13, 0.05]], 0.052)] },
  Gougers: { locks: [TUSK([[8, 27.4, -0.02], [11, 28, 0.06, 0.03, -0.05, 0.06], [11, 28, 0.06, 0.05, -0.1, 0.16], [11, 28, 0.06, 0.03, -0.09, 0.28]], 0.062)] },
  Mammoth: { locks: [TUSK([[8, 27.2, -0.03], [11, 28, 0.07, 0.03, -0.09, 0.07], [11, 28, 0.07, 0.05, -0.28, 0.1], [11, 28, 0.07, 0.12, -0.46, 0.17], [11, 28, 0.07, 0.24, -0.52, 0.27]], 0.066)] },
  Upturned: { locks: [TUSK([[8, 27.6, -0.02], [13, 27.6, 0.07, 0.05, -0.04, 0.07], [13, 27, 0.07, 0.12, 0.06, 0.1], [13, 26, 0.07, 0.11, 0.19, 0.11], [13, 26, 0.07, 0.05, 0.3, 0.09]], 0.058)] },
  Bridle: { locks: [TUSK([[8, 27.4, -0.02], [13, 27.6, 0.06, 0.05, -0.02, 0.02], [15, 27.6, 0.06, 0.13, -0.05, -0.05], [15, 27.6, 0.06, 0.15, -0.16, -0.1]], 0.045)] },
};

/** Trolls' warpaint: white, and their hair's own colour. */
const PALE = 0xece8de, whole = (top: number, foot: number, half: number): Mark => ({ shape: [[0, top], [half, top + 4], [half, foot - 8], [half * 0.7, foot], [0, foot], [-half * 0.7, foot], [-half, foot - 8], [-half, top + 4]], colour: PALE, strength: 0.8, soft: 5 });
const CHIN = (colour?: number): Mark => ({ shape: [[0, 80], [22, 80], [24, 92], [14, 99], [0, 99], [-14, 99], [-24, 92], [-22, 80]], colour, strength: 0.85, soft: 3 });
const PAINT: Record<string, readonly Mark[]> = {
  'Tusked Mask': [whole(4, 78, 38), { shape: [[2, 2], [12, 4], [30, 10], [38, 18], [40, 44], [35, 40], [33, 24], [22, 16], [10, 14], [4, 18]], both: true }, { shape: [[38, 40], [38, 56], [28, 66], [32, 52]], both: true }, { shape: [[0, 80], [5, 80], [4, 99], [0, 99], [-4, 99], [-5, 80]] }, { shape: [[9, 81], [15, 81], [12, 98], [9, 98]], both: true }, { shape: [[19, 81], [24, 82], [19, 96]], both: true }],
  'Warpaint Gougers': [{ shape: [[2, 6], [18, 3], [36, 10], [38, 19], [22, 16], [4, 18]], colour: PALE, both: true, strength: 0.85, soft: 3 }, { shape: [[8, 30], [14, 22], [34, 22], [40, 32], [36, 46], [20, 48], [9, 42]], both: true, soft: 3 }, { shape: [[0, 79], [13, 79], [11, 92], [5, 99], [-5, 99], [-11, 92], [-13, 79]], colour: PALE, strength: 0.9, soft: 2 }],
  'Striped Mammoth': [{ shape: [[0, 0], [38, 0], [40, 12], [30, 18], [0, 18], [-30, 18], [-40, 12], [-38, 0]], soft: 2 }, { shape: [[0, 20], [40, 18], [42, 42], [24, 48], [10, 40], [0, 34], [-10, 40], [-24, 48], [-42, 42], [-40, 18]], colour: PALE, strength: 0.88, soft: 2.5 }, { shape: [[0, 36], [9, 42], [24, 50], [40, 46], [38, 62], [16, 64], [0, 66], [-16, 64], [-38, 62], [-40, 46], [-24, 50], [-9, 42]], soft: 2 }, CHIN()],
  'Painted Upturned': [whole(2, 78, 39), { shape: [[4, 8], [18, 4], [32, 10], [30, 15], [16, 11], [6, 16]], both: true, soft: 2 }, CHIN()],
  'Painted Bridle': [{ shape: [[4, 22], [38, 17], [42, 30], [38, 46], [22, 48], [8, 42]], both: true, colour: PALE, strength: 0.85, soft: 3 }, { shape: [[0, 24], [6, 34], [12, 52], [16, 62], [0, 66], [-16, 62], [-12, 52], [-6, 34]], soft: 2 }, { shape: [[0, 2], [8, 8], [0, 17], [-8, 8]], soft: 1.5 }],
  'Spotted Mammoth': [{ shape: [[0, 1], [10, 3], [12, 11], [6, 18], [-6, 18], [-12, 11], [-10, 3]], soft: 1.5 }, { shape: [[22, 48], [30, 49], [31, 58], [22, 58]], both: true, soft: 1.5 }, { shape: [[0, 80], [4, 80], [3, 98], [-3, 98], [-4, 80]], colour: PALE, soft: 1.2 }, { shape: [[8, 81], [13, 81], [11, 97], [8, 97]], both: true, colour: PALE, soft: 1.2 }, { shape: [[17, 82], [21, 82], [17, 94]], both: true, colour: PALE, soft: 1.2 }],
};
/** Rings by where each race's women's ears are pierced: the lobe, and two places up the edge. */
const EARS = { human: [[0.375, 0.2, 0.0], [0.385, 0.315, -0.02], [0.372, 0.36, -0.03]], dwarf: [[0.39, 0.1, -0.01], [0.425, 0.24, 0.0], [0.41, 0.31, 0.0]], gnome: [[0.62, 0.19, 0.0], [0.77, 0.34, -0.05], [0.735, 0.25, -0.03]], orc: [[0.285, 0.23, -0.05], [0.4, 0.37, -0.17], [0.36, 0.31, -0.12]] } as const;
const hoop = (race: keyof typeof EARS, i: 0 | 1 | 2, r: number, pair = true, dye?: number) => { const [x, y, z] = EARS[race][i]; return { at: [x, y - r * 0.8, z] as const, r, both: pair ? true as const : undefined, dye, fine: r > 0.06 ? 0.16 : 0.24 }; };
const NOSTRIL = (r = 0.03, dye?: number) => ({ on: [3.6, 25.6, 0.004] as On, r, dye, fine: 0.2, across: true as const });
const BRONZE = 0xc58a3a;

export const FACIAL: Record<string, Record<string, Facial>> = {
  // (the Undead's Features: faces of their own, scripts/faces/rot.py)
  deathless_m: { Intact: {}, 'Rot-Kissed': { feature: 'rotkissed' }, Strapped: { feature: 'strapped', wraps: STRAPS }, 'Strapped Slackjaw': { feature: 'strappedslackjaw', wraps: STRAPS }, 'Strapped Drooler': { feature: 'strappeddrooler', wraps: STRAPS, locks: [TONGUE(0x1c5a40)] }, Rotting: { feature: 'rotting' }, 'Rotting Slackjaw': { feature: 'rottingslackjaw' }, 'Rotting Drooler': { feature: 'rottingdrooler', locks: [TONGUE(0x6e2450)] }, Bonejawed: { feature: 'bonejawed' }, Jawsome: { feature: 'jawsome' }, Toothy: { feature: 'toothy' }, 'Toothy Slackjaw': { feature: 'toothyslackjaw' }, Cheeky: { feature: 'cheeky' }, 'Cheeky Slackjaw': { feature: 'cheekyslackjaw' }, Putrid: { feature: 'putrid' }, 'Putrid Slackjaw': { feature: 'putridslackjaw' }, 'Putrid Drooler': { feature: 'putriddrooler', locks: [TONGUE(0x5a2a22)] }, },
  deathless_f: { Intact: {}, Stitched: { feature: 'stitched' }, Strapped: { feature: 'strapped', wraps: STRAPS.slice(1) }, Rotting: { feature: 'rotting' }, Bonejawed: { feature: 'bonejawed' }, Toothy: { feature: 'toothy' }, Cheeky: { feature: 'cheeky' }, Putrid: { feature: 'putrid' }, },
  human_m: {
    Clean: {},
    Bearded: { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.035, point: 0.2 } },
    Colonel: { shell: [{ lip: 0.07, thick: 1.3 }, { chin: 5, top: 34.5, hang: 0.02, point: 0.2 }] },
    Duelist: { shell: [{ lip: 0.06, thick: 1.1 }, { chin: 6, top: 35, hang: 0.03, point: 0.8 }], locks: [M([[0, 32.6, 0.005], [0, 34, 0.014], [0, 36.5, 0.016]], 0.02, { tip: 1 })] },
    Goatee: { shell: [{ chin: 11, top: 34, hang: 0.1, point: 0.6 }, { burns: 34 }] },
    Wizard: { shell: [{ lip: 0.06, join: true, chin: 13, hang: 0.15, point: 0.6, thick: 1.2 }, { burns: 33 }] },
    Chops: { shell: { lip: 0.05, chops: [11.8, 38], thick: 1.15 } },
    'Van Dyke': { shell: { lip: 0.05, join: true, chin: 13, hang: 0.08, point: 0.5, thick: 1.1 } },
    Mustachioed: { shell: { lip: 0.13, thick: 1.6 } },
  },
  nightelf_m: {
    Clean: {},
    Groomed: { shell: { lip: 0.03, join: true, chin: 15, cheeks: true, hang: 0.025, thick: 0.6 } },
    Bearded: { shell: { chin: 15, cheeks: true, hang: 0.3, point: 0.55, thick: 1.1 }, locks: [T([[27, 27, 0.01], [27, 33, 0.03], [25, 36, 0.05, 0.01, -0.12, 0.02]], 0.06, { rag: 0.2, tip: 0.1 })] },
    Mustachioed: { shell: { burns: 34 }, locks: [T([[0.6, 26.8, 0.012], [7, 27.4, 0.03], [13, 29.5, 0.04, 0.02, -0.02, 0], [15, 32, 0.05, 0.08, -0.1, 0.02], [15, 34, 0.05, 0.16, -0.18, 0.02]], 0.036, { tip: 0.05 })] },
    Chops: { shell: [{ chin: 6.5, top: 35.5, hang: 0.03, point: 0.3, thick: 0.7 }, { burns: 35 }], locks: [{ p: [[29, 23, 0.0], [29, 30, 0.02], [27, 34, 0.05, 0, -0.1, 0.02], [25, 36, 0.05, 0, -0.26, 0.04]], to: [[23, 28.5, 0.0], [22, 31, 0.02], [21, 35, 0.04, 0, -0.03, 0.01], [21, 36, 0.05, 0, -0.1, 0.03]], n: 4, w: 0.045, both: true, rag: 0.15 }] },
    Goatee: { shell: [{ chin: 9, top: 33.5, hang: 0.36, point: 0.75, thick: 1.1 }, { burns: 32, thick: 0.6 }] },
  },
  bloodelf_m: {
    Clean: {},
    Point: { shell: { chin: 7, top: 38, hang: 0.03, point: 0.8 } },
    'Soul Patch': { locks: [M([[0, 32.8, 0.002], [0, 34, 0.018], [0, 36, 0.012]], 0.036, { root: 0.5, tip: 0.1 })] },
    Spike: { locks: [M([[0, 36.8, 0.0], [0, 38, 0.02], [0, 38.6, 0.02, 0, -0.06, 0.01]], 0.034, { root: 0.8, tip: 0.05 })] },
    'Pointed Chin': { shell: { chin: 7, top: 37, hang: 0.02, point: 0.5 }, locks: [M([[0, 38, 0.012], [0, 36.6, 0.014], [0, 35, 0.006]], 0.03, { tip: 0.05 })] },
    'Cropped Chin': { shell: { chin: 13, top: 37, hang: 0.012, thick: 0.6 } },
    'Soul Strip': { locks: [M([[0, 33.2, 0.004], [0, 35.4, 0.016], [0, 37.6, 0.016], [0, 38.6, 0.01]], 0.024, { root: 0.3, tip: 0.1 })] },
    Dagger: { locks: [M([[0, 34, 0.004], [0, 36.4, 0.02], [0, 38, 0.03, 0, -0.03, 0.01], [0, 38.4, 0.03, 0, -0.13, 0.02]], 0.042, { root: 0.3, tip: 0.03 })] },
    Goatee: { shell: { chin: 10, top: 37, hang: 0.03, point: 0.6 }, locks: [M([[0, 32.8, 0.002], [0, 34, 0.016], [0, 35.4, 0.01]], 0.026, { root: 0.5, tip: 0.1 })] },
    'Styled Chin': { shell: { chin: 11, top: 37.6, hang: 0.02, point: 0.4 }, locks: [T([[4, 38, 0.012], [9, 37, 0.016], [13, 35, 0.008]], 0.026, { tip: 0.05 }), M([[0, 38, 0.012], [0, 36.6, 0.014], [0, 35.6, 0.006]], 0.022, { tip: 0.05 })] },
  },
  dwarf_m: {
    Full: { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.72, point: 0.1, wide: 0.75, thick: 1.7, out: 0.54 }, locks: [LIP(0.075), T([[10, 28, 0.06], [15, 29.5, 0.08, 0.02, -0.03, 0.03], [17, 31, 0.08, 0.08, -0.12, 0.05], [17, 32, 0.08, 0.16, -0.22, 0.05]], 0.075, { tip: 0.1, d: 0.6 })] },
    'Double-Braided': { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.12, point: 0.1, thick: 1.5, out: 0.54 }, locks: [LIP(0.075), T([[10, 28, 0.06], [15, 28.6, 0.08, 0.06, -0.02, 0.03], [17, 29, 0.08, 0.17, -0.05, 0.03], [17, 30, 0.08, 0.29, -0.13, 0.01]], 0.08, { tip: 0.06, d: 0.6 }), T([[7, 38, 0.05, 0, 0, 0.02], [7, 38, 0.05, 0.05, -0.16, 0.12], [7, 38, 0.05, 0.08, -0.3, 0.17]], 0.12, { tip: 0.8 }), T([[7, 38, 0.05, 0.08, -0.3, 0.17], [7, 38, 0.05, 0.1, -0.46, 0.2], [7, 38, 0.05, 0.11, -0.64, 0.21]], 0.1, { braid: true, root: 1, tip: 0.85 }), T([[7, 38, 0.05, 0.11, -0.63, 0.21], [7, 38, 0.05, 0.12, -0.74, 0.22], [7, 38, 0.05, 0.14, -0.9, 0.21]], 0.1, { tip: 0.05 })],
      ties: [ring([7, 38, 0.05, 0.08, -0.31, 0.17], [7, 38, 0.05, 0.1, -0.46, 0.2], 0.1, HELD, true), ring([7, 38, 0.05, 0.11, -0.64, 0.21], [7, 38, 0.05, 0.12, -0.74, 0.22], 0.085, HELD, true)] },
    Groomed: { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.6, point: 0, wide: 0.5, thick: 1.6, out: 0.54 }, locks: [LIP(0.07), T([[10, 28, 0.06], [15, 30, 0.09, 0.02, -0.04, 0.04], [17, 32, 0.09, 0.08, -0.2, 0.08], [17, 33, 0.09, 0.14, -0.42, 0.1]], 0.062, { tip: 0.06, d: 0.7 })] },
    Short: { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.14, point: 0.1, thick: 1.3, out: 0.44 }, locks: [LIP(0.055), T([[11, 28.5, 0.05], [13, 32, 0.07], [13, 36, 0.09, 0.01, -0.06, 0.04], [13, 37, 0.1, 0.01, -0.22, 0.06]], 0.062, { tip: 0.1, d: 0.8 })], ties: [ring([13, 36, 0.09, 0.01, -0.07, 0.04], [13, 37, 0.1, 0.01, -0.22, 0.06], 0.056, HELD, true)] },
    'Grand Mustache': { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.4, point: 0.7, thick: 1.4, out: 0.56 }, locks: [LIP(0.085), T([[9, 27.8, 0.06], [14, 30, 0.1, 0, -0.03, 0.05], [15, 33, 0.1, 0.02, -0.18, 0.1], [15, 34, 0.1, 0.06, -0.38, 0.13], [15, 34, 0.1, 0.1, -0.6, 0.13]], 0.105, { tip: 0.05, d: 0.6 })] },
    'Braided Mustache': { shell: { lip: 0.05, join: true, chin: 13, cheeks: true, hang: 0.5, point: 0.55, thick: 1.5, out: 0.54 }, locks: [LIP(0.08), T([[9, 27.8, 0.06], [14, 30, 0.1, 0.02, -0.02, 0.05], [16, 32, 0.1, 0.06, -0.13, 0.07]], 0.085, { tip: 0.8, d: 0.7 }), T([[16, 32, 0.1, 0.06, -0.12, 0.07], [16, 32, 0.1, 0.09, -0.26, 0.09], [16, 32, 0.1, 0.09, -0.38, 0.1]], 0.075, { braid: true, root: 1, tip: 0.9 }), T([[16, 32, 0.1, 0.09, -0.37, 0.1], [16, 32, 0.1, 0.1, -0.46, 0.1], [16, 32, 0.1, 0.12, -0.58, 0.09]], 0.075, { tip: 0.05 }), M([[0, 38, 0.06, 0, -0.42, 0.24], [0, 38, 0.06, 0, -0.62, 0.27], [0, 38, 0.06, 0, -0.86, 0.26]], 0.1, { tip: 0.1, root: 0.7 })],
      ties: [ring([16, 32, 0.1, 0.06, -0.12, 0.07], [16, 32, 0.1, 0.09, -0.26, 0.09], 0.07, HELD, true), ring([16, 32, 0.1, 0.09, -0.37, 0.1], [16, 32, 0.1, 0.1, -0.46, 0.1], 0.066, HELD, true), ring([0, 38, 0.06, 0, -0.56, 0.265], [0, 38, 0.06, 0, -0.7, 0.27], 0.08, HELD)] },
    Styled: { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.36, point: 0, wide: 0.8, thick: 1.7, out: 0.54 }, locks: [LIP(0.08), T([[10, 28, 0.06], [15, 28.4, 0.08, 0.05, -0.03, 0.03], [17, 28, 0.08, 0.15, -0.02, 0.03], [17, 27, 0.08, 0.2, 0.07, 0.02], [17, 26, 0.08, 0.2, 0.19, 0.0]], 0.075, { tip: 0.05, d: 0.65 })] },
    Pointed: { shell: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.85, point: 0.8, wide: 0.4, thick: 1.5, out: 0.46 }, locks: [LIP(0.07), T([[10, 28, 0.06], [15, 30, 0.08, 0.03, -0.03, 0.04], [17, 32, 0.08, 0.08, -0.16, 0.06], [17, 33, 0.08, 0.1, -0.36, 0.08]], 0.066, { tip: 0.06, d: 0.7 })] },
    Braided: { shell: { lip: 0.05, join: true, chin: 13, cheeks: true, hang: 0.24, point: 0.5, thick: 1.4, out: 0.56 }, locks: [LIP(0.07), T([[9, 27.8, 0.06], [14, 30, 0.09, 0.02, -0.03, 0.05], [15, 32, 0.09, 0.05, -0.15, 0.08], [15, 32, 0.09, 0.06, -0.3, 0.09]], 0.07, { tip: 0.15, d: 0.75 }), M([[0, 38, 0.06, 0, -0.2, 0.17], [0, 38, 0.06, 0, -0.42, 0.24], [0, 38, 0.06, 0, -0.62, 0.26]], 0.11, { braid: true, root: 1, tip: 0.9 }), M([[0, 38, 0.06, 0, -0.61, 0.26], [0, 38, 0.06, 0, -0.74, 0.27], [0, 38, 0.06, 0, -0.92, 0.26]], 0.115, { tip: 0.1 })],
      ties: [ring([15, 32, 0.09, 0.05, -0.16, 0.08], [15, 32, 0.09, 0.06, -0.3, 0.09], 0.06, HELD, true), ring([0, 38, 0.06, 0, -0.21, 0.17], [0, 38, 0.06, 0, -0.42, 0.24], 0.11, HELD), ring([0, 38, 0.06, 0, -0.62, 0.26], [0, 38, 0.06, 0, -0.74, 0.27], 0.095, HELD)] },
    Humbug: { shell: { chin: 15, top: 34.5, cheeks: true, hang: 0.2, point: 0, wide: 0.35, thick: 1.4, out: 0.44 } },
    Grimbeard: { shell: { chin: 15, top: 33, cheeks: true, hang: 0.85, point: 0.5, wide: 0.5, thick: 1.6, out: 0.48 } },
  },
  gnome_m: {
    Clean: {},
    Goatee: { shell: { chin: 9, top: 34, hang: 0.18, point: 0, wide: 0.3, thick: 1.3 }, locks: [{ p: [[31, 20, 0.0], [30, 26, 0.03], [28, 32, 0.05], [27, 34, 0.05, 0.03, -0.12, 0.01]], to: [[27, 23, 0.0], [26, 28, 0.02], [25, 32, 0.04], [24, 33, 0.04, 0.0, -0.05, 0.01]], n: 3, w: 0.06, both: true, rag: 0.15 }] },
    Chops: { shell: { chops: [17, 37], thick: 1.6 }, locks: [LIP(0.075), T([[10, 28, 0.05], [15, 31, 0.06], [20, 34, 0.07, 0.01, -0.03, 0], [25, 33, 0.06], [29, 29, 0.04]], 0.075, { tip: 0.7, d: 0.6 }), T([[17, 33, 0.05], [19, 35, 0.06, 0, -0.04, 0.02], [19, 36, 0.06, 0.02, -0.14, 0.02]], 0.05, { tip: 0.05 })] },
    Waxed: { shell: { chin: 15, chops: [13, 40], hang: 0.4, point: 0.55, thick: 1.4 }, locks: [LIP(0.06), T([[9, 27.8, 0.05], [15, 28, 0.08, 0.05, -0.01, 0.03], [17, 27.6, 0.08, 0.2, 0.02, 0.02], [17, 27, 0.08, 0.44, 0.1, 0]], 0.052, { tip: 0.03 })] },
    Bearded: { shell: { chin: 15, cheeks: true, hang: 0.46, point: 0.3, wide: 0.6, thick: 1.8 }, locks: [LIP(0.085), T([[9, 27.8, 0.05], [15, 28.6, 0.09, 0.05, -0.02, 0.04], [17, 29, 0.09, 0.2, -0.05, 0.02], [17, 29, 0.09, 0.4, 0.0, -0.02]], 0.085, { tip: 0.04, d: 0.6 })] },
    Handlebars: { locks: [LIP(0.06), T([[9, 27.8, 0.05], [15, 28.2, 0.08, 0.04, -0.02, 0.03], [17, 28, 0.08, 0.17, 0, 0.02], [17, 27, 0.08, 0.23, 0.09, 0.01], [17, 26, 0.08, 0.17, 0.15, 0.01], [17, 26, 0.08, 0.1, 0.12, 0.01]], 0.058, { tip: 0.15, d: 0.7 }), M([[0, 36, 0.01], [0, 38, 0.03, 0, -0.04, 0.02], [0, 38, 0.03, 0, -0.26, 0.05]], 0.045, { root: 0.8, tip: 0.03 })] },
    Styled: { shell: { chin: 15, chops: [13, 40], hang: 0.26, point: 0, wide: 0.4, thick: 1.4 }, locks: [LIP(0.08), T([[9, 27.8, 0.05], [15, 28, 0.09, 0.04, 0, 0.03], [17, 27, 0.09, 0.15, 0.05, 0.02], [17, 26, 0.09, 0.2, 0.16, 0], [17, 25, 0.09, 0.19, 0.28, -0.02]], 0.08, { tip: 0.05, d: 0.6 })] },
    Mustachioed: { locks: [{ p: [[2, 26.6, 0.02], [3.5, 27.4, 0.05], [5, 29.5, 0.06, 0, -0.02, 0]], to: [[7, 26.8, 0.02], [11, 27.6, 0.05], [15, 30.5, 0.06, 0.02, -0.03, 0]], n: 4, w: 0.045, both: true, rag: 0.15, tip: 0.3 }] },
  },
  orc_m: {
    Clean: {},
    Rough: { marks: [{ shape: [[0, 80], [16, 80], [24, 68], [34, 62], [38, 66], [38, 90], [24, 99], [0, 99], [-24, 99], [-38, 90], [-38, 66], [-34, 62], [-24, 68], [-16, 80]], strength: 0.62, soft: 9 }] },
    'Groomed Beard': { shell: { chin: 14, top: 36.5, hang: 0.34, thick: 1.2, out: 0.3 } },
    'Cropped Beard': { shell: { chin: 15, top: 35.5, cheeks: true, hang: 0.08, thick: 1.1 } },
    'Wild Beard': { shell: { chin: 15, top: 35, cheeks: true, hang: 0.42, thick: 1.6, out: 0.32 }, locks: [{ p: [[24, 33, 0.03], [24, 36, 0.06, 0.02, -0.08, 0.01], [24, 37, 0.06, 0.06, -0.24, 0.03]], to: [[14, 36, 0.05], [14, 38, 0.07, 0.01, -0.12, 0.04], [14, 38, 0.07, 0.03, -0.36, 0.1]], n: 3, w: 0.06, both: true, rag: 0.25 }] },
    'Thick Braid': { shell: { chin: 8, top: 36, hang: 0.04, point: 0.4 }, locks: [M([[0, 38, 0.02, 0, -0.04, 0], [0, 38, 0.02, 0, -0.18, 0.08], [0, 38, 0.02, 0, -0.42, 0.13]], 0.075, { braid: true, root: 1 , tip: 0.8 }), M([[0, 38, 0.02, 0, -0.41, 0.13], [0, 38, 0.02, 0, -0.5, 0.14], [0, 38, 0.02, 0, -0.62, 0.14]], 0.065, { tip: 0.05 })], ties: [0.08, 0.14, 0.2].map(k => ring([0, 38, 0.02, 0, -k, k * 0.42], [0, 38, 0.02, 0, -k - 0.1, k * 0.42 + 0.03], 0.068, LEATHER)).concat(ring([0, 38, 0.02, 0, -0.42, 0.13], [0, 38, 0.02, 0, -0.5, 0.14], 0.056, LEATHER)) },
    'Twin Braids': { shell: { chin: 9, top: 36, hang: 0.03 }, locks: [T([[5, 38, 0.02], [5, 38, 0.02, 0.03, -0.16, 0.08], [5, 38, 0.02, 0.03, -0.4, 0.13]], 0.052, { braid: true, root: 1, tip: 0.8 }), T([[5, 38, 0.02, 0.03, -0.39, 0.13], [5, 38, 0.02, 0.04, -0.52, 0.13]], 0.045, { tip: 0.05 })], ties: [ring([5, 38, 0.02, 0.03, -0.39, 0.13], [5, 38, 0.02, 0.04, -0.52, 0.13], 0.042, LEATHER, true)] },
    'Chop Braids': { shell: { chops: [19, 38], thick: 0.8 }, locks: [T([[21, 36, 0.02], [21, 38, 0.04, 0.02, -0.1, 0.05], [21, 38, 0.04, 0.03, -0.38, 0.1]], 0.06, { braid: true, root: 1, tip: 0.8 }), T([[21, 38, 0.04, 0.03, -0.37, 0.1], [21, 38, 0.04, 0.03, -0.52, 0.1]], 0.052, { tip: 0.05 })], ties: [ring([21, 38, 0.04, 0.03, -0.36, 0.1], [21, 38, 0.04, 0.03, -0.5, 0.1], 0.05, LEATHER, true)] },
    'Thin Braid': { shell: { chin: 5, top: 36.5, hang: 0.03, point: 0.5 }, locks: [M([[0, 38, 0.02, 0, -0.02, 0], [0, 38, 0.02, 0, -0.16, 0.07], [0, 38, 0.02, 0, -0.34, 0.11]], 0.045, { braid: true, root: 1, tip: 0.85 }), M([[0, 38, 0.02, 0, -0.33, 0.11], [0, 38, 0.02, 0, -0.46, 0.12]], 0.045, { tip: 0.05 })], ties: [0.12, 0.16, 0.2, 0.24, 0.28, 0.32].map(k => ring([0, 38, 0.02, 0, -k, k * 0.36], [0, 38, 0.02, 0, -k - 0.1, k * 0.36 + 0.03], 0.042, LEATHER)) },
    Chops: { shell: { chops: [17, 39], thick: 1.1 }, locks: [{ p: [[27, 34, 0.02], [26, 37, 0.04, 0.02, -0.08, 0.0], [26, 38, 0.04, 0.04, -0.14, 0.0]], to: [[18, 36, 0.02], [18, 38, 0.04, 0.0, -0.06, 0.02], [18, 38, 0.04, 0.01, -0.13, 0.02]], n: 4, w: 0.05, both: true, rag: 0.3 }] },
    Tufts: { locks: [{ p: [[25, 34, 0.0], [24, 37, 0.05, 0.03, -0.1, 0.03], [24, 38, 0.05, 0.06, -0.32, 0.05]], to: [[17, 36, 0.0], [17, 38, 0.05, 0.01, -0.12, 0.05], [17, 38, 0.05, 0.02, -0.36, 0.09]], n: 3, w: 0.055, both: true, rag: 0.2 }] },
  },
  tauren_m: {
    Clean: {},
    Bearded: { locks: [{ p: [[29, 33, 0.0], [27, 37, 0.05, 0.01, -0.06, 0.0], [27, 38, 0.05, 0.05, -0.22, 0.02]], to: [[3, 37, 0.0], [3, 39, 0.05, 0, -0.1, 0.04], [3, 39, 0.05, 0.01, -0.3, 0.08]], n: 7, w: 0.062, both: true, rag: 0.3 }] },
    Ringed: { locks: [{ p: [[29, 31, 0.0], [28, 34, 0.05], [28, 35, 0.05, 0.05, -0.14, 0.0]], to: [[24, 33, 0.0], [24, 35, 0.05], [24, 36, 0.05, 0.03, -0.12, 0.0]], n: 2, w: 0.05, both: true, rag: 0.2 }, { p: [[13, 37, 0.0], [12, 39, 0.05, 0.0, -0.08, 0.04], [10, 39, 0.05, 0.0, -0.28, 0.07]], to: [[2, 37, 0.0], [2, 39, 0.05, 0, -0.1, 0.05], [2, 39, 0.05, 0, -0.34, 0.09]], n: 4, w: 0.055, both: true, rag: 0.15 }], ties: [{ at: [6.5, 26.5, 0.03, 0, -0.03, 0.02], way: [6.5, 26.5, 0.03, 1, 0, 0.35], r: 0.055, both: true, dye: 0xc07a30, fine: 0.2 }] },
    Braid: { locks: [{ p: [[29, 31, 0.0], [28, 34, 0.05], [28, 35, 0.05, 0.06, -0.15, 0.0]], to: [[23, 34, 0.0], [23, 36, 0.05], [23, 37, 0.05, 0.03, -0.14, 0.0]], n: 3, w: 0.055, both: true, rag: 0.2 }, M([[0, 37.5, 0.02], [0, 39, 0.05, 0, -0.2, 0.05], [0, 39, 0.05, 0, -0.52, 0.09]], 0.085, { braid: true, root: 1, tip: 0.75 }), M([[0, 39, 0.05, 0, -0.51, 0.09], [0, 39, 0.05, 0, -0.62, 0.1], [0, 39, 0.05, 0, -0.76, 0.1]], 0.08, { tip: 0.1 })], ties: [0, 0.06].map(k => ring([0, 39, 0.05, 0, -0.5 - k, 0.09], [0, 39, 0.05, 0, -0.64 - k, 0.1], 0.068, TAN)) },
    'Double Braids': { rings: [NOSE], locks: [T([[24, 33, 0.0], [23, 36, 0.09, 0.05, -0.08, 0.04], [22, 37, 0.1, 0.06, -0.36, 0.1]], 0.075, { braid: true, root: 1, tip: 0.8 }), T([[22, 37, 0.1, 0.06, -0.35, 0.1], [22, 37, 0.1, 0.07, -0.46, 0.11], [22, 37, 0.1, 0.08, -0.62, 0.11]], 0.075, { tip: 0.1 })], ties: [0, 0.06].map(k => ring([22, 37, 0.1, 0.06, -0.33 - k, 0.1], [22, 37, 0.1, 0.07, -0.47 - k, 0.11], 0.066, TAN, true)) },
  },
  troll_m: { ...TROLL, ...Object.fromEntries(([['Tusked Mask', 'Tusked'], ['Warpaint Gougers', 'Gougers'], ['Striped Mammoth', 'Mammoth'], ['Painted Upturned', 'Upturned'], ['Painted Bridle', 'Bridle'], ['Spotted Mammoth', 'Mammoth']]).map(([n, t]) => [n, { ...TROLL[t], marks: PAINT[n] }])) },
  nightelf_f: {
    Bear: { marks: [{ shape: [[12, 32], [24, 34], [36, 24], [37, 36], [34, 46], [31, 41], [28, 60], [25, 43], [21, 52], [19, 40], [14, 42]], both: true, strength: 0.88 }] },
    Blades: { marks: [{ shape: [[26, 33], [31, 33], [29, 45], [24, 66], [25, 47]], both: true, strength: 0.88 }, { shape: [[20, 0], [27, 0], [25, 16], [22, 8]], both: true, strength: 0.88 }, { shape: [[33, 12], [38, 22], [36, 38], [34, 24]], both: true, strength: 0.88 }] },
    Crane: { marks: [{ shape: [[18, 36], [30, 36], [35, 46], [31, 56], [21, 64], [27, 54], [24, 47], [16, 45]], both: true, strength: 0.88 }, { shape: [[13, 0], [18, 0], [15, 11]], both: true, strength: 0.88 }, { shape: [[24, 0], [29, 2], [25, 12]], both: true, strength: 0.88 }] },
    Leaf: { marks: [{ shape: [[4, 8], [14, 0], [22, 3], [36, 0], [28, 9], [14, 14]], both: true, strength: 0.88 }, { shape: [[14, 35], [19, 35], [17, 54]], both: true, strength: 0.88 }, { shape: [[24, 37], [28, 36], [27, 48]], both: true, strength: 0.88 }, { shape: [[32, 30], [37, 26], [35, 46]], both: true, strength: 0.88 }] },
    Claws: { marks: [{ shape: [[13, 36], [17, 35], [16, 62]], both: true, strength: 0.88 }, { shape: [[21, 37], [26, 37], [23, 74]], both: true, strength: 0.88 }, { shape: [[30, 33], [35, 28], [33, 62]], both: true, strength: 0.88 }, { shape: [[19, 0], [24, 0], [21, 13]], both: true, strength: 0.88 }, { shape: [[30, 0], [34, 2], [31, 12]], both: true, strength: 0.88 }] },
    Wings: { marks: [{ shape: [[3, 0], [10, 0], [7, 14]], both: true, strength: 0.88 }, { shape: [[15, 0], [26, 2], [20, 12]], both: true, strength: 0.88 }, { shape: [[16, 38], [30, 35], [38, 46], [29, 48], [24, 66], [22, 50]], both: true, strength: 0.88 }] },
    Serpent: { marks: [{ shape: [[24, 0], [30, 0], [27, 15]], both: true, strength: 0.88 }, { shape: [[23, 36], [31, 34], [31, 50], [24, 82], [25, 54]], both: true, strength: 0.88 }] },
    Owl: { marks: [{ shape: [[0, 10], [4, 0], [7, 12], [11, 24], [17, 40], [8, 36], [4, 50], [0, 56]], both: true, strength: 0.88 }] },
    Shadow: { marks: [{ shape: [[8, 40], [26, 38], [38, 32], [30, 42]], both: true, strength: 0.88 }, { shape: [[9, 45], [26, 45], [40, 44], [28, 50]], both: true, strength: 0.88 }, { shape: [[9, 50], [24, 55], [36, 66], [20, 58]], both: true, strength: 0.88 }, { shape: [[18, 2], [34, 0], [26, 9]], both: true, strength: 0.88 }] },
    'No Tattoo': { marks: [] },
  },
  human_f: {
    Unpierced: {},
    Earrings: { rings: [hoop('human', 0, 0.075)] },
    'Upper Earrings': { rings: [hoop('human', 1, 0.034)] },
    'Double Upper Earrings': { rings: [hoop('human', 1, 0.034), hoop('human', 2, 0.034)] },
    'Full Earrings': { rings: [hoop('human', 0, 0.07), hoop('human', 1, 0.034), hoop('human', 2, 0.034)] },
    'Nose Ring': { rings: [NOSTRIL()] },
    'Nose & Brow Rings': { rings: [NOSTRIL(), { on: [23, 10.5, 0.0], r: 0.03, fine: 0.22, across: true }] },
  },
  dwarf_f: {
    Unpierced: {},
    Earrings: { rings: [hoop('dwarf', 0, 0.085)] },
    'Upper Earring': { rings: [{ ...hoop('dwarf', 1, 0.036, false), at: [-0.425, 0.21, 0] }] },
    'Double Upper Earring': { rings: [{ ...hoop('dwarf', 1, 0.036, false), at: [-0.425, 0.21, 0] }, { ...hoop('dwarf', 2, 0.036, false), at: [-0.41, 0.285, 0] }] },
    'Nose Ring': { rings: [NOSTRIL()] },
    'Small Earrings': { rings: [hoop('dwarf', 0, 0.042)] },
  },
  orc_f: {
    Unpierced: {},
    Earrings: { rings: [hoop('orc', 0, 0.048, true, BRONZE)] },
    'Upper Earrings': { rings: [hoop('orc', 1, 0.03, true, BRONZE), hoop('orc', 2, 0.03, true, BRONZE)] },
    'Nose Ring': { rings: [NOSTRIL(0.034, BRONZE)] },
    'Nose & Earrings': { rings: [NOSTRIL(0.034, BRONZE), hoop('orc', 0, 0.048, true, BRONZE)] },
    'Nose & Upper Earrings': { rings: [NOSTRIL(0.034, BRONZE), hoop('orc', 1, 0.03, true, BRONZE), hoop('orc', 2, 0.03, true, BRONZE)] },
    'Full Earrings': { rings: [hoop('orc', 0, 0.048, true, BRONZE), hoop('orc', 1, 0.03, true, BRONZE), hoop('orc', 2, 0.03, true, BRONZE)] },
  },
  gnome_f: {
    Unpierced: {},
    Earrings: { rings: [hoop('gnome', 0, 0.13)] },
    'Small Earrings': { rings: [hoop('gnome', 0, 0.06)] },
    'Upper Earrings': { rings: [hoop('gnome', 1, 0.055)] },
    'Full Earrings': { rings: [hoop('gnome', 0, 0.06), hoop('gnome', 1, 0.055), hoop('gnome', 2, 0.055)] },
    'Left Earring': { rings: [hoop('gnome', 0, 0.06, false)] },
    'Right Earring': { rings: [{ ...hoop('gnome', 0, 0.06, false), at: [-0.62, 0.142, 0] }] },
  },
  troll_f: {
    Nibblers: { locks: [TUSK([[7, 28.6, -0.01], [8, 28.6, 0.03, 0.005, 0.0, 0.01], [8, 28.2, 0.035, 0.01, 0.04, 0.01]], 0.02)] },
    Short: { locks: [TUSK([[8, 28.8, -0.01], [9.5, 29, 0.04, 0.01, -0.01, 0.02], [9.5, 28, 0.05, 0.015, 0.05, 0.03]], 0.028)] },
    Straight: { locks: [TUSK([[8, 28.8, -0.01], [10, 29, 0.05, 0.02, -0.02, 0.03], [10, 28.5, 0.06, 0.05, 0.03, 0.07], [10, 28, 0.06, 0.07, 0.09, 0.1]], 0.03)] },
    Upturned: { locks: [TUSK([[8, 28.8, -0.01], [10, 29, 0.05, 0.02, -0.03, 0.03], [10, 28.5, 0.06, 0.05, 0.03, 0.04], [10, 28, 0.06, 0.03, 0.11, 0.03]], 0.03)] },
    Long: { locks: [TUSK([[8, 28.8, -0.01], [10, 29, 0.05, 0.03, -0.03, 0.03], [10, 28.5, 0.06, 0.07, 0.05, 0.05], [10, 28, 0.06, 0.08, 0.16, 0.04]], 0.034)] },
    Oni: { locks: [TUSK([[8, 28.8, -0.01], [9.5, 29, 0.05, 0.02, -0.02, 0.03], [9.5, 28, 0.06, 0.08, 0.04, 0.03], [9.5, 27, 0.06, 0.15, 0.13, 0.0]], 0.03), TUSK([[3, 28.8, -0.01], [4, 28.9, 0.04, 0.0, 0, 0.01], [4, 28.2, 0.05, 0.02, 0.05, 0.02]], 0.02)] },
  },
  draenei_m: {
    Bare: {},
    'Splayed Tendrils': { locks: [TENDRIL([[25, 35, -0.03], [25, 37, 0.05, 0.05, -0.06, 0.0], [25, 38, 0.05, 0.1, -0.2, 0.03], [25, 38, 0.05, 0.07, -0.33, 0.07]], 0.058), TENDRIL([[8, 38, -0.02], [8, 39, 0.04, 0.02, -0.1, 0.05], [8, 39, 0.04, 0.05, -0.28, 0.1], [8, 39, 0.04, 0.07, -0.5, 0.12]], 0.05)], ties: [ring([25, 37, 0.05, 0.055, -0.07, 0], [25, 38, 0.05, 0.1, -0.2, 0.03], 0.053, 0xc9973a, true), ring([8, 39, 0.04, 0.025, -0.13, 0.06], [8, 39, 0.04, 0.05, -0.28, 0.1], 0.046, 0xc9973a, true)] },
    Burns: { shell: { burns: 34, thick: 1.1 }, locks: [T([[28, 30, 0.01], [27, 34, 0.03], [25, 36, 0.04, 0, -0.05, 0.0]], 0.045, { tip: 0.05 }), TENDRIL([[27, 35, -0.03], [27, 37, 0.05, 0.06, -0.03, -0.02], [27, 38, 0.05, 0.13, -0.12, 0.0], [27, 38, 0.05, 0.17, -0.24, 0.04]], 0.045)], ties: [ring([27, 37, 0.05, 0.07, -0.04, -0.02], [27, 38, 0.05, 0.13, -0.12, 0], 0.042, 0xc9973a, true)] },
    Chops: { shell: { chops: [12, 38], thick: 1.2 }, locks: [{ p: [[30, 25, 0.0], [29, 30, 0.04, 0.03, 0, 0], [28, 33, 0.05, 0.09, -0.06, -0.02]], to: [[17, 33, 0.0], [18, 35, 0.04, 0.01, -0.02, 0.01], [18, 37, 0.05, 0.03, -0.1, 0.01]], n: 5, w: 0.05, both: true, rag: 0.25 }, TENDRIL([[11, 38, -0.02], [11, 39, 0.04, 0.03, -0.12, 0.05], [11, 39, 0.04, 0.09, -0.34, 0.1], [11, 39, 0.04, 0.14, -0.52, 0.12]], 0.042)], ties: [ring([11, 39, 0.04, 0.04, -0.15, 0.06], [11, 39, 0.04, 0.09, -0.34, 0.1], 0.037, 0xc9973a, true)] },
    Mustachioed: { locks: [T([[0.6, 26.8, 0.01], [7, 27.3, 0.03], [13, 30, 0.04], [14, 35, 0.05, 0.01, -0.04, 0.01], [14, 36, 0.05, 0.03, -0.18, 0.02]], 0.04, { tip: 0.05 }), M([[0, 37.5, -0.02], [0, 39, 0.05, 0, -0.1, 0.05], [0, 39, 0.05, 0.015, -0.28, 0.09], [0, 39, 0.05, 0, -0.48, 0.1]], 0.06, { skin: true, d: 0.95, tip: 0.1 })], ties: [ring([0, 39, 0.05, 0.003, -0.13, 0.055], [0, 39, 0.05, 0.015, -0.28, 0.09], 0.055, 0xc9973a)] },
    'Soul Patch': { locks: [M([[0, 32.8, 0.004], [0, 34.4, 0.02], [0, 36, 0.012]], 0.036, { root: 0.6, tip: 0.1 }), { p: [[31, 21, 0.0], [31, 23, 0.05, 0.06, 0.02, -0.02], [31, 24, 0.05, 0.14, 0.02, -0.05]], to: [[27, 30, 0.0], [28, 32, 0.05, 0.03, -0.02, -0.01], [28, 33, 0.05, 0.1, -0.06, -0.03]], n: 5, w: 0.045, both: true, rag: 0.3 }, TENDRIL([[23, 35, -0.03], [23, 38, 0.05, 0.08, -0.08, 0.05], [23, 38, 0.05, 0.14, -0.3, 0.12], [23, 38, 0.05, 0.12, -0.62, 0.14]], 0.082), TENDRIL([[9, 38, -0.02], [9, 39, 0.04, 0.02, -0.08, 0.04], [9, 39, 0.04, 0.0, -0.24, 0.07]], 0.042)], ties: [ring([23, 38, 0.05, 0.085, -0.1, 0.055], [23, 38, 0.05, 0.14, -0.3, 0.12], 0.076, 0xc9973a, true), ring([9, 39, 0.04, 0.02, -0.09, 0.04], [9, 39, 0.04, 0, -0.24, 0.07], 0.038, 0xc9973a, true)] },
    Goatee: { shell: { chin: 5, top: 34.5, hang: 0.13, point: 0.6 }, locks: [T([[0.6, 26.8, 0.008], [6, 27.2, 0.02], [12, 28.6, 0.024], [16, 30.5, 0.02]], 0.024, { tip: 0.05 }), ...([[24, 36, 0.09, 0.3], [17, 38, 0.06, 0.38], [11, 39, 0.03, 0.34]] as const).map(([x, r, o, l]) => TENDRIL([[x, r, -0.02], [x, r + 0.6, 0.04, o * 0.4, -l * 0.3, 0.03], [x, r + 0.6, 0.04, o, -l, 0.08]], 0.034))], ties: ([[24, 36, 0.09, 0.3], [17, 38, 0.06, 0.38], [11, 39, 0.03, 0.34]] as const).map(([x, r, o, l]) => ring([x, r + 0.6, 0.04, o * 0.45, -l * 0.35, 0.035], [x, r + 0.6, 0.04, o, -l, 0.08], 0.03, 0xc9973a, true)) },
    'Twin Tendrils': { locks: [TENDRIL([[10, 38, -0.02], [10, 39, 0.05, 0.04, -0.12, 0.06], [10, 39, 0.05, 0.07, -0.38, 0.12], [10, 39, 0.05, 0.07, -0.72, 0.13]], 0.066)], ties: [ring([10, 39, 0.05, 0.043, -0.14, 0.065], [10, 39, 0.05, 0.07, -0.38, 0.12], 0.062, 0xc9973a, true), ring([10, 39, 0.05, 0.063, -0.28, 0.1], [10, 39, 0.05, 0.07, -0.42, 0.125], 0.056, 0xc9973a, true)] },
  },
};
{ const t = FACIAL.tauren_m; // (his braids and beards with rings, by their parts)
  t['Triple Braids'] = { rings: [NOSE], locks: [...t['Double Braids'].locks!, ...t.Braid.locks!.slice(1)], ties: [...t['Double Braids'].ties!, ...t.Braid.ties!] };
  t['Ringed & Braided'] = { locks: [...t['Double Braids'].locks!, ...t.Ringed.locks!.slice(1)], ties: [...t['Double Braids'].ties!, ...t.Ringed.ties!] }; }
