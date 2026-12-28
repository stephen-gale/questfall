# The raids' fights that aren't one boss

Steve, 2026-12-28, of the ranked list of what Questfall was missing from WoW: "1, 2, 3, 4, 6, 7, 9". This is 3: Valithria Dreamwalker, the Gunship Battle and Wushoolay, who weren't there, and the Faction Champions, who were only Gorgrim Shadowcleave.

- **Why they were missed**: the raids' bosses were listed from pictures, and these four had none under their own names. `scripts/wow-maps/raidbosses.txt` is now WoW's own list for every raid, from its spawns and encounters, and `dungeonbosses.test.ts` fails if one's missing.
- **The code**: who's in each fight and what they do is `src/engine/encounters.ts`; how each goes is `updateFight` in `src/engine/sim.ts`; what's seen is `fightLook` in `src/ui/view.ts`; its bar `#encounter`. One who fights in them is an ordinary mob under a name of his own (`Enemy.foe`).
- **Each has a boss's place on the map** (`gorgrim`, `valithria`, `overlord`), and once won counts as him: the arrow, "Bosses", Completed, achievements, the library and his loot, which lies in the open before you.
- **Nothing goes by the clock** (`docs/design.md`): waves come once the last is slain, never on a timer.
- **Fall, or get clear away, and it starts afresh.**
- To balance one: `scripts/playtest/fights.ts`; how much of a boss each is, `WORK`.

## The Faction Champions (Trial of the Crusader)

The other side's fourteen, of whom six fight you at once: two healers, two who fight hand to hand and two of any but healers, another six each time. They stand in a line before their stand till you come. Slain, they stay down; those who heal mend whoever's worst off. Each wears his class's Tier 9 on the players' own figure, a third taller, by his WoW race and sex. The two druids fight as a moonkin and a tree; the Hunter has his cat and the Warlock his felhunter, who go when they do.

| Side | Who | What | Moves |
|---|---|---|---|
| The Alliance | Tyrius Duskblade | Human Death Knight | Death Grip, Death Coil, Frost Strike |
| The Alliance | Kavina Grovesong | Night Elf Druid (Balance) | Starfire, Wrath |
| The Alliance | Melador Valestrider | Night Elf Druid (Restoration) | Nourish, Regrowth |
| The Alliance | Alyssia Moonstalker | Night Elf Hunter, with Cat | Aimed Shot, Explosive Shot |
| The Alliance | Noozle Whizzlestick | Gnome Mage | Arcane Explosion, Arcane Barrage, Frost Nova |
| The Alliance | Velanaa | Draenei Paladin (Holy) | Holy Light, Flash of Light, Holy Shock |
| The Alliance | Baelnor Lightbearer | Human Paladin (Retribution) | Divine Storm, Judgement of Command, Avenging Wrath |
| The Alliance | Anthar Forgemender | Dwarf Priest (Discipline) | Penance, Flash Heal, Mana Burn |
| The Alliance | Brienna Nightfell | Human Priest (Shadow) | Mind Blast, Vampiric Touch |
| The Alliance | Irieth Shadowstep | Human Rogue | Fan of Knives, Shadowstep |
| The Alliance | Saamul | Draenei Shaman (Restoration) | Lesser Healing Wave, Riptide |
| The Alliance | Shaabad | Draenei Shaman (Enhancement) | Lava Lash, Earth Shock |
| The Alliance | Serissa Grimdabbler | Gnome Warlock, with Zhaagrym | Shadow Bolt, Hellfire |
| The Alliance | Shocuul | Draenei Warrior | Charge, Bladestorm, Overpower |
| The Horde | Gorgrim Shadowcleave | Orc Death Knight | Death Grip, Death Coil, Frost Strike |
| The Horde | Birana Stormhoof | Tauren Druid (Balance) | Starfire, Wrath |
| The Horde | Erin Misthoof | Tauren Druid (Restoration) | Nourish, Regrowth |
| The Horde | Ruj'kah | Troll Hunter, with Cat | Aimed Shot, Explosive Shot |
| The Horde | Ginselle Blightslinger | Forsaken Mage | Arcane Explosion, Arcane Barrage, Frost Nova |
| The Horde | Liandra Suncaller | Blood Elf Paladin (Holy) | Holy Light, Flash of Light, Holy Shock |
| The Horde | Malithas Brightblade | Blood Elf Paladin (Retribution) | Divine Storm, Judgement of Command, Avenging Wrath |
| The Horde | Caiphus the Stern | Forsaken Priest (Discipline) | Penance, Flash Heal, Mana Burn |
| The Horde | Vivienne Blackwhisper | Forsaken Priest (Shadow) | Mind Blast, Vampiric Touch |
| The Horde | Maz'dinah | Troll Rogue | Fan of Knives, Shadowstep |
| The Horde | Thrakgar | Orc Shaman (Restoration) | Lesser Healing Wave, Riptide |
| The Horde | Broln Stouthorn | Tauren Shaman (Enhancement) | Lava Lash, Earth Shock |
| The Horde | Harkzog | Orc Warlock, with Zhaagrym | Shadow Bolt, Hellfire |
| The Horde | Narrhok Steelbreaker | Tauren Warrior | Charge, Bladestorm, Overpower |

## The Gunship Battle (Icecrown Citadel)

You're on your side's ship, The Skybreaker or Orgrim's Hammer, and the other lies alongside. Three boarders at a time fall on your deck, and for each one slain your cannons answer: nine sink her. At two thirds and at one third their mage freezes your guns: take a rocket pack over, slay him, and take theirs home. Their captain is at you while you're there; he's beaten back at a quarter of his health and never killed, as in WoW. Nobody walks between the decks.

| Who | Stands on | Moves |
|---|---|---|
| Kor'kron Reaver | the players' Orc, as the Horde's guards | none of his own |
| Kor'kron Sergeant | the players' Tauren, as the Horde's guards | Bladestorm, Wounding Strike |
| Kor'kron Axethrower | our axe-throwing Troll | none of his own |
| Kor'kron Battle-Mage | our Blood Elf mage | Below Zero |
| High Overlord Saurfang | the players' Orc, in his own plate | Cleave, Rending Throw, Battle Fury |
| Skybreaker Marine | the players' Human, as the Alliance's guards | none of his own |
| Skybreaker Sergeant | the players' Human, as the Alliance's guards, in gilt plate | Bladestorm, Wounding Strike |
| Skybreaker Rifleman | our Dwarf rifleman | none of his own |
| Skybreaker Sorcerer | our Gnome mage | Below Zero |
| Muradin Bronzebeard | the players' Dwarf, in his own plate (`scripts/blender/raidmen.py`) | Cleave, Rending Throw, Battle Fury |

The Skybreaker is `dg_icc_skybreaker` (`scripts/blender/dg_ships.py`), Orgrim's Hammer `dg_icc_gunship`; the Horde's characters have the two the other way about (`OVER_THE_WAY`, `maps/pact.ts`).

## Valithria Dreamwalker (Icecrown Citadel)

She's found with half her health and never hurt. Whoever comes for her and is slain gives health back to her, half as much while a Suppresser's still up; whole again, the fight's won. In WoW her healers do it from inside the Dream: with one player of any class, slaying her captors does.

| Who | Stands on | Moves |
|---|---|---|
| Risen Archmage | our lich, in purple | Frostbolt Volley, Column of Frost |
| Suppresser | our geist | none of his own |
| Blistering Zombie | our vargul, green and blistered | Acid Burst |
| Blazing Skeleton | our skeletal mage, in his plate and red skirts | Fireball, Lay Waste |
| Gluttonous Abomination | our abomination | Gut Spray |
| Rot Worm | our grub | none of his own |

She lies in her ring as WoW has her, a piece of the room (`dg_icc_dream`, `dg_ships.py`).

## Wushoolay (Zul'Gurub)

An ordinary boss, the fourth of the Edge of Madness: Forked Lightning, Lightning Cloud, Chain Lightning. He's the players' Troll in his own plum and green (`raidmen.py`).

## The pictures

From WoW's wiki, looked at large; none are kept here. Wushoolay: display 15269 (not `Wushoolay.jpg`, another troll's). Champions: each one's own. The ships: Skybreaker deck.jpg, Skybreaker-sideview.jpg, Orgrim's Hammer ICC.jpg, Orgrim's Hammer cannons.jpg, Icecrown Gunship Battle.jpg. Muradin: display 30508. Valithria: Valithria Dreamwalker dragon.jpg, Valithria Dreamwalker.png, display 30318; those who come for her: displays 7919, 22773, 25592, 22124, 7858.

## Set beside them (2026-12-28)

Fifty entries listed, all fifty pictured, all in the game. Drawn one by one with `__foe('<name>')` (`src/bossIcons.ts`, `bosses.html`) and looked at beside WoW's. What strays, and why:

- **The Horde's champions** wear the same Tier 9 as the Alliance's. WoW gave the Horde a Tier 9 of its own (dark, spiked, with red); ours has one look a tier.
- **The enhancement Shamans** hold a staff, where WoW's have a weapon in each hand: our Shamans' figure holds only staves.
- **The shadow Priests** aren't in their dark see-through form, nor the gunships' troll and dwarf in their WoW armour: they're our guards, as they stand in the zones.
- **The Blistering Zombie** has a vargul's axe, and no boils standing off his back.
