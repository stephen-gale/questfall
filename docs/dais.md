# The dais screen

The character you tap on the home screen, and the one you're making, stands on a dais in their race's homeland, as WoW's
character screens have it (Steve 2026-12-26: "Dramatically improve the dais screen - the background composition, textures, lighting etc").

## How it's made

- Everything that stands still (the place, the dais, the sky and their light) is **one picture a race**, filmed in Blender with real light,
  shadow and depth of field from exactly the camera the game uses, out of the game's own props and stone, brick, wood and metal made for it.
  `public/dais/<race>.webp`, and `<race>-map.webp`, which tells the game how far off each part is (red), what a lamp lights (green) and what
  moves (blue: above the middle sways, below it ripples).
- Live over it (`src/ui/charStage.ts`): the character, pet and companion, lit as the picture is (`RACE_SCENE`), their shadow on the dais, the
  ring in their class's colour, flames, what's on the air (`AIR`), and the picture's own leaves, water, lamps and mist.
- A phone's GPU draws one flat picture and the figures, where it used to draw the whole scene.

## Making or changing one

    pip install bpy==5.0.0 numpy pillow OpenEXR          (Python 3.11)
    node scripts/unpack.mjs <props> $(python3.11 scripts/dais/scenes.py props)
    python3.11 scripts/dais/scenes.py <props> <work> --quick human     (half a minute: to look at)
    python3.11 scripts/dais/scenes.py <props> <work> human             (the real one: a good ten minutes on four cores)
    python3.11 scripts/dais/scenes.py <props> <work> --grade human     (seconds: sky, air and colours again)

then copy `<work>/<race>.webp` and `<race>-map.webp` to `public/dais/`. Look at it in the game at 393 × 744 with a big set of armour on:

- A phone shows 2.5 m across of the picture's 4.9: what matters stands within 1.26 × (8.2 − z) / 8.2 m of the middle at depth z.
- The character covers the middle up to 2.2 m, their shoulders 1 m each side: keep the brightest, busiest things off their outline.
- The bottom sixth lies under the buttons.
- Every dais has the same outline (1.07 m across its top, a step at −0.2 to 1.42, ground at −0.42): the live shadow falls on it.
- The sun or moon stands on the side `RACE_SCENE[race].sun` does, or the character's light and shadow won't match.

A new race needs its function and its row in `SKY` (`scripts/dais/scenes.py`), its two pictures and its row in `RACE_SCENE`
(`races.test.ts` fails without them).

## The census: WoW's own screens, and ours after each

| Race | WoW's screen | Ours |
|---|---|---|
| Human | Stormwind: a canal walk by the gate, blue roofs, warm sun | the canal walk at golden hour: herringbone brick, a parapet, lamp and oaks, blue roofs in the haze; a pale stone dais, its blue field with a gold star |
| Dwarf | Dun Morogh before Ironforge's gate, snow | the great door at the mountain's foot, braziers, pines under snow, a cobbled way; an eight-sided dais studded with bronze, an anvil red at its middle |
| Gnome | shares the dwarves' | the gnomes' own side of Dun Morogh: a workshop, a green glowing engine, copper lamps in the snow; a dais on a brass cog |
| Night Elf | a moonlit glade, a moonwell and a carved arch | the moonwell and the arch under the moon, giant trees; pale stone with a glowing crescent |
| Undead | Tirisfal: a crypt, dead trees, a green gloom | the crypt and its lanterns in a green murk, graves, bare trees; cracked grey flags |
| Orc | Durotar: a crag, a burning sky | red crags under a burning sky, war banners, spears, tusks round a dark stone dais |
| Troll | shares the orcs' | the Echo Isles at sundown: palms, a glowing totem, the sea; a round of rope-bound planks on stones |
| Tauren | Mulgore: gold grass, mesas, totems | the same, with tents, a camp fire far off; a painted hide drum of a dais |
| Blood Elf | Silvermoon at sunset, white and gold | red and gold trees at sunset, a gold phoenix, the spires behind; white marble and a red sun |
| Draenei | the Exodar's wreck on Azuremyst | violet trees, the Exodar's crystals glowing beyond; pale metal ringed with violet light |

WoW's pictures stay out of this repo (they are in the project's own files, under `dais/`).
