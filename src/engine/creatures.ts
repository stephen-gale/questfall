// What some mobs are, by WoW's kinds of creature: for its spells that work on a kind (Holy Wrath) and the achievements.
import type { EnemyType } from './tuning';

export const UNDEAD: EnemyType[] = ['convertedhero', 'orcspirit', 'shade', 'deathknight', 'geist', 'valkyr', 'zombie', 'ghoul', 'cryptfiend', 'abomination', 'abomspewer', 'gargoyle', 'banshee', 'apparition', 'minion', 'brute', 'skelmage', 'lich'];
export const DEMONS: EnemyType[] = ['beholder', 'shivarra', 'doomguard', 'deathwatcher', 'proteanhorror', 'eredar', 'ganarg', 'moarg', 'terrorfiend', 'voidwraith', 'demonhunter', 'dreadlord', 'infernal', 'voidwalker', 'succubus', 'felguard', 'felhound', 'imp'];
export const unholy = (t: EnemyType) => UNDEAD.includes(t) || DEMONS.includes(t);
