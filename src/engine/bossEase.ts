/** How strong each dungeon's boss is made (health and blows alike) so that all are about as hard as one another for someone in the whole
 *  of the set before: their moves differ far more than their numbers, and each one gates the next (Steve 2026-12-24: "harder in
 *  difficult to require gear from the previous dungeon to comfortably finish it"). Measured, by every class: scripts/playtest/guardian.ts
 *  (`Z=all ONE=1`); a place without a row is 1. */
export const BOSS_EASE: Record<string, number> = {
  'blackrockdepths+': 1.15, 'lowerblackrock+': 1.19, 'diremauleast+': 1.19, 'diremaulwest+': 1.13, 'diremaulnorth+': 0.92, 'upperblackrock+': 0.93, 'crypt+': 1.13, 'stratholmeliving+': 1.17,
  'stratholmedead+': 0.65, moltencore: 0.74, onyxiaslair: 0.42, blackwinglair: 0.69, zulgurub: 0.89, ahnruins: 0.92, ahntemple: 0.41, naxxramas: 0.52,
  ramparts: 0.68, bloodfurnace: 0.59, slavepens: 0.58, underbog: 0.78, manatombs: 0.77, auchenai: 0.62, oldhillsbrad: 0.8, sethekk: 0.48,
  shadowlab: 0.72, shatteredhalls: 0.48, steamvault: 0.52, blackmorass: 0.53, mechanar: 1, botanica: 0.56, arcatraz: 0.56, magisters: 0.5,
  karazhan: 0.47, gruulslair: 0.75, magtheridonslair: 0.3, serpentshrine: 0.6, tempestkeep: 0.52, hyjalsummit: 0.59, blacktemple: 0.47, zulaman: 0.49,
  sunwell: 0.33, utgardekeep: 0.68, nexus: 0.6, azjolnerub: 0.68, ahnkahet: 0.73, draktharon: 0.42, violethold: 0.43, gundrak: 0.44,
  hallsofstone: 0.43, hallsoflightning: 0.54, oculus: 0.46, culling: 0.48, utgardepinnacle: 0.36, trialchampion: 0.49, forgeofsouls: 0.49, pitofsaron: 0.4,
  hallsofreflection: 0.44, 'naxxramas+': 0.38, obsidiansanctum: 0.38, eyeofeternity: 0.37, archavon: 0.28,
};
