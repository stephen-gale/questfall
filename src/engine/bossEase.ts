/** How strong each dungeon's boss is made (health and blows alike) so that all are about as hard as one another for someone in the whole
 *  of the set before: their moves differ far more than their numbers, and each one gates the next (Steve 2026-12-24: "harder in
 *  difficult to require gear from the previous dungeon to comfortably finish it"). Measured, by every class: scripts/playtest/guardian.ts
 *  (`Z=all ONE=1`); a place without a row is 1. */
export const BOSS_EASE: Record<string, number> = {
  'blackrockdepths+': 1.1, 'lowerblackrock+': 1.1, 'diremauleast+': 1.1, 'diremaulwest+': 1.1, 'diremaulnorth+': 0.95, 'upperblackrock+': 0.96, 'crypt+': 1.1, 'stratholmeliving+': 1.1,
  'stratholmedead+': 0.77, moltencore: 0.83, onyxiaslair: 0.59, blackwinglair: 0.8, zulgurub: 0.93, ahnruins: 0.95, ahntemple: 0.59, naxxramas: 0.68,
  ramparts: 0.79, bloodfurnace: 0.73, slavepens: 0.72, underbog: 0.86, manatombs: 0.85, auchenai: 0.75, oldhillsbrad: 0.87, sethekk: 0.64,
  shadowlab: 0.82, shatteredhalls: 0.64, steamvault: 0.68, blackmorass: 0.68, mechanar: 1, botanica: 0.71, arcatraz: 0.71, magisters: 0.66,
  karazhan: 0.64, gruulslair: 0.84, magtheridonslair: 0.49, serpentshrine: 0.74, tempestkeep: 0.68, hyjalsummit: 0.73, blacktemple: 0.64, zulaman: 0.65,
  sunwell: 0.51, utgardekeep: 0.79, nexus: 0.74, azjolnerub: 0.79, ahnkahet: 0.83, draktharon: 0.59, violethold: 0.6, gundrak: 0.61,
  hallsofstone: 0.6, hallsoflightning: 0.69, oculus: 0.63, culling: 0.64, utgardepinnacle: 0.54, trialchampion: 0.65, forgeofsouls: 0.65, pitofsaron: 0.58,
  hallsofreflection: 0.61, 'naxxramas+': 0.56, obsidiansanctum: 0.56, eyeofeternity: 0.55, archavon: 0.47,
};
