/** How strong each dungeon's boss, his escort and whom he calls in are made (health and blows alike) so that all are about as hard as one another for someone in the whole
 *  of the set before: their moves differ far more than their numbers, and each one gates the next (Steve 2026-12-24: "harder in
 *  difficult to require gear from the previous dungeon to comfortably finish it"). Measured, by every class: scripts/playtest/guardian.ts
 *  (`Z=all ONE=1`); a place without a row is 1. Outland's first few are easier than that: you come to them with a piece or two of Tier 3,
 *  not the whole of it (one raid leaves it), and the bot playing the whole road stuck there (2026-12-25). */
export const BOSS_EASE: Record<string, number> = {
  'blackrockdepths+': 1.14, 'lowerblackrock+': 1.16, 'diremauleast+': 1.15, 'diremaulwest+': 1.16, 'diremaulnorth+': 0.98, 'upperblackrock+': 0.99, 'crypt+': 1.19, 'stratholmeliving+': 1.14,
  'stratholmedead+': 0.81, moltencore: 0.82, onyxiaslair: 0.65, blackwinglair: 0.75, zulgurub: 0.96, ahnruins: 0.89, ahntemple: 0.48, naxxramas: 0.58,
  ramparts: 0.74, bloodfurnace: 0.6, slavepens: 0.7, underbog: 0.78, manatombs: 0.78, auchenai: 0.68, oldhillsbrad: 0.78, sethekk: 0.58,
  shadowlab: 0.84, shatteredhalls: 0.56, steamvault: 0.54, blackmorass: 0.59, mechanar: 0.92, botanica: 0.63, arcatraz: 0.7, magisters: 0.62,
  karazhan: 0.52, gruulslair: 0.87, magtheridonslair: 0.43, serpentshrine: 0.59, tempestkeep: 0.62, hyjalsummit: 0.67, blacktemple: 0.57, zulaman: 0.6,
  sunwell: 0.47, utgardekeep: 0.75, nexus: 0.74, azjolnerub: 0.77, ahnkahet: 0.77, draktharon: 0.6, violethold: 0.59, gundrak: 0.57,
  hallsofstone: 0.57, hallsoflightning: 0.68, oculus: 0.57, culling: 0.55, utgardepinnacle: 0.53, trialchampion: 0.6, forgeofsouls: 0.67, pitofsaron: 0.55,
  hallsofreflection: 0.6, 'naxxramas+': 0.49, obsidiansanctum: 0.46, eyeofeternity: 0.45, archavon: 0.51, ulduar: 0.7, trialcrusader: 0.52, icecrowncitadel: 0.63,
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
