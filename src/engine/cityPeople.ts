// The leaders and the well-known people of WoW's cities (Steve 2026-12-28, the second gap in what's missing from WoW): who they are and where each stands, as
// they are in Wrath (Varian king in Stormwind, Sylvanas in the Undercity). Only for show, like the rest of the townsfolk, and they never speak. Their figures
// are scripts/blender/cityfolk.py's, `folk_<look>_<people>`; who was left out and why, and the pictures: docs/city-people.md.
import type { City } from './sides';
import type { Vec } from './types';

/** A name and its title as WoW writes them, whose figure it is (none: drawn already, as part of a landmark), where in the city (metres about its middle, x east,
 *  z south; the nearest free spot to it) and which way they face; `walks`: about the town, starting there; `up`: how high the name is (m), over a landmark. */
export interface Named { name: string; title?: string; look?: string; at: [x: number, z: number]; face: number; walks?: true; up?: number }
const S = 0, E = Math.PI / 2, W = -Math.PI / 2;

export const CITY_PEOPLE: Record<City, Named[]> = {
  kingsreach: [
    { name: 'King Varian Wrynn', title: 'King of Stormwind', look: 'varian_human', at: [59.6, -32.4], face: S }, { name: 'Prince Anduin Wrynn', title: 'Prince of Stormwind', look: 'anduin_human', at: [61.9, -31.6], face: -0.2 },
    { name: 'Lady Jaina Proudmoore', title: 'Ruler of Theramore', look: 'jaina_human', at: [54.2, -32.4], face: 0.2 }, { name: 'Master Mathias Shaw', title: 'Leader of SI:7', look: 'shaw_human', at: [46, 26.6], face: S },
    { name: 'Archbishop Benedictus', look: 'benedictus_human', at: [-20.4, -34], face: S }, { name: 'General Marcus Jonathan', title: 'High Commander of Stormwind Defense', look: 'jonathan_human', at: [11.2, 33.4], face: -0.5 },
    { name: 'Topper McNabb', look: 'topper_human', at: [0.6, 10.6], face: 0.3 }, { name: 'Elling Trias', title: 'Master of Cheese', look: 'trias_human', at: [9.6, 5.4], face: 0.2 }, { name: "Ol' Emma", look: 'emma_human', at: [16, 15], face: S, walks: true },
  ],
  ironforge: [
    { name: 'King Magni Bronzebeard', title: 'Lord of Ironforge', look: 'magni_dwarf', at: [12.2, -9.4], face: -0.3 }, { name: 'Royal Historian Archesonus', look: 'archesonus_dwarf', at: [15.2, -7.4], face: -0.6 },
    { name: 'High Tinker Mekkatorque', title: 'King of Gnomes', look: 'mekkatorque_gnome', at: [37, -7.6], face: S }, { name: 'Tinkmaster Overspark', look: 'overspark_gnome', at: [39.8, -4], face: -0.7 },
    { name: 'High Explorer Magellas', title: "Explorers' League", look: 'magellas_dwarf', at: [-6.2, 22.6], face: 0.2 }, { name: 'High Priest Rohan', look: 'rohan_dwarf', at: [-35.4, -24.2], face: 0.5 },
  ],
  darnassus: [
    { name: 'Tyrande Whisperwind', title: 'High Priestess of Elune', look: 'tyrande_nightelf', at: [2.6, -23.4], face: S }, { name: 'Chief Archaeologist Greywhisker', look: 'greywhisker_dwarf', at: [-6.4, -23.8], face: 0.4 },
    { name: 'Arch Druid Fandral Staghelm', look: 'staghelm_nightelf', at: [-24.4, -27.4], face: -0.2 }, { name: 'Archmage Mordent Evenshade', title: 'The Highborne', look: 'mordent_nightelf', at: [15, 21], face: 0.2 },
  ],
  exodar: [
    { name: 'Prophet Velen', look: 'velen_draenei', at: [0, -28.4], face: S }, { name: "O'ros", at: [0, -2], face: S, up: 5 }, { name: 'Farseer Nobundo', look: 'nobundo_broken', at: [38.6, -17.4], face: -0.4 },
  ],
  orgrimar: [
    { name: 'Thrall', title: 'Warchief', look: 'thrall_orc', at: [-41, -20.6], face: S }, { name: "Vol'jin", look: 'voljin_troll', at: [-44, -20.4], face: 0.3 }, { name: 'Eitrigg', look: 'eitrigg_orc', at: [-38.4, -20.8], face: -0.3 },
    { name: 'Overlord Runthak', look: 'runthak_orc', at: [6.4, 11], face: S }, { name: 'Gamon', look: 'gamon_tauren', at: [14, 12.8], face: S }, { name: 'Neeru Fireblade', look: 'neeru_orc', at: [5.4, -15.4], face: -0.4 },
    { name: 'Zor Lonetree', title: 'Elder Far Seer', look: 'zor_orc', at: [-29.2, -19], face: 0.2 },
  ],
  thunderbluff: [
    { name: 'Cairne Bloodhoof', title: 'High Chieftain', look: 'cairne_tauren', at: [0, 2.4], face: S }, { name: 'Sage Truthseeker', look: 'truthseeker_tauren', at: [5.6, 2.6], face: S },
    { name: 'Magatha Grimtotem', title: 'Elder Crone', look: 'magatha_tauren', at: [34, -21], face: S }, { name: 'Arch Druid Hamuul Runetotem', look: 'hamuul_tauren', at: [44, -17], face: -0.2 },
  ],
  undercity: [
    { name: 'Lady Sylvanas Windrunner', title: 'Banshee Queen', look: 'sylvanas_bloodelf', at: [0, -39], face: S }, { name: 'Dark Ranger Anya', look: 'anya_nightelf', at: [-3, -37.4], face: 0.3 }, { name: 'Overseer Kraggosh', look: 'kraggosh_orc', at: [3, -37.4], face: -0.3 },
    { name: 'Master Apothecary Faranell', look: 'faranell_deathless', at: [-27, 29], face: W }, { name: 'Bethor Iceshard', look: 'bethor_deathless', at: [-43, -20], face: 0.2 },
  ],
  silvermoon: [
    { name: "Lor'themar Theron", title: "Regent Lord of Quel'Thalas", look: 'lorthemar_bloodelf', at: [0, -30], face: S }, { name: 'Grand Magister Rommath', look: 'rommath_bloodelf', at: [-3, -28.8], face: 0.3 }, { name: 'Halduron Brightwing', title: 'Ranger General', look: 'halduron_bloodelf', at: [3, -28.8], face: -0.3 },
    { name: 'Lord Solanar Bloodwrath', look: 'solanar_bloodelf', at: [36.8, -11.8], face: S }, { name: 'Knight-Lord Bloodvalor', look: 'bloodvalor_bloodelf', at: [41.6, -11.6], face: -0.3 },
  ],
  shattrath: [
    { name: "A'dal", at: [0, -9], face: S, up: 5.4 }, { name: 'Khadgar', title: 'Sons of Lothar', look: 'khadgar_human', at: [-3.4, 0.6], face: 0.2 }, { name: 'Lady Liadrin', title: 'Blood Knight Matriarch', look: 'liadrin_bloodelf', at: [5.6, -0.4], face: -0.3 },
    { name: "G'eras", look: 'geras_naaru', at: [-8, 1.6], face: 0.4 }, { name: 'Ishanah', title: 'High Priestess of the Aldor', look: 'ishanah_draenei', at: [-15.4, -12], face: 0.3 }, { name: "Voren'thal the Seer", look: 'vorenthal_bloodelf', at: [16.2, -11], face: -0.3 },
    { name: 'Haris Pilton', title: 'Socialite', look: 'haris_bloodelf', at: [38.4, 28.6], face: S }, { name: 'Griftah', title: 'Amazing Amulets', look: 'griftah_troll', at: [24, 29.4], face: S },
  ],
  dalaran: [
    { name: 'Rhonin', title: 'Leader of the Kirin Tor', look: 'rhonin_human', at: [0, -23.8], face: S }, { name: 'Vereesa Windrunner', title: 'Ranger General of the Silver Covenant', look: 'vereesa_highelf', at: [2.9, -23], face: -0.3 },
    { name: 'Archmage Vargoth', title: 'Kirin Tor', look: 'vargoth_human', at: [-3.4, -22.6], face: 0.3 }, { name: 'Archmage Modera', look: 'modera_human', at: [5.6, -20.4], face: -0.4 }, { name: "Archmage Lan'dalock", look: 'landalock_highelf', at: [-4, -18.6], face: 0.5 },
    { name: 'Archmage Aethas Sunreaver', look: 'aethas_bloodelf', at: [-17, -16.6], face: 0.2 }, { name: 'Archmage Timear', look: 'timear_human', at: [8.4, -2.4], face: S },
    { name: 'Jepetto Joybuzz', title: 'Toymaker', look: 'jepetto_gnome', at: [-9.8, 23.4], face: S }, { name: 'Breanni', title: 'Pet Supplies', look: 'breanni_gnome', at: [-19.6, 13], face: E },
  ],
};
/** How far from where it's asked for someone may be stood (m): as near as is free. */
export const STRAY = 4;
export const at = (n: Named, t: Vec): Vec => ({ x: t.x + n.at[0], z: t.z + n.at[1] });
