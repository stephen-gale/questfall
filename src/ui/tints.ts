// The colours the old world's zones draw their trees, grass and rock in (`<model>~<tint>` in src/engine/homeScenery.ts), after
// their WoW zones' pictures. `leaf`, `wood`, `snow`: a tree's own colours (linear, as three.js has them); `mul`: over whatever
// else a model is painted with.
type RGB = [number, number, number];
export interface Tint { leaf?: RGB; wood?: RGB; snow?: RGB; mul?: RGB }
export const TINTS: Record<string, Tint> = {
  // ---- leaves and grass ----
  oak: { leaf: [0.11, 0.21, 0.045], wood: [0.17, 0.1, 0.06] },
  olive: { leaf: [0.17, 0.18, 0.04], wood: [0.16, 0.1, 0.06], mul: [1.2, 1.05, 0.5] },
  olivegold: { leaf: [0.25, 0.2, 0.035], wood: [0.17, 0.1, 0.06], mul: [1.7, 1.15, 0.35] },
  rust: { leaf: [0.2, 0.105, 0.028], wood: [0.14, 0.08, 0.05], mul: [1.9, 0.85, 0.3] },
  straw: { mul: [2.5, 1.5, 0.45] },
  gold: { leaf: [0.34, 0.22, 0.035], wood: [0.16, 0.1, 0.07], mul: [1.9, 1.25, 0.4] },
  yellow: { leaf: [0.42, 0.31, 0.04], wood: [0.15, 0.09, 0.06] },
  orange: { leaf: [0.34, 0.125, 0.02], wood: [0.12, 0.08, 0.06], mul: [2.4, 0.95, 0.3] },
  russet: { leaf: [0.34, 0.065, 0.025], wood: [0.12, 0.07, 0.05] },
  rustpine: { leaf: [0.2, 0.068, 0.03], wood: [0.12, 0.08, 0.06] },
  pale: { leaf: [0.07, 0.115, 0.04], wood: [0.2, 0.13, 0.08] },
  meadow: { mul: [1.7, 1.35, 0.6] },
  moor: { mul: [1.6, 1.25, 0.5] },
  light: { leaf: [0.23, 0.31, 0.08], wood: [0.18, 0.13, 0.09] },
  pine: { leaf: [0.05, 0.12, 0.04], wood: [0.14, 0.08, 0.05] },
  darkpine: { leaf: [0.028, 0.085, 0.036], wood: [0.12, 0.07, 0.05] },
  dusk: { leaf: [0.03, 0.065, 0.05], wood: [0.06, 0.05, 0.05], mul: [0.45, 0.62, 0.62] },
  silver: { leaf: [0.035, 0.095, 0.08], wood: [0.1, 0.085, 0.075], mul: [0.5, 0.78, 0.72] },
  olivepine: { leaf: [0.075, 0.08, 0.03], wood: [0.1, 0.075, 0.055] },
  sick: { leaf: [0.085, 0.082, 0.034], wood: [0.14, 0.11, 0.08], mul: [1.45, 1.1, 0.5] },
  marsh: { leaf: [0.095, 0.105, 0.036], wood: [0.15, 0.11, 0.08], mul: [0.95, 0.95, 0.6] },
  moss: { leaf: [0.1, 0.115, 0.04], wood: [0.11, 0.085, 0.055] },
  frond: { mul: [0.6, 0.78, 0.55] }, basin: { mul: [0.72, 0.74, 0.62] },
  mire: { mul: [0.55, 0.42, 0.4] },
  reed: { mul: [1.5, 1.0, 0.45] },
  shore: { leaf: [0.105, 0.135, 0.08], wood: [0.2, 0.185, 0.16] },
  teal: { leaf: [0.026, 0.12, 0.1], wood: [0.1, 0.09, 0.1] },
  magenta: { leaf: [0.29, 0.06, 0.2], wood: [0.17, 0.12, 0.14] },
  purple: { leaf: [0.15, 0.07, 0.27], wood: [0.17, 0.12, 0.14] },
  tan: { mul: [1.5, 1.05, 0.7] },
  bluesnow: { leaf: [0.045, 0.11, 0.14], snow: [0.8, 0.9, 1] },
  violetsnow: { leaf: [0.09, 0.1, 0.19], snow: [0.76, 0.76, 0.96] },
  // ---- bare wood ----
  black: { leaf: [0.05, 0.05, 0.04], wood: [0.035, 0.03, 0.03] },
  brown: { leaf: [0.15, 0.12, 0.05], wood: [0.2, 0.14, 0.09] },
  ashen: { wood: [0.22, 0.225, 0.25] },
  grey: { leaf: [0.12, 0.13, 0.1], wood: [0.26, 0.25, 0.23] },
  // ---- stone ----
  elwynn: { mul: [0.98, 0.95, 0.86] }, ochre: { mul: [1.3, 1.02, 0.66] }, redridge: { mul: [1.35, 0.74, 0.46] }, deadwind: { mul: [0.6, 0.66, 0.76] }, modan: { mul: [1.15, 0.92, 0.64] },
  wet: { mul: [0.76, 0.76, 0.6] }, arathi: { mul: [0.95, 0.95, 0.9] }, hillsbrad: { mul: [0.92, 0.9, 0.82] }, alterac: { mul: [0.88, 0.91, 0.97] }, hinter: { mul: [1.35, 0.86, 0.54] },
  silverpine: { mul: [0.6, 0.7, 0.66] }, tirisfal: { mul: [1.1, 0.74, 0.48] }, blight: { mul: [0.8, 0.76, 0.58] }, scourge: { mul: [1.0, 0.64, 0.42] }, badland: { mul: [1.5, 0.76, 0.44] },
  searing: { mul: [0.62, 0.45, 0.35] }, steppe: { mul: [0.36, 0.3, 0.28] }, blasted: { mul: [1.15, 0.5, 0.36] }, teldrassil: { mul: [0.62, 0.68, 0.6] }, darkshore: { mul: [0.68, 0.74, 0.76] },
  moonglade: { mul: [0.52, 0.68, 0.68] }, durotar: { mul: [1.5, 0.72, 0.42] }, cream: { mul: [1.4, 1.24, 0.96] }, needles: { mul: [1.45, 1.08, 0.74] }, sand: { mul: [1.5, 1.26, 0.92] },
  silithus: { mul: [1.05, 0.82, 0.58] }, azshara: { mul: [0.9, 0.78, 0.66] }, ungoro: { mul: [0.8, 0.62, 0.52] },
};
