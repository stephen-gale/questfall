// The raids' plans, in cells of 4 m from the north-west corner (docs/raids.md says what each is about). `ground`: shapes
// laid one over another, '.' floor or 'l' lava: round (middle, half its width and height), box (the same), ring (middle,
// from, to) and way (how wide, then its points). The rest is as src/engine/maps/types.ts has it.

/** A coil's points in to its middle: from `r0` out at `a0` degrees (0 east, 90 south) to `r1` at `a1`, one every 10. */
const COIL = { x: 88, y: 76, r0: 64, a0: 135, r1: 26.5, a1: 585 };
const coil = (a, off = 0) => { const r = COIL.r0 + (COIL.r1 - COIL.r0) * (a - COIL.a0) / (COIL.a1 - COIL.a0) + off, t = a * Math.PI / 180; return [Math.round(COIL.x + Math.cos(t) * r), Math.round(COIL.y + Math.sin(t) * r)]; };
const coiled = Array.from({ length: (COIL.a1 - COIL.a0) / 10 + 1 }, (_, k) => coil(COIL.a0 + k * 10));

export const RAIDS = {
  // A glassworks in a volcano's throat: a gallery round a lake of melt, a hall off it for each of the works' trades, and
  // the furnace on its island, reached only from the far side.
  glassworks: {
    name: 'The Drowned Glassworks', sett: "Cooper's Landing", w: 164, h: 166, look: 'crypt', hall: 'blackrock',
    settle: [82, 148], lair: [82, 74],
    ground: [
      ['.', 'ring', 82, 76, 33, 45], ['l', 'round', 82, 76, 33, 33], ['.', 'round', 82, 76, 14, 14], ['.', 'way', 6, [82, 64], [82, 40]],
      ['.', 'box', 82, 148, 12, 10], ['.', 'way', 7, [82, 140], [82, 118]],
      ['.', 'round', 38, 130, 15, 12], ['.', 'way', 5, [48, 122], [58, 110]],
      ['.', 'box', 128, 130, 15, 11], ['.', 'way', 5, [118, 122], [108, 110]],
      ['.', 'round', 20, 82, 14, 14], ['.', 'way', 5, [30, 80], [42, 78]],
      ['.', 'box', 144, 82, 14, 13], ['.', 'way', 5, [134, 80], [122, 78]],
      ['.', 'box', 30, 34, 17, 12], ['.', 'way', 5, [44, 40], [56, 50]],
      ['.', 'round', 134, 34, 17, 14], ['.', 'way', 5, [122, 42], [108, 50]],
      ['.', 'box', 82, 14, 22, 9], ['.', 'way', 6, [82, 20], [82, 36]],
      // (Runnels of melt: down the gallery, across the halls, and the furnace's own round its island.)
      ['l', 'way', 2.4, [66, 116], [76, 119]], ['l', 'way', 2.4, [88, 119], [98, 116]], ['l', 'way', 2.2, [77, 126], [77, 134]], ['l', 'way', 2.2, [87, 126], [87, 134]],
      ['l', 'round', 72.5, 70, 2, 3], ['l', 'round', 91.5, 70, 2, 3], ['l', 'round', 74, 82, 2.5, 2], ['l', 'round', 90, 82, 2.5, 2],
      ['l', 'way', 2.2, [14, 74], [22, 80]], ['l', 'way', 2.2, [18, 31], [28, 31]], ['l', 'way', 2.2, [138, 32], [138, 40]], ['l', 'round', 128, 130, 2.5, 2],
      ['l', 'round', 38, 132, 4, 2.5], ['l', 'box', 144, 74, 5, 1.5], ['l', 'box', 74, 14, 1.2, 5], ['l', 'box', 90, 14, 1.2, 5],
    ],
    marks: [['The Long Gallery', '', 82, 116], ['The Cinder Kennels', 'dg_gw_kennel', 45, 134], ['The Tally Yard', 'dg_gw_tally', 135, 134], ['The Quenching Pool', 'dg_gw_quench', 14, 90],
      ['The Foremen\'s Hall', 'dg_gw_clock', 151, 90], ['The Mirror Floor', 'dg_gw_mirrors', 22, 28], ['The Moulding Pit', 'dg_gw_mould', 142, 28], ['The Annealing Hall', 'dg_gw_kiln_hall', 98, 14], ['The First Furnace', '', 82, 78]],
    pockets: [
      ['firehound', 0, 0, [[34, 125], [44, 124], [30, 133], [38, 138], [48, 129]]], ['ironguard', 0, 0, [[122, 126], [132, 124], [122, 136], [130, 137], [138, 126]]],
      ['golemling', 0, 0, [[62, 110], [54, 104], [102, 110], [110, 104], [72, 114]]], ['imp', 1, 0, [[44, 70], [44, 84], [46, 92], [45, 62], [48, 96]]],
      ['borer', 1, 0, [[120, 70], [119, 84], [117, 92], [118, 62], [114, 97]]], ['firehound', 1, 0, [[24, 74], [28, 86], [22, 92], [16, 72], [27, 80]]],
      ['ironguard', 2, 0, [[136, 78], [136, 90], [144, 92], [150, 80], [138, 84]]], ['wargolem', 2, 0, [[38, 28], [42, 36], [34, 42], [26, 42], [40, 42]]],
      ['golem', 2, 0, [[124, 34], [128, 42], [128, 26], [136, 44], [122, 28]]], ['firebinder', 3, 0, [[82, 10], [82, 18], [66, 10], [66, 18], [100, 8]]],
      ['wargolem', 3, 0, [[64, 45], [70, 40], [94, 40], [100, 45], [58, 50]]],
    ],
    captains: [['slagmaw', 12, 80], ['brannoch', 152, 82], ['cullet', 22, 38], ['colossus', 144, 38]],
    chests: [[28, 128], [118, 132], [24, 93], [138, 93], [44, 26], [120, 40], [62, 8], [102, 20]],
  },
  // A dragons' hold built as its queen sleeps, curled round her egg: one long passage winding in to the nest, a hall off it
  // for each of the court that keeps her from waking.
  hushedeyrie: {
    name: 'The Hushed Eyrie', sett: 'Softstep Camp', w: 156, h: 164, look: 'crypt', hall: 'keep',
    settle: [22, 146], lair: [88, 76],
    ground: [
      ['.', 'way', 9, ...coiled], ['.', 'way', 7, coil(585), [88, 76]], ['.', 'round', 88, 76, 14, 14],
      ['.', 'box', 22, 146, 12, 10], ['.', 'way', 7, [26, 140], coil(135)],
      ['.', 'round', 28, 66, 14, 15], ['.', 'round', 78, 23, 13, 10],
      ['.', 'box', 136, 24, 14, 12], ['.', 'way', 5, [130, 32], coil(315)],
      ['.', 'round', 138, 128, 14, 13], ['.', 'way', 5, [130, 120], coil(405)],
      ['.', 'box', 86, 146, 18, 10], ['.', 'way', 5, [86, 138], coil(450)],
    ],
    marks: [['The Muffled Way', '', ...coil(155)], ['The Grounded Perch', 'dg_he_perch', 20, 72], ['The Ancestors\' Bones', 'dg_he_bones', 78, 20], ['The Tithe Hall', 'dg_he_tithe', 142, 18],
      ['The Bell Loft', 'dg_he_belfry', 144, 132], ['The Cold Nursery', 'dg_he_cradle', 97, 148], ['The Nest', '', 88, 84]],
    pockets: [
      ['whelp', 0, 0, [coil(142), coil(149, 2), coil(156, -2), coil(163, 1), coil(170, -1)]], ['bat', 0, 0, [[36, 72], [22, 58], [34, 58], [30, 76], [38, 66]]],
      ['kobold', 1, 0, [coil(212), coil(220, 2), coil(228, -2), coil(236, 1), coil(244, -1)]], ['whelp', 1, 0, [[72, 27], [84, 27], [70, 21], [86, 20], [78, 28]]],
      ['dragonspawn', 1, 0, [coil(284), coil(292, 2), coil(300, -2), coil(308, 1), coil(322)]], ['kobold', 1, 0, [[126, 16], [126, 30], [134, 32], [146, 30], [136, 14]]],
      ['drakonid', 2, 0, [coil(340), coil(350, 2), coil(360, -2), coil(370, 1), coil(380, -1)]], ['bat', 2, 0, [[128, 134], [134, 120], [146, 122], [136, 138], [128, 127]]],
      ['scalebane', 2, 0, [coil(415), coil(425, 2), coil(435, -2), coil(445, 1), coil(460, -1)]], ['whelp', 2, 0, [[72, 140], [76, 152], [100, 140], [84, 154], [92, 139]]],
      ['wyrmkin', 3, 0, [coil(478), coil(490, 2), coil(502, -2), coil(514, 1)]], ['drakonid', 3, 0, [coil(530), coil(542, 2), coil(554, -2), coil(566, 1)]],
    ],
    captains: [['clinker', 26, 66], ['tithetaker', 136, 23], ['bellwarden', 137, 129], ['ashlily', 86, 147]],
    chests: [[18, 60], [68, 20], [148, 32], [126, 14], [146, 137], [70, 154], [102, 138], [36, 54]],
  },
  // A temple its builders have made sure never to finish: courts on a mason's grid, the way through them doubling back on
  // itself, walls begun and left, and the god they were meant to be building it for at the end.
  latetemple: {
    name: 'The Unfinished Temple', sett: 'Scaffold Camp', w: 168, h: 164, look: 'jungle', hall: 'temple',
    settle: [30, 140], lair: [140, 26],
    ground: [
      ['.', 'box', 30, 140, 13, 11], ['.', 'way', 7, [36, 138], [84, 138]], ['.', 'box', 84, 136, 17, 14], ['.', 'way', 7, [84, 136], [138, 134]],
      ['.', 'round', 138, 134, 17, 16], ['.', 'way', 7, [138, 134], [138, 82]], ['.', 'box', 138, 82, 15, 14], ['.', 'way', 7, [138, 82], [84, 82]],
      ['.', 'way', 6, [84, 136], [84, 82]], ['.', 'round', 84, 82, 19, 17], ['.', 'way', 7, [84, 82], [30, 82]], ['.', 'box', 30, 82, 16, 15],
      ['.', 'way', 7, [30, 82], [30, 28]], ['.', 'round', 30, 28, 16, 15], ['.', 'way', 7, [30, 28], [84, 28]], ['.', 'box', 84, 28, 17, 13],
      ['.', 'way', 7, [84, 28], [140, 28]], ['.', 'round', 140, 27, 19, 17],
      // (Pools in the middle court, and walls begun and left.)
      ['v', 'round', 76, 76, 4, 3], ['v', 'round', 93, 89, 4, 3], ['v', 'round', 24, 21, 4, 3],
      ['#', 'box', 76, 130, 5, 1.4], ['#', 'box', 72, 133, 1.4, 4], ['#', 'box', 94, 144, 4, 1.4], ['#', 'box', 146, 74, 4, 1.4], ['#', 'box', 128, 90, 1.4, 4],
      ['#', 'box', 20, 90, 1.4, 4], ['#', 'box', 38, 74, 5, 1.4], ['#', 'box', 76, 20, 4, 1.4], ['#', 'box', 94, 36, 1.4, 3],
    ],
    marks: [['The Cutting Yard', 'dg_ut_crane', 86, 145], ['The Quarry', 'dg_ut_quarry', 148, 142], ['The Haulers\' Rest', 'dg_ut_sledge', 146, 88], ['The Mortar Pools', '', 84, 82],
      ['The Drawing Floor', 'dg_ut_plans', 22, 76], ['The First Stone', 'dg_ut_gate', 38, 34], ['The Roofless Hall', 'dg_ut_mixer', 92, 20], ['The Empty Altar', '', 140, 34]],
    pockets: [
      ['troll', 0, 0, [[74, 140], [80, 144], [90, 130], [97, 136], [80, 136]]], ['velociraptor', 0, 0, [[106, 137], [114, 136], [120, 134], [110, 135], [60, 138]]],
      ['basilisk', 1, 0, [[126, 130], [130, 142], [140, 121], [150, 130], [138, 146]]], ['gorilla', 1, 0, [[128, 76], [130, 84], [138, 92], [148, 80], [138, 104]]],
      ['trollaxe', 1, 0, [[84, 118], [84, 110], [92, 78], [82, 72], [84, 126]]], ['serpent', 1, 0, [[70, 84], [78, 92], [98, 80], [86, 94], [90, 70]]],
      ['trollhexer', 2, 0, [[22, 84], [38, 90], [40, 82], [24, 94], [30, 70]]], ['panther', 2, 0, [[30, 60], [30, 52], [58, 82], [52, 81], [29, 45]]],
      ['bogbeast', 2, 0, [[20, 32], [28, 38], [40, 24], [34, 17], [30, 30]]], ['gorilla', 2, 0, [[54, 28], [62, 29], [72, 32], [74, 26], [58, 27]]],
      ['rockelemental', 3, 0, [[110, 28], [116, 27], [126, 20], [130, 36], [104, 29]]], ['troll', 3, 0, [[84, 38], [90, 32], [98, 24], [80, 37], [98, 30]]],
    ],
    captains: [['quarryqueen', 140, 134], ['obo', 140, 81], ['zanjeko', 29, 82], ['mortartreader', 85, 27]],
    chests: [[98, 126], [70, 148], [148, 122], [150, 94], [18, 70], [44, 94], [18, 36], [70, 38]],
  },
  // A city the sand took, streets and squares and all. Things came up from under it and moved in, and have gone on living
  // its people's lives as best they understand them.
  borrowedcity: {
    name: 'The Borrowed City', sett: "Lodgers' Rest", w: 168, h: 164, look: 'desert', hall: 'gaol',
    settle: [84, 148], lair: [84, 26],
    ground: [
      ['.', 'box', 84, 71, 76, 61], ['.', 'box', 84, 148, 13, 9], ['.', 'way', 8, [84, 144], [84, 126]],
      // (Its blocks of houses, buried to their roofs, and the yards cut into them.)
      ['#', 'box', 28, 32, 16, 14], ['#', 'box', 140, 32, 16, 14], ['#', 'box', 84, 28, 26, 12],
      ['#', 'box', 22, 78, 10, 18], ['#', 'box', 50, 72, 10, 12], ['#', 'box', 118, 72, 10, 12], ['#', 'box', 147, 78, 9, 18],
      ['#', 'box', 26, 118, 14, 8], ['#', 'box', 60, 112, 12, 11], ['#', 'box', 108, 112, 12, 11], ['#', 'box', 142, 118, 13, 8],
      ['.', 'box', 29, 78, 10, 10], ['.', 'box', 28, 32, 13, 11], ['.', 'way', 5, [28, 40], [28, 52]], ['.', 'box', 140, 32, 13, 11], ['.', 'way', 5, [140, 40], [140, 52]],
      ['.', 'box', 84, 28, 21, 9], ['.', 'way', 6, [50, 28], [70, 28]], ['.', 'way', 6, [98, 28], [118, 28]],
      ['v', 'round', 84, 76, 5, 4], ['v', 'box', 84, 44.5, 9, 1.4],
    ],
    marks: [['The Long Market', 'dg_bc_market', 84, 56], ['The Dry Fountain', '', 84, 86], ['The Court of Clicks', 'dg_bc_court', 20, 26], ['The Fitting Rooms', 'dg_bc_fitting', 148, 26],
      ['The Lamplit Walk', 'dg_bc_lamps', 36, 84], ['The Diggings', 'dg_bc_graves', 134, 100], ['The Borrowed Throne', '', 84, 34], ['The Buried Gate', 'dg_bc_arch', 66, 94]],
    pockets: [
      ['bandit', 0, 0, [[76, 124], [92, 124], [84, 114], [70, 128], [98, 128]]], ['scarab', 0, 0, [[84, 100], [78, 94], [90, 94], [84, 106], [94, 98]]],
      ['silithid', 1, 0, [[44, 104], [44, 112], [36, 104], [50, 96], [44, 122]]], ['scorpid', 1, 0, [[124, 104], [124, 112], [124, 122], [118, 96], [130, 108]]],
      ['silithidwasp', 1, 0, [[36, 68], [36, 76], [37, 92], [34, 60], [44, 90]]], ['scarab', 1, 0, [[70, 66], [70, 78], [98, 66], [98, 78], [76, 62]]],
      ['borer', 2, 0, [[132, 88], [132, 78], [132, 68], [134, 60], [126, 90]]], ['silithidreaver', 2, 0, [[20, 38], [36, 24], [36, 38], [28, 50], [18, 52]]],
      ['cryptfiend', 2, 0, [[132, 38], [148, 38], [132, 24], [140, 50], [150, 52]]], ['silithid', 2, 0, [[60, 50], [68, 50], [100, 50], [108, 50], [52, 54]]],
      ['silithidreaver', 3, 0, [[50, 22], [50, 34], [52, 40], [118, 22], [118, 34]]], ['silithidwasp', 3, 0, [[60, 14], [72, 13], [96, 13], [108, 14], [120, 14]]],
    ],
    captains: [['magistrate', 28, 31], ['husk', 140, 31], ['lamplighter', 28, 78], ['delver', 140, 104]],
    chests: [[10, 57], [12, 104], [158, 57], [156, 130], [40, 42], [128, 42], [10, 14], [106, 57]],
  },
  // A fort held so hard, and so long, that the ground let go first: a star of five bastions adrift in the clouds, a walk
  // along its walls between them, and the keep in the middle joined only at the far point.
  holdfast: {
    name: 'Holdfast', sett: 'Ballast Camp', w: 168, h: 168, look: 'crypt', hall: 'scourge',
    settle: [84, 154], lair: [84, 82],
    ground: [
      ['.', 'way', 8, [84, 19], [143, 62], [120, 130], [48, 130], [25, 62], [84, 19]],
      ['.', 'round', 84, 19, 15, 14], ['.', 'round', 142, 62, 15, 15], ['.', 'round', 122, 130, 15, 14], ['.', 'round', 46, 130, 15, 14], ['.', 'round', 26, 62, 15, 15],
      ['.', 'box', 84, 154, 12, 9], ['.', 'way', 7, [84, 148], [84, 130]],
      ['.', 'round', 84, 82, 18, 18], ['.', 'way', 6, [84, 20], [84, 70]], ['.', 'box', 84, 46, 9, 6],
      ['.', 'box', 114, 40, 8, 7], ['.', 'box', 54, 40, 8, 7], ['.', 'box', 131, 96, 7, 8], ['.', 'box', 37, 96, 7, 8],
    ],
    marks: [['The Sally Port', '', 84, 131], ['The Ration Store', 'dg_hf_rations', 130, 136], ['The Drill Yard', 'dg_hf_drill', 38, 136], ['The Drum Tower', 'dg_hf_drums', 18, 56],
      ['The Dead Battery', 'dg_hf_guns', 150, 56], ['The Chapel of Relief', 'dg_hf_chapel', 84, 13], ['The Drawbridge', '', 84, 46], ['The Keep', '', 84, 90]],
    pockets: [
      ['minion', 0, 0, [[72, 130], [64, 131], [96, 130], [104, 131], [84, 138]]], ['ghoul', 0, 0, [[40, 122], [54, 124], [54, 138], [40, 126], [48, 140]]],
      ['plaguebrewer', 1, 0, [[114, 122], [128, 122], [114, 138], [122, 141], [134, 128]]], ['archer', 1, 0, [[36, 92], [40, 100], [36, 106], [34, 88], [40, 112]]],
      ['zombie', 1, 0, [[132, 92], [128, 100], [132, 104], [135, 88], [126, 112]]], ['banshee', 1, 0, [[32, 54], [34, 70], [20, 70], [30, 50], [24, 74]]],
      ['gargoyle', 2, 0, [[134, 56], [134, 70], [148, 70], [140, 50], [142, 75]]], ['skelmage', 2, 0, [[50, 38], [56, 44], [60, 36], [44, 48], [68, 30]]],
      ['deathstalker', 2, 0, [[112, 36], [118, 44], [110, 44], [124, 48], [100, 30]]], ['necromancer', 2, 0, [[74, 16], [94, 16], [76, 26], [92, 26], [84, 29]]],
      ['gravewarden', 3, 0, [[80, 42], [88, 42], [80, 50], [88, 50], [84, 60]]],
    ],
    captains: [['tallow', 122, 130], ['nought', 46, 131], ['pell', 26, 62], ['battery', 142, 62]],
    chests: [[131, 121], [38, 139], [14, 66], [154, 66], [90, 46], [48, 36], [120, 36], [96, 22]],
  },
};
