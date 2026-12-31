// Bosses' own weapons, shields and armour (Steve 2026-12-24: "Don't introduce Legendaries yet. But yes add bosses
// classic loot"): WoW's best known from each, under its name, each its own model
// (scripts/blender/weapons.py, weapons_bosses.py and weapons_far.py, from WoW's pictures; armour: bossArmour.ts). In a dungeon where only the last boss stands he
// leaves what the others there do in WoW. The old world's are here, Outland's and Northrend's in bossLootFar.ts. How often: RIFT_LOOT.own; how good: `bossItem`.
import { ARMOUR_ROWS } from './bossArmour';
import { FAR_ROWS, type ArmRow } from './bossLootFar';
import { ARMOUR_OF, CLASS_GEAR, EPIC, KIND_LEVEL, LOOT, PRIMARY, armourFor, epicItem, hasSet, ratingFor, SETS, suits, type SetTier, type ArmourType, type ClassId, type Item, type ItemKind, type ShotWith, type WeaponType } from './loot';
import type { Step } from './rifts';

export interface BossArm { look: string; name: string; kind: ItemKind; weapon?: WeaponType; both?: true; material?: ArmourType; skin?: string; from: readonly string[]; only?: ClassId }
/** Armour (rows in bossArmour.ts) has its material, and its `skin`: which of armourSkins.ts it's drawn in, or a model of its own (its `look`). */
/** `both`: a staff made for fighting, which a Druid takes in both hands as the casters take it for their spells. */
/** Its model (gw_<look>) and picture (w_<look>), its name, what it is, and who leaves it. */
const ROWS: readonly ArmRow[] = [
  // Ragefire Chasm
  ['cursed_felblade', 'Cursed Felblade', 'one sword', 'taragamon'],
  // The orbs held in the off hand
  ['orb_violet', 'Enthralled Sphere', 'orb', 'gerstahn'],
  ['orb_ember', 'Magmus Stone', 'orb', 'magmus'],
  ['orb_moss', 'Cloud Stone', 'orb', 'landslide'],
  ['orb_violet', 'Drakestone', 'orb', 'weaver dreamscythe morphaz hazzas'],
  ['orb_ember', 'Blind-Seers Icon', 'orb', 'shadeakama'],
  // Wailing Caverns
  ['venomspit_bow', 'Venomstrike', 'ranged bow', 'serpentis'],
  ['stinging_viper', 'Stinging Viper', 'one mace', 'pythas'],
  ['living_root', 'Living Root', 'ranged staff', 'verdan'],
  ['kreshs_back', 'Kresh\'s Back', 'shield', 'kresh'],
  // The Deadmines
  ['redmask_barb', 'Cruel Barb', 'one sword', 'vancleeve'],
  ['foremans_maul', 'Smite\'s Mighty Hammer', 'two mace', 'smite'],
  ['foremans_reaver', 'Smite\'s Reaver', 'one axe', 'smite'],
  ['cooks_mallet', 'Cookie\'s Tenderizer', 'one mace', 'cookie'],
  ['emberstone_staff', 'Emberstone Staff', 'ranged staff', 'greenskin'],
  ['buzzer_blade', 'Buzzer Blade', 'one dagger', 'sneedshredder'],
  ['impaling_harpoon', 'Impaling Harpoon', 'two spear', 'greenskin'],
  // Shadowfang Keep
  ['crimson_hatchet', 'Butcher\'s Cleaver', 'one axe', 'razorclaw'],
  ['meteor_shard', 'Meteor Shard', 'one dagger', 'arugal'],
  ['odos_ley_staff', 'Odo\'s Ley Staff', 'ranged staff', 'odo'],
  ['arced_war_axe', 'Arced War Axe', 'two axe', 'springvale'],
  // Blackfathom Deeps
  ['strike_hydra', 'Strike of the Hydra', 'two sword', 'akumei'],
  ['rod_sleepwalker', 'Rod of the Sleepwalker', 'ranged staff', 'kelris'],
  ['bite_serrakis', 'Bite of Serra\'kis', 'one dagger', 'serrakis'],
  ['fallenroot_bow', 'Fallenroot Longbow', 'ranged bow', 'lorgusjett'],
  // The Stockade
  ['prison_shank', 'Prison Shank', 'one dagger', 'rare:bruegal_ironknuckle'],
  ['kams_stick', 'Kam\'s Walking Stick', 'ranged staff both', 'deepfury'],
  ['iron_knuckles', 'Iron Knuckles', 'one fist', 'rare:bruegal_ironknuckle'],
  // Scarlet Monastery Graveyard
  ['morbid_dawn', 'Morbid Dawn', 'two sword', 'rare:fallen_champion'],
  ['necrotic_wand', 'Necrotic Wand', 'ranged wand', 'rare:azshir_the_sleepless'],
  // Gnomeregan
  ['left_arm', 'Thermaplugg\'s Left Arm', 'two axe', 'thermaplugg'],
  ['central_core', 'Thermaplugg\'s Central Core', 'shield', 'thermaplugg'],
  ['hydrocane', 'Hydrocane', 'ranged staff both', 'fallout'],
  ['electro_leg', 'Electrocutioner Leg', 'one sword', 'electrocutioner'],
  ['crowd_pummeler', 'Manual Crowd Pummeler', 'two mace', 'pummeler'],
  ['glass_shooter', 'Glass Shooter', 'ranged gun', 'rare:dark_iron_ambassador'],
  // Razorfen Kraul
  ['corpsehewer', 'Corpsemaker', 'two axe', 'ramtusk'],
  ['nightstalker_bow', 'Nightstalker Bow', 'ranged bow', 'rare:blind_hunter'],
  ['heart_agamaggan', 'Heart of Agamaggan', 'shield', 'charlgah'],
  ['swinetusk_shank', 'Swinetusk Shank', 'one dagger', 'agathelos'],
  ['prophet_spine', 'Death Prophet Spine', 'ranged staff', 'aggem'],
  // Scarlet Monastery Library
  ['glamour_rod', 'Illusionary Rod', 'ranged staff', 'doane'],
  ['hypnotic_blade', 'Hypnotic Blade', 'one dagger', 'doane'],
  // Scarlet Monastery Armory
  ['ravager', 'Ravager', 'two axe', 'herod'],
  // Scarlet Monastery Cathedral
  ['vigil_mace', 'Hand of Righteousness', 'one mace', 'whitemane'],
  ['vigil_heater', 'Aegis of the Scarlet Commander', 'shield', 'mograine'],
  ['vigil_maul', 'Mograine\'s Might', 'two mace', 'mograine'],
  // Razorfen Downs
  ['coldrage_dagger', 'Coldrage Dagger', 'one dagger', 'amnennar'],
  ['xcaliboar', 'X\'caliboar', 'two sword', 'rare:ragglesnout'],
  ['plaguerot_sprig', 'Plaguerot Sprig', 'ranged wand', 'amnennar'],
  // Uldaman
  ['stoneslayer', 'Stoneslayer', 'two sword', 'archaedus'],
  ['galgann_hammer', 'Galgann\'s Firehammer', 'one mace', 'galgann'],
  ['baelog_bow', 'Baelog\'s Shortbow', 'ranged bow', 'archaedus'],
  ['olaf_shield', 'Olaf\'s All Purpose Shield', 'shield', 'archaedus'],
  ['stonekeeper_spire', 'Stone Keeper Spire', 'ranged staff', 'archaedus'],
  ['galganns_blaster', 'Galgann\'s Fireblaster', 'ranged gun', 'galgann'],
  // Zul'Farrak
  ['sandfang', 'Jang\'thraze the Protector', 'one sword', 'ukorz'],
  ['sangthraze', 'Sang\'thraze the Deflector', 'one sword', 'antusul'],
  ['troll_skullcrusher', 'The Hand of Antu\'sul', 'one mace', 'antusul'],
  ['vexing_cane', 'Zum\'rah\'s Vexing Cane', 'ranged staff', 'zumrah'],
  ['gahzrilla_fang', 'Gahz\'rilla Fang', 'one dagger', 'gahzrilla'],
  // Maraudon
  ['theradras_scepter', 'Princess Theradras\' Scepter', 'two mace', 'theradris'],
  ['eternal_darkness', 'Blade of Eternal Darkness', 'one dagger', 'theradris'],
  ['focal_sword', 'Inventor\'s Focal Sword', 'one sword', 'gizlock'],
  ['gatorbite_axe', 'Gatorbite Axe', 'two axe', 'rotgrip'],
  ['noxious_shooter', 'Noxious Shooter', 'ranged wand', 'noxxion'],
  ['claw_celebras', 'Claw of Celebras', 'one fist', 'celebras'],
  ['megashot', 'Megashot Rifle', 'ranged gun', 'gizlock'],
  // The Temple of Atal'Hakkar
  ['dragons_call', 'Dragon\'s Call', 'one sword', 'eranikus'],
  ['spire_hakkar', 'Spire of Hakkar', 'ranged staff both', 'hakkaravatar'],
  ['dire_nail', 'Dire Nail', 'one dagger', 'eranikus'],
  ['smoldering_claw', 'Smoldering Claw', 'two spear', 'dreamscythe weaver morphaz hazzas'],
  // Blackrock Depths
  ['anvilbreaker', 'Ironfoe', 'one mace', 'thaurisson'],
  ['dreadforge', 'Dreadforge Retaliator', 'two axe', 'thaurisson'],
  ['houndmaster_bow', 'Houndmaster\'s Bow', 'ranged bow', 'grebmar'],
  ['kindling_stave', 'Kindling Stave', 'ranged staff', 'loregrain'],
  ['flarethorn', 'Flarethorn', 'one dagger', 'gorosh'],
  ['bloodfist', 'Bloodfist', 'one fist', 'phalanx'],
  ['leftys_knuckle', 'Lefty\'s Brass Knuckle', 'one fist', 'thaurisson'],
  ['houndmaster_rifle', 'Houndmaster\'s Rifle', 'ranged gun', 'grebmar'],
  // Lower Blackrock Spire
  ['xbow_talon', 'Blackcrow', 'ranged crossbow', 'voshgajin'],
  ['crystalfang', 'Fang of the Crystal Spider', 'one dagger', 'rare:crystal_fang'],
  ['chillpike', 'Chillpike', 'two spear', 'wyrmthalak'],
  ['bashguuder', 'Bashguuder', 'one mace', 'rare:ghok_bashguud'],
  ['trindlehaven', 'Trindlehaven Staff', 'ranged staff', 'wyrmthalak'],
  ['relentless_scythe', 'Relentless Scythe', 'two sword', 'wyrmthalak'],
  ['hurd_smasher', 'Hurd Smasher', 'one fist', 'rare:ghok_bashguud'],
  ['harquebus', 'Burstshot Harquebus', 'ranged gun', 'wyrmthalak'],
  // Dire Maul East
  ['fiendish_machete', 'Fiendish Machete', 'one sword', 'alzzin'],
  ['satyrs_bow', 'Satyr\'s Bow', 'ranged bow', 'zevrim'],
  ['lethtendris_wand', 'Lethtendris\'s Wand', 'ranged wand', 'lethtendris'],
  // Dire Maul West
  ['stoneshatter', 'Stoneshatter', 'ranged crossbow', 'tortheldrim'],
  ['stoneflower', 'Stoneflower Staff', 'ranged staff', 'tendris'],
  ['petrified_bark', 'Petrified Bark Shield', 'shield', 'tendris'],
  ['new_moon', 'Blade of the New Moon', 'one dagger', 'immolthar'],
  ['xorothian', 'Xorothian Firestick', 'ranged gun', 'tortheldrim'],
  // Dire Maul North
  ['barbarous_blade', 'Barbarous Blade', 'two sword', 'gordokk'],
  ['mana_wand', 'Mana Channeling Wand', 'ranged wand', 'chorush'],
  ['monstrous_glaive', 'Monstrous Glaive', 'two spear', 'kromcrush'],
  ['treants_bane', 'Treant\'s Bane', 'two axe', 'gordokk'],
  // Upper Blackrock Spire
  ['warchiefs_edge', 'Dal\'Rend\'s Sacred Charge', 'one sword', 'rend'],
  ['tribal_guardian', 'Dal\'Rend\'s Tribal Guardian', 'one sword', 'rend'],
  ['felstriker', 'Felstriker', 'one dagger', 'rend'],
  ['doomsaw', 'Blackhand Doomsaw', 'two spear', 'rend'],
  ['draconian_deflector', 'Draconian Deflector', 'shield', 'drakkisath'],
  ['shahram', 'Blackblade of Shahram', 'two sword', 'drakkisath'],
  // Scholomance
  ['scholars_charge', 'Headmaster\'s Charge', 'ranged staff', 'gandling'],
  ['silversong', 'Mirah\'s Song', 'one sword', 'kirtonos'],
  ['bonewing_bow', 'Ancient Bone Bow', 'ranged bow', 'krastinov polkelt ravenian malicia alexei illucia'],
  ['witchblade', 'Witchblade', 'one dagger', 'gandling'],
  ['barovian_sword', 'Barovian Family Sword', 'two sword', 'jandice'],
  // Stratholme Main Gate
  ['ghastgrip_wand', 'Skul\'s Ghastly Touch', 'ranged wand', 'rare:skul'],
  ['demonshear', 'Demonshear', 'two sword', 'balnazzar'],
  ['grand_crusader', 'Hammer of the Grand Crusader', 'two mace', 'balnazzar'],
  ['elven_magi', 'Gift of the Elven Magi', 'one dagger', 'balnazzar'],
  ['willeys_scratcher', 'Willey\'s Back Scratcher', 'one fist', 'willey'],
  ['howitzer', 'Willey\'s Portable Howitzer', 'ranged gun', 'willey'],
  // Stratholme Service Entrance
  ['gravelords_runeblade', 'Runeblade of Baron Rivendare', 'two sword', 'rivendere'],
  ['skullforge', 'Skullforge Reaver', 'one sword', 'rivendere'],
  ['slavedriver', 'Slavedriver\'s Cane', 'ranged staff both', 'ramstein'],
  ['screeching_bow', 'Screeching Bow', 'ranged bow', 'anastari'],
  ['nerubenkan', 'Husk of Nerub\'enkan', 'shield', 'nerubenkan'],
  ['bonescraper', 'Bonescraper', 'one dagger', 'rivendere'],
  ['shredder_talons', 'Gargoyle Shredder Talons', 'one fist', 'rare:stonespine'],
  // Molten Core
  ['drillspike_disk', 'Drillborer Disk', 'shield', 'gharr'],
  ['lightstone_hammer', 'Aurastone Hammer', 'one mace', 'gharr'],
  ['brutality_blade', 'Brutality Blade', 'one sword', 'gharr'],
  ['gutgore_ripper', 'Gutgore Ripper', 'one dagger', 'gharr'],
  ['crimson_shocker', 'Crimson Shocker', 'ranged wand', 'gehennash shazrah lucifronn sulfuronn'],
  ['sorcerous_dagger', 'Sorcerous Dagger', 'one dagger', 'gehennash shazrah lucifronn sulfuronn'],
  ['obsidian_blade', 'Obsidian Edged Blade', 'two sword', 'gharr geddonn magmadarr golemmag'],
  ['strikeshot_bow', 'Striker\'s Mark', 'ranged bow', 'magmadarr'],
  ['earthshaker', 'Earthshaker', 'two mace', 'magmadarr'],
  ['eskhandar_right', 'Eskhandar\'s Right Claw', 'one fist', 'magmadarr'],
  ['eskhandar_left', 'Eskhandar\'s Left Claw', 'one fist', 'magmadarr'],
  ['dominion_staff', 'Staff of Dominance', 'ranged staff', 'golemmag'],
  ['azuresong', 'Azuresong Mageblade', 'one sword', 'golemmag'],
  ['blastershot', 'Blastershot Launcher', 'ranged gun', 'golemmag'],
  ['shadowstrike', 'Shadowstrike', 'two spear', 'sulfuronn'],
  ['nightsting', 'Core Hound Tooth', 'one dagger', 'executis'],
  ['lava_dredger', 'Finkle\'s Lava Dredger', 'two mace', 'executis'],
  ['cinderfang', 'Perdition\'s Blade', 'one dagger', 'ragnarros'],
  ['bonereaver', 'Bonereaver\'s Edge', 'two sword', 'ragnarros'],
  ['spinal_reaper', 'Spinal Reaper', 'two axe', 'ragnarros'],
  ['malistar', 'Malistar\'s Defender', 'shield', 'ragnarros'],
  // Onyxia's Lair
  ['deathbringer', 'Deathbringer', 'one axe', 'onyxea'],
  ['viskag', 'Vis\'kag the Bloodletter', 'one sword', 'onyxea'],
  // Blackwing Lair
  ['spineshatter', 'Spineshatter', 'one mace', 'razorgorr'],
  ['untamed_blade', 'The Untamed Blade', 'two sword', 'razorgorr'],
  ['dragonfang', 'Dragonfang Blade', 'one dagger', 'vaelastrass'],
  ['red_dragonscale', 'Red Dragonscale Protector', 'shield', 'vaelastrass'],
  ['heartstriker', 'Heartstriker', 'ranged bow', 'lashlayar'],
  ['maladath', 'Maladath, Runed Blade of the Black Flight', 'one sword', 'lashlayar'],
  ['talon_cleaver', 'Drake Talon Cleaver', 'two axe', 'firemawe ebonrocc flamegorr'],
  ['shadow_wing', 'Shadow Wing Focus Staff', 'ranged staff', 'firemawe ebonrocc flamegorr'],
  ['dragonbreath_cannon', 'Dragonbreath Hand Cannon', 'ranged gun', 'ebonrocc'],
  ['claw_black_drake', 'Claw of the Black Drake', 'one fist', 'firemawe'],
  ['dragons_touch', 'Dragon\'s Touch', 'ranged wand', 'flamegorr'],
  ['herald_woe', 'Herald of Woe', 'two mace', 'flamegorr'],
  ['xbow_ashen', 'Ashjre\'thul, Crossbow of Smiting', 'ranged crossbow', 'chromaggos'],
  ['chromatic_sword', 'Chromatically Tempered Sword', 'one sword', 'chromaggos'],
  ['claw_chromaggus', 'Claw of Chromaggus', 'one dagger', 'chromaggos'],
  ['elementium', 'Elementium Reinforced Bulwark', 'shield', 'chromaggos'],
  ['ashkandi', 'Ashkandi, Greatsword of the Brotherhood', 'two sword', 'nefarion'],
  ['crulshorukh', 'Crul\'shorukh, Edge of Chaos', 'one axe', 'nefarion'],
  ['lokamir', 'Lok\'amir il Romathis', 'one mace', 'nefarion'],
  ['shadow_flame', 'Staff of the Shadow Flame', 'ranged staff', 'nefarion'],
  // Zul'Gurub
  ['fang_venoxis', 'Fang of Venoxis', 'one dagger', 'venoxis'],
  ['jeklik_crusher', 'Jeklik\'s Crusher', 'two mace', 'jeklikk'],
  ['fish_terminator', 'Nat Pagle\'s Fish Terminator', 'ranged staff both', 'gahzranka'],
  ['tigule_harpoon', 'Tigule\'s Harpoon', 'two spear', 'gahzranka'],
  ['jindo_judgement', 'Jin\'do\'s Judgement', 'ranged staff', 'jindoo'],
  ['jindo_hexxer', 'Jin\'do\'s Hexxer', 'one mace', 'jindoo'],
  ['zulian_slicer', 'Zulian Slicer', 'one sword', 'thekall'],
  ['thekals_grasp', 'Thekal\'s Grasp', 'one fist', 'thekall'],
  ['arlokks_grasp', 'Arlokk\'s Grasp', 'one fist', 'arlokk'],
  ['grilek_carver', 'Gri\'lek\'s Carver', 'two axe', 'grilek'],
  ['thoughtblighter', 'Thoughtblighter', 'ranged wand', 'hazzarah'],
  ['soul_conduit', 'Renataki\'s Soul Conduit', 'one sword', 'renatakki'],
  ['pitchfork', 'Pitchfork of Madness', 'two spear', 'renatakki'],
  ['wushoolay_poker', 'Wushoolay\'s Poker', 'one dagger', 'wushoolay'],
  ['hoodoo_bow', 'Hoodoo Hunting Bow', 'ranged bow', 'wushoolay'],
  ['marli_touch', 'Mar\'li\'s Touch', 'ranged wand', 'marlii'],
  ['smiting_halberd', 'Halberd of Smiting', 'two spear', 'mandokirr'],
  ['mandokir_sting', 'Mandokir\'s Sting', 'ranged bow', 'mandokirr'],
  ['bonecleaver', 'Ancient Hakkari Manslayer', 'one axe', 'hakkarr'],
  ['warblade', 'Warblade of the Hakkari', 'one sword', 'mandokirr hakkarr'],
  ['fang_faceless', 'Fang of the Faceless', 'one dagger', 'hakkarr'],
  ['zinrokh', 'Zin\'rokh, Destroyer of Worlds', 'two sword', 'hakkarr'],
  ['touch_chaos', 'Touch of Chaos', 'ranged wand', 'hakkarr'],
  ['aegis_blood_god', 'Aegis of the Blood God', 'shield', 'hakkarr'],
  ['dwarf_destroyer', 'Gurubashi Dwarf Destroyer', 'ranged gun', 'hakkarr'],
  // Ruins of Ahn'Qiraj
  ['sacrificial_dagger', 'Qiraji Sacrificial Dagger', 'one dagger', 'kurinnax'],
  ['manslayer_qiraji', 'Manslayer of the Qiraji', 'two sword', 'rajax'],
  ['buru_skull', 'Buru\'s Skull Fragment', 'shield', 'buruu'],
  ['ayamiss_stinger', 'Stinger of Ayamiss', 'one mace', 'ayamis'],
  ['taut_sinew', 'Bow of Taut Sinew', 'ranged bow', 'ayamis'],
  ['imminent_doom', 'Crossbow of Imminent Doom', 'ranged crossbow', 'ossiriann'],
  ['sand_hammer', 'Sand Polished Hammer', 'one mace', 'ossiriann'],
  ['staff_ruins', 'Staff of the Ruins', 'ranged staff', 'ossiriann'],
  // Temple of Ahn'Qiraj
  ['hammer_jizhi', 'Hammer of Ji\'zhi', 'two mace', 'skeramm'],
  ['qiraji_prophets', 'Staff of the Qiraji Prophets', 'ranged staff', 'skeramm'],
  ['qiraji_wand', 'Wand of Qiraji Nobility', 'ranged wand', 'kryy'],
  ['qiraji_ripper', 'Ancient Qiraji Ripper', 'one sword', 'fankris'],
  ['silithid_claw', 'Silithid Claw', 'one fist', 'sarturra'],
  ['dunebarb', 'Barb of the Sand Reaver', 'two spear', 'fankris'],
  ['silithid_femur', 'Sharpened Silithid Femur', 'one sword', 'viscidius'],
  ['huhuran_stinger', 'Huhuran\'s Stinger', 'ranged bow', 'huhurann'],
  ['kalimdors_revenge', 'Kalimdor\'s Revenge', 'two sword', 'veknilosh'],
  ['wormscale', 'Wormscale Blocker', 'shield', 'ourro'],
  ['great_worm', 'Larvae of the Great Worm', 'ranged gun', 'ourro'],
  ['dark_edge', 'Dark Edge of Insanity', 'two axe', 'cthunn'],
  ['deaths_sting', 'Death\'s Sting', 'one dagger', 'cthunn'],
  ['false_prophet', 'Scepter of the False Prophet', 'one mace', 'cthunn'],
  // Naxxramas
  ['widows_remorse', 'Widow\'s Remorse', 'one sword', 'faerlinna'],
  ['widows_embrace', 'The Widow\'s Embrace', 'one mace', 'faerlinna'],
  ['maexxna_fang', 'Maexxna\'s Fang', 'one dagger', 'maexna'],
  ['wraith_blade', 'Wraith Blade', 'one sword', 'maexna'],
  ['severance', 'Severance', 'two axe', 'patchwerck'],
  ['plague_bearer', 'The Plague Bearer', 'shield', 'patchwerck'],
  ['wand_fates', 'Wand of Fates', 'ranged wand', 'patchwerck'],
  ['midnight_haze', 'Midnight Haze', 'one dagger', 'grobulus'],
  ['end_dreams', 'The End of Dreams', 'one mace', 'grobulus'],
  ['toxin_injector', 'Toxin Injector', 'ranged gun', 'grobulus'],
  ['unholy_claymore', 'Claymore of Unholy Might', 'two sword', 'glutt'],
  ['deaths_bargain', 'Death\'s Bargain', 'shield', 'glutt'],
  ['spire_twilight', 'Spire of Twilight', 'ranged staff', 'thadius'],
  ['castigator', 'The Castigator', 'one mace', 'thadius'],
  ['iblis', 'Iblis, Blade of the Fallen Seraph', 'one sword', 'razuvius'],
  ['whispering_dead', 'Wand of the Whispering Dead', 'ranged wand', 'razuvius'],
  ['corrupted_ashbringer', 'Corrupted Ashbringer', 'two sword', 'korthaz blaumeuxx zelliek rivendair'],
  ['soulstring', 'Soulstring', 'ranged bow', 'korthaz blaumeuxx zelliek rivendair'],
  ['redeemed_crusader', 'Maul of the Redeemed Crusader', 'two mace', 'korthaz blaumeuxx zelliek rivendair'],
  ['sundered_bone', 'Hatchet of Sundered Bone', 'one axe', 'nothh'],
  ['brimstone_staff', 'Brimstone Staff', 'ranged staff', 'lothebb'],
  ['eye_nerub', 'The Eye of Nerub', 'two spear', 'lothebb'],
  ['face_death', 'The Face of Death', 'shield', 'saphiron'],
  ['claw_frost_wyrm', 'Claw of the Frost Wyrm', 'one fist', 'saphiron'],
  ['gressil', 'Gressil, Dawn of Ruin', 'one sword', 'kelthuzadd'],
  ['kingsfall', 'Kingsfall', 'one dagger', 'kelthuzadd'],
  ['menethil', 'Might of Menethil', 'two mace', 'kelthuzadd'],
  ['slavemaker', 'Nerubian Slavemaker', 'ranged crossbow', 'kelthuzadd'],
  ['soulseeker', 'Soulseeker', 'ranged staff', 'kelthuzadd'],
  ['twisting_nether', 'Hammer of the Twisting Nether', 'one mace', 'kelthuzadd'],
  ['doomfinger', 'Doomfinger', 'ranged wand', 'kelthuzadd'],
  ['hungering_cold', 'The Hungering Cold', 'one sword', 'kelthuzadd'],
];
/** A name as a file or an id has it. */
const idOf = (name: string) => name.toLowerCase().replace(/'/g, '').replace(/[^a-z0-9]+/g, '_');
export const BOSS_ARMS: readonly BossArm[] = [...[...ROWS, ...FAR_ROWS].map(([look, name, what, from]): BossArm => {
  const [kind, weapon, both] = what.split(' ');
  return { look, name, kind: kind as ItemKind, ...(weapon ? { weapon: weapon as WeaponType } : {}), ...(both ? { both: true } : {}), from: from.split(' ') };
}), ...ARMOUR_ROWS.map(([what, name, from, only]): BossArm => {
  const [kind, material, skin] = what.split(' '), look = idOf(name);
  return { look, name, kind: kind as ItemKind, material: material as ArmourType, skin: skin ?? look, from: from.split(' '), ...(only ? { only } : {}) };
})];
const BY_NAME = new Map(BOSS_ARMS.map(a => [a.name, a]));
/** What stands in for a set where a class has none (Steve 2026-12-30, of the Death Knight before Tier 7: "Is there non class plate that we could guarantee drops for him the same way
 *  a set piece is"; he picked "Yes, every slot in every tier"): a piece of WoW's plate for each slot, as good as a set's, left as often (setDrops.ts), a token's worth too. */
const EIGHT: readonly ItemKind[] = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
const ZERO_PLATE = ['Grand Crusader\'s Helm', 'Shoulderguards of Painful Lessons', 'Plate of the Shaman King', 'Magically Sealed Bracers', 'Death Grips', 'Brigam Girdle', 'Wraithplate Leggings', 'Death Knight Sabatons'];
const PLATE: readonly (readonly string[])[] = [
  ZERO_PLATE, ZERO_PLATE,
  ['Dark Iron Helm', 'Dark Iron Shoulders', 'Dark Iron Plate', 'Dark Iron Bracers', 'Flameguard Gauntlets', 'Onslaught Girdle', 'Flamewaker Legplates', 'Core Forged Greaves'],
  ['Helm of Endless Rage', 'Drake Talon Pauldrons', 'Breastplate of the Chromatic Flight', 'Dragonbone Wristguards', 'Gauntlets of the Shining Light', 'Girdle of the Fallen Crusader', 'Legguards of the Fallen Crusader', 'Chromatic Boots'],
  ['Helm of Domination', 'Mantle of the Desert Crusade', 'Breastplate of Annihilation', 'Hive Defiler Wristguards', 'Gauntlets of Annihilation', 'Belt of the Sand Reaver', 'Legplates of the Destroyer', 'Boots of the Fallen Hero'],
  ['Helm of the Unsubmissive', 'Abomination Shoulderblades', 'Plated Abomination Ribcage', 'Wristguards of Vengeance', 'Icebane Gauntlets', 'Girdle of Razuvious', 'Legplates of Carnage', 'Plague-Impervious Boots'],
  ['Thundering Greathelm', 'Pauldrons of the Justice-Seeker', 'Jade-Skull Breastplate', 'Bladespire Warbands', 'Gauntlets of Martial Perfection', 'Girdle of Truth', 'Wrynn Dynasty Greaves', 'Battlescar Boots'],
  ['Fel-Steel Warhelm', 'Pauldrons of the Wardancer', 'Krakken-Heart Breastplate', 'Bracers of Eradication', 'Royal Gauntlets of Silvermoon', 'Girdle of the Invulnerable', 'Greaves of the Bloodwarder', 'Boots of the Resilient'],
  ['Faceplate of the Impenetrable', 'Pauldrons of Abyssal Fury', 'Heartshatter Breastplate', 'Blessed Adamantite Bracers', 'Gauntlets of Enforcement', 'Belt of Seething Fury', 'Legguards of Endless Rage', 'Dreadboots of the Legion'],
];
const STAND_INS = PLATE.map(names => names.map((n, i): readonly [ItemKind, BossArm] => { const a = BY_NAME.get(n); if (a?.kind !== EIGHT[i]) throw new Error(n); return [EIGHT[i], a]; }));
/** The pieces that stand in for a class's set of a tier, if it has none (none of any class but the Death Knight). */
export const standIns = (cls: ClassId, set: SetTier): readonly (readonly [ItemKind, BossArm])[] => cls === 'dreadknight' && !hasSet(cls, set) ? STAND_INS[set] ?? [] : [];
/** What a tier has for a class in a slot: its set's piece, or what stands in for it. */
export const tierItem = (cls: ClassId, kind: ItemKind, id: number, set: SetTier): Item | null => {
  if (SETS[set][cls].pieces[kind]) return epicItem(cls, kind, id, set);
  const a = standIns(cls, set).find(([k]) => k === kind)?.[1]; return a ? bossItem(a, cls, id, { level: EPIC.level, set }) : null;
};
/** What an arm is kept under once had (`Recent.arms`): its look, or its name if another of the same look is before it (WoW's orbs share a few pictures). */
export const armKey = (a: BossArm) => (BOSS_ARMS.find(o => o.look === a.look) === a ? a.look : a.name);
/** The boss's own piece an item is, if it's one. */
export const armOf = (it: Pick<Item, 'name' | 'rarity'> & { suffixes?: string[] }): BossArm | undefined => (it.rarity === 'blue' || it.rarity === 'epic') && !it.suffixes?.length ? BY_NAME.get(it.name) : undefined;

/** What kind of piece it is in a class's hands. */
const kindFor = (cls: ClassId, a: BossArm): ItemKind => a.both && !CLASS_GEAR[cls].kinds.includes(a.kind) ? 'two' : a.kind;
const uses = (cls: ClassId, a: BossArm, shot?: ShotWith) => (!a.only || a.only === cls) && suits(a.weapon, shot) && CLASS_GEAR[cls].kinds.includes(kindFor(cls, a)) && (!a.weapon || CLASS_GEAR[cls].weapons.includes(a.weapon)) && (!a.material || a.material === ARMOUR_OF[cls]);
/** What a boss leaves that `cls` can use (a Hunter who shoots with `shot`), at `level` (no helms or shoulders before KIND_LEVEL). */
export const armsFrom = (boss: string, cls: ClassId, level = 60, shot?: ShotWith): BossArm[] => BOSS_ARMS.filter(a => a.from.includes(boss) && uses(cls, a, shot) && level >= (KIND_LEVEL[a.kind] ?? 0));
/** And all of a place's bosses, each once. */
export const armsAt = (bosses: readonly string[], cls: ClassId, shot?: ShotWith): BossArm[] => BOSS_ARMS.filter(a => a.from.some(b => bosses.includes(b)) && uses(cls, a, shot));

/** One as it's left at a step of the road: a rare where the place leaves no set, or Tier 0; an epic past that: what goes in the hands, which no
 *  set has, as good as the place's set, armour between it and the set before. Its points are in the class's main attribute and Stamina, as a set piece's. */
export function bossItem(a: BossArm, cls: ClassId, id: number, st: Pick<Step, 'level' | 'set'>): Item {
  const whole = st.set !== null && standIns(cls, st.set).some(([, o]) => o === a), kind = kindFor(cls, a), epic = !!st.set, level = whole ? EPIC.level : st.set === null ? Math.min(EPIC.level, st.level + 5) : EPIC.level;
  const up = whole ? EPIC.budget[st.set!] : !epic ? LOOT.blue : a.material ? Math.sqrt(EPIC.budget[st.set! - 1] * EPIC.budget[st.set!]) : EPIC.budget[st.set!];
  const points = Math.max(2, Math.round(LOOT.budget(level) * (LOOT.weight[kind] ?? 1) * up)), main = Math.round(points * 0.6);
  const item: Item = { id, kind, name: a.name, level, rarity: epic ? 'epic' : 'blue', suffixes: [], stats: { [PRIMARY[cls]]: main, sta: points - main } };
  if (a.weapon) { item.weapon = a.weapon; item.damage = ratingFor(level); } else { if (a.material) item.material = a.material; item.armour = armourFor(a.kind, level, a.material); }
  return item;
}
