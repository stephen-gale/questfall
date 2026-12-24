// Northrend's dungeons, furnished room by room (dungeons.ts says what each word means; models: scripts/blender/dg_northrend.py
// and dg_ulduar.py; the rooms: scripts/wow-maps/northrend/dungeons.txt).
import type { Dress } from './dungeons';
import type { ZoneId } from './maps';

export const NORTH_DRESS: Partial<Record<ZoneId, Dress>> = {
  // ---- Utgarde ----
  utgardekeep: {
    code: 'utk', build: 'halls', pillars: 5, bits: [['bones', 0.02], ['barrels', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['barrels', 0.08], ['rack', 0.05]] },
    rooms: [
      [['The Furnace of Hate'], { set: [['anvil', 4, 4, 1, 2, 'any']], second: 'edge', walls: 'aab', by: [['rack', 0.18], ['barrels', 0.08]] }],
      [['The Dragonflayer Pens', 'The Drake Walk', 'The Worg Post'], { set: [['cage', 5, 4, 1, 1]], walls: 'a', by: [['cage', 0.14], ['bones', 0.14]] }],
      [['The Njorn Stair', 'The Nidvar Stair', "Skarvald's Hall"], { set: [['feast', 5, 5, 2, 2]], second: 'strip', walls: 'abc', by: [['barrels', 0.12], ['furs', 0.08]] }],
      [["The Reavers' Hall", 'The Upper Stair', 'The Keep Crossing'], { set: [['fire', 6, 6, 3, 3]], second: 'strip', walls: 'bbca', by: [['rack', 0.14], ['furs', 0.06]] }],
      [['The Frozen Tunnel', 'The Broken Tunnel', 'The Fallen Gallery'], { walls: 'a', by: [['bones', 0.2]] }],
      [["Tyr's Terrace", "Ingvar's Rest"], { second: 'edge', walls: 'bbc', by: [['rack', 0.1]] }],
    ],
  },
  utgardepinnacle: {
    code: 'utp', build: 'halls', pillars: 5, bits: [['snow', 0.03], ['bones', 0.012]],
    plain: { second: 'spots', walls: 'aabc', by: [['barrels', 0.06], ['snow', 0.06]] },
    rooms: [
      [['The Ruined Court', "The Eagle's Eye", "The Raven's Watch"], { set: [['snow', 4, 4, 1, 2, 'any']], walls: 'aab', by: [['snow', 0.22], ['rack', 0.06]] }],
      [['The Observance Hall', "The Fanatics' Hall", 'The Upper Landing'], { set: [['fire', 6, 6, 3, 3]], second: 'strip', walls: 'bbca', by: [['furs', 0.08], ['rack', 0.08]] }],
      [['The Trophy Hall', "The Hunters' Stair", 'The Lower Landing'], { set: [['feast', 5, 6, 2, 2]], second: 'edge', walls: 'ab', by: [['furs', 0.16], ['bones', 0.1]] }],
      [["The King's Hoard"], { set: [['gold', 3, 4, 1, 1, 'any']], second: 'all', walls: 'bbc', by: [['gold', 0.3]] }],
      [["Ymiron's Seat", "The Necromancers' Turn", 'The Grey Stair'], { second: 'strip', walls: 'bbc', by: [['gold', 0.06], ['rack', 0.1]] }],
    ],
  },
  // ---- Coldarra ----
  nexus: {
    code: 'nex', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_c'], bits: [['shards', 0.035], ['drift', 0.03]],
    plain: { by: [['shards', 0.18], ['drift', 0.12]] },
    rooms: [
      [['The Librarium', 'The Hall of Stasis', "Telestra's Circle"], { set: [['books', 4, 4, 1, 1], ['pedestal', 6, 6, 4, 4]], by: [['books', 0.3], ['pedestal', 0.06]] }],
      [['The Lower Lens', 'The West Lens', 'The Magus Ring', 'The Broken Ring', 'The Axis of Alignment'], { by: [['pedestal', 0.16], ['shards', 0.12]] }],
      [['The Rift', "The Anomaly's Nest", 'The Wyrmling Shelf'], { set: [['shards', 4, 4, 1, 2, 'any']], by: [['shards', 0.3]] }],
      [['The Singing Path', 'The Singing Grove', "The Keepers' Stand", "The Tenders' Dell", "Ormorok's Hollow"], { set: [['sprouts', 3, 3, 1, 1, 'any']], by: [['sprouts', 0.3], ['shards', 0.12]] }],
    ],
  },
  oculus: {
    code: 'ocu', build: 'halls', pillars: 7, bits: [['crystals', 0.02], ['rune', 0.008]],
    plain: { second: 'spots', walls: 'aabc', by: [['fin', 0.08], ['crystals', 0.05]] },
    rooms: [
      [["The Interrogator's Floor", 'The Ring of Alignment', "The Cloudstrider's Ring"], { second: 'edge', walls: 'bca', by: [['fin', 0.16]] }],
      [['The West Ring', 'The East Ring', 'The Ring of Acceleration', 'The Construct Arc'], { set: [['rune', 6, 6, 3, 3]], second: 'edge', walls: 'aac', by: [['crystals', 0.14], ['fin', 0.06]] }],
      [["The Conjurers' Arc", "The Inquisitors' Walk"], { set: [['books', 5, 5, 1, 1]], second: 'strip', walls: 'cb', by: [['books', 0.2]] }],
    ],
  },
  // ---- Azjol-Nerub ----
  azjolnerub: {
    code: 'azn', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b', 'rock_c'], bits: [['stalag', 0.03], ['shrooms', 0.02], ['web', 0.012]],
    plain: { by: [['web', 0.14], ['stalag', 0.1], ['shrooms', 0.06]] },
    rooms: [
      [['The Brood Pit', 'The Swarm Pools', "The Brood Keepers' Bend", "The Swarmers' Stair"], { set: [['eggs', 3, 3, 1, 1, 'any']], by: [['eggs', 0.26], ['web', 0.12]] }],
      [['The Web Door', "The Webspinners' Shelf", "Hadronox's Lair", 'The Lower Web'], { by: [['web', 0.34], ['eggs', 0.08]] }],
      [["The Gatewatcher's Bridge", 'The Shadow Steps', 'The Gilded Gate', "The Crypt Lord's Hall", "The Crushers' Landing"], { set: [['spire', 5, 5, 2, 2]], by: [['spire', 0.2], ['web', 0.06]] }],
    ],
  },
  ahnkahet: {
    code: 'ahk', build: 'halls', pillars: 5, bits: [['shrooms', 0.02], ['bones', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['web', 0.08], ['shrooms', 0.06]] },
    rooms: [
      [['The Swarm Hall', "Nadox's Nursery", 'The West Niche', 'The Watch Niche'], { set: [['eggs', 3, 4, 1, 1, 'any']], walls: 'cca', by: [['eggs', 0.24], ['web', 0.14]] }],
      [['The Hall of the Conquered Kings', 'The Plundered Yard', "The Spinners' Turn"], { set: [['coffin', 4, 4, 1, 1]], second: 'strip', walls: 'bba', by: [['coffin', 0.16], ['web', 0.08]] }],
      [['The Befouled Terrace', 'The Twilight Landing', 'The Desecrated Altar', 'The Bound Way'], { second: 'edge', walls: 'aab', by: [['twilight', 0.18], ['bones', 0.08]] }],
      [["Amanitar's Hollow"], { set: [['shrooms', 3, 3, 1, 1, 'any']], walls: 'a', by: [['shrooms', 0.4]] }],
      [['The Whispering Door', "The Herald's Hall"], { set: [['tentacle', 4, 4, 1, 1, 'any']], second: 'edge', walls: 'ac', by: [['tentacle', 0.22]] }],
    ],
  },
  // ---- the Drakkari's ----
  draktharon: {
    code: 'dtk', build: 'halls', pillars: 5, bits: [['rubble', 0.025], ['fern', 0.02], ['bones', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['urns', 0.1], ['rubble', 0.06]] },
    rooms: [
      [['The Hall of Departure', 'The Hall of Return', 'The Overlook', "The Riders' Balcony"], { set: [['totem', 6, 6, 3, 3]], second: 'strip', walls: 'bba', by: [['urns', 0.14], ['drums', 0.08]] }],
      [['The Raptor Pens', 'The Aviary'], { set: [['fern', 3, 4, 1, 1, 'any']], walls: 'cca', by: [['fern', 0.26], ['bones', 0.12]] }],
      [["The Warlord's Steps", "The Warlord's Terrace", 'The Temple of the Forgotten', 'The Fallen Hall', 'The Dead Guard', 'The Recluse Nest'], { walls: 'abc', by: [['bones', 0.18], ['rubble', 0.12]] }],
      [["The Prophet's Dais"], { second: 'edge', walls: 'b', by: [['totem', 0.12], ['urns', 0.1]] }],
    ],
  },
  gundrak: {
    code: 'gdk', build: 'halls', pillars: 5, bits: [['fern', 0.03], ['rubble', 0.02]],
    plain: { second: 'spots', walls: 'aabc', by: [['urns', 0.1], ['fern', 0.1]] },
    rooms: [
      [['The Den of Sseratus', 'The Viper Banks', 'The West Channel', 'The East Channel', 'The Tomb of the Ancients'], { walls: 'ca', by: [['fern', 0.24], ['urns', 0.06]] }],
      [["Eck's Pool", 'The Ruined Hall'], { set: [['rubble', 3, 3, 1, 1, 'any']], walls: 'cca', by: [['bones', 0.2], ['rubble', 0.14]] }],
      [['The East Post', 'The West Post', 'The South Landing', 'The West Bank'], { set: [['drums', 5, 5, 2, 2]], walls: 'ab', by: [['drums', 0.14], ['urns', 0.12]] }],
      [['The Ritual Chamber of Akali', 'The Rhino Steps', "The Cave of Mam'toth"], { second: 'edge', walls: 'bba', by: [['totem', 0.14], ['drums', 0.06]] }],
    ],
  },
  // ---- the Violet Hold ----
  violethold: {
    code: 'vlh', build: 'halls', pillars: 7, bits: [['rubble', 0.012]],
    plain: { second: 'spots', walls: 'cca', by: [['crates', 0.06], ['rack', 0.05]] },
    rooms: [
      [["The Guards' Post"], { set: [['rack', 5, 4, 1, 1]], second: 'strip', walls: 'bba', by: [['books', 0.12], ['crates', 0.12]] }],
      [['The Prison Floor'], { set: [['rune', 8, 8, 2, 2]], second: 'edge', walls: 'ccb', by: [['rack', 0.06]] }],
      [['The Fallen Arch', 'The West Tiers'], { walls: 'cca', by: [['rubble', 0.2]] }],
    ],
  },
  // ---- Ulduar's halls ----
  hallsofstone: {
    code: 'hos', build: 'halls', pillars: 5, bits: [['rubble', 0.025]],
    plain: { second: 'spots', walls: 'aabc', by: [['stele', 0.07], ['gears', 0.05]] },
    rooms: [
      [['The Crystalline Quarry', 'The Shardling Pit', "Krystallus's Hollow"], { set: [['crystals', 3, 4, 1, 1, 'any']], walls: 'a', by: [['crystals', 0.28], ['rubble', 0.14]] }],
      [['The Round Hall', 'The Tribunal of Ages', 'The Hall of Repose', 'The Quiet Stair'], { second: 'edge', walls: 'cca', by: [['stele', 0.18]] }],
      [['The Outer Post', 'The Hall of the High Father', 'The Broken Way'], { set: [['anvil', 5, 5, 2, 2]], second: 'strip', walls: 'aab', by: [['anvil', 0.12], ['gears', 0.08]] }],
      [['The Construct Way', 'The Fork', "The Giants' Stair", 'The Forge of Wills'], { second: 'strip', walls: 'bbc', by: [['coil', 0.14], ['gears', 0.12]] }],
    ],
  },
  hallsoflightning: {
    code: 'hol', build: 'halls', pillars: 5, bits: [['rubble', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['coil', 0.08], ['stele', 0.05]] },
    rooms: [
      [['The Entry Hall', 'The Hall of the Watchers', 'The Vanguard Hall', "The Tacticians' Post"], { second: 'strip', walls: 'aac', by: [['stele', 0.16], ['coil', 0.08]] }],
      [['The West Dial', 'The Unyielding Garrison', 'The South-West Dial', 'The South-East Dial', 'The East Dial'], { second: 'edge', walls: 'bca', by: [['coil', 0.18]] }],
      [['The Slag Pits', 'The Iron Crucible', "Volkhan's Forge", 'The Steam Works'], { set: [['gears', 4, 4, 1, 2, 'any']], second: 'spots', walls: 'bba', by: [['anvil', 0.16], ['gears', 0.16]] }],
      [['The Thundering Overlook', 'The Rune Hall', 'The Terrestrial Watchtower', "Loken's Stair"], { set: [['coil', 7, 7, 3, 3]], second: 'edge', walls: 'cca', by: [['stele', 0.14], ['crystals', 0.05]] }],
    ],
  },
  // ---- the Caverns of Time: the city before it burned (Stratholme's own streets) ----
  culling: {
    code: 'stl', marks: 'cul', build: 'houses', solid: ['block', 'block_b', 'block_c'], bits: [['rubble', 0.012]],
    plain: { set: [['cart', 7, 7, 2, 3, 'any']], by: [['crates', 0.16]] },
    rooms: [
      [['Market Row', 'Festival Lane'], { set: [['stall', 5, 5, 1, 1], ['stall_b', 5, 5, 3, 3]], by: [['crates', 0.22]] }],
      [['The Burning Gate', 'The Gauntlet', 'The Slaughtered Square', 'The Scourge Gate'], { set: [['fire', 5, 5, 2, 2]], by: [['barricade', 0.14], ['rubble', 0.2]] }],
      [["Crusaders' Square", "King's Square", "Elders' Square", 'The Town Hall Steps'], { set: [['crates', 7, 7, 3, 3, 'any']], by: [['crates', 0.12], ['barricade', 0.05]] }],
    ],
  },
  // ---- the Argent Tournament ----
  trialchampion: {
    code: 'toc', build: 'halls', pillars: 0, bits: [['hay', 0.012]],
    plain: { second: 'spots', walls: 'aabc', by: [['barrels', 0.1], ['hay', 0.1]] },
    rooms: [
      [['The Coliseum Floor'], { walls: 'bca', by: [['stands', 0.5], ['lance', 0.06]] }],
      [['The North-West Lists', 'The South-West Lists', 'The South-East Lists', "The Confessors' Ring"], { by: [['stands', 0.4], ['dummy', 0.12]], walls: 'bca' }],
      [["The Champions' Gate", "The Highlord's Stand"], { second: 'strip', walls: 'bbc', by: [['lance', 0.18]] }],
      [["The Monks' Hall", "The Squires' Hall"], { set: [['dummy', 4, 4, 1, 1]], second: 'all', walls: 'abc', by: [['lance', 0.2], ['hay', 0.14]] }],
    ],
  },
  // ---- Icecrown's frozen halls ----
  forgeofsouls: {
    code: 'fos', build: 'halls', pillars: 6, bits: [['bones', 0.025], ['jags', 0.012]],
    plain: { second: 'spots', walls: 'aabc', by: [['chain', 0.1], ['jags', 0.08]] },
    rooms: [
      [['The Soul Grinder', "Bronjahm's Isle", "The Devourer's Door"], { second: 'edge', walls: 'bbc', by: [['souls', 0.2], ['chain', 0.08]] }],
      [["The Watchmen's Bend", "The Reapers' Walk", 'The Lost Ledge'], { set: [['rack', 5, 5, 1, 2]], second: 'strip', walls: 'aab', by: [['rack', 0.16], ['jags', 0.08]] }],
      [["The Animators' Rise", "The Bonecasters' Isle", 'The Hanging Isle', "The Wardens' Walk"], { set: [['cage', 5, 5, 2, 2]], walls: 'aac', by: [['cage', 0.14], ['bones', 0.14]] }],
    ],
  },
  pitofsaron: {
    code: 'pos', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b', 'rock_c'], bits: [['drift', 0.045], ['ice', 0.015], ['bones', 0.012]],
    plain: { by: [['drift', 0.16], ['ice', 0.12]] },
    rooms: [
      [['The Slave Diggings', "The Labourers' Cut", 'The Ore Heaps', 'The Crystal Rise'], { set: [['ore', 4, 4, 1, 2, 'any'], ['tools', 6, 5, 4, 1, 'any']], by: [['ore', 0.28], ['tools', 0.1]] }],
      [["The Slavers' Gate", "Garfrost's Forge", "The Scourgelord's Ledge"], { by: [['jags', 0.26], ['drift', 0.1]] }],
      [["Krick's Hollow", 'The Ambush Ledge', 'The Dead Column'], { by: [['bones', 0.2], ['jags', 0.12]] }],
      [['The Icicle Tunnel', 'The Iceborn Shelf'], { by: [['ice', 0.34], ['drift', 0.14]] }],
    ],
  },
  hallsofreflection: {
    code: 'hor', build: 'halls', pillars: 6, bits: [['drift', 0.025], ['ice', 0.012]],
    plain: { second: 'spots', walls: 'aabc', by: [['jags', 0.08], ['ice', 0.06]] },
    rooms: [
      [["Frostmourne's Hall", 'The South Niche', 'The North Niche'], { second: 'edge', walls: 'bbc', by: [['souls', 0.14], ['jags', 0.06]] }],
      [['The Frostsworn Hall', 'The Hall of Portraits', 'The Frosted Gate'], { second: 'strip', walls: 'cca', by: [['chain', 0.1], ['rack', 0.12]] }],
      [['The First Ice Wall', 'The Second Ice Wall', 'The Third Ice Wall', 'The Narrow Way', 'The Last Climb', 'The Broken Ledge'], { set: [['drift', 4, 4, 1, 2, 'any']], walls: 'a', by: [['ice', 0.3], ['drift', 0.18], ['bones', 0.06]] }],
    ],
  },
  // ---- The raids ----
  obsidiansanctum: {
    code: 'osa', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_b', 'rock_a'], bits: [['stalag', 0.025], ['cracks', 0.02]],
    plain: { by: [['stalag', 0.18], ['cracks', 0.06], ['vent', 0.04]] },
    rooms: [
      [["Shadrun's Aerie", 'The Hatching Shelf', 'The Smouldering Clutch'], { set: [['eggs', 4, 4, 1, 2, 'any']], by: [['eggs', 0.24], ['stalag', 0.12]] }],
      [['The Cinder Ledge', 'The Ember Shelf', 'The Brimstone Walk'], { set: [['cracks', 4, 4, 1, 2, 'any']], by: [['vent', 0.14], ['stalag', 0.16], ['slab', 0.08]] }],
      [["Tenebrun's Aerie", "Vesperun's Aerie"], { set: [['cracks', 5, 5, 2, 2, 'any']], by: [['eggs', 0.12], ['stalag', 0.2]] }],
      [['The Molten Isle'], { set: [['cracks', 3, 3, 1, 1, 'any']], by: [['vent', 0.16], ['slab', 0.14], ['stalag', 0.08]] }],
    ],
  },
  eyeofeternity: {
    code: 'eye', build: 'halls', pillars: 7, bits: [],
    plain: { second: 'strip', walls: 'aaba', by: [['fang', 0.08], ['shard', 0.06]] },
    rooms: [
      [['The Southern Spoke', 'The Western Spoke', 'The Northern Spoke', 'The Eastern Spoke'], { second: 'edge', walls: 'abac', by: [['fang', 0.14], ['plinth', 0.06]] }],
      [['The Rune Disc', 'The Leyline Arc', 'The Nexus Arc', "The Scions' Disc"], { set: [['glyph', 5, 5, 2, 2]], walls: 'aac', by: [['plinth', 0.14], ['shard', 0.06]] }],
      [['The Sparkfall', 'The Hollow Stars', 'The Star Drift', 'The Riven Light'], { set: [['shard', 5, 5, 1, 1, 'any']], walls: 'aca', by: [['shard', 0.18], ['mist', 0.1]] }],
      [['The Eye'], { second: 'edge', walls: 'b', by: [['fang', 0.05]] }],
    ],
  },
  archavon: {
    code: 'vau', build: 'halls', pillars: 6, bits: [],
    plain: { second: 'strip', walls: 'acab', by: [['urn', 0.06], ['plinth', 0.05]] },
    rooms: [
      [['The Door Wardens', 'The First Crossing', 'The Second Crossing'], { second: 'edge', walls: 'cab', by: [['plinth', 0.12], ['urn', 0.08]] }],
      [['The Flame Gallery', "Koralan's Furnace"], { set: [['disc', 5, 5, 2, 2]], walls: 'aca', by: [['ember', 0.2], ['plinth', 0.08]] }],
      [['The Storm Gallery', "Emalan's Chamber", 'The Long Gallery'], { set: [['disc', 5, 5, 2, 2]], walls: 'bca', by: [['coil', 0.16], ['urn', 0.05]] }],
      [['The Frost Gallery', "Toravan's Chamber"], { set: [['disc', 5, 5, 2, 2]], walls: 'bcb', by: [['frost', 0.24]] }],
      [["Archavan's Hall", 'The Last Gallery'], { set: [['disc', 5, 5, 2, 2]], walls: 'cac', by: [['rubble', 0.2], ['plinth', 0.06]] }],
    ],
  },
  rubysanctum: {
    code: 'rub', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_c'], bits: [['grass', 0.05], ['shrub', 0.025], ['redtree', 0.006]],
    plain: { by: [['grass', 0.16], ['shrub', 0.12], ['rocks', 0.06]] },
    rooms: [
      [["The Vale's Gate", 'The Northern Meadow', 'The Red Thicket', 'The Great Tree'], { set: [['redtree', 6, 6, 2, 2, 'any']], by: [['redtree', 0.12], ['shrub', 0.2], ['grass', 0.14]] }],
      [["Saviana's Pool", 'The Burnt Grove'], { set: [['ash', 5, 5, 1, 1, 'any']], by: [['gaunt', 0.14], ['ash', 0.1], ['shrub', 0.08]] }],
      [['The Charscale Camp', "Zarithrion's Ridge"], { set: [['banner', 6, 6, 3, 3, 'any']], by: [['thorns', 0.16], ['gaunt', 0.08], ['banner', 0.04]] }],
      [['The Scorched Ring'], { set: [['redtree', 7, 7, 1, 1, 'any'], ['ash', 5, 5, 3, 3, 'any']], by: [['ash', 0.12], ['thorns', 0.05]] }],
    ],
  },
  ulduar: {
    code: 'ulr', build: 'halls', pillars: 6, bits: [],
    plain: { second: 'strip', walls: 'abac', by: [['stele', 0.06], ['coil', 0.04]] },
    rooms: [
      [['The Iron Concourse', 'The Broken Towers', 'The Formation Ground'], { second: 'edge', walls: 'aba', by: [['scrapheap', 0.12], ['rubble', 0.1]] }],
      [['The Colossal Forges'], { kin: 'forge', walls: 'dede', set: [['anvil', 6, 6, 2, 2]], by: [['basin', 0.2], ['tools', 0.1]] }],
      [["Razorscail's Aerie"], { set: [['anvil', 5, 5, 2, 2]], second: 'spots', walls: 'bba', by: [['tools', 0.16], ['gears', 0.1]] }],
      [['The Scrapyards'], { kin: 'scrap', set: [['bench', 5, 5, 2, 2]], second: 'spots', walls: 'bab', by: [['scrapheap', 0.24], ['gears', 0.14]] }],
      [['The Corridors of Ingenuities', 'The Spark of Imaginations'], { set: [['bench', 5, 5, 2, 2]], second: 'spots', walls: 'bab', by: [['scrapheap', 0.2], ['gears', 0.14]] }],
      [['The Antechambers', "The Titans' Stair", 'The Observation Rings', 'The Iron Gallery', 'The Archivem', 'The Planetarium Walk', 'The Hall of Memory'], { second: 'strip', walls: 'aca', by: [['stele', 0.14], ['coil', 0.06]] }],
      [['The Assembly of Irons', 'The Clash of Thunders'], { set: [['coil', 7, 7, 3, 3]], second: 'edge', walls: 'cac', by: [['stele', 0.1]] }],
      [["The Keepers' Hall", "Auriya's Walk", 'The Conservatory of Lives'], { set: [['bloom', 4, 4, 1, 1, 'any']], second: 'spots', walls: 'aac', by: [['fern', 0.3], ['bloom', 0.14]] }],
      [['The Halls of Winters'], { set: [['drift', 5, 5, 1, 1, 'any']], walls: 'aba', by: [['icicle', 0.26], ['drift', 0.16]] }],
      [['The Celestial Planetariam', 'The Shattered Walk'], { second: 'edge', walls: 'cac', by: [['crystals', 0.02], ['stele', 0.06]] }],
      [['The Descent into Madnesses', 'The Twilit Stair', 'The Saronite Cavern', 'The Prison of Yogg-Saran'], { set: [['tendril', 6, 6, 2, 2, 'any']], walls: 'aab', by: [['saron', 0.24], ['tendril', 0.1]] }],
    ],
  },
  trialcrusader: {
    code: 'tcr', build: 'halls', pillars: 0, bits: [],
    plain: { walls: 'aga', by: [['snow', 0.2], ['flag', 0.12], ['knight', 0.08]] },
    rooms: [
      [["The Crusaders' Gate"], { walls: 'ag', set: [['flag', 4, 4, 1, 2]], by: [['knight', 0.2], ['snow', 0.2]] }],
      [["The Crusaders' Coliseum"], { walls: 'afagbc', second: 'edge', by: [['knight', 0.2], ['flag', 0.2], ['snow', 0.24]] }],
      [["The Alliance's Stand"], { walls: 'bgbf', set: [['aflag', 4, 4, 1, 1]], by: [['knight', 0.2], ['snow', 0.2]] }],
      [['The Argent Stand'], { walls: 'agaf', set: [['flag', 4, 4, 1, 1]], by: [['knight', 0.24], ['snow', 0.2]] }],
      [["The Beasts' Gate"], { walls: 'afg', set: [['flag', 5, 4, 2, 1]], by: [['snow', 0.24], ['knight', 0.16]] }],
      [["The Worms' Gate"], { walls: 'agf', set: [['burrow', 5, 4, 2, 1]], by: [['snow', 0.24], ['knight', 0.16]] }],
      [['The Summoning Circle'], { second: 'edge', walls: 'afg', set: [['volcano', 6, 6, 3, 3]], by: [['knight', 0.16], ['snow', 0.2]] }],
      [["The Horde's Stand"], { walls: 'cgcf', set: [['hflag', 4, 4, 1, 1]], by: [['knight', 0.2], ['snow', 0.2]] }],
      [['The Gates of Light and Dark'], { walls: 'agf', set: [['light', 8, 4, 2, 1], ['dark', 8, 4, 6, 1]], by: [['snow', 0.2], ['knight', 0.2]] }],
      [['The Icy Depths'], { kin: 'ice', walls: 'dd', set: [['ice', 6, 5, 2, 2, 'any'], ['beams', 6, 5, 5, 4, 'any']], by: [['eggs', 0.24], ['ice', 0.3], ['snow', 0.12]] }],
      [['The Frozen Ziggurat'], { kin: 'ice', walls: 'de', set: [['bracket', 5, 5, 2, 2]], by: [['ice', 0.24], ['eggs', 0.2], ['snow', 0.14]] }],
      [["The Traitor King's Lair"], { kin: 'ice', walls: 'ede', set: [['eggs', 6, 6, 1, 1, 'any'], ['ice', 6, 6, 4, 4, 'any']], by: [['ice', 0.26], ['eggs', 0.24], ['bracket', 0.14]] }],
    ],
  },
  icecrowncitadel: {
    code: 'icc', build: 'halls', pillars: 0, bits: [],
    plain: { walls: 'aab', by: [['fires', 0.14], ['icicle', 0.12], ['guard', 0.06]] },
    rooms: [
      [["The Crusade's Foothold"], { walls: 'ab', set: [['crates', 5, 4, 1, 1], ['tent', 6, 5, 4, 3]], by: [['camp', 0.16], ['crates', 0.24], ['icicle', 0.1]] }],
      [["Marrowgarr's Spire"], { walls: 'ab', second: 'edge', set: [['guard', 5, 5, 2, 2]], by: [['fires', 0.2], ['icicle', 0.24], ['skulls', 0.1]] }],
      [["The Spire's Crossing"], { walls: 'ab', second: 'edge', by: [['hang', 0.24], ['monk', 0.14]] }],
      [['The Oratory of the Dammed'], { walls: 'ab', second: 'strip', set: [['hang', 4, 4, 1, 1]], by: [['monk', 0.24], ['fires', 0.16]] }],
      [['The Ramparts of Skulls', 'The Western Rampart'], { kin: 'bare', walls: 'cl', second: 'edge', set: [['catapult', 6, 5, 2, 2]], by: [['skulls', 0.24], ['camp', 0.12], ['icicle', 0.12]] }],
      [["The Deck of Orgrimm's Hammer"], { kin: 'deck', walls: 'j', set: [['cannon', 4, 4, 1, 1]], by: [['powder', 0.24], ['crates', 0.2], ['hflag', 0.12]] }],
      [["Deathbringer's Rising"], { kin: 'bare', walls: 'l', second: 'edge', by: [['fires', 0.2], ['skulls', 0.12], ['icicle', 0.14]] }],
      [['The Lower Spire Hall', 'The Upper Spire Hall'], { walls: 'ab', second: 'strip', set: [['fires', 4, 4, 1, 1]], by: [['guard', 0.2], ['skulls', 0.12]] }],
      [['The Upper Spyre'], { walls: 'aab', second: 'edge', set: [['hang', 6, 6, 3, 3]], by: [['guard', 0.24], ['icicle', 0.16]] }],
      [['The Gate of the Plagueworks'], { kin: 'vat', walls: 'da', second: 'edge', by: [['postg', 0.2], ['posto', 0.2]] }],
      [["Festergutt's Vats"], { kin: 'vat', walls: 'ea', second: 'all', set: [['claw', 7, 7, 3, 3]], by: [['vato', 0.24], ['posto', 0.24]] }],
      [["Rotfayce's Vats"], { kin: 'vat', walls: 'fa', second: 'all', set: [['claw', 7, 7, 3, 3]], by: [['vatg', 0.24], ['postg', 0.24]] }],
      [["Putricyde's Laboratory"], { kin: 'vat', walls: 'dedf', second: 'edge', set: [['bench', 5, 4, 1, 1], ['panes', 5, 6, 3, 3]], by: [['vato', 0.14], ['vatg', 0.14], ['bench', 0.2]] }],
      [['The Crimson Halls'], { kin: 'red', walls: 'gh', second: 'all', set: [['candles', 4, 4, 1, 1]], by: [['gemflag', 0.2], ['spike', 0.2], ['goblet', 0.1]] }],
      [["The Blood-Queen's Sanctum"], { kin: 'red', walls: 'ghg', second: 'all', set: [['goblet', 5, 5, 2, 2]], by: [['candles', 0.24], ['gemflag', 0.2], ['spike', 0.16]] }],
      [['The Frostwyng Halls'], { kin: 'frost', walls: 'ib', second: 'edge', set: [['guard', 4, 4, 1, 1]], by: [['hang', 0.2], ['icicle', 0.3]] }],
      [["The Dreamwalker's Prison"], { kin: 'frost', walls: 'i', second: 'edge', set: [['ribarch', 6, 5, 2, 2]], by: [['icicle', 0.3], ['guard', 0.12], ['fires', 0.1]] }],
      [["The Frost Queen's Lair"], { kin: 'frost', walls: 'i', second: 'edge', set: [['ribarch', 5, 5, 1, 1]], by: [['icicle', 0.34], ['fires', 0.14], ['skulls', 0.12]] }],
      [['The Frozen Stair'], { kin: 'ice', walls: 'k', by: [['crystal', 0.3], ['chainpost', 0.14], ['icicle', 0.14]] }],
      [["The Frozen Throne's Summit"], { kin: 'ice', walls: 'k', second: 'edge', set: [['tusk', 6, 6, 1, 1]], by: [['crystal', 0.24], ['chainpost', 0.14], ['icicle', 0.14]] }],
    ],
  },
};
