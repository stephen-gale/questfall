// What scripts/surfaces.mjs can't tell from a model's shape.
/** Level sheets that aren't liquid (painted floors, runes, trays, lids), by model. */
export const DRY = /^dg_[a-z]+_(floor|inlay|wall|low|col)|banner|_glyph|_rune|_seal|_dial/;
/** Sheets that don't glow but are water all the same: only in these. */
export const WET = /pool|fountain|lake|well|water|moonshrine|askar|falls|hydra|cistern|pump|oasis|shore|landing|thandol|bridge|dam$|geyser|sindragosa|spring|quagmire|condenser|font|tuskarr|element_rock|wolf|garden|prison|cloister|lurker|hydross|gahz|sewer|drip|kr_|org_|hor_|bfd_|tauren|gyro|sarevess|akumai|lynx|eggs|tarpit|tar_pit/;
/** Black level faces that are drops, not floors. */
export const PIT = /^(dg_aqt_maw|dg_aqt_mouth|dg_aqt_lair_cthun|dg_st_pit)$/;
/** Whose upright glowing sheets aren't panes of glass. */
export const NOT_PANES = /crystal|shard|totem|spine|ogrila|column|naaru|rift|portal|torch|brazier|fire|stele|rune|axis|dg_aqt|dg_vlh|gilded|sanctum$|summon|banner/;
/** Fires that aren't fire's colour and are modelled as plain cones. */
export const COLD_FIRE = /coldfire|fel_circle|fel_pits|wraith_stones|org_den|org_lodge_mage|legion|demon_portal|brazier|torch|pyre/;
/** Glowing points that look like flames and are stone, ice or crystal. */
export const COLD_STONE = /crystal|shard|torch_ice|icicle|_ice|spike|naaru|tempest_ship|saronit|ruby/;
/** Models that hold slime, lava or the like in something. */
export const HELD = /slime|slag|vent|ooze|lair|lava|barracks|pits|vat|cauldron|bloom|forge|trough|noxxion|sludge|goo|blood|font|gutter|canal/;
