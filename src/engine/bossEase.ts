/** How strong each dungeon's boss, his escort and whom he calls in are made (health and blows alike) so that all are about as hard as one another for someone in the whole
 *  of the set before: their moves differ far more than their numbers, and each one gates the next (Steve 2026-12-24: "harder in
 *  difficult to require gear from the previous dungeon to comfortably finish it"). Measured, by every class: scripts/playtest/guardian.ts
 *  (`Z=all ONE=1`); a place without a row is 1. Outland's first few are easier than that: you come to them with a piece or two of Tier 3,
 *  not the whole of it (one raid leaves it), and the bot playing the whole road stuck there (2026-12-25). */
export const BOSS_EASE: Record<string, number> = {
  ragefire: 0.85, wailingcaverns: 0.82, cave: 0.78, blackfathom: 0.82, stockade: 0.78, gnomeregan: 0.92, scarletarmoury: 0.92, uldaman: 0.92,
  zulfarak: 0.92, 'blackrockdepths+': 1.45, 'lowerblackrock+': 1.49, 'diremauleast+': 1.02, 'diremaulwest+': 1, 'diremaulnorth+': 0.93, 'upperblackrock+': 0.88, 'crypt+': 0.89,
  'stratholmeliving+': 0.74, 'stratholmedead+': 0.72, moltencore: 0.84, onyxiaslair: 0.87, blackwinglair: 1.13, zulgurub: 0.77, ahnruins: 0.61, ahntemple: 0.68,
  naxxramas: 0.82, ramparts: 0.74, bloodfurnace: 0.71, slavepens: 0.74, underbog: 0.82, manatombs: 0.66, auchenai: 0.59, oldhillsbrad: 0.7,
  sethekk: 0.64, shadowlab: 0.96, shatteredhalls: 0.56, steamvault: 0.59, blackmorass: 0.74, mechanar: 0.86, botanica: 0.76, arcatraz: 0.71,
  magisters: 0.46, karazhan: 0.56, gruulslair: 0.87, magtheridonslair: 0.81, serpentshrine: 0.95, tempestkeep: 0.62, hyjalsummit: 0.8, blacktemple: 0.57,
  zulaman: 0.44, sunwell: 0.6, utgardekeep: 0.72, nexus: 0.81, azjolnerub: 1.04, ahnkahet: 0.97, draktharon: 1.09, violethold: 0.83,
  gundrak: 0.65, hallsofstone: 0.65, hallsoflightning: 0.84, oculus: 0.59, culling: 0.71, utgardepinnacle: 0.87, trialchampion: 0.61, forgeofsouls: 0.67,
  pitofsaron: 0.69, hallsofreflection: 0.69, 'naxxramas+': 0.68, obsidiansanctum: 0.65, eyeofeternity: 0.73, archavon: 0.51, ulduar: 0.7, trialcrusader: 1.03,
  icecrowncitadel: 0.63, rubysanctum: 0.74,
};

/** And his blows alone, and his escort's, where they'd hit harder than they were measured at once a blow begun always lands (Steve 2026-12-27): a wide
 *  boss had swung and missed someone standing still. Each is what makes the damage taken in his fight what it was, over every class. */
export const BLOW_EASE: Record<string, number> = {
  'blackrockdepths+': 0.61, 'lowerblackrock+': 0.59, 'diremaulwest+': 0.78, 'diremaulnorth+': 0.74, 'upperblackrock+': 0.83, 'stratholmeliving+': 0.84, 'stratholmedead+': 0.74, moltencore: 0.73, onyxiaslair: 0.79,
  blackwinglair: 0.42, ahnruins: 0.8, ahntemple: 0.73, naxxramas: 0.86, ramparts: 0.76, bloodfurnace: 0.8, underbog: 0.68, oldhillsbrad: 0.78, shadowlab: 0.47,
  steamvault: 0.83, blackmorass: 0.85, mechanar: 0.67, botanica: 0.81, arcatraz: 0.7, karazhan: 0.8, gruulslair: 0.55, magtheridonslair: 0.6, serpentshrine: 0.59,
  tempestkeep: 0.81, hyjalsummit: 0.79, azjolnerub: 0.67, ahnkahet: 0.62, draktharon: 0.54, violethold: 0.8, gundrak: 0.83, hallsoflightning: 0.63, utgardepinnacle: 0.63,
  pitofsaron: 0.81, hallsofreflection: 0.79, obsidiansanctum: 0.66, eyeofeternity: 0.7, trialcrusader: 0.53, rubysanctum: 0.82,
};
