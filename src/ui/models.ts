// Loads the GLB models once, then hands out animated copies: each with its own mixer, clip actions and materials
// (so one enemy can flash white without the others).
import { FORM_COATS, type FormKey } from './druidForms';
import type { People } from '../engine/peoples';
import * as THREE from 'three';
import { isCaster, type ClassId } from '../engine/loot';
import { bornAs, raceOf, type RaceId, type Sex } from './races';
import type { GuardianId } from '../engine/guardians';
import { rareCoat } from '../engine/rares';
import type { GLTF } from 'three/addons/loaders/GLTFLoader.js';
import { modelLoader } from './gltf';
import { clone as cloneSkinned } from 'three/addons/utils/SkeletonUtils.js';
import { bearded, hairOf } from './beards';
import { barbered } from './mobHair';
import { addBones, addTongue, gnaw } from './barebones';
import { BURNING, FEATURED, COOL_EYED, TONGUES, complexion, meld, wearMask } from './faces';
import { tessellateScene } from './tessellate';
import { figureHeights, paintFigure } from './paint';
import { asset } from './asset';
import { loadMoves, moveOf } from './moves';
import { joinParts } from './bodies';
import { tuckHero } from './capes';
import { WEARS } from './kin';
import { CAMP_COATS } from './campBodies';
import { buildOf, heroOf, settle, shape, type Build } from './physique';

/** The rest of WoW's companions, sculpted and painted by scripts/companions/. */
const COMP = ['batling', 'broom', 'cat', 'celestial', 'chicken', 'cockroach', 'croc', 'diablo', 'dragonhawk', 'dragonkite', 'easterndragon', 'egbert', 'elephant', 'familiar', 'fawn', 'fetish', 'firefly', 'frog', 'gruntling', 'grunty', 'hawkowl', 'helper', 'helperf', 'lamb', 'lashling', 'lich', 'marionette', 'mechchicken', 'mechsquirrel', 'mechyeti', 'moth', 'murkimus', 'murloc', 'netherray', 'onyxian', 'oracle', 'panda', 'pandaren', 'parrot', 'peddlefeet', 'penguin', 'phoenix', 'pig', 'prairiedog', 'pug', 'rabbit', 'reindeer', 'rocketbot', 'rocketchicken', 'scorchling', 'skull', 'skunk', 'snake', 'soultrader', 'speedy', 'sporebat', 'squashling', 'squire', 'summer', 'thor', 'tickbird', 'tigercub', 'tinysnowman', 'turkey', 'tuskarrkite', 'tyrael', 'walkingbomb', 'warbot', 'wasteling', 'whiskers', 'willy', 'wolpertinger', 'wolvar', 'wyrm', 'xt', 'zergling'] as const;
type CompKey = `comp_${typeof COMP[number]}`;
/** The companions with bodies of their own (scripts/blender/babies.py, frosty.py). */
type BabyKey = `baby_${'cub' | 'corepup' | 'hatchling' | 'bananas' | 'oozeling' | 'frosty'}`;
/** WoW's well-known people in the zones who have a body of their own (docs/zone-people.md), and those who are a mob's in other colours. */
type ZonePerson = 'zp_gazlowe' | 'zp_revilgaz' | 'zp_noggenfogger' | 'zp_fuselage' | 'zp_ricket' | 'zp_umi' | 'zp_willix' | 'zp_kernobee' | 'zp_weegli' | 'zp_bijou' | 'zp_knot' | 'zp_blastwrench' | 'zp_olum' | 'zp_kanai' | 'zp_okuno' | 'zp_taelan' | 'zp_herod' | 'zp_vishas' | 'zp_renault' | 'zp_sally' | 'zp_ythyar' | 'zp_lakka' | 'zp_goran' | 'zp_ironbark' | 'zp_nagmara' | 'zp_awbee' | 'zp_remulos' | 'zp_haramad' | 'zp_akama' | 'zp_mrglmrgl' | 'zp_orfus' | 'zp_kumisha' | 'zp_pamela' | 'zp_loklira' | 'zp_thorim' | 'zp_freya' | 'zp_onu' | 'zp_ameer' | 'zp_kilix' | 'zp_jokkum' | 'zp_hydraxis' | 'zp_ysera' | 'zp_nozdormu' | 'zp_anachronos';
export type ModelKey = keyof typeof CAMP_COATS | ZonePerson | FormKey | `${FormKey}_${number}` | PetKey | BabyKey | CompKey | 'spore' | 'flamespitter' | 'saberworg' | 'northghoul' | 'sandworm' | 'felimp' | 'marshbasilisk' | 'swarmer' | 'firefly' | 'direfurbolg' | 'taunka' | 'dragonguard' | 'skelguard' | 'bonesoldier_a' | 'bonesoldier_b' | 'bonesoldier_c' | 'bonesoldier_d' | 'runegiant' | 'fleshgiant_blistered' | 'abomination_glutton' | 'geist_suppresser' | 'skelmage_blazing' | 'valithria' | 'logrosh' | 'gorgonoch' | 'mojo' | 'cyclok' | 'lordmagus' | 'marus' | 'vigdis' | 'jorfus' | 'mastrogonde' | 'eva' | 'morgaine' | 'slaveworker' | 'runeconstruct_sholazar' | 'shivarra_whisperer' | 'waterelemental_enraged' | 'helboar_blasted' | 'elekk_demolisher' | 'stormrevenant_altar' | 'valkyr_nascent' | 'bonewhelp_frostbrood' | 'geist_creeper' | 'voidwalker_enslaved' | 'threshadon_deep' | 'zombie_husk' | 'tuskarr_indule' | 'collapsingvoid' | 'elementalslave' | 'airspirit' | 'wavethrasher' | 'caverncrawler' | 'fleshfiend' | 'sentrybot' | 'defendotank' | 'collectatron' | 'harvestcollector' | 'emaciatedcalf' | 'fjordcrow' | 'skytalon' | 'mamtothblood' | 'quetzscion' | 'mechalaborer' | 'unboundseer' | 'cragstalker' | 'dreghooddrudge' | 'tuuremhunter' | 'shocktrooper' | 'shadowsworn' | 'reanimatedminer' | 'falconer' | 'apothecary' | 'technician' | 'dalaranworker' | 'surveyor' | 'deserter' | 'tirisfalfarmer' | 'unyieldingfootman' | 'scourgedfootman' | 'nagrandspirit' | 'felcorrupter' | 'wyrmculthewer' | 'kirinvar' | 'deckhand' | 'forgottenpeasant' | 'cursedmarine' | 'servitor' | 'guardsman' | 'tormentedofficer' | 'spectralcoat' | 'spectralgent' | 'ghostlycharcoal' | 'ghostlyorange' | 'residentspiky' | 'residentlong' | 'servitress' | 'spectralblouse' | 'spectralblond' | 'ghostlyblack' | 'ghostlyindigo' | 'residentauburn' | 'residentdark' | 'torturedsentinel' | 'centaurraider' | 'centaurmarauder' | 'cursedsailor' | 'corpseman' | 'corpseman_ghost' | 'corpsewoman' | 'corpsewoman_ghost' | 'marauderman' | 'marauderman_ghost' | 'marauderwoman' | 'cursedpaladin' | 'cursedpaladin_ghost' | 'cursedjusticar' | 'cursedjusticar_ghost' | 'condemnedmonk' | 'condemnedmonk_ghost' | 'condemnedcleric' | 'condemnedcleric_ghost' | 'condemnedacolyte' | 'condemnedacolyte_ghost' | 'writhingmage' | 'writhingmage_ghost' | 'marauderwoman_ghost' | 'torturedruid' | 'torturedruid_ghost' | 'skelmage_cursed' | 'leprousservant' | 'darnassianscout' | 'enslavedservant' | 'convertedelf' | 'convertedtroll' | 'servantdrakuru' | 'kirinvar_ghost' | 'convertedtroll_ghost' | 'nagrandspirit_ghost' | 'forgottenpeasant_ghost' | 'cursedmarine_ghost' | 'servitor_ghost' | 'guardsman_ghost' | 'tormentedofficer_ghost' | 'spectralcoat_ghost' | 'spectralgent_ghost' | 'ghostlycharcoal_ghost' | 'ghostlyorange_ghost' | 'residentspiky_ghost' | 'residentlong_ghost' | 'servitress_ghost' | 'spectralblouse_ghost' | 'spectralblond_ghost' | 'ghostlyblack_ghost' | 'ghostlyindigo_ghost' | 'residentauburn_ghost' | 'residentdark_ghost' | 'torturedsentinel_ghost' | 'centaurraider_ghost' | 'centaurmarauder_ghost' | 'apparition_violet' | 'frenzy_green' | 'zimrhuk' | 'gundrakgolem' | 'princekeleseth' | 'princetaldaram' | 'anomalus' | 'drakos' | 'corruptor' | 'hadronox' | 'trollgore' | 'novos' | 'kingdred' | 'erekem' | 'ichoron' | 'zuramat' | 'maidengrief' | 'ionar' | 'meathook' | 'ick' | 'salramm' | 'varos' | 'nadox' | 'krystallus' | 'eck' | 'drakkaricolossus' | 'dalronn' | 'kolurg' | 'stoutbeard' | 'telestra' | 'urom' | 'jedoga' | 'moorabi' | 'eadric' | 'paletress' | 'alerius' | 'ambrose' | 'colosos' | 'jaelyne' | 'lana' | 'mokra' | 'eressea' | 'runok' | 'zultore' | 'visceri' | 'bronjahm' | 'krick' | 'falric' | 'skadi' | 'skarvald' | 'bjarngrim' | 'svala' | 'epoch' | 'sladran' | 'xevozz' | 'volkhan' | 'garfrost' | 'krikthir' | 'amanitar' | 'ormorok' | 'gortok' | 'moragg' | 'lavanthor' | 'rippa' | 'oleary' | 'behemoth' | 'sludge' | 'meshlok' | 'verek' | 'fulgorge' | 'nuramoc' | 'lochcroc' | 'emissary' | 'brogaz' | 'margrom' | 'skarr' | 'jerrikar' | 'okrek' | 'firebird' | 'kraator' | 'gargolmar' | 'nethekurse' | 'porung' | 'vorpil' | 'sepethrea' | 'sarannis' | 'freywinn' | 'lieutenantdrake' | 'skarloc' | 'selin' | 'omrogg' | 'blackheart' | 'mennu' | 'muselek' | 'steamrigger' | 'capacitus' | 'omor' | 'hellmaw' | 'themaker' | 'gyrokill' | 'ironhand' | 'broggok' | 'shirrak' | 'rokmar' | 'hungarfen' | 'ghazan' | 'thespia' | 'pandemonius' | 'zereketh' | 'vexallus' | 'tavarok' | 'yor' | 'syth' | 'thorngrin' | 'laj' | 'dalliah' | 'delrissa' | 'soccothrates' | 'deja' | 'temporus' | 'anzu' | 'moonkin_nightelf' | 'moonkin_tauren' | 'treant_life' | 'wushoolay' | 'mekthorg' | 'wrathguard' | 'voidlord' | 'lorthander' | 'jurim' | 'observer' | 'syreian' | 'drakkarigolem' | 'penguin' | 'macaw' | 'gyrocopter' | 'zalaphil' | 'spellscribe' | 'veyzhak' | 'zekkis' | 'azshir' | 'bruegal' | 'darkironambassador' | 'deathsworn' | 'dustwraith' | 'forresten' | 'minerjohnson' | 'tsuzee' | 'lethtendris' | 'illyanna' | 'kalendris' | 'jandice' | 'marduk' | 'malicia' | 'krastinov' | 'alexei' | 'illucia' | 'willey' | 'malor' | 'galford' | 'maleki' | 'immolthar' | 'bear_icepaw' | 'ghoul_ravenclaw' | 'shivarra_destiny' | 'clefthoofcalf' | 'chimaera_bladewing' | 'golemling_fel' | 'turtle_sand' | 'serpent_sandfury' | 'mustang' | 'frenzy' | 'shark' | 'eel' | 'seal' | 'beholder' | 'crazedtuskarr' | 'tuskarr' | 'rhinocalf' | 'mammothcalf' | 'tuskcalf' | 'bearcub' | 'convertedhero' | 'shade' | 'frenzy_gold' | 'frenzy_coral' | 'eel_shimmer' | 'beholder_blue' | 'gerstahn' | 'grebmar' | 'gorosh' | 'loregrain' | 'stilgiss' | 'fineous' | 'angerforge' | 'argelmach' | 'hurley' | 'ribbly' | 'plugger' | 'doomrel' | 'voshgajin' | 'voone' | 'zigris' | 'goraluk' | 'rend' | 'vishas' | 'loksey' | 'fairbanks' | 'mograine' | 'galgann' | 'antusul' | 'theka' | 'zumrah' | 'nekrum' | 'sezzziz' | 'velratha' | 'jammalan' | 'ironaya' | 'celebras' | 'hakkaravatar' | 'jergosh' | 'anacondra' | 'cobrahn' | 'pythas' | 'serpentis' | 'smite' | 'silverlaine' | 'springvale' | 'lorgusjett' | 'kelris' | 'targorr' | 'deepfury' | 'dextren' | 'greenskin' | 'jargba' | 'ramtusk' | 'fleetdefender' | 'scarletinfantry' | 'scarletmarksman' | 'scarletmedic' | 'scarletminer' | 'scarletpeasant' | 'scarletcaptain' | 'havenhorse' | 'valroth' | 'scourgegryphon' | 'srisstiz' | 'lynx_springpaw' | 'murloc_grimscale' | 'murloc_zombified' | 'murloc_siltfin' | 'murloc_blacksilt' | 'tiger_nightstalker' | 'stag_moongraze' | 'ravager_specimen' | 'ravager_bloodmyst' | 'whelp_veridian' | 'naga_wrathscale' | 'nagacaster_wrathscale' | 'naga_bloodcursed' | 'nagacaster_bloodcursed' | 'treant_tender' | 'treant_corrupted' | 'owlbeast_irradiated' | 'moth_vale' | 'bear_grizzled' | 'bat_mist' | 'turtle_snapper' | 'manawyrm_serpent' | 'arcaneguard_patroller' | 'arcaneguard_reaver' | 'gnoll_blackpaw' | 'satyr_nazzivus' | 'waterelemental_fouled' | 'foresttrollaxe_amani' | 'foresttroll_shadowpine' | 'foresttrollhexer_shadowpine' | 'furbolg_bristlelimb' | 'furbolgshaman_bristlelimb' | 'strider_timber' | 'dragonhawk_crazed' | 'wretched_thirsting' | 'tideseer_siltfin' | 'tideseer_blacksilt' | 'tideseer_grimscale' | 'zulmarosh' | 'darkhan' | 'sironas' | 'guardhuman' | 'bowhuman' | 'guarddwarf' | 'gundwarf' | 'guardgnome' | 'magegnome' | 'guardhighelf' | 'bowhighelf' | 'guardorc' | 'shamanorc' | 'guardtauren' | 'shamantauren' | 'guarddeathless' | 'thedamned' | 'throneservant' | 'cultzealot' | 'cultadherent' | 'plaguegnome' | 'pusthorror' | 'bloodknight' | 'darkmage' | 'tactician' | 'bonewhelp' | 'shivarra_pain' | 'infernal_felflame' | 'snobold' | 'champwarrior' | 'champwarlock' | 'champpaladin' | 'champrogue' | 'champpriest' | 'faceless_horror' | 'titankeeper' | 'compactbot' | 'mechagnome' | 'arachnobot' | 'bomberbot' | 'crushtentacle' | 'constellation' | 'leafent' | 'whelp_twilight' | 'nexuslord' | 'eternityscion' | 'powerspark' | 'frostwarder' | 'malygos' | 'gurubashi_amani' | 'gurubashaxe_amani' | 'hakkaripriest_amani' | 'hakkaripriest_flame' | 'gurubashberserker_amani' | 'bloodelf_sunblade' | 'bloodelf_shadowsword' | 'bloodelfcaster_sunblade' | 'bloodelfcaster_shadowsword' | 'arcaneguard_sunblade' | 'dragonhawk_sunblade' | 'corehound_cataclysm' | 'deathwatcher_chaos' | 'homunculus_volatile' | 'lynx' | 'warbear' | 'doomfire' | 'reaverguard' | 'naga_coilskar' | 'waterelemental_aqueous' | 'felorc_shadowmoon' | 'felorccaster_dragonmaw' | 'broken_ashtongue' | 'brokenseer_ashtongue' | 'banshee_soul' | 'succubus_pain' | 'satyrrogue_boneslicer' | 'satyrrogue_defiler' | 'bloodelfcaster_battlemage' | 'bloodelfcaster_archon' | 'akama' | 'dragonturtle' | 'naga_shatterer' | 'naga_serpentguard' | 'naga_strashaz' | 'naga_honor' | 'nagacaster_priestess' | 'nagacaster_screamer' | 'nagacaster_witch' | 'tideseer_depth' | 'tideseer_shaman' | 'tideseer_hydro' | 'broken_technician' | 'brokenseer_tidecaller' | 'boglurker_shrine' | 'fungalgiant_colossus' | 'marshstrider_coilfang' | 'bloodelf_crimson' | 'bloodelf_bloodwarder' | 'bloodelfcaster_novice' | 'bloodelfcaster_scryer' | 'dragonhawk_phoenix' | 'ghoul_hyjal' | 'necromancer_shadowy' | 'gronnpriest' | 'phantomman' | 'julianne' | 'strawman' | 'tinhead' | 'roarlion' | 'phantomguest_attendant' | 'phantomguest_valet' | 'spectralpatron_hostess' | 'dorothea' | 'dreadbeast' | 'fleshbeast_greater' | 'spider_coldmist' | 'bat_shadow' | 'phantomguest' | 'spectralpatron' | 'operaplayer' | 'spectralcharger' | 'phasehound' | 'arcaneguard' | 'homunculus' | 'fleshbeast' | 'lairbrute' | 'hellwarder' | 'hellchanneler' | 'lurker_violet' | 'cryptfiend_teal' | 'cryptfiend_red' | 'fleshgiant_stitched' | 'gargoyle_stoneskin' | 'grub_green' | 'bat_frenzied' | 'naxcult_acolyte' | 'patchgolem_retcher' | 'naxcult' | 'patchgolem' | 'livingmonstrosity' | 'necroknight' | 'naxxcaptain' | 'naxxknight' | 'bonyconstruct' | 'unholyaxe' | 'cavalier' | 'soulflayer' | 'serpent_razzashi' | 'raptor_razzashi' | 'ooze_flesh' | 'ooze_viscid' | 'reaver_green' | 'reaver_yellow' | 'silithid_brown' | 'silithid_teal' | 'silithid_red' | 'wasp_white' | 'wasp_violet' | 'wasp_brown' | 'scorpid_grey' | 'scarab_pink' | 'grub_feeder' | 'qiraji_gladiator' | 'swarmguard_needler' | 'mindslayer_brainwasher' | 'clawtentacle_flesh' | 'witheredmistress' | 'gurubashi' | 'gurubashaxe' | 'hakkaripriest' | 'gurubashberserker' | 'sonofhakkar' | 'qirajiwarrior' | 'swarmguard' | 'mindslayer' | 'obsidian' | 'eyetentacle' | 'clawtentacle' | 'flamewaker' | 'flamepriest' | 'moltengiant' | 'slaglord' | 'talonguard' | 'talonwing' | 'frayer_crystal' | 'treant_crystal' | 'fungalgiant_cave' | 'rockelemental_slag' | 'drake_azure' | 'shardling' | 'spectralfootman' | 'phantommage' | 'ghostlypriest' | 'ruinsdweller' | 'ymirjar' | 'ymirjarseer' | 'ironvrykul' | 'runeconstruct' | 'irongiant' | 'crusher' | 'faceless' | 'diretroll' | 'fleshgiant' | 'argent' | 'argentpriest' | 'soulreaper' | 'centrifuge' | 'bogstrok_red' | 'tempestgolem_orange' | 'tempestgolem_green' | 'deathwatcher_violet' | 'deathwatcher_tan' | 'frayer_white' | 'frayer_gold' | 'proteanhorror_black' | 'auchenai' | 'auchenaipriest' | 'wretched' | 'durnholde' | 'shivarra' | 'doomguard' | 'tempestgolem' | 'bogstrok' | 'boglurker' | 'fenray' | 'underbat' | 'frayer' | 'proteanhorror' | 'deathwatcher' | 'warhound' | 'infinite' | 'infinitecaster' | 'eagle_imperial' | 'eagle_goretalon' | 'eagle_oiled' | 'warboar' | 'manawyrm_arcane' | 'manawyrm_phase' | 'frostwyrm' | 'stormrevenant' | 'stonerevenant' | 'flamerevenant' | 'waterrevenant' | 'deathknight' | 'ram' | 'eagle' | 'lurker_lime' | 'lurker_grey' | 'lurker_orange' | 'lurker_red' | 'spider_pale' | 'spider_amber' | 'spider_green' | 'spider_glass' | 'spider_ember' | 'tarantula_orange' | 'tarantula_lava' | 'kobold_snow' | 'corehound' | 'silithidcolossus' | 'manawyrm' | 'anubisath' | 'eredar' | 'rarebeetle' | 'rarebonespider' | 'rarecarvedone' | 'rareclockrabbit' | 'rareclocksquirrel' | 'rareeagle' | 'rarefelsteed' | 'rarefox' | 'raremastiff' | 'raremonkey' | 'rarerammachine' | 'rareshalespider' | 'tarantula' | 'rarewarboar' | 'dragonhawk' | 'windroc_kaliri' | 'talbuk_tan' | 'ravager_dark' | 'warpstalker_red' | 'bloodelf_green' | 'bloodelfcaster_green' | 'netherdrake_black' | 'felorc' | 'felorccaster' | 'bloodelf' | 'bloodelfcaster' | 'demonhunter' | 'arakkoa' | 'arakkoamage' | 'ethereal' | 'etherealcaster' | 'broken' | 'brokenseer' | 'ganarg' | 'moarg' | 'terrorfiend' | 'voidwraith' | 'rockflayer' | 'fungalgiant' | 'colossus' | 'ravager' | 'helboar' | 'clefthoof' | 'talbuk' | 'elekk' | 'windroc' | 'warpstalker' | 'netherray' | 'netherdrake' | 'sporebat' | 'marshstrider' | 'moth' | 'hydra' | 'felreaver' | 'boglash' | 'terokk' | 'durn' | 'grulloc' | 'dimensius' | 'doomwalker' | 'vrykul' | 'magnataur' | 'nerubian' | 'geist' | 'valkyr' | 'wolvar' | 'gorloc' | 'protodrake' | 'vrykulmaiden' | 'vrykulseer' | 'vargul' | 'kvaldir' | 'mammoth' | 'rhino' | 'shoveltusk' | 'irondwarf' | 'ironrunner' | 'drakkari' | 'drakkarioracle' | 'jormungar' | 'sapphirewasp' | 'frostgiant' | 'iceelemental' | 'azurewhelp' | 'emeraldwhelp' | 'netherwhelp' | 'rareogre' | 'rareogrelord' | 'rareogresage' | 'rareyetiram' | 'rarevrykulqueen' | 'raregoblinminer' | 'raregoblincaptain' | 'rarehyena' | FolkKey | 'zhevra' | 'borer' | 'bogbeast_magicbound' | 'borer_red' | 'borer_teal' | 'borer_green' | 'lasher' | 'lasher_green' | 'lasher_gold' | 'duskzealot' | 'duskdoomsayer' | 'wyvern' | 'gnometank' | 'gnomestrider' | 'gnomebot' | 'giraffe' | 'firehound' | 'arcaneelemental' | 'lostone' | 'earthen' | 'seagiant' | 'scarab' | 'scarab_spire' | 'threshadon' | 'threshadon_murk' | 'threshadon_green' | 'wargolem' | 'wargolem_iron' | 'wargolem_stone' | 'wargolem_black' | 'dragonspawn' | 'wyrmkin' | 'scalebane' | 'dragonspawn_red' | 'dragonspawn_blue' | 'dragonspawn_black' | 'wyrmkin_red' | 'wyrmkin_blue' | 'wyrmkin_black' | 'scalebane_red' | 'scalebane_blue' | 'scalebane_black' | GuardianId | 'sailback' | 'blackwyrm' | 'deadfurbolg' | 'frostsaber' | 'blackflamecaller' | 'blackdrakonid' | 'blackdrake' | 'blackwhelp' | 'shadowmage' | 'footpad' | 'jadeooze' | 'fencreeper' | 'crusader' | 'inquisitor' | 'buccaneer' | 'magus' | 'cryptfiend' | 'mossflayer' | 'plaguehound' | 'trogg' | 'troggcaster' | 'dreadlord' | 'grub' | 'grubdevourer' | 'abomination' | 'abomspewer' | 'imp' | 'infernal' | 'imp' | 'voidwalker' | 'gargoyle' | 'felguard' | 'pactwarlock' | 'pactenforcer' | 'succubus' | 'chimaera' | HeroKey | 'treant' | 'tarbeast' | 'bogbeast' | 'treantcaster' | 'faerie' | 'shredder' | 'banshee' | 'apparition' | 'pterrordax' | 'owl' | 'chimaera' | 'kodo' | KodoCoat | 'thunderlizard' | 'lion' | 'lioness' | 'hyena' | 'chimaera' | 'dryad' | 'harvestgolem' | 'harvestwatcher' | 'moonkin' | 'moonkincaster' | 'owlbeast' | 'nightwing' | 'windserpent' | 'skycoil' | 'vulture' | 'roc' | 'gravewarden' | 'plaguebrewer' | 'necromancer' | 'deathstalker' | 'tauren' | 'taurencaster' | 'furbolg' | 'furbolgshaman' | 'bear' | 'plaguebear' | 'plagueboar' | 'gryphon' | 'tiger' | 'panther' | 'hippogryph' | 'worg' | 'worgen' | 'worgencaster' | 'felhound' | 'scorpid' | 'serpent' | 'silithid' | 'silithidreaver' | 'silithidwasp' | 'crab' | 'turtle' | 'makrura' | 'makrurabrute' | 'crocolisk' | 'basilisk' | 'gorilla' | 'silverback' | 'satyr' | 'satyrcaster' | 'satyrrogue' | 'nightelf' | 'nightelfdruid' | 'whelp' | 'drake' | 'golemling' | 'golem' | 'airelemental' | 'waterelemental' | 'rockelemental' | 'giant' | 'boar' | 'strider' | 'orc' | 'stag' | 'raptor' | 'ooze' | 'tarooze' | 'knight' | 'rogue' | 'mage' | MountKey | 'goblin' | 'wolf' | 'rat' | 'spider' | 'spiderlurker' | 'snake' | 'frog' | 'zombie' | 'bandit' | 'woodbandit' | 'banditmage' | 'ogre' | 'ogremage' | 'bat' | 'canyonwolf' | 'silvermane' | 'yeti' | 'minion' | 'brute' | 'skelmage' | 'blade' | 'axe' | 'staff' | 'arrow' | 'harpy' | 'velociraptor' | 'trex' | 'tentacle' | 'naga' | 'kobold' | 'murloc' | 'tideseer' | 'nagacaster' | 'rockcaller' | 'quilboar' | 'earthcaller' | 'harpycaster' | 'drakonid' | 'drakonidcaster' | 'ironguard' | 'firebinder' | 'centaur' | 'centaurcaster' | 'centaurbrute' | 'wyrm' | 'gnoll' | 'gnollmystic' | 'gnollbrute' | 'gnome' | 'sparkwright' | 'radguard' | 'ghoul' | 'orccaster' | 'goblincaster' | 'hobgoblin' | 'grell' | 'goblinsapper' | 'outlandraptor' | 'undeadeagle' | 'caribou' | 'voidterror' | TrollKey;
const KEYS: ModelKey[] = [...COMP.map(k => `comp_${k}` as const), 'zp_gazlowe', 'zp_revilgaz', 'zp_noggenfogger', 'zp_fuselage', 'zp_ricket', 'zp_umi', 'zp_willix', 'zp_kernobee', 'zp_weegli', 'zp_bijou', 'zp_knot', 'zp_blastwrench', 'zp_olum', 'zp_kanai', 'zp_okuno', 'zp_taelan', 'zp_herod', 'zp_vishas', 'zp_renault', 'zp_sally', 'zp_ythyar', 'zp_lakka', 'zp_goran', 'zp_ironbark', 'zp_nagmara', 'zp_remulos', 'zp_haramad', 'zp_akama', 'zp_mrglmrgl', 'zp_orfus', 'zp_kumisha', 'zp_pamela', 'zp_loklira', 'zp_thorim', 'zp_freya', 'zp_onu', 'saberworg', 'northghoul', 'sandworm', 'felimp', 'marshbasilisk', 'swarmer', 'firefly', 'direfurbolg', 'taunka', 'dragonguard', 'skelguard', 'bonesoldier_a', 'bonesoldier_b', 'bonesoldier_c', 'bonesoldier_d', 'nebear', 'tabear', 'necat', 'tacat', 'cursedpaladin', 'cursedpaladin_ghost', 'cursedjusticar', 'cursedjusticar_ghost', 'condemnedmonk', 'condemnedmonk_ghost', 'condemnedcleric', 'condemnedcleric_ghost', 'condemnedacolyte', 'condemnedacolyte_ghost', 'writhingmage', 'writhingmage_ghost', 'spore', 'flamespitter', 'runegiant', 'logrosh', 'gorgonoch', 'mojo', 'cyclok', 'lordmagus', 'marus', 'vigdis', 'jorfus', 'mastrogonde', 'eva', 'morgaine', 'slaveworker', 'shade', 'collapsingvoid', 'elementalslave', 'airspirit', 'wavethrasher', 'caverncrawler', 'fleshfiend', 'sentrybot', 'defendotank', 'collectatron', 'harvestcollector', 'emaciatedcalf', 'fjordcrow', 'skytalon', 'mamtothblood', 'quetzscion', 'mechalaborer', 'unboundseer', 'cragstalker', 'dreghooddrudge', 'tuuremhunter', 'shocktrooper', 'shadowsworn', 'reanimatedminer', 'falconer', 'apothecary', 'technician', 'dalaranworker', 'surveyor', 'deserter', 'tirisfalfarmer', 'unyieldingfootman', 'scourgedfootman', 'nagrandspirit', 'felcorrupter', 'wyrmculthewer', 'kirinvar', 'deckhand', 'forgottenpeasant', 'cursedmarine', 'servitor', 'guardsman', 'tormentedofficer', 'spectralcoat', 'spectralgent', 'ghostlycharcoal', 'ghostlyorange', 'residentspiky', 'residentlong', 'servitress', 'spectralblouse', 'spectralblond', 'ghostlyblack', 'ghostlyindigo', 'residentauburn', 'residentdark', 'torturedsentinel', 'centaurraider', 'centaurmarauder', 'cursedsailor', 'corpseman', 'corpseman_ghost', 'corpsewoman', 'corpsewoman_ghost', 'marauderman', 'marauderman_ghost', 'marauderwoman', 'marauderwoman_ghost', 'torturedruid', 'torturedruid_ghost', 'skelmage_cursed', 'leprousservant', 'darnassianscout', 'enslavedservant', 'convertedelf', 'convertedtroll', 'servantdrakuru', 'bearcub', 'princekeleseth', 'princetaldaram', 'anomalus', 'drakos', 'corruptor', 'hadronox', 'trollgore', 'novos', 'kingdred', 'erekem', 'ichoron', 'zuramat', 'maidengrief', 'ionar', 'meathook', 'ick', 'salramm', 'varos', 'nadox', 'krystallus', 'eck', 'drakkaricolossus', 'dalronn', 'kolurg', 'stoutbeard', 'telestra', 'urom', 'jedoga', 'moorabi', 'eadric', 'paletress', 'alerius', 'ambrose', 'colosos', 'jaelyne', 'lana', 'mokra', 'eressea', 'runok', 'zultore', 'visceri', 'bronjahm', 'krick', 'falric', 'skadi', 'skarvald', 'bjarngrim', 'svala', 'epoch', 'sladran', 'xevozz', 'volkhan', 'garfrost', 'krikthir', 'amanitar', 'ormorok', 'gortok', 'moragg', 'lavanthor', 'rippa', 'oleary', 'behemoth', 'sludge', 'meshlok', 'verek', 'fulgorge', 'nuramoc', 'lochcroc', 'emissary', 'brogaz', 'margrom', 'skarr', 'jerrikar', 'okrek', 'firebird', 'kraator', 'gargolmar', 'nethekurse', 'porung', 'vorpil', 'sepethrea', 'sarannis', 'freywinn', 'lieutenantdrake', 'skarloc', 'selin', 'omrogg', 'blackheart', 'mennu', 'muselek', 'steamrigger', 'capacitus', 'omor', 'hellmaw', 'themaker', 'gyrokill', 'ironhand', 'broggok', 'shirrak', 'rokmar', 'hungarfen', 'ghazan', 'thespia', 'pandemonius', 'zereketh', 'vexallus', 'tavarok', 'yor', 'syth', 'thorngrin', 'laj', 'dalliah', 'delrissa', 'soccothrates', 'deja', 'temporus', 'anzu', 'moonkin_nightelf', 'moonkin_tauren', 'treant_life', 'wushoolay', 'mekthorg', 'wrathguard', 'voidlord', 'lorthander', 'jurim', 'observer', 'syreian', 'drakkarigolem', 'penguin', 'macaw', 'gyrocopter', 'zalaphil', 'spellscribe', 'veyzhak', 'zekkis', 'azshir', 'bruegal', 'darkironambassador', 'deathsworn', 'dustwraith', 'forresten', 'minerjohnson', 'tsuzee', 'lethtendris', 'illyanna', 'kalendris', 'jandice', 'marduk', 'malicia', 'krastinov', 'alexei', 'illucia', 'willey', 'malor', 'galford', 'maleki', 'immolthar', 'mustang', 'mammothcalf', 'frenzy', 'shark', 'eel', 'seal', 'beholder', 'crazedtuskarr', 'tuskarr', 'gerstahn', 'grebmar', 'gorosh', 'loregrain', 'stilgiss', 'fineous', 'angerforge', 'argelmach', 'hurley', 'ribbly', 'plugger', 'doomrel', 'voshgajin', 'voone', 'zigris', 'goraluk', 'rend', 'vishas', 'loksey', 'fairbanks', 'mograine', 'galgann', 'antusul', 'theka', 'zumrah', 'nekrum', 'sezzziz', 'velratha', 'jammalan', 'ironaya', 'celebras', 'hakkaravatar', 'jergosh', 'anacondra', 'cobrahn', 'pythas', 'serpentis', 'smite', 'silverlaine', 'springvale', 'lorgusjett', 'kelris', 'targorr', 'deepfury', 'dextren', 'greenskin', 'jargba', 'ramtusk', 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletmedic', 'scarletminer', 'scarletpeasant', 'scarletcaptain', 'havenhorse', 'valroth', 'scourgegryphon', 'srisstiz', 'lynx_springpaw', 'murloc_grimscale', 'murloc_zombified', 'murloc_siltfin', 'murloc_blacksilt', 'tiger_nightstalker', 'stag_moongraze', 'ravager_specimen', 'ravager_bloodmyst', 'whelp_veridian', 'naga_wrathscale', 'nagacaster_wrathscale', 'naga_bloodcursed', 'nagacaster_bloodcursed', 'treant_tender', 'treant_corrupted', 'owlbeast_irradiated', 'moth_vale', 'bear_grizzled', 'bat_mist', 'turtle_snapper', 'manawyrm_serpent', 'arcaneguard_patroller', 'arcaneguard_reaver', 'gnoll_blackpaw', 'satyr_nazzivus', 'waterelemental_fouled', 'foresttrollaxe_amani', 'foresttroll_shadowpine', 'foresttrollhexer_shadowpine', 'furbolg_bristlelimb', 'furbolgshaman_bristlelimb', 'strider_timber', 'dragonhawk_crazed', 'wretched_thirsting', 'tideseer_siltfin', 'tideseer_blacksilt', 'tideseer_grimscale', 'zulmarosh', 'darkhan', 'sironas', 'baby_cub', 'baby_corepup', 'baby_hatchling', 'baby_bananas', 'baby_oozeling', 'baby_frosty', 'guardhuman', 'bowhuman', 'guarddwarf', 'gundwarf', 'guardgnome', 'magegnome', 'guardhighelf', 'bowhighelf', 'guardorc', 'shamanorc', 'guardtauren', 'shamantauren', 'guarddeathless', 'marrowgar', 'deathwhisper', 'overlord', 'saurfang', 'festergut', 'putricide', 'valanar', 'lanathel', 'sindragosa', 'lichking', 'thedamned', 'throneservant', 'cultzealot', 'cultadherent', 'plaguegnome', 'pusthorror', 'bloodknight', 'darkmage', 'tactician', 'bonewhelp', 'snobold', 'champwarrior', 'champwarlock', 'champpaladin', 'champrogue', 'champpriest', 'gormok', 'icehowl', 'jaraxxus', 'gorgrim', 'fjola', 'eydis', 'leviathan', 'razorscale', 'xt', 'kologarn', 'auriaya', 'hodir', 'thorim', 'freya', 'mimiron', 'vezax', 'algalon', 'yoggsaron', 'titankeeper', 'compactbot', 'mechagnome', 'arachnobot', 'bomberbot', 'crushtentacle', 'constellation', 'leafent', 'sartharion', 'flamewatcher', 'stormwatcher', 'icewatcher', 'stonewatcher', 'baltharus', 'halion', 'nexuslord', 'eternityscion', 'powerspark', 'malygos', 'akilzon', 'nalorakk', 'janalai', 'halazzi', 'malacrass', 'zuljin', 'kalecgos', 'sathrovarr', 'brutallus', 'alythess', 'muru', 'entropius', 'kiljaeden', 'lynx', 'warbear', 'najentus', 'supremus', 'akama', 'teron', 'gurtogg', 'reliquary', 'gathios', 'zerevor', 'malande', 'veras', 'illidan', 'dragonturtle', 'lurkerbelow', 'leotheras', 'karathress', 'vashj', 'alar', 'solarian', 'thaladred', 'sanguinar', 'capernian', 'telonicus', 'kazrogal', 'archimonde', 'phantomman', 'julianne', 'strawman', 'tinhead', 'roarlion', 'attumenn', 'moroess', 'maidenvirtue', 'oldcrone', 'romullo', 'shadearan', 'illhooff', 'blackhande', 'malchezzar', 'maulgarr', 'magtheridonn', 'spectralcharger', 'arcaneguard', 'homunculus', 'fleshbeast', 'hellwarder', 'hellchanneler', 'faerlinna', 'maexna', 'nothh', 'heigann', 'razuvius', 'korthaz', 'blaumeuxx', 'zelliek', 'rivendair', 'patchwerck', 'grobulus', 'glutt', 'feugenn', 'thadius', 'kelthuzadd', 'naxcult', 'necroknight', 'naxxcaptain', 'bonyconstruct', 'unholyaxe', 'cavalier', 'arlokk', 'mandokirr', 'jindoo', 'hakkarr', 'kurinnax', 'buruu', 'ayamis', 'veknilosh', 'veklorr', 'ourro', 'cthunn', 'witheredmistress', 'qirajiwarrior', 'swarmguard', 'mindslayer', 'obsidian', 'eyetentacle', 'clawtentacle', 'magmadarr', 'ragnarros', 'vaelastrass', 'chromaggos', 'nefarion', 'onyxea', 'flamewaker', 'moltengiant', 'slaglord', 'talonguard', 'talonwing', 'ruinsdweller', 'ingvar', 'ymiron', 'keristrasza', 'eregos', 'anubarak', 'tharonja', 'cyanigosa', 'galdarah', 'sjonnir', 'loken', 'malganis', 'trialknight', 'devourer', 'tyrannus', 'marwyn', 'ymirjar', 'ymirjarseer', 'ironvrykul', 'runeconstruct', 'irongiant', 'crusher', 'faceless', 'diretroll', 'fleshgiant', 'argent', 'argentpriest', 'soulreaper', 'centrifuge', 'vazruden', 'kelidan', 'kargath', 'kalithresh', 'shaffar', 'maladaar', 'ikiss', 'murmur', 'pathaleon', 'warpsplinter', 'skyriss', 'kaelthas', 'auchenai', 'auchenaipriest', 'wretched', 'durnholde', 'shivarra', 'doomguard', 'tempestgolem', 'bogstrok', 'boglurker', 'fenray', 'underbat', 'frayer', 'proteanhorror', 'deathwatcher', 'warhound', 'irondwarf', 'ironrunner', 'drakkari', 'drakkarioracle', 'jormungar', 'frostgiant', 'frostwyrm', 'stormrevenant', 'stonerevenant', 'flamerevenant', 'waterrevenant', 'deathknight', 'ram', 'corehound', 'silithidcolossus', 'manawyrm', 'anubisath', 'eredar', 'rarebeetle', 'rarebonespider', 'rarecarvedone', 'rareclockrabbit', 'rareclocksquirrel', 'rareeagle', 'rarefelsteed', 'rarefox', 'raremastiff', 'raremonkey', 'rarerammachine', 'rareshalespider', 'tarantula', 'rarewarboar', 'dragonhawk', 'felreaver', 'doomwalker', 'durn', 'grulloc', 'felorc', 'felorccaster', 'bloodelf', 'bloodelfcaster', 'demonhunter', 'arakkoa', 'arakkoamage', 'ethereal', 'etherealcaster', 'broken', 'brokenseer', 'ganarg', 'moarg', 'terrorfiend', 'voidwraith', 'rockflayer', 'fungalgiant', 'colossus', 'ravager', 'helboar', 'clefthoof', 'talbuk', 'elekk', 'windroc', 'warpstalker', 'netherray', 'netherdrake', 'sporebat', 'marshstrider', 'moth', 'magnataur', 'nerubian', 'geist', 'valkyr', 'wolvar', 'gorloc', 'protodrake', 'vrykul', 'vrykulmaiden', 'vrykulseer', 'vargul', 'kvaldir', 'mammoth', 'rhino', 'shoveltusk', 'crystalbark', 'perobas', 'thelzan', 'ursoc', 'drakuru', 'krush', 'timelost', 'blackknight', 'vyragosa', 'archavon', 'omen', 'akumei', 'archaedus', 'theradris', 'rivendere', 'araj', 'amnennar', 'kazzek', 'azrethok', 'thermaplugg', 'hexx', 'taragamon', 'helculer', 'thalnus', 'ukorz', 'charlgah', 'thaurisson', 'tortheldrim', 'gathilzog', 'nekrosk', 'kromzer', 'mugthul', 'gordokk', 'thredd', 'caliph', 'nathanos', 'doane', 'whitemane', 'gandling', 'vancleeve', 'herod', 'arugal', 'drakkisath', 'zhevra', 'borer', 'bogbeast_magicbound', 'borer_red', 'borer_teal', 'borer_green', 'lasher', 'lasher_green', 'lasher_gold', 'duskzealot', 'duskdoomsayer', 'wyvern', 'gnometank', 'gnomestrider', 'gnomebot', 'giraffe', 'firehound', 'arcaneelemental', 'lostone', 'earthen', 'seagiant', 'scarab', 'scarab_spire', 'threshadon', 'threshadon_murk', 'threshadon_green', 'wargolem', 'wargolem_iron', 'wargolem_stone', 'wargolem_black', 'dragonspawn', 'wyrmkin', 'scalebane', 'dragonspawn_red', 'dragonspawn_blue', 'dragonspawn_black', 'wyrmkin_red', 'wyrmkin_blue', 'wyrmkin_black', 'scalebane_red', 'scalebane_blue', 'scalebane_black', 'hogger', 'sailback', 'crusader', 'inquisitor', 'buccaneer', 'magus', 'bogbeast', 'tarbeast', 'cryptfiend', 'mossflayer', 'plaguehound', 'trogg', 'troggcaster', 'dreadlord', 'grub', 'abomination', 'abomspewer', 'imp', 'infernal', 'imp', 'voidwalker', 'gargoyle', 'tarbeast', 'felguard', 'pactwarlock', 'pactenforcer', 'hyena', 'succubus', 'lioness', 'apparition', 'chimaera', 'treant', 'treantcaster', 'faerie', 'shredder', 'banshee', 'pterrordax', 'owl', 'chimaera', 'kodo', 'thunderlizard', 'serpent', 'lion', 'chimaera', 'silithid', 'silithidreaver', 'silithidwasp', 'dryad', 'harvestgolem', 'harvestwatcher', 'moonkin', 'moonkincaster', 'makrura', 'makrurabrute', 'gryphon', 'windserpent', 'crab', 'crocolisk', 'vulture', 'bear', 'tiger', 'hippogryph', 'worg', 'felhound', 'worgen', 'worgencaster', 'satyr', 'satyrcaster', 'satyrrogue', 'furbolg', 'furbolgshaman', 'gravewarden', 'plaguebrewer', 'necromancer', 'deathstalker', 'tauren', 'taurencaster', 'nightelf', 'nightelfdruid', 'whelp', 'drake', 'golemling', 'golem', 'airelemental', 'waterelemental', 'rockelemental', 'giant', 'boar', 'strider', 'orc', 'stag', 'raptor', 'ooze', 'knight', 'rogue', 'mage', 'goblin', 'wolf', 'rat', 'spider', 'spiderlurker', 'snake', 'frog', 'zombie', 'woodbandit', 'banditmage', 'ogre', 'ogremage', 'bat', 'yeti', 'minion', 'brute', 'skelmage', 'blade', 'axe', 'staff', 'arrow', 'harpy', 'trex', 'tentacle', 'naga', 'kobold', 'murloc', 'tideseer', 'nagacaster', 'rockcaller', 'quilboar', 'earthcaller', 'harpycaster', 'drakonid', 'drakonidcaster', 'ironguard', 'firebinder', 'centaur', 'centaurcaster', 'centaurbrute', 'wyrm', 'gnoll', 'gnollmystic', 'gnollbrute', 'gnome', 'sparkwright', 'radguard', 'ghoul', 'orccaster', 'troll', 'trollaxe', 'trollhexer', 'goblincaster', 'hobgoblin', 'scorpid', 'basilisk', 'turtle', 'gorilla', 'silverback', 'grell', 'goblinsapper', 'outlandraptor', 'undeadeagle', 'caribou', 'voidterror'];
/** The heroes of the other races: each class's model rebuilt as that race (scripts/blender/race.py), loaded only for
 *  the character being played (loadModels' `extra`). */
type HeroOwn = 'knight' | 'rogue' | 'mage' | `${'knight' | 'rogue' | 'mage'}_${Exclude<RaceId, 'human'>}`;
type HeroKey = HeroOwn | `${HeroOwn}_${'f' | 'm'}`; // (_f: a woman on the Knight's body; _m: a man on the Rogue's or the Mage's)
/** Height in metres each model is scaled to. */
const HEIGHT: Partial<Record<ModelKey, number>> = {
  zp_gazlowe: 1.5, zp_revilgaz: 1.5, zp_noggenfogger: 1.5, zp_fuselage: 1.5, zp_ricket: 1.5, zp_umi: 1.5, zp_willix: 1.5, zp_kernobee: 1.5, zp_weegli: 1.5, zp_bijou: 1.5, zp_knot: 1.5, zp_blastwrench: 1.5, zp_olum: 2.37, zp_kanai: 2.37, zp_okuno: 2.37, zp_taelan: 1.25, zp_herod: 1.25, zp_vishas: 1.25, zp_renault: 1.25, zp_sally: 1.25, zp_ythyar: 2.4, zp_lakka: 2.36, zp_goran: 1.75, zp_ironbark: 4.2, zp_nagmara: 2.6, zp_awbee: 1.5, zp_remulos: 3.5, zp_haramad: 2.4, zp_akama: 2.37, zp_mrglmrgl: 1.8, zp_orfus: 2.5, zp_kumisha: 2.4, zp_pamela: 1.25, zp_loklira: 2.7, zp_thorim: 6.6, zp_freya: 5.6, zp_onu: 4.2, zp_ameer: 2.4, zp_kilix: 2.9, zp_jokkum: 5.4, zp_hydraxis: 2.5, zp_ysera: 7.2, zp_nozdormu: 3.9, zp_anachronos: 3.9,
  grell: 1.3, goblinsapper: 1.6, outlandraptor: 2.3, undeadeagle: 2.1, caribou: 2.7, voidterror: 2.6, saberworg: 1.9, northghoul: 1.9, sandworm: 3.0, felimp: 1.15, marshbasilisk: 1.45, swarmer: 1.15, firefly: 1.7, direfurbolg: 3.0, taunka: 2.6, dragonguard: 2.9, skelguard: 2.2, bonesoldier_a: 2.1, bonesoldier_b: 2.1, bonesoldier_c: 2.15, bonesoldier_d: 2.05, // (2026-12-31: bodies of their own, scripts/campcoats/bodies.txt)
  shade: 2.5, collapsingvoid: 3.4, elementalslave: 2.7, airspirit: 3.9, wavethrasher: 4.2, caverncrawler: 1.3, fleshfiend: 2.2, sentrybot: 2.0, defendotank: 2.6, collectatron: 2.8, harvestcollector: 2.7, emaciatedcalf: 2.2, fjordcrow: 1.6, skytalon: 2.6, mamtothblood: 1.8, quetzscion: 4, mechalaborer: 1.25, unboundseer: 2.4, cragstalker: 1.4, dreghooddrudge: 2.1, tuuremhunter: 2.1, shocktrooper: 4.2, shadowsworn: 4.2, reanimatedminer: 1.9, // (the camps' beasts and demons, campbeasts.py)
  runeconstruct_sholazar: 3.6, shivarra_whisperer: 4.6, waterelemental_enraged: 3.4, helboar_blasted: 2.4, elekk_demolisher: 4.6, stormrevenant_altar: 4, valkyr_nascent: 3.9, bonewhelp_frostbrood: 1.7, geist_creeper: 1.7, voidwalker_enslaved: 2.5, threshadon_deep: 3.6, zombie_husk: 1.95, tuskarr_indule: 2.5, kirinvar_ghost: 1.97, convertedtroll_ghost: 2.38, nagrandspirit_ghost: 1.82, forgottenpeasant_ghost: 1.97, cursedmarine_ghost: 2.5, servitor_ghost: 1.93, guardsman_ghost: 1.93, tormentedofficer_ghost: 1.93, spectralcoat_ghost: 1.93, spectralgent_ghost: 1.93, ghostlycharcoal_ghost: 1.93, ghostlyorange_ghost: 1.93, residentspiky_ghost: 1.93, residentlong_ghost: 1.93, servitress_ghost: 1.93, spectralblouse_ghost: 1.93, spectralblond_ghost: 1.93, ghostlyblack_ghost: 1.93, ghostlyindigo_ghost: 1.93, residentauburn_ghost: 1.93, residentdark_ghost: 1.93, torturedsentinel_ghost: 2.1, centaurraider_ghost: 2.95, centaurmarauder_ghost: 2.95, apparition_violet: 2.5, // (the camps' own coats)
  slaveworker: 1.8, falconer: 2.06, apothecary: 2.41, technician: 1.81, dalaranworker: 1.93, surveyor: 1.99, deserter: 1.97, tirisfalfarmer: 1.93, unyieldingfootman: 1.91, scourgedfootman: 1.81, nagrandspirit: 1.82, felcorrupter: 1.98, wyrmculthewer: 1.93, kirinvar: 1.97, deckhand: 1.97, forgottenpeasant: 1.97, cursedmarine: 2.5, servitor: 1.93, guardsman: 1.93, tormentedofficer: 1.93, spectralcoat: 1.93, spectralgent: 1.93, ghostlycharcoal: 1.93, ghostlyorange: 1.93, residentspiky: 1.93, residentlong: 1.93, servitress: 1.93, spectralblouse: 1.93, spectralblond: 1.93, ghostlyblack: 1.93, ghostlyindigo: 1.93, residentauburn: 1.93, residentdark: 1.93, torturedsentinel: 2.1, centaurraider: 2.95, centaurmarauder: 2.95, cursedsailor: 1.85, cursedpaladin: 1.93, cursedpaladin_ghost: 1.93, cursedjusticar: 1.93, cursedjusticar_ghost: 1.93, condemnedmonk: 1.93, condemnedmonk_ghost: 1.93, condemnedcleric: 1.93, condemnedcleric_ghost: 1.93, condemnedacolyte: 1.93, condemnedacolyte_ghost: 1.93, writhingmage: 1.93, writhingmage_ghost: 1.93, corpseman: 1.93, corpseman_ghost: 1.93, corpsewoman: 1.93, corpsewoman_ghost: 1.93, marauderman: 1.85, marauderman_ghost: 1.85, marauderwoman: 1.85, marauderwoman_ghost: 1.85, torturedruid: 2.1, torturedruid_ghost: 2.1, leprousservant: 1.28, darnassianscout: 2.26, enslavedservant: 1.83, convertedelf: 2.48, convertedtroll: 2.38, servantdrakuru: 1.85, // (the small camps' own people, campfolk.py)
  princekeleseth: 3.6, princetaldaram: 3.6, anomalus: 4.1, drakos: 5.1, corruptor: 5.1, hadronox: 2.9, trollgore: 4.7, novos: 3.4, kingdred: 7.2, erekem: 3.1, ichoron: 3.8, zuramat: 3.9, maidengrief: 5.1, ionar: 3.8, meathook: 4.6, ick: 5.4, salramm: 2.75, varos: 3.9, nadox: 3.9, krystallus: 5.0, eck: 3.4, drakkaricolossus: 4.4,
  dalronn: 3.1, kolurg: 3.2, stoutbeard: 2.1, telestra: 2.75, urom: 2.75, jedoga: 3.05, moorabi: 3.1, eadric: 2.6, paletress: 2.65, alerius: 2.6, ambrose: 1.95, colosos: 3.0, jaelyne: 2.75, lana: 2.0, mokra: 3.2, eressea: 2.75, runok: 3.6, zultore: 3.05, visceri: 2.55, bronjahm: 2.75, krick: 1.95, falric: 3.2,
  skadi: 3.75, skarvald: 3.7, bjarngrim: 4.2, svala: 5.0, epoch: 3.9, sladran: 3.7, xevozz: 3.2, volkhan: 5.6, garfrost: 6.6, krikthir: 3.9, amanitar: 5.8, ormorok: 5.0, gortok: 6.8, moragg: 4.5, lavanthor: 3.1,
  rippa: 2.1, logrosh: 3.48, gorgonoch: 3.4, mojo: 3.4, cyclok: 3.4, lordmagus: 3.4, marus: 2.4, vigdis: 2.8, jorfus: 3.9, mastrogonde: 1.92, eva: 1.93, morgaine: 1.95, oleary: 2.9, behemoth: 3.44, sludge: 2.4, meshlok: 2.4, verek: 1.54, fulgorge: 3.9, nuramoc: 2.6, lochcroc: 1.1, emissary: 2.9, brogaz: 3.4, margrom: 3.4, skarr: 3.95, jerrikar: 2.8, okrek: 2.65, firebird: 2.0, kraator: 4.43,
  gargolmar: 3.3, nethekurse: 3.3, porung: 3.2, vorpil: 3.3, sepethrea: 2.7, sarannis: 2.6, freywinn: 2.8, lieutenantdrake: 2.6, skarloc: 2.6, selin: 2.75, omrogg: 4.3, blackheart: 4.3, mennu: 2.7, muselek: 2.7, steamrigger: 3.2, capacitus: 3.2, omor: 5.4, hellmaw: 5.4, themaker: 4.8, gyrokill: 4.8, ironhand: 4.8, broggok: 4.5, shirrak: 4.5, rokmar: 2.7, hungarfen: 6, ghazan: 5.4, thespia: 3.8, pandemonius: 4.8, zereketh: 4.2, vexallus: 4.1, tavarok: 5.3, yor: 4.6, syth: 3.1, thorngrin: 3.7, laj: 3.2, dalliah: 5.7, delrissa: 4.6, soccothrates: 4.25, deja: 3.9, temporus: 5.6, anzu: 3.3, // (Outland's dungeons' other bosses)
  mekthorg: 1.95, wrathguard: 3.2, voidlord: 3.6, lorthander: 2.15, jurim: 2.6, observer: 2.6, syreian: 2.07, crazedtuskarr: 2.5, drakkarigolem: 3.3, penguin: 1.7, macaw: 2.1, gyrocopter: 2.6, zalaphil: 1.94, spellscribe: 1.81, veyzhak: 2.41, zekkis: 2.45, azshir: 1.97, bruegal: 1.53, darkironambassador: 1.62, deathsworn: 1.94, dustwraith: 2.15, forresten: 1.97, minerjohnson: 1.9, tsuzee: 2.12, // (the rares' own bodies)
  lethtendris: 2.6, illyanna: 2.6, kalendris: 2.75, jandice: 2.5, marduk: 2.7, malicia: 2.6, krastinov: 2.53, alexei: 2.53, illucia: 2.5, willey: 2.53, malor: 2.53, galford: 2.53, maleki: 2.6, immolthar: 4.6,
  zevrim: 3.73, hydrospawn: 3.33, tendris: 4.2, moldar: 4.5, fengus: 4.5, slipkik: 4.5, kromcrush: 4.8, kreeg: 4.5, chorush: 4.5, kirtonos: 3.8, rattlegore: 3.6, vectus: 2.75, rasfrostwhisper: 3.36, polkelt: 3.13, ravenian: 3.8, barthilas: 3.8, unforgiven: 3.33, timmy: 2.46, anastari: 3.33, nerubenkan: 3.1, ramstein: 4.2,
  gerstahn: 2.5, grebmar: 2.25, gorosh: 2.6, loregrain: 3.1, stilgiss: 2.2, fineous: 2.13, angerforge: 2.25, argelmach: 2.13, hurley: 2.13, ribbly: 2.0, plugger: 2.1, doomrel: 2.13, voshgajin: 2.7, voone: 2.9, zigris: 2.6, goraluk: 2.6, rend: 2.7,
  solakar: 4.2, roccor: 3.6, eviscerator: 3.2, okthor: 4.5, anubshiah: 3.1, hedrum: 1.75, smolderweb: 1.7, incendius: 3.1, emberseer: 3.1, baelgar: 5.4, magmus: 5.4, phalanx: 4.3, flamelash: 3.9, omokk: 4.5, urok: 4.5, halycon: 2.2, gizrul: 2.2, gyth: 5.3, thebeast: 4.4, grizzle: 4.8,
  tutenkash: 3.1, mordresh: 2.54, glutton: 4.2, revelosh: 2.39, grimlok: 2.39, stonekeeper: 4.3, gahzrilla: 5.2, noxxion: 3.33, razorlash: 3.2, vyletongue: 3.72, landslide: 6.4, gizlock: 2.0, rotgrip: 1.06, atalalarion: 4.8, dreamscythe: 5.3, weaver: 5.3, morphaz: 5.3, hazzas: 5.3, vishas: 2.53, loksey: 2.53, fairbanks: 2.75, mograine: 2.6, galgann: 2.13, antusul: 2.86, theka: 2.86, zumrah: 3.1, nekrum: 2.86, sezzziz: 2.86, velratha: 2.63, jammalan: 2.86, ironaya: 3.6, celebras: 3.5, hakkaravatar: 4.4,
  oggleflint: 2.39, bazzalan: 3.72, skum: 4.6, verdan: 3.19, rhahkzor: 4.52, sneed: 2.0, gilnid: 2.0, cookie: 2.39, rethilgore: 3.19, odo: 3.19, fenrus: 1.53, ghamoora: 2.5, sarevess: 3.86, gelihast: 2.39, serrakis: 4.79, hamhock: 4.52, techbot: 3.86, pummeler: 3.86, electrocutioner: 3.46, grubbis: 2.39, fallout: 3.33, roogug: 3.46, aggem: 3.26, agathelos: 1.6, razorclaw: 3.19, nandos: 3.19, kresh: 2.5, sneedshredder: 3.19, jergosh: 2.66, anacondra: 2.63, cobrahn: 2.63, pythas: 2.66, serpentis: 2.7, smite: 3.05, silverlaine: 2.55, springvale: 2.6, lorgusjett: 2.6, kelris: 2.7, targorr: 2.7, deepfury: 2.15, dextren: 2.5, greenskin: 2.0, jargba: 3.9, ramtusk: 3.9, // (the old world's smaller dungeons' other bosses)
  guardhuman: 2.05, bowhuman: 1.92, guarddwarf: 1.66, gundwarf: 1.62, guardgnome: 1.4, magegnome: 1.42, guardhighelf: 1.98, bowhighelf: 1.98, guardorc: 2.0, shamanorc: 2.12, guardtauren: 2.4, shamantauren: 2.4, guarddeathless: 1.95, // (the garrisons')
  rarefox: 1.25, raremastiff: 1.35, tarantula: 1.5, rareshalespider: 1.45, rarebonespider: 1.6, rarebeetle: 1.05, rareeagle: 2.0, rarewarboar: 1.35, rarefelsteed: 2.4, raremonkey: 1.15, rarecarvedone: 2.2, rarerammachine: 2.3, rareclocksquirrel: 1.5, rareclockrabbit: 1.3, corehound: 2.3, silithidcolossus: 3.0, manawyrm: 2.9, anubisath: 5.6, eredar: 3.6,
  rareogre: 3.95, rareogrelord: 3.95, rareogresage: 3.4, rareyetiram: 3.2, rarevrykulqueen: 2.7, raregoblinminer: 1.55, raregoblincaptain: 1.55, rarehyena: 1.65, // (bodies only a rare elite has)
  crystalbark: 4.6, perobas: 3.0, thelzan: 3.5, ursoc: 2.9, drakuru: 2.87, krush: 7, timelost: 5.6, blackknight: 3.69, vyragosa: 5, archavon: 7, // (Northrend's guardians)
  lurker_lime: 1.4, lurker_grey: 1.4, lurker_orange: 1.3, lurker_red: 1, spider_pale: 1.35, spider_amber: 0.95, spider_green: 1.15, spider_glass: 1.4, spider_ember: 2, tarantula_orange: 1.0, tarantula_lava: 1.8,
  eagle_imperial: 2.0, eagle_goretalon: 2.0, eagle_oiled: 2.0, warboar: 1.35, manawyrm_arcane: 2.9, manawyrm_phase: 2.9,
  windroc_kaliri: 2.3, bogstrok_red: 2.0, tempestgolem_orange: 4, tempestgolem_green: 4.6, deathwatcher_violet: 3.4, deathwatcher_tan: 3.4, frayer_white: 2.1, frayer_gold: 2.1, proteanhorror_black: 2.0, kobold_snow: 1.45, talbuk_tan: 3.2, ravager_dark: 2.3, warpstalker_red: 1.45, bloodelf_green: 2.16, bloodelfcaster_green: 1.98, netherdrake_black: 3.2,
  vazruden: 5.8, kelidan: 2.67, kargath: 3.25, quagmirran: 6, blackstalker: 5.6, kalithresh: 3.67, shaffar: 3.20, maladaar: 3.03, ikiss: 3.73, murmur: 7.4, epochhunter: 5.8, aeonus: 7.7, pathaleon: 2.80, warpsplinter: 5.8, skyriss: 4.2, kaelthas: 3.52, // (Outland's dungeons')
  ingvar: 3.72, ymiron: 4.16, keristrasza: 7.2, eregos: 7.4, anubarak: 4.8, volazj: 4.8, tharonja: 4.8, cyanigosa: 7.2, galdarah: 3.01, sjonnir: 2.26, loken: 6.0, malganis: 6, trialknight: 3.69, devourer: 4.8, tyrannus: 4.61, marwyn: 3.23, // (Northrend's dungeons')
  fleshgiant_blistered: 3.7, abomination_glutton: 3.0, geist_suppresser: 2.2, skelmage_blazing: 2.43, moonkin_nightelf: 3.1, moonkin_tauren: 2.6, treant_life: 3.4, // (the raids' fights' own coats: encounters.ts)
  frayer_crystal: 1.9, treant_crystal: 4.6, fungalgiant_cave: 3.7, rockelemental_slag: 2.7, drake_azure: 4.6, // (Northrend's dungeons' coats)
  lucifronn: 4.0, magmadarr: 4.4, gehennash: 4.0, gharr: 4.6, geddonn: 4.4, shazrah: 4.0, sulfuronn: 4.2, golemmag: 5.4, executis: 4.4, ragnarros: 7.6, razorgorr: 5.2, vaelastrass: 8.1, lashlayar: 5.2, firemawe: 5.0, ebonrocc: 5.0, flamegorr: 5.0, chromaggos: 4.6, nefarion: 9.0, valithria: 7.2, onyxea: 8.8, // (the old world's raids')
  venoxis: 2.84, jeklikk: 4.6, marlii: 2.84, thekall: 2.84, arlokk: 2.73, mandokirr: 4.59, grilek: 4.6, hazzarah: 2.84, renatakki: 2.87, wushoolay: 3.3, gahzranka: 5.2, jindoo: 4.02, hakkarr: 7.4, kurinnax: 3.0, rajax: 4.4, moamm: 6.2, buruu: 3.6, ayamis: 3.6, ossiriann: 6.7, skeramm: 4.4, kryy: 3.7, yaujj: 3.7, vemm: 3.8, sarturra: 4.2, fankris: 3.2, viscidius: 4.2, huhurann: 3.8, veknilosh: 4.8, veklorr: 4.8, ourro: 5.6, cthunn: 7.0, // (the old world's raids')
  anubrekhan: 5.0, faerlinna: 2.67, maexna: 5.4, nothh: 2.55, heigann: 3.20, lothebb: 5.6, razuvius: 2.56, gothikk: 3.20, korthaz: 3.90, blaumeuxx: 4.68, zelliek: 4.75, rivendair: 5.10, patchwerck: 5.4, grobulus: 5.4, glutt: 4.6, stalag: 4.2, feugenn: 4.2, thadius: 7.0, saphiron: 6.6, kelthuzadd: 6.4, // (the old world's raids')
  hyakkis: 2.6, shadikkith: 2.9, rokadd: 2.9, attumenn: 4.66, moroess: 2.68, maidenvirtue: 5.2, bigbadwolf: 4.4, oldcrone: 3.77, romullo: 2.55, curattor: 5.6, shadearan: 3.20, illhooff: 3.49, netherspight: 6.0, blackhande: 2.69, nightbayne: 6.8, malchezzar: 5.8, kroshh: 4.0, olmm: 4.0, kigler: 4.0, blindeyes: 4.0, maulgarr: 4.8, gruull: 7.4, magtheridonn: 7.0, // (Outland's raids')
  hydross: 5.2, lurkerbelow: 7.6, leotheras: 2.80, karathress: 3.67, morogrim: 7.4, vashj: 5.6, alar: 6.4, voidreaver: 7.4, solarian: 3.12, thaladred: 3.76, sanguinar: 3.24, capernian: 2.51, telonicus: 3.32, kaelthass: 3.52, winterchill: 5.6, anetheron: 5.33, kazrogal: 6.4, azgalor: 7.6, archimonde: 7.8, // (Outland's raids')
  najentus: 3.78, supremus: 7.6, shadeakama: 3.16, teron: 2.93, gurtogg: 2.86, reliquary: 6.0, shahraz: 5.6, gathios: 3.07, zerevor: 3.73, malande: 2.82, veras: 3.06, illidan: 7.0, akama: 2.37, // (Outland's raids')
  akilzon: 4.24, nalorakk: 3.24, janalai: 3.28, halazzi: 3.14, malacrass: 3.43, zuljin: 3.54, kalecgos: 7.4, sathrovarr: 6.11, brutallus: 6.2, felmyst: 7.6, alythess: 4.0, sacrolash: 4.0, muru: 6.2, entropius: 6.0, kiljaeden: 7.6, // (Outland's raids')
  fleetdefender: 2.5, scarletinfantry: 1.9, scarletmarksman: 2.18, scarletmedic: 2.01, scarletminer: 1.9, scarletpeasant: 1.9, scarletcaptain: 3.9, havenhorse: 2.52, valroth: 3.0, // (the Scarlet Enclave's)
  scourgegryphon: 3.3, srisstiz: 3.66, zulmarosh: 3.05, darkhan: 2.9, sironas: 3.6, lynx_springpaw: 1.55, murloc_grimscale: 1.25, murloc_zombified: 1.25, murloc_siltfin: 1.25, murloc_blacksilt: 1.45, tiger_nightstalker: 1.2, stag_moongraze: 2.6, ravager_specimen: 2.3, ravager_bloodmyst: 2.3, whelp_veridian: 1.5, naga_wrathscale: 2.75, nagacaster_wrathscale: 2.9, naga_bloodcursed: 2.75, nagacaster_bloodcursed: 2.9, treant_tender: 2.5, treant_corrupted: 3.2, owlbeast_irradiated: 3.6, moth_vale: 2.2, bear_grizzled: 1.75, bat_mist: 1.75, turtle_snapper: 1.6, manawyrm_serpent: 2.9, arcaneguard_patroller: 3.8, arcaneguard_reaver: 3.8, gnoll_blackpaw: 1.8, satyr_nazzivus: 2.8, waterelemental_fouled: 2.5, foresttrollaxe_amani: 2.15, foresttroll_shadowpine: 2.15, foresttrollhexer_shadowpine: 2.34, furbolg_bristlelimb: 2.6, furbolgshaman_bristlelimb: 2.7, strider_timber: 2.6, dragonhawk_crazed: 2.3, wretched_thirsting: 1.85, tideseer_siltfin: 1.25, tideseer_blacksilt: 1.45, tideseer_grimscale: 1.25, // (the Blood Elves' and Draenei's first zones')
  tenebron: 5.6, shadron: 5.6, vesperon: 5.6, sartharion: 8.2, malygos: 8.8, flamewatcher: 6.4, stormwatcher: 6.4, icewatcher: 6.6, stonewatcher: 6.6, saviana: 5.8, baltharus: 3.75, zarithrian: 5.0, halion: 8.6, // (Northrend's raids')
  leviathan: 4.4, ignis: 6.6, razorscale: 5.0, xt: 7.0, steelbreaker: 5.6, molgeim: 3.78, brundir: 2.13, kologarn: 8.2, auriaya: 5.0, hodir: 7.4, thorim: 6.6, freya: 5.6, mimiron: 7.4, vezax: 6.4, algalon: 7.2, yoggsaron: 6.4, // (Ulduar's)
  gormok: 6.8, dreadscale: 5.6, acidmaw: 5.6, icehowl: 6.6, jaraxxus: 6.2, gorgrim: 3.04, fjola: 5.63, eydis: 5.63, anubarakk: 6.4, // (the Trial of the Crusader's)
  marrowgar: 6.8, deathwhisper: 4.6, overlord: 2.66, saurfang: 2.71, festergut: 6.0, rotface: 6.0, putricide: 2.71, valanar: 3.70, keleseth: 3.70, taldaram: 3.70, lanathel: 4.7, svalna: 5.20, sindragosa: 8.6, lichking: 3.85, // (Icecrown Citadel's)
  felreaver: 7, boglash: 5.4, terokk: 3.07, durn: 7, grulloc: 7, dimensius: 5.2, doomwalker: 7.6, // (Outland's)
  omen: 3.3, akumei: 4.9, archaedus: 4.8, theradris: 4.5, rivendere: 5.27, araj: 3.36, amnennar: 3.36, kazzek: 5.23, azrethok: 5.2, thermaplugg: 4.7, hexx: 2.68, taragamon: 5.3, helculer: 2.75, thalnus: 2.75, ukorz: 2.87, charlgah: 3.2, thaurisson: 2.19, tortheldrim: 2.91, gathilzog: 2.68, nekrosk: 2.68, kromzer: 3.56, mugthul: 5.0, gordokk: 5.1, thredd: 2.65, caliph: 2.65, nathanos: 2.73, doane: 2.45, whitemane: 3.11, gandling: 3.27, vancleeve: 2.65, herod: 2.84, arugal: 3.34, drakkisath: 5.3, dragonspawn: 3, dragonspawn_red: 3, dragonspawn_blue: 3, dragonspawn_black: 3, wyrmkin: 2.65, wyrmkin_red: 2.65, wyrmkin_blue: 2.65, wyrmkin_black: 2.65, scalebane: 3.5, scalebane_red: 3.0, scalebane_blue: 3.0, scalebane_black: 3.0, hogger: 2.9, stitches: 4.2, bangalash: 2, arugalson: 3.27, fozruk: 7, mosh: 7.2, vagash: 3.9, margol: 4.6, arikara: 4.4, arrachea: 5, brumeran: 4.1, oakenscowl: 4, besseleth: 1.27, murkdeep: 2.4, edana: 3.5, foereaper: 3.47, sooty: 2.33, maggoteye: 2.27, zaricotl: 4.13, volchan: 6.8, twinmage: 4.53, sharptalon: 4.2, zalazane: 3.11, emberstrife: 5.8, deathclasp: 2, azuregos: 6.3, banehollow: 5.9, mutanus: 2.4, eranikus: 6.3, alzzin: 3.73, balnazzar: 5.9, wyrmthalak: 4.2, somnus: 6.3, // (the guardians: a third taller than their base mob, measured to the head, so the numbers differ by hat, crest and blade; the dragons, with no ordinary dragon to go by, a third over a drake. Steve 2026-12-23)
  bear_icepaw: 2.4, ghoul_ravenclaw: 1.85, shivarra_destiny: 3.5, clefthoofcalf: 2.1, chimaera_bladewing: 3, golemling_fel: 3.2, turtle_sand: 0.75, serpent_sandfury: 2.6, mustang: 2.52,
  frenzy: 1.7, frenzy_gold: 1.7, frenzy_coral: 1.7, frenzy_green: 1.7, zimrhuk: 5.4, gundrakgolem: 4.6, shark: 2.0, eel: 1.35, eel_shimmer: 1.35, seal: 1.8, beholder: 4.4, beholder_blue: 4.2, tuskarr: 2.5, rhinocalf: 2.1, mammothcalf: 2.3, tuskcalf: 1.7, bearcub: 1.1, convertedhero: 2.34, 
  spore: 2.1, flamespitter: 2.8, runegiant: 7.4, vrykul: 3.2, vrykulmaiden: 2.7, vrykulseer: 2.76, vargul: 3.2, kvaldir: 3.2, mammoth: 5.2, rhino: 3.9, shoveltusk: 3.3, irondwarf: 1.60, ironrunner: 1.60, drakkari: 2.15, drakkarioracle: 2.13, jormungar: 5, sapphirewasp: 2.6, frostgiant: 6.6, iceelemental: 3.4, // (Northrend's the vrykul, the great beasts and the recoloured kinds)
  magnataur: 5.8, nerubian: 2.9, geist: 2.2, valkyr: 3.9, wolvar: 2.3, gorloc: 2.1, protodrake: 4.2, // (Northrend's the magnataur, nerubians, geists, val'kyr, wolvar, gorlocs and proto-drakes)
  felorc: 2.00, felorccaster: 2.00, bloodelf: 2.16, bloodelfcaster: 1.98, demonhunter: 2.18, arakkoa: 2.3, arakkoamage: 2.36, ethereal: 2.4, etherealcaster: 2.40, broken: 2.4, brokenseer: 2.40, ganarg: 1.6, moarg: 4, terrorfiend: 4.1, voidwraith: 3.6, rockflayer: 2.8, fungalgiant: 5, colossus: 4.0, ravager: 2.3, helboar: 2.8, clefthoof: 4.2, talbuk: 3.2, elekk: 4.3, windroc: 2.3, warpstalker: 2, netherray: 1.9, netherdrake: 3.2, sporebat: 2.2, marshstrider: 4.8, moth: 2.2, hydra: 4.4, // (Outland's)
  dragonhawk: 2.3, // (Outland's)
  frostwyrm: 4.8, stormrevenant: 3.4, stonerevenant: 3.6, flamerevenant: 4, waterrevenant: 3.6, deathknight: 2.11, ram: 2.8, eagle: 2.1, // (Northrend's)
  auchenai: 2.36, auchenaipriest: 2.05, wretched: 1.85, durnholde: 1.90, shivarra: 4, doomguard: 4.6, tempestgolem: 4, bogstrok: 2.0, boglurker: 2.75, fenray: 2.5, underbat: 2.5, frayer: 2.9, proteanhorror: 2.0, deathwatcher: 3.4, warhound: 1.9, infinite: 2.6, infinitecaster: 2.7, // (Outland's)
  ymirjar: 2.82, ymirjarseer: 2.79, ironvrykul: 2.84, runeconstruct: 3.8, irongiant: 6.6, crusher: 3.1, faceless: 3.4, diretroll: 3.6, fleshgiant: 4.6, argent: 1.82, argentpriest: 1.90, soulreaper: 2.7, centrifuge: 3.2, // (Northrend's)
  ruinsdweller: 2.5, // (Northrend's)
  spectralfootman: 1.90, phantommage: 1.90, ghostlypriest: 1.98, // (Northrend's)
  shardling: 2.7, // (Northrend's)
  flamewaker: 2.9, flamepriest: 2.8, moltengiant: 4.6, slaglord: 3.0, talonguard: 4.6, talonwing: 4.6, // (The raids's)
  witheredmistress: 2.37, gurubashi: 2.15, gurubashaxe: 2.15, hakkaripriest: 2.13, gurubashberserker: 3.7, sonofhakkar: 3.5, qirajiwarrior: 3.0, swarmguard: 3.5, mindslayer: 3.0, obsidian: 5.2, eyetentacle: 3.4, clawtentacle: 3.6, // (The raids's)
  soulflayer: 3.5, serpent_razzashi: 2.6, raptor_razzashi: 2.3, ooze_flesh: 2.8, ooze_viscid: 1.45, reaver_green: 3, reaver_yellow: 3, silithid_brown: 1.4, silithid_teal: 1.4, silithid_red: 1.5, wasp_white: 3.4, wasp_violet: 3, wasp_brown: 3.6, scorpid_grey: 1.15, scarab_pink: 0.85, grub_feeder: 0.6, qiraji_gladiator: 3.0, swarmguard_needler: 2.7, mindslayer_brainwasher: 3.0, clawtentacle_flesh: 3.6, // (the hives' and the serpents' other coats)
  naxcult: 1.90, patchgolem: 3.5, livingmonstrosity: 3.0, necroknight: 2.9, naxxcaptain: 2.78, naxxknight: 2.77, bonyconstruct: 2.4, unholyaxe: 2.8, cavalier: 3.6, // (The raids's)
  lurker_violet: 2, cryptfiend_teal: 3.2, cryptfiend_red: 3.2, fleshgiant_stitched: 4.6, gargoyle_stoneskin: 2.6, grub_green: 0.6, bat_frenzied: 1.75, naxcult_acolyte: 1.90, patchgolem_retcher: 3.5, // (Naxxramas's other coats)
  dragonturtle: 4.6,
  lynx: 1.55, warbear: 2.3, doomfire: 4.6, reaverguard: 4.6,
  nexuslord: 2.35, eternityscion: 2.45, powerspark: 1.7, frostwarder: 2.9,
  titankeeper: 3.4, compactbot: 2.9, mechagnome: 1.45, arachnobot: 2.6, bomberbot: 1.5, crushtentacle: 4.4, constellation: 2.6, leafent: 3.7,
  snobold: 1.75, champwarrior: 2.56, champwarlock: 2.32, champpaladin: 2.34, champrogue: 2.15, champpriest: 2.47,
  thedamned: 2.5, throneservant: 2.6, cultzealot: 2.71, cultadherent: 2.19, plaguegnome: 1.59, pusthorror: 3.9, bloodknight: 2.16, darkmage: 1.98, tactician: 2.16, bonewhelp: 1.7,
  phantomguest: 1.90, spectralpatron: 2.04, operaplayer: 2.5, spectralcharger: 2.7, phasehound: 1.65, arcaneguard: 4.6, homunculus: 1.7, fleshbeast: 2.9, lairbrute: 3.7, hellwarder: 1.88, hellchanneler: 2.02, // (The raids's)
  phantomman: 1.90, julianne: 2.72, strawman: 2.6, tinhead: 2.6, roarlion: 2.6, phantomguest_attendant: 1.90, phantomguest_valet: 2.04, spectralpatron_hostess: 2.04, dorothea: 2.04, dreadbeast: 1.65, fleshbeast_greater: 3.4, spider_coldmist: 1.5, bat_shadow: 1.75, // (Karazhan's other coats)
  gronnpriest: 3.6, // (The raids's)
  naga_shatterer: 2.75, naga_serpentguard: 2.75, naga_strashaz: 2.75, naga_honor: 2.75, nagacaster_priestess: 2.9, nagacaster_screamer: 2.9, nagacaster_witch: 2.9, tideseer_depth: 1.8, tideseer_shaman: 1.8, tideseer_hydro: 1.8, broken_technician: 2.4, brokenseer_tidecaller: 2.4, boglurker_shrine: 2.75, fungalgiant_colossus: 5.6, marshstrider_coilfang: 5.8, bloodelf_crimson: 2.16, bloodelf_bloodwarder: 2.16, bloodelfcaster_novice: 1.98, bloodelfcaster_scryer: 1.98, dragonhawk_phoenix: 2.3, ghoul_hyjal: 1.85, necromancer_shadowy: 2.14, // (Serpentshrine's, the Eye's and Hyjal's coats)
  naga_coilskar: 2.75, waterelemental_aqueous: 4.4, felorc_shadowmoon: 2.00, felorccaster_dragonmaw: 2.00, broken_ashtongue: 2.4, brokenseer_ashtongue: 2.4, banshee_soul: 2.5, succubus_pain: 2.6, satyrrogue_boneslicer: 2.7, satyrrogue_defiler: 2.7, bloodelfcaster_battlemage: 1.98, bloodelfcaster_archon: 1.98, // (The Black Temple's coats)
  gurubashi_amani: 2.5, gurubashaxe_amani: 2.5, hakkaripriest_amani: 2.5, hakkaripriest_flame: 2.5, gurubashberserker_amani: 3.2, bloodelf_sunblade: 2.11, bloodelf_shadowsword: 2.11, bloodelfcaster_sunblade: 1.94, bloodelfcaster_shadowsword: 1.94, arcaneguard_sunblade: 4.6, dragonhawk_sunblade: 2.2, corehound_cataclysm: 4.6, deathwatcher_chaos: 5, homunculus_volatile: 1.5, // (Zul'Aman's and the Sunwell's coats)
  whelp_twilight: 1.5, // (the Obsidian Sanctum's twilight whelps)
  faceless_horror: 4.8, // (Ulduar's faceless)
  shivarra_pain: 4.0, infernal_felflame: 3.6, // (the Trial of the Crusader's demons)
  knight_draenei: 2.25, rogue_draenei: 2.1, mage_draenei: 2.15, knight_bloodelf: 1.98, rogue_bloodelf: 1.85, mage_bloodelf: 1.9,
  sailback: 2.8, zhevra: 2.3, borer: 2.6, borer_red: 1.7, borer_teal: 2.6, borer_green: 2.6, lasher: 2.4, lasher_green: 2.4, lasher_gold: 2.4, duskzealot: 2.00, duskdoomsayer: 1.87, wyvern: 3.3, gnometank: 2.5, gnomestrider: 2.5, gnomebot: 2.7, giraffe: 5.4, firehound: 1.6, arcaneelemental: 2.5, lostone: 2.4, earthen: 1.75, seagiant: 5.8, scarab: 0.85, scarab_spire: 0.85, threshadon: 3.6, threshadon_murk: 4.2, threshadon_green: 3.6, wargolem: 3.6, wargolem_iron: 3.6, wargolem_stone: 3.4, wargolem_black: 3.8, deadfurbolg: 2.6, frostsaber: 1.5, blackflamecaller: 2.9, blackdrakonid: 2.9, blackdrake: 4.6, blackwhelp: 1.5, shadowmage: 1.89, footpad: 1.90, jadeooze: 1.45, fencreeper: 3.0, icetroll: 2.15, icetrollhexer: 2.13, crusader: 1.90, inquisitor: 1.89, buccaneer: 1.90, magus: 2.04, cryptfiend: 2.6, mossflayer: 2.15, mosscannibal: 2.15, plaguehound: 1.9, trogg: 1.55, troggcaster: 1.55, dreadlord: 5, grub: 0.5, grubdevourer: 0.9, abomination: 3.5, abomspewer: 3.5, imp: 0.9, voidwalker: 2.5, gargoyle: 3.1, pactwarlock: 1.86, pactenforcer: 2.00, knight_dwarf: 1.6, rogue_dwarf: 1.55, mage_dwarf: 1.6, knight_nightelf: 2.1, rogue_nightelf: 2.0, mage_nightelf: 2.05, knight_deathless: 1.88, rogue_deathless: 1.8, mage_deathless: 1.88, knight_orc: 2.0, rogue_orc: 1.85, mage_orc: 1.88, knight_troll: 2.15, rogue_troll: 2.0, mage_troll: 2.0, knight_gnome: 1.45, rogue_gnome: 1.4, mage_gnome: 1.45, knight_tauren: 2.4, rogue_tauren: 2.25, mage_tauren: 2.3, tarbeast: 3.0, bogbeast: 3, bogbeast_magicbound: 5, treant: 3.3, treantcaster: 3.4, faerie: 1.25, shredder: 2.9, banshee: 2.5, apparition: 2.5, pterrordax: 2.3, owl: 1.5, chimaera: 3.4, kodo: 4.2, kodo_ochre: 3.55, kodo_slate: 3.55, kodo_seafoam: 3.55, kodo_violet: 3.55, kodo_umber: 3.55, thunderlizard: 3.8, lion: 1.45, lioness: 1.15, hyena: 1.3, silithid: 1.4, silithidreaver: 2.4, silithidwasp: 2.8, dryad: 2.5, harvestgolem: 2.6, harvestwatcher: 2.9, moonkin: 3.1, moonkincaster: 3.1, owlbeast: 3.6, makrura: 2.6, makrurabrute: 3, windserpent: 3.3, skycoil: 4.4, crab: 0.9, vulture: 2.0, roc: 3.1, bear: 1.75, plaguebear: 1.75, plagueboar: 1.2, gryphon: 2.5, tiger: 1.5, panther: 1.2, hippogryph: 3.4, worg: 1.65, felhound: 2.8, worgen: 2.4, worgencaster: 2.4, gnome: 1.25, sparkwright: 1.51, radguard: 1.35, gravewarden: 2.05, plaguebrewer: 1.97, necromancer: 2.14, deathstalker: 1.88, tauren: 2.40, taurencaster: 2.40, satyr: 2.8, satyrcaster: 2.80, satyrrogue: 2.80, succubus: 2.6, felguard: 3.6, furbolg: 2.6, furbolgshaman: 2.7, ghoul: 1.85, nightelf: 2.03, nightelfdruid: 2.33, troll: 2.15, trollaxe: 2.15, trollhexer: 2.34, foresttroll: 2.15, foresttrollaxe: 2.15, foresttrollhexer: 2.34, sandtroll: 2.15, sandtrollhexer: 1.98, gnoll: 1.85, gnollmystic: 1.8, gnollbrute: 2.05, whelp: 1.5, drake: 4.8, drakonid: 3.4, drakonidcaster: 2.9, ironguard: 1.85, firebinder: 1.60, centaur: 2.85, centaurcaster: 2.9, centaurbrute: 3.0, wyrm: 3.9, golemling: 2.3, golem: 3.0, infernal: 4.4, airelemental: 2.9, waterelemental: 2.5, rockelemental: 2.7, giant: 6, boar: 1.2, strider: 2.6, orc: 2.00, orccaster: 1.98, stag: 2.9, raptor: 2.3, ooze: 1.45, tarooze: 1.6, wolf: 1.25, rat: 0.75, spider: 1.4, basilisk: 1.8, scorpid: 1.35, turtle: 2, crocolisk: 1, spiderlurker: 1.4, snake: 0.62, serpent: 2.6, frog: 0.8, zombie: 2.1, bandit: 1.90, woodbandit: 1.90, banditmage: 1.89, ogre: 3.4, ogremage: 3.4, bat: 1.75, nightwing: 2.5, canyonwolf: 1.15, silvermane: 1.6, yeti: 3.2, gorilla: 1.9, silverback: 2.3, skelmage: 2.43, skelmage_cursed: 2.43, knight: 1.9, rogue: 1.82, mage: 1.9, goblin: 1.5, goblincaster: 1.5, hobgoblin: 1.7, minion: 1.91, brute: 2.4, harpy: 2.45, harpycaster: 2.94, naga: 2.75, nagacaster: 2.9, kobold: 1.45, murloc: 1.5, tideseer: 1.5, rockcaller: 1.45, quilboar: 2.45, earthcaller: 2.35,
  velociraptor: 2.4, trex: 6.2, tentacle: 3.6 };

/** The trolls: three models (the headhunter, the axe thrower, the witch doctor) and the forest and sand tribes, drawn
 *  as those models with their atlas swapped for the tribe's (TINTS). */
/** The kodo herds' other coats (Steve 2026-12-20: a herd always comes in mixed colours, as WoW's): the kodo with its
 *  atlas swapped (scripts/blender/kodo.py PALETTES), picked per kodo by `coatOf` in view.ts. */
export const KODO_COATS = ['kodo', 'kodo_ochre', 'kodo_slate', 'kodo_seafoam', 'kodo_violet', 'kodo_umber'] as const;
type KodoCoat = 'kodo_ochre' | 'kodo_slate' | 'kodo_seafoam' | 'kodo_violet' | 'kodo_umber';
type TrollKey = 'icetroll' | 'icetrollhexer' | 'troll' | 'trollaxe' | 'trollhexer' | 'foresttroll' | 'foresttrollaxe' | 'foresttrollhexer' | 'sandtroll' | 'sandtrollhexer' | 'mosscannibal';
/** Models that are another model in other colours: its GLB, its atlas swapped for models/<tex>.webp (painted on the
 *  same layout: its builder writes them, scripts/build-models.mjs converts them). */
/** The mounts (scripts/blender/mounts.py): a model a kind, its other coats the same with its atlas swapped. Fetched only
 *  when one's ridden or looked at (src/ui/mounts.ts), never with the rest. */
const MOUNT_COATS = {
  horse: ['chestnut', 'black', 'palomino', 'white', 'pinto', 'dark', 'ash'], ram: ['grey', 'brown', 'black', 'frost', 'war', 'storm', 'dun', 'iron', 'violet', 'brewfest', 'rose'],
  sabre: ['night', 'frost', 'spotted', 'mist', 'storm', 'snow', 'war', 'winter', 'dawn', 'darnassus', 'moon', 'ghost', 'ancient', 'black', 'sand', 'leopard', 'tawny', 'golden'],
  wolf: ['timber', 'brown', 'silver', 'black', 'city', 'burgundy', 'warsong', 'red'],
  raptor: ['violet', 'green', 'turquoise', 'red', 'olive', 'orange', 'black', 'moss', 'venom', 'darkspear', 'royal', 'ivory'],
  strider: ['blue', 'green', 'bare', 'lime', 'white', 'yellow', 'black', 'city', 'turbo', 'icy', 'cream', 'purple', 'redblue', 'fluorescent'], charger: ['dark', 'pale', 'tan', 'slate'], fel: ['dread'], bones: [],
  kodo: ['brown', 'gray', 'white', 'greatbrown', 'greatgray', 'greatwhite', 'bluff', 'golden', 'ale', 'green', 'teal'], tank: [],
  hawkstrider: ['blue', 'black', 'purple', 'green', 'magenta', 'pink', 'white', 'silver', 'red', 'sunreaver'],
  elekk: ['brown', 'gray', 'purple', 'blue', 'green', 'olive', 'war', 'exodar', 'red'], dreadhorse: ['acherus', 'fiery', 'crimson', 'horseman'], scourgegryphon: [], ravenlord: [],
  warbear: [], talbuk: ['cobalt', 'silver', 'tan', 'white', 'warwhite', 'dark'], mammoth: ['wooly', 'ice', 'black'], bear: ['brown', 'black', 'white', 'blizzard', 'battle'], zhevra: ['quel', 'zebra'],
  gryphon: ['ebon', 'snowy'], wyvern: ['blue', 'green'], netherray: ['green', 'purple', 'red', 'silver', 'blue'], netherdrake: ['onyx', 'azure', 'cobalt', 'purple', 'veridian', 'violet'],
  drake: ['bronze', 'azure', 'blue', 'red', 'black', 'twilight', 'albino', 'onyxian'], protodrake: ['blue', 'red', 'black', 'green', 'violet', 'plagued', 'timelost', 'ironbound', 'rusted'],
  hippogryph: ['cenarion', 'argent', 'silver', 'blazing'], dragonhawk: ['red', 'blue', 'sunreaver', 'black'], alar: [], mimiron: [], invincible: ['invincible'],
  frostwyrm: ['icebound', 'bloodbathed', 'deadly', 'furious', 'relentless', 'wrathful'], broom: [], rocket: [], rooster: [], shark: [], celestial: ['celestial'], rhino: ['white'], bike: [],
  copter: [], carpet: [], turtle: ['sea'], // (scripts/mounts/coats.py paints them)
} as const;
type Coats = typeof MOUNT_COATS;
export type MountKey = { [K in keyof Coats]: `mount_${K}` | `mount_${K}_${Coats[K][number]}` }[keyof Coats];
/** The companions' own coats (scripts/guardian_tints.py, PETS; the hatchlings', scripts/blender/babies.py): whose model each is; its atlas is models/pet-<name>.webp. */
const PET_COATS = { crimsonsnake: 'snake', dunmoroghcub: 'bear', mulgorehatchling: 'strider', durotarscorpion: 'scorpid', hornedowl: 'owl', sproutling: 'treant', razormaw: 'baby_hatchling', leaping: 'baby_hatchling', deviate: 'baby_hatchling', darting: 'baby_hatchling', razzashi: 'baby_hatchling', ravasaur: 'baby_hatchling', gundrak: 'baby_hatchling', worgpup: 'worg', smoulderweb: 'spider', smoky: 'gnomebot', strandcrawler: 'crab', cobra: 'serpent', murky: 'murloc', spectraltiger: 'tiger', protowhelp: 'protodrake', windridercub: 'wyvern', hippogryph: 'hippogryph',
  // (scripts/companions/, painted with their bodies)
  orangetabby: 'comp_cat', blacktabby: 'comp_cat', whitekitten: 'comp_cat', cornishrex: 'comp_cat', siamese: 'comp_cat', calicocat: 'comp_cat', onyxpanther: 'comp_tigercub', zipaotiger: 'comp_tigercub', poley: 'comp_panda', snowshoerabbit: 'comp_rabbit', springrabbit: 'comp_rabbit', silverpig: 'comp_pig', lucky: 'comp_pig', pachyderm: 'comp_elephant', anconachicken: 'comp_chicken', mrchilly: 'comp_penguin', greenwingmacaw: 'comp_parrot', bloodparrot: 'comp_parrot', cockatiel: 'comp_parrot', senegal: 'comp_parrot', miniwing: 'comp_parrot', whitetickbird: 'comp_tickbird', goldendragonhawk: 'comp_dragonhawk', reddragonhawk: 'comp_dragonhawk', silverdragonhawk: 'comp_dragonhawk', whitemoth: 'comp_moth', yellowmoth: 'comp_moth', redmoth: 'comp_moth', tinyreddragon: 'comp_easterndragon', essence: 'comp_easterndragon', spirit: 'comp_easterndragon', shimmeringwyrmling: 'comp_wyrm', obsidian: 'baby_hatchling', brownsnake: 'comp_snake', albinosnake: 'comp_snake', muckbreath: 'comp_croc', snarly: 'comp_croc', jubling: 'comp_frog', mojo: 'comp_frog', gurky: 'comp_murloc', lurky: 'comp_murloc', lichling: 'comp_lich', lifeliketoad: 'comp_frog', bluerocketbot: 'comp_rocketbot', bombaycat: 'comp_cat', toothy: 'comp_croc', goldenpig: 'comp_pig' } as const;
type PetKey = `pet_${keyof typeof PET_COATS}`;
const PET_TINTS = Object.fromEntries(Object.entries(PET_COATS).map(([k, from]) => [`pet_${k}`, { from: from as ModelKey, tex: `pet-${k}`, ...(k === 'spectraltiger' ? { ghost: true } : {}) }]));
const MOUNT_TINTS = Object.fromEntries(Object.entries(MOUNT_COATS).flatMap(([k, coats]) => coats.map(c => [`mount_${k}_${c}`, { from: `mount_${k}` as ModelKey, tex: `mount-${k}-${c}`, only: k === 'fel' ? undefined : 'coat', ...(c === 'ghost' || c === 'celestial' ? { ghost: true } : {}) }])));
/** The Druid's forms in their other coats (druidForms.ts). */
const FORM_TINTS = Object.fromEntries(Object.entries(FORM_COATS).flatMap(([body, coats]) => coats.slice(1).map(n => [`${body}_${n}`, { from: body as ModelKey, tex: `${body}-${n}` }])));
const TINTS: Partial<Record<ModelKey, { from: ModelKey; tex?: string; ghost?: boolean | number; only?: string; mane?: number; kit?: number; glow?: number }>> = {
  zp_awbee: { from: 'whelp', tex: 'zp-awbee' }, zp_ameer: { from: 'zp_haramad', tex: 'zp-ameer' }, zp_kilix: { from: 'nerubian', tex: 'zp-kilix' }, zp_jokkum: { from: 'frostgiant', tex: 'zp-jokkum' }, zp_hydraxis: { from: 'waterelemental', tex: 'zp-hydraxis' }, zp_ysera: { from: 'valithria', tex: 'zp-ysera' }, zp_nozdormu: { from: 'wyrm', tex: 'zp-nozdormu' }, zp_anachronos: { from: 'wyrm', tex: 'zp-anachronos' },
  ...FORM_TINTS, ...PET_TINTS, ...MOUNT_TINTS, ...CAMP_COATS, // (`ghost`: drawn a little see-through; `kit`: the colour of its parts that aren't on its atlas, a hydra's sails; `glow`: of what burns on it; `only`: just the part of that name re-coloured)
  gronnpriest: { from: 'ogremage', tex: 'g-gronnpriest' }, // (scripts/guardian_tints.py)
  phantomguest: { from: 'phantomman', tex: 'phantomman-guest', ghost: true }, spectralpatron: { from: 'julianne', tex: 'julianne-patron', ghost: true }, operaplayer: { from: 'strawman', tex: 'strawman-coat' }, phasehound: { from: 'firehound', tex: 'g-phasehound', ghost: true }, lairbrute: { from: 'gordokk', tex: 'g-lairbrute' }, // (scripts/guardian_tints.py)
  patchgolem: { from: 'patchwerck', tex: 'patchwerk-golem' }, livingmonstrosity: { from: 'feugenn', tex: 'feugen-monstrosity' }, naxxknight: { from: 'trialknight', tex: 'g-naxxknight' }, // (scripts/guardian_tints.py)
  gurubashi: { from: 'drakkari', tex: 'g-gurubashi' }, gurubashaxe: { from: 'drakkari', tex: 'g-gurubashaxe' }, hakkaripriest: { from: 'drakkarioracle', tex: 'g-hakkaripriest' }, gurubashberserker: { from: 'diretroll', tex: 'g-gurubashberserker' }, sonofhakkar: { from: 'windserpent', tex: 'g-sonofhakkar' }, // (scripts/guardian_tints.py)
  flamepriest: { from: 'flamewaker', tex: 'flamewaker-gehennas' }, // (corefolk.py)
  shardling: { from: 'giant', tex: 'g-shardling' }, // (scripts/guardian_tints.py)
  spectralfootman: { from: 'crusader', tex: 'g-spectralfootman', ghost: true }, phantommage: { from: 'argentpriest', tex: 'g-phantommage', ghost: true }, ghostlypriest: { from: 'bloodelfcaster', tex: 'g-ghostlypriest', ghost: true }, // (scripts/guardian_tints.py)
  infinite: { from: 'dragonspawn', tex: 'g-infinite' }, infinitecaster: { from: 'wyrmkin', tex: 'g-infinitecaster' }, // (scripts/guardian_tints.py)
  eagle: { from: 'rareeagle', tex: 'g-eagle' }, // (scripts/guardian_tints.py)
  lurker_lime: { from: 'spiderlurker', tex: 'g-lurker_lime' }, lurker_grey: { from: 'spiderlurker', tex: 'g-lurker_grey' }, lurker_orange: { from: 'spiderlurker', tex: 'g-lurker_orange' }, lurker_red: { from: 'spiderlurker', tex: 'g-lurker_red' }, spider_pale: { from: 'spider', tex: 'g-spider_pale' }, spider_amber: { from: 'spider', tex: 'g-spider_amber' }, spider_green: { from: 'spider', tex: 'g-spider_green' }, spider_glass: { from: 'spider', tex: 'g-spider_glass' }, spider_ember: { from: 'spider', tex: 'g-spider_ember' }, tarantula_orange: { from: 'tarantula', tex: 'g-tarantula_orange' }, tarantula_lava: { from: 'tarantula', tex: 'g-tarantula_lava' }, // (the spiders' coats, one a zone as WoW's)
  kobold_snow: { from: 'kobold', tex: 'g-kobold_snow' }, eagle_imperial: { from: 'rareeagle', tex: 'g-eagle_imperial' }, eagle_goretalon: { from: 'rareeagle', tex: 'g-eagle_goretalon' }, eagle_oiled: { from: 'rareeagle', tex: 'g-eagle_oiled' }, warboar: { from: 'rarewarboar', tex: 'g-warboar' }, manawyrm_arcane: { from: 'manawyrm', tex: 'g-manawyrm_arcane' }, manawyrm_phase: { from: 'manawyrm', tex: 'g-manawyrm_phase' }, // (the ordinary eagles, war boars and mana wyrms, as WoW's)
  // (Eversong's, the Ghostlands', Azuremyst's and Bloodmyst's: guardian_tints.py)
  srisstiz: { from: 'naga', tex: 'g-srisstiz' }, lynx_springpaw: { from: 'lynx', tex: 'g-lynx_springpaw' }, murloc_grimscale: { from: 'murloc', tex: 'g-murloc_grimscale' }, murloc_zombified: { from: 'murloc', tex: 'g-murloc_zombified' }, murloc_siltfin: { from: 'murloc', tex: 'g-murloc_siltfin' }, murloc_blacksilt: { from: 'murloc', tex: 'g-murloc_blacksilt' }, tiger_nightstalker: { from: 'tiger', tex: 'g-tiger_nightstalker' }, stag_moongraze: { from: 'stag', tex: 'g-stag_moongraze' }, ravager_specimen: { from: 'ravager', tex: 'g-ravager_specimen' }, ravager_bloodmyst: { from: 'ravager', tex: 'g-ravager_bloodmyst' }, whelp_veridian: { from: 'whelp', tex: 'g-whelp_veridian' }, naga_wrathscale: { from: 'naga', tex: 'g-naga_wrathscale' }, nagacaster_wrathscale: { from: 'nagacaster', tex: 'g-nagacaster_wrathscale' }, naga_bloodcursed: { from: 'naga', tex: 'g-naga_bloodcursed' }, nagacaster_bloodcursed: { from: 'nagacaster', tex: 'g-nagacaster_bloodcursed' }, treant_tender: { from: 'treant', tex: 'g-treant_tender' }, treant_corrupted: { from: 'treant', tex: 'g-treant_corrupted' }, owlbeast_irradiated: { from: 'moonkin', tex: 'g-owlbeast_irradiated' }, moth_vale: { from: 'moth', tex: 'g-moth_vale' }, bear_grizzled: { from: 'bear', tex: 'g-bear_grizzled' }, bat_mist: { from: 'bat', tex: 'g-bat_mist' }, turtle_snapper: { from: 'turtle', tex: 'g-turtle_snapper' }, manawyrm_serpent: { from: 'manawyrm', tex: 'g-manawyrm_serpent' }, arcaneguard_patroller: { from: 'arcaneguard', tex: 'g-arcaneguard_patroller' }, arcaneguard_reaver: { from: 'arcaneguard', tex: 'g-arcaneguard_reaver' }, gnoll_blackpaw: { from: 'gnoll', tex: 'g-gnoll_blackpaw' }, satyr_nazzivus: { from: 'satyr', tex: 'g-satyr_nazzivus' }, waterelemental_fouled: { from: 'waterelemental', tex: 'g-waterelemental_fouled' }, foresttrollaxe_amani: { from: 'foresttrollaxe', tex: 'g-foresttrollaxe_amani' }, foresttroll_shadowpine: { from: 'foresttroll', tex: 'g-foresttroll_shadowpine' }, foresttrollhexer_shadowpine: { from: 'foresttrollhexer', tex: 'g-foresttrollhexer_shadowpine' }, furbolg_bristlelimb: { from: 'furbolg', tex: 'g-furbolg_bristlelimb' }, furbolgshaman_bristlelimb: { from: 'furbolgshaman', tex: 'g-furbolgshaman_bristlelimb' }, strider_timber: { from: 'strider', tex: 'g-strider_timber' }, dragonhawk_crazed: { from: 'dragonhawk', tex: 'g-dragonhawk_crazed' }, wretched_thirsting: { from: 'wretched', tex: 'g-wretched_thirsting' }, tideseer_siltfin: { from: 'tideseer', tex: 'g-tideseer_siltfin' }, tideseer_blacksilt: { from: 'tideseer', tex: 'g-tideseer_blacksilt' }, tideseer_grimscale: { from: 'tideseer', tex: 'g-tideseer_grimscale' },
  windroc_kaliri: { from: 'windroc', tex: 'g-windroc_kaliri' }, talbuk_tan: { from: 'talbuk', tex: 'g-talbuk_tan' }, ravager_dark: { from: 'ravager', tex: 'g-ravager_dark' }, warpstalker_red: { from: 'warpstalker', tex: 'g-warpstalker_red' }, bloodelf_green: { from: 'bloodelf', tex: 'g-bloodelf_green' }, bloodelfcaster_green: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_green' }, netherdrake_black: { from: 'netherdrake', tex: 'g-netherdrake_black' }, // (Outland's, a coat a zone)
  bogstrok_red: { from: 'bogstrok', tex: 'bogstrok-red' }, tempestgolem_orange: { from: 'tempestgolem', tex: 'tempestgolem-orange' }, tempestgolem_green: { from: 'tempestgolem', tex: 'tempestgolem-green' }, deathwatcher_violet: { from: 'deathwatcher', tex: 'deathwatcher-violet' }, deathwatcher_tan: { from: 'deathwatcher', tex: 'deathwatcher-tan' }, frayer_white: { from: 'frayer', tex: 'frayer-white' }, frayer_gold: { from: 'frayer', tex: 'frayer-gold' }, proteanhorror_black: { from: 'proteanhorror', tex: 'proteanhorror-black' }, // (Outland's dungeons': outdens.py's coats)
  quagmirran: { from: 'fungalgiant', tex: 'g-quagmirran' }, blackstalker: { from: 'marshstrider', tex: 'g-blackstalker' }, aeonus: { from: 'wyrm', tex: 'g-aeonus' }, epochhunter: { from: 'drake', tex: 'g-epochhunter' }, // (guardian_tints.py; the Infinite dragons': drake.py and dragon.py, `infinite`)
  fleshgiant_blistered: { from: 'fleshgiant', tex: 'g-fleshgiant_blistered' }, abomination_glutton: { from: 'abomination', tex: 'g-abomination_glutton' }, geist_suppresser: { from: 'geist', tex: 'g-geist_suppresser' }, skelmage_blazing: { from: 'skelmage', tex: 'g-skelmage_blazing', glow: 0xff5000 }, treant_life: { from: 'treantcaster', tex: 'g-treant_life' },
  frayer_crystal: { from: 'frayer', tex: 'g-frayer_crystal' }, treant_crystal: { from: 'treant', tex: 'g-treant_crystal' }, fungalgiant_cave: { from: 'fungalgiant', tex: 'g-fungalgiant_cave' }, rockelemental_slag: { from: 'rockelemental', tex: 'g-rockelemental_slag' }, drake_azure: { from: 'drake', tex: 'g-drake_azure' }, // (Northrend's dungeons' coats)
  volazj: { from: 'faceless', tex: 'faceless-violet' }, // (northhalls.py's second coat)
  // (the old world's raids': corefolk.py's own coats, the rest by guardian_tints.py)
  lucifronn: { from: 'flamewaker', tex: 'flamewaker-lucifron' }, gehennash: { from: 'flamewaker', tex: 'flamewaker-gehennas' }, shazrah: { from: 'flamewaker', tex: 'flamewaker-shazzrah' }, sulfuronn: { from: 'flamewaker', tex: 'flamewaker-sulfuron' }, executis: { from: 'flamewaker', tex: 'flamewaker-majordomo' }, gharr: { from: 'slaglord', tex: 'slaglord-gharr' }, golemmag: { from: 'moltengiant', tex: 'moltengiant-golemagg' }, geddonn: { from: 'golemling', tex: 'g-geddonn' }, razorgorr: { from: 'talonwing', tex: 'g-razorgorr' }, lashlayar: { from: 'talonguard', tex: 'g-lashlayar' }, firemawe: { from: 'drake', tex: 'g-firemawe' }, ebonrocc: { from: 'drake', tex: 'g-firemawe' }, flamegorr: { from: 'drake', tex: 'g-firemawe' },
  // (Zul'Gurub's and Ahn'Qiraj's: their scripts' own coats; the rest by guardian_tints.py)
  rajax: { from: 'qirajiwarrior', tex: 'qirajiwarrior-rajaxx' }, moamm: { from: 'obsidian', tex: 'obsidian-moam' }, vemm: { from: 'buruu', tex: 'hornbeetle-vem' }, kryy: { from: 'buruu', tex: 'hornbeetle-kri' }, yaujj: { from: 'buruu', tex: 'hornbeetle-yauj' }, sarturra: { from: 'swarmguard', tex: 'swarmguard-sartura' }, fankris: { from: 'kurinnax', tex: 'sandreaver-fankriss' }, huhurann: { from: 'ayamis', tex: 'greatwasp-huhuran' }, skeramm: { from: 'mindslayer', tex: 'mindslayer-skeram' }, venoxis: { from: 'drakkarioracle', tex: 'g-venoxis' }, jeklikk: { from: 'terrorfiend', tex: 'g-jeklikk' }, marlii: { from: 'drakkarioracle', tex: 'g-marlii' }, thekall: { from: 'drakkarioracle', tex: 'g-thekall' }, grilek: { from: 'diretroll', tex: 'g-grilek' }, hazzarah: { from: 'drakkarioracle', tex: 'g-hazzarah' }, renatakki: { from: 'drakkari', tex: 'g-renatakki' }, gahzranka: { from: 'akumei', tex: 'g-gahzranka' }, ossiriann: { from: 'anubisath', tex: 'g-ossiriann' }, viscidius: { from: 'ooze', tex: 'g-viscidius' },
  // (Naxxramas's: their scripts' own coats; the rest by guardian_tints.py)
  anubrekhan: { from: 'anubarak', tex: 'g-anubrekhan' }, lothebb: { from: 'boglurker', tex: 'g-lothebb' }, saphiron: { from: 'frostwyrm', tex: 'g-saphiron' }, gothikk: { from: 'heigann', tex: 'heigan-gothik' }, stalag: { from: 'feugenn', tex: 'feugen-stalagg' },
  // (Karazhan's and Gruul's: guardian_tints.py)
  hyakkis: { from: 'spider', tex: 'g-hyakkis' }, shadikkith: { from: 'bat', tex: 'g-shadikkith' }, rokadd: { from: 'firehound', tex: 'g-rokadd' }, bigbadwolf: { from: 'worgen', tex: 'g-bigbadwolf' }, curattor: { from: 'arcaneguard', tex: 'arcaneguard-curator' }, netherspight: { from: 'netherdrake', tex: 'g-netherspight', ghost: true }, nightbayne: { from: 'frostwyrm', tex: 'g-nightbayne' }, kroshh: { from: 'ogremage', tex: 'g-kroshh' }, olmm: { from: 'ogremage', tex: 'g-olmm' }, kigler: { from: 'ogremage', tex: 'g-kigler' }, blindeyes: { from: 'ogremage', tex: 'g-blindeyes' }, gruull: { from: 'grulloc', tex: 'g-gruull' },
  // (Serpentshrine's, the Eye's and Hyjal's: guardian_tints.py)
  hydross: { from: 'waterelemental', tex: 'g-hydross' }, morogrim: { from: 'seagiant', tex: 'g-morogrim' }, voidreaver: { from: 'felreaver', tex: 'g-voidreaver' }, winterchill: { from: 'amnennar', tex: 'g-winterchill' }, anetheron: { from: 'dreadlord', tex: 'g-anetheron' }, azgalor: { from: 'magtheridonn', tex: 'magtheridon-azgalor' }, kaelthass: { from: 'kaelthas', tex: 'g-kaelthass' },
  // (The Black Temple's)
  shahraz: { from: 'shivarra', tex: 'g-shahraz' }, shadeakama: { from: 'akama', tex: 'akama-shade' },
  // (The Sunwell's)
  sacrolash: { from: 'alythess', tex: 'alythess-sacrolash' }, felmyst: { from: 'frostwyrm', tex: 'g-felmyst' },
  // (The old world's smaller dungeons' other bosses: guardian_tints.py)
  princekeleseth: { from: 'valanar', tex: 'g-princekeleseth' },
  princetaldaram: { from: 'valanar', tex: 'g-princekeleseth' },
  anomalus: { from: 'voidwraith', tex: 'g-anomalus' },
  corruptor: { from: 'drakos', tex: 'g-corruptor' },
  hadronox: { from: 'rarebonespider', tex: 'g-hadronox' },
  trollgore: { from: 'diretroll', tex: 'g-trollgore' },
  novos: { from: 'amnennar', tex: 'g-novos' },
  kingdred: { from: 'trex', tex: 'g-kingdred' },
  erekem: { from: 'arakkoamage', tex: 'g-erekem' },
  ichoron: { from: 'waterrevenant', tex: 'g-ichoron' },
  zuramat: { from: 'voidlord', tex: 'g-zuramat' },
  maidengrief: { from: 'maidenvirtue', tex: 'g-maidengrief' },
  ionar: { from: 'stormrevenant', tex: 'g-ionar' },
  meathook: { from: 'patchwerck', tex: 'g-meathook' },
  ick: { from: 'fleshgiant', tex: 'g-ick' },
  salramm: { from: 'dalronn', tex: 'g-salramm' },
  varos: { from: 'epoch', tex: 'epoch-varos' },
  nadox: { from: 'krikthir', tex: 'krikthir-nadox' },
  krystallus: { from: 'ormorok', tex: 'ormorok-krystallus' },
  drakkaricolossus: { from: 'drakkarigolem', tex: 'g-drakkaricolossus' },
  capacitus: { from: 'steamrigger', tex: 'g-capacitus' }, broggok: { from: 'moragg', tex: 'moragg-broggok' }, shirrak: { from: 'moragg', tex: 'moragg-shirrak' }, rokmar: { from: 'bogstrok', tex: 'g-rokmar' }, hungarfen: { from: 'fungalgiant', tex: 'g-hungarfen' }, ghazan: { from: 'akumei', tex: 'g-ghazan' }, thespia: { from: 'nagacaster', tex: 'g-thespia' }, zereketh: { from: 'voidwraith', tex: 'g-zereketh' }, vexallus: { from: 'voidwraith', tex: 'g-vexallus' }, yor: { from: 'immolthar', tex: 'g-yor' }, syth: { from: 'arakkoamage', tex: 'g-syth' }, thorngrin: { from: 'satyr', tex: 'g-thorngrin' }, laj: { from: 'lasher', tex: 'g-laj' }, dalliah: { from: 'shivarra', tex: 'g-dalliah' }, delrissa: { from: 'shivarra', tex: 'g-delrissa' }, pandemonius: { from: 'voidlord', tex: 'g-pandemonius' }, soccothrates: { from: 'wrathguard', tex: 'g-soccothrates' }, deja: { from: 'epoch', tex: 'epoch-deja' }, temporus: { from: 'drake', tex: 'g-epochhunter' },
  zevrim: { from: 'satyr', tex: 'g-zevrim' }, hydrospawn: { from: 'waterelemental', tex: 'g-hydrospawn' }, moldar: { from: 'gordokk', tex: 'g-moldar' }, fengus: { from: 'gordokk', tex: 'g-moldar' }, slipkik: { from: 'gordokk', tex: 'g-moldar' }, kromcrush: { from: 'gordokk', tex: 'g-moldar' }, kreeg: { from: 'ogre', tex: 'g-kreeg' }, chorush: { from: 'ogremage', tex: 'g-okthor' }, kirtonos: { from: 'gargoyle', tex: 'g-kirtonos' }, rattlegore: { from: 'bonyconstruct', tex: 'g-rattlegore' }, vectus: { from: 'thalnus', tex: 'g-vectus' }, rasfrostwhisper: { from: 'amnennar', tex: 'g-rasfrostwhisper' }, polkelt: { from: 'zombie', tex: 'g-polkelt' }, ravenian: { from: 'feugenn', tex: 'g-ravenian' }, barthilas: { from: 'feugenn', tex: 'g-ravenian' }, unforgiven: { from: 'apparition', tex: 'g-unforgiven' }, timmy: { from: 'ghoul', tex: 'g-timmy' }, anastari: { from: 'banshee', tex: 'g-anastari' }, nerubenkan: { from: 'cryptfiend', tex: 'g-nerubenkan' }, ramstein: { from: 'abomination', tex: 'g-ramstein' },
  solakar: { from: 'scalebane', tex: 'g-solakar' },
  roccor: { from: 'rockelemental', tex: 'g-roccor' }, eviscerator: { from: 'worgen', tex: 'g-eviscerator' }, okthor: { from: 'ogremage', tex: 'g-okthor' }, anubshiah: { from: 'cryptfiend', tex: 'g-anubshiah' }, hedrum: { from: 'spider', tex: 'g-smolderweb' }, smolderweb: { from: 'spider', tex: 'g-smolderweb' }, incendius: { from: 'golemling', tex: 'g-incendius' }, emberseer: { from: 'golemling', tex: 'g-incendius' }, magmus: { from: 'baelgar' }, phalanx: { from: 'wargolem', tex: 'g-phalanx' }, flamelash: { from: 'flamewaker', tex: 'g-flamelash' }, omokk: { from: 'gordokk', tex: 'g-omokk' }, urok: { from: 'gordokk', tex: 'g-omokk' }, halycon: { from: 'worg', tex: 'g-halycon' }, gizrul: { from: 'worg', tex: 'g-gizrul' }, gyth: { from: 'drake', tex: 'g-gyth' }, thebeast: { from: 'magmadarr', tex: 'g-thebeast' }, grizzle: { from: 'diretroll', tex: 'g-atalalarion' },
  tutenkash: { from: 'cryptfiend', tex: 'g-tutenkash' }, mordresh: { from: 'minion', tex: 'g-mordresh' }, glutton: { from: 'abomination', tex: 'g-glutton' }, revelosh: { from: 'troggcaster', tex: 'g-revelosh' }, grimlok: { from: 'trogg', tex: 'g-grimlok' }, stonekeeper: { from: 'wargolem', tex: 'g-stonekeeper' }, gahzrilla: { from: 'akumei', tex: 'g-gahzrilla', kit: 0x9fd8c8 }, noxxion: { from: 'waterelemental', tex: 'g-fallout' }, razorlash: { from: 'lasher', tex: 'g-razorlash' }, vyletongue: { from: 'satyr', tex: 'g-vyletongue' }, landslide: { from: 'giant', tex: 'g-landslide' }, gizlock: { from: 'goblin', tex: 'g-sneed' }, rotgrip: { from: 'crocolisk', tex: 'g-rotgrip' }, atalalarion: { from: 'diretroll', tex: 'g-atalalarion' }, dreamscythe: { from: 'drake', tex: 'g-greendrake' }, weaver: { from: 'drake', tex: 'g-greendrake' }, morphaz: { from: 'drake', tex: 'g-greendrake' }, hazzas: { from: 'drake', tex: 'g-greendrake' },
  oggleflint: { from: 'trogg', tex: 'g-oggleflint' }, bazzalan: { from: 'satyrrogue', tex: 'g-bazzalan' }, skum: { from: 'thunderlizard', tex: 'g-skum' }, verdan: { from: 'bogbeast', tex: 'g-verdan' }, rhahkzor: { from: 'ogre', tex: 'g-rhahkzor' }, sneed: { from: 'goblin', tex: 'g-sneed' }, gilnid: { from: 'goblin', tex: 'g-gilnid' }, cookie: { from: 'murloc', tex: 'g-cookie' }, rethilgore: { from: 'worgen', tex: 'g-rethilgore' }, odo: { from: 'worgen', tex: 'g-odo' }, fenrus: { from: 'wolf', tex: 'g-fenrus' }, ghamoora: { from: 'turtle', tex: 'g-ghamoora' }, sarevess: { from: 'nagacaster', tex: 'g-sarevess' }, gelihast: { from: 'murloc', tex: 'g-gelihast' }, serrakis: { from: 'threshadon', tex: 'g-serrakis' }, hamhock: { from: 'ogremage', tex: 'g-hamhock' }, pummeler: { from: 'techbot', tex: 'g-pummeler' }, electrocutioner: { from: 'arachnobot', tex: 'g-electrocutioner' }, grubbis: { from: 'trogg', tex: 'g-grubbis' }, fallout: { from: 'waterelemental', tex: 'g-fallout' }, roogug: { from: 'earthcaller', tex: 'g-roogug' }, aggem: { from: 'quilboar', tex: 'g-aggem' }, agathelos: { from: 'boar', tex: 'g-agathelos' }, razorclaw: { from: 'worgen', tex: 'g-rethilgore' }, nandos: { from: 'worgen', tex: 'g-rethilgore' }, kresh: { from: 'turtle', tex: 'g-kresh' }, sneedshredder: { from: 'shredder', tex: 'g-sneedshredder' },
  // (The Obsidian and Ruby Sanctums')
  tenebron: { from: 'drake', tex: 'g-drake_twilight' }, shadron: { from: 'drake', tex: 'g-drake_twilight' }, vesperon: { from: 'drake', tex: 'g-drake_twilight' }, saviana: { from: 'drake', tex: 'g-firemawe' }, zarithrian: { from: 'drakkisath', tex: 'g-zarithrian' },
  // (Ulduar's: guardian_tints.py)
  ignis: { from: 'flamewatcher', tex: 'g-ignis' }, steelbreaker: { from: 'stormwatcher', tex: 'g-steelbreaker' }, molgeim: { from: 'ironvrykul', tex: 'g-molgeim' }, brundir: { from: 'irondwarf', tex: 'g-brundir' },
  // (the Trial of the Crusader's: guardian_tints.py)
  dreadscale: { from: 'jormungar', tex: 'g-dreadscale' }, acidmaw: { from: 'jormungar', tex: 'g-acidmaw' }, anubarakk: { from: 'anubarak', tex: 'g-anubarakk' },
  // (Icecrown Citadel's)
  rotface: { from: 'festergut', tex: 'festergut-rotface' }, keleseth: { from: 'valanar', tex: 'valanar-keleseth' }, taldaram: { from: 'valanar', tex: 'valanar-taldaram' }, svalna: { from: 'valkyr', tex: 'g-svalna' },
  hydra: { from: 'akumei', tex: 'g-hydra' }, // (scripts/guardian_tints.py)
  // (The kinds nobody had checked for: a calf or cub is the grown one drawn small, as WoW's are.)
  runeconstruct_sholazar: { from: 'runeconstruct', tex: 'g-runeconstruct_sholazar' }, shivarra_whisperer: { from: 'shivarra', tex: 'g-shivarra_whisperer' }, waterelemental_enraged: { from: 'waterelemental', tex: 'g-waterelemental_enraged' }, helboar_blasted: { from: 'helboar', tex: 'g-helboar_blasted' }, elekk_demolisher: { from: 'elekk', tex: 'g-elekk_demolisher' }, stormrevenant_altar: { from: 'stormrevenant', tex: 'g-stormrevenant_altar' }, valkyr_nascent: { from: 'valkyr', tex: 'g-valkyr_nascent', ghost: true }, bonewhelp_frostbrood: { from: 'bonewhelp', tex: 'g-bonewhelp_frostbrood' }, geist_creeper: { from: 'geist', tex: 'g-geist_creeper' }, voidwalker_enslaved: { from: 'voidwalker', tex: 'g-voidwalker_enslaved' }, threshadon_deep: { from: 'threshadon', tex: 'g-threshadon_deep' }, zombie_husk: { from: 'zombie', tex: 'g-zombie_husk' }, tuskarr_indule: { from: 'tuskarr', tex: 'g-tuskarr_indule' }, kirinvar_ghost: { from: 'kirinvar', ghost: true }, convertedtroll_ghost: { from: 'convertedtroll', ghost: true }, nagrandspirit_ghost: { from: 'nagrandspirit', ghost: true }, forgottenpeasant_ghost: { from: 'forgottenpeasant', ghost: true }, cursedmarine_ghost: { from: 'cursedmarine', ghost: 0.48 }, servitor_ghost: { from: 'servitor', ghost: 0.55 }, guardsman_ghost: { from: 'guardsman', ghost: 0.55 }, cursedpaladin_ghost: { from: 'cursedpaladin', ghost: 0.5 }, cursedjusticar_ghost: { from: 'cursedjusticar', ghost: 0.5 }, condemnedmonk_ghost: { from: 'condemnedmonk', ghost: 0.5 }, condemnedcleric_ghost: { from: 'condemnedcleric', ghost: 0.5 }, condemnedacolyte_ghost: { from: 'condemnedacolyte', ghost: 0.5 }, writhingmage_ghost: { from: 'writhingmage', ghost: 0.5 }, corpseman_ghost: { from: 'corpseman', ghost: 0.55 }, corpsewoman_ghost: { from: 'corpsewoman', ghost: 0.55 }, marauderman_ghost: { from: 'marauderman', ghost: 0.55 }, marauderwoman_ghost: { from: 'marauderwoman', ghost: 0.55 }, torturedruid_ghost: { from: 'torturedruid', ghost: 0.55 }, tormentedofficer_ghost: { from: 'tormentedofficer', ghost: 0.55 }, spectralcoat_ghost: { from: 'spectralcoat', ghost: 0.55 }, spectralgent_ghost: { from: 'spectralgent', ghost: 0.55 }, ghostlycharcoal_ghost: { from: 'ghostlycharcoal', ghost: 0.55 }, ghostlyorange_ghost: { from: 'ghostlyorange', ghost: 0.55 }, residentspiky_ghost: { from: 'residentspiky', ghost: 0.55 }, residentlong_ghost: { from: 'residentlong', ghost: 0.55 }, servitress_ghost: { from: 'servitress', ghost: 0.55 }, spectralblouse_ghost: { from: 'spectralblouse', ghost: 0.55 }, spectralblond_ghost: { from: 'spectralblond', ghost: 0.55 }, ghostlyblack_ghost: { from: 'ghostlyblack', ghost: 0.55 }, ghostlyindigo_ghost: { from: 'ghostlyindigo', ghost: 0.55 }, residentauburn_ghost: { from: 'residentauburn', ghost: 0.55 }, residentdark_ghost: { from: 'residentdark', ghost: 0.55 }, torturedsentinel_ghost: { from: 'torturedsentinel', ghost: 0.55 }, centaurraider_ghost: { from: 'centaurraider', ghost: 0.55 }, centaurmarauder_ghost: { from: 'centaurmarauder', ghost: 0.55 }, apparition_violet: { from: 'apparition', tex: 'g-apparition_violet' },
  rhinocalf: { from: 'rhino', tex: 'g-rhinocalf' }, tuskcalf: { from: 'shoveltusk', tex: 'g-tuskcalf' }, convertedhero: { from: 'champpaladin' }, 
  bear_icepaw: { from: 'bear', tex: 'g-bear_icepaw' }, ghoul_ravenclaw: { from: 'ghoul', tex: 'g-ghoul_ravenclaw' }, shivarra_destiny: { from: 'shivarra', tex: 'g-shivarra_destiny' }, clefthoofcalf: { from: 'clefthoof', tex: 'g-clefthoofcalf' }, chimaera_bladewing: { from: 'chimaera', tex: 'g-chimaera_bladewing' }, golemling_fel: { from: 'golemling', tex: 'g-golemling_fel' }, turtle_sand: { from: 'turtle', tex: 'g-turtle_sand' }, serpent_sandfury: { from: 'serpent', tex: 'g-serpent_sandfury' },
  frenzy_gold: { from: 'frenzy', tex: 'g-frenzy_gold' }, frenzy_coral: { from: 'frenzy', tex: 'g-frenzy_coral' }, frenzy_green: { from: 'frenzy', tex: 'g-frenzy_green' }, zimrhuk: { from: 'drakkarigolem', tex: 'g-zimrhuk' }, gundrakgolem: { from: 'drakkarigolem', tex: 'g-gundrakgolem' }, eel_shimmer: { from: 'eel', tex: 'g-eel_shimmer' }, beholder_blue: { from: 'beholder', tex: 'g-beholder_blue' },
  sapphirewasp: { from: 'silithidwasp', tex: 'g-sapphirewasp' }, iceelemental: { from: 'rockelemental', tex: 'g-iceelemental' }, // (Northrend's: scripts/guardian_tints.py)
  grubdevourer: { from: 'grub', tex: 'grub-devourer' }, // (the haunted woods' Carrion Devourer: the grub in amber and blood-brown, drawn bigger)
  owlbeast: { from: 'moonkin', tex: 'moonkin-owlbeast' }, // (the plains highlands' Primitive Owlbeast: the moonkin in the Hinterlands' red and black, drawn bigger)
  plaguebear: { from: 'bear', tex: 'bear-plagued' }, // (the haunted woods' Diseased Grizzly: the grizzly sickly mauve, sores, gashes)
  plagueboar: { from: 'boar', tex: 'boar-plagued' }, // (the haunted woods' Plagued Swine: the boar corpse-grey, ribs bare, sores)
  panther: { from: 'tiger', tex: 'panther' }, // (the jungle's Panther: the big cat in its panther coat)
  kodo_ochre: { from: 'kodo', tex: 'kodo-ochre' }, kodo_slate: { from: 'kodo', tex: 'kodo-slate' }, kodo_seafoam: { from: 'kodo', tex: 'kodo-seafoam' }, kodo_violet: { from: 'kodo', tex: 'kodo-violet' }, kodo_umber: { from: 'kodo', tex: 'kodo-umber' },
  canyonwolf: { from: 'wolf', tex: 'wolf-canyon' }, // (the red canyons' Coyote: the Timber Wolf in light brown)
  silvermane: { from: 'wolf', tex: 'wolf-silvermane' }, // (the Hinterlands' Silvermane Wolf, in the plains' highlands for now: the Timber Wolf in silver-white)
  velociraptor: { from: 'raptor', tex: 'raptor-jungle' }, // (the jungle's: the raptor in green, rust stripes)
  tarooze: { from: 'ooze', tex: 'ooze-tar' }, // (the swamp's Black Ooze: the Tainted Ooze black, banded silver)
  nightwing: { from: 'bat', tex: 'bat-pallid' }, // (the cave's Pallid Nightwings: the bat in ash grey and pale pink, drawn bigger)
  roc: { from: 'vulture', tex: 'vulture-roc' },
  skycoil: { from: 'windserpent', tex: 'windserpent-cloud' }, // (the red canyons' elder wind serpents: lilac and white, drawn bigger) // (the desert's rocs: the vulture in crimson, drawn bigger)
  fencreeper: { from: 'tarbeast', tex: 'tarbeast-fen' }, // (Fen Creeper: the tarbeast re-coloured, 2026-12-17)
  jadeooze: { from: 'ooze', tex: 'ooze-jade' }, // (Jade Ooze: the ooze re-coloured, 2026-12-17)
  blackwhelp: { from: 'whelp', tex: 'whelp-black' }, // (Black Dragon Whelp: the whelp re-coloured, 2026-12-17)
  azurewhelp: { from: 'whelp', tex: 'whelp-azure' }, emeraldwhelp: { from: 'whelp', tex: 'whelp-emerald' }, netherwhelp: { from: 'whelp', tex: 'whelp-nether' }, // (companions' only: src/ui/companion.ts)
  blackdrake: { from: 'drake', tex: 'drake-black' }, // (Black Drake: the drake re-coloured, 2026-12-17)
  threshadon_murk: { from: 'threshadon', tex: 'threshadon-murk' }, threshadon_green: { from: 'threshadon', tex: 'threshadon-green' },
  // Zul'Gurub's and Ahn'Qiraj's coats, picked by zone (view.ts ZONE_COATS).
  soulflayer: { from: 'windserpent', tex: 'g-soulflayer' }, serpent_razzashi: { from: 'serpent', tex: 'g-serpent_razzashi' }, raptor_razzashi: { from: 'raptor', tex: 'g-raptor_razzashi' }, ooze_flesh: { from: 'ooze', tex: 'g-ooze_flesh' }, ooze_viscid: { from: 'ooze', tex: 'g-viscidius' }, reaver_green: { from: 'silithidreaver', tex: 'g-reaver_green' }, reaver_yellow: { from: 'silithidreaver', tex: 'g-reaver_yellow' }, silithid_brown: { from: 'silithid', tex: 'g-silithid_brown' }, silithid_teal: { from: 'silithid', tex: 'g-silithid_teal' }, silithid_red: { from: 'silithid', tex: 'g-silithid_red' }, wasp_white: { from: 'silithidwasp', tex: 'g-wasp_white' }, wasp_violet: { from: 'silithidwasp', tex: 'g-wasp_violet' }, wasp_brown: { from: 'silithidwasp', tex: 'g-wasp_brown' }, scorpid_grey: { from: 'scorpid', tex: 'g-scorpid_grey' }, scarab_pink: { from: 'scarab', tex: 'g-scarab_pink' }, grub_feeder: { from: 'grub', tex: 'g-grub_feeder' }, qiraji_gladiator: { from: 'qirajiwarrior', tex: 'qirajiwarrior-gladiator' }, swarmguard_needler: { from: 'swarmguard', tex: 'swarmguard-needler' }, mindslayer_brainwasher: { from: 'mindslayer', tex: 'mindslayer-brainwasher' }, clawtentacle_flesh: { from: 'clawtentacle', tex: 'clawtentacle-flesh' },
  // Naxxramas's coats, picked by zone (view.ts ZONE_COATS).
  lurker_violet: { from: 'spiderlurker', tex: 'g-lurker_violet' }, cryptfiend_teal: { from: 'cryptfiend', tex: 'g-cryptfiend_teal' }, cryptfiend_red: { from: 'cryptfiend', tex: 'g-cryptfiend_red' }, fleshgiant_stitched: { from: 'fleshgiant', tex: 'g-fleshgiant_stitched' }, gargoyle_stoneskin: { from: 'gargoyle', tex: 'g-gargoyle_stoneskin' }, grub_green: { from: 'grub', tex: 'g-grub_green' }, bat_frenzied: { from: 'bat', tex: 'g-bat_frenzied' }, naxcult_acolyte: { from: 'naxcult', tex: 'naxcult-acolyte' }, patchgolem_retcher: { from: 'patchwerck', tex: 'patchwerk-retcher' },
  // Karazhan's coats, picked by zone (view.ts ZONE_COATS).
  doomfire: { from: 'supremus', tex: 'g-doomfire' },
  reaverguard: { from: 'felreaver', tex: 'g-reaverguard' },
  frostwarder: { from: 'stonerevenant', tex: 'g-frostwarder' },
  phantomguest_attendant: { from: 'phantomman', tex: 'phantomman-attendant', ghost: true }, phantomguest_valet: { from: 'julianne', tex: 'julianne-valet', ghost: true }, spectralpatron_hostess: { from: 'julianne', tex: 'julianne-hostess', ghost: true }, dorothea: { from: 'julianne', tex: 'julianne-dorothee' }, dreadbeast: { from: 'firehound', tex: 'g-dreadbeast' }, fleshbeast_greater: { from: 'fleshbeast', tex: 'fleshbeast-greater' }, spider_coldmist: { from: 'spider', tex: 'g-spider_coldmist' }, bat_shadow: { from: 'bat', tex: 'g-bat_shadow' },
  // Serpentshrine's, the Eye's and Hyjal's coats, picked by zone (view.ts ZONE_COATS).
  naga_shatterer: { from: 'naga', tex: 'g-naga_shatterer' }, naga_serpentguard: { from: 'naga', tex: 'g-naga_serpentguard' }, naga_strashaz: { from: 'naga', tex: 'g-naga_strashaz' }, naga_honor: { from: 'naga', tex: 'g-naga_honor' }, nagacaster_priestess: { from: 'nagacaster', tex: 'g-nagacaster_priestess' }, nagacaster_screamer: { from: 'nagacaster', tex: 'g-nagacaster_screamer' }, nagacaster_witch: { from: 'nagacaster', tex: 'g-nagacaster_witch' }, tideseer_depth: { from: 'tideseer', tex: 'g-tideseer_depth' }, tideseer_shaman: { from: 'tideseer', tex: 'g-tideseer_shaman' }, tideseer_hydro: { from: 'tideseer', tex: 'g-tideseer_hydro' }, broken_technician: { from: 'broken', tex: 'g-broken_technician' }, brokenseer_tidecaller: { from: 'brokenseer', tex: 'g-brokenseer_tidecaller' }, boglurker_shrine: { from: 'boglurker', tex: 'g-boglurker_shrine' }, fungalgiant_colossus: { from: 'fungalgiant', tex: 'g-fungalgiant_colossus' }, marshstrider_coilfang: { from: 'marshstrider', tex: 'g-marshstrider_coilfang' }, bloodelf_crimson: { from: 'bloodelf', tex: 'g-bloodelf_crimson' }, bloodelf_bloodwarder: { from: 'bloodelf', tex: 'g-bloodelf_bloodwarder' }, bloodelfcaster_novice: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_novice' }, bloodelfcaster_scryer: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_scryer' }, dragonhawk_phoenix: { from: 'dragonhawk', tex: 'g-dragonhawk_phoenix' }, ghoul_hyjal: { from: 'ghoul', tex: 'g-ghoul_hyjal' }, necromancer_shadowy: { from: 'necromancer', tex: 'g-necromancer_shadowy' },
  // The Black Temple's coats, picked by zone (view.ts ZONE_COATS).
  naga_coilskar: { from: 'naga', tex: 'g-naga_coilskar' }, waterelemental_aqueous: { from: 'waterelemental', tex: 'g-waterelemental_aqueous' }, felorc_shadowmoon: { from: 'felorc', tex: 'g-felorc_shadowmoon' }, felorccaster_dragonmaw: { from: 'felorccaster', tex: 'g-felorccaster_dragonmaw' }, broken_ashtongue: { from: 'broken', tex: 'g-broken_ashtongue' }, brokenseer_ashtongue: { from: 'brokenseer', tex: 'g-brokenseer_ashtongue' }, banshee_soul: { from: 'banshee', tex: 'g-banshee_soul' }, succubus_pain: { from: 'succubus', tex: 'g-succubus_pain' }, satyrrogue_boneslicer: { from: 'satyrrogue', tex: 'g-satyrrogue_boneslicer' }, satyrrogue_defiler: { from: 'satyrrogue', tex: 'g-satyrrogue_defiler' }, bloodelfcaster_battlemage: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_battlemage' }, bloodelfcaster_archon: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_archon' },
  // Zul'Aman's and the Sunwell's coats, picked by zone (view.ts ZONE_COATS).
  gurubashi_amani: { from: 'gurubashi', tex: 'g-gurubashi_amani' }, gurubashaxe_amani: { from: 'gurubashaxe', tex: 'g-gurubashaxe_amani' }, hakkaripriest_amani: { from: 'hakkaripriest', tex: 'g-hakkaripriest_amani' }, hakkaripriest_flame: { from: 'hakkaripriest', tex: 'g-hakkaripriest_flame' }, gurubashberserker_amani: { from: 'gurubashberserker', tex: 'g-gurubashberserker_amani' }, bloodelf_sunblade: { from: 'bloodelf', tex: 'g-bloodelf_sunblade' }, bloodelf_shadowsword: { from: 'bloodelf', tex: 'g-bloodelf_shadowsword' }, bloodelfcaster_sunblade: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_sunblade' }, bloodelfcaster_shadowsword: { from: 'bloodelfcaster', tex: 'g-bloodelfcaster_shadowsword' }, arcaneguard_sunblade: { from: 'arcaneguard', tex: 'g-arcaneguard_sunblade' }, dragonhawk_sunblade: { from: 'dragonhawk', tex: 'g-dragonhawk_sunblade' }, corehound_cataclysm: { from: 'corehound', tex: 'g-corehound_cataclysm' }, deathwatcher_chaos: { from: 'deathwatcher', tex: 'g-deathwatcher_chaos' }, homunculus_volatile: { from: 'homunculus', tex: 'g-homunculus_volatile' },
  // the Obsidian Sanctum's twilight whelps, picked by zone (view.ts ZONE_COATS).
  whelp_twilight: { from: 'whelp', tex: 'g-whelp_twilight' },
  // Ulduar's faceless, picked by zone (view.ts ZONE_COATS).
  faceless_horror: { from: 'faceless', tex: 'g-faceless_horror' },
  // the Trial of the Crusader's demons, picked by zone (view.ts ZONE_COATS).
  shivarra_pain: { from: 'shivarra', tex: 'g-shivarra_pain' }, infernal_felflame: { from: 'infernal', tex: 'g-infernal_felflame' },
  scarab_spire: { from: 'scarab', tex: 'scarab-spire' },
  wargolem_iron: { from: 'wargolem', tex: 'wargolem-iron' }, wargolem_stone: { from: 'wargolem', tex: 'wargolem-stone' }, wargolem_black: { from: 'wargolem', tex: 'wargolem-black' },
  lasher_green: { from: 'lasher', tex: 'lasher-green' }, lasher_gold: { from: 'lasher', tex: 'lasher-gold' },
  bogbeast_magicbound: { from: 'bogbeast', tex: 'bogbeast-magicbound' }, // (Borean Tundra's, in purple leaves)
  borer_red: { from: 'borer', tex: 'borer-red' }, borer_teal: { from: 'borer', tex: 'borer-teal' }, borer_green: { from: 'borer', tex: 'borer-green' }, // (the borers' coats, picked by zone: `coatOf` in view.ts)
  // (the dragonspawn's flights: the green is the model's own, the rest re-coloured, picked by zone: `coatOf` in view.ts)
  dragonspawn_red: { from: 'dragonspawn', tex: 'dragonspawn-red' }, dragonspawn_blue: { from: 'dragonspawn', tex: 'dragonspawn-blue' }, dragonspawn_black: { from: 'dragonspawn', tex: 'dragonspawn-black' }, wyrmkin_red: { from: 'wyrmkin', tex: 'wyrmkin-red' }, wyrmkin_blue: { from: 'wyrmkin', tex: 'wyrmkin-blue' }, wyrmkin_black: { from: 'wyrmkin', tex: 'wyrmkin-black' }, scalebane_red: { from: 'scalebane', tex: 'scalebane-red' }, scalebane_blue: { from: 'scalebane', tex: 'scalebane-blue' }, scalebane_black: { from: 'scalebane', tex: 'scalebane-black' },
  blackdrakonid: { from: 'drakonid', tex: 'drakonid-black' }, // (Rage Talon Dragonspawn: the drakonid re-coloured, 2026-12-17)
  blackflamecaller: { from: 'drakonidcaster', tex: 'drakonidcaster-black' }, // (Rage Talon Fire Tongue: the drakonidcaster re-coloured, 2026-12-17)
  frostsaber: { from: 'tiger', tex: 'bigcat-frost' }, // (Frostsaber: the tiger re-coloured, 2026-12-17)
  deadfurbolg: { from: 'furbolg', tex: 'furbolg-deadwood' }, // (Deadwood Warrior: the furbolg re-coloured, 2026-12-17)
  // The zones' guardians (docs/guardians.md): a mob's body in the coat of the elite it's drawn from (scripts/guardian_tints.py).
  stitches: { from: 'abomination', tex: 'g-stitches' }, bangalash: { from: 'tiger', tex: 'g-bangalash' }, arugalson: { from: 'worgen', tex: 'g-arugalson' }, fozruk: { from: 'giant', tex: 'g-fozruk' },
  mosh: { from: 'trex', tex: 'g-mosh' }, vagash: { from: 'yeti', tex: 'g-vagash' }, margol: { from: 'thunderlizard', tex: 'g-margol' }, arikara: { from: 'windserpent', tex: 'g-arikara' }, arrachea: { from: 'kodo', tex: 'g-arrachea' },
  brumeran: { from: 'chimaera', tex: 'g-brumeran' }, oakenscowl: { from: 'treant', tex: 'g-oakenscowl' }, besseleth: { from: 'spiderlurker', tex: 'g-besseleth' }, murkdeep: { from: 'murloc', tex: 'g-murkdeep' }, edana: { from: 'harpy', tex: 'g-edana' },
  crystalbark: { from: 'treant', tex: 'g-crystalbark' }, perobas: { from: 'worgen', tex: 'g-perobas' }, thelzan: { from: 'araj', tex: 'g-thelzan' }, ursoc: { from: 'bear', tex: 'g-ursoc' }, drakuru: { from: 'mossflayer', tex: 'g-drakuru' }, krush: { from: 'trex', tex: 'g-krush' }, timelost: { from: 'protodrake', tex: 'g-timelost' }, blackknight: { from: 'trialknight', tex: 'g-blackknight' }, vyragosa: { from: 'drake', tex: 'g-vyragosa' }, archavon: { from: 'stonewatcher', tex: 'g-archavon' }, boglash: { from: 'marshstrider', tex: 'g-boglash' }, terokk: { from: 'arakkoa', tex: 'g-terokk' }, dimensius: { from: 'voidwalker', tex: 'g-dimensius' }, // (Northrend's)
  foereaper: { from: 'harvestgolem', tex: 'g-foereaper' }, sooty: { from: 'bear', tex: 'g-sooty' }, maggoteye: { from: 'gnoll', tex: 'g-maggoteye' }, zaricotl: { from: 'vulture', tex: 'g-zaricotl' }, volchan: { from: 'giant', tex: 'g-volchan' },
  twinmage: { from: 'ogremage', tex: 'g-twinmage' }, sharptalon: { from: 'hippogryph', tex: 'g-sharptalon' }, zalazane: { from: 'trollhexer', tex: 'g-zalazane' }, emberstrife: { from: 'drake', tex: 'g-emberstrife' }, deathclasp: { from: 'scorpid', tex: 'g-deathclasp' },
  azuregos: { from: 'malygos', tex: 'g-azuregos' }, banehollow: { from: 'dreadlord', tex: 'g-banehollow' }, mutanus: { from: 'murloc', tex: 'g-mutanus' }, eranikus: { from: 'keristrasza', tex: 'g-eranikus', ghost: true }, alzzin: { from: 'satyr', tex: 'g-alzzin' },
  balnazzar: { from: 'dreadlord', tex: 'g-balnazzar' }, wyrmthalak: { from: 'scalebane', tex: 'scalebane-black' }, somnus: { from: 'keristrasza', tex: 'g-somnus' },
  blackwyrm: { from: 'wyrm', tex: 'wyrm-black' }, // (the Burning Steppe' Ember Wyrm black, to match his brood: Steve 2026-12-17)
};
// (the other sex of a figure stands as tall as its race's own men or women: the Knight's figure is the men's height, the Rogue's the women's)
for (const race of ['', '_dwarf', '_nightelf', '_deathless', '_orc', '_troll', '_gnome', '_tauren', '_draenei', '_bloodelf'] as const) {
  HEIGHT[`knight${race}_f`] = HEIGHT[`rogue${race}`]; HEIGHT[`rogue${race}_m`] = HEIGHT[`mage${race}_m`] = HEIGHT[`knight${race}`]; HEIGHT[`mage${race}_f`] = HEIGHT[`mage${race}`];
}

for (const [k, c] of Object.entries(CAMP_COATS)) HEIGHT[k as ModelKey] ??= HEIGHT[c.from]; // (a camp's own coat stands as tall as its body)

/** What's kept of a model once it's in: not the loader's parser, which holds on to the whole file. */
type Model = Pick<GLTF, 'scene' | 'animations'>;
const kept = (g: GLTF): Model => ({ scene: g.scene, animations: g.animations });
const loaded = new Map<ModelKey, Model>();
/** The townsfolk: loaded when a run starts (not with the rest, to keep the first load short). */
export type FolkKey = RaceFolk | DressedFolk;
/** The other Alliance races' heroes as quest givers (the races' figures without weapons: scripts/build-models.mjs). */
type RaceFolk = `folk_${'knight' | 'rogue' | 'mage'}_${'dwarf' | 'gnome' | 'nightelf'}` | 'folk_mage_human';
/** The townsfolk in medieval clothes (scripts/blender/townsfolk.py): an outfit on a race's figure. */
type DressedFolk = `folk_${'man' | 'worker' | 'cook' | 'elder' | 'guard' | 'goodwife' | 'woman' | 'lady' | 'lass' | 'flyer' | 'flywoman' | 'northflyer' | 'greenflyer' | 'redflyer' | 'snowflyer' | 'argent' | 'argentwoman'}_${People}` | 'folk_guard_broken' | EbonFolk | `folk_${string}_${People}`;
/** Death's Breach's: a race's own Knight, dressed by the game in the plate a Death Knight starts in (folk.ts). */
type EbonFolk = `folk_ebon_${People}`;
/** How tall each race's townsfolk stand (m): their heroes' heights. */
/** How tall a model stands in the game (m). */
export const heightOf = (k: ModelKey) => HEIGHT[k];
/** The rare elites' models (src/engine/rares.ts): their kind's, its atlas swapped for models/r-<name>.webp (scripts/rares/coats.py).
 *  Fetched only when one's about. */
const RARE_KINDS = new Map<ModelKey, ModelKey>();
export function rareModel(kind: ModelKey, name: string, ghost = false, mane?: number, plain = false): ModelKey {
  if (plain && !ghost) return kind;
  const tex = rareCoat(name), k = tex as ModelKey;
  if (!RARE_KINDS.has(k)) { RARE_KINDS.set(k, kind); TINTS[k] = { from: TINTS[kind]?.from ?? kind, tex: plain ? '' : tex, ghost, mane }; }
  return k;
}
/** Whose shape a model is: a coat's own body, else itself. */
/** Everything a model's drawn from: its file, and the coat over it (bossPictures.test.ts). */
export const madeFrom = (k: ModelKey): { file: string; coat?: (typeof TINTS)[ModelKey] } => ({ file: TINTS[k]?.from ?? k, coat: TINTS[k] });
export const shapeUnder = (k: ModelKey): string => TINTS[k]?.from ?? k;
export const FOLK_HEIGHT: Record<string, number> = { dwarf: 1.6, gnome: 1.45, nightelf: 2.0, goblin: 1.5, highelf: 1.98, draenei: 2.2, broken: 2.0, orc: 1.95, troll: 2.1, tauren: 2.3, deathless: 1.85, naaru: 3.4 };
const folkLoads = new Map<FolkKey, Promise<void>>();
/** Load the townsfolk models a town needs (each once). */
export function loadFolk(_base: string, keys: FolkKey[]): Promise<void> {
  return Promise.all([...new Set(keys)].map(k => {
    let p = folkLoads.get(k);
    if (!p) {
      const ebon = /^folk_ebon_(\w+)$/.exec(k)?.[1];
      p = gltfLoader.loadAsync(asset(`models/${ebon ? ebon === 'human' ? 'knight' : `knight_${ebon}` : k}.glb`)).then(async g => {
        await faced(k, g); await bearded(k, g.scene); await barbered(k, g.scene); if (TONGUES[k]) addTongue(g.scene, TONGUES[k]);
        for (const clip of g.animations) clip.tracks = clip.tracks.filter(tr => !/^head\.scale$/i.test(tr.name)); // (as the heroes')
        if (people(k) === 'deathless') { gnaw(g.scene); addBones(g.scene, builtAs(k)!); }
        figureHeights(g.scene); if (!ebon) { joinParts(g.scene); meld(g.scene); } build(k, g);
        loaded.set(k, kept(g));
      }).catch(() => { folkLoads.delete(k); });
      folkLoads.set(k, p);
    }
    return p;
  })).then(() => undefined);
}

/** Less chunky than the packs' own proportions: smaller heads, and bodies a little taller and slimmer. */
export const PROPORTIONS = { head: 0.65, tall: 1.06, slim: 0.9 };

/** The build (physique.ts) of whoever stands on a player's body: a hero, a boss or a townsman. */
const BODY = new Map(Object.entries(WEARS).flatMap(([body, l]) => l.map(k => [k, body] as const)));
/** (a townswoman, by her dress) */
const WOMAN = /^rogue|^mage$|wife|woman|lady|lass|^(jaina|emma|archesonus|tyrande|magatha|sylvanas|anya|ishanah|liadrin|haris|vereesa|modera|breanni)$/;
function builtAs(k: ModelKey): Build | null {
  const [, dress, people] = /^folk_([a-z]+)_([a-z]+)$/.exec(k) ?? [];
  if (dress) return /_(broken|naaru)$|_jonathan_/.test(k) ? null : buildOf(people, WOMAN.test(dress));
  const h = heroOf(BODY.get(k) ?? k);
  return h && buildOf(h.race, h.woman, h.other);
}
/** Whether its elbows and knees are bare bone (barebones.ts): the Undead's, and theirs alone among those on their body whom WoW drew as one of them. */
const boned = (k: ModelKey) => people(k) === 'deathless' || heroOf(BODY.get(k) ?? k)?.race === 'deathless' && !UNBONED.has(k);
const people = (k: string) => /^folk_[a-z]+_([a-z]+)$/.exec(k)?.[1];
/** Their boots come up over the knee's gap: its bone is modelled standing in them. */
const KNEED = new Set<ModelKey>(['marauderman', 'marauderwoman']);
const UNBONED = new Set<ModelKey>(['falric', 'marwyn', 'gandling', 'heigann', 'eva', 'unyieldingfootman', 'deathknight', 'duskdoomsayer', 'teron']);
/** Those see-through under a shut helm: a face there would show through it. */
const SHUT = new Set<ModelKey>(['cursedmarine']);
/** Whose face it has (faces.ts): its people's. */
const faced = (k: ModelKey, g: GLTF) => {
  const [, dress, people] = /^folk_([a-z]+)_([a-z]+)$/.exec(k) ?? [];
  if (/_(broken|naaru)$|_jonathan_/.test(k)) return Promise.resolve(); // (no player's figure)
  if (dress) return dress === 'ebon' ? wearMask(g.scene, people) : wearMask(g.scene, people, WOMAN.test(dress), true, undefined, FEATURED[k]);
  const body = BODY.get(k), h = heroOf(body ?? k);
  return h && !SHUT.has(k) ? wearMask(g.scene, h.race, h.woman, !!body, BURNING[k], FEATURED[k]) : Promise.resolve();
};
const build = (k: ModelKey, g: GLTF) => { const b = builtAs(k); if (b && BODY.has(k)) settle(g.scene, b); if (b) shape(g.scene, g.animations, b); };

/** Every model's GLB, loaded once (and its tinted copies made once their source and atlas are in). */
const gltfLoader = modelLoader();
/** A model outside the list, such as a class set's (tierSets.ts). */
export const loadGltf = (path: string) => gltfLoader.loadAsync(asset(path));
const loads = new Map<ModelKey, Promise<void>>();
const tintTextures = new Map<string, Promise<THREE.Texture>>();
function loadOne(k: ModelKey): Promise<void> {
  let p = loads.get(k);
  if (p) return p;
  const t = TINTS[k];
  p = t ? loadOne(t.from).then(async () => {
    // The tinted ones: the source's scene copied, each textured material given the tribe's atlas.
    if (t.tex && !tintTextures.has(t.tex)) tintTextures.set(t.tex, new THREE.TextureLoader().loadAsync(asset(`models/${t.tex}.webp`)));
    const tex = t.tex ? await tintTextures.get(t.tex)! : null, src = loaded.get(t.from)!, scene = cloneSkinned(src.scene);
    scene.traverse(o => {
      const m = o as THREE.Mesh;
      if (!m.isMesh || (t.only && m.name !== t.only && m.parent?.name !== t.only)) return;
      const swap = (x: THREE.Material) => {
        const c = (x as THREE.MeshStandardMaterial).clone(), map = c.map;
        if (c.userData.face) { if (tex) complexion(c, tex); if (COOL_EYED.has(k)) c.userData.face = { ...c.userData.face, shine: false, eyes: undefined }; if (c.name === 'face') { if (t.ghost) c.name += '_ghost'; return c; } } // (the face keeps its painting: only the skin's shade goes by the coat)
        if (tex && map && !/_(kit|mane)$/.test(c.name)) { const tx = tex.clone(); tx.flipY = map.flipY; tx.colorSpace = map.colorSpace; tx.wrapS = map.wrapS; tx.wrapT = map.wrapT; tx.channel = map.channel; tx.offset.copy(map.offset); tx.repeat.copy(map.repeat); tx.rotation = map.rotation; tx.needsUpdate = true; if (c.emissiveMap?.source === map.source) c.emissiveMap = tx; c.map = tx; } // (its glow off the same atlas)
        else if (tex && c.userData.beardAt) c.color.copy(hairOf(tex, c.userData.beardAt) ?? c.color); // (his beard, in the coat's own)
        else if (t.mane !== undefined && /_mane$/.test(c.name)) c.color.set(t.mane);
        else if (t.kit !== undefined && /_kit$/.test(c.name)) { c.map = null; c.color.set(t.kit); }
        else if (t.glow !== undefined && /_glow$/.test(c.name)) { c.color.set(t.glow); c.emissive.set(t.glow); }
        if (t.ghost) { c.name += '_ghost'; if (t.ghost !== true) c.userData.sheer = t.ghost; }
        return c;
      };
      m.material = Array.isArray(m.material) ? m.material.map(swap) : swap(m.material);
    });
    loaded.set(k, { ...src, scene: scene as THREE.Group });
  }) : gltfLoader.loadAsync(asset(`models/${k}.glb`)).then(async g => {
    await faced(k, g); await bearded(k, g.scene); await barbered(k, g.scene); if (TONGUES[k]) addTongue(g.scene, TONGUES[k]);
    // The head's size is ours to set (PROPORTIONS), so drop the clips' scale keys for the head bone.
    for (const clip of g.animations) clip.tracks = clip.tracks.filter(tr => !/^head\.scale$/i.test(tr.name));
    // (The mounts' tack, both sides' in the model: mounts.ts.)
    g.scene.traverse(o => { if (/^tack_/.test(o.name)) o.visible = false; });
    if (boned(k)) { gnaw(g.scene, !KNEED.has(k)); addBones(g.scene, builtAs(k)!); }
    if (HERO.test(k)) tuckHero(g.scene);
    figureHeights(g.scene); // (for the painted grain and shading: paint.ts)
    if (!HERO.test(k) && !/^mount/.test(k)) { joinParts(g.scene); meld(g.scene); } // (a hero's parts are put on and off, and a mount's tack)
    build(k, g);
    loaded.set(k, kept(g));
  });
  p = p.catch(() => { loads.delete(k); }); // (offline or a bad fetch: asked for again next time it's wanted)
  loads.set(k, p);
  return p;
}

/** What has to be in before anything's drawn, besides the heroes being played: the weapons and the gryphon. */
const CORE: ModelKey[] = ['gryphon', 'blade', 'axe', 'staff', 'arrow'];
/** Is this model in, to draw now? */
export const ready = (k: ModelKey) => loaded.has(k);
/** The models kept for good: the heroes, weapons, pets and mounts asked for by `request`. The rest, the mobs', are fetched
 *  for the zone you're in and let go again once you've left it (`letGo`). */
const pinned = new Set<ModelKey>(CORE);
/** Ask for models (each once), to be kept. */
export const request = (keys: ModelKey[]) => Promise.all([...new Set(keys)].map(k => { pinned.add(k); return loadOne(k); })).then(() => undefined);
/** Ask for a mob's model, kept only while its kind's about (`letGo`). */
export const requestMob = (k: ModelKey) => loadOne(k);
/** Fetch these mobs' models a few at a time, so they're in before you meet them and don't hold up the frames. Asked again
 *  (another zone), what's left of the last list is dropped. */
let aheadN = 0;
export function requestAhead(keys: ModelKey[]) {
  const mine = ++aheadN, rest = [...new Set(keys)].filter(k => !loads.has(k));
  const next = (): Promise<void> => {
    const k = mine === aheadN ? rest.shift() : undefined;
    return k ? loadOne(k).then(() => new Promise<void>(r => setTimeout(r, 30))).then(next) : Promise.resolve();
  };
  for (let i = 0; i < 3; i++) void next();
}
/** Let go of the mobs' models but these: a phone hasn't the memory for every kind there is (fetched one and all in the
 *  background until 2026-12-24, over 1 GB once unpacked). A figure still standing goes on as it was; one wanted again
 *  comes from the app's own cache. */
export function letGo(keep: Iterable<ModelKey>) {
  const stay = new Set([...pinned, ...keep]);
  for (const k of [...stay]) { const from = TINTS[k]?.from; if (from) stay.add(from); } // (a tint shares its source's shapes)
  for (const k of [...loaded.keys()]) if (!stay.has(k) && !folkLoads.has(k as FolkKey)) { free(loaded.get(k)!.scene); loaded.delete(k); loads.delete(k); }
  const inUse = new Set([...loads.keys()].map(k => TINTS[k]?.tex));
  for (const t of [...tintTextures.keys()]) if (!inUse.has(t)) tintTextures.delete(t);
}
/** Let go of the townsfolk's models but these. */
export function letGoFolk(keep: Iterable<FolkKey>) {
  const stay = new Set(keep);
  for (const k of [...folkLoads.keys()]) if (!stay.has(k) && loaded.has(k)) { free(loaded.get(k)!.scene); loaded.delete(k); folkLoads.delete(k); }
}
/** A model's shapes and pictures off the graphics chip. */
function free(scene: THREE.Object3D) {
  scene.traverse(o => {
    const m = o as THREE.Mesh;
    if (!m.isMesh) return;
    m.geometry.dispose();
    for (const x of Array.isArray(m.material) ? m.material : [m.material]) for (const v of Object.values(x)) if ((v as THREE.Texture | null)?.isTexture) (v as THREE.Texture).dispose();
  });
}

/** Load the models. With `need` (the game's own start: Steve 2026-12-18, the loading screen took too long) only the core,
 *  the heroes in `extra` and the `need`ed ones (the mobs where he is) are fetched and waited for; any other is fetched
 *  when it's wanted (`requestMobs`, `requestAhead`): until it's in, it isn't drawn. Without `need` (the showcase, the clip
 *  checker) everything's waited for. */
export async function loadModels(_base: string, onProgress?: (done: number, total: number) => void, extra: ModelKey[] = [], need?: ModelKey[]) {
  const all = [...new Set([...KEYS, ...(Object.keys(TINTS) as ModelKey[]).filter(k => !/^(mount|pet)_/.test(k))])];
  const first = [...new Set(need ? [...CORE, ...extra, ...need] : [...all, ...extra])];
  for (const k of extra) pinned.add(k);
  let done = 0;
  await Promise.all([loadMoves(), ...first.map(k => loadOne(k).then(() => onProgress?.(++done, first.length)))]);
}

/** The races whose Mage is a woman in short hair, hard to tell from a man: one who's chosen to be a woman wears it long (`mage_f`). */
const LONG_HAIR = new Set<RaceId>(['human', 'nightelf', 'deathless']);
/** The model a class's character is drawn with: the Knight, the Rogue for the Archer (and the Rogue), KayKit's Mage for the Mage; as
 *  their race (scripts/blender/race.py) for any race but Human. */
export const figureOf = (cls: ClassId, race: RaceId = 'human', sex?: Sex): ModelKey => {
  const base = cls === 'archer' || cls === 'rogue' || cls === 'druid' ? 'rogue' : isCaster(cls) ? 'mage' : 'knight'; // (Priests, Warlocks and Shamans in the Mage's robes for now; the Paladin the Knight)
  const own = race === 'human' ? base : `${base}_${race}` as const;
  if (sex === 'she' && base === 'mage' && LONG_HAIR.has(race)) return `${own}_f`; // (one who never chose keeps her short hair)
  return !sex || sex === bornAs(cls) ? own : `${own}_${sex === 'she' ? 'f' : 'm'}`;
};
/** A character's own model, by their class, race and sex. */
export const figureFor = (p: { cls: ClassId; race?: string | null; sex?: string | null }): ModelKey => figureOf(p.cls, raceOf(p), p.sex === 'he' || p.sex === 'she' ? p.sex : undefined);

export interface Figure {
  root: THREE.Group; // positioned and turned by the game
  body: THREE.Object3D; // the model, scaled
  /** Which model, and how tall it stands (m). */
  key: ModelKey; tall: number;
  mixer: THREE.AnimationMixer;
  actions: Record<string, THREE.AnimationAction>;
  current: THREE.AnimationAction | null;
  materials: THREE.MeshStandardMaterial[];
  /** Called when a set it wears has come in after it was dressed (tierSets.ts), for a picture taken once to be taken again. */
  redressed?: () => void;
  /** How far it reaches from its feet's middle, arms and wings out (m): for leaving it out when it's off the screen (cull.ts). */
  reach: number;
  /** A clip on the upper body only, over `current` on the legs (swinging on the run: `runAndScrub`). */
  upper?: THREE.AnimationAction | null;
}

/** The box round what's shown of a model: the hidden gear it carries (every plate, leather and cloth set, a helm with a tall
 *  plume among them) is left out, or a bare hero would be shrunk to fit his tallest helmet. */
function shownBox(o: THREE.Object3D): THREE.Box3 {
  const box = new THREE.Box3();
  const walk = (x: THREE.Object3D) => {
    if (!x.visible) return;
    if ((x as THREE.Mesh).isMesh) box.union(new THREE.Box3().setFromObject(x, true)); // (a mesh's own children come in with it: KayKit's are bare)
    else x.children.forEach(walk);
  };
  walk(o);
  return box.isEmpty() ? new THREE.Box3().setFromObject(o, true) : box;
}

/** The heroes (every class and race, wherever they're drawn: in the world, on the character select's dais, on the paper
 *  doll and in the portraits) are seen closest, so their outlines are rounded out (tessellate.ts), once, on first use. */
const HERO = /^(knight|rogue|mage)(_[a-z]+)*$/, rounded = new Set<ModelKey>();

/** Each model's box as it stands (measured point by point through its bones, so once per model, not for every mob that
 *  comes into sight: a pack of ten used to stop the game while each was measured). */
const boxes = new Map<ModelKey, THREE.Box3>();

/** Done with a figure (its root off the scene): its skeletons' bone textures freed, which the graphics chip otherwise keeps for
 *  good, thousands of them after a few zones (the bot playtest, 2026-12-23). Its materials stay: letting the last of a kind
 *  go would build its shader again at the next one. */
export function freeFigure(root: THREE.Object3D) {
  root.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh) m.skeleton.dispose(); });
}

/** WoW's spirits of people: half of what's behind them shows, yet never their own far side through the near one: each part is laid into
 *  the depth alone first, in the same material, so it stands where the hills and its bones put it. */
export function haunt(body: THREE.Object3D) {
  const parts: THREE.Mesh[] = []; body.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh && !m.userData.depth) parts.push(m); });
  for (const m of parts) {
    const mats = [m.material].flat() as THREE.Material[]; for (const x of mats) { x.transparent = true; x.opacity = SPIRIT; x.depthWrite = true; }
    if (m.userData.haunted) continue;
    m.userData.haunted = true; m.renderOrder = 2;
    const d = m.clone(false); d.userData = { depth: true }; d.renderOrder = 1; d.castShadow = false;
    d.onBeforeRender = () => { for (const x of mats) x.colorWrite = false; }; d.onAfterRender = () => { for (const x of mats) x.colorWrite = true; };
    m.parent!.add(d);
  }
}
const SPIRIT = 0.55;

const lights = new Map<THREE.Texture | null, THREE.Material>();
/** Light itself on a model, added to what's behind it and never solid: a `_light` part is as bright as it's painted (black is nothing), a `_halo` ball brightest at its middle and gone at its rim. */
function lightOf(c: THREE.MeshStandardMaterial): THREE.Material {
  const halo = /_halo$/.test(c.name), was = !halo && lights.get(c.map); if (was) return was;
  const m = new THREE.MeshBasicMaterial({ name: c.name, map: c.map, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor, transparent: true, depthWrite: false, fog: false, side: halo ? THREE.FrontSide : THREE.DoubleSide });
  m.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('void main() {', 'varying float vFace; void main() {').replace('#include <project_vertex>', '#include <project_vertex>\nvFace = abs(dot(normalize(transformedNormal), normalize(-mvPosition.xyz)));');
    s.fragmentShader = s.fragmentShader.replace('void main() {', 'varying float vFace; void main() {').replace('#include <opaque_fragment>', `outgoingLight *= ${halo ? 'pow(vFace, 2.6)' : 'smoothstep(0.03, 0.25, vFace)'};\n#include <opaque_fragment>`); // (a leaf of light seen edge-on is no line)
    s.fragmentShader = s.fragmentShader.replace('#include <colorspace_fragment>', '#include <colorspace_fragment>\ngl_FragColor.a = max(gl_FragColor.r, max(gl_FragColor.g, gl_FragColor.b));'); // (over nothing, a picture's or the Collections screen's, only as solid as it's bright)
  };
  m.customProgramCacheKey = () => halo ? 'halo' : 'light';
  if (!halo) lights.set(c.map, m);
  return m;
}

export function makeFigure(key: ModelKey, height?: number): Figure {
  const g = loaded.get(key)!;
  if (HERO.test(key) && !rounded.has(key)) { tessellateScene(g.scene); rounded.add(key); }
  const body = cloneSkinned(g.scene);
  const materials: THREE.MeshStandardMaterial[] = [];
  body.traverse(o => {
    const m = o as THREE.Mesh;
    if (!m.isMesh) return;
    m.frustumCulled = false;
    m.castShadow = true;
    const list = (Array.isArray(m.material) ? m.material : [m.material]).map(x => {
      const c = (x as THREE.MeshStandardMaterial).clone();
      if (/_(light|halo)$/.test(c.name)) { m.castShadow = false; return lightOf(c); } // (light itself, such as a companion's flames or the glow round a spirit)
      if (/_glow$/.test(c.name)) return c; // (a glowing part, such as a caster's orb: keeps its light, and stays out of the hit flash)
      if (/_energy_lit$/.test(c.name)) { c.transparent = true; c.opacity = 0.85; } // (a body of light, such as the Highborne Apparition's: self-lit (the _lit rule below) and a little see-through)
      if (/_ghost$/.test(c.name)) { c.transparent = true; c.opacity = c.userData.sheer ?? 0.82; c.depthWrite = true; } // (a ghost's body, such as a banshee's: drawn a little see-through)
      if (/_clear$/.test(c.name)) { c.transparent = true; c.opacity = 0.5; c.depthWrite = true; } // (a clear drop, such as the Blood of Mam'toth: what hangs in it shows through)
      if (/_lit$/.test(c.name)) { c.userData.lit = c.emissiveIntensity; c.emissive = new THREE.Color(1, 1, 1); materials.push(c); return c; } // (a body that is its own light, such as a fire elemental's: keeps it, and still flashes brighter when hit)
      c.emissive = new THREE.Color(0, 0, 0);
      if (m.geometry.getAttribute('paintY')) paintFigure(c);
      materials.push(c);
      return c;
    });
    m.material = Array.isArray(m.material) ? list : list[0];
  });
  // Scale to height and stand on the floor (measured on this copy, the same way the healer game does). Characters are
  // measured before their head is shrunk, so the body keeps its size rather than growing to fill the height, then
  // stretched a little taller and slimmer (PROPORTIONS): athletic, not chunky.
  const kind = RARE_KINDS.get(key) ?? key, figure = TINTS[kind]?.from ?? kind;
  const own = builtAs(figure); // (drawn at the players' proportions)
  const want = height ?? HEIGHT[key];
  const root = new THREE.Group();
  let box = boxes.get(key);
  if (!box) {
    body.updateMatrixWorld(true); // (so a skinned mesh is measured posed by its bones: the FBX-converted vermin's skeletons carry a ×0.01 scale)
    boxes.set(key, box = shownBox(body));
  }
  const size = box.getSize(new THREE.Vector3()); let drawn = 1;
  if (want) {
    const tall = size.y || 1;
    const k = want / tall, ky = k * (own ? PROPORTIONS.tall : 1), kxz = k * (own ? PROPORTIONS.slim : 1);
    body.scale.set(body.scale.x * kxz, body.scale.y * ky, body.scale.z * kxz);
    body.position.y = -Math.max(box.min.y, own ? 0 : -Infinity) * ky; drawn = Math.max(ky, kxz);
  }
  if (own) body.traverse(o => { if ((o as THREE.Bone).isBone && /^head$/i.test(o.name)) o.scale.multiplyScalar(PROPORTIONS.head * own.head); });
  root.add(body); if (RARE_KINDS.has(key) && TINTS[key]?.ghost) haunt(body);
  const mixer = new THREE.AnimationMixer(body);
  const actions: Record<string, THREE.AnimationAction> = {};
  for (const clip of g.animations) actions[clip.name] = mixer.clipAction(clip);
  return { root, body, key, tall: want ?? size.y, mixer, actions, current: null, materials, reach: Math.max(2, size.length() * drawn) }; // (its box's whole diagonal: about twice what it fills standing, for a lunge, a fall or spread wings)
}

/** A plain prop (a weapon) to hang on a hand bone. */
export function makeProp(key: ModelKey): THREE.Object3D {
  return loaded.get(key)!.scene.clone(true);
}

export function attach(f: Figure, bone: string, prop: THREE.Object3D) {
  const b = f.body.getObjectByName(bone) ?? f.body.getObjectByName(bone.replace('.', '')); // (the loader drops dots from names)
  if (b) b.add(prop);
}

/** The KayKit rig's upper body (the loader drops the dots from bone names: upperarm.l is upperarml). */
const UPPER = /^(spine|chest|head|upperarm|lowerarm|wrist|hand|elbowIK|handIK)/;
/** A clip cut to the upper body's bones, or the rest (the legs and hips), made the first time it's asked for. */
function half(f: Figure, name: string, upper: boolean): THREE.AnimationAction | null {
  const key = `${name}|${upper ? 'upper' : 'legs'}`;
  if (f.actions[key]) return f.actions[key];
  const a = moveOf(f, name);
  if (!a) return null;
  const c = a.getClip();
  return f.actions[key] = f.mixer.clipAction(new THREE.AnimationClip(key, c.duration, c.tracks.filter(t => UPPER.test(t.name) === upper)));
}
/** Let the upper body go back to whatever the legs play. */
function dropUpper(f: Figure, fade: number) {
  if (f.upper) { f.upper.fadeOut(fade); f.upper = null; }
}

/** Running while a swing plays out: the legs loop `run`, the upper body is scrubbed through `clip` at `time` (as
 *  `scrub`). */
export function runAndScrub(f: Figure, run: string, runScale: number, clip: string, time: number, fade = 0.06) {
  const legs = half(f, run, false), up = half(f, clip, true);
  if (!legs || !up) { scrub(f, clip, time, fade); return; }
  legs.timeScale = runScale;
  if (f.current !== legs) {
    legs.reset().setLoop(THREE.LoopRepeat, Infinity).fadeIn(fade).play();
    const full = f.actions[run];
    if (f.current === full) legs.time = full.time; // (in step with the run it takes over from)
    f.current?.fadeOut(fade);
    f.current = legs;
  }
  if (f.upper !== up) {
    up.reset().setLoop(THREE.LoopOnce, 1);
    up.clampWhenFinished = true;
    up.fadeIn(fade).play();
    f.upper?.fadeOut(fade);
    f.upper = up;
  }
  up.timeScale = 0;
  up.time = Math.min(time, up.getClip().duration - 0.001);
}

/** Crossfade to a looping clip (does nothing if it's already playing). */
export function loop(f: Figure, name: string, fade = 0.15, timeScale = 1) {
  const a = moveOf(f, name);
  if (!a) return;
  dropUpper(f, fade);
  a.timeScale = timeScale;
  if (f.current === a) return;
  const was = f.current;
  a.reset().setLoop(THREE.LoopRepeat, Infinity).fadeIn(fade).play();
  if (was && was === f.actions[`${name}|legs`]) a.time = was.time; // (the legs kept their stride under a swing)
  f.current?.fadeOut(fade);
  f.current = a;
}

/** Play a clip once and hold its last frame. */
export function once(f: Figure, name: string, fade = 0.08, timeScale = 1) {
  const a = moveOf(f, name);
  if (!a) return;
  dropUpper(f, fade);
  a.reset().setLoop(THREE.LoopOnce, 1);
  a.clampWhenFinished = true;
  a.timeScale = timeScale;
  a.fadeIn(fade).play();
  if (f.current && f.current !== a) f.current.fadeOut(fade);
  f.current = a;
}

/** Drive a clip by hand: the game sets exactly which frame shows, so animation matches the combat timing. */
export function scrub(f: Figure, name: string, time: number, fade = 0.06) {
  const a = moveOf(f, name);
  if (!a) return;
  dropUpper(f, fade);
  if (f.current !== a) {
    a.reset().setLoop(THREE.LoopOnce, 1);
    a.clampWhenFinished = true;
    a.fadeIn(fade).play();
    f.current?.fadeOut(fade);
    f.current = a;
  }
  a.timeScale = 0;
  a.time = Math.min(time, a.getClip().duration - 0.001);
}

export function flash(f: Figure, amount: number, colour = 0xffffff) {
  for (const m of f.materials) {
    const lit = m.userData.lit as number | undefined;
    if (lit === undefined) { m.emissive.setHex(colour); m.emissiveIntensity = amount; continue; }
    m.emissive.setHex(amount > 0 ? colour : 0xffffff); m.emissiveIntensity = lit + amount;
  }
}
