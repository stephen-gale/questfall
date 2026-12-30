// What scripts/doorways.mjs can't tell from a model's shape: which door-sized faces aren't doorways, and what's inside each that is.
/** Door-sized faces that are something else (windows, water, thrones, crystals, a lamp room's glass). */
export const NOT = /_rim_|lm_waterfall|frock|obsidian|black_crag|crystal|shard|_ft_|ruby_tree|naaru|bonfire|coilfang|dalaran_dome|eldarath_temple|flag_|sindragosa|da_church|stonewrought_dam|kiljaeden|telhamat|telredor|dark_temple|tuskarr_shore|coldarra_arch|necropolis_float|ulduar_city|ice_|geyser|engine_shaft|totems_|fel_pits|guldan|azure_|frozen|fallen_|dragon_cave|aggonar|_bones|mangrove|chimaera|lm_if_forge|marsh_giants|area_fifty|ogrila|niffelem|lm_ex_banner|nether_forge$|bone_|lm_uc_bank|sporeggar/;
/** The dungeons' pieces with a way through or a cell behind bars (the rest of their door-sized faces are windows, fires and statues). */
export const HALLS = /^dg_(bfu_wall_c|hfr_wall_c|shh_wall_c|mag_gate|vlh_wall_c|stk_wall_a|nax_pen|dtk_perch|dtk_serpents|dmn_tent|hfr_tent|rfc_tent|gno_tunnel|hyj_hold|rfk_shaft|rfk_warlord|shh_sewer|smg_mausoleum|ssc_den|stl_bastion|stl_burnt|stl_crusaders|grl_huts|rub_door|azn_gate|cul_gate|icc_fester|icc_rot|nax_maw|tcr_(alliance|horde|racks|cages|pit|twins|wall_f)|std_(anastari|maleki|nerub)|sw_(wall_b|wall_d|plaza|eclipse))$/;
/** Ways to somewhere else: their light turns. */
export const PORTAL = /^(lm_(dark|demon|dream)_portal|dg_(auc_gate|mnt_portal|shl_portal|eye_dial|st_dreamers|bt_refectory|kz_summon|bmo_portal|dmw_portal|vlh_blueportal|shl_voidrift|sw_voidrift|osa_portal))$/;
/** What's underfoot inside: 0 flagstones, 1 boards, 2 bare earth. */
export const EARTH = /cave|_den|mine|mound|hive|burrow|logs|grizzled|gruul|dreadmist|_maw|rock|peak|hollow|razorfen|thorns|tunnel|shaft|sewer|cragden|barrow|hide|hut|tent|tepee|yurt|gromgol|garadar|maghar|camp|frostmane|taurajo|halaa|quilboar|jaedenar|raptor/;
export const BOARDS = /home|farm|lodge|tavern|inn|barn|stead|mill|abbey|hamlet|hall|barrack|hold|market|tower|goblin|gnome|kromgar|raceway|zeppelin|zeptower|keep|cottage|village|pt_/;
export const STONE = /stonewatch|fenris|tiragarde|azora|ilgalar|if_|dl_|sm_|uc_|ex_|sh_|spire|temple|monastery|mausoleum|crypt|kirinvar|cursed|shadowfang|goth|brill|abbey|chapel|gate|watchtower|hearthglen|alterac|t_sanctum|falcon|firewing|winter_|wyrmrest|warsong|iron|sw_/;
/** The light inside: nobody home (caves, ruins, cells), the Scourge's cold blue, or a hearth's. */
export const DARK = /cave|mine|tunnel|hollow|burnt|ruin|thorns|razorfen|maraudon|dam|cursed|alterac|monastery|mausoleum|crypt|barrow|grizzled|_den|dreadmist|hive|gruul|rock|broken|deathknell|tranquil|wall_|_pen|sewer|shaft|peak|greymane|shadowfang|homestead|barn|taurajo|sw_tram|sw_stockade/;
export const COLD = /angrathar|icecrown|saronite|enkilah|scourge|shadow_vault|necropolis|nerubian/;
/** Where the rules find the wrong face: the doorway as it is (the Dream's gate: its whole pool). */
export const FIXED = { lm_dream_portal: [{ x: 0, y: 0.05, z: 0.45, nx: 0, nz: 1, w: 2.6, h: 2.45, floor: 3, glow: true, col: [0.33, 1, 0.78] }],
  // (The elves' tents: a flap's gap, narrowing to its top.)
  ...Object.fromEntries([['netent', 1.25, 4.2], ['netentw', 1.75, 4]].map(([id, r, h]) => [`lm_pt_${id}`, [{ x: 0, y: 0, z: r * 1.27, nx: 0, nz: 1, w: r * 0.72, h: h * 0.5, floor: 2, glow: false }]])) };
