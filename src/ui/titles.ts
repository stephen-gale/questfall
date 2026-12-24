// Titles (Steve 2026-12-24: "Add titles"): each comes with an achievement (src/ui/achievements.ts), and the one picked in
// Collections → Titles is worn with the character's name on the Character screen and the character select. (Never over the
// player's head: Steve 2026-12-18.) WoW's own wherever WoW has one for the same feat, the rest in its manner; the table, with
// where each comes from: docs/mechanics.md, Titles. A title is known by its achievement's id, so one can be reworded freely.
import type { ClassId } from '../engine/loot';

export interface Title { id: string; text: string; before?: true /* goes before the name ("Archmage"), not after it ("the Explorer") */; cls?: ClassId /* only this class's */ }

const before = (id: string, text: string): Title => ({ id, text, before: true });
const after = (id: string, text: string): Title => ({ id, text });
/** WoW's class orders' own, for reaching level 60 as the class: worn by that class alone. */
const order = (cls: ClassId, text: string): Title => ({ id: `class-${cls}`, text, before: true, cls });

/** Every title, in the order they're listed. */
export const TITLES: Title[] = [
  // Character.
  order('knight', 'Battlelord'), order('archer', 'Huntmaster'), order('mage', 'Archmage'), order('rogue', 'Shadowblade'), order('priest', 'High Priest'),
  order('paladin', 'Highlord'), order('warlock', 'Netherlord'), order('druid', 'Archdruid'), order('shaman', 'Farseer'),
  after('classes60', 'the Supreme'),
  // Exploration and quests.
  before('discover50', 'Pathfinder'), after('explore-all', 'the Explorer'),
  after('boards10', 'the Dependable'), after('quests1000', 'the Seeker'), before('quests-zones', 'Loremaster'),
  // Bosses, and the raids'.
  after('bosses50', 'the Bold'), after('bosses1000', 'the Unstoppable'),
  before('boss-ragnarros', 'Firelord'), after('boss-nefarion', 'Blackwings\u2019 Bane'), before('cleared-ahntemple', 'Scarab Lord'), after('cleared-naxxramas', 'Conqueror of Naxxramus'),
  after('cleared-tempestkeep', 'Champion of the Naaru'), after('cleared-blacktemple', 'Hand of A\u2019dall'), after('bosses-in-dungeons-outland', 'Defender of a Shattered World'),
  after('bosses-in-dungeons-northrend', 'Champion of the Frozen Wastes'), after('boss-sartharion', 'of the Nightfall'), after('boss-malygos', 'the Magic Seeker'),
  before('boss-algalon', 'Starcaller'), after('cleared-ulduar', 'Champion of Ulduan'), before('cleared-trialcrusader', 'Grand Crusader'), after('boss-lichking', 'the Kingslayer'), after('cleared-icecrowncitadel', 'Bane of the Fallen King'),
  before('boss-halion', 'Twilight Vanquisher'), after('bosses-in-raids', 'the Conqueror'),
  // Rare elites.
  before('rares50', 'Headhunter'), after('rares-all', 'the Insane'),
  // Dungeons and raids.
  after('dungeons200', 'the Patient'), after('road-all', 'the Light of Dawn'), after('cleanrifts-in-raids', 'the Undying'), after('cleanrifts-all', 'the Immortal'),
  // Slayer.
  after('kills10000', 'the Merciless'), after('kills100000', 'the Bloodthirsty'), before('thousand-dragonkin', 'Dragonslayer'), before('thousand-demons', 'Demonslayer'), after('thousand-undead', 'the Argent Defender'), before('thousand-sea', 'Salty'),
  // Combat.
  after('atonce15', 'Jenkins'), after('bighit150000', 'the Mighty'), after('streak5000', 'the Invincible'), after('dodges1000', 'the Untouchable'), before('interrupts100', 'Spellbreaker'), after('fury250', 'the Furious'),
  // Loot and collections.
  after('items2500', 'the Hoarder'), after('gold250', 'the Wealthy'), after('sets-all', 'the Magnificent'), before('pets30', 'Zookeeper'), before('mounts25', 'Stable Master'), after('found-all', 'the Beastlord'),
];
const BY_ID = new Map(TITLES.map(t => [t.id, t]));

/** Those a class may wear, and so is shown. */
export const titlesFor = (cls: ClassId) => TITLES.filter(t => !t.cls || t.cls === cls);
/** The title an achievement brings this class, if it does. */
export const titleFor = (id: string | undefined, cls: ClassId): Title | undefined => { const t = id ? BY_ID.get(id) : undefined; return t && (!t.cls || t.cls === cls) ? t : undefined; };
/** A name (already made safe for the page) with its title on a line of its own, before or after it as it's said. */
export const withTitle = (name: string, id: string | undefined, cls: ClassId) => {
  const t = titleFor(id, cls), line = t ? `<b class="ctitle">${t.text}</b>` : '';
  return t?.before ? line + name : name + line;
};
