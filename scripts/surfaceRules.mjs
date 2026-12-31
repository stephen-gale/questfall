// What scripts/surfaces.mjs can't tell from a model's shape.
/** Level sheets that aren't liquid (painted floors, runes, trays, lids), by model. */
export const DRY = /submarine|^dg_[a-z]+_(floor|inlay|wall|low|col)|^lm_bridge_|banner|_glyph|_rune|_seal|_dial|kr_planter/;
/** Pools lie on the ground in these: whatever's blue and level higher up is a tent or a lamp. */
export const LOW = /od_fen|^lm_(odesyus|crashsite|nightcamp|valaar|murlochuts)/;
/** Sheets that don't glow but are water all the same: only in these. */
export const WET = /pool|fountain|lake|well|water|moonshrine|askar|falls|hydra|cistern|pump|oasis|shore|landing|thandol|bridge|dam$|geyser|sindragosa|spring|quagmire|condenser|font|tuskarr|element_rock|wolf|garden|prison|cloister|lurker|hydross|gahz|sewer|drip|kr_|org_|hor_|bfd_|tauren|gyro|sarevess|akumai|lynx|eggs|tarpit|tar_pit|farstriders_enclave|bloodsanctum_moon|nightcamp|murlochuts|valaar|odesyus|crashsite|sunsail|od_fen|helmsbed/;
/** Whose water is only a trough's. */
export const TROUGH = /stable|husmith/;
/** Black level faces that are drops, not floors, by model: the walls' colour, how deep (m; 0: no bottom), and whether its sides are square. */
const STONE = 0x9e8fa2, EARTH = 0x8a6242;
export const PIT = {
  dg_aqt_maw: [STONE, 0], dg_aqt_mouth: [STONE, 0], dg_aqt_lair_cthun: [STONE, 0], dg_st_pit: [0x8c9c74, 0], dg_ulr_lair_yogg: [0x7c9a72, 0], dg_nax_grate: [0x86789a, 3.2], dg_brd_ring: [0xa07858, 2.6, 1],
  lm_shadow_hold: [0x84709c, 0], lm_engine_shaft: [0xa89c88, 0],
  dg_std_grave: [EARTH, 1.3, 1], dg_smg_grave_c: [EARTH, 1.3, 1], dg_smg_champion: [0xb0a484, 1.1, 1], dg_mnt_sarcophagus: [0x6c9ca0, 1.1, 1], dg_sch_vault: [0x9c948c, 1, 1], dg_ahk_kings: [0x6c9490, 0.8, 1], dg_ahk_sarcophagi: [0x6c9490, 0.8, 1],
};
/** Black sheets that are pools of tar. */
export const TAR = /^lm_tar_pit$/;
/** Whose upright glowing sheets aren't panes of glass. */
export const NOT_PANES = /crystal|shard|totem|spine|ogrila|column|naaru|rift|portal|torch|brazier|fire|stele|rune|axis|dg_aqt|dg_vlh|gilded|sanctum$|summon|banner|pt_tel(crates|stall|gems)/;
/** Fires that aren't fire's colour and are modelled as plain cones. */
export const COLD_FIRE = /coldfire|fel_circle|fel_pits|wraith_stones|org_den|org_lodge_mage|legion|demon_portal|brazier|torch|pyre|fangpit|nozronn/;
/** Glowing points that look like flames and are stone, ice or crystal, or lava running down a slope. */
export const COLD_STONE = /crystal|shard|torch_ice|icicle|_ice|spike|naaru|tempest_ship|saronit|ruby|titanbridge|waygate|mamcrater|netherwingmine|fire_plume|pt_tel(?!brazier)/;
/** Models that hold slime, lava or the like in something. */
export const HELD = /slime|slag|vent|ooze|lair|lava|barracks|pits|vat|cauldron|bloom|forge|trough|noxxion|sludge|goo|blood|font|gutter|canal|irontree|fleshwerks|pl_reliquary/;
/** Whose fires are leaning tongues, twisted as they go up: the kit's own shape for flames isn't there to know them by (the torches left out hold crystals). */
export const BLAZE = /^lm_od_(conflagration|deathsrise)|^dg_(?!(aqr|arc|bot|eye|mar|mec|nex|tk|vau)_torch)\w*(fire|pyre|burn|brush|embers|brazier|firebowls?|hearth|torch|forge)/;
