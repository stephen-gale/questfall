// The raids' plans, in cells of 4 m from the north-west corner (docs/raids.md says what each is about). `ground`: shapes
// laid one over another, '.' floor or 'l' lava: round (middle, half its width and height), box (the same), ring (middle,
// from, to) and way (how wide, then its points). The rest is as src/engine/maps/types.ts has it.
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
    marks: [['The Long Gallery', '', 82, 116], ['The Cinder Kennels', 'bonepit', 45, 134], ['The Tally Yard', 'treasure', 135, 134], ['The Quenching Pool', 'beastbones', 14, 90],
      ['The Foremen\'s Hall', 'dwarfgate', 151, 90], ['The Mirror Floor', 'crystals', 22, 28], ['The Moulding Pit', 'slagpit', 142, 28], ['The Annealing Hall', 'forge', 98, 14], ['The First Furnace', '', 82, 78]],
    pockets: [
      ['firehound', 0, 0, [[34, 125], [44, 124], [30, 133], [38, 138], [48, 129]]], ['ironguard', 0, 0, [[122, 126], [132, 124], [122, 136], [130, 137], [138, 126]]],
      ['golemling', 0, 0, [[62, 110], [54, 104], [102, 110], [110, 104], [72, 114]]], ['imp', 1, 0, [[44, 70], [44, 84], [46, 92], [45, 62], [48, 96]]],
      ['borer', 1, 0, [[120, 70], [119, 84], [117, 92], [118, 62], [114, 97]]], ['firehound', 1, 0, [[24, 74], [28, 86], [22, 92], [16, 72], [27, 80]]],
      ['ironguard', 2, 0, [[136, 78], [136, 90], [144, 92], [150, 80], [138, 84]]], ['wargolem', 2, 0, [[38, 28], [42, 36], [34, 42], [26, 42], [40, 42]]],
      ['golem', 2, 0, [[124, 34], [128, 42], [128, 26], [136, 44], [122, 28]]], ['firebinder', 3, 0, [[82, 10], [82, 18], [66, 10], [66, 18], [100, 8]]],
      ['wargolem', 3, 0, [[64, 45], [70, 40], [94, 40], [100, 45], [58, 50]]],
    ],
    captains: [['slagmaw', 12, 80], ['brannoch', 152, 82], ['cullet', 22, 38], ['colossus', 144, 38]],
    chests: [[28, 128], [118, 132], [26, 94], [138, 94], [44, 26], [120, 40], [62, 8], [102, 20]],
  },
};
