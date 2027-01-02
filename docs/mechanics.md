# Warrior: mechanics

Every rule and number in the game. Numbers live in code (`src/engine/tuning.ts`, `src/engine/talents.ts`,
`src/engine/loot.ts`, `src/engine/world.ts`); keep this file in step with them. `src/engine/mechanics.test.ts` checks
the talent, suffix and enemy tables against the code. Four classes: the Warrior, the Hunter, the Mage and the Rogue (below). Why things are the way they are: `docs/design.md`.

## The character (kept)
Early-WoW style: the character levels up for good, talents change the abilities, and gear (greens only, for now) adds
stats. Everything is saved in the browser (`warrior-character`).
- **Levels 1–60** (Steve 2026-12-17: the cap was 30; now WoW's, with the zones at WoW's own levels, `ZONE_LEVEL`).
  Everything that grows with level grows at **`pace`** (tuning.ts: 1 at level 1, 30 at level 60), the pace it grew at when
  the cap was 30: every two levels now are one of then, and level 60 is as strong as 30 was. Unlock levels moved to
  2L − 2 (Rend 6 → 10, Execute 18 → 34), but WoW's own where it has one (Tame Beast, the Searing Totem and the
  Voidwalker 10, the Succubus 20, the Felhunter 30, riding 40, swift mounts 60). A character from before has its level and its gear's
  item levels moved onto the new scale (`to60` in profile.ts: 30 is 60) and starts its new level from 0 XP.
  **Quests** and kills share the XP (a kill pays 11× its type's XP to level 5, easing to half that by level 20: `killPay`; Steve 2026-12-25; it was 2.5× while there were four times the mobs. A boss 2.5×, a dungeon's mobs 0.35 of a kill's, `RIFT.xp`); it's kept whatever happens. XP is shown
  ten times what it once was (`XP_SCALE`, Steve 2026-12-20: "normal mobs give me 1 XP"; a same-level wolf then gave
  about 25 all the way to level 20): saves from before have their XP multiplied up on loading (profile.ts, runSave.ts). The first levels come quickly:
  **200, 480, 720 and 1,000 XP** to reach levels 2 to 5 (the first quest is level 2), then **1,800, 2,800, 4,000, 5,500 and 7,000** to reach 10, a climb and not a wall (Steve 2026-12-25). From **level 10** every level takes
  **5.6 quests' XP at your level** (twice what it was: Steve 2026-12-30, "flying through the zones too quick"; a character from before keeps its level and how full its bar was, `onNewCurve`; `LEVELLING` in tuning.ts: `5.6 × QUEST.xp × mobScale(level).xp`, rounded to 10), so
  every level to 20 takes the same, and past it **about 2% longer than the last, level 59 twice level 20** (`LEVELLING.longer`; Steve 2026-12-25): about two quests with their kills, or ~50 kills of your level alone at 10, ~70 at 20 and ~140 at 59
  (Steve 2026-12-20: XP felt too low at level 7, "have it feel the same as before 7"; this replaced the WoW version's
  levels twice as long from level 6 and the curve growing steeper past level 22). The mobs' levels are yours, inside their zone's range: Zone levels, below.
- **The ding:** each level heals you fully and raises your attributes: **+3 Strength, +2 Stamina, +1 Agility, +1
  Spirit** (from 20 / 20 / 15 / 15 at level 1; only what's above the level-1 values counts, the same as gear's
  points). That's +3% damage, +4 max health, +0.4% crit and 3% faster health back per level, plus a **talent point** every level from level 10. No menu: the fight carries on.
  What's seen and heard (Steve 2026-12-27; `src/ui/ding.ts`): WoW's pillar of light. Light gathers at your feet, then, as the drum lands, a curtain of gold streaks goes up round you, white hot at the foot, with one thin
  beam shooting up out of it and two ribbons of light winding up round that, and the level's number is struck on to the screen. **An achievement** has the same pillar smaller in purple, **a new standing** with a faction
  smaller still in green. One at a time, never behind a card: a quest board you were handing in at comes back 2.6 s after a level.
- **Level power:** with that Strength, your damage grows **×1.5 every six levels** (the same as enemies' health over six levels), so a fight with a mob of your own level
  takes about the same number of hits at every level; a zone's mobs rise with you only as far as its range (below), so you outgrow a zone as
  you level. A camp mob of your level takes about **twenty-four swings' worth** (enemy health is tripled for the WoW-style
  fight, Steve 2026-12-18: half again on the double it was; fewer with abilities).
- **Talents**: **one point every level from level 10**, as WoW's (51 at level 60), spent in the class's
  tree (below). **They're seen and spent on the Character screen** (Steve 2027-01-02: "No need to visit class trainer except to reset talents points"),
  wherever you are, and work straight away: **Talents**, over Achievements, turns gold with "N points to spend" while there are any
  (and your portrait wears a red dot). Spent points stay spent till **Reset talents** at the class's trainer in a city (free; asked first, and only there once a point is spent). Points to spend put no mark on the trainer, the maps or the flight master's list.
  With the first point a card explains talents (once per character, after the ding's other cards): what they do, and where to spend them, over a crop of the class's own tree.
- **Riding** (from **level 40**, once **Apprentice Riding** is bought from the class's trainer for **2 gold**, `MONEY.riding`, and a mount from any city's market; a Paladin's and a Warlock's comes with a mount, for an ability's price: Mounts, below): run for **3 s** (moving, not fighting, not hurt) and
  you're instantly on your mount, **60% faster**, or **100%** on a swift one (Mounts, below). You stay up standing still; fighting, any ability, or
  being hurt, puts you straight back on foot (and stopping before you're up starts
  the count again). Nothing else changes its speed (`MOUNT` in tuning.ts). No timer takes it away. **Only outside:** every zone and
  city, and a dungeon's or raid's streets, courtyards, terraces and rooftops; riding in under a roof puts you on foot (which places
  are which: `src/engine/outdoors.ts`).
- **Character** (home screen and pause menu): a paper doll with the eight armour slots round the warrior (helm,
  shoulders, chest and wrists on the left; waist, gloves, leggings and boots on the right), level and XP under him, then one row of
  weapon slots: **Main hand, Off hand, Two hand, Shield** (Two hand only from level 10 and Off hand from 16, when those
  styles are learned, unless something's already in them) (the main hand serves both weapon and shield and dual wield;
  the slots the style in use lit), then stats (health, damage bonus, crit, armour and what it takes off a hit from
  your level, dodge, parry, block; Strength,
  Stamina, Agility and Spirit: your level's, and gear's in green). The **inventory** (**8** slots to start) has a screen of its
  own, opened by the **bag** button above the Hearthstone (its picture the biggest bag bought, items in it / slots on it, e.g. 3/12, a
  red dot for something new; Loot shows the same bag): the bag's name and slots, your money, then a grid of every slot,
  item icons, each with a green ▲ or red ▼ when it's worth more or less than what's worn in its slot (for a one-handed
  weapon, the lesser of the two hands; none when equal; ▲ for an empty slot). Its worth is its base (a weapon's
  Damage by the points of your main attribute that would have you hit as hard, 1.5 to 3 a weapon level, half that with two weapons out; Armour by the Stamina that would keep you up as long, about 0.15 a point at level 19: Steve 2026-12-30; a level up that rounds to the same number gains nothing; a quiver or orb has none) plus its
  attributes, weighted by class: each point of the main attribute (a Warrior's Strength, a Hunter's Agility) 1, of
  Stamina 0.5, of a Warrior's or Paladin's Agility 0.3, of Spirit 0.25, and nothing for an attribute that isn't the
  class's (a caster's Agility, a Hunter's, Rogue's or Druid's Strength; Steve 2026-12-23). Tap one to compare it with
  what's worn (base and stat differences) and Equip it (a one-handed weapon: Main hand or Off hand, the Off hand offered only once Dual Wield is learnt (Steve, 2026-12-18); before, it just goes in the main hand) or **Drop** it (Steve 2026-12-30, in place of Discard): it lies on the ground by your feet till you leave the zone, and is picked up again only by walking back over it once you've been 6 m away (`LOOT.away`, `layDown`);
  tap a worn piece to see it. Changes made from the pause menu work straight away.
- **Selling is done at a merchant**, not from the Character screen (Steve, 2026-12-17): tap the city's **market**, or a
  settlement's market, the only place to sell (Steve 2026-12-18: every settlement has a market and a tavern, both
  given every chance to fit), for the **Merchant**: your money, then in a city its tabs (Steve 2026-12-18), **Sell** (open first, the one used most),
  **Bags** (the next one for sale) and, with riding learnt, **Mounts**. A settlement's market only buys from you (Steve 2026-12-28). Sell: the inventory grid; tap an item to see it and its sell price and **Sell** it,
  or **Sell junk** (full width, showing what it all fetches) to sell everything that isn't an upgrade at once: greys,
  what you can't use and anything no better than what's worn; the ▲ upgrades stay (Steve 2026-12-20; no "Are you
  sure?", Steve 2026-12-18).
- **Money** (Steve, 2026-12-17; `MONEY` and `BAG` in `src/engine/tuning.ts`), in copper, shown as WoW's gold,
  silver and copper coins (100 to the next; `src/ui/money.ts`), kept on the character (`gold`). **Earned:** selling at
  a merchant (junk its own worth; gear `5 + 6 × item level` copper for a green, ×0.25 grey, ×2.5 blue, ×4 epic) and
  every quest handed in (`10 + 5 × the quests' level`, shown with its XP). **Spent:** training, riding and bags. Nothing
  costs anything by the hour (no repairs).
- **Grey junk:** a kill has a **40%** chance, **15%** in a dungeon or raid (a boss or rare elite always, worth ×4), of a piece of junk
  (15% and 10% while mobs came in packs of three to six, Steve's bag filling too fast; each is worth as much more in a dungeon, so a kill pays the same), one of what WoW's own creature leaves in that place, as often as it does
  (Steve 2026-12-28; 481 of WoW's, each with its own picture: `docs/junk.md`; `greysOf` in `src/engine/junk.ts`),
  worth `(2 + 3 × pace(level)) × 0.4 ÷ its chance` copper ±30% (a boss's or rare's `(2 + 3 × pace(level)) × 4`). It can't be worn: it's kept until sold (or dropped).
  The same greys **stack**, up to **64** a slot (`BAG.stack`), sold or dropped a stack at a time; one with a stack to go on is picked up even with the bag full.
  **Auto loot junk** (a tick in the inventory, on to start, each character's own): off, greys are left behind (Steve 2026-12-24).
- **Loose copper** (Steve, 2026-12-18, from a WoW levelling clip): the folk who carry money (`COIN_FOLK`: people of every
  kind, not beasts, spirits or the mindless dead) have an **80%** chance of `1.5 × pace(level)` copper ±60% in their
  body (a boss or rare elite always, ×4), looted with the rest: all the bodies' coins at once, floating up over you
  ("4c") and into your money.
- **Loot feed:** above the bag, the last four things looted (coins, and gear and junk in their rarity's colour), each
  line fading after a few seconds (`#lootfeed`).
- **Bags:** the inventory holds **8** (the **Small Brown Pouch** you start with; Steve 2026-12-28, now junk stacks); a city's merchant sells bags one after another, each adding 4 slots for good: Green
  Leather Bag 12 (10 silver, level 1), Large Blue Sack 16 (30 silver, level 10), Large Knapsack 20 (70 silver, level 20), Traveler's Backpack 24 (1 gold 20 silver, level 30),
  Mooncloth Bag 28 (1 gold 70 silver, level 40), Netherweave Bag 32 (2 gold, level 50): 6 gold in all, as before. A character from before then has as many as they had bought, at the new sizes (Steve 2026-12-28). Each is one of WoW's own, a colour a bag (brown, green, blue, red, gold, turquoise, violet; `docs/bags.md`). The shop shows the size you'd have and the one you've now ("16 slots, up from 12"; Steve 2026-12-28). A character already carrying more than the bag holds keeps it all
  (nothing is lost), but picks up nothing more till there's room.
- **Training:** each ability past level 1 opens at its level (no card for it: a new character's second quest sends them to the class trainer, its card showing that building turning slowly),
  then is bought at the class's trainer (tap its building in the city: the **trainer screen** lists the class's abilities and riding, each
  with its price, under a **Filter** drop-down of three ticks as WoW's: **Available** (green; ready to train, the only one on at first), **Unavailable** (above your level, in red, "Requires level N") and **Already known** (grey); no line about what's next, `pace(level)² × 0.7` copper rounded clean (to 10 copper under a silver, 50 copper under 10 silver, then whole silver), never under 10 copper: 10c at levels 2 to 6, 40c at 10, 1s 50c at 20, 3s 50c at 34. The first thing to train comes at **level 2** (the first spender: Heroic Strike and its twins; Steve 2026-12-19, back from 4), and a new character's boar quest takes them past it with 20c to spend, plus Riding from level 20). Untrained, its button
  doesn't show and its tooltip says to train it. Passives are bought there too, at their level, with no card (Steve 2026-12-21: "nothing auto acquired"; Tame Beast before taming at the stable master, Searing Totem before the totem comes), all but Summon Demon (the Imp from level 1, as Charge). So are the **fighting styles** (two-handed, dual wield; the Druid's Cat Form), **the quiver's** (or off-hand orb's) **slot** and the Warlock's **demons** past the Imp (Steve 2026-12-21, "Yes those bought too"): a row each from its level, for what a new ability of that level costs (`skillsFor` in `src/ui/profile.ts`, held in the character's and the engine's `skills`, checked by `holds` in `src/engine/loot.ts`); no card for them either. Characters from before money came in
  keep every ability their level had given them (`trained` on the character; the engine's `State.trained`).
- **New at the trainer** (Steve 2026-12-31): the level-up banner says "New skill at the ..." to level 6, only at a level that brings a move (`newAt`) and once the character has been to a city (`knowsCity`). While the trainer's building glows, an orange + marks it on the mini map (at its edge when further) and the city's map. So are the market (coins), blacksmith (anvil) and library (scroll), each on a medal while it glows; a settlement's market on the mini map alone, once it's in it.
- **Ranks** (Steve 2026-12-18): every button ability has a new rank every **8 levels** from the one it's learnt at, to 60
  (Rend 4, 12, 20 … 60; each class's moves come in WoW's order for that class (Steve 2026-12-19) on the same eight levels
  (1, 2, 4, 6, 12, 22, 26, 34), but every class's damage-over-time and area moves at 4 and 6, so its early moves are
  always of use (Steve 2026-12-19: no crit, low-health or interrupt moves that early), and Heroic Strike's twins keep their
  own step, `rank2` (2, 8, 16 … 56 as WoW's), so something new comes **every two levels**; every rank and every skill to train comes at an even level, as Steve asked, so those learnt at level 1 rank up at
  10, 18, 26 …; what deals no damage has one rank, as do the passives). Ranks are bought only at the class's trainer in the city, each for what a new
  ability of its level costs (`MONEY.train`, 1.7 to 2 gold in all to 60). An ability grows with your level as everything
  does not grow with your level at all: as WoW's, the **rank carries the growth** (Steve 2026-12-18: an untrained rank
  should clearly fall behind). Each rank hits as an ability would halfway to the next (4 levels after the rank's own
  level, ×1.5 a six-pace step), so a newly trained rank is about **a third stronger** than the one before, and one left
  untrained falls further behind every level (an eighth under your level's once its next rank is out, while that rank
  would be a seventh over it; a third under by the rank after). Auto attack, gear and talents aren't held. The trainer lists each ability's next rank (Available, or
  Unavailable with its level) and the rank held (Already known), and **Train all** buys every rank ready, lowest first, as
  far as the money goes. Ranks add more than damage, as WoW's (`RANK.extra`): each rank past the first lengthens
  Charge's stun by 0.1 sec and gives 1 more rage, and lengthens Thunder Clap's slow by 1 sec and Concussive Shot's by
  0.5 sec (Concussive Shot gives 1 more Focus too); their twins likewise. Each row says what it teaches: a new ability its line, a new rank its gain over the one before
  in green ("+11 damage (46 → 57)"), a new ability what it hits for, by each rank's own figure as WoW's tooltips
  give it (`abilityFigure` in `talents.ts`, as shown at the rank's level: fixed by the rank alone, not gear, talents or level; Heroic Strike's,
  Cleave's and Arcane Shot's the bonus on top of the swing or shot, "+44 damage"); tapping a row opens the ability's whole
  tooltip for that rank, with "vs Rank N" as the bag's gear comparison and a Train button. The ability's tooltip shows its rank and "Rank N waiting at the …" when one is. Characters from
  before ranks have every rank of what they'd trained that their level allows.
- **A new character** starts with a poor (grey) **Worn Shortsword** and **Battered Buckler** on and nothing else.
  Unarmoured, he shows no helm, a mended brown wool shirt (no cape) with a leather belt, dark wool trousers, bare hands and leather boots (`src/ui/clothes.ts`; every class and race, slot by slot).
- Greens go into the inventory **the moment you pick them up**: on if their slot is empty (working at once; armour,
  shields and two-handed weapons only: a one-handed weapon always goes into the inventory, so you choose main hand or
  off hand), otherwise into the inventory; with it full they're lost ("Bag full"; the summary says how many).

## The two sides
Steve 2026-12-24, "Playing as the Horde". A character's race is their side for good (`src/engine/sides.ts`): **The Alliance** (Human, Dwarf,
Night Elf, Gnome, Draenei) or **The Horde** (Orc, Forsaken, Tauren, Troll, Blood Elf). New character shows both, a column each; the names
are WoW's own (Steve 2026-12-25). What the side changes:
- **The city:** Stormwind, or **Orgrimmar** (`src/engine/orgrimar.ts`, `docs/orgrimar.md`), with the same things to do: Meeting Stone,
  flight master, inn, market, smithy and a trainer for every class (Warrior at the Hall of the Brave, Paladin and Shaman at Grommash Hold, Hunter at the Hunter's Hall, Mage
  at the Darkbriar Lodge, Rogue at the Shadowswift Brotherhood, Priest at the Spirit Lodge, Warlock at the Darkfire Enclave, Druid at the Elders' Lodge, an oxkin tent).
- **Its other capitals** (Steve 2026-12-25; `docs/capitals.md`): Ironforge, Darnassus and the Exodarr for the Alliance, Thunder Bluff, the Under City and
  Silvermoon for the Horde, Shattrath and Dalaran for both. Each has all the first city has, a trainer for every class included (in Stormwind's own building for them, by the same name, or Orgrimmar's in Thunder Bluff: Steve 2026-12-27), and its flight master flies to
  the others and to every zone. The one last flown to is the one the Hearthstone goes back to.
- **Where you land:** in 34 zones the Horde has a town of its own (`PACT_TOWNS`, `src/engine/maps/pact.ts`: Hammerfall, Tarren Mill, Grom'gol
  Camp...), with its own people, houses (the orcs' stone inns and burrows, the oxkin's tents, the trolls' thatch, the Forsaken' slate: `docs/horde-towns.md`) and flying beast; the Alliance's is another place on the map. The other zones' towns serve both.
- **Quests:** the same quests, given by the side's own people. In the eleven zones where WoW's Horde has no town (Elwynn, Westfall, Redridge, Dun
  Morogh, Loch Modan, the Wetlands, Teldrassil, Darkshore, Duskwood, Deadwind and the Blasted Lands) the Horde has a scouts' camp to land at and
  no quests on its board. Its first three are in Durotar, Mulgore and Tirisfal. Nor has the Alliance any where only the Horde has a town (Steve
  2026-12-25): Durotar, Mulgore, Tirisfal, Silverpine, the Barrens and the Badlands (`questsFor`). You can still fly to them and fight; one already done is handed in, any
  other comes out of the log (`tidyBounties`), and the achievements for quests in every zone ask only for those that give your side some.
- **The other side's towns** (Steve 2026-12-25; `docs/rival-towns.md`): where they have a town in WoW it stands in your world too, with its houses, walls and
  road, but held against you by its own people (`src/engine/garrison.ts`): Astranaar by Sentinels and druids, the Crossroads by grunts and shamans. So do their
  posts (`src/engine/maps/posts.ts`). Each guard goes by his place ("Astranaar Sentinel"); they give XP and coin as any mob, and each people has a quest against its places (Steve 2026-12-25: "Add quests to slay mobs in those settlements"; `src/engine/assaults.ts`): one place a zone for each people, its town or the first post it leads, and only that place's guards count, whoever they are. A new character's first set has none; after that about one set in three or four has one.
- Everything else (mobs, dungeons, gear, levels) is the same for both. The side is in the world's seed (`sideOf(state.townSeed)`).

## Zone levels
**Every zone rises with you through a range of levels** (Steve 2026-12-27: "level with you to a point. E.g. Westfall could be 10-17"; `RANGE`, `zoneLevelOf`): every
mob in it, its quests and its boss are your level, never below the range nor above it, so the whole zone is one colour: white all through its range, red below it, green
then grey once you've outgrown it. Rare elites, heavies, named villains, the boss and his guards are tougher than the rest (`lift`: by as much as one to three levels in health, blows and XP),
but show the zone's level and are hit as often as the rest. A mob keeps the level it woke at; the next to wake has your new one. There's no difficulty setting: which zone you're in is the difficulty.

| Colour | The zone's level | To fight | XP |
|---|---|---|---|
| Grey | 10+ below yours | no contest | none |
| Green | 3–9 below | easy | less the further below |
| White | within 2 | normal | full |
| Red | 3–9 above | hard: more misses, harder blows | +15% a level over yours, up to ×2.2 (`MOB.xpRed`, `xpRedMax`) |

- **The ranges**, WoW Classic's own stopping three levels short of its top (a zone stays white two levels past its last), but for those WoW runs to 60, which stop at 58: Elwynn Forest, Dun Morogh, Teldrassil, Tirisfal Glades, Durotar, Mulgore, Eversong Woods, Azuremyst Isle, the Scarlet Enclave (the Death Knights') **1–9**; Westfall, Darkshore, Loch Modan, Silverpine Forest, Ghostlands, Bloodmyst Isle **10–17**; The Barrens **10–22**; Redridge Mountains **15–22**; Stonetalon Mountains **15–24**; Ashenvale, Duskwood **18–27**; Wetlands **20–27**; Hillsbrad Foothills **20–32**; Thousand Needles **25–32**; Alterac Mountains, Arathi Highlands, Desolace **30–37**; Stranglethorn Vale **30–42**; Dustwallow Marsh, Badlands, Swamp of Sorrows **35–42**; The Hinterlands, Feralas, Tanaris **40–47**; Searing Gorge **45–47**; Blasted Lands, Azshara **45–52**; Un'Goro Crater, Felwood **48–52**; Burning Steppes **50–55**; Western Plaguelands **51–55**; Eastern Plaguelands **53–58**; Winterspring, Deadwind Pass, Silithus, Moonglade **55–58**.
  All of Outland and Northrend is 60. Each side has two white zones or more at every level (`pact.test.ts`). The range is what's shown, at the flight master, on the board and in the Lore Library (`levelWords`), in its colour for you.
- **Your race's own capital is at the top of the flight master's list**, and **All cities** under it shows your side's others (Steve 2026-12-26).
- **The flight master lists only Normal zones** until you tick more under **Filters** (Steve 2026-12-26): Impossible (skull), Difficult (red), Normal (white), Easy (green), Trivial (grey), after WoW's
  quest difficulties; kept on the device. Highest level first; the zones you hold quests in are always listed, on top, and your side's cities at the foot.
- **How much of a zone is done** is at the end of its row on the flight master's list, in whole per cent (Steve 2026-12-27; `zoneTallies`, `src/ui/dungeonLeft.ts`). Tapped, it opens what's left under the row, as the Meeting Stone does for a dungeon: its boss, its places,
  its named villains (those your side fights, quest or no quest; Steve 2026-12-28), its rare elites, and every companion and rare mount its own mobs can leave (one got in another zone counts). The rest of the row still flies you there.
- **They stay low at 60** (Steve 2026-12-26, "old zones stay low"): there you quest in Outland, Northrend and the last few of the old world.
- A zone ten levels or more above you gives no quests yet; you can still fly there. Outland and Northrend open at 60.
- Mobs of levels 1–9 have 70% of the health and damage, the rest coming back a little each level to full at 15 (`EASY`), and below level 6 quests ask half as many, to learn on.

**The quest board** (Steve 2026-12-25: "Each zones settlement will have a bounty board, giving players 3 quests for that zone"; `boardSpot` in `town.ts`, `stockBoard`): one in every
settlement your side has quests in, by the middle of its green (Steve 2026-12-26); none in the cities. It holds **three** quests, all of that zone, all to fight for, never two on the same mobs nor on those of the set before while
there are others, any of the zone's as likely as another but a boss (`RAMP.boss`, 5 times, never two sets running) and a slay quest against the other side's posts (`RAMP.assault`, 3 times). **With every place in the zone found and its boss never slain, his quest is always in the next three** (Steve 2026-12-28; `bossNext`), or takes a place among three nobody has taken yet; rare elites left don't hold him back. Taken together, handed in at the same board
**as they're done, one at a time if you like** (Steve 2026-12-26: "Allow players to turn in 1 quest at a time"): each gives **XP** (its own, and a third of what the set used to pay at the end) **and coin** (`MONEY.quest`; Steve 2026-12-26: "Also give coins for quests"), and **with the third an item** drops
out of the board; then the next three are up. Each quest on the card has its own **Hand in**, dim till it's done, and at the bottom **Hand all in**, dim till every one left is (Steve 2026-12-26); after one the card stays up while another is ready to hand in, else it closes (Steve 2026-12-27); the card says how many of the three are in. Quests half done stay in the log while you're elsewhere, **nine at most, so three zones' sets** (`QUEST.log`; Steve 2026-12-26), those of the zone you're in at the top, and the board there waits for them. A character from before the boards keeps what it had earned: what was done is paid
out as they next enter the world (`settle`), the rest is dropped.

## The townsfolk (only for show)

Nothing here can be won, missed or got in the way of (Steve 2026-12-27; who and where `src/engine/townLife.ts`, how they go about it `src/ui/folkLife.ts`).

- **Work**, in every settlement and city: a smith at an anvil, a woodcutter at a block, someone sweeping their step (three in a city), stallholders before the market, people on benches and round the fire. Each works a while and rests a while; hammer and axe are heard within 13 m.
- **Guards**: a pair at up to five of a city's great doors, two more pairs walking the streets; a settlement has one walking a beat besides those at its gates. A city has about fifty people in all.
- **Walkers** (three in a settlement, ten in a city) go to a door and in at it for a while, to a stall, the well or the board, or for a word with someone, by the paths and round whatever's solid.
- **In the rain** (Steve 2026-12-28) whoever has nothing to do, on their feet or on a bench, jogs in at the nearest door over the first 7 s, and comes back to their place some 2 to 18 s after it stops. Whoever's working stays out: the trades above, guards, quest givers and the flight master. Come to a town already in the rain and they're in. It never rains in Stormwind. Not for snow or sand.
- **You coming by** (within 6 m): each has their own way, a glance, a nod, a turn or nothing. They step aside for you, further when you're mounted, and round one another. A guard salutes anyone of level 40 or more, fist to heart, at most every 45 s. Never a wave or a cheer.
- **Leaders and well-known people** (Steve 2026-12-28): 60 of WoW's own stand in the ten cities, each in their own place and clothes: Varian, Thrall, Sylvanas, Magni, Tyrande, Velen and the rest (`docs/city-people.md`; `src/engine/cityPeople.ts`). Nobody's name is shown (Steve, the same day). They give no quests and never leave their place, rain or not, but for Ol' Emma, who walks to the well and back.
- **Well-known people in the zones** (Steve 2026-12-30): 178 more, from Mankrik to the Lich King, each on WoW's own spot in 57 zones (`docs/zone-people.md`; `src/engine/zonePeople.ts`). Only for show, no name shown, as the cities'; the same in both sides' worlds.
- **Well-known people inside dungeons and raids** (Steve 2026-12-31): 159 more in 176 places in 46 of them, from Brann Bronzebeard to the young Thrall (`docs/zone-people.md`). The same: only for show, no name shown. A few wait for one side alone: Jaina or Sylvanas in the Frozen Halls, Muradin or Saurfang in Icecrown Citadel.

## Critters (only for show)

WoW's own small animals (Steve 2026-12-28), about a hundred kinds, where WoW has them: 114 zones, dungeons and cities (`src/ui/critterSpots.ts`; the census `docs/critters.md`). They can't be aimed at, give no XP, coin or loot, and get in nobody's way.

- **Left alone** they amble or hop a few metres round their own place, graze or nose about, and squirrels, rats and marmots sit up. Toads and crabs keep by the water, and go into the shallows.
- **You**: they mind you no more than WoW's do, but step from under your feet (0.75 m, 1.4 m mounted).
- **Blows**: any that lands on the ground, with damage in it, kills those within its reach (a Thunder Clap, a falling Blizzard, burning ground) and sends those up to 3.5 m past it bolting. A dead one lies 14 s and is back at its place after 4 minutes. A wisp can't be killed.
- They're off with the particles (Settings), as the birds are.

## The world (no runs)
- **There are no runs** (Steve 2026-12-17: "Remove the concept of a run"). Each character has one world that goes on
  for good, as WoW's: where they are, their quests, the zones they've opened. Nothing ends it; **Log out** (pause menu:
  Settings, Log out, then Close at the foot to go back to the game) is logging out: everything's kept as it is and it's to the character select. (In the code
  the world in progress is still the `RunSave` in `src/ui/runSave.ts`.)
- The home screen is a **dashboard** (`title` in `src/main.ts`, its figures in `src/ui/dashboard.ts`): a row for each character,
  the last played first, with their portrait and level, class icon, name in their class's colour (`CLASS_COLOUR` in
  `src/ui/classes.ts`), then achievements earned of all there are for them, currency (no copper past a gold, no silver past a hundred) and time played. Tap a row to pick; its pencil changes name, race or sex, or deletes; **+ New
  character** ends the list. After it, at the foot of the list, the total time played (deleted
  characters' too, and nothing else of theirs: the box that asks before deleting says what goes with them); under the list, always in reach, **Enter world**. Tapping a portrait shows that character on a dais (swipe to spin) with their pet and
  companion. Dais and homeland are their race's, after WoW's own
  character screens: a filmed picture each, the character lit to match, with flames, snow, fireflies or petals live over it (`docs/dais.md`). (Settings top right; the Character screen is the portrait in the world). Picking only shows them; Enter world as
  another character swaps them in first (a reload, then straight in). Enter world carries on just where you were when you quit; a brand-new character starts in their
  town. A reload on the character select stays there (for that session). **Opening the game goes straight into the
  world** as the character last played, where they were; only a first-time player starts on the character select.
- A new character starts in **your town**, by its flight master (Stormwind's in the Trade District, a step from the Meeting Stone), his gryphon beside him on its roost ( each settlement's flight master is its WoW town's, with a gryphon, hippogryph, wyvern or bat: `docs/flight-masters.md`), at full health, with your level, talents
  and gear; its name comes up. The town is kept; **New town**, under a divider at the foot of the
  flight master's list, asks "You will leave [the town] forever. Continue?" and, on Continue, lays out a new one and
  flies you there (your quests carry on), kept from then on. The way out is the flight master's: no city's gate is walked through.
- **The quest loop** (Steve, 2026-12-15; every zone, 2026-12-17): **every zone out in the wild has quests**: land
  anywhere and **three quest givers** about its **settlement's** square each offer a quest of that zone (judged on the
  layout you landed in), a gold **!** over their head (and on the maps), drawn big with a gold glow (the ? to hand in too; a grey ? plain). **Every zone's quests pay alike**: there is no
  bonus zone (Steve 2027-01-01). A quest pays two thirds of the XP in the table below (`QUEST.pays` in `tuning.ts`), and one off a
  settlement's board its share of the set's on top (`BOUNTY.xp`), which makes it up to the table's. Leaving a zone, its givers' offers go (a fresh lot next visit, none twice in a visit). **At most 9 quests on at once** (`QUEST.log`; taken or done and
  not yet handed in): a giver tapped with the log full says "Your quest log is full (9)" in red. **Abandon Quest**: tap
  a quest in the log to open its card, **Abandon Quest** at its foot, tap again to be sure; anywhere, any time; its
  count goes and its giver offers it again (a boss quest's boss, if up, sinks back). **Tap one** within **5 m** to see their quest (its name, what it asks, its reward): **Accept**
  takes it (its name and what it asks show in a banner); further off, "You are too far away!" in red. All three can be on at once (up to six from anywhere), and **every quest taken counts each kill** that it wants (two on goblins both go up). A taken quest's
  giver has a grey **?**; once it's done (a banner: "Objectives complete") a gold **?**: go back and tap them to
  **Complete Quest** for its XP and reward; then they've nothing more. Hand them in one at a time or all together.
  **Follow-ups** (Steve, 2026-12-15: never a clean place to stop): handing a quest in, its giver **offers another at once**
  (their gold **!** is back, a banner "More work"), a fresh quest of the zone (none twice since the quests came there),
  up to **6 from each giver** (`CHAIN.steps`; 18 a zone, Steve 2026-12-17: 60 should take twice as long as 30 did), the card saying "part 2", "part 3"; once a zone's fresh quests run
  out, more of the same work (a quest done there before, never one a giver has on now). **At your level** (Steve 2026-12-18: "the first quests for the entry level or 1 over, then progressively harder",
  then "just do it based on my current level"; within the 3-in-4 fights): a quest's tier is that of the camps you'd do
  it at (the lowest tier one area holds enough of its mobs at; things by camps likewise; a boss the top, a villain tier
  2, errands and things in the open tier 0: `questTier`), and a giver's quest is of the hardest tier whose mobs are no
  higher than you (`RAMP`, `campLevel`): at a zone's entry level its easiest camps, a tier up each time you pass the
  next tier's level, back in a zone you've outgrown its hardest; if none is left at that tier, the nearest below it
  (each tier lower 0.3× as likely again). **Once every giver has nothing more, the quests move on**: a new zone is picked (never the one just done)
  with three new quests, and a **letter** (WoW's breadcrumb quests, Steve 2026-12-17) for that zone's settlement: a banner "A letter for [settlement] · [zone] · take it there for +N XP", and it stands at the top of the quest log ("A letter for [settlement] · [zone] · walk or fly there · +N XP"). **Walking into that settlement** (`updateCrumb`, `inTown`)
  delivers it: **0.35 × a quest's XP** (`CHAIN.crumb`), a banner "Letter delivered: [settlement]", and its flight path if you didn't know it yet.
  **Reaching the next zone's level** (Steve 2026-12-18: the lowest of its levels, `guideLevel`) sends the
  letter at once (`moveOn`), whatever's left where the quests were: they move to the zone they've never been in that's just
  opened (the givers where you stand keep their offers).
  **A new character's start** (Steve 2026-12-18, as new humans in WoW start at the abbey; `intro` in `sim.ts`, `Build.intro`):
  a new character (level 1, no XP, Goldshire's flight path not found) starts in **Goldshire**, its flight path known, at
  the **back of the settlement facing its three quest givers** (Steve 2026-12-19; `overlook` in `town.ts`, `OVERLOOK` in
  `tuning.ts`: as far from every gate as can be, each giver in sight past the buildings and in the camera's view, within
  17 m), the first of them **Marshal Edric Hale**, the only one with work till you're back from the city (Steve 2026-12-19:
  the other two offer theirs once you return; `held` in `sim.ts`). His first quest is always **Root Them Out** (slay
  boars, halved below level 6 as every early quest; boar camps in the next fields). Handed in (level 2 to 3: below level 6
  a quest or a breadcrumb gives **at most half a level's XP**, `QUEST.early`; Steve 2026-12-19), his next is **Report to Your
  Trainer** (`trainer`): carried (done at once), the card showing your trainer's building turning slowly; in the city the
  guide leads to its door, and **tapping the building** hands it in (level 3 to 4), then opens the trainer to buy
  the ability you'll have by then. Back in the city, **Gate Warden Hollis Brand** (a guard just inside the grand north
  gate, gold **!**; `HERALD` in `town.ts`, `WARDEN` in `story.ts`, the city's one quest giver) offers **A Letter for
  Goldshire** (`letter`): the letter above, back to Goldshire by the road through the gate or by gryphon (taking no room in
  the log). The Marshal has more work once you're back (his part 3 on). Neither quest is ever offered by a zone (`off`).
  **Visits in the city**: the first set of three handed in at a board puts **Visit Your Trainer** in your quests, and after that a set does only once you've gone **4 levels** without
  opening your trainer's building (`TRAINER_CALL`, Steve 2026-12-28); a set handed in with the bag full puts a visit to the market there. Opening the building does it.
  **Rewards to choose** (WoW's): every quest offers **3 items** (`CHAIN.rewards`), rolled when it's offered and shown on its
  card from the start under "Reward options:", none picked (icons with the green ▲ or red ▼ against what's worn; tap one to see it, again to close it, with how it changes your stats against what's worn in its slot, as the bag shows it: "vs" the worn piece, a column per hand for a one-hander), of your own class, each a
  different kind of piece where it can be (pieces you're missing likelier, as drops), always greens (Steve 2026-12-18: blues come only from mobs).
  Taking it, the card says "New Quest" with its objectives, the rewards small as a preview, and Accept / Decline. Handing it in looks
  unlike it (WoW's reward panel): "Quest Complete" on a gold band over a gold-edged page, no objectives, the giver's thanks,
  then "Choose your reward:" with the items big and glowing, none picked; **tap the one you want** (Complete Quest waits till you do; the others dim); it goes straight into your bag. The XP comes after the items ("You will also receive").
  Slay and loot quests ask a count by your level, whatever the quest (`QUEST.ramp`; Steve 2026-12-21: easing you in while you have few skills): slay 4 at levels 1 to 3, 5 at 4 and 5, 6 at 6 to 9, 8 from 10, 10 from 20; loot 3, 4, 5, then 6 from level 10 (9 to 30 and 6 to 12 until mobs lasted longer, Steve 2026-12-25); never more than the quest's own count (times the bounty's, `BOUNTY.more`), so scarce mobs (ogres, dreadlords) ask fewer. **Mobs that stand alone** (beasts, elementals, the heavies) are asked for by **three quarters** of that (`QUEST.lone`, rounded up). The count is **fixed as you take the quest** (`Giver.need`): levelling up doesn't change it (Steve 2026-12-23). Gather and use quests ask half below level 10, rounded up. A zone is picked from those with at least three quests it has
  enough of the right mobs for (at least need ÷ chance of them in **one mob area**, so it's done in the one place: Steve
  2026-12-18; cleared camps come back) or whose boss it is (bosses set aside, `off`, aren't offered); then its three quests, all
  different, at most one boss, and none in a run's first three. **Zones open by level** (`ZONE_LEVEL` in `tuning.ts`,
  Steve 2026-12-16), in the order of the WoW zones they stand for, at WoW's own levels (Steve 2026-12-17, the cap 60): Elwynn Forest (Elwynn) 1,
  Duskwood (Silverpine, Duskwood) 10, the Barrens (Barrens) 14, Ashenvale (Ashenvale) 18, the Skyspire
  Canyons (Stonetalon, Thousand Needles) 22 (Ashenvale first, as in WoW, breaking up the rocky zones), the Swamp of Sorrows
  (Wetlands, Dustwallow, Swamp of Sorrows) 26 (before Stranglethorn, as the Wetlands), Stranglethorn Vale (Stranglethorn) 30, Azshara (Booty Bay's cape, west of Thornmaw: Steve 2026-12-17) 35,
  the Hinterland (Hinterlands) 40, Feralas (Feralas) 42, Tanaris (Tanaris) 44, Emberfern
  Crater (Un'Goro) 47 (straight on from Tanaris), the Burning Steppe (Burning Steppes) 50,
  Felwood (Felwood) 52, Winterspring (Winterspring) 54, the Western Plaguelands (Plaguelands) 56 (Steve 2026-12-17: the Plaguelands last). **Every zone can be flown to at
  any level once you've found its flight master** (Steve 2026-12-17: the flight master lists them all; a zone below your
  level is greyed with "Quests from level N" but still flown to; then "players need to talk to flight masters first to
  unlock them": see Flight paths): only its **quests wait on the level**, as WoW's do (`zoneLock`: your level against
  `guideLevel`, the lowest of the zone's levels: `ZONE_LEVEL`; the quests' zone, or one you hold quests from, always counts as open). The old chain of 3 quests in the zone
  before is gone; quests handed in are still counted per zone (`recent.done`, `questsIn`). Quests only go to zones at your level or below (levels
  1–4: the starting zone's, over and over), and **a zone the quests have never been in for this character goes first**
  (`recent.been`, kept with the character; the earliest-opening first), so a zone newly opened is where they go next; once
  every open zone has had them, **offers lean towards the fresh** (`FRESH` in
  `tuning.ts`): the character remembers the last 5 zones flown to and the last 8 quests taken (kept between runs), and
  each draw is weighted, never a round: a zone or quest not among them weighs 1, one `rank` places back
  1 − (1 − floor) × 0.6^rank (floor 0.15 for zones, 0.1 for quests), so the last zone flown to is about a seventh as
  likely, the one before about half, and so on. A new character, never flown anywhere, gets its first three in
  the starting zone, Elwynn Forest (code name `plains`; Steve, 2026-12-15). The woods of every wooded zone are walked through (Steve, 2026-12-18: Elwynn Forest, Feralas, Moonwood, Duskwood, Stranglethorn Vale and Felwood; `WOODED` in world.ts): their trees, and the lone trees out in the open, don't block you; boulders, columns, Feralas's ancient giants, the highland crags and the rock round each zone's edge still do (`Cave.woods`). A quest's zone shows on its card and its banner ("Collect 5 wolf pelts · The Barrens"):
  **only kills in that zone count** for it, and it's handed in to its giver there. In the city, or with nothing left to do in the zone you're in, the maps and the arrow lead to the flight master (or, while the quests' zone's flight master isn't found, to the pass on the way there). A
  boss quest is a quest like any other (every zone has its boss's lair):

  | Quest | Kind | Asks | From | Chance a kill | XP |
  |---|---|---|---|---|---|
  | Rattling Bones | collect | 10 skeleton bones | the crypt's skeletons (any kind) | 65% | 260 |
  | Goblin Trophies | collect | 12 goblin ears | goblin prospectors and fireslingers | 45% | 260 |
  | Grey Pelts | collect | 8 wolf pelts | Feralas' timber wolves | 50% | 260 |
  | Spider Silk | collect | 5 silk glands | spiders of any kind | 70% | 260 |
  | Hood Scales | collect | 6 hood scales | the swamp's Bogscale Serpents | 60% | 260 |
  | Venom Fangs | collect | 6 adder fangs | the swamp's Bogscale Adders | 60% | 260 |
  | Rotting Hearts | collect | 8 rotting hearts | the Plaguelands' zombies (Rotting Dead) | 60% | 260 |
  | Ghoul Talons | collect | 10 ghoul talons | the crypt's Gravegnaw Ghouls | 60% | 260 |
  | Bandit Colours | collect | 10 bandit scarves | bandits (the desert's Dune Bandits, or the forest's Defias cutthroats and firebrands) | 55% | 260 |
  | Motes of Wind | collect | 6 motes of wind | the desert's Dustwhirl Elementals | 60% | 260 |
  | Crests of the Wind | collect | 8 serpent crests | the red canyons' wind serpents (Windfangs and Elder Skycoils) | 55% | 260 |
  | Chimaera Horns | collect | 8 chimaera horns | Winterspring's Cliffwing Chimaeras | 60% | 260 |
  | Lightning Glands | collect | 6 lightning glands | the Barrens' Stormback Thunder Lizards | 60% | 260 |
  | Kodo Horns | collect | 6 kodo horns | the red canyons' Ashback Kodos | 60% | 260 |
  | Chimaera Horns | collect | 8 chimaera horns | Winterspring's Cliffwing Chimaeras | 60% | 260 |
  | Crystal Harvest | collect | 8 basilisk crystals | the jungle's Crystalback Basilisks | 60% | 260 |
  | Stonetears | collect | 5 stonetears | Azshara's Rimrock Giants | 60% | 280 |
  | Living Moss | collect | 6 clumps of living moss | Felwood's Rotroot Flayers | 60% | 270 |
  | Sail Spines | collect | 8 sail spines | Un'Goro Crater's Ridgesail Baskers | 60% | 260 |
  | Pitch Globs | collect | 6 pitch globs | Un'Goro Crater's Blackpitch Lurkers | 60% | 270 |
  | Root Cause | collect | 6 creeper roots | Sludgeroot Creepers (Silverpine Forest, Swamp of Sorrows, Tanaris) | 60% | 270 |
  | Crocolisk Teeth | collect | 8 crocolisk teeth | the swamp's Mirejaw Crocolisks | 60% | 260 |
  | Makrura Pincers | collect | 8 makrura pincers | the pirate cove's Reefclaw makrura (pinchers and shellbacks) | 55% | 260 |
  | Snapjaw Scutes | collect | 6 spiked scutes | the pirate cove's Shoalback Snapjaws | 60% | 260 |
  | Light Armour | collect | 10 chitin shards | the desert's Silithid silithids (drones, reavers, stingers) | 55% | 260 |
  | Scorpid Venom | collect | 8 venom sacs | the desert's Sandsting Scorpids | 60% | 260 |
  | Worg Pelts | collect | 6 worg pelts | the haunted woods' Shadowmaw Worgs | 60% | 260 |
  | Fiend Carapace | collect | 8 carapace shards | the Plaguelands' Gravespinner Fiends | 60% | 260 |
  | Gargoyle Talons | collect | 8 gargoyle talons | the Plaguelands' Blightwing Gargoyles | 60% | 260 |
  | Shreds of the Veil | collect | 8 banshee veils | the Plaguelands' Mournveil banshees | 55% | 260 |
  | Grave-Moss Charms | collect | 8 grave-moss charms | the Plaguelands' Mossrot trolls (shamblers and cannibals) | 60% | 260 |
  | Butcher's Hooks | collect | 6 rusted meat hooks | the Plaguelands' Gutstitch abominations (butchers and spewers) | 60% | 260 |
  | Worgen Claws | collect | 8 worgen claws | the haunted woods' Nightbane worgen (rippers and nightcallers) | 55% | 260 |
  | Hippogryph Feathers | collect | 8 Hippogryph feathers | Feralas's Duskplume Hippogryphs | 60% | 260 |
  | Striped Pelts | collect | 8 striped pelts | the jungle's Thornstripe Tigers | 60% | 260 |
  | Pale as Morning | collect | 8 sabercat pelts | Frostsabers (Dun Morogh, Teldrassil, Darkshore, Winterspring, Moonglade) | 60% | 260 |
  | Silvermane Pelts | collect | 8 Silvermane pelts | the Hinterland' Silvermane Wolves | 50% | 260 |
  | Gryphon Quills | collect | 6 gryphon quills | the Hinterland' Wildcrest Gryphons | 60% | 260 |
  | Gorilla Fangs | collect | 8 gorilla fangs | the jungle's and Un'Goro Crater's Mosscrest gorillas and silverbacks | 60% | 260 |
  | Panther Pelts | collect | 8 panther pelts | the jungle's Duskclaw Panthers | 60% | 260 |
  | Grizzly Pelts | collect | 6 grizzly pelts | the snowfields' Highland Grizzlies | 60% | 260 |
  | Grub Ichor | collect | 8 vials of grub ichor | the Plaguelands' Charnel Grubs and Devourers | 60% | 260 |
  | Blighted Pelts | collect | 6 blighted pelts | the Plaguelands' and Felwood's Blightfur Grizzlies | 60% | 260 |
  | Plaguehound Fangs | collect | 8 plaguehound fangs | the Plaguelands' Runescar Plaguehounds | 55% | 260 |
  | Rotten Tusks | collect | 8 rotten tusks | the Plaguelands' Plagued Swine | 55% | 260 |
  | Yeti Furs | collect | 6 yeti furs | the snowfields' yetis | 60% | 260 |
  | Brass Knuckles | collect | 3 brass knuckles | goblin bruisers | 60% | 260 |
  | Ogre Hides | collect | 2 ogre hides | the forest's ogres (bruisers and twinmages) | 80% | 260 |
  | Bat Wings | collect | 10 bat wings | the haunted woods' bats (Gloomfang Bats and Pallid Nightwings) | 60% | 260 |
  | Orcish War Beads | collect | 8 war beads | orcs (the swamp's, the dragon peaks' and Ashenvale's) | 55% | 260 |
  | Something in the Water | collect | 6 thresher crests | Stillwater Threshers (Darkshore, Dustwallow, Loch Modan) | 65% | 260 |
  | Hard Shell, Soft Purse | collect | 8 scarab wing cases | Tombshell Scarabs (Zul'Farrak, Lower Blackrock Spire, Dire Maul North) | 60% | 260 |
  | Written in Stone | collect | 6 brow gems | Vaultborn Masons (Uldaman) | 60% | 260 |
  | Rings on Their Beards | collect | 8 beard rings | Winterskorn vrykul (Howling Fjord, Grizzly Hills, The Storm Peaks, Icecrown, Wintergrasp) | 60% | 260 |
  | What Keeps Them Warm | collect | 6 rib embers | Vargul Slayers (Howling Fjord, Zul'Drak, Icecrown) | 60% | 260 |
  | Out of the Fog | collect | 8 drowned braids | Kvaldir Raiders (Borean Tundra) | 60% | 260 |
  | Warm for the Winter | collect | 6 bundles of wool | Woolly Mammoths (Borean Tundra, Dragonblight, Sholazar Basin, The Storm Peaks, Crystalsong Forest, Wintergrasp) | 60% | 260 |
  | Horn of Plenty | collect | 5 rhino horns | Woolly Rhinos (Borean Tundra, Sholazar Basin, The Storm Peaks, Wintergrasp) | 70% | 260 |
  | Snow Shovels | collect | 6 shovel tusks | Shoveltusk Stags (Howling Fjord, Wintergrasp) | 70% | 260 |
  | Read Between the Rivets | collect | 8 iron rune plates | Ironrune dwarves (Howling Fjord, Grizzly Hills, The Storm Peaks) | 60% | 260 |
  | Bottled Gods | collect | 8 mojo phials | Drakkari trolls (Dragonblight, Grizzly Hills, Zul'Drak) | 60% | 260 |
  | Cold Comfort | collect | 6 ice fangs | Snowdrift Jormungrs (Dragonblight, The Storm Peaks, Icecrown, Crystalsong Forest, Wintergrasp) | 60% | 260 |
  | Stained Glass | collect | 10 sapphire wings | Sapphire Hive Wasps (Sholazar Basin) | 60% | 260 |
  | Heart of Ice | collect | 4 frozen hearts | Frostborn Giants (Grizzly Hills, The Storm Peaks, Wintergrasp) | 70% | 260 |
  | Something Blue | collect | 6 glimmering cores | Icebound Elementals (Howling Fjord, Zul'Drak, The Storm Peaks, Crystalsong Forest, Wintergrasp) | 60% | 260 |
  | Ring Bearer | collect | 4 iron tusk rings | Magnataur (Borean Tundra, Dragonblight) | 70% | 260 |
  | Thick Skinned | collect | 8 chitin plates | Anub'arr Warriors (Borean Tundra, Dragonblight, Zul'Drak, Icecrown) | 60% | 260 |
  | At the End of the Rope | collect | 8 frayed nooses | Vicious Geists (Dragonblight, Zul'Drak, Icecrown) | 65% | 260 |
  | Light as a Feather | collect | 6 pale feathers | Valkyr Battle-Maidens (Howling Fjord, The Storm Peaks, Icecrown) | 60% | 260 |
  | Tightening the Belt | collect | 10 belt teeth | Snowfall Glade Wolvar (Howling Fjord, Dragonblight, Sholazar Basin) | 60% | 260 |
  | Shiny Things | collect | 8 humming pearls | Gorloc Oracles (Borean Tundra, Sholazar Basin) | 60% | 260 |
  | The First Dragons | collect | 6 ancient scales | Stormpeak Proto-Drakes (Howling Fjord, The Storm Peaks, Icecrown) | 60% | 260 |
  | Bad Blood | collect | 8 vials of red blood | Bonechewer orcs (Hellfire Peninsula, Terokkar Forest, Shadowmoon Valley) | 60% | 260 |
  | Papers, Please | collect | 8 sunfury signets | Sunfury elves (Terokkar Forest, Netherstorm, Shadowmoon Valley) | 60% | 260 |
  | Feathering the Nest | collect | 10 raven plumes | Arrakoa (Hellfire Peninsula, Terokkar Forest, Blade's Edge Mountains) | 60% | 260 |
  | That's a Wrap | collect | 8 enchanted bindings | Etherials (Terokkar Forest, Blade's Edge Mountains, Netherstorm) | 60% | 260 |
  | What Was Theirs | collect | 8 draenei prayer beads | Mirkblood Broken (Hellfire Peninsula, Nagrand, Shadowmoon Valley) | 60% | 260 |
  | Spare Parts | collect | 10 fel-stained cogs | Gan'argh Tinkers (Hellfire Peninsula, Nagrand, Netherstorm, Shadowmoon Valley) | 60% | 260 |
  | Eyes Open | collect | 6 runed blindfolds | Illidarri Demon Hunters (Shadowmoon Valley) | 60% | 260 |
  | Second Helpings | collect | 8 belly teeth | Terror Fiends (Blade's Edge Mountains, Netherstorm) | 60% | 260 |
  | Dark Matter | collect | 8 shreds of the void | Void Wraiths (Netherstorm) | 60% | 260 |
  | Crystal Clear | collect | 8 flayer crystals | Crystal Rockflayers (Hellfire Peninsula, Blade's Edge Mountains, Shadowmoon Valley) | 60% | 260 |
  | Fun Guy | collect | 5 spore sacs | Fungus Giants (Zangarmarsh) | 70% | 260 |
  | Leg Work | collect | 8 ravager scythes | Quilfang Ravagers (Hellfire Peninsula, Terokkar Forest, Blade's Edge Mountains) | 60% | 260 |
  | Hot Pork | collect | 8 hellboar ribs | Hulking Helboars (Hellfire Peninsula, Blade's Edge Mountains, Shadowmoon Valley) | 60% | 260 |
  | Thick as a Hide | collect | 5 clefthoof hides | Cleft-Hoof Bulls (Terokkar Forest, Nagrand) | 70% | 260 |
  | On the Horns | collect | 8 talbuck horns | Talbuck Sires (Nagrand) | 60% | 260 |
  | Never Forget | collect | 5 elek tusks | Wild Eleks (Nagrand) | 70% | 260 |
  | Light Fingers | collect | 10 windroc feathers | Windroc Hunters (Hellfire Peninsula, Terokkar Forest, Nagrand) | 60% | 260 |
  | Now You See It | collect | 8 warp scales | Warpstalkers (Terokkar Forest, Netherstorm) | 60% | 260 |
  | Pigs in Plate | collect | 8 boar plates | Agam'arr War Boars (Razorfen Kraul) | 60% | 260 |
  | Bottle the Glow | collect | 8 mana essences | Leyline Mana Wyrms (Netherstorm, Dragonblight) | 60% | 260 |
  | Bright Sparks | collect | 8 ray bulbs | Netherskate Rays (Blade's Edge Mountains, Netherstorm) | 60% | 260 |
  | Scale of the Problem | collect | 6 nether scales | Nether-Wing Drakes (Blade's Edge Mountains, Shadowmoon Valley) | 60% | 260 |
  | Dust to Dust | collect | 10 bright spores | Spore Bats (Zangarmarsh) | 65% | 260 |
  | Water, Water | collect | 5 marshwalker sacs | Marshwalkers (Zangarmarsh) | 70% | 260 |
  | To the Flame | collect | 10 teramoth silk | Royal Teramoths (Terokkar Forest, Blade's Edge Mountains) | 60% | 260 |
  | A Proper Burning | collect | 5 frostbrood ribs | Frostbrood Wyrms (Dragonblight, Icecrown) | 70% | 260 |
  | Empty Suits | collect | 8 revenant plates | revenants (Sholazar Basin, The Storm Peaks, Wintergrasp) | 60% | 260 |
  | Blade and Switch | collect | 8 runeblade shards | Acheris Death Knights (Icecrown) | 60% | 260 |
  | Round the Bend | collect | 6 frosthorn horns | Frosthorn Rams (Howling Fjord, Grizzly Hills, The Storm Peaks) | 70% | 260 |
  | Feather in Your Cap | collect | 10 eagle feathers | Highcrag Eagles (the Stormy Peaks, Grizzly Hills, Howling Fjord, Sholazar Basin, the Borean coast) | 60% | 260 |
  | Grave Robbing, Robbed | collect | 8 auchenay prayer beads | Auchenai (Terokkar Forest) | 60% | 260 |
  | Crystal Habit | collect | 10 wretched crystals | Wretched Prowlers | 60% | 260 |
  | Under Lock and Key | collect | 6 durnhold cell keys | Durnholde Sentries | 60% | 260 |
  | Sands of Time | collect | 8 pinches of black sand | Infinity dragonkin | 60% | 260 |
  | Off the Leash | collect | 6 spiked collars | Shatterhand Warhounds | 70% | 260 |
  | In a Pinch | collect | 6 bogstrock claws | Coilfang Bogstrocks (Zangarmarsh) | 60% | 260 |
  | Pick of the Bunch | collect | 8 frayer petals | Tempest Frayers | 60% | 260 |
  | Peace and Quiet | collect | 5 tempestforge cores | Tempestforge Peacekeepers | 60% | 260 |
  | Say Aah | collect | 8 horror teeth | Proteous Horrors | 60% | 260 |
  | Night Light | collect | 6 ray lanterns | Murkfen Rays (Zangarmarsh) | 60% | 260 |
  | Blind Luck | collect | 8 underbat hoods | Blindhood Underbats | 60% | 260 |
  | Hats Off | collect | 6 ymirhar helms | Ymirjar Warriors | 60% | 260 |
  | Reading Matter | collect | 8 rune shards | Unrelenting Runeconstructs | 60% | 260 |
  | Riveting | collect | 10 titanium rivets | Titanium Siegebreakers | 60% | 260 |
  | Long in the Tooth | collect | 6 dire tusks | Drakkari Earthbreakers | 60% | 260 |
  | Fair Play | collect | 8 champion's favours | Argent champions | 60% | 260 |
  | Loose Ends | collect | 6 soul chains | Soulguard Reavers | 60% | 260 |
  | Going Round in Circles | collect | 5 centrifuge rings | Centrifuge Constructs | 60% | 260 |
  | What Eck Left | collect | 6 dweller fins | Ruin Dwellers | 60% | 260 |
  | A Bit of Krystallus | collect | 8 amber chips | Crystal Shardlings | 60% | 260 |
  | Sealed with a Hiss | collect | 8 flamewalker seals | Flamewakers | 60% | 260 |
  | Still Warm | collect | 10 lumps of hot slag | Magma Annihilators | 65% | 260 |
  | All Wrapped Up | collect | 8 grave wrappings | Withering Mistresses | 60% | 260 |
  | Hakkar Bijous | collect | 8 hakkarr bijous | Hakkar Priests | 55% | 260 |
  | Son of a Serpent | collect | 10 scarlet feathers | Sons of Hakkar | 60% | 260 |
  | Small Change | collect | 10 scarab coins | Qiraji Mindslayers and Swarmguards | 60% | 260 |
  | A Stitch in Time | collect | 8 spools of gut thread | Patchwork Golems and Living Monstrosities | 60% | 260 |
  | Terms and Conditions | collect | 8 signed vows | Naxxramas Cultists | 55% | 260 |
  | Last Dance | collect | 10 dance cards | Phantom Guests and Spectral Patrons | 55% | 260 |
  | Some Assembly Required | collect | 6 violet cores | Arcane Protectors | 60% | 260 |
  | Under Lock and Key | collect | 8 wardens' keys | Hellfire Warder and Channellers | 60% | 260 |
  | Two Heads, One Prayer | collect | 7 knucklebone beads | Gronn Priests | 60% | 260 |
  | Shell Company | collect | 5 giant scallop shells | Tidewrack Giants (Feralas, Azshara, Tanaris) | 60% | 280 |
  | What They Keep | collect | 7 bone charms | Mirebound Outcasts (Swamp of Sorrows) | 60% | 260 |
  | A Tall Order | collect | 5 giraffe tail tufts | the Barrens' Longshade Giraffes | 70% | 260 |
  | Hot Teeth | collect | 8 ember fangs | core hounds (Blackrock Depths) | 60% | 260 |
  | Loose Magic | collect | 6 ley crystals | Leyglow Remnants (Dire Maul West) | 60% | 270 |
  | Letting Off Steam | collect | 6 boiler valves | Mechano-Tanks (Gnomeregan) | 65% | 270 |
  | Eyes of the City | collect | 8 green lamps | Mechanized Sentries (Gnomeregan) | 60% | 260 |
  | Null and Void | collect | 6 null coils | Arcane Nullifiers (Gnomeregan) | 60% | 270 |
  | The Sharp End | collect | 6 wyvern stings | Ragwing Wyverns (Stonetalon, Thousand Needles) | 65% | 260 |
  | Written in Iron | collect | 6 golem runes | Deepforge Golems (Searing Gorge, the Burning Steppes, Blackrock Depths, Uldaman, the Badlands, Darkshore) | 65% | 260 |
  | Petals with Teeth | collect | 8 lasher petals | Thornpetal Lashers (Un'Goro, the Wailing Caves, Maraudon, Dire Maul East) | 60% | 260 |
  | Harder than Stone | collect | 8 borer plates | Stonemaw Borers (Maraudon, Silithus, Un'Goro, Desolace, Ragefire Chasm, the Sunken Temple) | 60% | 260 |
  | Hooves of the Zhevra | collect | 5 zhevra hooves | the Barrens' Sunstripe Zhevras | 70% | 260 |
  | A Fine Rack | collect | 5 antlers | Moonwood's Duskhorn Stags | 70% | 260 |
  | Raptor Claws | collect | 10 raptor claws | the Barrens' raptors | 55% | 260 |
  | Ooze Samples | collect | 10 ooze samples | the swamp's Bog Oozes and Un'Goro Crater's Tar Oozes | 60% | 260 |
  | Grimtotem Fetishes | collect | 8 totem fetishes | the red canyons' Grimtotem tauren (hornbreakers and spiritcallers) | 60% | 260 |
  | Quilboar Quills | collect | 10 barbed quills | the Barrens' quillbacks (tuskers and earthcallers) | 60% | 260 |
  | Living Stone | collect | 6 living stones | the red canyons' Cragfist Elementals | 60% | 260 |
  | Trogg Stones | collect | 10 stone shards | the red canyons' Gravelback troggs (skullbashers and geomancers) | 55% | 260 |
  | Candle Stubs | collect | 10 candle stubs | Elwynn Forest's kobolds (diggers and rockcallers) | 60% | 260 |
  | Owl Plumes | collect | 8 Gloamfeather plumes | Moonwood's owls | 60% | 260 |
  | Glimmering Wingscales | collect | 8 glimmering wingscales | Feralas's faerie dragons (darters) | 60% | 260 |
  | Essence of the Void | collect | 8 void essences | Felwood's Bound Voidwalkers | 60% | 260 |
  | Highborne Essence | collect | 8 Starfallen essences | Moonwood's Starfallen Apparitions | 60% | 260 |
  | Signets of Dread | collect | 4 dread signets | Felwood's Duskmantle Dreadlords | 75% | 280 |
  | Smouldering Fel Cores | collect | 5 fel cores | Felwood's Shardfall Infernals | 70% | 260 |
  | Owlbeast Talons | collect | 8 owlbeast talons | the Hinterland' Highland Owlbeasts | 60% | 260 |
  | Moonkin Feathers | collect | 8 moonkin feathers | Moonwood's moonkin (thrashers and starcallers) | 60% | 260 |
  | Moonpetal Lilies | collect | 8 moonpetal blooms | Moonwood's Grovewild dryads (spearmaidens and thornguards) | 60% | 260 |
  | Fel Tendrils | collect | 6 fel tendrils | Felwood's Spellmaw Felhounds | 60% | 260 |
  | The End Is Written | collect | 8 Twilight's Hammer tracts | Twilight's Hammer cultists (Silithus, Searing Gorge, Blackrock Depths, Blackfathom, Darkshore) | 60% | 260 |
  | Sigils of the Pact | collect | 8 Ebon sigils | Felwood's Shadow Council cultists (warlocks and enforcers) | 60% | 260 |
  | Marching Orders | collect | 5 legion seals | Felsworn Legionnaires (the Blasted Land, Ashenvale, Hellfire Peninsula, Blade's Edge Mountains, Shadowmoon Valley) | 60% | 260 |
  | Whip Round | collect | 5 barbed whips | Shadowlash Temptresses (the Blasted Land, Ashenvale, Desolace, Winterspring) | 60% | 260 |
  | Return to Sender | collect | 5 sacks of tribute | Snobold Vassalls (Borean Tundra, Howling Fjord, the Stormy Peaks) | 60% | 260 |
  | Imp Horns | collect | 8 imp horns | Felwood's Cackling Imps (by the satyrs' fel circle) | 60% | 260 |
  | Satyr Horns | collect | 8 satyr horns | Felwood's Bleakheart satyrs (ravagers, hellcallers and nightstalkers) | 60% | 260 |
  | Claw Necklaces | collect | 8 claw necklaces | Moonwood's furbolgs (ravagers and totemcallers) | 60% | 260 |
  | Sentinel Sigils | collect | 10 moonsilver sigils | Moonwood's night elves (sentinels and druids) | 55% | 260 |
  | Glowing Cogs | collect | 10 glowing cogs | the snowfields' leper gnomes (scrappers, sparkwrights and radguards) | 55% | 260 |
  | Gnoll Manes | collect | 10 mane tufts | Feralas' gnolls (scavengers, spirithowlers and maulers) | 55% | 260 |
  | Oathbreaker | collect | 10 crimson insignia | the Scarlet Crusade (crusaders, inquisitors) | 55% | 260 |
  | Troll Tusks | collect | 10 troll tusks | trolls (the jungle's Bloodscalp, the Hinterland' Vilebranch, the desert's Sandfury, Winterspring's Frostmane) | 55% | 260 |
  | Murloc Fins | collect | 8 murloc fins | the swamp's murlocs (shorerunners and tideseers) | 55% | 260 |
  | Rusted Cogs | collect | 8 rusted cogs | Elwynn Forest's harvest golems (threshers and scarewatches) | 60% | 260 |
  | Centaur Tail Tufts | collect | 8 tail tufts | the Barrens' centaurs (warhoofs, windseers and ironhoofs) | 60% | 260 |
  | Wyrmkin Talons | collect | 8 wyrmblood talons | dragonspawn (warriors, oracles and scalebanes) | 60% | 260 |
  | Blood of the Wyrm | slay | 10 dragonspawn | dragonspawn (warriors, oracles and scalebanes) | | 200 |
  | Dragon Scales | collect | 8 dragon scales | the dragon peaks' whelps, drakes and drakonid | 60% | 260 |
  | Broodguard Sigils | collect | 6 brood sigils | the dragon peaks' drakonid (broodguards and flamecallers) | 60% | 260 |
  | Smouldering Ingots | collect | 8 smouldering ingots | the dragon peaks' Dark Iron dwarves (ironguards and firebinders) | 60% | 260 |
  | Smouldering Cores | collect | 8 smouldering cores | the dragon peaks' fire elementals (either kind) | 60% | 260 |
  | Forbidden Pages | collect | 8 forbidden pages | the Plaguelands' Cult of the Damned necromancers | 60% | 260 |
  | Plague Vials | collect | 8 plague vials | the haunted woods' deathless (wardens, plaguebrewers and deathstalkers) | 55% | 260 |
  | Bristly Manes | collect | 8 Bristly manes | the Barrens' Sniggerjaw Hyenas | 60% | 240 |
  | Lion Pelts | collect | 8 Sunhide pelts | the Barrens' Sunhide lions and huntresses | 60% | 260 |
  | Boar Tusks | collect | 8 boar tusks | Elwynn Forest's ridgeback boars | 55% | 260 |
  | Strider Beaks | collect | 8 strider beaks | the Barrens' tallgrass striders | 85% | 260 |
  | Harpy Plumes | collect | 10 crimson plumes | the red canyons' harpies (stormcallers too) | 55% | 260 |
  | Pterrordax Scales | collect | 10 pterrordax scales | Un'Goro Crater's Amberwing Pterrordaxes | 55% | 260 |
  | Sickle Claws | collect | 10 sickle claws | Un'Goro Crater's velociraptors | 55% | 260 |
  | Stolen Doubloons | collect | 12 doubloons | the pirate cove's crews (the Bloodsail buccaneers and magi; corsairs, finbacks, reef brutes) | 50% | 260 |
  | Living Water | collect | 6 globes of living water | the pirate cove's Brinecrest Elementals | 60% | 260 |
  | Crawler Claws | collect | 8 crawler claws | the pirate cove's Saltshell Crawlers | 60% | 260 |
  | Black Pearls | collect | 8 black pearls | the pirate cove's naga (tidewardens and tidecallers) | 50% | 260 |
  | Carrion Feathers | collect | 10 carrion feathers | the desert's carrion birds (vultures and rocs) | 55% | 260 |
  | Dusty Pelts | collect | 8 canyon wolf pelts | the red canyons' canyon wolves | 50% | 260 |
  | Thick Hides | collect | 8 thick hides | the jungle's big dinosaurs (triceratops, parasaurolophus, apatosaurus, stegosaurus, devilsaur) | 60% | 260 |
  | Moonbloom Seeds | collect | 8 moonbloom seeds | Moonwood's night elf druids | 60% | 260 |
  | Living Bark | collect | 6 strips of living bark | Feralas' Oldbough treants (stompers and tanglers) | 60% | 270 |
  | Bent Sawblades | collect | 5 bent sawblades | the jungle's goblin shredders | 60% | 260 |
  | Root and Branch | slay | fell 6 treants | Feralas' Oldbough treants | every kill | 210 |
  | Stop the Logging | slay | wreck 6 shredders | the jungle's goblin shredders | every kill | 200 |
  | Thin the Rabble | slay | slay 15 goblins | goblin prospectors and fireslingers | every kill | 200 |
  | Wolves at the Door | slay | slay 10 wolves | Feralas' timber wolves | every kill | 200 |
  | Lay Them to Rest | slay | slay 12 skeletons | the crypt's skeletons | every kill | 200 |
  | Clear the Webs | slay | slay 10 spiders | spiders of any kind | every kill | 200 |
  | The Hooded Ones | slay | slay 6 serpents | the swamp's Bogscale Serpents | every kill | 200 |
  | Cold Blood | slay | slay 8 adders | the swamp's Bogscale Adders | every kill | 200 |
  | Stand and Deliver | slay | slay 12 bandits | bandits (the desert's Dune Bandits, or the forest's Defias cutthroats and firebrands) | every kill | 200 |
  | Knuckle Down | slay | slay 6 goblin bruisers | goblin bruisers | every kill | 200 |
  | The Orcish Threat | slay | slay 10 orcs | orcs (the swamp's, the dragon peaks' and Ashenvale's) | every kill | 200 |
  | Restless Spirits | slay | lay 10 spirits to rest | the haunted woods' ghosts and wraiths | every kill | 200 |
  | Snuff the Brood | slay | slay 10 whelps | the dragon peaks' whelps | every kill | 200 |
  | Thin the Flock | slay | slay 10 striders | the Barrens' tallgrass striders | every kill | 200 |
  | The Fall of (place) | slay | slay 7 of the place's guards | the humans' places (Southshore, Theramore...), for the Horde | every kill | 260 |
  | Hammer and Tongs at (place) | slay | slay 7 of the place's guards | the dwarves' (Aerie Peak, Dun Garok...), for the Horde | every kill | 260 |
  | Short Work at (place) | slay | slay 7 of the place's guards | the gnomes' (Fizzcrank Airstrip, Toshley's Station), for the Horde | every kill | 260 |
  | The Sack of (place) | slay | slay 7 of the place's guards | the Night Elves' (Astranaar, Feathermoon Stronghold...), for the Horde | every kill | 260 |
  | Silence at (place) | slay | slay 7 of the place's guards | the high elves' (Quel'Danil Lodge, Windrunner's Overlook), for the Horde | every kill | 260 |
  | Lights Out at (place) | slay | slay 7 of the place's guards | the Draenei's (Telredor, the Harbourage...), for the Horde | every kill | 260 |
  | The March on (place) | slay | slay 7 of the place's guards | the orcs' (Hammerfall, Splintertree Post...), for the Alliance | every kill | 260 |
  | No Quarter at (place) | slay | slay 7 of the place's guards | the trolls' (Revantusk Village, Malaka'jin...), for the Alliance | every kill | 260 |
  | Trouble at (place) | slay | slay 7 of the place's guards | the Tauren's (Freewind Post, Camp Mojache...), for the Alliance | every kill | 260 |
  | The Late Guards of (place) | slay | slay 7 of the place's guards | the Forsaken's (Tarren Mill, Vengeance Landing...), for the Alliance | every kill | 260 |
  | The Pride of (place) | slay | slay 7 of the place's guards | the blood elves' (Falcon Watch, Sunreaver's Command), for the Alliance | every kill | 260 |
  | Root Them Out | slay | slay 10 boars | Elwynn Forest's ridgeback boars | every kill | 200 |
  | Beware the Skies | slay | slay 12 pterrordaxes | Un'Goro Crater's Amberwing Pterrordaxes | every kill | 200 |
  | Clever Girls | slay | slay 12 velociraptors | Un'Goro Crater's velociraptors | every kill | 200 |
  | Hush the Night | slay | slay 10 owls | Moonwood's owls | every kill | 200 |
  | Wings in the Canopy | slay | slay 10 faerie dragons | Feralas's faerie dragons (darters) | every kill | 200 |
  | Banish the Bound | slay | banish 10 Bound Voidwalkers | Felwood's Bound Voidwalkers | every kill | 200 |
  | Restless Spirits | slay | slay 10 Starfallen Apparitions | Moonwood's Starfallen Apparitions | every kill | 200 |
  | Lords of the Dusk | slay | slay 4 Duskmantle Dreadlords | Felwood's Duskmantle Dreadlords | every kill | 220 |
  | Break Ranks | slay | slay 8 felguards | Felsworn Legionnaires | every kill | 220 |
  | Cold Shoulder | slay | banish 8 succubi | Shadowlash Temptresses | every kill | 200 |
  | Small and Many | slay | slay 8 snobolds | Snobold Vassalls | every kill | 200 |
  | Stones from the Sky | slay | shatter 6 Shardfall Infernals | Felwood's Shardfall Infernals | every kill | 200 |
  | Owlbeast Country | slay | slay 10 owlbeasts | the Hinterland' Highland Owlbeasts | every kill | 200 |
  | Clear the Roosts | slay | slay 10 moonkin | Moonwood's moonkin | every kill | 200 |
  | Thorns in the Glade | slay | slay 12 dryads | Moonwood's Grovewild dryads | every kill | 200 |
  | Call Off the Hounds | slay | slay 8 felhounds | Felwood's Spellmaw Felhounds | every kill | 200 |
  | Not Today | slay | slay 12 cultists | Twilight's Hammer cultists | every kill | 200 |
  | Break the Shadow Council | slay | slay 12 cultists | Felwood's Shadow Council cultists | every kill | 200 |
  | Drive Out the Bleakheart | slay | slay 12 satyrs | Felwood's Bleakheart satyrs | every kill | 200 |
  | Trouble in the Dens | slay | slay 12 furbolgs | Moonwood's furbolgs | every kill | 200 |
  | Break the Watch | slay | slay 12 night elves | Moonwood's night elves (sentinels and druids) | every kill | 200 |
  | Clip Their Wings | slay | slay 12 harpies | the red canyons' harpies (raiders and stormcallers) | every kill | 200 |
  | Clear the Skies | slay | slay 12 carrion birds | the desert's vultures and rocs | every kill | 200 |
  | Not a Cloud | slay | slay 12 bats | the haunted woods' bats (Gloomfang Bats and Pallid Nightwings) | every kill | 200 |
  | Ogre Hunt | slay | slay 2 ogres | the forest's ogres (bruisers and twinmages) | every kill | 200 |
  | Still the Storm | slay | slay 8 Dustwhirl Elementals | the desert's Dustwhirl Elementals | every kill | 200 |
  | Ground the Serpents | slay | slay 10 wind serpents | the red canyons' Windfangs and Elder Skycoils | every kill | 200 |
  | Two Heads, No Mercy | slay | slay 8 chimaeras | Winterspring's Cliffwing Chimaeras | every kill | 200 |
  | The Thunder Herds | slay | slay 8 thunder lizards | the Barrens' Stormback Thunder Lizards | every kill | 200 |
  | The Kodo Herds | slay | slay 8 kodos | the red canyons' Ashback Kodos | every kill | 200 |
  | Two Heads, No Mercy | slay | slay 8 chimaeras | Winterspring's Cliffwing Chimaeras | every kill | 200 |
  | Eyes of Stone | slay | slay 10 basilisks | the jungle's Crystalback Basilisks | every kill | 200 |
  | Felling the Mountain | slay | slay 5 giants | Azshara's Rimrock Giants | every kill | 220 |
  | Walking Compost | slay | slay 6 moss flayers | Felwood's Rotroot Flayers | every kill | 220 |
  | Sun Loungers | slay | slay 8 baskers | Un'Goro Crater's Ridgesail Baskers | every kill | 210 |
  | Out of the Pits | slay | slay 6 tar beasts | Un'Goro Crater's Blackpitch Lurkers | every kill | 220 |
  | The Undergrowth | slay | slay 6 creepers | Sludgeroot Creepers | every kill | 220 |
  | Mopping Up | slay | slay 10 oozes | the swamp's Bog Oozes and Un'Goro Crater's Tar Oozes | every kill | 200 |
  | Not a Log | slay | slay 10 crocolisks | the swamp's Mirejaw Crocolisks | every kill | 200 |
  | Clacking on the Shore | slay | slay 10 makrura | the pirate cove's Reefclaw makrura | every kill | 200 |
  | Shell Game | slay | slay 8 snapjaws | the pirate cove's Shoalback Snapjaws | every kill | 200 |
  | Break the Swarm | slay | slay 12 hive insects | the desert's Silithid silithids | every kill | 200 |
  | Shake Out Your Boots | slay | slay 10 scorpids | the desert's Sandsting Scorpids | every kill | 200 |
  | Out After Dark | slay | slay 8 worgs | the haunted woods' Shadowmaw Worgs | every kill | 200 |
  | Cut the Threads | slay | slay 8 crypt fiends | the Plaguelands' Gravespinner Fiends | every kill | 200 |
  | Ground the Gargoyles | slay | slay 10 gargoyles | the Plaguelands' Blightwing Gargoyles | every kill | 200 |
  | Hush the Wailing | slay | slay 10 banshees | the Plaguelands' Mournveil banshees | every kill | 200 |
  | Back into the Deep | slay | slay 10 troggs | the red canyons' Gravelback troggs | every kill | 200 |
  | Lay Them Down | slay | slay 10 Mossrot trolls | the Plaguelands' Mossrot trolls | every kill | 200 |
  | Unstitched | slay | slay 6 abominations | the Plaguelands' Gutstitch abominations | every kill | 200 |
  | The Nightbane Pack | slay | slay 10 worgen | the haunted woods' Nightbane worgen | every kill | 200 |
  | Wings over the Treetops | slay | slay 10 hippogryphs | Feralas's Duskplume Hippogryphs | every kill | 200 |
  | The Laughing Pack | slay | slay 12 hyenas | the Barrens' Sniggerjaw Hyenas | every kill | 200 |
  | Pride Before a Fall | slay | slay 10 lions | the Barrens' Sunhide lions and huntresses | every kill | 200 |
  | Tiger Hunt | slay | slay 10 tigers | the jungle's Thornstripe Tigers | every kill | 200 |
  | Sabre Rattling | slay | slay 10 sabercats | Frostsabers | every kill | 200 |
  | Howls in the Hills | slay | slay 10 silvermanes | the Hinterland' Silvermane Wolves | every kill | 200 |
  | Mind Your Head | slay | slay 8 gryphons | the Hinterland' Wildcrest Gryphons | every kill | 200 |
  | Chest Beaters | slay | slay 10 gorillas | the jungle's and Un'Goro Crater's Mosscrest gorillas and silverbacks | every kill | 200 |
  | Not Fireflies | slay | slay 10 panthers | the jungle's Duskclaw Panthers | every kill | 200 |
  | Bear Country | slay | slay 8 bears | the snowfields' Highland Grizzlies | every kill | 200 |
  | Crush the Brood | slay | slay 10 charnel grubs | the Plaguelands' Charnel Grubs and Devourers | every kill | 200 |
  | Cull the Blighted | slay | slay 10 blighted beasts | the Plaguelands' and Felwood's Blightfur Grizzlies, Plagued Swine and Runescar Plaguehounds | every kill | 200 |
  | Big Feet | slay | slay 6 yetis | the snowfields' yetis | every kill | 200 |
  | Gnomes Gone Bad | slay | slay 12 leper gnomes | the snowfields' leper gnomes | every kill | 200 |
  | Repel Boarders | slay | slay 15 pirates | the pirate cove's crews (the Bloodsail buccaneers and magi; corsairs, finbacks, reef brutes) | every kill | 200 |
  | Only Water | slay | slay 8 Brinecrest Elementals | the pirate cove's Brinecrest Elementals | every kill | 200 |
  | Shell Shock | slay | slay 10 crawlers | the pirate cove's Saltshell Crawlers | every kill | 200 |
  | Turn the Tide | slay | slay 10 naga | the pirate cove's naga | every kill | 200 |
  | Zeal Unchecked | slay | slay 12 crusaders | the Scarlet Crusade (crusaders, inquisitors) | every kill | 200 |
  | Troll Trouble | slay | slay 12 trolls | trolls (Bloodscalp, Vilebranch, Sandfury or Frostmane) | every kill | 200 |
  | Feeding Time | slay | slay 12 raptors | the Barrens' raptors | every kill | 200 |
  | Douse the Forges | slay | slay 10 Dark Iron dwarves | the dragon peaks' dwarves | every kill | 200 |
  | Cinders to Ash | slay | slay 10 fire elementals | the dragon peaks' fire elementals | every kill | 200 |
  | Bristles and Tusks | slay | slay 12 quillbacks | the Barrens' quillbacks | every kill | 200 |
  | The Grimtotem Feud | slay | slay 10 Grimtotem | the red canyons' tauren | every kill | 200 |
  | Feed the Pyre | slay | burn 12 corpses | the crypt's ghouls and the Plaguelands' zombies | every kill | 200 |
  | Muddy Waters | slay | slay 12 murlocs | the swamp's murlocs | every kill | 200 |
  | The Forsaken Watch | slay | slay 10 Forsaken | the haunted woods' deathless | every kill | 200 |
  | Scrap the Scarecrows | slay | scrap 8 golems | Elwynn Forest's harvest golems | every kill | 200 |
  | Hooves of War | slay | slay 8 centaurs | the Barrens' centaurs | every kill | 200 |
  | The Hill Complains | slay | slay 8 Cragfist Elementals | the red canyons' Cragfist Elementals | every kill | 200 |
  | Snuff the Candles | slay | slay 12 kobolds | Elwynn Forest's kobolds | every kill | 200 |
  | Paws Off | slay | slay 12 gnolls | Feralas' gnolls | every kill | 200 |
  | Silence the Bonecallers | slay | slay 8 mages | the crypt's skeleton mages | every kill | 200 |
  | Gnawing Hunger | slay | slay 12 ghouls | the crypt's ghouls | every kill | 200 |
  | Shadows of the Sentinels | slay | slay 12 sentinels | Moonwood's night elf sentinels | every kill | 200 |
  | The One That Got Away | slay | slay 8 threshers | Stillwater Threshers | every kill | 200 |
  | Underfoot | slay | slay 12 scarabs | Tombshell Scarabs | every kill | 200 |
  | Old Orders | slay | slay 8 masons | Vaultborn Masons | every kill | 200 |
  | Cut Them Down to Size | slay | slay 10 vrykul | Winterskorn vrykul | every kill | 200 |
  | Twice Dead | slay | slay 8 vargal | Vargul Slayers | every kill | 200 |
  | Back Under the Waves | slay | slay 10 raiders | Kvaldir Raiders | every kill | 200 |
  | The Ground Shakes | slay | slay 6 mammoths | Woolly Mammoths | every kill | 200 |
  | Charge Sheet | slay | slay 7 rhinos | Woolly Rhinos | every kill | 200 |
  | Venison for Ninety | slay | slay 7 shoveltusks | Shoveltusk Stags | every kill | 200 |
  | Metal Fatigue | slay | slay 10 iron dwarves | Ironrune dwarves | every kill | 200 |
  | Steps of the Ziggurat | slay | slay 12 drakkars | Drakkari trolls | every kill | 200 |
  | Holes in the Snow | slay | slay 8 worms | Snowdrift Jormungrs | every kill | 200 |
  | The Buzz about the Hive | slay | slay 12 wasps | Sapphire Hive Wasps | every kill | 200 |
  | The Bigger They Are | slay | slay 5 frost giants | Frostborn Giants | every kill | 200 |
  | Break the Ice | slay | break 8 elementals | Icebound Elementals | every kill | 200 |
  | Beneath Their Feet | slay | slay 5 magnaturs | Magnataur | every kill | 200 |
  | Under the Floor | slay | slay 9 nerubians | Anub'arr Warriors | every kill | 200 |
  | Hop, Skip and Drop | slay | slay 12 gheists | Vicious Geists | every kill | 200 |
  | Not Chosen Today | slay | slay 7 valkyr | Valkyr Battle-Maidens | every kill | 200 |
  | Badgered | slay | slay 12 wolvar | Snowfall Glade Wolvar | every kill | 200 |
  | Big Mouths | slay | slay 10 gorloks | Gorloc Oracles | every kill | 200 |
  | Counting Sheep | slay | slay 6 protodrakes | Stormpeak Proto-Drakes | every kill | 200 |
  | Seeing Red | slay | slay 12 fel orcs | Bonechewer orcs | every kill | 200 |
  | Lights Out | slay | slay 11 blood elves | Sunfury elves | every kill | 200 |
  | Out of the Trees | slay | slay 12 arakkoa | Arrakoa | every kill | 200 |
  | No Refunds | slay | slay 10 ethereals | Etherials | every kill | 200 |
  | Broken Promises | slay | slay 11 broken | Mirkblood Broken | every kill | 200 |
  | Management | slay | slay 6 overseers | Mo'argh Overseers | every kill | 200 |
  | Blind Fury | slay | slay 8 demon hunters | Illidarri Demon Hunters | every kill | 200 |
  | Two Mouths to Feed | slay | slay 7 terrorfiends | Terror Fiends | every kill | 200 |
  | Avoid the Void | slay | slay 9 voidwraiths | Void Wraiths | every kill | 200 |
  | Clip the Scythes | slay | slay 10 flayers | Crystal Rockflayers | every kill | 200 |
  | Cap in Hand | slay | slay 5 fungus giants | Fungus Giants | every kill | 200 |
  | Hard as Nails | slay | slay 5 colossi | Crystal Collosi | every kill | 200 |
  | Off the Menu | slay | slay 12 ravagers | Quilfang Ravagers | every kill | 200 |
  | Boar War | slay | slay 11 hellboars | Hulking Helboars | every kill | 200 |
  | Bull at a Gate | slay | slay 6 clefthooves | Cleft-Hoof Bulls | every kill | 200 |
  | Fair Game | slay | slay 10 talbucks | Talbuck Sires | every kill | 200 |
  | Bird Strike | slay | slay 12 windrocs | Windroc Hunters | every kill | 200 |
  | Stalk the Stalkers | slay | slay 11 warpstalkers | Warpstalkers | every kill | 200 |
  | Break the Charge | slay | slay 10 war boars | Agam'arr War Boars | every kill | 200 |
  | A Drain on Resources | slay | slay 10 mana wyrms | Leyline Mana Wyrms | every kill | 200 |
  | Ray of Hope | slay | slay 10 netherskates | Netherskate Rays | every kill | 200 |
  | Spore Loser | slay | slay 12 sporebats | Spore Bats | every kill | 200 |
  | Lamps Out | slay | slay 12 teramoths | Royal Teramoths | every kill | 200 |
  | Heads You Lose | slay | slay 5 hydras | Mirewater Hydras | every kill | 200 |
  | Loose Weather | slay | slay 10 revenants | revenants | every kill | 200 |
  | Knight School | slay | slay 10 death knights | Acheris Death Knights | every kill | 200 |
  | Quiet as the Grave | slay | slay 10 auchenay | Auchenai | every kill | 200 |
  | Out of Their Misery | slay | slay 12 wretched | Wretched Prowlers | every kill | 200 |
  | History Lesson | slay | slay 10 durnhold guards | Durnholde Sentries | every kill | 200 |
  | A Stitch in Time | slay | slay 9 infinity dragonkin | Infinity dragonkin | every kill | 200 |
  | First Things First | slay | slay 10 bogstrocks | Coilfang Bogstrocks | every kill | 200 |
  | Weeding | slay | slay 10 frayers | Tempest Frayers | every kill | 200 |
  | A Good Death, Twice | slay | slay 10 ymirhar | Ymirjar | every kill | 200 |
  | Stone Deaf | slay | break 8 runeconstructs | Unrelenting Runeconstructs | every kill | 200 |
  | Metal Fatigue | slay | break 9 siegebreakers | Titanium Siegebreakers | every kill | 200 |
  | Best of Ten | slay | bested 10 champions | Argent champions | every kill | 200 |
  | Reaping What They Sow | slay | slay 9 soulguards | Soulguard Reavers | every kill | 200 |
  | The Whole Shift | slay | rest 10 phantoms laid to | Phantoms | every kill | 200 |
  | The Third Fleet (the Wetlands) | slay | rest 10 of the cursed crew laid to | Cursed Marines and Sailors | every kill | 200 |
  | The Spirits of Southwind (Silithus) | slay | free 10 spirits | Tortured Sentinels and Druids | every kill | 200 |
  | Ghost-o-plasm Round Up (Desolace) | collect | 8 Ghost-o-plasms | Ghostly Raiders and Marauders | 60% | 260 |
  | Mind Your Head | slay | break 6 moulten giants | Molten Giants | every kill | 200 |
  | Changing of the Guard | slay | break 10 deathtalons | Deathtalons | every kill | 200 |
  | Blood Is Thicker | slay | slay 10 gurubash trolls | Gurubashi trolls | every kill | 200 |
  | A Thousand Years Later | slay | break 10 qirajji | Qiraji Warriors and Swarmguards | every kill | 200 |
  | House of Glass | slay | shattered 6 obsidian destroyers | Obsidian Destroyers | every kill | 200 |
  | Eyes Bigger Than His Belly | slay | severed 8 tentacles | C'Thun's tentacles | every kill | 200 |
  | Death Takes a Holiday | slay | down 10 death knights put | Death knights | every kill | 200 |
  | An Axe to Grind | slay | break 6 unholy axes | Unholy Axes | every kill | 200 |
  | Break a Leg | slay | slay 8 opera players | Opera Players | every kill | 200 |
  | Turtle Neck | slay | slay 6 dragon turtles | Dragon turtles | every kill | 200 |
  | Down Payment | collect | 8 dragonhawk plumes | dragonhawks | 60% | 255 |
  | Out of the Sun | slay | slay 9 dragonhawks | dragonhawks | every kill | 195 |
  | Somebody's Cat | collect | 7 lynx collars | Eversong's and the Ghostlands' lynxes | 60% | 255 |
  | Other People's Post | collect | 8 Sunhawk missives | Bloodmyst's Sunhawks | 60% | 260 |
  | Uninvited | slay | slay 11 blood elves | Azuremyst's and Bloodmyst's blood elves | every kill | 200 |
  | An End To All Things | slay | slay 11 Scarlet citizens | the Scarlet Enclave's peasants and miners | every kill | 200 |
  | Grand Theft Palomino | collect | 5 Havenshire bridles | Havenshire Stallions | 80% | 240 |
  | Ambush At The Overlook | slay | slay 10 Scarlet soldiers | the Scarlet Enclave's infantrymen, marksmen and captains | every kill | 200 |
  | Here, Kitty | slay | slay 8 lynxes | Lynxes | every kill | 195 |
  | Bear Necessities | slay | slay 6 war bears | War bears | every kill | 200 |
  | Out With It | slay | slay 5 Doomfire Destroyers | Doomfire Destroyers | every kill | 205 |
  | Mind the Teeth | slay | slay 6 fleshbeasts | Fleshbeasts | every kill | 200 |
  | Doormen | slay | slay 6 lair brutes | Lair Brute | every kill | 200 |
  | High Tide | slay | slay 5 sea giants | Tidewrack Giants | every kill | 220 |
  | No Way Home | slay | slay 10 outcasts | Mirebound Outcasts | every kill | 200 |
  | Heads Above | slay | slay 5 giraffes | the Barrens' Longshade Giraffes | every kill | 200 |
  | Call Off the Dogs | slay | slay 12 hounds | core hounds | every kill | 200 |
  | Bright and Angry | slay | slay 8 remnants | Leyglow Remnants | every kill | 210 |
  | Parked for Good | slay | wreck 6 crawlers | Mechano-Tanks | every kill | 210 |
  | Off Duty | slay | wreck 10 sentries | Mechanized Sentries | every kill | 200 |
  | Out of Warranty | slay | wreck 7 enforcers | Arcane Nullifiers | every kill | 210 |
  | Shadows on the Cliffs | slay | slay 8 wyverns | Ragwing Wyverns | every kill | 200 |
  | Break the Mould | slay | break 6 golems | Deepforge Golems | every kill | 200 |
  | Weeding | slay | slay 8 lashers | Thornpetal Lashers | every kill | 200 |
  | The Ground Moves | slay | slay 8 borers | Stonemaw Borers | every kill | 200 |
  | Stripes on the Plain | slay | slay 6 zhevras | the Barrens' Sunstripe Zhevras | every kill | 200 |
  | The Young Trees | slay | slay 6 stags | Moonwood's Duskhorn Stags | every kill | 200 |
  | Recovered Goods | gather | 6 stolen crates | by raiders' camps (bandits, gnolls, goblins, raiders, pirates, murlocs) | — | 260 |
  | Ore Gone Missing | gather | 6 crates of stolen ore | by diggers' camps (kobolds, troggs, gnomes, dark iron dwarves) | — | 260 |
  | Something for the Vase | gather | 8 golden everblooms | the open country: Eversong Woods | — | 240 |
  | Do Not Lick | gather | 8 ghostcaps | the open country: the Ghostlands | — | 240 |
  | Some Assembly Required | gather | 8 pieces of the Exodar | the open country: Azuremyst Isle | — | 240 |
  | A Touch of Red | gather | 8 red crystal samples | the open country: Bloodmyst Isle | — | 240 |
  | Meadowbloom | gather | 8 meadowblooms | the open country: Feralas, the Hinterland (not Elwynn Forest: its first quests are fights, Steve 2026-12-19) | — | 240 |
  | Mirecaps | gather | 8 mirecaps | the open country: the Swamp of Sorrows, the crater, the jungle | — | 240 |
  | Gravemoss | gather | 8 tufts of gravemoss | the open country: Duskwood, the Western Plaguelands, Felwood | — | 240 |
  | Sunthistle | gather | 8 sunthistles | the open country of every dry zone: the deserts, the canyons, the Barrens, the Searing Gorges, the Burning Steppe, Shadowmoon Valley | — | 240 |
  | Frostbloom | gather | 8 frostblooms | the open country of every snowy zone, and Borean Tundra | — | 240 |
  | Starlit Lilies | gather | 8 starlit lilies | the open country: Ashenvale | — | 240 |
  | Bloodvine | gather | 8 coils of bloodvine | the open country: the jungle, Azshara | — | 240 |
  | Washed Ashore | gather | 6 barrels of cargo | the open country: Azshara | — | 240 |
  | Up in Smoke | use | burn their command tent (flask of lamp oil) | in one of the warbands' camps (orcs, centaurs, quillbacks, trolls, ogres, tauren, gnolls) | — | 260 |
  | Scouting Ahead | explore | scout a landmark (reach it) | one at least 70 m from where you land | — | 200 |
  | Urgent Dispatch | deliver | a sealed dispatch | to someone out at a landmark | — | 150 |
  | Provisions for the Watch | deliver | a sack of provisions | to someone out at a landmark | — | 150 |
  | A Healer's Errand | deliver | a herbal poultice | to someone out at a landmark | — | 150 |
  | Word from Home | deliver | a bundle of letters | to someone out at a landmark | — | 150 |

  **Quest story, objects in the world and errands** (Steve, 2026-12-17: "Do 1 … Do 3", WoW's quest text and its other
  kinds of objective). **Every settlement's three givers are people with names**, the same every visit and drawn as
  themselves (`GIVERS` in `src/engine/story.ts`, their figures passed to `layTown`: Elwynn Forest's Marshal Edric Hale,
  Goodwife Maren Tilly and Brother Aldous, and so on for every zone). **Every quest has its giver's words** (`STORY`):
  a few lines of what's wrong and what they ask, shown on its card above **Quest Objectives** (WoW's layout, the
  speaker's name under the title), a line while it isn't done ("Have you got them yet?"), and a **reply on handing it
  in**; a later step of a giver's chain opens with a word on what came before. **Never the same mobs twice in a row**
  (Steve 2026-12-19: "slay kobolds then next loot candle sticks from them … feels like you're re doing the same quest"):
  a giver's follow-up is on other mobs than the quest before it (after an errand, than the one before that too), unless
  nothing else is left at your level (mobs that share a camp count as the same: `campMates`), and where there's a choice it isn't on the mobs another giver has on offer or
  under way (`freshQuest`).
  **Only WoW's own kinds of objective** (Steve, 2026-12-17: "Review real wow quest types and objectives and use those
  rather than making up your own. Don't use timed quests"): kill (`slay`), kill and loot (`collect`), gather objects
  (`gather`: Milly's Harvest, Cactus Apple Surprise, Fungal Spores), use a quest item on something (`use`: Scarlet
  Diversions' command tent), explore (`explore`: The Northern Pylon), deliver and find-and-speak (`deliver`), and the
  named boss.  No timed quests;
  escorts (WoW has them, untimed) not yet.
  **Objects in the world** (`gather` and `use`, `NODE` in `tuning.ts`, laid out by `src/engine/errands.ts`): taking one
  lays its things out in the zone you're in (`State.nodes`, kept where they lie while the zone's the same map, as many as it still wants), each
  glittering gold as a body with loot does, **round the camps of its mobs** (6–11 m out, spread over several) or **about
  the open country** (herbs, away from camps, not in the place you land). **Loot by one, or tap it, within 3.2 m** picks
  it up (`gather`, 2 spare) or **uses the quest's item on it** (`use`: the button shows a hand; the tent goes up in
  flames), and **using one brings every camp within 16 m down on you** (`NODE.alarm`). The guide arrow and the maps
  lead to them. **Explore**: a spot by one landmark at least 70 m from where you land, nothing drawn there; coming
  within 12 m of it (`NODE.scout`) does it, no button; the card names the landmark once taken.
  **Most quests are still fights**: where a zone offers both, a quest (other than an errand) is to slay mobs or loot
  their bodies 85% of the time (`CHAIN.fight`), so with the errands about **3 in 4** are (Steve, 2026-12-17). Killing a
  `gather` or `use` quest's mobs counts nothing towards it: only picking up or using its things does.
  **Errands** (`deliver`): a giver's **second step** is, 30% of the time (`CHAIN.deliver`), something to carry to
  **someone out at one of the zone's landmarks** at least 70 m off (one nobody hostile keeps, if there is one; they
  stand at its edge but at least 14 m from every camp (`NODE.safe`), stepping up to 25 m further out for it, and a
  landmark where they can't comes last (Steve, 2026-12-18: not among the murlocs); named and drawn the same every time there: `contactOf`). Taken, it's ready at once: their gold **?** shows over them out
  there (and on the maps), and handed in to them; the giver's **next quest is offered back in the settlement**
  (step 3; Steve, 2026-12-18: every quest starts in the zone's hub, for casual players), likelier on the mobs round
  that landmark (`CHAIN.local` 5×, camps within 45 m). Given up, it waits with its giver again, for the same someone.
  Errands are never a giver's first quest.

  **Looting** (Steve, 2026-12-17, as WoW): a collect quest's item goes into the body of the mob that drops it (by the
  quest's chance, on every kill while you need more, even with bodies still holding some lying about; once the quest
  is done or given up, its spares leave every body), and a body with quest items in it glitters gold and lies there till you loot it. Within **4.5 m** of one, a pouch button (**Loot**) shows in the
  pop-ups' arc with Overpower and Execute (the first place none of them is using); tapping it, or tapping a glittering body, loots **every** such body within **14 m** at once (AoE
  loot), each item floating up from its body. Looted bodies, and bodies with nothing in them, are done with **4 s** later
  (`CORPSE` in `src/engine/tuning.ts`), and lie where they are.
  **Bodies thrown and left lying** (Steve, 2026-12-23): a heavy blow or a crit that kills sends the body flying about
  **3.4 m** (light mobs further, heavy ones less; bosses and the heaviest never leave the ground) and up to about 1.2 m
  up, on its back away from the blow, down half a second later (`THROW`). Bodies stay till their mob comes back, you're
  60 m off or in another zone, or more than **20** lie about (12 on a tablet), when the oldest sinks away (`BODIES` in
  `src/ui/view.ts`). Slay quests count their kills as they fall, with no looting.
  **Questfall** (Steve, 2026-12-20): nothing waits in a body. Grey junk and copper go straight into your bag and purse
  at the kill (junk into the body only with the bag full), a collect quest's item counts at the kill like a slay
  quest's, and a green, blue or epic lands on the ground in its coloured beam, its name over it in the same colour,
  and can be picked up by walking over it **2.3 s** after the kill (`ARPG.lie`; the first 1.25 s it's in the air).
  You never have to wait for it: pass within **2.6 m** of where it falls before then and it goes into your bag by itself, wherever you've gone. With the bag full a grey lands on the ground too, so no body is ever left holding
  anything. Loot on the ground waits there while you go to town (to sell) and is there again when you come back
  (`State.lying`); off to another wild zone, it comes with you as far as your bag has room (bodies from older builds give up what's in them wherever you are).
  A collect quest's items float up in quest yellow from the body as you loot it with a chime; the bar at the top counts them
  (Skeleton bones 3 / 10), or a slay quest's kills (Goblins slain 4 / 15); a slay quest ends on its last kill, with no
  boss. A **boss quest** sends you to **his lair** on his own ground (the guide arrow leads there): each zone's guardian
  in the place the longest walk from the flight point. As you come within **48 m** of it he rises there
  with **two escorts** either side of him (in front of and behind him if there isn't room beside him; always on open
  ground, never in a wall; at least 480 health each at level 1, by their level); the banner names him and the bar
  shows his health. They **wait in the lair** like a camp and come for you within 7.5 m (giving up past 22 m and
  walking back, healing). Leave him be and go **64 m** away and they sink back, to rise again whole when you return.
  He's a strong mob like any other (60 XP, no drop of his own); defeating him completes the quest (hand it in to its giver).

  **Guardians** (Steve 2026-12-23; `src/engine/guardians.ts`, the whole list in `docs/guardians.md`): each zone has its guardian
  in its lair, for a quest of his own there, with **signature
  moves** between his blows: an **area** move (a coloured circle round him fills as it comes; one hit, never parried), a
  **charge** when you're far off, a **cast** or a **heal** (a named cast bar: an interrupt or a stun breaks it off; your blows
  don't push it back), and an **enrage** near the end. Those who summon, hatch or are joined by help in their own fight in WoW **call** it in as their health falls (with 60% of its kind's health); the rest never do (Steve 2026-12-27: not "a general rule that they all do"). Going home, he forgets the
  lot. Each one's numbers are in his row of the enemies' table.
- **A quest handed in** gives its XP (by its level, as below) and the **reward you picked** of its three, **straight into your
  bag** (two-handed weapons only from level 10, when you can use them). With the bag full it drops at your feet instead, and
  stays there ("Bag full" as you reach it) till you've made room and walk over it.
- **The Hearthstone** (a round button bottom left, always shown; hidden only on the gryphon and as a ghost): a **2.5 s**
  cast (`HEARTH.cast`; he raises his hands in KayKit's `Spellcast_Long`, a blue light gathering round him), then you're, wherever you were (`homeOf`, `hearthSpot` in `sim.ts`):
  - **before a quest board, while you hold quests** (Steve 2026-12-26): the zone you're in if a quest of its is done, else one whose quests are all done, else any with one done, else **the one you last took quests from**, finished or not;
  - **else in your city**, by its flight master (always from a dungeon or raid, and from the settlement of a zone you hold quests in, so a second cast takes you on): your race's own capital, till you fly to another.
  **No cooldown.** Moving, attacking, an ability, tapping an enemy stops it ("Interrupted"); each hit you take sets it back 1 s. It takes you off the horse and
  turns auto attack off. A cast bar shows over his head, the town it's taking you to under it.
- **Auto-run** (a round button beside the Hearthstone, its icon a painted boot in the colours of the boots he wears, `src/ui/gearIcons.ts`; Num Lock on a keyboard): tap it and he runs on
  the way the camera looks with no thumb on the screen, the button lit gold; **double-tapping the big button** (Charge)
  turns it on or off too, out of a fight (in one, two taps are two Charges), and is never a Charge, even by a mob (Steve 2026-12-27): out of a fight a
  single tap waits `DOUBLE_TAP` ms (240) for a second before it's Charge. While it's
  on, **a swipe anywhere** turns the camera and so steers him, as WoW's mouse-turning (Steve 2026-12-19). Tap it again,
  drag the big button or the joystick, cast the Hearthstone, fall, fly or log out and it stops. Ghosts can auto-run back to their corpse.
- **The big button uses a building** (Steve 2026-12-21): pressed with no live enemy targeted, within `USE.reach` m of
  the walls or door (`offWalls`, `town.ts`) of your trainer's hall, the blacksmith or a market, by the flight master
  (`HEARTH.talk`) or the quest board (`BOUNTY.reach`), it opens the nearest as tapping it would, instead of a Charge
  (`controls.onBigUse` in `main.ts`).
- **Play goes on** until you quit (pause → **Quit**, straight to the character select with no summary; Change character
  only steps out).
- **Falling** (2026-12-16, Steve: "run back to their corpse like in WoW") doesn't end it. You lie where you fell and
  everything that was after you gives up and walks home, healing (a boss too); "You died." and **Release Spirit**. You
  rise as a **ghost** at the nearest graveyard (there's one outside every town, the Spirit Healer over it for the dead to see; in a dungeon or raid, its way in, where one hovers too; in the city, the tavern's door), the world grey and
  cold, a pale see-through ghost of yourself, running **1.5×** your pace (`GHOST` in `tuning.ts`). Nothing sees you or
  wakes for you; no abilities, Hearthstone, quests or flights. The waypoint arrow (always, whatever Settings say) and a
  skull on the maps lead back to your body. Within **14 m** of it, **Resurrect** brings you back where you stand, with
  **half** your health (rage, Focus and Mana as they were); the Hunter's pet comes to your side. In a dungeon or raid you may do so within **6 m** of the Spirit Healer at its way in instead; what you've killed stays dead. No timer,
  no sickness (nothing may run out with time). Each fall counts towards Deaths.
- **Greens:** a cleared camp gives one **24%** of the time up to level 20, **18%** after (`LOOT.campChance`) (camps no longer count towards anything else); **10%** of those are a **blue** instead (`LOOT.blueChance`; quests give greens). Wherever a blue would drop (a camp, a rare elite, a chest, the board's reward), **10%** of the time it's an **epic** instead (`LOOT.epicShare`).
  **Gear is looted, not dropped on the ground** (Steve, 2026-12-17): the green goes into the body of the last of the camp
  to fall, a rare elite's blue and an epic into the killer's own body, and you take them with **Loot** along with any
  quest items (AoE, as above). A body with loot in it glows, pulsing, under a soft halo with bright glints drifting up off it (Steve: "needs to be more obvious"), all tinted by the best in it (purple an epic, blue a blue, green a green, gold quest items, grey only greys). Each item looted floats up over your head in its rarity's colour, as WoW's (green, blue, purple), several at once stacked (Steve); grey junk is named only in the loot feed by the bag. A quest's item or kill shows its name and a large count over your head on a soft dark ground, with a chime and a buzz: one a quest, always its newest count (Steve 2026-12-30).
  With the bag full, what doesn't fit stays in the body ("Bag full"), and a body holding anything of yours never sinks
  away, and its mob doesn't come back while it does (nothing earned runs out with time). Only a quest's reward with a
  full bag still lands at your feet under a beam; walk within **2.6 m** to pick it up.
- **The waypoint arrow** (only for a character below level 3 with no quest taken, to a giver, `GUIDE_UNTIL`, so a new player finds the first givers, and for a ghost, to its corpse; no setting since 2026-12-30, the quest arrow does the rest) is a guide, as in Diablo III, sitting at the edge of the screen on the side the target is (clear of the
  bars at the top and the buttons at the bottom). It points **down the way you'd walk**: it finds the shortest way along the paths and trails
  and through the areas' passages and open cells (Feralas' glades and the woods' edges too; never across an area's wall) and points at a spot 12 m
  along it, worked out four times a second. Hidden once the target's on screen, or within 12 m.
- **The quest arrow** (Steve, 2026-12-19; no active quest to pick since 2026-12-27): a golden arrow head round your character
  (`#qarrow`, `view.questArrow`) points the way to the closest objective of any quest you're on in the zone
  (`questWay` in `sim.ts`): the nearest mob out (or a camp of them), boss, villain or thing to find or use. All done, the quest
  board; quests only in other zones, the flight master; in the city, your trainer or the market if you've a visit to make, else the flight master. Same routing as
  the arrow above; hidden within 5 m, while flying and while fallen, and switched off by Settings → Quest arrow
  (`questfall-quest-arrow`, on by default).
- **Exploring** (Steve, 2026-12-16, as WoW; it took over the 2026-12-15 landmark discovery XP): each of a wild zone's
  chunks is a **place** (`src/engine/explore.ts`), named after its landmark if it holds one (`MARK_NAMES` in
  `landmarks.ts`) or else after its design ("The Long Grass"; a design laid twice in a zone gets the way it lies from the
  zone's middle in front: "The Northern Long Grass"). Walking into a place (the settlement's too, the first time)
  brings up "Discovered: [its name]" and (but for the place you land) gives **0.5% of the XP your level takes**, rounded but at least 1 (`DISCOVER`; 1 XP in the first five levels, about a fifth
  of a level for a whole zone; Steve 2026-12-17: it was 0.1 × a quest's and walking out of the city reached level 3), **once, kept for good** per zone
  (`Recent.explored`, the character's; Steve 2026-12-17, as WoW's map). The zone map hides places not yet found under a
  soft grey fog; quest objectives, givers, the flight master and loot show on it all the same, and the mini map
  is never fogged (as WoW's). Every place of a zone found: "[zone] explored" (and its achievement, "Explore [zone]").
  Not in the city.
- At most **7** enemies swing at you at once (`ATTACKERS`), and in a dungeon or raid at most **2** cast or shoot (`SHOOTERS`), bosses aside; the rest wait their turn.
- **A group fans out round you** (Steve 2026-12-27; `src/engine/fan.ts`, `FAN`): each goes to a place of its own as it comes, about 0.8 m of air between one and the next, as near as may be to the side it came from, so two
  or three make a fan before you and six or seven a ring (closer together if there isn't the room). One still in another's way steps round before it strikes, for a second at most. A boss, and any in the middle of a blow or stunned, stays put and the others make room. Those waiting
  their turn stand behind, and casters and archers spread out at their own distance. The same round your pet. One running you down in a dungeon comes straight at you.
- No one blow takes more than **70%** of all your health (`PLAYER.most`).
- Health comes back at **8 per second**, or **4% of it all** a second if that's more (`PLAYER.regenShare`), after **5 s** without being hurt; not while a boss is fighting you, in a dungeon, a raid or his lair.
- Stats are kept behind the scenes (time played, enemies defeated and a count of each enemy type, greens found)
  for the achievements; there's no Stats screen.

## Who lives where (checked against WoW, 2026-12-17)
Steve: each mob kind lives where its WoW counterpart does; a kind shared by two zones only where it would be odd missing from
either; zones kept near the same number of kinds. Moved: the orcs out of Feralas (Feralas has none) to the swamp
(the Wetlands' Dragonmaw) and the dragon peaks (the Burning Steppes' Blackrock); the Vilebranch trolls out of Feralas (the
Hinterlands' alone); Crystalback Basilisks from the red canyons to the jungle (Stranglethorn's crystal basilisks); Cliffwing
Chimaeras from the red canyons to Winterspring (Winterspring's chimaeras); the red canyons' kodos left to the Barrens. Added
to a second zone: yetis to Feralas (Feralas's Feral Scar), murlocs and tideseers to Elwynn Forest (Elwynn's and
Westfall's coasts; they keep to the water, below), Dune Raptors to the jungle (Stranglethorn's), furbolgs to Winterspring (Winterspring's Winterfall),
ogres to the Hinterland (Arathi's Boulderfist). Put back in camps after the cave went (they had dropped out): Shadeweb
Widows and their Widows' Hollow to the haunted woods (Duskwood's), Gloomfang Bats and Pallid Nightwings to the haunted
woods, Gravelback troggs and Cragfist Elementals to the red canyons (the Badlands', at the Crystal Field). Then (Steve):
no Cult of the Damned Necromancers or Mossrot trolls in the Plaguelands (out of every camp for now), and the Mournveil banshees
moved to the haunted woods, as Silverpine's; no Charnel Devourers (the grubs alone); the Rimrock Giants moved from the red canyons to Azshara (Azshara's
cliff giants), and the goblin crews and their shredders from the red canyons to the jungle (Stranglethorn's Venture Co.); ogres to the desert (Tanaris's Dunemaul), and orcs to Ashenvale (Ashenvale's Warsong
loggers).

**Murlocs only by the water** (Steve, 2026-12-17): murlocs and tideseers (`BY_WATER` in `world.ts`) are only given the
camps, and mob areas, with water within 3 cells (12 m: `shoreOf`, the shallows, pools or the cove's sea; never the crater's
tar), and their lone wanderers are spread only within that reach of it. The first area by the water in a zone that has
murlocs goes to them. Elwynn Forest got water for them: a lake beside the Lakeside Keep and a link chunk, the Crystal
Mere (a mere in open grass, as Elwynn's Crystal Lake), which every layout deals at least once; the farmland keeps off it.
`src/engine/chunks.test.ts` checks every murloc stands by water and that the swamp and Elwynn Forest always have some.

Then the census (every Classic zone's creature list against ours, the Claude Doc "Zone mob census against Classic WoW";
Steve took the musts): Feralas gained gorillas (Feralas's Ironfur gorillas); the Swamp of Sorrows got Sludgeroot Creepers (fen creepers), red
whelps and drakes (Dustwallow's and the Wetlands' red flight) and raptors; the Burning Steppe' dragonkin are all black
(Black Broodlings, Drakes, Broodguards and Flamecallers, drawn black to match), red in the Fen alone;
the desert got hyenas; the haunted woods zombies; Winterspring Frostsabers (frostsabers) and moonkin; the Sorrowtide
Coast satyrs (Azshara's Haldarr); the canyons centaurs (Desolace's Kolkar), kodos back and troggs; the crater silithids
(Un'Goro's hive) and a new model, the Elder Diemetradon (Un'Goro's diemetradons); the Hinterland Emerald Oozes (Jade Oozes), Syndicate Footpads and Mystics (the Syndicate) and
raptors; the Barrens harpies; Felwood Rotpelt Furbolgs (Deadwood). The new kinds are recoloured models
(TINTS in `src/ui/models.ts`), with the parent's numbers.

| Zone (WoW) | Kinds | Mobs |
|---|---|---|
| Elwynn Forest (Elwynn, Westfall) | 13 | boars, timber wolves, Defias outlaws, gnolls, kobolds, murlocs, harvest golems (no spiders: too menacing for the starting zone, Steve 2026-12-17) |
| Feralas (Feralas) | 13 | treants, ogres, timber wolves, gnolls, hippogryphs, faerie dragons, yetis, gorillas |
| Swamp of Sorrows (Wetlands, Swamp of Sorrows, Dustwallow) | 12 | murlocs, crocolisks, bog oozes, adders and serpents, orcs, fen creepers, red whelps and drakes, raptors |
| Tanaris (Tanaris, Silithus) | 13 | bandits, scorpids, vultures and rocs, Sandfury trolls, silithids, air elementals, ogres, hyenas |
| Duskwood (Duskwood, Silverpine, Tirisfal) | 15 | skeletons, the Forsaken, worgs and worgen, widows, bats, banshees, zombies |
| Stranglethorn Vale (Stranglethorn) | 15 | Bloodscalp trolls, tigers, panthers, gorillas, basilisks, raptors, goblins and shredders, Bloodsail pirates |
| Winterspring (Winterspring, Dun Morogh) | 13 | leper gnomes, grizzlies, yetis, Frostmane trolls, furbolgs, chimaeras, frostsabers, moonkin |
| Burning Steppes (Burning Steppes, Searing Gorge) | 12 | black whelps, drakes and drakonids, fire elementals, Dark Iron dwarves, orcs, ogres |
| Azshara (Azshara) | 12 | naga, water elementals, snapjaws, crabs, makrura, Bloodsail pirates, Rimrock Giants, satyrs |
| The Skyspire Canyons (Stonetalon, Thousand Needles, Desolace, Badlands) | 14 | harpies, tauren, canyon wolves, wind serpents, troggs, rock elementals, centaurs, kodos |
| Ashenvale (Ashenvale, Darkshore) | 14 | orcs, night elves, furbolgs, lurkers, moonkin, dryads, owls, stags, apparitions |
| Un'Goro Crater (Un'Goro) | 13 | sail-backed baskers (diemetradons), raptors, devilsaurs, pterrordaxes, tar oozes, tar beasts, fire elementals, gorillas, silithids |
| Western Plaguelands (the Plaguelands) | 16 | the Scourge, skeletons, the Scarlet Crusade, plagued beasts |
| The Hinterlands (Hinterlands, Arathi) | 12 | Vilebranch trolls, gryphons, owlbeasts, Silvermane wolves, ogres, jade oozes, the Syndicate, raptors |
| The Barrens (the Barrens) | 15 | centaurs, zhevras, giraffes, lions, thunder lizards, striders, kodos, quillbacks, raptors, hyenas, harpies |
| Felwood (Felwood, the Blasted Lands) | 14 | satyrs, the Legion's demons, the Shadow Council, Rotroot Flayers, Rotpelt Furbolgs |

## The world: zones
- **Zones**, each its own map (a zone's seed is a seed of its own under 2²⁴ plus its place in the list times 2²⁴,
  `zoneSeed` in `src/engine/world.ts`): **the town**, kept from run to run (its seed is the character's, `townSeed`,
  changed only by New town), and out in the wild **one for every vanilla WoW zone (40) and dungeon (26)** (Steve
  2026-12-23), each laid out from the WoW map it stands for, the same every visit and for every character:
  `src/engine/maps/data.ts`, the list and the drawn plans in `docs/zone-maps.md`. Each is up to **172 × 172 cells** of
  4 m, its WoW map's shape, with about twice the ground to walk the zones had before (some 11,000 open cells; a dungeon
  4,000 to 8,000). **Only the zone you're in is laid out in the view and drawn**; which zones have enough of a quest's mobs
  is judged from the maps themselves (`zoneAreas`).
- **Between zones** you fly, or hearth home; **no zone is walked out of** (Steve 2026-12-24: "We don't need to allow players to walk
  between zones. Especially if that will improve performance. Players do a quest and hearth away as it's quicker"). Every
  zone's edge is closed all round, and the drawing has only the one zone in it. Every flight path is open from the start
  (Steve 2026-12-20). The next zone is got ready on the way: during a flight, or while the Hearthstone is cast
  (`lookAhead` in `view.ts`).
- **Where a new character starts** (Steve 2026-12-26): in their race's starting zone, as in WoW, set down in its settlement where a flight would land them, the quest board near
  (`RACE_HOME`, `startsIn` in `src/ui/profile.ts`; `Build.lands`): Humans in Elwynn Forest, Dwarves and Gnomes in Dun Morogh, Night Elves in Teldrassil, Draenei on Azuremyst Isle, Orcs and Trolls in Durotar, Tauren in Mulgore,
  the Undead in Tirisfal Glades, Blood Elves in Eversong Woods. A Death Knight of any race wakes in the Scarlet Enclave. Till they've taken quests at a board the Hearthstone brings them back to that one (its flight master is off till then); after that, to their race's own capital (`RACE_CITY`: Stormwind, Ironforge for Dwarves and Gnomes, Darnassus, the Exodar; Orgrimmar for Orcs and Trolls, Thunder Bluff, the Undercity, Silvermoon City), which is how they first reach their trainer; from then on, to the capital last flown to.
- **The flight master**: one in your side's city (a gold **wing** over his head, a banner of
  his beast beside him; the wing on the maps too), and one in each wild zone's **settlement**, where you land. **Tap him** within 5 m: a list of
  the city (with its name; from a city, your side's other capitals, five of them) and every zone out in the wild your side has quests in but the one you're in (by name, with its **level in its colour** under it (Steve 2026-12-25): the zones you hold quests in first, then the white ones, the red, the green and the grey, nearest your level first; those with no quests for you yet greyed at the foot, "Quests from level N"), one full-width button to a row (Steve 2026-12-16), each with its painted icon on the left (`public/zones/<zone>.webp`, made by `scripts/blender/zone_icons.py` from its game-icons symbol `zone_<zone>`; each capital a view of itself), a zone you hold quests in (and the city, with a
  visit to make there) edged and lit gold, with **Quest objective** under its name (Steve 2026-12-27), or "Quests complete" once all it asked is done. Under your capital, while you're out of the cities, it says **Abilities available** when your trainer has any you can afford (a new one, a rank or riding; Steve 2026-12-27); in place of Quest objective when the visit there is to the trainer, but for a new character's first, which says only Quest objective. Pick one and **his beast (gryphon, hippogryph, wyvern or bat) flies you there in real time** (Steve 2026-12-17: "have gryphons fly you there in real time, not just a loading screen"): up from beside him and out over the zone the way the other lies (`bearing`, from the zones' places on their continents), `FLIGHT.speed` (34 m/s), `FLIGHT.alt` (26 m) up, climbing and coming down over `FLIGHT.climb` (70 m); `FLIGHT.past` (30 m) out past the zone's edge, in the clouds (the mist, thinner in the air: 10 to 52 m), the zone you're bound for comes in under you without a break (the zones between are passed over in the clouds) and it flies on in over it and lands by its flight master (`fly`, `flyOn` and `inbound` in `sim.ts`; `Player.flight`, its leg 0 out, 1 in; events `takeoff`, `flew` with `shift`, `landed`). While you fly nothing about you stirs: no fights, no Hearthstone, nothing to steer (a flight across the map takes 10 to 20 s). You land beside its flight master, its camps asleep. Loot lying
  about comes with you; whatever was fighting you, and a boss, stay behind.
- **Place names** (`src/engine/names.ts`, from the maps), the same every visit: each zone's, its settlement's and its
  landmarks' as close to WoW's own as a small change of spelling or word allows (Steve 2026-12-23, in place of the
  earlier rule against near-miss spellings). The table is in `docs/zone-maps.md`.

  Only the city has a name of its own (one of 24, kept from run to run). Landing in a wild zone brings up its
  settlement's name with the zone's under it, and walking out of the gate the zone's name alone (every stretch of the
  forest is the one zone, so walking between them names nothing). The city comes up with "City" under it.
- **Rolling ground** (`src/ui/terrain.ts`), only for show: every wild zone rises and falls in hills and hollows (up to
  about 8 m from top to bottom, new every flight; Steve, 2026-12-16: "not all one flat surface"), and a zone's second
  country (the plains' highlands, the canyons' Desolace) stands **4.5 m** up on an upland with slopes a few cells wide.
  The hills ease down over 12 m to what's built level: the settlement or town, water, lava and the sea, an 8 m band
  inside the zone's rim, the rope bridges and each landmark's ground (which keep no upland either, bar the landmarks).
  Where they may rise and the upland's lift are a map, a texel a cell, that the shaders and `heightAt` read alike; the
  floors are baked from it in 2 m squares, and water and lava sheets are cut in 4 m squares. The rules stay on the
  flat: walking, reach and range ignore the hills.
- **Laid out from its map** (`layMap` in `src/engine/maps/index.ts`): the map gives rock, open ground, woods (walked
  through), shallows, deep water, lava and WoW's own roads, cell by cell, with the settlement, landmarks, mob pockets,
  chests, and the boss's lair where they are in WoW. The game then clears ground round everything that
  stands somewhere, closes the edge, joins up or closes whatever can't be walked to, sets the
  settlement's gates where its roads leave, and lays the roads: from each gate to its farthest landmark, then a branch to each
  other one and the lair, along the map's own roads where it has them, two cells wide, so none stops short of somewhere.
  Roads cut through woods and cross water on a causeway. A side that's mostly deep water is open sea.
- **Dungeons and raids**: each has every crowd of three or more that WoW has in it (`scripts/wow-maps/crowds.txt`), the smaller ones as camps on WoW's own spots, and only the
  kinds WoW has there (its map's `kinds`): a room's mobs bring along none that aren't. Those camps are never moved or left out on the way to the boss.
- **Pockets**: a map's pocket of mobs is one kind (with its casters and leaders: `VARIANTS`), some `SPREAD.count` spread
  round the spots WoW's own spawns are thickest, at tier 0 (by the settlement) to 3 (far out); **quiet ground** has only
  `LONE` (3) of a wildlife kind wandering.
- **Small camps** (`bands`; Steve 2026-12-28, of Redridge's orcs): the pockets are only a zone's biggest crowds, so every other group WoW has there is a small camp besides, one to five packs of its kind on WoW's own spots (`BAND`, `world.ts`; the list, `scripts/wow-maps/groups.txt`; at most 30 a zone). They count for quests like any other, but no quest is offered for them alone. Those `WAITING` stand close by the road behind big rocks: Redridge's orcs, up the road from Lakeshire.
- **Dungeons and raids** are entered at the Meeting Stone and no other way (Steve 2026-12-24; below, Dungeons and raids): no quests in them and no flights to them. A quest still held in one from before goes as the character is loaded, and the rest of the set hands in without it (if it is done and the only one held, it stays to be handed in).
  They're corridors and large rooms, wide and never a maze, no roads, and at the way in the dungeon's own pillars, torches and furniture round the flight master (`arrivalPieces`; nothing of a village's, Steve 2026-12-25). Built
  ones (`hall`) have walls, pillars and floors, caves rock. **Each has scenery of its own** (Steve 2026-12-23): walls or
  rock, columns, floors, torches, furniture and a set piece at each named place, none shared between two dungeons
  (`dg_<code>_*`, `scripts/blender/dg_*.py`). What each room is furnished with is `DRESS` in `src/engine/dungeons.ts`: a room is
  the ground nearest its named place, laid out in rows, along its walls and loose on the floor, clear of the mobs' spots
  (`CLEAR`), of chests and of the boss's lair. **No floor is left bare** (Steve 2026-12-24): a built hall's is set out in bays
  (`BAY`), a pillar at their corners and a group of five to seven of the room's own things in most (`GROUPS`: rows, facing pairs, stacked corners, round a middle one; ways left between), square to the floor, never two clear ones side
  by side, a clear one with a square let into its floor; a cave or an open ruin has heaps of its own things instead
  (`heapProps`). **Each raid boss's room, and each dungeon's last boss's, is as WoW's own looks** (Steve 2026-12-24; the census: `docs/boss-rooms.md`): the floor he
  stands on (`dg_<raid>_lair_<which>`) and what stands round it, `LAIRS` in `src/engine/lairs.ts`; nothing else within 14 m of him,
  and a boss with no row has the hall's plain floor. In every built hall or street the set pieces stand square to the floor too (`placeMarksAt`, `square`). Like the rest of a zone's scenery it's walked through. A hall with no
  `DRESS` row is built from the dungeon pack in its style's colours (`HALL_DRESS`, `world.ts`).
- **From the flight master to the Meeting Stone** (Steve 2026-12-27): a paved path in every city whose ground isn't paved all over.
- **Stormwind** (Steve 2026-12-28: "Ensure stormwind looks like stormwind"; the census: `docs/capitals.md`) is laid out from WoW's own map, close together: the **Valley of Heroes** in the south, the five heroes' statues along it, up to the
  gate; the **Trade District** inside it (the Counting House, the Gilded Rose, the market, the smithy, the flight master and the Meeting Stone); **the Canals** all round that, bridges over them; the **Stockade** on its island to the north;
  **Cathedral Square** north-west; the **Dwarven District** north-east; **Stormwind Keep** and, below it, **Old Town** east (SI:7, Champions' Hall, the tavern); the **Mage Quarter** south-west, **Lion's Rest** west of it, and the **Harbour** in the north-west corner.
  Each district has its own roofs and paving. A low parapet runs along every bank and outer edge, always drawn, and marks where you stop. The arrow leads round its houses and over its bridges to whatever you're after (`townWay`, `nav.ts`).
- **Settlements:** every wild zone has a small one where you land (`layTown` in `src/engine/town.ts`, kind
  `settlement`), its buildings, wells, wagons and the like on WoW's own spots drawn in to its walls (`townPlaces.ts`, `townMore.ts`; `docs/human-towns.md`). It has one or two **gates**, where the roads to its farthest landmarks leave it (`gates` from `layMap`). Only the
  fortified ones are **walled** (`WALLED`: the Reach, the Fen, Feralas, the Expanse, Winterspring, the Marches, as the
  Crossroads, Menethil, Feathermoon, Gadgetzan, Everlook and Light's Hope Chapel); the rest are open villages and camps, no
  walls or towers, banners where the gates would be (Steve: "Not every settlement needs walls and gates though. Match
  the vibe of the zone"). Laid out with the zone: **48 × 32 m**, up to 64 × 40 where WoW has more buildings (`sizeOf`, `town.ts`) (was the first town's 32 × 24; grown 2026-12-17 so its buildings, drawn bigger, have room; a tower at each corner, the
  south wall low) with its gates **open**, a well, two homes by the gate, a market (the only place to sell) and a tavern (its inn, where you can set your Hearthstone), a church, lumber mill,
  windmill or blacksmith, and two more homes (as many as fit); two guards inside the first gate, folk at doors and by the
  well, one or two walking; the **flight master** inside, near the first gate. **No quest givers** (Steve 2026-12-20): every
  quest is taken and handed in at the settlement's board (Zone levels, above; `giverHere` is false with `State.bounty`; `givers` keeps only the
  three spots, for where you first stand).
  One of its north corner towers is a watchtower. A name of its own (one of 22, never a city's), and its own roof colour. No camp within 26 m of its middle or 14 m of
  its walls; the peaks' lava, the cove's sea and the swamp's water keep clear of it too.
  - **In Feralas**, in the first chunk, against the north side of the forest's south edge: a gate toward each of its
    chunk's open edges (the north one first), the paths leaving through them. That chunk counts as the start for
    everything that grows harder further off.
  - **In a biome**, near the middle of its south edge: a yard carved round it (a cell beyond its walls), its one gate on
    the north, a passage on from it to its chunk's room. In the cave and crypt, a soft glow over the yard and a torch inside each corner.
- **Your city** (the town you set out from; labelled City) is a zone of its own: a big walled town in the middle of the grid, the forest thick all
  round it outside its walls. A city is a name (one of 24), a roof colour (blue, red, green or yellow, on its towers,
  banners and every building) and its own layout, all from its seed, so it's the same every run till New town.
  - **Buildings drawn 1.3× bigger** than the pack's (houses, tavern, smithy, church, market, mills, well and the trainers'
    halls; `BUILDING` in `town.ts`; not the walls, towers or clutter), in the city and the settlements alike, their footprints with them.
  - Walls **112 × 64 m** (grown from 64 × 48 with its buildings, 2026-12-17, then wider, 2026-12-23; the hand-drawn plan stretched 1.4 × 1.33 about the square) in 8 m sections (14 by 8; KayKit Medieval Hexagon, drawn 4× size), tall
    **watchtowers** (the pack's tall tower with a lookout) at the north corners and every other joint along the north and side walls, towers at the south corners; the south
    side, facing the camera, low. A gate near the middle of the south, east and west sides (a banner either side), all **shut** (the south
    one a plain wall; the others' doors drawn closed). Streets from each gate meet at a square where they cross, worn to soil. The market stands in the
    square, facing south to the flight master and the board, the first thing reached back from a zone (Steve 2026-12-21); the well
    stands where the market was, between two trees north of the church.
  - The watchtowers stand square to the walls (not at random angles). The homes' and the tavern's walls are solid as
    invisible posts (`FOOT` in `town.ts`), not just a circle round the middle.
  - **Its zone is just the city in the forest**: the maps show the walls and 16 m of forest round them (the rest dark,
    the minimap zoomed in to 50 m), and no scenery stands past 40 m beyond that (as far as the camera sees from inside).
  - **Barracks** (a weapon rack either side of the door) and an **archery range** (three targets out in front) by the
    north wall either side of the main street, both drawn 1.6× the pack's size and 15% taller again (the pack makes them
    to fit one hex, no bigger than a cottage), and a **catapult** by the north wall either side.
  - Its buildings are set down where they fit, clear of the streets, walls and each other, each facing the nearest
    street: two homes first near where you start (so the town is round you from the start), a market and a well by the
    square, a tavern near it, then a blacksmith, a church, a lumber mill, a windmill and up to 18 homes; barrels, crates, sacks and
    buckets by their doors (kept off the way in), and lumber, long crates and wheelbarrows by the walls. A **path** (worn
    to soil, narrower than the streets) runs from every building's door to the nearest street, in the city and the settlements. You bump into the walls, towers and
    buildings, not the clutter.
  - **Townsfolk**, only for show (nothing in the game touches them). Each settlement's are its WoW town's own peoples, guards
    too (`PEOPLES` in `src/engine/peoples.ts`, counted in `docs/settlement-folk.md`), and its flight master WoW's own (`FLIERS`, `docs/flight-masters.md`); the city's are humans, dwarves,
    gnomes and Night Elves. (In medieval clothes, `folk_<outfit>_<race>` from `scripts/blender/townsfolk.py`: townsman, labourer, cook, robed elder,
    goodwife, townswoman, lady and lass, the guards in mail and the town's blue tabard; quest givers who'd wear it, such
    as wardens and sergeants, keep their class's gear; loaded behind the
    loading card ("Writing your adventure"), with its scenery, so nothing pops in): two guards inside a settlement's gate, either side of the street (the city has only its gate warden, at the north gate); someone at a few of the doors; two chatting
    by the square; four to six walking the streets between the gates and the square, pausing at each end. Those
    standing turn to look at you within 6 m and wave the first time you come within 3.5 m (again after 12 s).
  - No camps or mobs in the city's zone.
- **The wild zones' landmarks** (`src/engine/landmarks.ts`, models by `scripts/blender/lm_*.py`): every wild zone has at
  least three (Steve's rule, new zones too; `maps.test.ts` checks each fits), placed (with a random stream of their own, so the rest of the zone lays out as
  before) behind a camp at least 40 m from the flight point, on ground with room for it (shallows allowed only for the
  sunken temple), clear of the lair, the other camps and each other. A camp of the landmark's own people is
  chosen if one has room, any other if not; the camp keeps its mobs. The landmark faces its camp and the flight point;
  one with `face` in `MARK` faces the way its WoW one does instead (the Abbey: west-south-west);
  one with its zone's own model (`DRESSED`) turns at most 35° from the camera, so its front is seen;
  its ground is kept clear of the zone's own scattered scenery; big pieces collide through invisible `_block` circles.
  - **Dragon peaks:** a dragon's skeleton (13 m; drakes, drakonids or whelps), with obsidian spires and basalt round it;
    the Dark Iron forge (8 m; ironguard and firebinders): hearth, chimney, anvil, trough, bellows, slag.
  - **Pirate cove:** a shipwreck rolled on the sand, her mast down (12 m; the drowned or corsairs), barrels, chests,
    driftwood, crab pots, a rowing boat, nets.
  - **Haunted woods:** a ruined chapel with its bell tower (11 m; ghosts, wraiths or witches), a lych-gate and graves
    in front, a gallows.
  - **Plaguelands:** the plague camp (9 m; the Cult of the Damned's, necromancers, zombies or ghouls): ragged tents,
    glowing vats, a plague cart, a cauldron; the bone pit and the ritual circle.
  - **Moonwood:** a moonwell (9 m; druids or sentinels), glowing, curved spires over it, columns and an elven arch.
  - **Felwood:** the satyrs' fel circle (8 m, moved from Moonwood); a Demon Gate (9 m; dreadlords, felguards,
    imps or the Shadow Council), a Legion portal of horned black stone round a sheet of fel fire on a rune-cut dais, braziers
    burning green; the Tainted Moonwell (8.5 m; satyrs or flayers), Moonwood's well gone fel green among stained columns;
    the Infernal Crater (9 m; infernals or felhounds), a scorched pit ringed by thrown-up rock round a fallen infernal's
    stone heart cracked with fel fire; and the Jadefire Springs (8 m; flayers, felhounds or succubi), three rims of dark
    stone brimming with glowing jadefire under a dead black tree (`scripts/blender/lm_fel.py`).
  - **Wild plains:** a centaur camp (10 m): hide tents round a fire pit, bone fences, two skull totems.
  - **Cave:** a mine head in a heap of rock, rails, a loaded cart (9 m; kobolds). **Crypt:** a mausoleum with obelisks
    and graves (9 m; skeletons). **Swamp:** a sunken temple, columns, a great stone face, murloc huts (10 m; murlocs or
    mirefins). **Snowfields:** a wrecked gnomish machine, its rotor and cogs in the snow (9 m; leper gnomes).
    **Jungle:** a troll ziggurat with a tiki shrine, tikis and torches by the stair (12 m; trolls).
  - **More of them (three or more to a zone):** an ember altar of basalt teeth (peaks; fire elementals); a naga shrine
    with a stone serpent over a glowing pool (cove, shallows allowed; naga) and a pirate lookout on stilts (corsairs);
    a hedge witch's hut on stilts (haunted; witches); a furbolg den in a great hollow stump (Moonwood; furbolgs) and a
    spiders' web nest (Moonwood's lurkers; the cave's spiders, among rocks); a great beast's bones and a watering hole
    (plains; bulls and plainstriders); a grove of giant glowing mushrooms (cave; mushnubs); a bone pit (crypt; ghouls) and a ritual circle of
    rune stones (bonecallers); a fisher's stilt hut (swamp); a
    yeti's cave (snowfields); a colossal statue buried in the sand,
    a bandit camp of striped awnings round a fire and a sand troll altar (desert); a harpy roost on a crag, a Grimtotem
    great totem, a quillback bramble den and a wolf den in red stone (red canyons).
  - **And more (five to a zone, the graveyard aside):** an Dark Iron gate cut into a basalt crag, stone dwarves guarding it
    (peaks; ironguard), and a dragon's clutch of eggs in embers (whelps, drakes); a dug-up treasure chest with its digger's skeleton (cove); a ruined barn (haunted; zombies) and a ring of black
    pillars round a spectral brazier (wraiths, ghosts); a night elf sentinel tower (Moonwood; sentinels, druids) and a
    satyrs' fel circle of toppled white stones (Felwood since 2026-12-16; satyrs and the Legion's demons); a centaur barrow ringed with standing stones and a raided
    caravan (plains; centaurs); a glowing crystal outcrop (cave; rockcallers) and a kobold candle camp (kobolds); a great
    mangrove on arching roots (swamp, shallows allowed; crocolisks, serpents, adders, frogs) and a bubbling ooze pit (oozes, mirefins); a leper
    gnome drilling rig with leaking green barrels (snowfields; gnomes) and a crown of ice spires (snowlings); a fallen
    troll idol's head (jungle; trolls); sandstone
    temple ruins (desert; sand trolls) and an oasis under palms (pricklings); a raptor nest under a red overhang (red
    canyons; raptors); a Westfall-style farmstead (plains, 2026-12-15; harvest golems): a timber-framed farmhouse under a
    red roof, a windmill, a fenced wheat patch, haystacks, a pumpkin cart and an empty scarecrow post. And the harvest golems keep to
    **the farmland** (2026-12-15, Steve: "its own chunk, that gracefully changes to the rest of the zone"): one big stretch
    of lowland per plains map, about 60 m round (never in the highlands, away from the flight point), the farmstead in
    it, every golem camp in it and no other camp (a camp there is always the golems'; one outside never). Its fields lie
    in plots, each one crop (bare dusty soil thinly sown: wheat, stubble, sprouts, a few pumpkins), with grassy tracks
    between them; the plots thin out toward its edge, and the edge frays cell by cell into the plains (and toward the
    highlands), so it fades in. Between the fields its own ground: a dry, dusty olive floor, short yellowed grass and
    stubble, the odd lone oak, hedge bush and haystack. Broken fences along some field edges; round bales, square bale
    stacks, barrels, crates and sacks about the fields and tracks. All flat, no collision; no other landmark stands in it.
  - The peaks also scatter obsidian spires and basalt columns as scenery, and the cove driftwood, seaweed and crab pots.
  - **Scenery sized like its WoW zone's** (2026-12-19, Steve: "Match every one of our zones to the equivalent wow zone in
    terms of environment"; zone by zone in `docs/environment.md`): trees in open ground and woods you walk through are
    grown by the zone's `TREE_GROW` (`src/engine/world.ts`, 1.3 to 2.8) and thinned to keep the same cover (about
    2.2 / grow² of them kept, so a wood is fewer, bigger trees); tall ones are drawn with their trunk stretched (`tall_`
    kinds, `lifted` in `src/ui/world.ts`) so the crown sits over the camera. Walls of trees you can't walk through are
    left as they were. Each zone's edge is ringed by crags of its own rock (`lm_crag_a/b/c`, tinted by `CRAG_ROCK`), not
    the pine mountains, and straight stretches of road get fences (and Duskwood's lanterns) by `ROADSIDE`.
    The swamp's thicket rims stay low (reeds, bushes, thin palms; willows only in a thicket's heart), so the Fen is
    open marsh as the Wetlands. Grass, flowers and low ferns are sized to the hero (about 1.65 m, short in the leg) as WoW's
    are to theirs: grass to his knee or shin, flowers about his ankle (`SIZE` 0.55 in `src/ui/cover.ts`, `LOW_FIT` in
    `src/engine/world.ts`). Ground cover is drawn only within 38 m; past that the ground's painted grass carries it
    (Steve: a high frame rate first, texture over geometry). The Reach's ground is khaki grass with patches of
    rust-red dirt, as the Barrens'.
  - **The WoW zone census's** (2026-12-16, Steve: "ensure all WoW landmarks outside of dungeons are considered"; the
    census doc lists every Classic zone's named places and what became of each): 45 more, each a set piece chunk of its
    zone's deck and a model of its own (`scripts/blender/lm_census.py`, `lm_census2.py`, `lm_census3.py`), camp mobs in
    brackets. **Elwynn Forest** (Elwynn and Westfall, Redridge and Loch Modan folded in): the Old Windmill (harvest
    golems), the Burnt Village (Defias outlaws), the Gnoll Camp, the Lakeside Keep with its bridge (gnolls) and its lake beside it, the Old
    Orchard (boars among the windfalls; `lm_orchard.py`, in the Old Dam's place, 2026-12-17), the Abbey (wolves, boars), the Mage's Tower (outlaws). **Feralas Wilds:** the Fallen Citadel and the Ogre
    Camp (ogres), the Twin Colossi (hippogryphs, treants), the Dream Gate (faerie dragons, treants). **Western Plaguelands:**
    the Scourge Ziggurat, the Plague Cauldron, the Fallen Gate, the Hero's Tomb, the Necropolis hanging overhead on chains
    over a ring of rock (the Scourge). **Stranglethorn Vale:** the Blood Arena (trolls), the Hunters' Camp (tigers, panthers,
    gorillas). **Duskwood:** the Dark Keep (worgen), the Dark Spire (skeletons). **Ashenvale:** the Starfallen Ruins
    (apparitions), the Great Glaive (moonkin), the Moon Tree with its stair (dryads, druids). **Tanaris:** the
    Scarab Gate (silithids), the Hourglass Cave (scorpids, air elementals). **The Barrens:** the Watch Post (centaurs).
    **Un'Goro Crater:** the Hot Springs (gorillas, pterrordaxes, baskers), the Fungal Rock (the giant mushrooms). **Swamp of Sorrows**
    (Wetlands folded in): the Burnt Inn (crocolisks, serpents), the Dragon's Cave (red whelps, drakes). **Winterspring:** the Mountain Gate (leper
    gnomes), the Snowbound Ruins (Alterac's; bears, yetis), the Frozen Lake (yetis). **Burning Steppes:** the Slag Pit (dwarves,
    fire elementals), the Black Crag behind a lava moat with its chain bridge (dwarves), the Ash Pillar (fire elementals).
    **Azshara:** the Drowned Ruins (a shore chunk; naga), the Lighthouse (crabs, snapjaws), the Shark's Maw
    (makrura, crabs). **Felwood:** the Shadow Hold (the Shadow Council). **Greycrag Fells:** the Violet Dome (the Syndicate's
    footpads and mystics). **Skyspire Canyons:** the Dig Site (troggs), the Great Lift (wind serpents,
    basilisks), the Salt Flats Track (basilisks, kodos).
    WoW's best-known sights stand in their own zones: Lordaeron's ruined keep (Tirisfal), Thunder Bluff's mesa
    (Mulgore), Orgrimmar's gate (Durotar), the Dark Portal (the Blasted Land), the Stonewrought Dam (Loch Modan),
    the Thandol Span (Arathy), the Greymane Wall (Silverpine), Darnassus's gate (Teldrassil), Gnomeregan's door (Dun
    Morrogh) and Zul'Gurub's gate (Stranglethorne).
    So do the rest of the zones' named sights (`SIGHTS` in `landmarks.ts`): the Barricades (Tirisfal, the Western Plagueland),
    the Broken Wall (Arathy), the Orc Holds, the Airship Tower (Stranglethorne), the Black Hold (the Burning Steppe), the Sea
    Forts (the Barrens, Durotar), the Sacked Keep, the Haunted Manors, the Island Keeps, the Mages' Hamlet, the Scarlet Abbey,
    the Moon Bridge, the Elven Lodge, the Cursed Tower, the Fallen Monument, the Tauren Camps, the Hunter's Huts, the Stone
    Watchers, the Water Wells, the Thorn Maws (Razorfen's two), the Wailing Cave, the Earthen Gate and the Dwarven Kings.
    Smaller places have one of seven pieces several zones share: a Moonlit Pool, a Waterfall, an Old
    Homestead, a Tunnel Gate, a Mountain Cabin, a Troll Ruin or an Overlook. No named place outdoors is empty; a lake's
    landmark stands on its shore.
  - **The landmark fit review** (2026-12-17, Steve: "a review of other landmarks that need repositioning or swapping";
    every landmark's own mobs checked against the camps of its zone): the Feralas's Farmstead went (its orcs left Feralas,
    and Elwynn Forest has one); the Logging Camp moved from the red canyons to **Stranglethorn Vale** with the goblin crews and
    their shredders (Stranglethorn's Venture Co.), in the Jungle Huts' place (their tribesmen camp nowhere); the canyons' Oil
    Derrick went with the goblins. The **Swamp of Sorrows**'s Wasp Hive gave way to **the Orc War Camp** (the Wetlands'
    Dragonmaw: three hide tents and a war banner with a black claw inside a crescent of sharpened stakes, a fire ring, red
    dragon eggs in a straw nest under a chained post; orcs, doomcallers, red whelps and drakes), and **Winterspring**'s
    Longhouse to **the Frostfur Den** (Winterspring's Winterfall: a great hollow pine stump capped and drifted with snow, a
    white pelt over its mouth, a frost-painted totem with a bear's skull, a snowy lean-to; furbolgs); models
    `scripts/blender/lm_review.py`. Landmarks whose people camp nowhere now gather others of their zone: the Ruined Chapel
    (the Forsaken), the Witch's Hut (banshees, plaguebrewers), the Wraith Stones (banshees, bats), the Shipwreck, the
    Smugglers' Lookout and the Buried Hoard (the Bloodsail pirates, crabs), the Fallen Statue (the Dunemaul ogres), the Ice
    Spire (frostsabers, chimaeras).
  - **Vanilla flavours** (Steve, 2026-12-14): the desert is Silithus (an orange dust haze, golden sand, silithid hive
    spikes and arches in the walls and out on the sand; a hive mound, its arches bowed over it, kept by the Silithid's silithids, and
    a Twilight's Hammer camp of dark tents round a violet-glowing obelisk). The red canyons have
    a **second country** over about two fifths of their ground, in big soft patches (`Cave.alt`, `altCountry` in
    `world.ts`, its own hash of the seed): the canyons' **Desolace** (grey dust, the rocks and cliffs in a dead grey, bleached trees, bones, the kodo
    graveyard). A landmark marked `alt` stands in the second country, the zone's others out of it. (The plains' highlands, Arathi and the Hinterlands, became the Hinterland, 2026-12-16.) Feralas is Feralas:
    now and then deep in the wood an ancient giant tree (about 14 m, its canopy over the rest), and near the paths the
    odd Highborne ruin (a pale pointed arch among broken columns), under a deeper green haze.
- Mountains ring the world's edge (not the south, behind the camera) and the areas' outer walls, leaving gaps where
  the trails come through. They're solid where they're drawn (Steve 2026-12-18: "You shouldn't be able to run through
  the rocks at the edge of the map"): a body near a wild zone's edge is pushed out of its edge mountains: `edgeMountains` in `world.ts`. The forest is oaks, birches and pines (with the odd dead tree, mossy stump or fallen log) where
  you'd see them, and lighter pines deep in the woods, in open glades near the paths and camps (the odd tree within 3 m of them), thickening further off; trees and rocks block movement,
  bushes and grass don't.
- **Camps:** a camp wakes when you come within **50 m**, or **80 m** in the view from behind (off for now), which sees further (`CAMP.wake`; `State.wake`, set by the UI from the view) (its enemies are simply standing there, no
  rising in, so they're already there when you see them; the crypt's dead lie on the floor instead). While they wait they
  **pace about their spot**, as in WoW: a slow walk (1.1 m/s) to a point 2.5–7 m from home (so a walk crosses the camp), a pause of 2.5–7.5 s,
  and again (a boss waits still in his lair). They notice you
  within **7.5 m** (`CAMP.aggro`), and once one notices you (or is hit) the whole camp comes. **Who leaves you be is WoW's, place by place**
  (Steve 2026-12-30: "size, and temper"): each mob goes by the creature it stands for there (Elwynn Forest's boars graze, the Blasted Lands' charge; Feralas's and
  Azshara's giants come for you; every trogg does, Dun Morogh's Rockjaws too, neutral in WoW: Steve 2027-01-02), some by your side (Grizzly Hills' orcs leave the Horde be), and rare elites and villains each by their own name (`leavesBe` and `mild`,
  `src/engine/temper.ts`; the lists `temperList.ts`, made from WoW's tables by `scripts/temper/temper.py`; a kind they don't name goes by `PASSIVE`, `src/engine/tuning.ts`). Those never notice you (their name shows yellow on the target frame, as WoW's neutral mobs; a hostile one's name takes its level's colour, as the level does: white within 2 levels of you, green below, red above, grey far below): they leave you be until you hit one of their camp,
  then the whole camp comes; wolves, bulls and the rest come for you unprovoked (and bring any stags in with them). Run more than **22 m** from where you last
  hurt one of the camp (from its camp, if you never did) and they give up, walk home and heal: kite them as far as you
  like so long as you keep hitting them (Steve, 2026-12-17; `Enemy.fought`); so does anything still after you (a boss too, and whatever is on your pet)
  the moment you step inside a settlement's or your city's walls, and nothing out there takes you on while you're in
  (Steve, 2026-12-17: WoW's evade; `sheltered` in `src/engine/sim.ts`). An untouched camp goes back to sleep when you're **110 m** away. **Respawns
  are by time, not distance** (Steve, 2026-12-17): every mob killed comes back on its own spot **30 s** (±25%) after it
  fell (60 s before 2027-01-02; Steve: "reduce respawn time of mobs"), wherever you are, but never within **20 m** of you while something's still fighting you: then 4 to 8 s after (`CAMP.clear`, `.breath`); in sight it rises out of the ground there (its body gone, loot and all), out of sight the camp
  simply has it again for when you come. Walking off and back no longer refills a camp. (A rare elite, if the camp gets a
  new one, is decided as the whole camp is cleared.)
- **Mob areas, no packs** (Steve, 2026-12-16: as in WoW, mobs don't walk in packs but alone, each kind in an area of its
  own, about ten of them, so a gathering quest is done in one place without travelling; `spreadCamps` in `world.ts`,
  `SPREAD` in `tuning.ts`). In every wild zone each of its map's pockets is one **mob area** of one kind. Those camps are only the spots it's spread round: **10**
  lone wanderers (fewer where there's no room, as in the cove's shallows), **more where a quest is done there** (Steve
  2026-12-18: "ensure there's enough mobs for a quest in 1 area": each kill quest's best area is topped up with its mobs
  to **1.25 ×** its kills on average, need ÷ chance, `SPREAD.quest`, so clearing it once nearly always does it; 8 wolf
  pelts at 50% → 20 wolves in Wolfholt Wood; the extras spread a little wider; only the murlocs, kept to the water's
  edge, may fall short of the spare), each **a camp of its own** (one mob), at least
  **18 m** apart where there's room (no closer than 12.6; a quest's extras no closer than 9), within **30 m** of the area's
  spots (Steve 2026-12-18: "Mobs are too close together... I'm constantly pulling the next caster until I've cleared out a
  whole camp in 1 pull"), pacing no more than **4 m** from their spot, on open ground in the same
  country as its spot (shallows or dry ground, highlands or lowland, farmland or not), never within **1.5 m** of a road
  as drawn (each road cell a disc 0.85 × the cell round its middle; `ROAD` in `tuning.ts`), a landmark's
  footing or the settlement, nor within 18 m of the lair. The area's mix is kept (casters and leaders
  among the rest: every kind of its group shows up at least once). A lone one paces further about its spot (up to **9 m**),
  but never to a spot, or along a line, within **1.5 m** of a road (Steve, 2026-12-17: the paths are the player's); only one
  chasing you, or going home after, crosses a road.
  Pull one and only it comes, unless another of its area has wandered within **5 m** of it (WoW's social pull: that one
  comes too, and any within 5 m of it). Each comes back by itself 45 s after it falls, once you're 52 m off. A lone one
  drops a green **0.3 ×** as often as a camp did; the cheer (and the achievement's
  camp cleared) is for clearing a whole area. Lone wanderers get no tents or campfire.
- **Zones with room made** (Steve 2027-01-02, of the troggs in the south of Loch Modan: "it's very hard not to aggro too many"; `ROOMY` in `tuning.ts`: Loch Modan so far). That spacing was for mobs alone; folk now
  stand in twos and threes, and a quest's extras and a crowded-out area's stood 9 m apart. There, no pack is within **18 m** of another of any kind (24 where there's room) or of a named villain's spot, a quest's extras
  are counted in mobs rather than packs, and patrols keep 12 m from others' spots. In Stonesplinter Valley: 20 packs where there were 43, and a fight brings its own pack, where it had brought up to seven mobs.
- **Patrols** (Steve 2026-12-27: "Have mobs patrol like in wow"; `src/engine/patrols.ts`, `PATROL` in `tuning.ts`). Most mobs keep about
  their spot; some walk a beat: **30%** of folk out in the zones, **15%** of beasts that live alone, **30%** of a dungeon's or raid's packs, and
  every rare elite with room for one. (About one camp in six of a zone, one in four of a dungeon, once those with no room are left out.) A beat is up to **48 m** end to end (**36 m** in a
  dungeon, never under 16), bending as the ground does; they stroll it (**1.1 m/s**, as they pace about their spot; the short-legged, gnomes, dwarves, goblins and the like, **0.6**: `strollOf`;
  you run 6.2), at a walk, never a jog (Steve 2026-12-28), two abreast,
  stand **3 s** at each end and come back. Set upon, or coming upon you, the whole patrol fights; given up on you, they go back to
  where they left off and walk on. Killed, they come back at their own spot. The quest arrow follows them; the map marks their spot.
  A beat keeps **7.5 m** from other mobs' spots, 18 m from a boss, 24 m from a dungeon's way in, 10 m from a settlement, and off the
  roads. Those that never patrol: the wild things that leave you be, bosses, a town's garrison, the dead lying in the ground, and a new character's first pack.
- **Settling down** (Steve 2026-12-27; `RESTS` in `tuning.ts`). Left alone, wolves, big cats, hyenas, foxes, deer and the folk who keep camps now and then (about one stop in six) stay where they are
  for **16 to 42 s** rather than pacing on: the beasts lie down, the folk sit, by the fire if there is one. They notice you as far off as ever. Everything else mobs do when idle is only for show (`src/ui/habits.ts`).

## The biomes' zones: the cave, the crypt, the swamp, the desert, the snowfields, the dragon peaks, the haunted woods, the wild plains, the jungle, the pirate cove, the red canyons, Moonwood and the Plaguelands
- **These are the looks** the zones and dungeons share (`docs/zone-maps.md` says which has which). What's said below of where
  each kind of mob or landmark lives is from when each look was one zone (before 2026-12-23): the maps decide now.
- **Only WoW's own mobs, and only where WoW has them** (Steve 2026-12-28, of the Skeletal Archer: "Also remind me if there's anything else made up as we will likely remove any of that too"): a zone's camps hold only
  the kinds in its list, `scripts/wow-maps/zonekinds.txt`, each with the WoW creature it stands for there (`zoneKinds.test.ts`); a dungeon's are its `kinds`. The old invented mobs (mushnubs, snowlings, thornhulks, pirates' tentacles, the Chieftain and the other
  bosses by look) are gone, with their models and quests. **Moonglade** has no fighting mobs in WoW: ours has Omen and his Minions alone.
- Each is a zone of its own: the whole 7 × 6 grid one walled-in box of its **open ground** (Steve, 2026-12-14: no more
  rooms and tunnels anywhere, so every zone has room for landmarks), inside a wavy rim 1–3 cells deep. Each has its own
  things standing in it to walk round, laid as random walks over the cells (none within 20 m of the flight point; a way
  through is two cells wide at least, and whatever they'd cut off is filled in too; their hearts packed so they read as
  masses): the cave's **rock masses** (caverns between), the swamp's and jungle's **thickets**, the snowfields' **pine
  stands and outcrops**, Moonwood's groves and the red canyons' mesas. The crypt's zone is **the graveyard** instead (below).
- **Camps**: two in each chunk, at least 16 m apart, none within 26 m of the flight point. They grow
  harder with the walk from the flight point: four tiers over the walk to the furthest camp. **The boss's lair** is the
  chunk the longest walk from it.
- **Each mob kind keeps to one zone** (Steve, 2026-12-14: little or no overlap), unless it would be odd missing from
  more than one: wolves roam Feralas (grey timber wolves) and the red canyons (light brown canyon wolves); the trolls are three tribes (Vilebranch, Sandfury, Bloodscalp).
- The light and haze are the zone's own throughout.
- (What follows of mouths and trails describes the areas as they were, walked into from the forest, before they became
  zones; the dressing of their ground, walls and mobs still holds.)
- The mouths: the **cave**'s is an opening between heaps of rock, torches either side, the passage beyond fading into
  the dark. The **crypt**'s is an open gateway (gateposts either side, nothing across it; kept low when it's on the crypt's south side, facing the camera) in a stretch of stone wall with green-burning torches, its
  entrance in a **graveyard** (graves, gravestones, a broken fence, dead trees, lantern posts, about 12 m across, with a
  mausoleum). The **swamp**'s is the trail running into the reeds between two lantern posts. The **desert**'s is sand
  running out over the forest floor between boulders and cacti, with a brazier either side. The **snowfields**' is snow
  drifting out over the forest floor between snowy rocks and pines, with a torch either side.
- **The snowfields**: open snow, pine stands and snowy outcrops, under a cold, pale light and a blue-grey haze, walled by snowbound pines, birches and
  snowy rocks (low rocks and bushes on the side facing the camera, rocks and smaller trees at the sides, tall pines and
  big rocks to the north), with the odd snowy bush, rock, stump, fallen log or dead tree, the raiders' crates, barrels,
  chests and weapon stands, and torches. Rimehorn Yetis in twos and threes (2026-12-14, a lone one at first) and leper gnome gangs (spanner-
  swinging scrappers, then radguards in rad suits and a sparkwright or two, as outside a fallen gnome city in Classic),
  and Highland Grizzlies in pairs and threes (2026-12-14), as the bears of Dun Morogh, Alterac and Winterspring.
- **The desert**: open sand under a hard sun and a pale dusty haze, walled by sandstone boulders and cacti (low rocks
  and dry grass on the side facing the camera, tall cacti and big boulders to the north), with dry grass, small cacti,
  bleached bones and pebbles, the bandits' crates, barrels and weapon stands, and braziers. Vulture flocks hovering over the sand (a Roc or two among them from the third tier on), bandits, pricklings, thornhulks and, from the second tier on, Sandfury troll war parties (its raptors moved to the red canyons) (headhunters with a hexer or two), and Sandsting Scorpids in twos, threes and fours (2026-12-14), as the scorpids of Tanaris, Durotar and Silithus; Dustwhirl air elementals (Silithus's dust stormers) in twos and threes from the second tier on; and the **Silithid** silithids (2026-12-14), as the hives of Silithus, Tanaris and Un'Goro: swarms of burrowers with stingers hovering over them, an ambusher leading the bigger ones from the second tier on. **The swamp**: open mud and water among thickets of willows and palms, walled by jungle (low
  berry bushes and reeds on the side facing the camera, bamboo and bushes at the sides, palms and tall bamboo to the
  north), with shallow pools of murky water you can wade through (about half the open ground; never by the flight point or round a camp), reeds round
  the water, grass, flowers, vines and mushrooms on the mud, now and then a cauldron or pots, and glowing toadstools; a dim green haze under a dull sky.
  Frogs, wasps, snakes, Bog Oozes in twos and threes in every tier (their Tar Oozes moved to Un'Goro Crater, 2026-12-16), mirefin shoals and murloc shoals (shorerunners with fishing spears, tideseers among the later ones), and Mirejaw Crocolisks in twos and threes in every tier (2026-12-14), and Bogscale Adders in twos and threes with a hooded Emperor Cobra among them in every tier (2026-12-14), as the crocolisks of the Wetlands, Stranglethorn and Dustwallow, lurking by the mangroves and the mire pit.
- **The dragon peaks** (open ground): dark ash under a smoky red haze, walled by dark crags; **pools of lava** out on
  the open ground (glowing, a few cells each, never by a way in; you can't walk on them, and nothing they'd cut off is
  left open), bones and charred trees. Dragon whelps (spitting fire from range), drakes, drakonid broodguards (further in, with the drakes, flamecallers among them casting fireballs from range) and fire elementals (Ember Elementals, and Magma Behemoths further in; its harpies moved to the red canyons). Its ways in:
  ash running out between crags and bones, a torch either side.
- **The haunted woods** (Duskwood and Silverpine; open ground): dead leaf litter under a violet dusk, walled by dead trees and autumn pines, with
  graves, gravestones, pumpkins, candles, a witch's cauldron, and lantern posts glowing violet along its edge. Skeleton
  bands (rattlers, mages and warriors; shared with the Plaguelands), the deathless (the free risen dead: wardens
  with cleavers and hooded deathstalkers with two daggers in bands of three or more, plaguebrewers throwing plague among
  the later ones), worg packs (Shadowmaw Worgs) and Nightbane worgen bands (rippers, a nightcaller or two among the later
  ones); its ghosts, wraiths and hedge witches wait to be rebuilt. (The Scourge moved to the Plaguelands, 2026-12-15.) Its ways in: between dead
  trees and gravestones, a lantern post either side. Its landmarks: the ruined chapel, the deathless' plague camp, the
  witch's hut, and since the crypt was folded in, **the graveyard** (the mausoleum inside an iron railing, its gate
  toward its camp with a green lamp either side, rows of headstones over their mounds, dark yews at its corners), the
  bone pit and the ritual circle.
- **Elwynn Forest** (code name `plains`, the starting zone, Elwynn Forest and Westfall; Steve, 2026-12-15: the wild
  plains split in two): bright grass under a high sun, copses of oaks and birches, boulders, flowers and grass. Sounders
  of ridgeback boars and timber wolf packs in the meadows; Defias outlaw gangs (cutthroats, firebrands among the later
  ones) at their **lumber mill** (both moved here from Feralas); gnoll packs (scavengers, then spirithowlers and maulers;
  shared with Feralas); kobold diggers by **the mine head** and at their **kobold camp** (rockcallers among the later ones; the cave's, by way of Feralas);
  rogue harvest golems (Haybound Threshers, a Scarewatch or two among the later ones) only in the farmland round **the
  farmstead**. (Its highlands went to the Hinterland, 2026-12-16.) A new character's first quests are here. Its boss is a stand-in (`BOSSES.plains`, no boss
  quest) until one is built. No lights at its ways in: open country.
- **The Barrens** (code name `barrens`, The Barrens; Steve, 2026-12-15: the savanna half of the old wild
  plains): flat yellow-tan savanna under a high hot sun and a pale golden haze, flat-topped acacias in stands, thorn
  scrub, tan boulders and bluffs (`bn_rock_*`), tall straw-gold grass. Centaur war bands (two at first, up to four
  further out, windseers and ironhoofs among the later ones) round **the oasis** (moved from the desert) and their camp;
  Sunhide lion prides; Stormback Thunder Lizards in twos and threes; flocks of tallgrass striders; Barrens Kodo herds
  (shared with the red canyons); quillback war bands at **the bramble den** and raptor packs at **the raptor nest** (both
  moved from the red canyons); Snickerfang Hyena packs (three, then four or five). Landmarks: the oasis, centaur camp,
  great bones, waterhole, wrecked caravan, barrow, bramble den and raptor nest. Its boss is Old Thunderhoof (not offered
  till rebuilt).
- **The pirate cove** (open ground; Quaternius's Pirate Kit): pale sand under a bright tropical sun and a pale sea haze.
  **The sea** runs all along its south and west edges (Steve, 2026-12-17: Booty Bay's cape; the north before), wherever
  its map has it (a zone's `sea` sides are open water): the sea runs on past them to the
  zone's edge and the open sea is drawn on to the horizon beyond (no mountains out on it); inlets and lagoons reach in
  from the chunks: you can't walk on it. The landing stands back from the beach, by the road east. The sand along the water is **the shallows** (walkable, a pale turquoise), where the naga and the Brinecrest water elementals keep. Saltshell Crawlers (crabs) scuttle on the sand in twos and threes in every tier (2026-12-14), as the crawlers of Westfall, Darkshore and Durotar, and by the jetties. Shoalback Snapjaws (2026-12-14) lie up on the sand in twos and threes, as the snapjaws of Classic's coasts. Reefclaw makrura (2026-12-14), the lobster-men, clack about the sand in every tier, two to four together: pinchers, and a heavy shellback among the later ones, as the makrura of Classic's Durotar coast, Desolace and Azshara.
  Walled by palms, rocks and sea cliffs (low rocks and palms on the side facing the camera, palms and rocks at the
  sides, tall palms and cliffs to the north), with big bones and skull heaps to walk round, and barrels, chests,
  buckets, bombs, cannonballs, anchors and skulls on the sand. Up to five
  **jetties** run out over the sea, a ship moored off the first and boats drawn up by the others; and the captain's
  hoard (a chest of gold, a bag and coins) stands in his lair. The **naga's**
  camps are moved out to the nearest shallows (14 m from any other camp, 26 m from the flight point), where they stand guard.
- **The red canyons** (`canyons` in the code, `savanna` till 2026-12-15; open ground; after WoW's Stonetalon Mountains and the Barrens' rocky
  edges; the rugged one of the two, the wild plains the grassy one): red-brown dirt under a hot, low sun and a dusty
  red haze. **Mesas, ridges and crags** of red sandstone stand all over it (`sv_*` scenery: the KayKit rocks and the Pirate
  Kit's sea cliffs, simplified by `scripts/canyon-cliffs.mjs`, drawn in the canyons' reds), broad and narrow, with **canyons** winding between them, a little thinner by the flight point in
  the south (no rock within 20 m of it; a canyon is two cells wide at least, and whatever the rock would cut off is rock
  too; rock heaped behind each face so a mesa reads as a mass). Walled by the same rock (low on the side facing the
  camera, middling at the sides, tall crags to the north) and red mountains beyond. Little grows: the odd thorny dead
  tree or lone flat-topped acacia, dry tufts, pebbles and bleached bones. **Canyon wolf** packs (light brown, as the Barrens' prairie wolves; Steve, 2026-12-14) (its raptor packs and quillback war bands went
  to the Barrens, 2026-12-15), **Barrens Kodo** herds of two to four (2026-12-14, as the kodos of the Barrens and Desolace; they leave you be until one is hit, and keep the kodo graveyard; each of a herd in a different coat, 2026-12-20: brown, sandy ochre, slate teal, pale seafoam, violet-grey or umber, as WoW's kodo skins), **Crystalback Basilisks** in twos to fours (2026-12-14, as the basilisks of the Badlands, Blasted Lands and Desolace), **Cliffwing Chimaeras** on the wing (2026-12-14, one at first, then twos and threes, as Stonetalon's), **Rimrock Giants** (2026-12-14, mountain giants as Classic's (grey stone, yellow-green moss): elites, always alone and passive), **Cliffwing Chimaeras** on the wing (2026-12-14, one at first, then twos and threes, as Stonetalon's), **wind serpents** in twos and threes (2026-12-14: Windfang Serpents, an Elder Cloud Serpent breathing lightning among the later ones, as the cloud serpents of Thousand Needles and Stonetalon) and **harpy flocks** (raiders
  with a stormcaller or two among them, more and bigger further in). Its boss is **the Storm Matriarch**, the harpies'
  queen (for now the stormcaller drawn 3.9 m tall), hurling lightning, two harpy raiders rising with her.
- **Moonwood** (`moonwood`; open ground; Steve, 2026-12-14: a zone of its own for the night elves, after WoW's
  Ashenvale and Darkshore): forever night under a big moon, a blue-violet haze and silver moonlight over blue-green
  grass. **Groves** of great trees in violet and teal leaf (oaks, willows, pines: `mw_*` scenery, the Ultimate Nature
  trees recoloured by the view) stand all through it, glades and paths winding between them (none within 20 m of the
  flight point; whatever a grove would cut off is grove too); pale-glowing mushrooms and flowers, and the white stone
  of old elven ruins (columns, carved pillars, broken walls). **Night elves**: Night Elf sentinel patrols, druid
  circles and war bands of both, more and bigger further in; and its **wildlife**, each kind in its own herd or pack:
  herds of **Duskhorn Stags** (rebuilt WoW-style, 2026-12-14: three at first, up to five further in) and foxes that leave you be until hit, and nests of **Thornleg Lurkers**, big spiky spiders (its wolves are Feralas' and the red canyons' now). **Furbolg dens**
  (2026-12-14): two ravagers at first, up to three and two totemcallers further in. **Grovewild dryad glades** (2026-12-14): two spearmaidens at first, a
  thornguard among them later, up to five with two thornguards further in. **Moonkin roosts** (2026-12-14):
  two thrashers at first, then a starcaller among them, up to three thrashers and two starcallers further in. Its boss is **the Night Warden**, the sentinels' captain
  (for now the sentinel drawn 3.8 m tall), two sentinels rising with her.
  (Its Duskplume hippogryphs and Glimmerwing faerie dragons moved to Feralas, 2026-12-15.) **Gloamfeather owls** (2026-12-14)
  in parliaments: two at first, three later, four and a pair further in (one snowy type since 2026-12-15).
  **Starfallen Apparitions** (2026-12-15) haunt it, hooded Highborne ghosts of light: two at first, up to five
  further in. Its Bleakheart satyrs and the demons parked here while they were built moved to Felwood
  (2026-12-16). Meant to hold the other Ashenvale folk later (nightsabers).
- **Felwood** (`felwood`, settlement Thornbough Glade; 2026-12-16, Steve's zone plan: after WoW's Felwood,
  with the Blasted Lands' infernals): a corrupted wood in a sickly jade haze, its own sickly trees (Steve, 2026-12-16:
  `lm_feltree_*` by `scripts/blender/lm_feltrees.py`: great pale trunks with thin withered crowns, dark twisted trees
  hung with rotten strands, blighted weepers trailing yellowing leaf, rust-brown trees thinning, dead snags with
  fel-green bracket fungus), black dead brush (`fw_*` scenery, recoloured by the view), dark rock, fel-green toadstools and flowers glowing, and
  **jadefire pools** (its chunks' `v` cells, drawn as the dragon peaks' lava in fel green; you can't walk in them). Its
  chunk deck (`src/engine/chunks/felwood.ts`, from `scripts/chunk-decks.py`): Thornbough Glade, the Jadefire Throne
  (the lair), five landmark pieces and five links (Twin Blights, the Withered Stands, the Rotwood, the Jadefire Pools,
  the Blighted Aisles). It holds only the Burning Legion and those who serve it, all moved from Moonwood: **Bleakheart
  satyrs** (ravagers, nightstalkers, hellcallers, the hellcallers with the **Bound Voidwalkers** and **Cackling Imps**
  they call up), **Shadowlash succubi**, **Spellmaw Felhounds**, **Felsworn Legionnaires**, **Shardfall Infernals**,
  **Duskmantle Dreadlords** with their felguards, the **Shadow Council** (our Shadow Council: warlocks and enforcers) and
  **Rotroot Flayers** (Felwood's corrupted bog beasts), each kind in its own chunk as everywhere. Its boss is **the
  Jadefire Lord**, the satyrs' lord (a Bleakheart Satyr drawn 3.8 m tall), raking both claws through a wide arc, two
  satyrs rising with him.
- **The Hinterlands** (`hinterlands`; Steve, 2026-12-16: a zone of its own after Classic's Hinterlands, with a touch of
  Arathi; its settlement Aerie Peak, after Aerie Peak): sunny open highlands under a cool blue-green haze, a fresh green
  floor, heather, bracken, harebells and daisies. Its chunk deck (`chunks/hinterlands.ts`, from `scripts/chunk-decks.py`):
  crags of grey rock packed with dark pines, pinewoods, open fells and moor, broken ridges, a gorge with a rope bridge,
  and its five landmarks: **the Aerie** (the gryphons' timber decks and nests built into the foot of a great pine-clad crag,
  a green and gold banner over them; the crag round it, `Cave.peak`, is drawn as high cliffs and grey pinnacles),
  the **Highland Keep**, the **Stone Circle** and the **Troll Terraces** (moved here from the plains' highlands, which
  went with them) and **the Troll Village** (thatched forest troll huts round a bonfire, skull posts at its way in). Its
  mobs, each area one kind: **Vilebranch forest trolls** (headhunters, axe throwers, and from the second tier on **Vilebranch
  Witch Doctors**, the jungle's witch doctor in the forest tribe's colours), **Wildcrest Gryphons**, **Highland
  Owlbeasts** and **Silvermane Wolves** (all three moved here from the plains' highlands). Its boss is **the Vilebranch
  Warlord** (a forest troll headhunter drawn 3.8 m tall), two headhunters rising with him.
- **The jungle** (open ground among dense thickets of palms, willows and bamboo): a mossy floor in a steamy green shade, walled by palms, bamboo,
  willows and bushes, with flowers, ferns, mushrooms, vines, skull totems and pots, and torches. Bloodscalp troll war bands (headhunters, axe throwers, witch doctors), Thornstripe tigers in pairs and threes (2026-12-14) and Mosscrest gorilla troops (2026-12-15: two or three, a Silverback leading the later ones). Its velociraptors, devilsaurs, pterrordaxes and Blackpitch Lurkers moved to Un'Goro Crater (2026-12-16), leaving the jungle Stranglethorn's.
- **Un'Goro Crater** (`crater`; open ground; 2026-12-16, Steve's zone plan: Un'Goro split from the jungle; settlement
  Pathfinder's Refuge): an open crater floor of ochre earth and moss under a bright hazy sky, tree ferns and palms in
  brakes, low ferns, red, gold, blue and green crystal clusters, steam vents, and black **tar pools** (the deck's
  shallow-water cells, drawn as glossy tar with a mud rim; nothing grows in them), walled by big red rocks. Laid out
  from its own chunk deck (`scripts/chunk-decks.py`, `src/engine/chunks/crater.ts`). Mobs: velociraptor packs, Amberwing
  Pterrordaxes, Tar Oozes, Blackpitch Lurkers, Ridgesail Baskers (sail-backed lizards, pairs and threes, 2026-12-17), fire elementals (cinder golems and golemlings, as on the peaks) round the
  Fire Plume, Mosscrest gorillas and silverbacks (shared with the jungle), and devilsaurs hunting with raptors.
  Landmarks: **the Fire Plume** (a black volcano 18 m across, a glowing lava mouth and lava runnels; fire elementals),
  **the Tar Pits** and **the Dinosaur Nest** (both moved from the jungle), and **the Crystal Pylon** (a stone obelisk
  crowned with a glowing crystal; pterrordaxes, raptors). Boss: **the Tyrant King** in the Tyrant's Hollow (quest
  bossCrater; two velociraptors rise with him).
- Walls are solid (they come from each place's grid) and kept low on the side facing the camera. Both are **well lit,
  like WoW's caves and dungeons** (bright coloured light, a tinted haze, not darkness): the cave warm amber, the crypt
  cool blue-green, with **torches** along the walls (warm flames in the cave, ghostly green in the crypt).
- **The cave** is the goblins' mine gone to the vermin: rock walls, ore, stone and old timber, lanterns on the walls, crates, barrels, chains and the odd anvil; rats (in swarms), Shadeweb Widows (big spiders), bat flocks (Gloomfang Bats; Pallid Nightwings among the later ones, and in pairs), spiked oozes and mushnubs (with a grown one now and then), kobold diggers in gangs of three to six (rockcallers among the later ones), Cragfist Elementals (living stone, in ones to threes further in), Gravelback trogg bands (skullbashers with clubs, geomancers hurling rocks among the later ones), among rock masses heaped up all over its floor (its goblin crews keep to Feralas now). **The crypt is gone as a zone** (Steve, 2026-12-14): it was made a graveyard, then folded into the haunted woods,
  two night-time undead zones being too alike; its dead (skeletons and ghoul packs) live there now and its graveyard is
  one of their landmarks. (Its code stays, unflown: `crypt` keeps its place in the zones' seed order so the others' and
  your city's seeds stay put; the Lich is the Plaguelands' boss now.) The forest keeps woodland things (ogres, gnolls, orcs, wolves).
- **The Plaguelands** (`plague`, Western Plaguelands; settlement Dawn's Vigil; Steve 2026-12-15: "quintessential
  WoW", after the Eastern and Western Plaguelands and Tirisfal's edge; open ground from its own chunk deck): daylight
  through a sickly yellow-green fog over grey-brown blight, stands of dead wood, the dead orchards' rows of bare fruit
  trees in sick yellow leaf, grey crags, broken fences and farm walls, graves and bones; ringed by grey crags. The
  Scourge, moved in from the haunted woods: the Rotting Dead, Gravegnaw ghoul packs, Mournveil banshee choirs,
  skeleton bands (shared with the haunted woods), Cult of the Damned necromancers among the dead they raised, Gutstitch
  abominations (Butchers with their zombies, a Spewer among the later ones), Stoneskin Gargoyle roosts, Gravespinner
  Fiend nests, Carrion Grub broods (a Devourer among the later ones), the plague's beasts (Blightfur Grizzlies,
  Plagued Swine, Runescar Plaguehounds) and the Mossrot trolls (risen Shamblers, living Cannibals hexing behind
  them). Landmarks: the plague camp (the Cult of the Damned's: necromancers, zombies or ghouls keep it), the bone pit
  and the ritual circle (all three from the haunted woods). Its boss is the Lich (the skeleton mage drawn 4.2 m) in The
  Lich's Barrow, with ghouls rising at his side. Music: the graveyard's for now.
- **The haunted woods' and the Plaguelands' risen dead lie in the ground** (skeletons as heaps of bones, zombies and ghouls where they fell; ghosts, witches and the deathless don't) until you come within **9.5 m** of one, then the whole
  camp gets up (**1.5 s**, up to 0.45 s apart) before fighting. Lying or getting up, they can't be hit.
- **A boss** waits in his lair on his own ground for his quest: the forest's in the ruins, each zone's in its far chunk.

## The camera
- **Behind** (the default, being tried): WoW's third person, 17 m behind him and 14 m up, swinging round behind the
  way he runs. To keep it from swaying: it follows his running (smoothed), not his facing (turning to an enemy never
  moves it); it waits until he's run more than about 25° off its line for 0.35 s, then turns till it's squarely behind
  him, easing in and out (a damped spring, at most about 63°/s); and a push on the stick keeps the direction it had
  when it started until you let go, so he runs straight while the camera comes round; the stick pushes relative to the view (up is the way the camera looks). **Top-down**: the original high
  view, always looking north. With the behind camera, scenery standing between it and him dithers away round the line
  to him, so he's never hidden. Settings → Gameplay switches between them (kept in the browser, `warrior-camera`); Settings → Gameplay → Zoom brings either closer
  or further out, 50–160%, more is closer (`laststand-zoom`; to 50% since 2026-12-31), as does pinching with two fingers anywhere off the buttons (not a finger already moving you; `PINCH`, `input.ts`): past 70% the haze and the scenery built go out with it, and at any zoom
  the rain, grass, shadows, birds and critters reach the screen's edge (`OUT`, `src/ui/gfx.ts`). Settings → View distance: Normal (1.5×: the haze from 72 to 150 m
  from the camera, scenery built round him to 102 m), Far (the default, 2×) or Farthest (2.5×), all times the original
  view (the haze from 48 to 100 m, scenery to 68 m): the haze, the scenery built round him, the townsfolk shown round
  a town and the camera's far plane all scale with it (`SIGHT` in `src/ui/world.ts`; `warrior-sight`; the
  grass stays within about 40 m). Mobs show from 90 m (camps wake there); those over 45 m from the camera animate every
  second frame, over 75 m every fourth, to keep the cost down. Settings → Graphics → Frame rate shows frames a second and the adaptive resolution top middle (`warrior-fps`).

- **His frame** (beside and under him, on the left, 112 px wide and inset from the edge, as WoW's player frame: his portrait, with his name, health and rage stacked under it; his target's frame mirrored on the right, both aligned at the top). His portrait: his head as he's dressed (live: idling, blinking, now and then rolling his neck), the level on the frame's lower left, a red dot
  on its upper right when there's an upgrade in the inventory or a piece of gear has gone on by itself (picked up into
  an empty slot; that slot wears a red dot too on the Character screen); leaving the Character screen clears them; tap
  it for the Character screen (the game waits).
- **The quest log** (right side, under the mini map; pause and mute top left): each taken quest's name over how it's going ("Wolf pelts: 5/10",
  "Goblins slain: 4/8", "Chieftain slain: 0/1"; "Complete" in green once done). Tap one for its card. As a count goes up its
  number pops: the old one swells to twice its size, glowing gold, turns to the new one at its biggest and shrinks back over a
  second (the last one shows its full count popping before the line reads Complete). Every kill that counts (a slay quest's
  as well as a collect quest's item, as it's looted) floats up in quest yellow from the mob ("Goblin ear 3/12", "Bat slain 5/12").
- **The target frame** (on the right, mirrored: its portrait, then name and health under it, the health draining toward the right): what you've targeted, its portrait (live,
  framed on its head), its level coloured by how it compares with yours (?? for a skull), its name and its health (with
  numbers). A boss's and his escort's portrait has a gold, winged frame, as WoW's elites. One you need to defeat for a quest (the same mobs as have the quest-yellow sword by their health bar) has that sword over its portrait's top left, overlapping the frame a little. Its debuffs (Rend, Sunder Armor, Serpent Sting, Hunter's Mark) show as icons under its health, as over its health bar; his own frame has a row for his (none yet).
- **The quest's objectives** (the camps with the taken quests' mobs, not yet cleared; a boss's lair; the boss once he's
  up; a giver with a quest done, their **?**; with nothing taken, the givers' **!**) are
  marked on the mini map (the three nearest; if none is in view, the nearest right at its edge with a gold pointer out to the rim, the way to go) and the full map (all) with the gold sword the quest's mobs have by
  their health bars. The givers always show on them as **one mark** (they stand close together), big and chunky: a gold ? if a quest's done,
  else a gold ! if there's one you can take, else a grey ? (taken, not yet done). Over their heads the marks are big and
  chunky too, bobbing gently. With any of the zone's quests to hand in, its **bounty board** has the gold **?** on both maps, as over the board itself
  (Steve 2026-12-28); past the mini map's window it sits at its edge with a gold pointer out to the rim, whatever else is marked.
- **The mini map** (top-right corner, round): north up, an N on its rim, the warrior a white arrow in the middle pointing his way, 126 m
  each way. Tap it for **the zone map**, the whole zone north up with him on it, titled with its name and level (the game waits; × closes): the forest's paths and clearings, the rock ridges, the town and the areas (their open ground lighter, the
  swamp's water blue).

## Combat
WoW-style, protection warrior: **auto attack** plus instant abilities with their own cooldowns. Nothing is timed: no
block button, no parry window.
- **What a fight costs** (Steve 2026-12-27: "I never fear for my health"; `FIELD` in `tuning.ts`): out in the zones an ordinary mob's blows and
  shots land **2.5×** as hard as the Hit column below works out to (1.25× at level 1, easing up to it by level 10; a kind that hits for over 16, less so;
  a Druid in Bear Form takes 55% of that), so one takes about 12% of your health, up to a fifth or so in cloth. A rare elite's or a named villain's land as hard as the rest's.
  Bosses and their helpers and blows on your pet are as they were; a dungeon's or raid's mobs hit harder still (`DEEP`: Pace and packs, below). A kill gives back **3%** of your health in a zone, **8%** in a dungeon or raid (`ARPG.heal`).
- **Auto attack** has no button: it starts by itself when an enemy fighting you comes within reach, when one attacks
  you (even an archer), or when you use an ability; a ring marks your target. You swing on the weapon's timer **while
  the target is in reach**; you never walk to it yourself. When it dies, auto attack turns to the nearest enemy
  fighting you (within 4.5 m), or stops. A red arrow bobs slowly over your target, and a thin red line outlines it (Steve 2026-12-23). **Tap an enemy** to make it your target (auto attack turns on at it). A red
  glow breathes round the screen's edge while it's on (in any fight, on or not, it's deeper, wider and quicker below half health, and
  below a fifth a wall of dark red beating like a heart, heard with each beat, no buzz; each blow's flash stronger too: `DANGER`, Steve 2027-01-02), and a small disc with his weapon pulses on his portrait's lower
  right (as WoW's Attack button flashing).
- **Pressed too soon** (as WoW's red errors at the top): "Not enough rage"
  (energy, mana, focus), "Target too close." (Charge), "Out of range." or "You have no target." (not for the big
  button, whose double tap is auto-run's); nothing for a move still cooling, its button shows it (Steve 2026-12-27). **New players' hints** (Steve, 2026-12-24, after Diablo Immortal's; `src/ui/hints.ts`, `HINT` in
  `tuning.ts`): one line over the frames naming the next thing to do, only once it's gone undone 4 s (1 s in a fight),
  never pausing, always in the same place, gone when it's done, and whatever it names lit gold and pulsing: move (with a **ghost stick** over the big button, till he moves),
  tap the board to take quests, follow the gold arrow, press the big button when it lights
  up (ringed in gold), the Hearthstone back to town with a quest done (ringed), hand in at the board, the Hearthstone home with a first skill to learn (ringed), tap the
  trainer's building, tap your bag when something in it is better than what you wear, and as a ghost
  follow the arrow to your body. The board's and trainer's hints lead you there by the gold arrow first and only
  say "tap" once you're near enough for a tap to work. **Every new character**, however many came before, is shown how to move 2 s after they enter the world ("Drag Primary button to move", and under it "Enable Left hand mode in Settings"), unless they've moved by then, and gone at their first step; then, 4 s
  after that, or once they've left the settlement or reached the board, sent to the board ("Check the bounty board", the gold arrow pointing to it), till they open it; until then that settlement's flight master is off and his wing hidden, on the minimap too; by the board the big button is ringed in gold: "Press Primary button to use
  the board". With its first quests taken it's told to "Check your map for quests", the minimap pulsing gold, till the map's
  opened or a quest is under way (a mob slain that one asks for is enough). Its first quest done, out of the settlement: "Quest complete! Use your Hearthstone to return to town", the Hearthstone ringed in gold; back in it, "Hand in
  at the bounty board", the gold arrow to the board (Steve 2026-12-26).
  The first time a new character (below level 10) presses the big button while it cools: "Charge has a cooldown"; the first time any move is pressed without the
  resource for it: "Not enough Rage. Use Charge to generate" (the names and the resource their own), each for 4 s, the big button lit, in place of the red error (Steve 2026-12-26).
  The first time one runs the same way for 5 s (give or take 30°) out of a fight: "Double tap Primary button to auto run", for 4 s or till they do, the big button lit; never to one
  who has already used auto-run, and a hint already up is left 4 s first (Steve 2026-12-27).
  What's been done counts for every character on the
  device; one already at level 10 when hints came in is past them all. Settings → Gameplay → **Helper tips** off hides them;
  on again, each is shown afresh.
- **Movement** (Settings → Gameplay → Movement, `questfall-joystick`): **Drag** (a phone's default), **Joystick** (the
  tablet's fixed joystick, a tablet's default; smaller on a phone, `PAD_PHONE` in `layout.ts`, the bag, Hearthstone and
  Auto-run in its arc) or **Arrows** (Steve 2026-12-19, WoW's WASD): four arrow keys in an inverted T bottom left
  (`ARROW_KEYS` in `layout.ts`), the Hearthstone and Auto-run in its top corners, the bag over the Hearthstone. ↑ runs
  the way he faces, ↓ backs off at 65% of his run (his run played backwards), ← and → turn him at 180°/s, standing or
  running, mid-swing too (`ARROWS` in `tuning.ts`; a thumb slid from ↑ into a top corner holds ↑ and that turn). The
  camera stays squarely behind him while they're held. A drag anywhere else turns the camera round him (left and right,
  and up and down) without turning him, as holding WoW's left mouse button, and it stays where it's left till an arrow is
  pressed; a tap still targets or talks. Dragging the big button still runs the stick's way; ← → steer auto-run. The
  keyboard's WASD and arrow keys work the same way then.
- **Moving** (Steve 2026-12-19, snappier): he runs at 6.2 m/s, full speed in about 0.07 s, stops in about 0.06 s and
  turns about in 0.1 s. Swings, instant abilities and Thunder Clap **never root him**, as WoW: pushing the stick, he
  runs on (facing the way he goes) while they play out on his upper body, his legs running; stood still, he turns to
  his target to swing. Only Charge and the moment after it stop him.
- **Next and previous target** (two bare chevrons either side of the screen's middle, over his head; Tab and
  Shift+Tab on a keyboard): as a tap on the next enemy round you clockwise (to the right on screen), or the previous one. They go
  round every enemy you could keep as a target (14 m, the ranged classes' 20 m) but only those fighting you while any
  are, ordered by bearing from you, not distance, so the order holds as you turn; each once, then back to the first.
  With no target, either takes the nearest. Shown only while there's someone other than your target to go to.
- **Tapping an enemy**, or its nameplate, makes it your target and turns auto attack on at it (Steve 2026-12-31). Its whole body counts, feet to
  head, and 40 px round it (`TAP`). Too far off to fight (past 14 m, the ranged classes' 20 m) it's only looked at, its frame shown, if you're not
  attacking anything, till it's 32 m off (`LOOK_RANGE`); in a fight it says "Out of range." In a fight an enemy comes before a body or chest beside it.
- **Swiping left or right** in a fight, anywhere off the buttons, is the previous or next target button (`SWIPE`): one a swipe. On a tablet, where a
  drag anywhere also moves you, it's a quick flick; a longer drag still moves. On auto-run a swipe steers, as ever.
- Every auto attack (swings, Auto Shots, wand bolts) does **1.29×** what's worked out below (`AUTOS` in `tuning.ts`): what the fury, a ring they filled for three
  blows at triple, used to add, spread over all of them when it went (Steve 2026-12-28).
- **Auto attack by style** (sword; damage at level 1, before level power and gear):

| Style | Swing | Damage | Damage a second |
|---|---|---|---|
| With a shield | 1.8 s | 43 | 24 |
| With a two-hander | 2.8 s | 67 | 24, and a second enemy in reach takes half |
| Dual wielding | 1.8 s | 29 main hand, 14.5 off hand | 24 |

- Reach **1.7 m**; a swing's blow lands 0.16 s in.
- **The global cooldown** is WoW's, everywhere but Diablo mode (Steve 2026-12-30, after a trial): 1.5 s between moves, 1 s for the Rogue and Cat Form (`GCD`), interrupts outside it, a press made meanwhile kept, shown by a faint sweep on every button,
- **Diablo mode** (Steve 2026-12-30; Settings → Gameplay, off till switched on; `DIABLO`, `blowGround` in `tuning.ts`, `setDiablo` in `sim.ts`, `diablo.test.ts`), for any character at any time, in zones, dungeons and raids alike, never with the global cooldown:
  - **Packs of twenty** (Steve 2026-12-31: "Increase group size to 20"; `standing`): every camp and dungeon pack is 20 strong, shared out among its kinds, close about their first; beasts that live alone too. So that they don't run into one crowd of hundreds, camps that would be within 22 m of another (36 m of one kind) stand down while the mode's on, on the map too, though every kind and every held place keeps at least three if it has them (`standDown`, `packs.ts`). A boss's own guards are 4 × as many. Each has 25% to 45% of its health and lands 30% to 90% of its blows, by level (`DIABLO.hp`, `.blow`; all health is what it was before the global cooldown eased it), and gives a tenth of the XP and healing a kill gives; one kill in eight leaves what one used to (junk, coin, companions, mounts, standing). Out in the zones they're back 15 s after the last of them falls. Bosses have 2 to 2.8 × the health; rare elites and named villains are as ever.
  - **No costs, one cooldown** (Steve 2026-12-31: "Remove resource costs and have a simple 1.5s cooldown on everything"): no ability costs anything, and each waits 1.5 s of its own before it can be used again, whatever it had, with no second charge; none holds up another. The resource bar is gone. What heals gives 35% as much, being ready so often. A press up to 0.6 s early is kept.
  - **Quests** (Steve 2026-12-31: "Quests should need 200-500 mobs to slay"): 200 to slay at level 1, rising to 500 at 60 (`DIABLO.quest`); one to loot asks for as many things as that many kills give. They pay 3 × the XP. Things to gather or use in the world, bosses and villains are as many as ever. Switched mid-quest, the count is turned to match, as far along as it was (`matchCounts`; the quest keeps what it asks without, `Giver.plain`).
  - **You step out of attacks**: a blow is aimed as it begins and lands only on the ground it marks (before it, its reach and arc); a shot flies straight at where you stood when it was let go; a boss's charge runs 18 m straight, down a lane marked first, and great blows mark theirs. No mob's blow follows you, and none dazes. Dodge, parry and block from gear still count for what does reach you. Rings on the ground are as ever.
  - **Splash**: your auto attacks and your Primary catch the 3 nearest within 2.5 m of their target for half the damage. All else that's aimed at one still hits one.
  - **Elite packs**: 12% of whole packs outdoors from level 8 have a leader (`LEADER`), 2.5 × as hardy as his kind's in a dungeon beside the rest, who leaves a green or better 35% of the time. Dungeons' leaders come as often as ever.
  - **On the screen**: nameplates on your target, leaders, rares, villains and bosses alone, small bars on whoever's hurt; past 18 mobs in sight those only standing or walking are drawn afresh every second frame, past 40 every third (`CROWD`, `view.ts`), and camps wake 40 m off, not 50.
  and mobs and bosses with less health (a mob's 95% to 73%, a boss's 95% to 58%, by level) so fights last about as long. Off, only a move on its way to landing, its own cooldown and its cost hold the next. A button cooling goes dark and clears
  clockwise behind a bright hand, counting down in seconds, then glints; one waiting its turn is ringed in its colour.
- **Where you step never decides a hit** (Steve 2026-12-27: "dodges and misses are not based on character movement but stats"). A blow
  begun with you in reach keeps up with you and lands; a shot (yours or theirs) follows whom it's for, always at least 8 m/s faster than you
  run; a boss's charge runs till it reaches you; and Charge, Dash and the like make no one untouchable. Only the hit tables below say whether
  it's dodged, parried, blocked or missed. A mob left well behind (you leapt off, or it's slowed or rooted: over 1.5 m past its reach, `LEEWAY`
  in `sim.ts`) makes no blow at all, and comes after you again. The rings on the ground round a boss are areas, as WoW's: outside one as it goes off, you're not hit.
- **Your hit table** against an enemy's blow: **dodge** 5% + 0.1% per Agility; **parry** by style (shield 5%,
  two-handed 8%, dual wield 6%) + 0.05% per Strength (talents add); each at most **30%**. A parry staggers the attacker
  for 0.5 s. With a **shield**, **block** 10% + 1% per class of the shield (Recruit's 10% … Warleader's 15%; talents add),
  at most 50%: a blocked hit loses **60%** of its damage. Shots can be dodged or blocked, never parried.
- **Enemies' hit table** against your swings, Rend, Sunder Armor and Execute, as Classic WoW's (Steve 2026-12-18;
  `LEVEL_GAP` in `tuning.ts`, a level counted as 5 points of weapon skill against defence):

  | Enemy's level over yours | 0 | +1 | +2 | +3 | +4 | +5 |
  |---|---|---|---|---|---|---|
  | You **miss** | 5% | 5.5% | 6% | 8% | 10% | 12% |
  | It **dodges** | 5% | 5.5% | 6% | 6.5% | 7% | 7.5% |
  | It **parries** (armed: goblins, skeletons, guards, the bosses) | 5% | 5.5% | 6% | 14% | 15.5% | 17% |
  | A caster's spell is **resisted** (never dodged or parried) | 4% | 5% | 6% | 17% | 28% | 39% |
  | Your auto-attack swing **glances** (never crits) | 10% | 20% | 30% | 40% | 50% | 60% |
  | A glancing blow does (rolled between) | 91–99% | 91–99% | 80–90% | 55–75% | 30–60% | 5–45% |
  | Its blow **crushes** you (×1.5) | — | — | — | 15% | 25% | 35% |

  Below you, miss, dodge and parry ease off by the same steps (dodge at least 3% however far below; no glancing below
  you), and the Hunter's arrows can be dodged but not parried. Your crits come 1% less per level it's above you, and
  your own dodge, parry and block 0.2% less. A crushing blow can't come through a dodge, parry or block. A dodge or
  parry readies **Overpower** (once learned); a miss doesn't. Overpower, Charge and Thunder Clap can't be missed,
  dodged or parried. On top of the table, the level gap still scales the damage each way (×1.12 a level, `MOB.step`).
- At most **7** melee enemies attack you at once, fanned out round you; the rest stand behind them, waiting their turn.
- Every enemy attack has a wind-up shown by a red wedge on the ground where it will land, filling as it winds up.
- Light enemies (goblins, skeletons, skeleton mages) flinch out of their wind-up when hit. Brutes and the
  bosses have **poise**: they finish their swing whatever you do.
- **Enemy spells** (Steve 2026-12-18, the WoW way): a caster's spell (its shot a fireball, shadow bolt, hex, lightning,
  frostbolt, moonfire or stone bolt; not arrows, spears, axes, a beast's breath or a flask) winds up **twice** its
  type's wind-up (the extra comes off its cooldown, so it hurts no harder over a fight), in a **cast bar** under its
  nameplate, the spell's name on it. Hits don't break it off: each pushes it back **0.35 s** (never past its start). A
  stun, a stagger or an **interrupt** (Pummel and its twins, popping up at level 12 while your target casts) breaks it
  off ("Interrupted" in red on its cast bar); an interrupt also locks it out of its spells for **6 s**, and it fights in
  melee meanwhile.
- **Nameplates** (Classic WoW's): your target's lit, the others within 24 m dimmed (at most 10, nearest first, stacked
  clear of each other); each its name on a soft shade, health, level, the quest sword on a gold medal, its debuffs over it and its cast bar under it. Each debuff's icon, there and in your target's frame, darkens round from the top as its time runs out (`debuffTime`, `sim.ts`), and in its last 1.2 s grows, shakes, drops and fades, gone just as the debuff is (`ENDING`, `src/ui/debuffRow.ts`).
  With more than four up, only your target's, rares' and villains' keep their names (Steve 2026-12-23).
  Settings → Gameplay → Nameplates: All enemies (the default) or Target only.
- **Crits** (from Cruelty and Agility) double a hit's damage (more with Impale).
- Hits have hit-stop: 50 ms (a swing), 80 ms (Charge), 100–160 ms (abilities), 70 ms on a crit.
- **No blow moves a living mob** (Steve, 2026-12-28): it rocks back where it stands, harder for a heavy blow or a crit (`JOLT` in `src/ui/view.ts`). Only the blow that kills it knocks the body back (`THROW`).

## Pace and packs (every class)
Steve 2026-12-25: "the game currently is way too fast-paced ... I would like us to return to a World of Warcraft style of play which feels more
rhythmic and intentional", and "hacking through wolves and bears just feels odd". He chose WoW's pace and WoW's packs (`TOUGH`, `ARPG` in `tuning.ts`; the global cooldown that came with it went on 2026-12-26, and health went up for it; it came back on 2026-12-30, and health down again, `GCD.mob`, `GCD.boss`. The classes who lived by many quick casts hit harder for it from level 30 up, `GCD.power`: at 60 a Mage 1.75×, Warlock 1.6×, Hunter and Shaman 1.5×, Priest 1.2×):
- **A mob lasts about 6 s** of your moves at every level: its health is multiplied by `TOUGH.at` (×3 at level 1, a little over 4 from 5 to 20, 10.3 at 60),
  and the kinds are drawn together about 150 health (`close`), so a wolf takes about 4 s and an ogre about 11. What they hit for hasn't changed.
- **Out in the zones** beasts, elementals, plants and dragons stand **alone** (`lives`), and so do the heavies; folk stand in **twos** (`ARPG.out`), and the little
  and the many (kobolds, murlocs, gnolls, goblins, imps, ghouls, bandits...) in **threes** (`ARPG.crowd`), each a little frailer (×0.72 and ×0.5; 0.8 and 0.62 till 2026-12-27, when auto attacks stopped splashing).
- **In dungeons and raids** (`ARPG.pack`) 2 to a pack, 3 from level 30, the heavies always two. **Every one is stronger than its kind outdoors** (Steve 2026-12-29: "Mobs in dungeons and
  raids should be stronger than in outdoor zones"; `DEEP`): at least **1.1×** the health it would have in a zone at its level, and blows and shots at least **1.1×** as hard (1.2× till Steve found them harder than the bosses, 2026-12-30). The harder places' own numbers take over
  once they come to more: the health above × `TOUGH.deep` (26% at Tier 1, 18.5% in Northrend) × the place's (the table under Dungeons and raids), and its damage × 1.15 (`DEEP.least`).
  Until then they had a third of the health outdoors and under half the damage up to level 60, in packs of 3, and 4 from level 20. A boss's escort and helpers have less health (`TOUGH.aid`) and hit as before.
- **Bosses:** a zone's about 25 s (`bossHp`). He never flinches at your blows (Steve, 2026-12-30), and since he gets to strike them all, each lands 0.8× to 0.85× as hard up to level 30, rising to 1× at 45, and softer still on a Mage (0.65×), Warlock (0.7×), Shaman (0.8×) and Druid (0.85×) (`LAIR`; a Mage 0.85× of that but in Diablo mode). A dungeon's or raid's has 0.7× to 0.96× of what his health was, by how hard the place is (`TOUGH.boss`).
- **A kill is worth more**, there being fewer: XP (`ARPG.kill`), copper, junk, 8% of your health back (3% before), and three times the chance of a companion or rare mount.
- **The first quest** (`OPENING`): a new character's first quests are all to slay or loot mobs that fight, in WoW's own starting zones (Elwynn Forest, Dun Morogh, Teldrassil,
  Tirisfal, Durotar, Mulgore: `ZONE_LEVEL` 1). Landing for the first finds its nearest camp an easy one: half its health, hitting for about a third (3 at most), each sure to have the
  quest's item, and 10c on the last, enough to train the second move. Once per character. (A swarm of ten until 2026-12-25.)
- **Mixed packs** (Steve 2026-12-21): the first of a pack is the kind its camp names; the others stand as any of
  that kind's variants found in the zone (`VARIANTS` in `tuning.ts`: lions and huntresses, warhoofs and windseers,
  tuskers and earthcallers, headhunters, axe throwers and witch doctors, ...), or, one pack in three, all as the first
  (`PACK_MIX.same`). A mixed pack holds another kind at least. Heavies (ironhoofs, maulers, silverbacks, shellbacks,
  grown mushnubs, skeleton warriors) only head a pack, where their camp puts them. One coming back alone is any of them.
- **What's aimed at one hits one** (Steve 2026-12-27: "We need the aoe abilities to mean something. If many abilities work against more than one then it detracts their value"):
  auto attacks, shots and wand bolts, the Primary (Charge and its twins), Heroic Strike's twins and the level 4 damage over time (Rend, Rake, Serpent Sting, Fireball,
  Shadow Word: Pain, Corruption, Flame Shock, Plague Strike) are for their one target. Only moves made for a crowd catch more (`skills.test.ts` holds every move to it), and
  every class learns one before level 20. A talent or a set bonus may spread one, and says so: Sweeping Strikes and Blade Flurry, the talents, have auto attacks strike one more for half.
  Shots come as quickly as swings (0.6× their WoW timer). The Hunter's pet deals a third of what her Auto Shot did before that. **Consecration** burns the ground at the
  Paladin's feet, healing him while he stands on it; **Garrote** is longer and heavier than the rest.
- **Two is a crowd** (Steve 2026-12-28, of Blade Flurry: "it's not worth it. May as well sinister strike spam the first"): a move made for a crowd that costs as much as the
  single-target one must beat it on two enemies and lose to it on one. A class's own crowd move may hit harder than its twin's numbers (`more` in `ABILITIES`; the rows below have it in).
- **Areas:** Rain of Fire hits everything within 5 m of the target; Multi-Shot and Chain Lightning hit 5.
- **Moves do what WoW's do** (Steve 2026-12-31: "I want all moves to feel like mobile versions of themselves"; a card: "Yes, WoW's way throughout"). Only what WoW itself limits pops up, free and in no slot (`popsUp`): Overpower and Riposte after a dodge or parry, the finishers on a target under 20% health,
  Victory Rush after a kill, and the interrupts. All else has a cost and a button. What helps you is counted in moves, auto attacks or blows, never seconds; its button shows how many are left.
- **Terror** (`FEAR`; Psychic Scream, Howl of Terror, Death Coil): they run from you, at most 7 m from where they were, at three quarters of their pace; each blow of yours has a 30% chance to bring one round. Scatter Shot's stands and sways. Never a boss.
- **Finishing moves** (Eviscerate, Ferocious Bite): harder for each stack of the class's mark on the target, which stay on it.
- **Damage over time** ticks every second and ends with whoever it's on: none of it moves to another enemy (Steve 2026-12-27).
- **Up close** (2026-12-23, `IDENTITY.close`): from level 10, the classes who must stand in a boss's reach hold up there,
  each in its own way. The **Warrior** takes 10% less, and less still the more he's hurt (45% less at half health, 80% with
  none left). The **Paladin** takes 38% less, and his auto attacks hit twice as hard. The **Rogue** has 27% more chance to dodge,
  gets 7% of full health back with every blow dodged, and takes half of whatever a blow does past 11% of it.
  The **Druid** has 20% more health in Bear Form, and in Cat Form gets 3.5% of full health back with every crit.
- **Pack leaders** (Steve 2026-12-23, `LEADER`), in dungeons and raids only (Steve 2026-12-24): from level 8, three in ten whole packs (never the heavies') come with a tougher one: ×2.6
  health, ×2 XP, a little bigger, its frame an elite's. About every 9 s it winds up a **Crushing Blow** for 2.2 s, its cast bar up,
  for three times its blow, at whoever it's fighting. Stun or interrupt it, or take it on a shield: stepping away doesn't help. The rest of the pack
  hit as they did.
- **Bosses** have more health the higher you both stand (`bossHp`): ×1.08 at 10, ×3.9 at 60, so each is a fight.
- Checked by timing every class with its suggested skills at 10, 24, 40 and 60: one mob 3 to 9 s (5 to 6 in the middle), two 5 to 14 s (about 10), a zone's boss 15 to 44 s (about 28), at about 50 presses
  a minute (70 to 145 before). One mob costs next to no health, two about a tenth.

## The numbers you see (every class)
Steve 2026-12-26: at level 2 a Rogue hit for 33 and crit for 100; "these numbers should look a lot lower as a level 2 but still do the same relative
damage". Everything in this file is the engine's own numbers; what's **read** on the screen is them scaled to Classic WoW's at that level (`SHOWN`,
`tuning.ts`; straight between the rows), so no fight is any longer, shorter or harder:

| Level | Damage you deal, a mob's health | Your health, damage to you, healing |
|---|---|---|
| 1 | ×0.137 | ×0.55 |
| 2 | ×0.153 | |
| 5 | ×0.19 | |
| 10 | ×0.28 | ×1.6 |
| 20 | ×0.4 | ×2.9 |
| 30 | ×0.45 | ×4.2 |
| 40 | | ×5.6 |
| 45 on | ×0.5 | |
| 50 | | ×6.9 |
| 60 | | ×8 |

- A mob's go by the mob's own level, so one of level 5 always reads the same whoever fights it; yours by yours.
- A wolf reads 42 health at level 1, 55 at 2, 102 at 5, about 200 at 10, 550 at 20 and 1,000 at 30, as WoW's; at 60 about 5,200 to WoW's 3,000, as a fight takes more blows here.
- A weapon's Damage goes by its rating: 3 at level 1, 8 at 10, 17 at 20, 27 at 30, 40 at 40, 54 at 50, 74 at 60. Armour and attributes are as they are.
- A new number on the screen goes through `shownHit`, `shownHealth` or `shownWeapon`. The damage achievements count what's shown.

## Presses (every class)
Steve 2026-12-23 (`PRESS`): no press is lost.
- A move pressed during another goes off as soon as that one can be cut short (kept 0.6 s; the last pressed wins), unless the fight it was for is over. Auto attacks
  carry on through your moves.
- **Channelled spells** (`CHANNELS`; Steve 2026-12-25): Arcane Missiles, Mind Flay, Drain Life and Drain Soul. You stand still while one runs, no auto
  attacks, a tick at a time, its bar running down over your head. Walking off stops it (a drag already held as you press doesn't, till its first
  tick), as do an interrupt, a heal, a shield or an escape; any other move pressed waits for its end. It ends with its target. What a crit gives
  (a move readied, Mana) and what a set adds come only with the last tick.
- In a fight a button goes off as it's touched, and held it goes again as soon as it's ready; the big button too, if the thumb stays
  put on it. Out of a fight, holding shows its tooltip.
- **Charges:** some skills hold two (a count on the button). Each comes back a cooldown after the last.

## Skill loadout (every class)
Steve 2026-12-23, as Diablo Immortal does it: each class has eight core moves or so and seven later skills (`src/engine/skills.ts`),
bought at the trainer as any other, and chooses which are on its buttons: **one big button and four slots**. Pop-ups and
passives take none.

- **The big button** holds a move that gives rage (Focus, Mana): the first move, or the one learnt at 36 (the Mage's Scorch at 30).
- A newly bought skill goes on an empty slot by itself. With every slot full, the choice is on the Skills screen: from the
  trainer, or the Character screen (`src/ui/loadout.ts`). Swapping is free, any time you aren't fighting. Each character keeps
  its own set, the Druid one for each form.
- The Skill loadout button shows once two skills for the slots are learnt (level 4), when there's something to change round.
- Its top shows the buttons in the game's own arc (Steve 2026-12-27): tap two of the Secondaries there to change them round, or one and then a skill from the list to replace it. The Primary keeps its place.
- The Skills screen lists only what's learnt, under **Primary** (the big button's), **Secondaries** (the four slots') and **Procs** (the pop-ups).
- **Damage** below is in units of a normal swing, as the core moves'. Whatever deals none has one rank; the rest get a rank every eight levels.
- Nothing you ready runs out with time: "your next 12 auto attacks" are counted in blows.
- **Every class has a pair that works together** (Steve 2026-12-27; `SYNERGY`, `Skill.perDot`, `fresh`, `renew`): Rend and Overpower, Serpent Sting and Chimera Shot, a chill and Ice Lance, Garrote or Instant Poison and Envenom (Vanish and Ambush), Shadow Word: Pain and Mind Blast, curses and Chaos Bolt, Immolate and Soul Fire, a slow and Explosive Shot, Hammer of Justice and Judgement, Flame Shock and Lava Burst, bleeds and Mangle, sicknesses and Obliterate.
- **Every ability has a job of its own in its class** (Steve 2026-12-30: "not 2 that do the same thing or there's a newer one makes an older one redundant ... choosing a loadout is just based on playstyle preference"):
  no move may be beaten by another of its class's at everything at once: damage on one, damage on three, cost, cooldown and what else it does (`skills.test.ts`). Measured with `loadouts.mjs` (`scripts/playtest`): at level 60 the best set of buttons with an attack in it is within about 12% of the best without it,
  on one enemy, a pack or a boss (Vanish, the interrupts, heals, shields and stuns earn their place otherwise).
- **What makes each class its own** (`IDENTITY`), always on:
  - Warrior: a kill with Execute readies the Primary.
  - Hunter: the pet hits a marked target 30% harder.
  - Mage: 10% more chance to crit on anything chilled.
  - Rogue: Garrote is on one enemy, 8 s of 0.5 units each.
  - Priest: 5% of the damage done heals.
  - Druid: in Bear Form, Swipe hits 2 more; in Cat Form, bleeds do 25% more.
  - Paladin: Consecration burns on the ground at the Paladin's feet.
  - Shaman: the totems, each a patch of ground to fight on.

## Warrior
Abilities open by level and are then **trained** at the class's trainer for coins (see Money; the button appears once trained): **Charge is the big button** in the corner (dragging it
walks, as dragging anywhere does), the rest in an arc round it; **Overpower** and **Execute** pop up, gold, **in a second arc outside it**, each in its own place,
only while they can be used, and **every pop-up is free** (Steve 2026-12-23), in every class: those two, the interrupt and
their twins cost no rage, Focus or Mana. An ability pressed without the rage shakes and nothing happens. Their damage is
in units of a normal swing (43 at level 1): ×1.3 with a shield, ×1.65 two-handed, ×1.15 dual wield.

| Ability | Level | Rage | Effect |
|---|---|---|---|
| Heroic Strike | 2 | 15 | A blow of its own at once (the trail burns red, with red slashes down): a main-hand swing for +0.9 units more, at a target in reach; it gives no rage.; the swing timer carries on |
| Charge | 1 | +20 | His first move, the rage builder: costs none, gives 20 (from level 2, when there's Heroic Strike to spend it on). Rushes an enemy up to 14 m away (however close) at 24 m/s (invulnerable), 30 damage and a 1.1 s stun; starts auto attack. 4 s cooldown (2.4 at level 1) |
| Cleave | 8 | 20 | A blow of its own at once (a green trail and a wide green sweep): a main-hand swing at four enemies within 2.8 m for +1.08 units more; it gives no rage |
| Rend | 4 | 10 | A bleed on your target (Rend's icon as a debuff over its health bar while it lasts): 4 ticks of 0.4 units, the first at once, then every second. Each tick has a 15% chance to ready Overpower (WoW's Taste for Blood) |
| Sunder Armor | 14 | 0 | A passive (no button): every Heroic Strike cracks its target's armour: it takes 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh (its icon a debuff over its health bar, with the number of stacks on it) |
| Overpower | 12 | 0 | Ready once your target dodges or parries (it keeps till used, or till nothing is fighting you): 1.6 units, +25% chance to crit |
| Thunder Clap | 6 | 20 | 2.5 units to everything within 5 m, and they act at 55% speed for 10 s. 4 s cooldown |
| Execute | 34 | 0 | Only on a target under 20% health: 3 units |
| Pummel | 26 | 0 | Pops up while your target is casting a spell (see Enemy spells) in your reach: breaks it off, and its caster can't cast for 6 s (it comes at you in melee meanwhile). No damage, one rank |
| Whirlwind | 16 | 25 | One great spin: 3.6 units to everything within 4 m. 8 s cooldown (Bladestorm is the one that goes on) |
| Victory Rush | 20 | 0 | Pops up after a kill, till used; 1.8 units; heals 12% of your health. |
| Mortal Strike | 28 | 30 | 5 units. 6 s cooldown |
| Heroic Leap | 36 | +20 | 1.2 units to everything within 4.5 m of the target; stunned 0.6 s (not bosses); you leap to it. Range 12 m. 5 s cooldown, 2 charges |
| Intimidating Shout | 40 | 15 | Everything within 6 m; stunned 3 s (not bosses). 15 s cooldown |
| Concussion Blow | 44 | 15 | 2 units; stunned 4 s (not bosses). 12 s cooldown |
| Bladestorm | 50 | 40 | Goes with you: 8 ticks, 0.4 s apart, 1 units to everything within 5 m. 20 s cooldown |

- **Learning something** at a level up (an ability, a fighting style, the horse) pauses the game on a card: its
  icon, name, one line, and the next thing to come ("Next move learned at level 12: Overpower"); × or OK carries on.
- **Five buttons and the pop-ups**: see Skill loadout. Sunder Armor and Hunter's Mark come with Heroic Strike and Arcane Shot.
- **Debuffs** (Rend, Sunder Armor) show as their icons in a row over the enemy's health bar, in the order they went
  on.
- **Fighting styles** are learned too (bought at the trainer): **two-handed at level 20**, **dual wield at level 30** (the Rogue's at 10). **The horse** at level 40.
- **No on-next-attack moves**: every ability goes off at once, paid when used. Its button is lit
  only with the rage (or Focus) for it **and an enemy in range** (in reach for the Warrior's blows, Thunder Clap's radius,
  Charge's range, bow range for the Hunter's shots; Frost Trap any time), dim otherwise; used, it glows and throws out a
  ring in its own colour.

## Hunter
The second class: a separate character (Change character → New character → Warrior, Hunter or Mage), with her own level, gear, bag
and talents. She wears **leather** (60% of plate's armour) and fights only from range, with a **bow, a crossbow or a gun**, whichever her race shoots (below);
**no melee moves or weapons**. Her main attribute is **Agility** (below, Gear). Her rage is called **Focus** (the same
bar and rules, its own colour). Drawn with the KayKit Rogue: her hood is her helm.

- **What she shoots with goes by her race** (`shotOf`, `src/ui/races.ts`): **Dwarves and Tauren guns; Night Elves, Orcs, Trolls,
  Blood Elves and Draenei bows and crossbows**, each as likely to drop. She has no proficiency with the rest, so they never drop for her,
  from anything. She starts with, and her sets' weapon is, the one WoW starts her race with: a gun for a Dwarf or Tauren, a crossbow for
  a Draenei, a bow for the others (Beaststalker's Rifle, Crossbow or Bow). A Hunter from before this finds an ordinary weapon she can't
  use turned to her race's own, with the same level, quality and stats; a boss's own stays as it is until replaced.
- **Auto Shot** is her auto attack: an arrow at her target **anywhere within 16 m, close up too**, **moving or
  standing** (a casual game: no stopping to shoot), every 2 s × the weapon's speed, each for 47.8 × the same (the same
  damage a second as a one-handed swing). It starts by itself at an enemy fighting her anywhere in range (or one
  tapped); she loses a target past 20 m. An arrow can be dodged.
- Her moves are instant shots at her target anywhere in range
  (moving or not; they can be dodged, as the Warrior's blows), in units of a normal swing (43), each worth about what
  its Warrior twin is for the same rage. **Concussive Shot is her big button** (her first move, the Focus builder, as Charge is the Warrior's); **Kill Shot** pops up in the second arc as
  long as it can be used.

| Ability | Level | Rage | Effect |
|---|---|---|---|
| Arcane Shot | 2 | 15 | As Heroic Strike: an arrow of its own at once, the shot +0.9 units more; it gives no Focus |
| Concussive Shot | 1 | +20 | As Charge: costs none, gives 20 Focus (from level 2). 0.9 units, and the target does everything at 55% speed for 4 s ("Dazed"). 4 s cooldown (2.4 at level 1) |
| Multi-Shot | 16 | 20 | As Cleave: at once, an arrow each at her target and the 4 nearest others within 7 m of it, each 150% of the shot; no Focus |
| Serpent Sting | 4 | 10 | Poison on her target (its icon as a debuff): 4 ticks of 0.4 units, the first at once, then every second |
| Hunter's Mark | 14 | 0 | A passive (no button), as Sunder Armor: every Arcane Shot marks its target: it takes 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh (its icon a debuff) |
| Tame Beast | 10 | 0 | A passive (no button; in Piercing Shots' old place): her pet, tamed at the stable master in the city (below, The Hunter's pet) |
| Piercing Shots | 18 | 0 | No longer hers (the pet took its place), and does nothing now: only the Mage's Wand Specialization stands where it was |
| Frost Trap | 6 | 15 | Set at her feet (one at a time); the first enemy within 2.2 m springs it: everything within 5 m attacks (and does everything) at 55% speed for 10 s. 4 s cooldown |
| Rapid Fire | 12 | 15 | Your next 12 auto attacks come 40% faster. 25 s cooldown |
| Kill Shot | 26 | 0 | Only on a target under 20% health: 3 units |
| Scatter Shot | 34 | 10 | 0.5 units; it stands disoriented for 4 s; a blow of yours may bring it round. Not bosses; breaks off its spell. 12 s cooldown |
| Aimed Shot | 14 | 25 | 3.2 units; 60% more above 75% health, its button glowing gold while it would be, as Ambush's. 6 s cooldown |
| Explosive Shot | 24 | 25 | 1.3 units; 50% harder on a slowed enemy; then 0.9 a second, 2 times. 4 s cooldown, 2 charges |
| Kill Command | 28 | 20 | 3.7 units; dealt by the pet. 6 s cooldown, 2 charges |
| Volley | 32 | 30 | On the ground: 6 ticks, 0.5 s apart, 0.8 units to everything within 5 m. 8 s cooldown |
| Disengage | 36 | +20 | 1.4 units to everything within 4 m of the target; slowed 4 s; you spring back. 5 s cooldown, 2 charges |
| Bestial Wrath | 44 | 25 | The pet's next 10 attacks hit 60% harder. 20 s cooldown |
| Chimera Shot | 50 | 35 | 6 units; starts every damage over time of yours on it afresh. 8 s cooldown |

- **The quiver** slot opens at level **16** (no quivers drop before); a quiver carries attributes only, half an item's
  worth (her twin of the Warrior's dual wield, which adds a choice rather than power). **The horse**
  at level 20, as the Warrior's.

## Mage

Every caster's spell WoW gives no missile strikes its target where it stands, 0.1 s from the press (`DIRECT`, `tuning.ts`; Steve 2026-12-31); the rest fly from the free hand.
The third class (Change character → New character → Mage), her own character as the Hunter is, and **the Hunter's twin
move for move**: the same rules and numbers under Classic WoW's mage spells, so the two ranged classes match and both
match the Warrior. She wears **cloth** (60% of plate's armour, as leather), fights from range with a **staff or wand**
(no melee), and her main attribute is **Intellect** (1% damage, 0.15% crit and 0.08% dodge a point, +3 a level; the
other, Agility, a fifth of the damage). Her rage is **Mana**: a blue bar (see Rage, Focus and Mana), never draining (WoW's mana starts full and is
spent; nothing here may run down with time). Drawn as KayKit's Mage: her hat is her helm, her robe her chest piece.

- **Shoot** is her auto attack, the Hunter's Auto Shot: an arcane bolt from her wand or staff at her target **anywhere
  within 16 m**, moving or standing, every 2 s × the weapon's speed (a wand ×1, a staff ×1.35 and +3% crit), each for 47.8 × the same; it can be dodged.
- Every spell is **instant** (no cast bars: every move in the game goes off at once) and works as its Hunter twin
  (`TWIN` in `src/engine/tuning.ts`). **Frostbolt is her big button**.

| Ability | Level | Mana | Effect |
|---|---|---|---|
| Fire Blast | 2 | 15 | As Arcane Shot: an instant blast of fire, the shot +0.9 units; it gives no Mana |
| Frostbolt | 1 | +20 | As Concussive Shot: costs none, gives 20 Mana (from level 2). 0.9 units, and the target is **chilled**: everything it does at 55% speed for 4 s. 4 s cooldown (2.4 at level 1) |
| Arcane Missiles | 10 | 20 | **Channelled**, 1.75 s: five violet missiles at her target, one every 0.35 s, each 180% of a shot |
| Fireball | 4 | 10 | 1 unit, then her target burns (its icon as a debuff): 4 ticks of 0.2 units, a second apart |
| Fire Vulnerability | 14 | 0 | A passive, as Hunter's Mark: every Fire Blast leaves its target taking 4% more from everything (her spells and bolts alike) for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Wand Specialization | 26 | 0 | A passive, as WoW's: Shoot deals 25% more |
| Frost Nova | 6 | 15 | Sprung at once round her (only with an enemy within 5 m): everything within 5 m frozen for 3 s (stunned; not bosses), and at 55% speed for 10 s. 12 s cooldown |
| Ice Lance | 12 | 15 | 0.75 units; 200% harder on a slowed enemy; a talent may make one free and ready at once. |
| Pyroblast | 34 | 30 | 3.6 units; then 0.25 a second, 4 times; a talent may make one free and ready at once. 8 s cooldown |
| Counterspell | 22 | 0 | Pops up while her target casts a spell: breaks off its spell, 6 s without casting |
| Cone of Cold | 14 | 15 | 1.7 units to everything within 5.5 m; slowed 6 s. 5 s cooldown |
| Mana Shield | 20 | 20 | A shield of 20% of your health, till broken. 12 s cooldown |
| Blizzard | 28 | 25 | On the ground: 7 ticks, 0.5 s apart, 0.5 units to everything within 5 m, slowed 2 s. 8 s cooldown |
| Scorch | 30 | +20 | 1.5 units. 5 s cooldown, 2 charges |
| Blink | 36 | 10 | You are 7 m off at once, the way you head (standing still, away from your target), free of any daze. 12 s cooldown |
| Flamestrike | 40 | 20 | 1.6 units to everything within 4 m of the target; 4 ticks, 1 s apart, of 0.3 units. 6 s cooldown, 2 charges |
| Presence of Mind | 44 | 0 | Your next move costs nothing and needs no cooldown. 20 s cooldown |
| Meteor | 50 | 35 | 5 units to everything within 5 m of the target; stunned 1 s (not bosses). 15 s cooldown |

- **The off-hand orb** slot (her twin of the quiver) opens at level **16**: an orb carries attributes only, half an
  item's worth. **The horse** at level 20, as everyone's.

### The Hunter's pet
From level 10 (Tame Beast) the Hunter has a beast at her side. She tames it at the **stable master**, by the archery
range in the city ("Stable master" at the top of the trainer screen): her families, and in each its beasts, any she has slain at least one of hers (a kind's own coats, rare elites, villains and bosses; the rest a dark shape under a padlock, tapped for where it lives), picked and
changed there any time. It is her level and draws on her: its health is **her max health** × its family's, and each
bite (every **1.6 s**) does **35%** of her Auto Shot's damage a second × 1.6 × its family's, so gear and talents that
raise her damage raise its (crits too).
- It **follows** her (behind, to her right), runs faster when it falls behind, and is at her side at once past 30 m
  (a flight, the Hearthstone, the horse). It **bites her target** (auto attack on, within 20 m of her), else whatever is
  fighting it, else what it was biting.
- **Growl:** a melee enemy it bites turns on the pet and fights it till the pet falls, and takes none of the three
  turns at her. Ranged enemies keep shooting her.
- Blows on it can't be dodged, parried or blocked; her armour is its armour. Its health comes back (4% a second) after
  5 s unhurt.
- **Fallen**, it lies where it fell until nothing is fighting her, then gets up with at least half its health: no
  timers. Everything that was fighting it turns back on her.

All 32 of WoW's families (`PET_FAMILIES`; `*` exotic: from level 60), each trait after its family's ability in WoW. **It looks like the beast she tamed** (`petLooks.ts`; every one, and WoW's that we lack: `docs/pets.md`), whichever of its family that is; the look changes nothing else. Large ones are drawn small, as WoW's pets are.

| Family | Health | Damage | Speed | Its trait |
|---|---|---|---|---|
| Wolf | ×1 | ×1 | ×1.3 | Keeps up with you anywhere |
| Bear | ×1.5 | ×0.8 | ×0.9 | Every enemy within 3 m of its bite turns on it too |
| Cat | ×0.85 | ×1.3 | ×1.1 | Bites harder |
| Boar | ×1.15 | ×0.95 | ×1 | Its first bite on each enemy holds it still 1.1 s (not a boss) |
| Raptor | ×0.95 | ×1.05 | ×1.1 | Its bites bleed (3 ticks of 15% of the bite, if nothing bleeds or poisons it yet) |
| Spider | ×0.95 | ×1 | ×1 | Its bites slow for 3 s |
| Crab | ×1.1 | ×0.9 | ×0.9 | Takes 30% less from every blow |
| Bat | ×0.85 | ×1 | ×1.2 | Each bite catches another enemy within 2 m for half |
| Crocolisk | ×1.2 | ×0.9 | ×0.95 | 30% of what it takes goes back |
| Carrion Bird | ×1 | ×0.95 | ×1.1 | All within 2.5 m of its bite deal 6% less damage for 6 s |
| Gorilla | ×1.15 | ×0.95 | ×1 | Its bites interrupt spells |
| Tallstrider | ×0.95 | ×0.95 | ×1.3 | One blow in four misses it |
| Scorpid | ×1 | ×0.9 | ×1 | Its bites poison (3 ticks of 25% of the bite, if nothing bleeds or poisons it yet); takes 5% less from every blow |
| Turtle | ×1.15 | ×0.8 | ×0.85 | Takes 40% less from every blow |
| Hyena | ×0.95 | ×0.95 | ×1.15 | Its bites bleed (3 ticks of 8% of the bite, if nothing bleeds or poisons it yet); its bites slow for 2 s |
| Bird of Prey | ×0.9 | ×1 | ×1.2 | What it bites deals 12% less damage for 6 s |
| Wind Serpent | ×0.85 | ×1 | ×1.1 | Fights from 8 m, and still draws what it hits |
| Dragonhawk | ×0.9 | ×0.9 | ×1.15 | Each bite hits every other enemy within 2.5 m for 30% |
| Ravager | ×1 | ×1 | ×1.05 | Every fifth bite running on one enemy stuns it 1 s (not a boss) |
| Warp Stalker | ×1.05 | ×1 | ×1 | Beside its target at once; takes 10% less from every blow |
| Sporebat | ×0.95 | ×0.85 | ×1 | All within 2.5 m of its bite take 2% more damage from everything for 6 s |
| Nether Ray | ×0.95 | ×0.95 | ×1.1 | Its bites interrupt spells; hits casters 25% harder |
| Serpent | ×0.85 | ×0.9 | ×1 | Its bites poison (3 ticks of 12% of the bite, if nothing bleeds or poisons it yet); fights from 8 m, and still draws what it hits |
| Moth | ×0.95 | ×0.9 | ×1.1 | Each bite heals her 0.6% of her health |
| Wasp | ×0.9 | ×0.9 | ×1.2 | What it bites takes 3% more damage from everything for 6 s |
| Chimaera * | ×1 | ×1 | ×1.05 | Its bites slow all within 2.5 m for 2 s; each bite hits every other enemy within 2.5 m for 25% |
| Devilsaur * | ×1.1 | ×1.1 | ×1 | Each bite running on one enemy is 5% harder, up to 30% |
| Silithid * | ×1.1 | ×1.05 | ×1 | Its first bite on each enemy holds it still 2 s (not a boss); its bites poison (3 ticks of 10% of the bite, if nothing bleeds or poisons it yet); takes 5% less from every blow |
| Worm * | ×1.25 | ×0.95 | ×0.95 | What it bites takes 4% more damage from everything for 6 s |
| Rhino * | ×1.5 | ×0.95 | ×0.95 | Every enemy within 3 m of its bite turns on it too; its first bite on each enemy and those within 2.5 m of it holds it still 1.1 s (not a boss); takes 5% less from every blow |
| Core Hound * | ×1.15 | ×0.95 | ×1 | Each bite hits every other enemy within 2.5 m for 30%; its bites interrupt spells |
| Spirit Beast * | ×1 | ×1.2 | ×1.2 | Each bite heals her 0.8% of her health |

## Rogue
The fourth class (Change character → New character → Rogue), her own character as the others are, and **the Warrior's
twin move for move**: the same rules and numbers under Classic WoW's rogue moves (`TWIN` in `src/engine/tuning.ts`), as
the Mage is the Hunter's. She wears **leather** (as the Hunter), fights in melee with **daggers, fist weapons, swords, axes and maces, one-handed
only** (she starts with a Worn Dagger) (no shield, no two-handers: one blade, or a blade in each hand from **level 20** (Steve 2026-12-21: a real reward at 20), ten levels before the
Warrior), and her main attribute is **Agility** (as the Hunter's). Her rage is **Focus**, as the Hunter's
(Steve 2026-12-28; Energy till then): an orange bar. Drawn as KayKit's Rogue (the Hunter's figure, a blade in her hand for the
bow); her hood is her helm. She trains at the city's **tavern** (Steve 2026-12-27; in every capital: `trainerPiece`).

- **Stealth:** out of a fight she's hard to see: a camp notices her only at **half** the usual distance (`STEALTH`), so
  she can pick her fights and open with Cheap Shot.
- One blade fights as weapon and shield does (×1 dealt and taken, 8% parry) but with **no block**.

| Ability | Level | Focus | Effect |
|---|---|---|---|
| Cheap Shot | 1 | +20 | As Charge: her big button, the Focus builder. Rushes an enemy up to 14 m away and stuns it 1.1 s. 4 s cooldown (2.4 at level 1) |
| Sinister Strike | 2 | 15 | As Heroic Strike: a blow at once, +0.9 units |
| Blade Flurry | 6 | 20 | As Cleave: four enemies within 2.8 m, +0.99 units |
| Garrote | 4 | 10 | As Rend: her target bleeds, 8 ticks of 0.5 units, the first at once, then every second, on the one target; laid again it starts afresh |
| Expose Armor | 14 | 0 | A passive, as Sunder Armor: every Sinister Strike leaves its target taking 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Riposte | 26 | 0 | As Overpower: ready once her target dodges or parries (it goes when nothing is fighting her), 1.6 units, +25% chance to crit |
| Fan of Knives | 40 | 25 | 2.7 units to everything within 6 m. 4 s cooldown |
| Eviscerate | 16 | 30 | 1.7 units; 0.7 more for each stack of Expose Armor. 5 s cooldown |
| Kick | 12 | 0 | As Pummel: breaks off her target's spell, 6 s without casting |
| Slice and Dice | 8 | 20 | Her next 40 auto attacks come 40% faster, landed or not, kept till used (Steve 2026-12-28; about 12 s of blows with a blade in each hand, 24 with one); the number left is on its button, and pressed again, there are 40 again. Every button that counts blows shakes at each of the last few (`lastFew`, `skills.ts`: 5 of 40 or more, 3 of 10) |
| Ambush | 18 | 20 | 2 units; half as much again above 75% health, or from Vanish, its button glowing gold while it would be (`opensNow`). 4 s cooldown |
| Instant Poison | 20 | 20 | Coats her weapons (Steve 2026-12-27): her next 100 auto attacks that land do 40% more, all they catch included; the blows left are counted on its button. Kept from fight to fight till used, never by the clock; put on again there are 100 again |
| Vanish | 22 | 0 | Everything after her loses her for 6 s or till she strikes, and stands where it is; shots in the air at her are lost. Ambush is ready at once and hits as on a healthy enemy. If it runs out, those within half the usual distance (and any boss) find her again, the rest go home. 20 s cooldown |
| Envenom | 24 | 25 | 1.8 units; +1.6 units if her Garrote is on it; all of it 40% more while Instant Poison is on her weapons. 4 s cooldown |
| Gouge | 30 | 10 | 1.5 units; stunned 4 s (not bosses). 10 s cooldown |
| Shadowstep | 36 | +20 | 1.4 units; stunned 0.6 s (not bosses); you appear behind it. Range 12 m. 5 s cooldown, 2 charges |
| Killing Spree | 50 | 40 | 4.5 units to up to 7 enemies within 6 m of the target. Range 8 m. 18 s cooldown |

## Priest
The fifth class (Change character → New character → Priest), the **Mage's sister in kind: the Hunter's twin move for
move** under Classic WoW's priest spells (`TWIN` in `src/engine/tuning.ts`), holy gold and shadow violet. **Cloth**,
a **wand or staff** (Shoot as the Mage's, gold), **Intellect**, a blue **Mana** bar (never draining);
the off-hand orb from 16. Drawn as the Mage's figure for now. Races: Human, Dwarf, Night Elf, Forsaken (and the
Troll once there is one). She trains at the **church** in the city (every city has one).

| Ability | Level | Mana | Effect |
|---|---|---|---|
| Smite | 1 | +20 | 1.5 units. 4 s cooldown |
| Mind Blast | 2 | 15 | As Arcane Shot: a bolt of shadow, the shot +0.9 units. 40% harder on an enemy with Shadow Word: Pain |
| Holy Nova | 14 | 20 | 1.7 units to everything within 5.5 m; heals 4% of your health. |
| Shadow Word: Pain | 4 | 10 | On her target: 10 ticks of 0.28 units, the first at once, then every second |
| Shadow Weaving | 14 | 0 | A passive, as Hunter's Mark: every Mind Blast leaves its target taking 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Power Word: Shield | 6 | 20 | A shield of 30% of your health, till blows break it. It never fills again by itself. 12 s cooldown |
| Mind Flay | 22 | 20 | **Channelled**, 2.1 s: 3 pulls, each 2 units, slowing for 3 s. |
| Psychic Scream | 18 | 15 | Everything within 6 m runs from you for 8 s; a blow of yours may bring one round (30%). Not bosses. 15 s cooldown |
| Holy Fire | 34 | 25 | 3 units; then 0.35 a second, 5 times. 8 s cooldown |
| Silence | 26 | 0 | Pops up while her target casts a spell: breaks off its spell, 6 s without casting |
| Devouring Plague | 8 | 15 | 4 ticks, 1 s apart, of 0.5 units, 40% of it back as health. |
| Flash Heal | 16 | 25 | Heals 22% of your health. 8 s cooldown |
| Shadow Word: Death | 24 | 20 | 4 units. 6 s cooldown, 2 charges |
| Mind Sear | 22 | 25 | On the ground: 6 ticks, 0.45 s apart, 0.75 units to everything within 5 m. 7 s cooldown |
| Penance | 36 | +20 | 1.6 units; heals 4% of your health. 5 s cooldown, 2 charges |
| Power Infusion | 44 | 10 | Your next 8 moves and auto attacks between them come 20% faster, and cost 20% less. 25 s cooldown |
| Halo | 50 | 40 | 3.8 units to everything within 8 m; heals 15% of your health. 15 s cooldown |

## Warlock
The seventh class, **the Hunter's twin move for move** under Classic WoW's warlock spells (`TWIN`), fel shadow and
hellfire. **Cloth**, a **wand or staff** (Shoot as the Mage's, violet), **Intellect**, a blue **Mana** bar;
the off-hand orb from 16. Drawn as the Mage's figure for now. Races: Human, Forsaken, Orc (and the Gnome
once there is one). He trains at the **Slaughtered Lamb** in the city (a small dark crypt tucked into a north corner by
the walls, `src/engine/town.ts`).

| Ability | Level | Mana | Effect |
|---|---|---|---|
| Death Coil | 1 | +20 | 1.1 units; it runs from you for 3 s; a blow of yours may bring it round (30%). Not bosses; heals 2% of your health. 5 s cooldown |
| Shadow Bolt | 2 | 15 | As Arcane Shot: a bolt of shadow, the shot +0.9 units |
| Rain of Fire | 16 | 20 | As Multi-Shot: fire on his target and everything within 5 m of it, each 195% of a shot. A fireball comes down out of the sky on each, the target's 0.4 s after the cast and the others' one after another, all by 0.8 s (`ARPG.rain`) |
| Corruption | 4 | 10 | As Serpent Sting: 4 ticks of 0.4 units, the first at once, then every second |
| Shadow Vulnerability | 14 | 0 | A passive, as Hunter's Mark: every Shadow Bolt leaves its target taking 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Summon Demon | 1 | 0 | A passive, as Tame Beast: his demon at his side, the Imp from the start and the others as he levels (below) |
| Shadowburn | 22 | 15 | 2.6 units; a talent may make one free and ready at once. 6 s cooldown |
| Howl of Terror | 34 | 15 | Everything within 6 m runs from you for 8 s; a blow of yours may bring one round (30%). Not bosses. 15 s cooldown |
| Drain Soul | 26 | 0 | As Kill Shot, only on a target under 20% health, but **channelled**, 2.2 s: four pulls 0.55 s apart, each 1.56 units |
| Spell Lock | 12 | 0 | Pops up while his target casts a spell: breaks off its spell, 6 s without casting |
| Immolate | 6 | 15 | 0.8 units; 4 ticks, 1 s apart, of 0.35 units. Soul Fire does 30% more while it burns |
| Drain Life | 10 | 20 | **Channelled**, 2 s: five pulls 0.4 s apart, each 0.98 units and healing 3.5% of your health. 4 s cooldown |
| Curse of Agony | 20 | 15 | 10 ticks, 1 s apart, each harder than the last: 0.28 units in the middle, 0.05 at first, 0.51 at the end |
| Seed of Corruption | 28 | 25 | 1.3 units to everything within 4.5 m of the target; 4 ticks, 1 s apart, of 0.3 units. 5 s cooldown, 2 charges |
| Chaos Bolt | 36 | +20 | 1.4 units; +0.4 units for each bleed, poison or burn of yours on it. 5 s cooldown |
| Soul Fire | 42 | 35 | 6 units; 30% more while Immolate burns the target. 8 s cooldown |
| Inferno | 50 | 40 | 3.2 units to everything within 5 m of the target; On the ground: 6 ticks, 0.6 s apart, 0.4 units to everything within 5 m; stunned 1.5 s (not bosses). 18 s cooldown |

- **His demon** works as the Hunter's pet (its health and damage drawn on his, it falls and gets up the same way), but
  is summoned, not tamed, and as in WoW each demon answers him from its own level (Steve, 2026-12-17): the **Imp** from
  level 1, by itself; the **Voidwalker** from 10, the **Succubus** from 20 and the **Felhunter** from 30, each bound at
  the Slaughtered Lamb ("Summon demon" at the top of the trainer screen, listing only the demons he has; each bought at the Slaughtered Lamb's trainer first, from its level), and he can swap between
  them any time there. They come on top of his spells, never in a spell's place: Summon Demon is one passive, as Tame
  Beast is the Hunter's, so his spells are hers level for level. Drawn as Felwood's Imp, Bound
  Voidwalker, Succubus and Felhound.

| Demon | Health | Damage | Speed | Its way |
|---|---|---|---|---|
| Imp (1) | ×0.7 | ×1.15 | ×1.1 | Keeps 8 m off and throws firebolts (18 m/s) at his target; never draws an enemy off him |
| Voidwalker (10) | ×1.6 | ×0.65 | ×0.95 | The tank: takes 25% less, and every blow's threat turns everything within 3 m of its target on it (as the bear's growl) |
| Succubus (20) | ×0.85 | ×1.35 | ×1.1 | Lash of Pain: hits hardest; Seduction: her first lash on each foe (not a boss) holds it still for 2.5 s |
| Felhunter (30) | ×1.15 | ×1 | ×1.2 | Spell Lock: its bites on a caster (a foe that fights from range) hit 1.5× and always break its wind-up, poise or not |

## Druid
The eighth class, **the Warrior's twin move for move** under Classic WoW's feral druid moves (`TWIN`). **Leather**,
**Agility**, one-handed **maces, daggers and fist weapons** or a two-handed **mace, spear or staff**; no shield, no dual wield, never a
block (dodging instead, as the Rogue). **Her forms are her fighting styles**: **Bear Form** in weapon and shield's
place (one weapon; from level 1; Rage, red) and **Cat Form** in two-handed's (a two-hander; from **level 20**;
Focus, orange), switched with the style button (a bear's head or a cat's) and drawn as the Gray Bear or the
Stranglethorn Tiger in her place (herself again on the horse, on the Character screen and in her portrait). Races:
Night Elf (and the cattle-folk once there are some). She trains at the **Tree Shrine** in the city (a great old oak with a small altar under it).

| Ability | Level | Rage | Effect |
|---|---|---|---|
| Pounce | 1 | +20 | Her big button, as Charge: rushes an enemy up to 14 m away, 30 damage and a 1.1 s stun. 4 s cooldown (2.4 at level 1) |
| Claw | 2 | 15 | As Heroic Strike: a blow at once, +0.9 units |
| Swipe | 6 | 20 | As Cleave: four enemies within 2.8 m, +0.9 units |
| Rake | 4 | 10 | 0.8 units, and her target bleeds: 4 ticks of 0.3 units, the first at once, then every second |
| Faerie Fire | 14 | 0 | A passive, as Sunder Armor: every Claw leaves its target taking 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Shred | 26 | 25 | 3.4 units. |
| Demoralizing Roar | 12 | 10 | Everything within 6 m hits 25% softer for 12 s. 8 s cooldown |
| Ferocious Bite | 22 | 30 | 1.7 units; 0.7 more for each stack of Faerie Fire. 5 s cooldown |
| Bash | 34 | 10 | Breaks off its spell; stunned for 4 s. 15 s cooldown |
| Mangle | 10 | 20 | 1.6 units; +0.7 units for each bleed, poison or burn of yours on it. 3 s cooldown, 2 charges |
| Rip | 16 | 20 | 10 ticks, 1 s apart, of 0.45 units: the long bleed, for what takes a while to kill |
| Frenzied Regeneration | 20 | 25 | Heals 22% of your health. 8 s cooldown |
| Thrash | 28 | 25 | 2 units to everything within 4.5 m; 5 ticks, 1 s apart, of 0.4 units. 6 s cooldown |
| Wild Charge | 36 | +20 | 1.3 units; slowed 5 s; you leap to it. Range 12 m. 5 s cooldown, 2 charges |
| Savage Roar | 44 | 20 | Your next 14 auto attacks hit 50% harder. 12 s cooldown |
| Berserk | 50 | 0 | Your next 8 Mangles have no cooldown, cost half and hit 3 enemies. 25 s cooldown |

## Paladin
The sixth class, **the Warrior's twin move for move** under Classic WoW's paladin spells (`TWIN`), holy gold. **Plate**,
**Strength**, a one-handed **mace or sword and a shield**, or a **two-hander** from level 20 (**no dual wield**: a one-hander goes in the main hand only, the Character screen offers no off hand for it, and one worn there in an old save goes back to the bag (`handsOf` in `loot.ts`); the same for the Druid); his
rage is **Mana** (a blue bar). Drawn as the Warrior's figure.
Races: Human, Dwarf, Draenei or Blood Elf. He trains at the **church** in the city.

- **Hammer of Justice is thrown** (Steve: "paladins don't rush around"): Charge's damage, stun and Mana, but he stays
  where he is and a golden hammer flies to the target at 24 m/s (close up too); it lands as Charge does, the target stunned 1.1 s. He takes 0.35 s to throw it.

| Ability | Level | Mana | Effect |
|---|---|---|---|
| Hammer of Justice | 1 | +20 | His big button, the Mana builder: thrown up to 14 m, 30 damage and a 1.1 s stun. 4 s cooldown (2.4 at level 1) |
| Judgement | 2 | 15 | As Heroic Strike: a blow at once, +0.9 units. 60% harder on a stunned enemy |
| Seal of Command | 6 | 20 | Your next 6 auto attacks that land deal 0.45 units more, to their target and 2 enemies near it. |
| Consecration | 4 | 15 | Holy fire on the ground at his feet: 4 ticks of 0.49 units, 0.9 s apart, to everything within 4 m, each healing 1% of his health while he stands on it |
| Judgement of the Crusader | 14 | 0 | A passive, as Sunder Armor: every Judgement leaves its target taking 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Reckoning | 12 | 0 | A passive: each blow taken has a 10% chance for his next 4 auto attacks to strike twice |
| Holy Wrath | 26 | 25 | 3.2 units to everything within 5.5 m; Undead and Demons are stunned for 3 s. 6 s cooldown |
| Hammer of Wrath | 34 | 0 | As Execute, but thrown, as far as Hammer of Justice (WoW's is thrown): only on a target under 20% health, 3 units |
| Rebuke | 22 | 0 | As Pummel: breaks off his target's spell, 6 s without casting |
| Flash of Light | 10 | 25 | Heals 20% of your health. 8 s cooldown |
| Divine Storm | 18 | 25 | 2.5 units to everything within 4 m; heals 8% of your health. 6 s cooldown, 2 charges |
| Avenger's Shield | 28 | 25 | 2.1 units to up to 4 enemies within 6 m of the target; stunned 1.5 s (not bosses); a shield of 15% of your health, till broken. Range 12 m. 8 s cooldown |
| Exorcism | 32 | 20 | 3.4 units. Range 12 m. 6 s cooldown, 2 charges |
| Crusader Strike | 36 | +20 | 2.6 units; heals 5% of your health. 4 s cooldown |
| Divine Shield | 42 | 30 | The next 4 blows and spells do nothing to you. 25 s cooldown |
| Avenging Wrath | 50 | 20 | Your next 8 moves and auto attacks between them hit 20% harder. 25 s cooldown |

## Death Knight
Melee, in plate, Strength: a two-hander, or a blade in each hand (one blade until level 20); never a shield, so no block. Open to every race.

**Waking** (`src/engine/risen.ts`): at level 1, as every class, with a grey **Pitted Sword**, one move and no money, and open to anyone from the start (Steve 2026-12-30: "from level 1, like all other classes, and its starting zone was levelled to be as such"; until then at 55, once any character had reached it).
They wake under **Acherus: The Ebon Hold** in **Plaguelands: The Scarlet Enclave**, as WoW's do (Steve, 2026-12-26), whatever their race, and have four quests of their own, one after another, each paid out there with an item at their feet, told by the Lich King:
**Tonight We Dine In Havenshire** (gather saronite arrows; the camp nearest Acherus is an easy one, as any new character's first), then Instructor Razuvious sends them to their trainer at the **Ebon Hold**, a burial mound in Stormwind's north-east corner and in Orgrimmar's Valley of Wisdom (passed over if they've been already and there's nothing new to learn),
and they fly back for **Massacre At Light's Point** (slay Scarlet Fleet Defenders), **Noth's Special Brew** (crusader skulls, 70%, off the infantrymen, marksmen and captains) and **High Inquisitor Valroth**. Then Mograine sends them to the trainer again, and after that any zone's board, as
everybody. Nobody else can fly to the Enclave, and nothing of it is asked of them: no achievement, no boss to have beaten (`barred`). Played by a bot (`hour.mjs`, `CL=dreadknight`): the four in 11 to 14 minutes, to level 9, level 10 at 15 to 17, as in the other starting zones.
A Death Knight from before keeps their level and gear: one half-way through those quests is past them, and one never played wakes in their city at 55, in the Acherus suit.

He works as the Warrior does move for move (`TWIN`), with four things of his own (`IDENTITY`):

- **Runic Power** is his bar, filled as every class's is.
- **Sickness:** his auto attacks and next-blow moves land 13% harder for each damage over time of his on whom they strike.
- **His thrall**, a ghoul, fights beside him from level 10.
- Up close, from level 10, he takes 25% less.

| Move | Level | Runic Power | What it does |
|---|---|---|---|
| Death Grip | 1 | +20 | As Charge (range, stun, cooldown), but it drags the enemy to him in place of a rush; a boss only takes the blow and the stun |
| Frost Strike | 2 | 15 | As Heroic Strike |
| Plague Strike | 4 | 10 | As Rend: a sickness, not a bleed |
| Hungering Cold | 6 | 20 | 2.88 units to everything within 5 m, frozen for 3 s (stunned; not bosses), and at 55% speed for 10 s. 12 s cooldown |
| Heart Strike | 8 | 20 | As Cleave: +0.9 units |
| Raise Dead | 10 | 0 | A passive: a ghoul (`thrall` in `PET_FAMILIES`) at his side, 0.9× a pet's health and damage, up again after each fight |
| Rune Strike | 12 | 0 | As Overpower: after his target dodges or parries |
| Ebon Plague | 14 | 0 | A passive, as Sunder Armor: every Frost Strike leaves its target taking 4% more from everything for 20 s, up to 5 stacks (20%), each blow starting the time afresh |
| Death Strike | 16 | 25 | 1.7 units, 0.4 more for each sickness of his on the target; heals 10% of his health. 5 s cooldown |
| Death and Decay | 20 | 25 | Within 10 m: 0.45 units within 4.5 m, 7 times over 4.9 s, slowing. 8 s cooldown |
| Bone Shield | 24 | 20 | 5 bones round him: each blow taken costs one and does 40% less. 12 s cooldown |
| Mind Freeze | 26 | 0 | As Pummel: breaks off his target's spell, 6 s without casting |
| Howling Blast | 28 | 25 | Within 10 m: 2.1 units to everything within 5 m of the target, each left with a disease: 4 ticks, 1 s apart, of 0.35 units (Death Strike and Obliterate do more for it). 6 s cooldown, 2 charges |
| Soul Reaper | 34 | 0 | As Execute: only on a target under 20% health, 3 units |
| Obliterate | 36 | +20 | The other big button: 1.4 units, 0.4 more for each sickness. 5 s cooldown, 2 charges |
| Death Coil | 40 | 20 | A bolt flying to a target within 12 m: 2.4 units, then 0.4 a second for 4 s. 6 s cooldown |
| Army of the Dead | 50 | 40 | 0.95 units within 5 m of him, 8 times over 3.2 s, going with him. 20 s cooldown |

## Shaman
The ninth class, **the Hunter's twin move for move** under Classic WoW's elemental shaman spells (`TWIN`): storm, frost,
flame and earth. **Mail** (80% of plate's armour; its classes Light Mail, Chainmail, Scalemail, Banded, Green Dragonscale,
Triumphant), a **staff** (he starts with a Gnarled Staff; Shoot as the Mage's, a bolt of lightning), **Intellect**,
a blue **Mana** bar; the off-hand orb from 16. Drawn as the Mage's figure for now, in mail
sets of his own (Cloth and mail sets). Races: Dwarf, Draenei, Orc, Troll or Tauren. He trains at the
**Stormstone Circle** in the city, by the east wall (standing stones and four carved totems, one per element, round a fire, on a plot of its own away from the houses); in Orgrimmar, at Grommash Hold.

| Ability | Level | Mana | Effect |
|---|---|---|---|
| Frost Shock | 1 | +20 | His big button, as Concussive Shot: gives Mana, 0.9 units, and its target **frozen** (slowed to 55% for 4 s). 4 s cooldown (2.4 at level 1) |
| Lightning Bolt | 2 | 15 | As Arcane Shot: the shot +0.9 units |
| Chain Lightning | 16 | 20 | As Multi-Shot: his target and the nearest others round it (5 in all), each 135% of a shot |
| Flame Shock | 4 | 10 | As Serpent Sting: 4 ticks of 0.4 units, the first at once, then every second |
| Stormstrike | 14 | 20 | 2 units; lays the whole mark at once: its target takes 4% more from everything a stack, 5 stacks, for 20 s. 8 s cooldown |
| Searing Totem | 10 | 0 | A passive, in Tame Beast's place: a totem planted where he fights (below) |
| Earth Shock | 12 | 15 | 1.7 units; slowed for 8 s. 5 s cooldown |
| Earthbind Totem | 22 | 10 | On the ground: 10 pulses, 1 s apart, slowing everything within 6 m. 12 s cooldown |
| Elemental Mastery | 34 | 0 | Your next move costs nothing and is sure to crit. 20 s cooldown |
| Wind Shear | 26 | 0 | Pops up while his target casts a spell: breaks off its spell, 6 s without casting |
| Magma Totem | 6 | 20 | On the ground: 7 ticks, 0.5 s apart, 1.2 units to everything within 4.5 m. 6 s cooldown |
| Healing Stream Totem | 18 | 20 | On the ground: 6 ticks, 1.5 s apart, 4% of your health while you're within 6 m. 12 s cooldown |
| Lava Burst | 28 | 30 | 3 units; +1.8 units for each bleed, poison or burn of yours on it. 6 s cooldown, 2 charges |
| Windfury | 32 | 20 | Your next 12 auto attacks each have a 30% chance of 2 more at once. 15 s cooldown |
| Thunderstorm | 36 | +20 | 1.4 units to everything within 5.5 m of the target; slowed 4 s. 5 s cooldown |
| Healing Wave | 42 | 30 | Heals 40% of your health. 14 s cooldown |
| Earthquake | 50 | 40 | On the ground: 8 ticks, 0.4 s apart, 1.9 units to everything within 6 m, slowed 2 s. 15 s cooldown |

- **The Searing Totem** is a pet that never moves: planted where he is when a fight starts, it throws fire (as the
  Imp's firebolts, ×1.25 a pet's damage) at his target within **12 m** of it; nothing fights it, so it never falls.
  Once nothing is fighting him (or he's more than 20 m off) it's at his side again.

## Fighting styles and weapon types
Three styles, by the weapons worn, and WoW's melee weapon types. **Pick one on the Character screen** (home, or pause mid-run):
the weapon slots under the doll run Main hand, Shield, Off hand, Two-hand, with **Equip** under the shield (weapon and
shield, from level 1), the two-hander (two-handed, from level 20) and the off hand (dual wield, from level 30; the Rogue's from 10), once you
have that style's weapons; the one in use says Equipped. The Rogue has no such buttons: she fights with whatever is in her hands, both as soon as there's a weapon in the off hand (Steve 2026-12-27). There's no style button in the game view. The style's weapons' stats come with it; health keeps its share of the most. A run starts in the style last
used. Movement is the same in every style.

**Every weapon deals the same auto-attack damage a second** at the same weapon rating, and every style's swings do
too before the style's own damage (a test checks); they differ in how it comes (above), and in what the style trades:

| Style | Parry | Block | Damage dealt | Damage taken |
|---|---|---|---|---|
| Weapon and shield | 8% | 10% + 1% per class of shield | ×1 | ×1 |
| Two-handed | 5% | none | ×1.15 | ×1.15 |
| Dual wield | 5% | none | ×1.15 | ×1.15 |

**The trade:** two-handed and dual wield hit harder (everything you deal, swings and abilities) but take more (every
hit, after armour), with less parry and no block; weapon and shield is the safe one (as WoW's Defensive stance
against Battle and Berserker).

| Weapon | Speed | Its swings |
|---|---|---|
| Sword | ×1 | +5% chance to crit |
| Axe | ×1.1 | +5% chance to crit |
| Mace | ×1.2 | 10% chance to stagger what it hits for 0.8 s, poise or not (not a boss) |
| Spear | ×1 | 1.2 m more reach |
| Dagger | ×0.75 | Quicker, lighter stabs, +3% chance to crit |
| Fist | ×0.9 | Punches: 5% chance that the same hand strikes again at once |
| Bow | ×1 | The Hunter's Auto Shot (below) |
| Gun | ×1.15 | The Hunter's: slower shots, harder by as much |
| Crossbow | ×1.35 | The Hunter's: slower still, and harder by as much |
| Wand | ×1 | The Mage's Shoot (as a bow) |
| Staff | ×1.35 | The Mage's: slower, harder bolts, +3% chance to crit. The Druid's: swung in both hands, the same |

**Who fights with what** (Steve 2026-12-25: "Introduce all the melee weapon types on wow - such as fist weapons"; `CLASS_GEAR`), as WoW's classes:

| Class | One-handed | Two-handed |
|---|---|---|
| Warrior | sword, axe, mace, dagger, fist weapon | sword, axe, mace, polearm |
| Rogue | sword, axe, mace, dagger, fist weapon | none |
| Druid | mace, dagger, fist weapon | mace, polearm, staff |

A slower weapon's swings take longer by its speed and hit harder by as much.

## Rage, Focus and Mana
Every class's bar works the same way (Steve 2026-12-27: "All resources need to act the same"): Rage (Warrior, Druid in Bear
Form), Focus (Hunter, Rogue, Druid in Cat Form), Mana (Mage, Priest, Warlock,
Paladin, Shaman) and Runic Power (Death Knight) differ in name and colour alone. All are **0–100**, and none before level 2
(nothing to spend it on).

- **The Primary fills most of it** (the big button): **20** a press (`GIVES`, `src/engine/skills.ts`), 1 more a rank, so about one
  move's worth every 4 or 5 s (Steve 2026-12-31: slower for every class, as the bar was nearly always full and the Primary not worth pressing). Talents that give more have the Primary give it.
- **Fighting fills the rest** (Steve 2026-12-28: "Resource should accumulate on auto attack hits and taking damage"; `RAGE`,
  `src/engine/tuning.ts`): an auto attack that lands gives **1.25** for each second between that hand's swings (so 1.25 a second
  whatever the weapon; the off hand half as much; attack speed brings more), and a blow taken or blocked **1**. One that misses, or
  that you dodge or parry, gives nothing.
- Nothing comes by itself, in a fight or out of one, nor from crits or kills.
- It never drains: what's left after a fight is there for the next.

## Talents
Each class has **one tree** (Steve 2026-12-26: "Just have 1 tree per class but use the knowledge you learned how they're
formed in your new single version"; `src/engine/talentTrees.ts`), the pick of its three in WoW by their WoW names, built as
WoW builds one. They cost a point each, one a level from 10.

- **Seven rows**, three or four talents across. A **row opens once 5 points per row above it** are spent in the rows above, as
  WoW's: row 2 needs 5, row 7 needs 30, so the bottom can be had at level 40. A tree holds about 75 ranks and level 60 gives
  51, so something's always left out. Nothing waits for a level of its own, or on another talent: a row opens all at once.
- Small steady talents of several ranks come first, single points that change how you fight further down, and three great ones
  (the Mage four) along the bottom. Left to right they lean as the class's WoW trees do (Arms, Fury, Protection).
- A talent that only does something with a skill you haven't learnt yet can still be bought.
- **The screen** has the rows well apart down a tree that scrolls (Steve 2026-12-26: "Spread them out more down the page so it looks like a longer tree"), opened at the lowest row with something to learn; tapping a talent brings up a bar stuck across the foot of the tree with its words, its next rank under those or what it still needs in red, and **Learn** beside them (Steve: "Have learn as a sticky element when one is selected"); tapping it again or beside it puts that away. Green edge: can be learnt; gold: every rank had.
- Characters from before 2026-12-26 have every point back to spend, once.
- "Ready sooner" can't take a move's cooldown below 40%. A stun a talent gives doesn't hold a boss. What a talent adds to a
  skill is in units of a normal swing or shot at the skill's own rank, as the class sets' bonuses, and adds to theirs.
- **Flurry** lasts 3 auto attacks, **Enrage** 8 of your hits: spent by fighting, never by time. **Deep Wounds** and its
  like (Ignite) do their share of a crit again over 4 s; a fresh crit adds what was left. **Clearcasting** and its like make
  the next ability free and wait till used. Whatever **readies** a move ends its cooldown (or makes a finisher usable on any
  enemy, once). **Last Stand** and its like work once a fight. A channelled spell sets these off once, on its last tick.
- A **specialization** counts only while that sort of weapon is held.

The effect is a first rank's.

### The Warrior's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Improved Heroic Strike | 1 | Heroic Strike deals 3% more and costs 1 less Rage | 3 |
| Cruelty | 1 | +1% chance to crit | 5 |
| Shield Specialization | 1 | +1.2% chance to block | 5 |
| Improved Rend | 2 | Rend deals 12% more | 3 |
| Unbridled Wrath | 2 | Your Primary generates 6% more Rage | 5 |
| Toughness | 2 | +2% armour | 5 |
| Deep Wounds | 3 | Crits do 7% of their damage again over time | 3 |
| Improved Cleave | 3 | Cleave hits 1 more enemy. Cleave deals 10% more | 3 |
| Last Stand | 3 | Once a fight, a killing blow leaves you at 30% health | 1 |
| Improved Revenge | 3 | Avoiding or blocking an attack strikes back for 25% of an auto attack | 3 |
| Impale | 4 | Crits deal 10% more | 2 |
| Sweeping Strikes | 4 | Overpower hits everything around you. Auto attacks hit 1 more enemy | 1 |
| Enrage | 4 | Being hit makes your next 8 hits do 4% more | 5 |
| Improved Thunder Clap | 4 | Thunder Clap deals 10% more and costs 1 less Rage | 3 |
| Two-Handed Weapon Specialization | 5 | +2% damage with a two-handed weapon | 5 |
| Dual Wield Specialization | 5 | +2% damage with a weapon in each hand | 5 |
| One-Handed Weapon Specialization | 5 | +2% damage with a one-handed weapon | 5 |
| Improved Mortal Strike | 6 | Mortal Strike deals 4% more and is ready 4% sooner | 5 |
| Flurry | 6 | After a crit, your next 3 auto attacks come 6% faster | 5 |
| Improved Defensive Stance | 6 | 2% less damage taken | 2 |
| Sudden Death | 7 | Auto attacks have a 12% chance to make Execute usable on any enemy | 1 |
| Bloodthirst | 7 | Heroic Strike deals 20% more and heals 3% of your health | 1 |
| Shockwave | 7 | Charge stuns everything near where you land for 1 s | 1 |

### The Hunter's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Endurance Training | 1 | Your pet has 5% more health. +1% max health | 5 |
| Lethal Shots | 1 | +1% chance to crit | 5 |
| Survivalist | 1 | +2% max health | 5 |
| Unleashed Fury | 2 | Your pet deals 8% more | 5 |
| Improved Arcane Shot | 2 | Arcane Shot deals 4% more | 5 |
| Improved Serpent Sting | 2 | Serpent Sting deals 6% more | 5 |
| Spirit Bond | 3 | Kills heal 2% of your health | 2 |
| Efficiency | 3 | Everything costs 0.4 less Focus | 5 |
| Clever Traps | 3 | Frost Trap deals 50% more and is ready 15% sooner | 2 |
| Deterrence | 3 | +4% chance to dodge | 1 |
| Ferocity | 4 | Your pet has a 5% chance to crit | 5 |
| Mortal Shots | 4 | Crits deal 5% more | 5 |
| Surefooted | 4 | Enemies avoid 1% fewer of your attacks | 3 |
| Intimidation | 5 | Kill Command stuns for 2 s | 1 |
| Barrage | 5 | Multi-Shot and Volley deal 7% more | 3 |
| Careful Aim | 5 | Aimed Shot and Kill Shot have +6% chance to crit | 3 |
| Counterattack | 5 | Avoiding or blocking an attack strikes back for 80% of an auto attack | 1 |
| Frenzy | 6 | Your pet attacks 8% faster | 5 |
| Ranged Weapon Specialization | 6 | +1.5% damage | 5 |
| Lightning Reflexes | 6 | +1% chance to dodge. +1.5% attack speed | 5 |
| Bestial Wrath | 7 | Your pet deals 25% more. Bestial Wrath empowers 5 more pet attacks | 1 |
| Trueshot Aura | 7 | +4% damage. Aimed Shot has one more charge | 1 |
| Lock and Load | 7 | Damage over time has a 12% chance to ready Explosive Shot | 1 |

### The Mage's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Improved Arcane Missiles | 1 | Arcane Missiles deal 4% more | 5 |
| Improved Fire Blast | 1 | Fire Blast deals 5% more and costs 1 less Mana | 3 |
| Improved Frostbolt | 1 | Frostbolt deals 6% more and gives 3% more Mana | 5 |
| Arcane Concentration | 2 | Auto attacks have a 2% chance to make your next ability free | 5 |
| Ignite | 2 | Crits do 5% of their damage again over time | 5 |
| Frostbite | 2 | Frost Nova stuns for 0.5 s longer | 3 |
| Arcane Meditation | 3 | Your Primary generates 4% more Mana | 3 |
| Critical Mass | 3 | +2% chance to crit | 3 |
| Ice Shards | 3 | Crits deal 4% more | 5 |
| Presence of Mind | 4 | Auto attacks have a 10% chance to ready Pyroblast | 1 |
| Prismatic Cloak | 4 | 2% less damage taken | 2 |
| Improved Scorch | 4 | Fireball deals 8% more | 3 |
| Improved Frost Nova | 4 | Frost Nova deals 30% more and is ready 15% sooner | 2 |
| Arcane Mind | 5 | Hold 4 more Mana. +1% damage | 5 |
| Blast Wave | 5 | Fire Blast bursts on everything near your target | 1 |
| Shatter | 5 | +3% chance to crit slowed enemies | 5 |
| Ice Block | 5 | Once a fight, a killing blow leaves you at 30% health | 1 |
| Netherwind Presence | 6 | +2% attack speed | 3 |
| Fire Power | 6 | +1.5% damage | 5 |
| Master of Elements | 6 | Your Primary generates 4% more Mana | 3 |
| Piercing Ice | 6 | Ice Lance, Cone of Cold and Blizzard deal 5% more | 3 |
| Arcane Power | 7 | +10% damage | 1 |
| Hot Streak | 7 | Crits have a 20% chance to ready Pyroblast | 1 |
| Fingers of Frost | 7 | Frostbolt has a 35% chance to ready Ice Lance | 1 |
| Ice Barrier | 7 | Your shields hold 50% more. +10% damage while a shield is on you | 1 |

### The Rogue's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Malice | 1 | +1% chance to crit | 5 |
| Improved Sinister Strike | 1 | Sinister Strike deals 5% more and costs 2 less Focus | 2 |
| Opportunity | 1 | Garrote and Ambush deal 5% more | 5 |
| Improved Eviscerate | 2 | Eviscerate deals 8% more | 3 |
| Lightning Reflexes | 2 | +1% chance to dodge | 5 |
| Camouflage | 2 | +2% movement speed | 5 |
| Lethality | 3 | Crits deal 4% more | 5 |
| Ruthlessness | 3 | Your Primary generates 4% more Focus | 3 |
| Riposte | 3 | Avoiding or blocking an attack strikes back for 60% of an auto attack | 1 |
| Improved Ambush | 3 | Ambush has +10% chance to crit | 3 |
| Vile Poisons | 4 | +3% damage over time. Envenom deals 5% more | 5 |
| Dual Wield Specialization | 4 | +2% damage with a weapon in each hand | 5 |
| Serrated Blades | 4 | +6% damage over time. Enemies avoid 0.5% fewer of your attacks | 3 |
| Cold Blood | 5 | Ambush and Envenom have +20% chance to crit | 1 |
| Blade Flurry | 5 | Auto attacks hit 1 more enemy. Blade Flurry deals 20% more | 1 |
| Sword Specialization | 5 | Auto attacks have a 1% chance to strike twice | 5 |
| Dirty Deeds | 5 | +8% damage to enemies under a third of their health | 2 |
| Find Weakness | 6 | +2% damage | 3 |
| Aggression | 6 | Sinister Strike and Eviscerate deal 6% more | 3 |
| Deadliness | 6 | +2% damage | 5 |
| Preparation | 6 | Kills take 2 s off every cooldown | 1 |
| Hunger For Blood | 7 | +5% damage for each of your afflictions on an enemy | 1 |
| Adrenaline Rush | 7 | Your Primary generates 25% more Focus | 1 |
| Shadow Dance | 7 | +15% damage to stunned enemies. Ambush has one more charge | 1 |

### The Priest's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Twin Disciplines | 1 | +1% damage | 5 |
| Holy Specialization | 1 | Smite, Holy Nova, Holy Fire and Penance have +3% chance to crit | 5 |
| Spirit Tap | 1 | Your Primary generates 3% more Mana | 5 |
| Improved Power Word: Shield | 2 | Your shields hold 15% more | 3 |
| Divine Fury | 2 | Smite deals 5% more and gives 3% more Mana | 5 |
| Improved Shadow Word: Pain | 2 | Shadow Word: Pain ticks once more | 2 |
| Inner Focus | 3 | Auto attacks have a 10% chance to make your next ability free | 1 |
| Meditation | 3 | Your Primary generates 4% more Mana | 3 |
| Searing Light | 3 | Smite, Holy Nova, Holy Fire and Penance deal 10% more | 2 |
| Improved Mind Blast | 3 | Mind Blast deals 5% more | 5 |
| Mental Agility | 4 | Everything costs 0.5 less Mana | 5 |
| Improved Healing | 4 | Flash Heal is ready 10% sooner | 3 |
| Shadow Weaving | 4 | +1% damage for each of your afflictions on an enemy | 5 |
| Inspiration | 5 | +10% armour | 3 |
| Spirit of Redemption | 5 | Once a fight, a killing blow leaves you at 30% health | 1 |
| Vampiric Embrace | 5 | Heal for 3% of the damage you deal | 1 |
| Shadow Power | 5 | Mind Blast and Shadow Word: Death have +5% chance to crit | 3 |
| Force of Will | 6 | +1% damage. +1% chance to crit | 5 |
| Spiritual Healing | 6 | Your healing does 4% more. +1% damage | 5 |
| Darkness | 6 | +2% damage | 5 |
| Power Infusion | 7 | +12% attack speed. Power Infusion empowers 5 more auto attacks | 1 |
| Surge of Light | 7 | Crits deal 10% more. Crits have a 20% chance to ready Flash Heal | 1 |
| Shadowform | 7 | +8% damage. 5% less damage taken | 1 |

### The Warlock's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Improved Corruption | 1 | Corruption deals 8% more | 5 |
| Demonic Embrace | 1 | +2% max health | 5 |
| Improved Shadow Bolt | 1 | Shadow Bolt has +2% chance to crit | 5 |
| Improved Curse of Agony | 2 | Curse of Agony deals 8% more | 3 |
| Unholy Power | 2 | Your demon deals 6% more | 5 |
| Bane | 2 | Shadow Bolt, Immolate and Soul Fire deal 3% more | 5 |
| Improved Drain Life | 3 | Drain Life deals 5% more and heals 0.5% more of your health | 5 |
| Fel Domination | 3 | Your demon attacks 15% faster | 1 |
| Shadowburn | 3 | Shadowburn deals 20% more | 1 |
| Cataclysm | 3 | Everything costs 0.4 less Mana | 5 |
| Nightfall | 4 | Damage over time has a 6% chance to ready Chaos Bolt and Shadowburn | 2 |
| Master Summoner | 4 | Your demon heals you for 8% of its damage | 2 |
| Improved Immolate | 4 | Immolate deals 6% more | 5 |
| Siphon Life | 5 | Damage over time heals you for 20% of it | 1 |
| Shadow Embrace | 5 | +3% damage for each of your afflictions on an enemy | 5 |
| Demonic Resilience | 5 | 1% less damage taken | 3 |
| Ruin | 5 | Crits deal 15% more | 1 |
| Shadow Mastery | 6 | +5% damage over time. +3% damage | 5 |
| Demonic Tactics | 6 | +1% chance to crit. Your demon has a 2% chance to crit | 5 |
| Emberstorm | 6 | +2% damage | 5 |
| Pandemic | 7 | Damage over time has a 25% chance to crit | 1 |
| Metamorphosis | 7 | +6% damage. +50% armour | 1 |
| Conflagrate | 7 | Immolate explodes on everything near your target | 1 |

### The Paladin's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Divine Strength | 1 | +1% damage | 5 |
| Redoubt | 1 | +1.2% chance to block | 5 |
| Benediction | 1 | Everything costs 0.4 less Mana | 5 |
| Healing Light | 2 | Flash of Light heals 3% more of your health | 3 |
| Toughness | 2 | +2% armour | 5 |
| Improved Judgement | 2 | Judgement deals 5% more and costs 2 less Mana | 2 |
| Consecration | 3 | Consecration ticks 2 more times | 1 |
| Improved Hammer of Justice | 3 | Hammer of Justice stuns for 0.4 s longer | 3 |
| Conviction | 3 | +1% chance to crit | 5 |
| Seal of Command | 3 | Seal of Command deals 25% more | 1 |
| Illumination | 4 | Your Primary generates 3% more Mana | 5 |
| Ardent Defender | 4 | 4% less damage taken under 35% health | 5 |
| Crusade | 4 | +2% damage | 3 |
| Divine Favor | 5 | Flash of Light has one more charge | 1 |
| Reckoning | 5 | +3% chance for Reckoning when you're hit | 5 |
| One-Handed Weapon Specialization | 5 | +2% damage with a one-handed weapon | 5 |
| Two-Handed Weapon Specialization | 5 | +3% damage with a two-handed weapon | 3 |
| Holy Power | 6 | +1.5% damage. Judgement, Holy Wrath, Exorcism and Hammer of Wrath have +3% chance to crit | 5 |
| Blessing of Sanctuary | 6 | 3% less damage taken. Whatever hits you takes 40% of an auto attack | 1 |
| Vengeance | 6 | Crits deal 5% more | 5 |
| Holy Shock | 7 | Judgement deals 20% more and heals 3% of your health | 1 |
| Holy Shield | 7 | +8% chance to block. Avoiding or blocking an attack strikes back for 60% of an auto attack | 1 |
| The Art of War | 7 | Crits have a 15% chance to ready Divine Storm and Exorcism | 1 |

### The Shaman's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Concussion | 1 | Lightning Bolt, Chain Lightning, Flame Shock and Earth Shock deal 2% more | 5 |
| Ancestral Knowledge | 1 | Hold 4 more Mana | 5 |
| Improved Healing Wave | 1 | Your healing does 4% more | 5 |
| Convection | 2 | Everything costs 0.4 less Mana | 5 |
| Thundering Strikes | 2 | +1% chance to crit | 5 |
| Totemic Focus | 2 | Magma Totem, Healing Stream Totem and Earthbind Totem cost 1 less Mana | 5 |
| Elemental Focus | 3 | Auto attacks have a 10% chance to make your next ability free | 1 |
| Call of Flame | 3 | Flame Shock and Magma Totem deal 8% more | 3 |
| Improved Lightning Shield | 3 | Whatever hits you takes 20% of an auto attack | 3 |
| Ancestral Healing | 3 | +10% armour | 3 |
| Call of Thunder | 4 | Lightning Bolt and Chain Lightning have +2% chance to crit | 5 |
| Improved Fire Totems | 4 | Searing Totem deals 12% more | 2 |
| Flurry | 4 | After a crit, your next 3 auto attacks come 6% faster | 5 |
| Healing Grace | 4 | 4% less damage taken under 35% health | 3 |
| Elemental Fury | 5 | Crits deal 15% more | 1 |
| Storm Reach | 5 | Chain Lightning hits 1 more enemy | 2 |
| Elemental Weapons | 5 | +4% auto attack damage. +5% damage over time | 3 |
| Restorative Totems | 5 | Healing Stream Totem heals 0.4% more of your health | 5 |
| Lightning Mastery | 6 | +1% damage. Lightning Bolt and Chain Lightning deal 3% more and cost 0.5 less Mana | 5 |
| Weapon Mastery | 6 | +1% damage. +3% auto attack damage | 5 |
| Purification | 6 | Your healing does 3% more. +2% damage | 5 |
| Lightning Overload | 7 | Chain Lightning deals 15% more | 1 |
| Maelstrom Weapon | 7 | Auto attacks have a 15% chance to ready Lava Burst | 1 |
| Earth Shield | 7 | 8% less damage taken. Heal for 3% of the damage you deal | 1 |

### The Druid's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Ferocity | 1 | Everything costs 0.5 less Rage or Focus | 5 |
| Thick Hide | 1 | +3% armour | 5 |
| Furor | 1 | Pounce gives 5% more Rage or Focus | 5 |
| Feral Aggression | 2 | Claw and Mangle deal 3% more | 5 |
| Primal Fury | 2 | Your Primary generates 6% more Rage or Focus | 2 |
| Feral Instinct | 2 | Swipe deals 5% more | 5 |
| Sharpened Claws | 3 | +2% chance to crit | 3 |
| Infected Wounds | 3 | Claw and Mangle slow for 2 s | 3 |
| Improved Healing Touch | 3 | Frenzied Regeneration is ready 4% sooner | 5 |
| Improved Shred | 4 | Shred deals 12% more | 2 |
| Savage Fury | 4 | Rake, Rip and Mangle deal 8% more | 2 |
| King of the Jungle | 4 | Being hit makes your next 8 hits do 5% more | 3 |
| Omen of Clarity | 4 | Auto attacks have a 10% chance to make your next ability free | 1 |
| Predatory Instincts | 5 | Crits deal 4% more | 3 |
| Improved Mangle | 5 | Mangle is ready 8% sooner and costs 1 less Rage or Focus | 3 |
| Survival Instincts | 5 | Once a fight, a killing blow leaves you at 30% health | 1 |
| Gift of Nature | 5 | Your healing does 4% more | 5 |
| Heart of the Wild | 6 | +2% damage | 5 |
| Tooth and Claw | 6 | +3% auto attack damage. +1% damage | 5 |
| Protector of the Pack | 6 | 1.5% less damage taken | 3 |
| Leader of the Pack | 7 | +5% chance to crit. Heal for 2% of the damage you deal | 1 |
| Pulverize | 7 | Mangle bursts on everything near your target | 1 |
| Tree of Life | 7 | +8% max health. +5% damage. 4% less damage taken | 1 |

### The Death Knight's talents

| Talent | Row | Effect | Ranks |
|---|---|---|---|
| Blade Barrier | 1 | 1% less damage taken | 5 |
| Improved Icy Touch | 1 | Frost Strike and Hungering Cold deal 5% more | 3 |
| Ravenous Dead | 1 | Your ghoul deals 8% more | 3 |
| Bladed Armor | 2 | +1% damage | 5 |
| Two-Handed Weapon Specialization | 2 | +3% damage with a two-handed weapon | 2 |
| Nerves of Cold Steel | 2 | +2% damage with a weapon in each hand | 3 |
| Outbreak | 2 | Plague Strike deals 10% more | 3 |
| Dark Conviction | 3 | +1% chance to crit | 5 |
| Black Ice | 3 | Frost Strike, Howling Blast, Plague Strike and Hungering Cold deal 5% more | 5 |
| Necrosis | 3 | +3% auto attack damage | 5 |
| Improved Rune Tap | 4 | Death Strike is ready 8% sooner | 3 |
| Killing Machine | 4 | Auto attacks have a 3% chance to make your next ability free | 5 |
| Epidemic | 4 | Plague Strike ticks once more | 2 |
| Bloody Vengeance | 5 | Crits deal 5% more | 3 |
| Improved Death Strike | 5 | Death Strike deals 15% more and has +5% chance to crit | 2 |
| Rime | 5 | Obliterate has a 15% chance to ready Howling Blast | 3 |
| Unholy Blight | 5 | Plague Strike’s disease takes hold of everything near your target | 1 |
| Will of the Necropolis | 6 | 5% less damage taken under 35% health | 3 |
| Abomination's Might | 6 | +2% damage | 2 |
| Merciless Combat | 6 | +8% damage to enemies under a third of their health | 2 |
| Desolation | 6 | +1% damage | 5 |
| Dancing Rune Weapon | 7 | Auto attacks have a 15% chance to strike twice | 1 |
| Howling Blast | 7 | Howling Blast has one more charge | 1 |
| Sudden Doom | 7 | Auto attacks have a 12% chance to ready Death Coil | 1 |

## Gear
The Warrior wears **plate**, the Hunter **leather** and the Mage **cloth**. **Every drop is made for your class**
(2026-12-15: other classes' gear no longer drops; any already in a bag shows a red ✕ and "Warrior only", "Hunter only"
or "Mage only" on its card, and can't be worn). **Drops fill in your set:** each kind of piece you don't yet hold (worn
or in the bag, or picked up this run) in the class of the item dropping is **3×** as likely, so a tier's pieces come
in before the next tier's (`LOOT.missing`, `haveOf`). **What you hold already drops far less** (Steve 2026-12-30, picking "Double the suits, fewer repeats"): of a level's two suits, and of the kinds of weapon you can use, one you have neither on nor in your bag comes first, and a kind of piece you hold both of is a quarter as likely (`LOOT.again`, `heldOf`). **Helms and shoulders come later**, as WoW's (Steve 2026-12-18): none drop, nor are a quest's reward, before level **20** (`KIND_LEVEL`), so the first two sets are four armour pieces and the weapons. Below level **6**, a quest's rewards (all three on offer) are always pieces of the first
class (Recruit's, Scouting, Linen) you don't yet hold, while any are missing (`LOOT.starterBelow`). The Character screen
shows the set to collect under your level: your level's class and how many of the kinds that drop for you then you
hold in it or better ("Iron set 5/8", green when full; `setProgress`). The Warrior's weapons are swords, axes, maces, polearms, daggers, fist weapons and
shields; the Hunter's bows, crossbows, guns and quivers; the Mage's staves, wands and off-hand orbs. The Rogue shares the
Hunter's leather and the Warrior's one-handed weapons (a card names every class that can use it: "Warrior or
Rogue only"); her drops are leather and one-handed weapons. Leather's classes: Scouting, Forest Leather, Insignia, Glyphed, Heraldic, Wicked Leather, a new one every ten levels as plate's. Cloth's:

| Cloth class | Item levels |
|---|---|
| Linen | 1–10 |
| Shimmering | 11–20 |
| Black Mageweave | 21–30 |
| Windchaser | 31–40 |
| Imperial Red | 41–50 |
| Arcane | 51–60 |

The Mage, Priest and Warlock share these; their own looks begin with Tier 0.

The Shaman's **mail** (80% of plate's armour), after WoW's mail:

| Mail class | Item levels |
|---|---|
| Light Mail | 1–10 |
| Chainmail | 11–20 |
| Scalemail | 21–30 |
| Turtle Scale | 31–40 |
| Ebonhold | 41–50 |
| Bloodlust | 51–60 |

**Attributes by class:** each class's main attribute gives **1% damage** a point (the Warrior's Strength, the Hunter's
Agility, the Mage's Intellect) and grows by 3 a level; the other grows by 1 and does far less (a Warrior's Agility: 0.2% crit and 0.1% dodge;
a Hunter's Strength: 0.2% damage). A Hunter's Agility also gives 0.15% crit and 0.08% dodge. A Warrior's, Paladin's or Death Knight's Strength gives 0.07% crit and 0.05% parry (crit since 2026-12-25: without it their damage fell from 40% of a Mage's in Molten Core to 20% in Icecrown, as crit past 100% makes crits bigger; now about half throughout, for their plate). Stamina (2 health) and
Spirit (regen) are the same for both.

**Item tiers** (Steve 2026-12-23):

| Tier | What it is | From |
|---|---|---|
| Uncommon (green) | one suffix | level 1 |
| Rare (blue) | two suffixes, a name of its own, 1.5× a green's points | level 1 |
| Epic (purple) | a better rare: two suffixes, 1.75× a green's points; no effect on skills (Standalone epics, below) | level 1 |
| Set piece (blue for Tier 0, purple above) | one of your class's sets; enough worn change your skills (Class sets, below) | level 52, dungeons; from Tier 0.5 level 60, dungeons and raids |
| Legendary (orange) | not in the game: WoW had only a handful, so few, and later | end game |

An item has a kind (an armour piece, a one-handed weapon, a shield or a two-handed weapon), an item level, a **class** by its
item level, a base, and suffixes. Item levels: from two below the quest level (yours, within the zone's band) up to five above that, at most 60 (`rollItem` in loot.ts).

**Slots:** eight armour pieces, WoW's (helm, shoulders, chest, bracers, gloves, belt, leggings, boots), always worn, and the weapon slots of
the three fighting styles: **main hand**, **off hand**, **shield** and **two-handed**. A one-handed weapon goes in
either hand. Only the style in use counts its weapons (armour always counts).

**Classes**, a new one every ten item levels, each with its own look on the warrior (below) and its own name:

| Class | Item levels |
|---|---|
| Recruit's | 1–10 |
| Outrunner's | 11–20 |
| Heavy Mithril | 21–30 |
| Ornate Mithril | 31–40 |
| Imperial Plate | 41–50 |
| Warleader's | 51–60 |

(The Death Knight's own at 51–60 are the Acherus Knight's, WoW's first suit for him.)

These are the greens' suits; the blues' are more famous ones ("The suits by level", below). Every item goes by its name in WoW
(`src/engine/gearNames.ts`), a green's with its suffix ("Imperial Plate Helm of the Bear"); spears are two-handed only.

**Bases:** armour pieces and shields have **armour** = share × 8 × 1.5^((pace(item level) − 1) / 6), rounded; shares: chest
0.85, leggings 0.65, helm and shoulders 0.5, gloves, belt and boots 0.4, bracers 0.3 (4 for all eight, as WoW shares it out), shield 1.2 (counted only in the weapon and shield
style). Weapons have a **damage** rating = 10 × 1.5^((pace(item level) − 1) / 6). Everything you deal is multiplied by the
square root of your weapon's rating over the rating of a weapon of your level (between ×0.6 and ×1.3; dual wield
averages the two blades), so an old weapon falls behind as you level and a new class is a real upgrade. With no main
hand weapon he fights with his own sword (rating 10) and shield.

**Armour** cuts a hit by armour / (armour + 128 × 1.5^((attacker level − 1) / 6)): a full set of your level's armour
takes off about a fifth.

**Suffixes** give attributes: an item has `1 + round(0.6 × pace(item level))` points (helm, chest and leggings ×0.9, shoulders, gloves, belt and boots ×0.7, bracers ×0.5: six items' worth for all eight; one-handed weapons and shields ×1.3,
two-handed weapons ×2.6, so every style's weapons add up to the same), split between the suffix's attributes (35–65%
to the first). One pool for armour and weapons:

| Suffix | Stats |
|---|---|
| of Strength | Strength |
| of Stamina | Stamina |
| of Agility | Agility |
| of Spirit | Spirit |
| of the Bear | Strength, Stamina |
| of the Tiger | Strength, Agility |
| of the Monkey | Agility, Stamina |
| of the Boar | Strength, Spirit |
| of the Whale | Stamina, Spirit |
| of the Wolf | Agility, Spirit |

The Mage's gear (cloth, staves, wands, orbs) has its own pool, the same with **Intellect** for Strength (Strength never
comes on her gear, Intellect only on hers):

| Suffix | Stats |
|---|---|
| of Intellect | Intellect |
| of the Eagle | Intellect, Stamina |
| of the Falcon | Intellect, Agility |
| of the Owl | Intellect, Spirit |

(and of Stamina, of Agility, of Spirit, of the Monkey, of the Whale and of the Wolf, as above).

| Attribute | One point gives |
|---|---|
| Strength | +1% damage |
| Stamina | +2 max health |
| Agility | +0.4% chance to crit |
| Spirit | Health comes back 3% faster (and a little sooner) |

**Blues:** a blue has **two different suffixes**
(each with half of 1.5× a green's points) and a name of its own: its class's word and a word for the piece
("Gravewatch Helm", "Bonesplitter"). Blues show in blue (names, icon frames, beam, sky trail) and go only if you Sell
all.

Items saved before plate keep their slot (the old weapon slot is the main hand), item level and attribute points, and
get their class's base. Items from the brief spell of direct stats (9 December) turn back into attributes (Damage →
Strength, Health, Armour, Damage reduction and Block → Stamina, Crit and Attack speed → Agility, Regen → Spirit).

## Standalone epics
Steve 2026-12-23: "Standalone epics are just better rares", "Include standalone epics in 1-60, but obviously are rarer than rares". From level 1, one in ten of the drops that would be a blue
(`LOOT.epicShare`). Two suffixes and a name of its own as a blue's, with **1.75×** a green's points (`LOOT.epic`; always at least one more than a blue's), and the look of its class. They show in purple, with the banner and sound of a set piece. They aren't part of a set and
can drop more than once (`isSetPiece` tells the two apart).

## Class sets (from level 50)
Each class but the Death Knight has **thirteen sets**, eight pieces of armour each (`SETS` in `loot.ts`), and never a weapon, shield, quiver or orb, as in WoW (Steve 2026-12-28: "Also remove weapons, shields, quivers and orbs made up"; the 254 there were went).
What goes in the hands is a boss's own (Bosses' own loot, below), as good at each tier as its set's pieces. WoW's **Tier 0 is the set of levels 50 to 60**; the rest come only from **the
bosses of dungeons and raids**: Tier 0.5 at level 60 from the old world's last nine dungeons, picked harder, then set after set along the road of dungeons and raids (Steve 2026-12-24: "have progression match wows"; the table under Dungeons and raids; "Do a census of all
tiers from vanilla and build them", "Put them in the game every 10 rifts", "build armour tiers for outland and northrend, and add set bonuses", "No epic sets to come from questing,
although it can drop standalone epics"). Tier 0's pieces are blue, the others' purple; what sets them apart is that **wearing enough of one changes
your skills** (`BONUSES` in `src/engine/sets.ts`; Steve 2026-12-23: "The change in abilities comes from set pieces").

**The Death Knight has four: Tiers 7 to 10**, as WoW's Death Knight has none before (Steve 2026-12-25: "don't invent tiers"; `hasSet`, `tiersOf`). Before Tier 7 he gets WoW's plate of no class's set where others
get their set's pieces (Steve 2026-12-30: "Yes, every slot in every tier"; `PLATE`, `bossLoot.ts`): eight pieces a tier, one a slot, purple, as strong as the set's, without bonuses, at the same odds, and the same token, good for any of them. Which and whose: `docs/set-drops.md`.
The place is called by its level, or Harder the second time round, not by a tier (`stepTier`).
His achievements, collections, wardrobe and count on the character select are of those four (`achievementsOf`).

All go by WoW's own names, a letter or a word changed only where it can't be (Steve 2026-12-23): Cenarion for Cenarion and Stormsage for Stormrage, whose names are
characters of WoW's. Tier 9's are named after characters too. Tier 7 has WoW's Valorous before it, being Tier 3's sets again. WoW's Tier 2.5 has no gloves, bracers or belt, nor Tiers 4, 5 and 7 to 10 bracers or belts, nor most of Tiers 4 to 10 boots, so ours are named with the rest of their set. Pieces saved under the old names are renamed as they load (`WERE`); a set's weapon from before becomes a boss's of WoW's, of its kind and tier, as strong as it was (`SET_ARMS`, `renames.ts`).

**Tier 0** (levels 50 to 60), 3 and 6 pieces; its look is the class's own of item levels 51 to 60 (Gear, below):

| Class | Set | 3 pieces | 6 pieces |
|---|---|---|---|
| Warrior | Battlegear of Valor | Cleave strikes twice | Thunder Clap leaves the ground burning |
| Hunter | Beaststalker Armor | Arcane Shot leaves the ground burning | Aimed Shot drags enemies in to your target |
| Mage | Magister's Regalia | Fire Blast strikes twice | Flamestrike drags enemies in to its middle |
| Rogue | Shadowcraft Armor | Sinister Strike heals you | Blade Flurry bursts over everything round you |
| Priest | Vestments of the Devout | Mind Blast strikes twice | Shadow Word: Death strikes twice |
| Warlock | Dreadmist Raiment | Shadow Bolt fouls the ground | Seed of Corruption heals you |
| Paladin | Lightforge Armor | Judgement heals you | Divine Storm strikes twice |
| Shaman | The Elements | Lightning Bolt strikes twice | Lava Burst drags enemies in to your target |
| Druid | Wildheart Raiment | Claw heals you | Swipe drags enemies in to you |

**Tier 0.5** (the last nine dungeons at level 60), 3 and 6 pieces. As in WoW it is its class's Tier 0 look in other colours, taken from
WoW's set (`scripts/tier05.py`, `public/models/coats/`): blue and gold for the Warrior (Heroism), silver and plum for the Paladin
(Soulforge), midnight blue for the Rogue (Darkmantle), red and brown for the Hunter (Beastmaster), green and violet for the Druid
(Feralheart), violet for the Mage (Sorcerer's), yellow and rose for the Priest (Virtuous), sea green and bone for the Warlock (Deathmist),
brick red and orange for the Shaman (Five Thunders):

| Class | Set | 3 pieces | 6 pieces |
|---|---|---|---|
| Warrior | Battlegear of Heroism | Heroic Leap leaves the ground burning | Bladestorm drags enemies in to you |
| Hunter | Beastmaster Armor | Explosive Shot leaves the ground burning | Chimera Shot bursts over everything near your target |
| Mage | Sorcerer's Regalia | Cone of Cold strikes twice | Meteor leaves the ground molten |
| Rogue | Darkmantle Armor | Shadowstep bursts over everything where you appear | Killing Spree heals you |
| Priest | Vestments of the Virtuous | Penance bursts over everything near your target | Mind Sear drags enemies in to its middle |
| Warlock | Deathmist Raiment | Chaos Bolt leaves the ground burning | Corruption takes hold of everything near your target |
| Paladin | Soulforge Armor | Crusader Strike bursts over everything near your target | Avenging Wrath erupts all round you |
| Shaman | The Five Thunders | Thunderstorm strikes twice | Earthquake drags enemies in to its middle |
| Druid | Feralheart Raiment | Wild Charge bursts over everything where you land | Berserk drags enemies in to you |

**Tier 1** (Molten Core), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Battlegear of Might | Rend takes hold of everything near your target | Mortal Strike splits the ground, and it burns | Whirlwind drags enemies in to you |
| Hunter | Giantstalker Armor | Serpent Sting leaves a pool of venom | Aimed Shot splinters into everything near your target | Explosive Shot goes off twice |
| Mage | Arcanist Regalia | Fireball takes hold of everything near your target | Blizzard drags enemies in to its middle | Flamestrike strikes twice |
| Rogue | Nightslayer Armor | Garrote takes hold of everything near your target | Blade Flurry leaves a pool of burning blood | Envenom bursts over everything near your target |
| Priest | Vestments of Prophecy | Shadow Word: Pain takes hold of everything near your target | Devouring Plague fouls the ground | Halo rings out twice |
| Warlock | Felheart Raiment | Immolate explodes on everything near your target | Curse of Agony takes hold of everything near your target | Seed of Corruption bursts twice |
| Paladin | Lawbringer Armor | Consecration erupts as it is laid | Avenger's Shield leaves the ground burning | Divine Storm drags enemies in to you |
| Shaman | The Earthfury | Flame Shock takes hold of everything near your target | Lava Burst leaves the ground molten | Magma Totem erupts as it is planted |
| Druid | Cenarion Raiment | Rake takes hold of everything near your target | Mangle heals you | Thrash leaves the ground thick with thorns |

**Tier 2** (Onyxia's Lair and Blackwing Lair), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Battlegear of Wrath | Thunder Clap strikes twice | Heroic Leap bursts over everything where you land | Mortal Strike bursts over everything near your target |
| Hunter | Dragonstalker Armor | Disengage leaves the ground burning | Serpent Sting bursts over everything near your target | Aimed Shot leaves the ground burning |
| Mage | Netherwind Regalia | Fire Blast bursts over everything near your target | Cone of Cold leaves the ground frozen | Meteor drags enemies in to its middle |
| Rogue | Bloodfang Armor | Sinister Strike bursts over everything near your target | Shadowstep leaves the ground burning with shadow | Killing Spree leaves a pool of burning blood |
| Priest | Vestments of Transcendence | Mind Blast bursts over everything near your target | Shadow Word: Pain bursts over everything near your target | Halo drags enemies in to you |
| Warlock | Nemesis Raiment | Shadow Bolt bursts over everything near your target | Corruption fouls the ground | Inferno drags enemies in to its middle |
| Paladin | Judgement Armor | Judgement bursts over everything near your target | Exorcism leaves the ground burning | Divine Storm heals you |
| Shaman | The Ten Storms | Lightning Bolt bursts over everything near your target | Flame Shock bursts over everything near your target | Earthquake bursts as it begins |
| Druid | Stormrage Raiment | Claw bursts over everything near your target | Swipe heals you | Wild Charge leaves the ground thick with thorns |

**Tier 2.5** (Zul'Gurub and Ahn'Qiraj), 3 and 5 pieces, as WoW's:

| Class | Set | 3 pieces | 5 pieces |
|---|---|---|---|
| Warrior | Conqueror's Battlegear | Whirlwind strikes twice | Bladestorm erupts all round you |
| Hunter | Striker's Garb | Chimera Shot leaves a pool of venom | Explosive Shot drags enemies in to its middle |
| Mage | Enigma Vestments | Fireball bursts over everything near your target | Flamestrike leaves the ground burning |
| Rogue | Deathdealer's Embrace | Blade Flurry drags enemies in to you | Envenom leaves a cloud of poison |
| Priest | Garments of the Oracle | Shadow Word: Death bursts over everything near your target | Penance leaves the ground burning |
| Warlock | Doomcaller's Attire | Chaos Bolt bursts over everything near your target | Seed of Corruption drags enemies in to its middle |
| Paladin | Avenger's Battlegear | Avenger's Shield bursts over everything near your target | Consecration drags enemies in to you |
| Shaman | Stormcaller's Garb | Thunderstorm drags enemies in to your target | Flame Shock leaves the ground burning |
| Druid | Genesis Raiment | Thrash drags enemies in to you | Mangle bursts over everything near your target |

**Tier 3** (Naxxramas), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Dreadnaught's Battlegear | Cleave leaves the ground burning | Rend bursts over everything near your target | Bladestorm strikes twice |
| Hunter | Cryptstalker Armor | Arcane Shot bursts over everything near your target | Aimed Shot strikes twice | Chimera Shot strikes twice |
| Mage | Frostfire Regalia | Fire Blast leaves the ground burning | Blizzard bursts twice | Meteor strikes twice |
| Rogue | Bonescythe Armor | Garrote bursts over everything near your target | Shadowstep strikes twice | Killing Spree bursts over everything near your target |
| Priest | Vestments of Faith | Devouring Plague bursts over everything near your target | Mind Blast fouls the ground | Penance strikes twice |
| Warlock | Plagueheart Raiment | Immolate leaves the ground burning | Drain Life heals you | Inferno strikes twice |
| Paladin | Redemption Armor | Seal of Command bursts over everything near your target | Crusader Strike leaves the ground burning | Avenging Wrath erupts twice |
| Shaman | The Earthshatterer | Magma Totem drags enemies in to it | Lava Burst bursts over everything near your target | Earthquake strikes twice |
| Druid | Dreamwalker Raiments | Rake leaves the ground thick with thorns | Swipe strikes twice | Berserk erupts all round you |

**Tier 4** (Outland's dungeons, Karazhan, Gruul's and Magtheridon's lairs), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Warbringer Battlegear | Heroic Strike bursts over everything near your target | Mortal Strike heals you | Thunder Clap drags enemies in to you |
| Hunter | Demon Stalker Armor | Arcane Shot strikes twice | Serpent Sting takes hold of everything near your target | Chimera Shot drags enemies in to your target |
| Mage | Aldor Regalia | Fire Blast heals you | Cone of Cold erupts all round you | Flamestrike heals you |
| Rogue | Netherblade | Sinister Strike strikes twice | Blade Flurry erupts all round you | Envenom strikes twice |
| Priest | Incarnate Regalia | Mind Blast heals you | Shadow Word: Death drags enemies in to your target | Halo erupts all round you |
| Warlock | Voidheart Raiment | Shadow Bolt strikes twice | Corruption bursts over everything near your target | Inferno heals you |
| Paladin | Justicar Battlegear | Judgement strikes twice | Exorcism bursts over everything near your target | Divine Storm erupts all round you |
| Shaman | Cyclone Regalia | Lightning Bolt heals you | Flame Shock heals you | Thunderstorm bursts over everything near your target |
| Druid | Malorne Harness | Claw strikes twice | Mangle drags enemies in to your target | Thrash heals you |

**Tier 5** (Serpentshrine and the Eye), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Destroyer Battlegear | Heroic Strike strikes twice | Cleave heals you | Heroic Leap drags enemies in to where you land |
| Hunter | Rift Stalker Armor | Arcane Shot drags enemies in to your target | Disengage erupts all round you | Explosive Shot heals you |
| Mage | Tirisfal Regalia | Fire Blast drags enemies in to your target | Fireball heals you | Blizzard bursts over everything round it |
| Rogue | Deathmantle | Garrote heals you | Shadowstep drags enemies in to your target | Blade Flurry heals you |
| Priest | Avatar Regalia | Shadow Word: Pain fouls the ground | Mind Blast drags enemies in to your target | Penance heals you |
| Warlock | Corruptor Raiment | Immolate takes hold of everything near your target | Curse of Agony bursts over everything near your target | Chaos Bolt heals you |
| Paladin | Crystalforge Battlegear | Crusader Strike heals you | Avenger's Shield drags enemies in to your target | Consecration heals you |
| Shaman | Cataclysm Regalia | Flame Shock strikes twice | Lava Burst heals you | Earthquake heals you |
| Druid | Nordrassil Harness | Rake bursts over everything near your target | Swipe leaves the ground thick with thorns | Wild Charge drags enemies in to where you land |

**Tier 6** (Hyjal, the Black Temple, Zul'Aman and the Sunwell), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Onslaught Battlegear | Cleave erupts all round you | Mortal Strike strikes twice | Whirlwind heals you |
| Hunter | Gronnstalker's Armor | Serpent Sting strikes twice | Aimed Shot heals you | Chimera Shot heals you |
| Mage | Tempest Regalia | Fireball strikes twice | Cone of Cold drags enemies in to you | Meteor heals you |
| Rogue | Slayer's Armor | Sinister Strike leaves a pool of burning blood | Envenom drags enemies in to your target | Killing Spree drags enemies in to your target |
| Priest | Absolution Regalia | Shadow Word: Death fouls the ground | Devouring Plague takes hold of everything near your target | Penance drags enemies in to your target |
| Warlock | Malefic Raiment | Shadow Bolt heals you | Immolate strikes twice | Seed of Corruption fouls the ground |
| Paladin | Lightbringer Battlegear | Judgement leaves the ground burning | Exorcism heals you | Avenging Wrath drags enemies in to you |
| Shaman | Skyshatter Regalia | Lightning Bolt leaves the ground crackling | Magma Totem strikes twice | Thunderstorm heals you |
| Druid | Thunderheart Harness | Claw leaves the ground thick with thorns | Mangle leaves the ground thick with thorns | Berserk heals you |

**Tier 7** (Northrend's dungeons and first raids), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Valorous Dreadnaught Battlegear | Heroic Strike leaves the ground burning | Rend leaves a pool of burning blood | Bladestorm heals you |
| Hunter | Valorous Cryptstalker Battlegear | Disengage heals you | Arcane Shot heals you | Explosive Shot drags enemies in to its middle and leaves the ground burning |
| Mage | Valorous Frostfire Garb | Fireball leaves the ground burning | Cone of Cold heals you | Blizzard heals you |
| Rogue | Valorous Bonescythe Battlegear | Sinister Strike heals you | Garrote leaves a pool of burning blood | Blade Flurry strikes twice |
| Priest | Valorous Garb of Faith | Shadow Word: Pain heals you | Devouring Plague heals you | Mind Sear strikes twice |
| Warlock | Valorous Plagueheart Garb | Corruption heals you | Curse of Agony fouls the ground | Chaos Bolt strikes twice |
| Paladin | Valorous Redemption Battlegear | Crusader Strike strikes twice | Seal of Command heals you | Divine Storm leaves the ground burning |
| Shaman | Valorous Earthshatter Garb | Flame Shock drags enemies in to your target | Lava Burst strikes twice | Thunderstorm leaves the ground crackling |
| Druid | Valorous Dreamwalker Battlegear | Rake heals you | Thrash strikes twice | Wild Charge strikes twice |
| Death Knight | Scourgeborne Battlegear | Plague Strike heals you | Death Coil strikes twice | Howling Blast drags enemies in to its middle |

**Tier 8** (Ulduar), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Siegebreaker Battlegear | Thunder Clap heals you | Mortal Strike drags enemies in to your target | Heroic Leap strikes twice |
| Hunter | Scourgestalker Battlegear | Serpent Sting drags enemies in to your target | Aimed Shot bursts over everything near your target and leaves the ground burning | Chimera Shot drags enemies in to your target and strikes twice |
| Mage | Kirin Tor Garb | Fireball drags enemies in to your target and leaves the ground burning | Blizzard drags enemies in to its middle and heals you | Flamestrike drags enemies in to its middle and strikes twice |
| Rogue | Terrorblade Battlegear | Sinister Strike drags enemies in to your target | Envenom heals you | Killing Spree strikes twice |
| Priest | Sanctification Garb | Mind Blast strikes twice and fouls the ground | Shadow Word: Death heals you | Halo drags enemies in to you and strikes twice |
| Warlock | Deathbringer Garb | Shadow Bolt drags enemies in to your target | Immolate heals you | Inferno bursts over everything round it |
| Paladin | Aegis Battlegear | Judgement drags enemies in to your target | Avenger's Shield strikes twice | Consecration strikes twice |
| Shaman | Worldbreaker Garb | Lightning Bolt drags enemies in to your target | Magma Totem drags enemies in to its middle and heals you | Earthquake drags enemies in to its middle and strikes twice |
| Druid | Nightsong Battlegear | Claw drags enemies in to your target | Swipe erupts all round you | Berserk strikes twice |
| Death Knight | Darkruned Battlegear | Frost Strike drags enemies in to your target | Death Strike drags enemies in to your target and strikes twice | Army of the Dead strikes twice |

**Tier 9** (the Trial of the Crusader), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Wrynn's Battlegear | Rend heals you | Whirlwind drags enemies in to you and strikes twice | Heroic Leap bursts over everything where you land and leaves the ground burning |
| Hunter | Windrunner's Battlegear | Arcane Shot strikes twice and leaves the ground burning | Serpent Sting heals you | Aimed Shot drags enemies in to your target and strikes twice |
| Mage | Khadgar's Regalia | Fire Blast strikes twice and leaves the ground burning | Cone of Cold drags enemies in to you and strikes twice | Meteor drags enemies in to its middle and leaves the ground molten |
| Rogue | VanCleef's Battlegear | Envenom bursts over everything near your target | Shadowstep heals you | Blade Flurry drags enemies in to you and strikes twice |
| Priest | Velen's Regalia | Shadow Word: Pain takes hold of everything near your target and heals you | Devouring Plague bursts over everything near your target and fouls the ground | Penance drags enemies in to your target and strikes twice |
| Warlock | Kel'Thuzad's Regalia | Corruption takes hold of everything near your target and heals you | Chaos Bolt drags enemies in to your target | Seed of Corruption drags enemies in to its middle and strikes twice |
| Paladin | Turalyon's Battlegear | Crusader Strike drags enemies in to your target | Exorcism drags enemies in to your target | Avenging Wrath heals you |
| Shaman | Nobundo's Regalia | Flame Shock takes hold of everything near your target and heals you | Magma Totem heals you | Lava Burst drags enemies in to your target and leaves the ground molten |
| Druid | Malfurion's Battlegear | Rake takes hold of everything near your target and heals you | Mangle strikes twice | Thrash drags enemies in to you and strikes twice |
| Death Knight | Thassarian's Battlegear | Plague Strike takes hold of everything near your target and heals you | Obliterate strikes twice | Howling Blast drags enemies in to its middle and strikes twice |

**Tier 10** (Icecrown Citadel), 2, 4 and 6 pieces:

| Class | Set | 2 pieces | 4 pieces | 6 pieces |
|---|---|---|---|---|
| Warrior | Ymirjar Lord's Battlegear | Cleave drags enemies in to you and heals you | Mortal Strike strikes twice and leaves the ground burning | Bladestorm drags enemies in to you and strikes twice |
| Hunter | Ahn'Kahar Blood Hunter's Battlegear | Serpent Sting takes hold of everything near your target and leaves a pool of venom | Explosive Shot drags enemies in to its middle and strikes twice | Chimera Shot strikes twice and heals you |
| Mage | Bloodmage's Regalia | Fireball takes hold of everything near your target and leaves the ground burning | Blizzard drags enemies in to its middle and strikes twice | Meteor strikes twice and leaves the ground molten |
| Rogue | Shadowblade's Battlegear | Garrote takes hold of everything near your target and heals you | Envenom strikes twice and leaves a cloud of poison | Killing Spree drags enemies in to your target and strikes twice |
| Priest | Crimson Acolyte's Regalia | Mind Blast drags enemies in to your target and heals you | Shadow Word: Death strikes twice and fouls the ground | Halo strikes twice and leaves the ground burning |
| Warlock | Dark Coven's Regalia | Curse of Agony takes hold of everything near your target and fouls the ground | Chaos Bolt strikes twice and leaves the ground burning | Inferno drags enemies in to its middle and strikes twice |
| Paladin | Lightsworn Battlegear | Judgement strikes twice and leaves the ground burning | Avenger's Shield drags enemies in to your target and leaves the ground burning | Divine Storm drags enemies in to you and strikes twice |
| Shaman | Frost Witch's Regalia | Lightning Bolt strikes twice and leaves the ground crackling | Thunderstorm drags enemies in to your target and strikes twice | Earthquake drags enemies in to its middle and heals you |
| Druid | Lasherweave Battlegear | Claw strikes twice and leaves the ground thick with thorns | Swipe drags enemies in to you and strikes twice | Berserk drags enemies in to you and strikes twice |
| Death Knight | Scourgelord's Battlegear | Frost Strike strikes twice and leaves the ground frozen | Death Coil drags enemies in to your target and strikes twice | Army of the Dead drags enemies in to you and strikes twice |

- **What counts:** the armour, a bow, staff, quiver or orb, and the weapons of the style in use. Only your own class's
  set. Each set counts its own pieces, so some of both can both work. An item's card names its set, how many you
  wear, and the bonuses, the working ones in green.
- **The skills** are ones on each class's suggested buttons at level 60 (`SUGGESTED`), and a bonus works only when its
  skill is used and lands. Damage is at the skill's own rank.
- **How each kind works** (numbers in `BONUSES`; the later tiers' hit harder): *takes hold of everything* spreads the skill's damage over time to
  all within 5 to 6 m; *burning ground* (venom, thorns, blood) lasts 5 ticks, 0.8 s apart, over 3 to 4 m; *twice* is a
  second, weaker burst about half a second later; *drags in* pulls all within 7 to 8 m to the middle, never a boss;
  Mangle heals 5% of your most health, Killing Spree 20%.

| Class | Tier 0's pieces |
|---|---|
| Warrior | Helm of Valor, Spaulders of Valor, Breastplate of Valor, Bracers of Valor, Gauntlets of Valor, Belt of Valor, Legplates of Valor, Boots of Valor |
| Hunter | Beaststalker's Cap, Beaststalker's Mantle, Beaststalker's Tunic, Beaststalker's Bindings, Beaststalker's Gloves, Beaststalker's Belt, Beaststalker's Pants, Beaststalker's Boots |
| Mage | Magister's Crown, Magister's Mantle, Magister's Robes, Magister's Bindings, Magister's Gloves, Magister's Belt, Magister's Leggings, Magister's Boots |
| Rogue | Shadowcraft Cap, Shadowcraft Spaulders, Shadowcraft Tunic, Shadowcraft Bracers, Shadowcraft Gloves, Shadowcraft Belt, Shadowcraft Pants, Shadowcraft Boots |
| Priest | Devout Crown, Devout Mantle, Devout Robe, Devout Bracers, Devout Gloves, Devout Belt, Devout Skirt, Devout Sandals |
| Warlock | Dreadmist Mask, Dreadmist Mantle, Dreadmist Robe, Dreadmist Bracers, Dreadmist Wraps, Dreadmist Belt, Dreadmist Leggings, Dreadmist Sandals |
| Paladin | Lightforge Helm, Lightforge Spaulders, Lightforge Breastplate, Lightforge Bracers, Lightforge Gauntlets, Lightforge Belt, Lightforge Legplates, Lightforge Boots |
| Shaman | Coif of Elements, Pauldrons of Elements, Vest of Elements, Bindings of Elements, Gauntlets of Elements, Cord of Elements, Kilt of Elements, Boots of Elements |
| Druid | Wildheart Cowl, Wildheart Spaulders, Wildheart Vest, Wildheart Bracers, Wildheart Gloves, Wildheart Belt, Wildheart Kilt, Wildheart Boots |

| Class | Tier 0.5's pieces |
|---|---|
| Warrior | Helm of Heroism, Spaulders of Heroism, Breastplate of Heroism, Bracers of Heroism, Gauntlets of Heroism, Belt of Heroism, Legplates of Heroism, Boots of Heroism |
| Hunter | Beastmaster's Cap, Beastmaster's Mantle, Beastmaster's Tunic, Beastmaster's Bindings, Beastmaster's Gloves, Beastmaster's Belt, Beastmaster's Pants, Beastmaster's Boots |
| Mage | Sorcerer's Crown, Sorcerer's Mantle, Sorcerer's Robes, Sorcerer's Bindings, Sorcerer's Gloves, Sorcerer's Belt, Sorcerer's Leggings, Sorcerer's Boots |
| Rogue | Darkmantle Cap, Darkmantle Spaulders, Darkmantle Tunic, Darkmantle Bracers, Darkmantle Gloves, Darkmantle Belt, Darkmantle Pants, Darkmantle Boots |
| Priest | Virtuous Crown, Virtuous Mantle, Virtuous Robe, Virtuous Bracers, Virtuous Gloves, Virtuous Belt, Virtuous Skirt, Virtuous Sandals |
| Warlock | Deathmist Mask, Deathmist Mantle, Deathmist Robe, Deathmist Bracers, Deathmist Wraps, Deathmist Belt, Deathmist Leggings, Deathmist Sandals |
| Paladin | Soulforge Helm, Soulforge Spaulders, Soulforge Breastplate, Soulforge Bracers, Soulforge Gauntlets, Soulforge Belt, Soulforge Legplates, Soulforge Boots |
| Shaman | Coif of The Five Thunders, Pauldrons of The Five Thunders, Vest of The Five Thunders, Bindings of The Five Thunders, Gauntlets of The Five Thunders, Cord of The Five Thunders, Kilt of The Five Thunders, Boots of The Five Thunders |
| Druid | Feralheart Cowl, Feralheart Spaulders, Feralheart Vest, Feralheart Bracers, Feralheart Gloves, Feralheart Belt, Feralheart Kilt, Feralheart Boots |

| Class | Tier 1's pieces |
|---|---|
| Warrior | Helm of Might, Pauldrons of Might, Breastplate of Might, Bracers of Might, Gauntlets of Might, Belt of Might, Legplates of Might, Sabatons of Might |
| Hunter | Giantstalker's Helmet, Giantstalker's Epaulets, Giantstalker's Breastplate, Giantstalker's Bracers, Giantstalker's Gloves, Giantstalker's Belt, Giantstalker's Leggings, Giantstalker's Boots |
| Mage | Arcanist Crown, Arcanist Mantle, Arcanist Robes, Arcanist Bindings, Arcanist Gloves, Arcanist Belt, Arcanist Leggings, Arcanist Boots |
| Rogue | Nightslayer Cover, Nightslayer Shoulder Pads, Nightslayer Chestpiece, Nightslayer Bracelets, Nightslayer Gloves, Nightslayer Belt, Nightslayer Pants, Nightslayer Boots |
| Priest | Circlet of Prophecy, Mantle of Prophecy, Robes of Prophecy, Vambraces of Prophecy, Gloves of Prophecy, Girdle of Prophecy, Pants of Prophecy, Boots of Prophecy |
| Warlock | Felheart Horns, Felheart Shoulder Pads, Felheart Robes, Felheart Bracers, Felheart Gloves, Felheart Belt, Felheart Pants, Felheart Slippers |
| Paladin | Lawbringer Helm, Lawbringer Spaulders, Lawbringer Chestguard, Lawbringer Bracers, Lawbringer Gauntlets, Lawbringer Belt, Lawbringer Legplates, Lawbringer Boots |
| Shaman | Earthfury Helmet, Earthfury Epaulets, Earthfury Vestments, Earthfury Bracers, Earthfury Gauntlets, Earthfury Belt, Earthfury Legguards, Earthfury Boots |
| Druid | Cenarion Helm, Cenarion Spaulders, Cenarion Vestments, Cenarion Bracers, Cenarion Gloves, Cenarion Belt, Cenarion Leggings, Cenarion Boots |

| Class | Tier 2's pieces |
|---|---|
| Warrior | Helm of Wrath, Pauldrons of Wrath, Breastplate of Wrath, Bracelets of Wrath, Gauntlets of Wrath, Waistband of Wrath, Legplates of Wrath, Sabatons of Wrath |
| Hunter | Dragonstalker's Helm, Dragonstalker's Spaulders, Dragonstalker's Breastplate, Dragonstalker's Bracers, Dragonstalker's Gauntlets, Dragonstalker's Belt, Dragonstalker's Legguards, Dragonstalker's Greaves |
| Mage | Netherwind Crown, Netherwind Mantle, Netherwind Robes, Netherwind Bindings, Netherwind Gloves, Netherwind Belt, Netherwind Pants, Netherwind Boots |
| Rogue | Bloodfang Hood, Bloodfang Spaulders, Bloodfang Chestpiece, Bloodfang Bracers, Bloodfang Gloves, Bloodfang Belt, Bloodfang Pants, Bloodfang Boots |
| Priest | Halo of Transcendence, Pauldrons of Transcendence, Robes of Transcendence, Bindings of Transcendence, Handguards of Transcendence, Belt of Transcendence, Leggings of Transcendence, Boots of Transcendence |
| Warlock | Nemesis Skullcap, Nemesis Spaulders, Nemesis Robes, Nemesis Bracers, Nemesis Gloves, Nemesis Belt, Nemesis Leggings, Nemesis Boots |
| Paladin | Judgement Crown, Judgement Spaulders, Judgement Breastplate, Judgement Bindings, Judgement Gauntlets, Judgement Belt, Judgement Legplates, Judgement Sabatons |
| Shaman | Helmet of Ten Storms, Epaulets of Ten Storms, Breastplate of Ten Storms, Bracers of Ten Storms, Gauntlets of Ten Storms, Belt of Ten Storms, Legplates of Ten Storms, Greaves of Ten Storms |
| Druid | Stormrage Cover, Stormrage Pauldrons, Stormrage Chestguard, Stormrage Bracers, Stormrage Handguards, Stormrage Belt, Stormrage Legguards, Stormrage Boots |

| Class | Tier 2.5's pieces |
|---|---|
| Warrior | Conqueror's Crown, Conqueror's Spaulders, Conqueror's Breastplate, Conqueror's Bracers, Conqueror's Gauntlets, Conqueror's Girdle, Conqueror's Legguards, Conqueror's Greaves |
| Hunter | Striker's Diadem, Striker's Pauldrons, Striker's Hauberk, Striker's Bracers, Striker's Gauntlets, Striker's Belt, Striker's Leggings, Striker's Footguards |
| Mage | Enigma Circlet, Enigma Shoulderpads, Enigma Robes, Enigma Bindings, Enigma Gloves, Enigma Sash, Enigma Leggings, Enigma Boots |
| Rogue | Deathdealer's Helm, Deathdealer's Spaulders, Deathdealer's Vest, Deathdealer's Bracers, Deathdealer's Gloves, Deathdealer's Belt, Deathdealer's Leggings, Deathdealer's Boots |
| Priest | Tiara of the Oracle, Mantle of the Oracle, Vestments of the Oracle, Bindings of the Oracle, Gloves of the Oracle, Cord of the Oracle, Trousers of the Oracle, Footwraps of the Oracle |
| Warlock | Doomcaller's Circlet, Doomcaller's Mantle, Doomcaller's Robes, Doomcaller's Bindings, Doomcaller's Gloves, Doomcaller's Cord, Doomcaller's Trousers, Doomcaller's Footwraps |
| Paladin | Avenger's Crown, Avenger's Pauldrons, Avenger's Breastplate, Avenger's Bracers, Avenger's Gauntlets, Avenger's Girdle, Avenger's Legguards, Avenger's Greaves |
| Shaman | Stormcaller's Diadem, Stormcaller's Pauldrons, Stormcaller's Hauberk, Stormcaller's Bracers, Stormcaller's Gauntlets, Stormcaller's Girdle, Stormcaller's Leggings, Stormcaller's Footguards |
| Druid | Genesis Helm, Genesis Shoulderpads, Genesis Vest, Genesis Wristguards, Genesis Gloves, Genesis Waistguard, Genesis Trousers, Genesis Boots |

| Class | Tier 3's pieces |
|---|---|
| Warrior | Dreadnaught Helmet, Dreadnaught Pauldrons, Dreadnaught Breastplate, Dreadnaught Bracers, Dreadnaught Gauntlets, Dreadnaught Waistguard, Dreadnaught Legplates, Dreadnaught Sabatons |
| Hunter | Cryptstalker Headpiece, Cryptstalker Spaulders, Cryptstalker Tunic, Cryptstalker Wristguards, Cryptstalker Handguards, Cryptstalker Girdle, Cryptstalker Legguards, Cryptstalker Boots |
| Mage | Frostfire Circlet, Frostfire Shoulderpads, Frostfire Robe, Frostfire Bindings, Frostfire Gloves, Frostfire Belt, Frostfire Leggings, Frostfire Sandals |
| Rogue | Bonescythe Helmet, Bonescythe Pauldrons, Bonescythe Breastplate, Bonescythe Bracers, Bonescythe Gauntlets, Bonescythe Waistguard, Bonescythe Legplates, Bonescythe Sabatons |
| Priest | Circlet of Faith, Shoulderpads of Faith, Robe of Faith, Bindings of Faith, Gloves of Faith, Belt of Faith, Leggings of Faith, Sandals of Faith |
| Warlock | Plagueheart Circlet, Plagueheart Shoulderpads, Plagueheart Robe, Plagueheart Bindings, Plagueheart Gloves, Plagueheart Belt, Plagueheart Leggings, Plagueheart Sandals |
| Paladin | Redemption Headpiece, Redemption Spaulders, Redemption Tunic, Redemption Wristguards, Redemption Handguards, Redemption Girdle, Redemption Legguards, Redemption Boots |
| Shaman | Earthshatter Headpiece, Earthshatter Spaulders, Earthshatter Tunic, Earthshatter Wristguards, Earthshatter Handguards, Earthshatter Girdle, Earthshatter Legguards, Earthshatter Boots |
| Druid | Dreamwalker Headpiece, Dreamwalker Spaulders, Dreamwalker Tunic, Dreamwalker Wristguards, Dreamwalker Handguards, Dreamwalker Girdle, Dreamwalker Legguards, Dreamwalker Boots |

- Item level **60**, fixed stats: **1.5×** a green's points for Tier 0 (as any blue), **2.2×** for Tier 0.5, **3.1×** for Tier 1, **4.2×** for Tier 2, **5.6×** for Tier 2.5, **7.3×** for Tier 3, then **9.4×**, **12×**, **15×**, **18.7×**, **23.2×**, **28.8×** and **35.7×** for Tiers 4 to 10: each about 1.3× the damage and 1.2× the health of the last, so it's needed for what comes next (`EPIC.budget`). Chance to crit past 100%, as the last of them give, goes to a crit's damage instead,
  60% your main attribute and 40% Stamina; the level's armour or weapon rating. A piece found when its set gave less is
  brought up as the character loads (`freshPiece`). A blue piece of Tier 0.5, from the hour that was the set of levels 50 to 60, is Tier 0's now.
- **Where from:** WoW's own bosses and packs, each piece by its own (Steve 2026-12-29: "Do they drop from the right sub bosses?"; `docs/set-drops.md`), in dungeons and raids alone: a blue found anywhere else, or from level 50, is never of a set (until then any blue from 50 was a Tier 0 piece). Quests' own rewards stay green.
  Any may come again though you hold it, as in WoW. **Sell junk** keeps your class's set pieces till you've one of a higher set in its place.
- It goes into the body like any other item, the body glittering purple, with a
  banner ("[name] · Epic!"), the golden flash and a sound of its own (`sfx.epicDrop`); its name floats up in purple as you loot it.

## Transmog (the wardrobe)
Class sets only (Steve, 2026-12-23): every piece of **your class's set armour** (any tier) you pick up **collects its look
for good** (`looks` on the character: the slot and the set's tier), even once it's sold or discarded; what's worn and in
the bag count too. Other armour, weapons, shields, quivers and orbs have no look to collect.
- **The first set piece** you find brings a card, once per character (`setCard`): that set's name and
  bonuses, and that the city's Blacksmith transmogs. A character already holding one gets it as they next come into the world.
- **The Blacksmith lights up** from the first look collected till you've opened the Wardrobe with one (`hints`: `wardrobe`); not before, and not again.
- **The Wardrobe** (tap the city's blacksmith; every city has one: the Wizard's Sanctum never takes its place): the doll,
  "Looks collected: N / 78", your own gear's row, then a row for each set you've a look from, a column a slot. Tap one and
  it shows over what's worn there (`mog`), on the doll and in the game at once; your own gear's puts it back. Only how it
  looks: the stats are the piece's own. As WoW, a look shows only over something worn in that slot.
- Looks are **each character's own** (Steve): another character, even of the same class, starts with none. Those saved
  when any armour's look could be worn are dropped as the character loads, and any picked with them.

**Loot pools** (Steve, 2026-12-15): nothing a class can't use ever drops for it (no plate for the Mage, no bow for the
Warrior): camp drops, rare elites' blues, quest rewards, epics and starting gear all come from the class's own tables
(`DROPS`, `CLASS_GEAR`, `EPIC_SETS`); `lootpool.test.ts` rolls every class's pools to check.

## Named villains
WoW's one-of-a-kind quest enemies (Steve, 2026-12-18, from a WoW clip's "Bounty on Garrick Padfoot"; all of WoW's 2026-12-28, in
place of the two outlaws we had made up): Garrick Padfoot, Goldtooth, Princess, Lord Melenas and the rest, each always on his own spot
in his zone, as in WoW, quest or no quest, and back half a minute after he falls. The whole list, with their quests and spots, and who was
left out and why: `docs/villains.md` (`src/engine/villains.ts`, made from `scripts/villains/villains.txt`).
- One of his kind, in the colours of his WoW picture and under his own name, alone on his spot, a silver dragon round his portrait (Steve 2026-12-28):
  `WANTED.hp` × 2.4 the health, `damage` × 1.25 the blows, as a level above the zone's, drawn a tenth bigger. He fights with his
  kind's signature moves (the table under Rare elites), or, where it has none there, a caster's Shadow Bolt and Arcane Explosion or a
  fighter's Charge and Cleave.
- His quest is WoW's by its title, on his zone's board, its card a Wanted poster with his name; the arrow leads to him, and he wears
  the quest's sword only while you're on it. What he carries is in your bag as he falls. A set of three has one named enemy at most, a
  villain or the zone's boss, and a new character's first three quests have none. A zone's villains together come up `RAMP.villains`
  times as often as any one of its other quests, so each has his turn.
- **On the maps as rares are** (Steve, 2026-12-30: "Same way as rares"; `spotVillains`): a **silver skull** from when you've been within 35 m of him, or, if the zone's boss was slain and its places found when you came in ("Villains on the map"), on every one left, till you've slain him; his name on a tap on the full map, the nearest at the mini map's edge. While you're on his quest its own mark shows him instead.
- One who is only one side's enemy (`side`) isn't there for the other.
- Each beaten is kept (`stats.villains`, from 2026-12-28) and counts towards his zone's per cent and the Villains achievements, quest or no quest. Villains left hold back the hunt for the zone's last rare elites (from 2026-12-30; `restDone`), never its boss's quest (`bossNext`).
- One in three of the outlaws (cutthroats, bandits, footpads) carries a lit torch in the off hand.

## Rare elites
Steve, 2026-12-15, and 2026-12-23 ("There needs to be some logic behind it"): every **rare elite** is one of WoW's own rares or named elites, in
the zone it's from, in its picture's colours, under its WoW name (all of them: `docs/rares.md`; `ZONE_RARES` in
`src/engine/rareList.ts`). A zone whose original has none has none. A zone has **one at most**, about **one visit in three** (`RARE.up`; Steve, 2026-12-24), standing in for one of its kind in one of its camps (or of another's, where its own don't camp in the zone), never at a boss's lair;
a fish with no camp of its kind there (Rippa, Ol' Eary) has a spot of his own in the shallows, empty but when he's up;
dungeons and raids the same. It's one **none of your characters has slain** while the zone has any left, then any of them (`updateRare` in `sim.ts`).
**One that's up stays till you slay it** (Steve, 2026-12-28), wherever you go, however long you're gone, and through a reload or an update (`rareStill`, `carryOver`). With none up, that holds for **20 minutes** of play (`RARE.hold`), so leaving and coming
back changes nothing; then it's settled anew, at once if you're there. After one is slain the next is settled 20 minutes on.
**It's off the maps till you're near** (Steve, 2026-12-30: "Hidden first, then a hunt"; `spotRare`): within **35 m** (`RARE.near`) its star comes up with a far horn, and stays till it's slain.
**With only rare elites left to do, it's a hunt** (Steve, 2026-12-28 and 30; `raresOwed`, `restDone`): the boss slain and every place found and named villain slain (in a dungeon or raid, every boss), one you've never slain is always
out, starred from the start, and the next comes out **2 seconds** after it falls (`RARE.next`), with no need to leave (in a dungeon or raid, one each time it's reset), till you've had them all; then it's one visit in three again. **Each hunt starts as you next come in** (Steve, 2026-12-30: "so after a quest or final boss is defeated it feels like the end of the zone"; `huntOf`, `State.hunt`), the villains' and then the rares', never on the visit that finished what came before; logging out and in is the same visit. Companions, mounts and sets are for farming: they don't
hold this back, and their chances never change.

A rare is **1 level** above the rest, with **3×** the health and **1.35×** the blows, a third bigger than its kind, with a **silver** winged
frame on its portrait (as WoW's rares; villains' are silver too, bosses' gold), and moves between its blows as a guardian has, by its kind. A silver
star marks it on the mini map and the full map once it's been found, and a tap on the full map's star says its name (Steve, 2026-12-28; no longer named on the main screen); **"Rare elite nearby"** (or "Villain nearby") comes up in the banner as you first come within 35 m of one (Steve, 2026-12-30: "so it's not reliant on sound"; `nearby`), and "Rare elite on the map" when the hunt stars one farther off; out of the mini map's window, the nearest's star sits at its edge with a silver pointer out to the rim, as an objective's (Steve, 2026-12-24 and 27). It **always drops a blue** (one in ten an epic instead).

| Kind | Moves |
|---|---|
| basilisk | Crystal Burst |
| turtle | Withdraw, Shell Slam |
| spiderlurker | Venom Spit |
| spider | Venom Spit |
| tarantula | Venom Spit |
| raptor, velociraptor | Pounce, Shrill Cry |
| gorilla | Thunderclap, Chest Pounding |
| yeti | Horn Rush, Icefall |
| hyena | Pounce, Cackling Frenzy |
| scorpid, corehound | Burning Venom, Tail Lash |
| ooze, tarooze, jadeooze | Engulf, Digest |
| thunderlizard | Lightning Bolt, Thunderstomp |
| wolf, canyonwolf, silvermane | Pounce, Freezing Howl |
| boar, helboar | Goring Rush, Seeing Red |
| bear, plaguebear | Ground Slam, Regrowth |
| lion, lioness, tiger, panther, warpstalker | Leap, Mighty Roar |
| vulture | Swoop, Wing Buffet |
| murloc, tideseer | Tidal Sweep |
| kobold, rockcaller | Hot Wax |
| trogg | Boulder Slam |
| zombie, vargul | Bursting Boils, Rise Again |
| minion, brute, skelmage | Death March, Reaping Arc |
| banshee, apparition, voidwalker | Heartache, Death Wail |
| rockelemental | Earthquake, Take Root |
| satyr, satyrcaster | Fel Fire, Cruel Laughter |
| furbolg, deadfurbolg | War Stomp |
| naga | Forked Lightning, Riptide |
| harpy | Swoop |
| ghoul | Frenzied Leap, Ravenous |
| ogre, ogremage | Mighty Smash, Me Mad Now |
| worg | Savage Pounce |
| silithid, silithidreaver, silithidwasp, silithidcolossus | Acid Spit |
| goblin | Rocket Boost, Goblin Dynamite |
| centaur, centaurbrute, cavalier | Trample, Great Cleave |
| gnoll, gnollbrute | Rending Sweep |
| quilboar | Tusk Rush, Bursting Quills |
| orc, felguard | Warpath, Great Cleave |
| foresttroll, foresttrollaxe, sandtroll, icetroll, mosscannibal | Berserker Leap, Berserk |
| abomination | Bile Burst, Play Rough |
| cryptfiend, ravager | Crypt Venom, Locust Swarm |
| gargoyle | Stone Slumber, Falling Statue |
| waterelemental | Pressure Jet, Undertow |
| makrura, crab | Shearing Claw, Hardened Shells |
| imp | Fire Bolt |
| owlbeast | Moonfire, Falling Stars |
| trollhexer, foresttrollhexer, sandtrollhexer | Hex Bolt, Healing Ward |
| arcaneelemental | Arcane Bolt, Arcane Explosion |
| nagacaster, valkyr, airelemental, taurencaster, centaurcaster, gnollmystic, nightelfdruid | Lightning Bolt, Whirling Gust |
| earthcaller | Rock Shard, Earth Spike |
| necromancer, duskdoomsayer, worgencaster, orccaster | Shadow Bolt, Curse of Agony |
| inquisitor, firebinder, succubus, banditmage, bloodelfcaster, eredar | Fire Blast, Flamestrike |
| wyrmkin | Dragonfire Bolt, Dragon's Breath |
| scalebane | Dragon's Breath, Lunge |
| golemling, infernal | Inferno, Hurl Flame |
| crusader, footpad, woodbandit, ironguard, gnome, vrykul, vrykulmaiden, lostone, tauren, worgen, buccaneer, nightelf, deathstalker, bloodelf | Rush, Cleave |
| bat, owl, hippogryph, wyvern, chimaera, netherray, moth | Dive, Wing Buffet |
| strider, zhevra, mammoth, rhino, kodo | Trample, Stomp |
| frostsaber | Pounce, Feral Rage |
| borer, jormungar | Burrowing Quake, Acid Spit |
| giant, wargolem, harvestgolem, harvestwatcher, gnomestrider, gnometank, anubisath | Ground Slam, Lumbering Charge |
| bogbeast, fencreeper | Entangling Roots, Regrowth |
| drake, blackdrake, dragonhawk | Fireball, Flame Breath |
| crocolisk, threshadon, hydra | Lunge, Death Roll |
| plaguehound | Plagued Bite, Bloodscent |
| windserpent | Lightning Breath, Dive |
| frenzy, shark | Rush, Blood Frenzy |
| serpent, sporebat | Venom Spit, Coil Lash |
| scarab | Horn Toss, Carapace |
| trex | Crushing Stomp, Primal Roar |
| plaguebrewer | Vile Flask, Plague Cloud |
| treant, treantcaster | Thorn Volley, Entangling Roots |
| faerie, manawyrm | Arcane Bolt, Mana Flare |

These have what WoW gives them, by its own names, in place of their kind's (`RARE_OWN`, 2026-12-28; a blow is at whoever it's fighting, stepped out of or not):

| Rare | Moves |
|---|---|
| Ol' Eary | Blood in the Water, Blood Frenzy |
| Crusty | Bubblebeam, Claw Grasp, Enrage |
| Mekthorg the Wild | Whirlwind, Pike Vault, Enrage |
| Fulgorge | Poison Spit |
| Vorakem Doomspeaker | Hamstring, Enrage |
| Bog Lurker | War Stomp, Fungal Regrowth |
| Coilfang Emissary | Frostbolt, Frost Nova, Arcane Explosion |
| Marticar | Forked Lightning Tether, Magnetic Pull |
| Crippler | Debilitating Strike, Bone Armor |
| Doomsayer Jurim | Incinerate, Corruption, Fear |
| Okrek | Fireball, Shadow Bolt, Scorch |
| Bro'Gaz the Clanless | Flamestrike, Heal |
| Goretooth | Gushing Wound, Blood Leech |
| Voidhunter Yar | Shadow Bolt |
| Hemathion | Flame Breath, Terrifying Roar, Devour |
| Morcrush | War Stomp |
| Speaker Mar'grom | Fireball, Frostbolt |
| Chief Engineer Lorthander | Arcane Bolt, Slow |
| Ever-Core the Punisher | Suppression |
| Nuramoc | Poison Bolt |
| Ambassador Jerrikar | Dark Strike |
| Collidus the Warp-Watcher | Focused Bursts, Psychic Scream, Blink |
| Kraator | Immolation |
| King Ping | Belly Flop, Flipper Thwack |
| Fumblub Gearwind | Machine Gun, Shoot |
| Crazed Indu'le Survivor | Brutal Strike, Crazed |
| Syreian the Bonecarver | Frost Arrow, Shoot, Improved Wing Clip |
| Grocklar | Stone Fist, Stone Stomp |
| Seething Hate | Seething Evil |
| Griegen | Smash |
| Aotona | Eye Peck, Wing Buffet |
| Dirkee | Mechano Kick, Suppressive Fire |
| Azshir the Sleepless | Call of the Grave, Soul Siphon, Terrify |
| Dark Iron Ambassador | Fireball, Fire Shield |
| Deathsworn Captain | Cleave, Hamstring |
| Dustwraith | Sinister Strike, Virulent Poison |
| Hearthsinger Forresten | Enchanting Lullaby, Demoralizing Shout, Shoot |
| Meshlok the Harvester | Strike, War Stomp |
| Miner Johnson | Pierce Armor |
| Verek | Thrash, Enrage |
| Tsu'zee | Sinister Strike, Gouge, Blind |
| Watch Commander Zalaphil | Shield Bash |
| Dalaran Spellscribe | Frostbolt, Freeze |
| Gluggle | Acid Splash |
| Skarr the Unbreakable | Cleave, Knockdown, Mortal Strike |
| Veyzhak the Cannibal | Rend, Enrage |
| Zekkis | Curse of Blood, Contagion of Rot |
| The Behemoth | Ground Slam |
| Silithid Ravager | Strong Cleave |
| Greater Firebird | Fire Nova, Crimson Fury |
| Soriid the Devourer | Rushing Charge, Rend |

Five rares call help too, as in WoW (`RARE_CALLS`), one at each mark: the Dark Iron Ambassador (**Summon Burning Servant**, 60% health), Terrorspark (**Summon Flamekin Rager**, 60% health), Silithid Harvester (**Summon Harvester Swarm**, 60%), Clutchmother Zavas (**Spawn Egg**, 80%, 55%, 30%) and Crystal Fang (**Summon Spire Spiderling**, 60%, 30%).

## Rival adventurers
**Out of the game for now** (Steve, 2026-12-23): `RIVAL.on` in `tuning.ts` is false, which also hides the ranks and their
achievements. Honourable Kills already earned are kept for if they return. As built:

From Steve's backlog (2026-12-18: "random PvP encounters"; built 2026-12-23; `src/engine/rivals.ts`, `RIVAL` in `tuning.ts`,
`updateRival` in `sim.ts`). From **level 10**, out in the wild zones (never the city, a settlement, a dungeon or a
rift), an adventurer of **The Horde** now and then comes looking for you: the first after **350 m** of travelling, then
every **1,400 to 2,800 m** (only what you cover with nothing fighting you counts). He comes at a run from **30 m** off, once no
mob stands within **15 m** of you and you've **70%** of your health, and a banner says who he is (a Rogue's only as he strikes).

- **Who:** one of the other side's (a Horde character meets the Alliance's), any of eight classes (not the Paladin), of a people that
  Classic allows it, named as players name themselves, with a rank that goes by his level; never the last one's class or name. He
  wears that class's own gear of about his level, helm and shoulders from 20 like yours.
- **Fair:** he is of **your level** whatever the zone's (80% more health at level 10, shrinking to none more by 40, on top of a
  boss's growth). If a mob has you he waits **13 m** off until you're done. Nothing he does stuns or roots you; area moves are
  marked on the ground and can be stepped out of, casts show a bar and can be interrupted. Blows don't stagger him.
- **Getting away:** he gives up after **25 s** without reaching you, or if you run far enough from where the fight began.
- **If you fall** he cheers over you, and is gone when you release: no camping your corpse.
- **Slain:** an **Honourable Kill**, XP as for an elite mob, and he drops a green (a blue **25%** of the time). A pet or demon goes
  with him, and gives nothing.
- **Ranks** come with Honourable Kills and are never lost: Private 1, Corporal 3, Sergeant 6, Master Sergeant 10, Sergeant
  Major 15, Knight 21, Knight-Lieutenant 28, Knight-Captain 36, Knight-Champion 45, Lieutenant Commander 55, Commander 66,
  Marshal 78, Field Marshal 91, Grand Marshal 105. Each new one drops a **blue** (or better) too, and stands before your name
  on the Character screen.

| Rival | Moves |
|---|---|
| Warrior | Charge, Thunder Clap, Recklessness below 30% |
| Hunter | a wolf, raptor or hyena, Aimed Shot, Explosive Trap |
| Rogue | unseen (all but) till he strikes: Ambush, Fan of Knives, Adrenaline Rush below 35% |
| Mage | Frost Nova, Pyroblast |
| Priest | Flash Heal, Holy Nova, Mind Blast |
| Warlock | an imp or voidwalker, Drain Life, Soul Fire |
| Shaman | Healing Wave, Fire Nova Totem, Chain Lightning |
| Druid | fights as a bear: Feral Charge, Swipe, Frenzied Regeneration |

Timed standing still in everything he does, each class with green gear: 5 to 20 s at level 10, 6 to 42 s at 24, 7 to 34 s at 60, and
none lost.

## Reputations
WoW's factions, and how well each thinks of you (Character, Reputation). The factions, their crests and their places: `docs/reputations.md`;
the code: `src/engine/reputation.ts`, `REPUTATION` in `tuning.ts`.

- **Whose:** every zone, dungeon and raid (but Zul'Aman) is one of WoW's factions': an Alliance character knows 42 and a Horde one 40, never the other side's (Steve, 2026-12-28). It's named on a zone's board and on a dungeon's page at the Meeting Stone.
- **Earning:** a quest handed in gives **500**. A dungeon's or raid's kills give **8** a point (a whole pack 9 points whatever its size at your level, half that in a raid with several bosses, a rare elite 10, a passive beast 1, a boss 25), and completing it **500**
  more, told together at the end; each boss's **200** also floats up as he falls ("+200 Argent Dawn"; Steve 2026-12-30), and counts even if you go back for him once the last is down. A raid's fight that isn't one boss gives the same. So a dungeon cleared on the way to its boss is worth three or four quests. Points are each character's own, never fall, and stop at 42,000.
  A quest's floats up under its XP ("+500 Stormwind"), several handed in at once added together; the board's card still up, both rise off its top edge.
- **Standings**, WoW's own steps: Neutral from 0, Friendly 3,000, Honored 9,000, Revered 21,000, Exalted 42,000 (6, 18, 42 and 84 quests). They bring achievements
  and, Exalted, a title (Titles, below; Steve, 2026-12-24 and 25): no coin or items, and nothing to hand in. They open mounts at a city's market (Mounts, below; Steve 2026-12-28).
- **Beside another's:** a quest of Terokkar Forest or Blade's Edge Mountains also earns 500 with the Sha'tari Skyguard, and one of Winterspring, for the Alliance, with the Wintersaber Trainers, as some of WoW's earn two at once.
- **Achievements:** Exalted with 1, 5, 10 and 20 factions; with each of your side's five cities, both Argent orders and both of Cenarius's (50 each); and one for each faction your side knows.

## Gear you can see
Each armour piece worn shows on the warrior in its class's colours: the knight's own plate with its metal recoloured
(by class, from Recruit's to the last: worn rust-brown iron, dull iron, bright steel, blued steel, blackened steel,
gold; under the plate sets below) and its cloth too (drab, green, red, royal blue, crimson, white). The arms split at the elbow
(shoulders, gloves; the bracers above the glove) and the legs at the knee (leggings, boots), so every piece shows on its own; an empty slot shows
his own steel. He holds the weapons of the style in use (sword and shield: main hand and shield; two-handed; dual
wield: a blade in each hand), a model for each class and weapon type (`src/ui/gearLook.ts`). In the run and on the paper doll.

**Item icons** (2026-12-24): each weapon and each piece of armour in the bag, on the paper doll and on item cards is a painted
picture of that very model on a dark ground, as WoW's are (`src/ui/itemIcons.ts`, `public/item-icons/`, 1.3 MB, each fetched as
it's first seen). Drawn from the models by `node scripts/item-icons.mjs [name ...]`: **run it again for any gear whose look changes**.
Junk and empty slots keep the flat shapes.

**Weapon looks** (2026-12-17; all remade 2026-12-24; greens and blues given WoW's own 2026-12-25, Steve: "Review all gear, especially greens and
blues, to ensure they look like wow models"; "Use the exact names for everything you can"): every weapon, shield, crossbow, quiver and orb is a model of our
own after WoW's picture of the item it's named for (`scripts/blender/weapons.py`, `weapons_green.py`, `weapons_blue.py` on `weaponkit.py`, props `gw_*`), about
1,100 triangles each, fetched only when worn. Which is which, its name and its model: `src/engine/gearNames.ts`. **Greens** are WoW's plain ones, **blues** its
famous ones, so the two never look alike. The blues' bows and crossbows are bosses' too: nearly all WoW's blue ones are. Each class's epic weapons and
shields are models of their own (`EPIC_LOOK`); Tiers 2 to 10 share Tier 1's, WoW's tiers having none.

| Kind | 1–10 | 11–20 | 21–30 | 31–40 | 41–50 | 51–60 |
|---|---|---|---|---|---|---|
| Sword, green | Militia Shortsword | Northern Shortsword | Scimitar | Jade Serpentblade | Wicked Mithril Blade | Dimensional Blade |
| Axe, green | Dwarven Hatchet | Scalping Tomahawk | Thun'grim's Axe | Blue Glittering Axe | Heavy Mithril Axe | Axe of the Ebon Drake |
| Mace, green | Militia Hammer | Wicked Blackjack | Stout Battlehammer | Blackrock Mace | Sequoia Hammer | Volcanic Hammer |
| Dagger, green | Militia Dagger | Venom Web Fang | Hook Dagger | Battle Knife | Cross Dagger | Deadly Kris |
| Fist weapon, green | Brass Knuckles | Heavy Iron Knuckles | Slicing Claw | Deadly Fist Blades | White Bone Shredder | Jagged Bone Fist |
| Greatsword, green | Tarnished Bastard Sword | Merc Sword | Espadon | Dacian Falx | Moonsteel Broadsword | Zweihander |
| Greataxe, green | Large Axe | Copper Battle Axe | Bearded Axe | Battle Axe | Midnight Axe | Silver-Edged Axe |
| Maul, green | Large Club | Heavy Gnoll War Club | Solid Iron Maul | Baron's Baton | Rock Pulverizer | Demon Smasher |
| Polearm, green | Short Spear | Muckdweller Spear | Minuteman Pike | Nether Trident | Irontree Spear | Huntmaster's Halberd |
| Staff, green | Gnarled Staff | Medicine Staff | Magician Staff | Monk's Staff | Solstice Staff | Magus Long Staff |
| Wand, green | Lesser Magic Wand | Shadow Wand | Opaque Wand | Dire Wand | Greater Mystic Wand | Lunar Wand |
| Bow, green | Hornwood Recurve Bow | Farstrider's Forest Bow | Thalassian Recruit's Bow | Huntsman's Recurve Bow | Sentinel's Night Bow | Silver Ranger's Shortbow |
| Crossbow, green | Light Crossbow | the same | the same | Silver Crossbow | Gilneas Loyalist Boltshot | Pyrewood Rebel Boltshot |
| Gun, green | Compact Shotgun | Hunter's Muzzle Loader | "Mage-Eye" Blunderbuss | Explosive Shotgun | Thorium Rifle | Farmer Dalson's Shotgun |
| Shield, green | Worn Wooden Shield | Ancient Defender | Furen's Favor or Collection Plate | Salbac Shield or Jade Deflector | Ebonhold Buckler | Overlord's Shield or Bloodlust Buckler |
| Quiver, green | Light Quiver | Medium Quiver | Heavy Quiver | Quickdraw Quiver | the same | the same |
| Orb, green | Vital Orb | the same | Conjurer's Sphere | Sorcerer Sphere | Mystical Orb | Celestial Orb |

| Kind | 1–10 | 11–20 | 21–30 | 31–40 | 41–50 | 51–60 |
|---|---|---|---|---|---|---|
| Sword, blue | Blackwater Cutlass | the same | Phantom Blade | Dark Iron Reaver | Frostguard | Quel'Serrar |
| Axe, blue | Grizzle's Skinner | the same | Wraith Scythe | Tooth of Eranikus | Annihilator | Dawn's Edge |
| Mace, blue | Baron's Scepter | the same | Cold Forged Hammer | The Cruel Hand of Timmy | Bludstone Hammer | Serenity |
| Dagger, blue | Toxic Revenger | the same | Scarlet Kris | Claw of the Shadowmancer | Frightalon | Heartseeker |
| Fist weapon, blue | Bone Knuckles | the same | Cell Keeper's Claws | Mugg's Crosser | Vilerend Slicer | Blood Talon |
| Greatsword, blue | Archaic Defender | the same | Truesilver Champion | Sul'thraze the Lasher | Witchfury | Blade of Hanna |
| Greataxe, blue | Rockslicer | the same | Taskmaster Axe | Whirlwind Axe | Executioner's Cleaver | Arcanite Reaper |
| Maul, blue | Foe Reaper | the same | Enchanted Battlehammer | Malown's Slam | Hammer of the Titans | Dark Iron Pulverizer |
| Polearm, blue | Headhunter's Spear | the same | Gargoyle's Bite | Ice Barbed Spear | Diabolic Skiver | The Needler |
| Staff, blue | Staff of Westfall | the same | Crescent Staff | Black Duskwood Staff | Soulkeeper | Staff of Hale Magefire |
| Wand, blue | Gravestone Scepter | the same | the same | Cold Snap | Banshee Finger | Wand of Allistarj |
| Bow, blue | Bow of Searing Arrows | the same | Venomstrike | Baelog's Shortbow | Houndmaster's Bow | Ancient Bone Bow |
| Crossbow, blue | Blackcrow | the same | the same | the same | Stoneshatter | Bloodseeker |
| Gun, blue | Lil Timmy's Peashooter | the same | Hi-Tech Supergun | Shadowforge Bushmaster | Guttbuster | Flawless Arcanite Rifle |
| Shield, blue | Arctic Buckler | the same | Gold-Plated Buckler | City Guard Heater Shield | Skullflame Shield | Argent Defender or Crest of Retribution |
| Quiver, blue | Quiver of the Night Watch | the same | the same | the same | Ancient Sinew Wrapped Lamina | the same |
| Orb, blue | Orb of Soran'ruk | the same | the same | Orb of the Forgotten Seer | Orb of Noh'Orahil | Fordring's Seal |

A character's first weapons keep their worn models (`worn_*`).

**The suits by level** (2026-12-25): greens wear the first, blues (and epics of no set) the second, each by its pieces' own names in WoW ("Black
Mageweave Headband", "Cowl of Doan"). A class's own Tier 0 comes from the old world's last nine dungeons.

| Material | 1–10 | 11–20 | 21–30 | 31–40 | 41–50 | 51–60 |
|---|---|---|---|---|---|---|
| Plate, green | Recruit's | Outrunner's | Heavy Mithril | Ornate Mithril | Imperial Plate | Warleader's |
| Plate, blue | Green Iron | the same | Scarlet | Savage Gladiator | Deathbone | the same |
| Leather, green | Scouting | Forest Leather | Insignia | Glyphed | Heraldic | Wicked Leather |
| Leather, blue | Blackened Defias | the same | of the Fang | Devilsaur | Cadaverous | the same |
| Cloth, green | Linen | Shimmering | Black Mageweave | Windchaser | Imperial Red | Arcane |
| Cloth, blue | Azure Silk | the same | of Doan | Shadoweave | Necropile | the same |
| Mail, green | Light Mail | Chainmail | Scalemail | Turtle Scale | Ebonhold | Bloodlust |
| Mail, blue | Green Iron | the same | Scarlet | Blue Dragonscale | Green Dragonscale | the same |

**And each level's other suit** (Steve 2026-12-30, of nothing but Blackened Defias: "Is there a lack in different items to drop?"): a drop is of one or the
other. The greens' are suits again; the blues' are blue finds from all over WoW, each with a name of its own. Where WoW has no such piece (the first
levels' helms and shoulders, mostly) only the first suit has one.

| Material | 1–10 | 11–20 | 21–30 | 31–40 | 41–50 | 51–60 |
|---|---|---|---|---|---|---|
| Plate, green | Soldier's | Hulking | Phalanx | Jouster's | Jade | Exalted |
| Leather, green | Bard's | Wrangler's | Cutthroat's | Trickster's | Cabalist | Traveler's |
| Cloth, green | Willow | Bright | Elder's | Sorcerer | Bloodwoven | Eternal |
| Mail, green | Raider's | Defender | Glimmering Mail | Chief Brigadier | Champion's | Ornate |

| Blue finds | 1–20 | 21–30 | 31–40 | 41–60 |
|---|---|---|---|---|
| Plate | Sunblaze Coif, Martyr's Chain, Pugilist Bracers, Thorbia's Gauntlets, Stormbringer Belt, Chausses of Westfall, Silver-linked Footguards | Frostreaver Crown, Sparkleshell Mantle, Double Link Tunic, Yorgen Bracers, Warsong Gauntlets, Girdle of Golem Strength, Dreamsinger Legguards, Ravasaur Scale Boots | Braincage, Skeletal Shoulders, Polished Jazeraint Armor, Crushridge Bindings, Plated Fist of Hakoo, Enormous Ogre Belt, Firemane Leggings, Obsidian Greaves | Mugthol's Helm, Wyrmslayer Spaulders, Hydralick Armor, Giantslayer Bracers, Stonegrip Gauntlets, Girdle of Uther, Golem Shard Leggings, Sapphiron's Scale Boots |
| Leather | Mantle of Thieves, Starsight Tunic, Drakewing Bands, Toughened Leather Gloves, Deviate Scale Belt, Petrolspill Leggings, Feet of the Lynx | Enduring Cap, Forest Tracker Epaulets, Spirewind Fetter, Unearthed Bands, Brawler Gloves, Silver-lined Belt, Troll's Bane Leggings, Harbinger Boots | Adventurer's Pith Helmet, Sheepshear Mantle, Wolffear Harness, Enchanted Kodo Bracers, Shadowskin Gloves, Ogron's Sash, Basilisk Hide Pants, Swampwalker Boots | Winged Helm, Spaulders of the Unseen, Cow King's Hide, Deepfury Bracers, Elven Spirit Claws, Serpentine Sash, Earthborn Kilt, Sandals of the Insurgent |
| Cloth | Magician's Mantle, Tree Bark Jacket, Mindthrust Bracers, Magefist Gloves, Keller's Girdle, Darkweave Breeches, Spidersilk Boots | Holy Shroud, Darkcloth Shoulders, Black Velvet Robes, Glowing Magical Bracelets, Gloves of Old, Warsong Sash, Necromancer Leggings, Moccasins of the White Hare | Papal Fez, Pads of the Venom Spider, Robe of the Magi, Forgotten Wraps, Dreamweave Gloves, Sutarn's Ring, Spellshock Leggings, Furen's Boots | Cassandra's Grace, Elder Wizard's Mantle, Funeral Pyre Vestment, Magiskull Cuffs, Atal'ai Gloves, Serenity Belt, Dalewind Trousers, Wolfrunner Shoes |
| Mail | Sunblaze Coif, Martyr's Chain, Pugilist Bracers, Thorbia's Gauntlets, Stormbringer Belt, Chausses of Westfall, Silver-linked Footguards | Frostreaver Crown, Sparkleshell Mantle, Double Link Tunic, Yorgen Bracers, Warsong Gauntlets, Girdle of Golem Strength, Dreamsinger Legguards, Ravasaur Scale Boots | Braincage, Skeletal Shoulders, Polished Jazeraint Armor, Crushridge Bindings, Reticulated Bone Gauntlets, Stonefist Girdle, Firemane Leggings, Caverndeep Trudgers | High Bergg Helm, Drakesfire Epaulets, Dreamwalker Armor, Lordly Armguards, Battlecaller Gauntlets, Belt of the Gladiator, Windrunner Legguards, Elven Chain Boots |

**The shared suits are painted by hand** (Steve 2026-12-29: "Yes to ordinary armour sets"; `scripts/suits/`): all forty were made again after
WoW's own models, each painted flat, cut out along its outline and draped on each race's body. They are sets 20 and up (cloth and mail 30 and up);
the older ones under those numbers now dress bosses and villains.

**The classes' own sets are too** (Steve 2026-12-29: "Check and fix what strays"; `scripts/suits/suits_set_<class>.py`): each piece was set large beside WoW's model of it. Chests, legs, bracers, gloves, belts and boots had been one stock shape in each set's colours, so they are all drawn afresh, with the helms and shoulders whose shape strayed. Which pieces: `SET_SHEETS` (`src/ui/armourSkins.ts`).

**Plate sets** (2026-12-15; remade 2026-12-17 after WoW's best-remembered sets, Steve): over those colours, every plate
piece shows its class's own model, so each class looks different, piece by piece (our own low-poly sets, our own
names, `scripts/blender/plate.py`, built into the Warrior's model and each race's). The last class and the epics are
each class's own (`CLASS_SETS` in `src/ui/gearLook.ts`): Tier 0 looks in the last class, Tier 1 from Molten Core; Tiers 2, 2.5 and 3 below).

| Set | After (WoW) | Helm | Shoulders | Chest | Gloves | Leggings | Boots |
|---|---|---|---|---|---|---|---|
| Recruit's | Recruit's | leather cap with ear flaps and a strap | leather caps with a steel rim | a torn linen shirt under crossed braces | leather wraps | patched mustard breeches | turned-down leather boots |
| Green Iron | Green Iron | closed green helm banded in gold, a pale horn drooping from each temple | green domes, gold rims, small gold spikes | green plate edged in gold over scale, gold belt | green gauntlets, gold cuffs | green scale | green sabatons, gold cuffs |
| Scarlet | Chain of the Scarlet Crusade | closed red helm crossed with steel bands, rivets round the brow | red plates, steel rims | a white tabard with the red flame over red plate and mail | big flared red gauntlets | mail, red knee cops | red boots |
| Imperial Plate | Imperial Plate | closed silver helm, its eyes and slit edged in gold, a tall crest of feathers | a great standing shield of blue and gold on each | silver breastplate traced in gold | silver, gold cuffs | silver | silver, gold edges |
| Deathbone | Deathbone Guardian | closed maroon helm caged in blue ribs | ribbed plates, blue spikes standing out | maroon plate in a cage of blue ribs, a skull at the belt | grey steel | maroon, ribbed | grey steel |
| Outrunner's | Outrunner's | violet scaled coif | square studded pads | violet scales banded in teal | teal cuffs | violet scale | bound violet boots |
| Heavy Mithril | Heavy Mithril | dark, closed, a horn out to each side | round domes | violet-grey plate, ringed and riveted | fur cuffs | grey plate | grey sabatons |
| Ornate Mithril | Ornate Mithril | black, eyes and slit edged in gold, horned | batwing plates | blue-green steel over midnight | blue steel | blue steel | blue steel |
| Warleader's | Warleader's | a crown of dark green steel leaves | leaves of steel, spines standing out | dark green leaves of steel over blue | green | green | green |
| Savage Gladiator | the Gladiator | closed pale helm under a blue brush of feathers | black hide, steel spikes | black hide and grey steel | dark hoops | chain skirts of teeth | black, belled |
| Valor (Warrior, Tier 0) | Battlegear of Valor | gunmetal helm, gold bands and wings, green gem | round gunmetal pauldrons, heavy gold rims, green gems | gunmetal, gold bands, green gems | heavy gold cuffs | big gold knee cops | gold-cuffed sabatons |
| Lightforge (Paladin, Tier 0) | Lightforge Armor | open gold crown-helm | two-tier gold pauldrons | gold cuirass over crimson, a crimson tabard with a gold sun | gold gauntlets | crimson, gold knees | gold sabatons |
| Might (Warrior, Molten Core) | Battlegear of Might (Tier 1) | a crown of steel spikes round an open black helm, a jagged steel guard over the jaw | dark domes, a great steel horn banded in gold standing off each, a jagged rim | black iron over a blue and gold lattice, blue tassets, a black cape with a gold lozenge | black, gold bands | gold knees | steel-toed black sabatons |
| Lawbringer (Paladin, Molten Core) | Lawbringer Armor (Tier 1) | closed gold helm, a slit for the eyes and one for the breath, tall gold fins | silver pauldrons, gold wings spread behind | silver plate with a shield at the breast, quilted white and gold skirts, a white cape with a gold sun | silver, gold cuffs | gold | silver sabatons |

Since 2026-12-23 (Steve: "It looks smooth like a bowling ball") every set but Recruit's is built of overlapping sheets of
metal, each with a thickness and a raised rim (`scripts/blender/platekit.py`): a helm of skull, brow, visor or cheeks, jaw
and neck guard with the dark inside showing at the eyes; a two-tier shoulder cap with sheets lapping down the arm; a gorget,
breastplate, waist hoops and tassets; elbow, forearm and hand plates; thigh plates, winged knees, greaves and lapped
sabatons. Since 2026-12-25 the shared suits' breastplates are beaten to the shape of a chest (`chest_form` and `vest`, `platekit.py`), cut to a V at the neck and a point at
the waist, with no skirt of plates where WoW's has none, and their shoulders have WoW's own outlines (`crest_pad`); the leather and mail fronts and the class sets' metal ones likewise. Their atlas is twice as fine (1024 × 512) and painted as worn metal: lit edges, dark laps, rivets, scratches,
dents, fluted and inlaid breastplates, with little shine. They're let out to a broader race's body (`reach` in
`armourkit.py`), and not rounded off in the game (`tessellate.ts`).

The Warrior's helm (a set's) is always closed or worn; a leather or cloth piece on him shows only as the colours.

**The Tier 1 sets** (Steve 2026-12-23: "sculpt new armour for all nine classes for Rift X, instead of recolours"), one for each
class, were remade from the pictures of WoW's own: their fins, horns, antlers and emblems are in `scripts/blender/tier1kit.py`, the shoulders
standing wide of the head and carried by the chest more than the arm (`SHO`). About 9,500 to 14,000 triangles a set.

**Leather sets** (2026-12-17): the Hunter's, the Rogue's and the Druid's leather likewise, a set per class over the
recoloured leather (`scripts/blender/leather.py`, built into the Rogue model and each race's), each after one of WoW's
best-remembered leather sets (our own names and models); her own hood stays off, the set's helm in its place. The
last class and the epics are each class's own (`CLASS_SETS`), and so are their names (Rogue Nightshade, Hunter
Tracker's, Druid Grand; `namer` in `src/engine/loot.ts`).

| Set | After (WoW) | Look |
|---|---|---|
| Scouting | Scouting | blue-black leather, cross-laced and buckled, a dark hood and mask |
| Blackened Defias | Defias Leather | green-black hide with violet-black bands and rivets, a red kerchief over the face |
| of the Fang | Embrace of the Viper | violet cloth with cobras in gold, a violet mask |
| Devilsaur | Devilsaur Leather | red cracked hide under brassy straps, torn fringes, spikes at the shoulder |
| Cadaverous | Cadaverous Garb | brown-black hide bound in pale cord round a great ring, a hood |
| Forest Leather | Forest Leather | moss green with brown panels and grey piping, a leather cap |
| Insignia | Insignia | dark red-brown hide with great steel studs, the breast open, a banded cap |
| Glyphed | Glyphed | indigo hide in tan bands with rivets, a dark red helm |
| Heraldic | Heraldic | black-red hide covered in brass studs, dark green straps, a horned helm |
| Wicked Leather | Wicked Leather | brown-black hide hung with bronze and steel rings, a headband |
| Shadowcraft (Rogue, Tier 0) | Shadowcraft (Tier 0) | violet-grey, a dark hood and mask, green gems |
| Beaststalker (Hunter, Tier 0) | Beaststalker (Tier 0) | gold-brown scale, a horned beast's skull for a helm, white fur |
| Wildheart (Druid, Tier 0) | Wildheart (Tier 0) | a violet robe, teal feather mantles and crest |
| Nightslayer (Rogue, Molten Core) | Nightslayer (Tier 1) | midnight steel cap with a fin, a blood-red mask, spiked round pauldrons, a steel skull over ribs at the breast, a red skull on the cape |
| Giantstalker (Hunter, Molten Core) | Giantstalker (Tier 1) | a winged, spiked steel helm open at the face, tall gold-framed slab pauldrons, steel and gold lames, a white fur ruff and a beast's skull, chevroned tassets |
| Cenarion (Druid, Molten Core) | Cenarion (Tier 1) | antlers and a wreath of leaves, mantles of leaves and branches, a laced tan robe with a skirt of leaves and white feathers |

Since 2026-12-23 (Steve, on the plate's remake: "Much better!") these are built of layers too (`scripts/blender/leatherkit.py`): panels
with a thickness, piped and stitched along their edges, lapping over a softer layer; a laced jerkin with a yoke and a waist
cincher, a buckled belt and strap, panels hanging over the hips; stiff pads lapping down the arm; strapped bracers and a guard on
the hand; boots with a folded cuff, laces, a toe cap and a sole; hoods with a rolled edge; fur in locks. Each has a cape of its own (players' capes are off for now: `src/ui/capes.ts`)
in its colours (it hides hers). Atlas and fit to the races as the plate's; not rounded off in the game either.


**Cloth and mail sets** (2026-12-17; rebuilt in layers with the Shaman's own mail 2026-12-23): the Mage's, the Priest's
and the Warlock's cloth likewise, a set per class over the recoloured cloth (`scripts/blender/cloth.py`, built into the
Mage model and each race's), each after one of WoW's best-remembered cloth sets (our own names and models); the set's
helm takes the place of her own hat, and its robe brings a cape in the set's colours. Woven, brocaded and embroidered
cloth in lapped panels edged with piping: a robe crossed at the breast, open in front over an under-robe, wide sleeves, a
sash or belt, soles and stitched toes (the paint and parts are leather's, `leatherkit.py`). The last class and the epics
are each class's own (`CLASS_SETS`). The Shaman's mail is drawn on the same body: a set for each of mail's five shared
classes (`MAIL_SETS` in `src/ui/gearLook.ts`), then his own Tier 0 and Tier 1.

| Set | After (WoW) | Look |
|---|---|---|
| Linen, cloth | Brown Linen | the Brown Linen Robe, its front and cuffs pale, a cowl |
| Azure Silk, cloth | Azure Silk | a sky-blue robe trimmed white, a silk hood |
| Black Mageweave, cloth | Black Mageweave | a brown-black robe hemmed in lavender scales, lavender clasps at the throat, a pointed scaled girdle, wide cuffs, a headband, a black and steel mantle with a fin at the neck |
| Shadoweave, cloth | Shadoweave | a violet robe under a long dark stole edged in gold, open over a pale shirt, a violet mask, mantles veined in teal and horned |
| Necropile, cloth | Necropile | a black robe bound in silver, an overskirt in two pale-edged points, a hood with a bone skull at the brow |
| Shimmering, cloth | Shimmering | leaf green over dark green, broad orange hems, a pointed front panel with a blue stone, leaves on the shoulders, a jewelled circlet |
| of Doan, cloth | Robe and Mantle of Doan | a crimson and black robe under a stole edged in violet, a crimson mantle in a violet frame with a fin at the neck, a hood |
| Windchaser, cloth | Windchaser | a brown robe worked in olive gold and sky blue, a blue brocade mantle in a gold frame, a circlet with a great blue stone |
| Imperial Red, cloth | Imperial Red | a red coat laced over white, black sleeves and skirts scrolled in gold, a circlet with a red stone |
| Arcane, cloth | Arcane | a broad blue wizard's hat, a charcoal robe under a teal stole, blue shoulders worked in gold |
| Turtle Scale, mail | Turtle Scale | big green shell scales bound in teal, a piece of shell on each shoulder, a green helm set with rings |
| Blue Dragonscale, mail | Blue Dragonscale | blue scales crossed with rose straps and old gold, broad blue shoulders with a steel fin, a scaled hood with two horns |
| Ebonhold, mail | Ebonhold | iron-black scales and midnight leather, great fluted pads stitched in gold, a closed helm edged in steel, two horns |
| Bloodlust, mail | Bloodlust | blood-red ridges over rust, red pads edged in bone, a closed horned helm |
| Magister's (Mage, Tier 0) | Magister's (Tier 0) | crimson and violet, gold-rimmed, a great collar fanned up behind the head |
| Devout (Priest, Tier 0) | Devout (Tier 0) | a lavender robe, a tall mitre, stepped square mantles |
| Dreadmist (Warlock, Tier 0) | Dreadmist (Tier 0) | a violet hood and mask crowned with spikes, glowing eyes, beasts' skulls on the shoulders |
| The Elements (Shaman, Tier 0, mail) | The Elements (Tier 0) | blue mail, bronze, a horned cap, a forked totem standing off each shoulder |
| Arcanist (Mage, Molten Core) | Arcanist (Tier 1) | a blue robe, violet and gold, an orange embroidered breast, a tall violet crown between two orange fins, fins fanned off the shoulders |
| Prophecy (Priest, Molten Core) | Prophecy (Tier 1) | a white robe, red stole and chevroned front panel, great round gold-rimmed shoulders, two hooked red and gold panels standing above the head |
| Felheart (Warlock, Molten Core) | Felheart (Tier 1) | a crimson robe over a black panel of skulls, a horned circlet, fel-green gems, skulled shoulders with banded horns |
| Earthfury (Shaman, Molten Core, mail) | Earthfury (Tier 1) | violet cloth and gold straps over black rock veined with lava, a horned black cowl with burning eyes, shoulders of split rock, a skirt fringed with gold teeth |
| Light Mail, mail | early mail | silver rings over teal, bone plates, orange leather |
| Chainmail, mail | the guards' chain | blue-black mail under tooled tan leather |
| Scalemail, mail | scale mail | grey pointed scales on midnight blue |
| Green Iron, mail | Green Iron | as the plate |
| Scarlet, mail | Chain of the Scarlet Crusade | as the plate |
| Green Dragonscale, mail | dragonscale mail | sage-green dragon scales with ragged edges, olive bands set with blue enamel, a scaled hood with a ridge of spines |


**Tiers 2, 2.5 and 3** (Steve 2026-12-23: "a census of all tiers from vanilla and build them"), sculpted from pictures of WoW's own, each
with a cape of its own, on every race that can wear it: `scripts/blender/tiers.py` (`tier2.py`, `tier25.py`, `tier3.py` on `tierkit.py`),
made into the game's by `node scripts/build-tiers.mjs`, a file a set and race in `public/models/tiers/`, fetched only when worn
(`src/ui/tierSets.ts`; Tier 1's look stands in till it's here). Their weapons share Tier 1's models: WoW's sets have none. **Tiers 4 to 10**, Outland's 27 sets and Northrend's 36, are made the same way (`tier4.py` to `tier10.py`, what they share in `tierkin.py`).
The Druid's and Priest's Tier 0 and 0.5 helms and shoulders are made the same way (`tier0.py`), theirs in `leather.py` and `cloth.py`
having strayed from WoW's: a bird of prey's head and tall feathered wings; a slim circlet, and square plates with flared panels behind.

| Set | Tier | Look |
|---|---|---|
| Wrath (Warrior) | 2 | indigo plate edged in bronze, a closed helm with a glowing green slit under an axe-crescent crest, crescent blades on the shoulders, skulls |
| Judgement (Paladin) | 2 | a deep charcoal hood over a red and gold mask bar and white eyes, holy books and a sword on the shoulders, gold tabard on a red-hemmed robe |
| Bloodfang (Rogue) | 2 | a tall pointed red hood, burning red eyes over a dark mask, red fangs sweeping up off the shoulders, crossed red straps |
| Dragonstalker (Hunter) | 2 | violet scale and gold, a dragon's head for a helm and one on each shoulder |
| Stormsage (Druid) | 2 | a golden cowl with antlers, bark shoulders with claws, a robe of leaves, a crescent buckle on fur |
| Netherwind (Mage) | 2 | violet with lines of cyan, a crown of tall horns, layered slab shoulders with an orb afloat over each |
| Transcendence (Priest) | 2 | a gilded halo behind the head streaming light, cream wings at the shoulders, a panel of teal runes |
| Nemesis (Warlock) | 2 | a horned skull mask in a hood, serpents over the shoulders with green orbs, green and violet robes |
| Ten Storms (Shaman) | 2 | a crested silver helm with horns, a wolf's head on each shoulder, a violet kilt of lozenges, chain and fur |
| Conqueror's (Warrior) | 2.5 | violet-blue shell edged in teal, a steel V of a visor, a great open jaw over each shoulder |
| Avenger's (Paladin) | 2.5 | the Conqueror's shape in orange and crimson, as WoW's |
| Deathdealer's (Rogue) | 2.5 | black and bronze, an insect's mask with cyan eyes, insect legs arching off the shoulders |
| Striker's (Hunter) | 2.5 | violet shell, a scorpion's sting for a crest, red knuckled shoulders with spines |
| Genesis (Druid) | 2.5 | tan, rose and green, a crest of olive fins, tall fins at the shoulders, swirled bracers |
| Enigma (Mage) | 2.5 | steel-blue wing cases over a teal robe, a tall pronged crown, a green scarab at the breast |
| Oracle (Priest) | 2.5 | olive over red, a crown of four tall prongs, tall green fins, bell cuffs |
| Doomcaller's (Warlock) | 2.5 | plum over olive, a small pronged circlet, thorned shoulders |
| Stormcaller's (Shaman) | 2.5 | red and amber, a golden spike at the brow, fans of spines, dark violet bracers |
| Dreadnaught (Warrior) | 3 | dark steel, a horned skull of a helm with eyes of ice, a lit skull over each shoulder, a tall plate by the neck |
| Redemption (Paladin) | 3 | silver and white, a winged half-helm with a visor of blue light, white wings rising from the shoulders |
| Bonescythe (Rogue) | 3 | olive plate lined in copper, a grey face guard under bare hair, bone spikes on round shoulders, a belt of teeth |
| Cryptstalker (Hunter) | 3 | russet shell, a crypt lord's head with bone mandibles and many red eyes, violet smoke off the shoulders |
| Dreamwalker (Druid) | 3 | a pointed gold helm with a great emerald, a face in shadow, green domes edged in gold with wisps of light, gold filigree |
| Frostfire (Mage) | 3 | a blue hood before two silver crescents, shoulders of ice crystals, cyan fire down a silver robe |
| Faith (Priest) | 3 | bare-headed under a ring of blue light, winged silver shoulders with rays, cream scrolls on silver-blue |
| Plagueheart (Warlock) | 3 | a dark hood barred in amber over goggles and green fangs, shoulders of glowing vials, amber and sea-green stripes |
| Earthshatterer (Shaman) | 3 | an iron-red helm of upright horns with fire behind it, a molten orb ringed in spikes on each shoulder, lava runes round the hem |

## Dungeons and raids

**Every dungeon and raid is one step on a single road, in WoW's order, picked at the Meeting Stone** (Steve, 2026-12-24: "Scrap rifts and difficulty. They are
chosen at the meeting stone. You can advance to the next dungeon when the previous one is beat once. They get harder in difficult to require gear from the
previous dungeon to comfortably finish it"; before that, that day: "vanilla dungeons, vanilla raids, tbc dungeons, tbc raids, wotlk dungeons, wotlk raids. With
each dungeon and raid also following wow sequencing"). There are no Nether Rifts any more, nor numbers to pick; each place has one difficulty. All are played the same: every boss stands where
WoW has him from the start, and with the last one down it's done; what's between is yours to clear or run past (Steve, 2026-12-25: "Should we simply have bosses be where they should be, and like in open zones, players can speed run but risk
pulling too many mobs, or clear them out as they go"; until then a bar filled by kills brought the boss out). No quests in them. The road: `ORDER` and `ROAD` in
`src/engine/rifts.ts` (the code still says rift); how it runs: `updateRift` in `sim.ts`; the numbers: `RIFT` and `RIFT_LOOT` in `tuning.ts`; the portal home: `src/ui/portal.ts`.

- **The Meeting Stone** stands alone in the middle of Stormwind's square, where the streets meet, on a round of brick with four waystones (`MEETING` in `town.ts`; the market is just off the square, by the landing), blue, not WoW's red (Steve: "Red looks nefarious"). It opens on the list of dungeons and raids (Steve, 2026-12-24), at the last you ran (at first, the furthest you've reached), each with the tier it leaves. It lists what's open to you with something left to do there; **Filters** has two ticks, both off at first, **Show unavailable** (those not open yet) and **Show completed**, which stay as set while the game's open. Tap one for what's left there, its set and tokens, its story (below, The Lore Library) and **Enter**; the arrows step along those listed. Any you've been in and not reset has Continue in place of Enter, and **Reset instance**, which takes you into it afresh.
  **Completed** is nothing left to do there (`src/ui/dungeonLeft.ts`): its boss beaten, and each of a raid's; every rare elite that roams it defeated; every companion and mount that drops only there found; and every set piece anyone there leaves your class, wherever it was found. A place that comes twice has its boss to beat each time. Its bosses' other loot doesn't count (Steve, 2026-12-28: "Set pieces yes but other drops are not required to collect"; "Companions and mounts should be needed too"), and there's no exploring: a dungeon's or raid's whole map shows from the start, with no places to discover.
  Till the first dungeon opens (Ragefire Chasm at level 13 for the Horde, Wailing Caverns at 17 for the Alliance) it does nothing: no card, no mark on the map (Steve, 2026-12-27; `stoneInUse`, `main.ts`).
  It **glows** when something has opened since you last looked (`stepsOpen`; "Meeting stones should glow when a new dungeon becomes available").
- **Each side's capital has its own dungeon** (Steve, 2026-12-28): Ragefire Chasm is closed to the Alliance and The Stockade to the Horde, never listed, and the road goes on past them (`closedTo`, `sides.ts`; `roadOf`, `rifts.ts`). Neither leaves a set, a companion or a mount. The Lore Library and the achievements ask a character for nothing in them, nor in a zone or for a mob, companion or mount only the other side can get to (`offLimits`, `maps/pact.ts`).
- **A step opens** at its level, whatever's been beaten (Steve, 2026-12-30: "Dungeons shouldn't be locked until the previous one is completed anymore. At level 60 it should be too difficult to do black wing lair until Molten core has been completed and it's loot obtained, and so on, however before molten core then being the correct level and having found loot from quests and other dungeons should be enough"; `stepOpen`). So everything from Tier 0.5 on opens at 60, and how hard it is does the rest.

| Places, in order | Level | Leaves | Enemies' health, first to last (ordinary mobs never under 1.1× outside) | Damage (the same) |
|---|---|---|---|---|
| Ragefire Chasm to the Sunken Temple: 17 dungeons by level (16 to each side) | 13 to 50 | a rare, or 20% of the time an epic | 1.1× outside | 1.1× outside |
| Blackrock Depths, Lower Blackrock Spire, Dire Maul East, West and North, Upper Blackrock Spire, Scholomance, Stratholme Living and Dead Side | 52 to 58 | Tier 0 | 1.1× outside | 1.1× outside |
| The same nine again, picked for themselves ("Tier 0 and tier 0.5 need to be selections so players can get all tier 0") | 60 | Tier 0.5 | 1.25× to 1.95× | 1.4× to 2.7× |
| Molten Core | 60 | Tier 1 | 3.3× | 4.9× |
| Onyxia's Lair, Blackwing Lair | 60 | Tier 2 | 4.8× to 5.6× | 5.9× to 6.3× |
| Zul'Gurub, the Ruins and the Temple of Ahn'Qiraj | 60 | Tier 2.5 | 7× to 8.6× | 7× to 7.7× |
| Naxxramas | 60 | Tier 3 | 10.3× | 8.4× |
| Outland's sixteen dungeons, Karazhan, Gruul's Lair, Magtheridon's Lair | 60 | Tier 4 | 13.8× to 17.3× | 10.1× to 11.7× |
| Serpentshrine Cavern, the Eye | 60 | Tier 5 | 18.6× to 20.9× | 12.2× to 13.2× |
| Hyjal, the Black Temple, Zul'Aman, the Sunwell | 60 | Tier 6 | 25× to 29.8× | 14.7× to 16.5× |
| Northrend's sixteen dungeons, Naxxramas again, the Obsidian Sanctum, the Eye of Eternity, the Vault of Archavon | 60 | Tier 7 | 33.6× to 42× | 17.8× to 20.6× |
| Ulduar | 60 | Tier 8 | – | – |
| The Trial of the Crusader | 60 | Tier 9 | – | – |
| Icecrown Citadel, the Ruby Sanctum | 60 | Tier 10 | – | – |

  A raid not in the game yet isn't on the road till it is, and a set waits till each before it has a place: the Ruby Sanctum for Ulduar, the Trial and the Citadel.
- **How hard** (`hard` in `ROAD`): each set's first place is made to be had in the whole of the set before, and the rest of its places are a little harder each. A step of `hard` to 5 has 1.25× the last's health and hits 1.4× as hard, each after 5 1.06× and 1.05×, each after 10 1.039× and 1.018×, each after 40 1.03× and 1.019×; a set is ten steps on from the last.
- **The bosses are evened out** (`BOSS_EASE` in `src/engine/bossEase.ts`): their moves differ far more than their numbers, so each place's last boss, his escort and whom he calls in have their health and blows multiplied by a number of the place's own, measured with every class (`scripts/playtest/guardian.ts`). A bot with one life beats the raids' and later dungeons' about eight times in ten in the whole of the set before, under half the time one set behind and one in five two behind; Tier 0.5's nearly always in Tier 0, and about nine in ten in the blues of the levelling dungeons (all numbers Claude's).
- **Bosses hold their ground** (Steve, 2026-12-30: "I found the trash mobs harder than the bosses now ... make bosses and sub bosses a little harder"). Every blow used to make a boss flinch, and with no global cooldown he hardly got to swing: now nothing of yours interrupts a dungeon's or raid's boss but a stun or a kick. He rests a fifth as long between blows as his kind elsewhere (`RIFT.quick`), each blow 0.7× as hard (`RIFT.blow`). And while he's fighting you, your health and your pet's don't come back by themselves, only by your heals, kills and potions.
- **Their blows** (`BLOW_EASE`, 2026-12-27): once a blow begun always lands, a wide boss who used to swing past you hit harder than he was measured at, so 42 places' last bosses' blows (his escort's too) are 0.42 to 0.86× what they'd be, which makes the damage taken what it was. Ordinary mobs' shots in dungeons and raids do 0.7× (`SHOT.deep`).
- **The classes against them** (`BOSS_CLASS`, in every boss's fight there; Claude's numbers, measured 2026-12-30 so each class wins about as often): what each deals and takes, what it takes below level 60 and in Tier 0.5 (early), and how much of its healing works on it in the fight. Except in Diablo mode, a boss from Tier 0.5 on hits those it slows most more softly still.

  | Class | Deals | Takes | Early | Healing | Takes, × with the global cooldown |
  |---|---|---|---|---|---|
  | Warrior | 1× | 0.5× | 1× | 1× | 1× |
  | Hunter | 1× | 0.65× | 1× | 1× | 0.6× |
  | Mage | 0.95× | 0.6× | 0.75× | 1× | 0.5× |
  | Rogue | 1× | 0.6× | 1× | 1× | 1× |
  | Priest | 1.2× | 2.5× | 1.4× | 0.3× | 0.85× |
  | Warlock | 1.1× | 0.68× | 0.9× | 1× | 0.7× |
  | Paladin | 1.2× | 1.3× | 1.3× | 1× | 0.8× |
  | Shaman | 1× | 1.9× | 0.8× | 0.35× | 0.55× |
  | Druid (Bear) | 1× | 1.75× | 0.9× | 0.4× | 0.8× |
  | Druid (Cat) | 0.8× | 1.5× | 1× | 0.4× | 1× |
  | Death Knight | 1.25× | 0.55× | 1.2× | 1× | 1× |
- **The way in.** You start at the way in (Steve, 2026-12-24: "so players are encouraged to make their way through the dungeons, not farm mobs at the start") with the last boss's name at the top (a raid: how many of its bosses are down). Along the way to him (within 12 m of it) at most **15** packs stand, **22** in a raid with three bosses or more, and at most **40** on the round of all a raid's bosses (`RIFT.packs`, `sparePacks` in `packs.ts`); wherever 14 m of the way had none by it, one from off it stands there (`standInWay`), so none can be strolled into. None stand by the tents at the way in. The golden arrow leads to the next boss: in a raid the nearest still standing, but one you've come up to and gone on past, then the last. What you kill stays dead, and there's no timer.
- **Running past them** (Steve, 2026-12-25: "Consider how / why people don't speed run in wow. There's the daze debuff that does most of the work to deter it"; `HUNT` and `DAZE` in `tuning.ts`, the numbers Claude's after [WoW's](https://warcraft.wiki.gg/wiki/Dazed)). In a dungeon or raid:
  - its mobs notice you from **12 m** if nothing's between (7.5 m out in the zones), and never give up: they follow by the way you went, and only lose you after 6 s with no sight of you or your trail (or once you're back at the tents, or fallen). Bosses keep to their rooms.
  - once you've been running for 1.2 s, whatever's after you runs **8/7 as fast as you** (WoW's 8 yards a second to your 7), strikes as it runs with 2.4 m more reach, and its shots lead you. Your auto attack doesn't hit what's behind you as you run.
  - you can't parry or block a blow from behind as you run (anywhere, not only in a dungeon), and it may **daze** you: half speed for 4 s. The chance is 20% from one of your level, 4% more for each level above you and less for each below, 40% at most; none before level 6, growing to the full by level 30 (about 7% at 10). A blow your shield soaks up whole never dazes.
  - past 12 on you at once, one more strikes at a time for every 3 and one more casts for every 4.
  Standing and fighting, nothing of this changes. Bots that ran past everything to the boss fell 1 to 9 times (most dungeons cleared cost none), and seldom saved much time (`RUN=1` in `scripts/playtest/rift.ts`).
- **A raid's bosses** wait in their rooms and can be left be (Steve, 2026-12-24: "Sub bosses should be optional"), each with 0.45× a guardian's health and blows (a dungeon's other bosses 1.2× in the levelling dungeons, 1.1× to 0.85× in Tier 0.5's, 0.6× past Molten Core: `RIFT.other`) and each leaving an epic of no set, as good as a piece of the set before (Steve, 2026-12-24: no token, "or it'd be too quickly and easy to farm the full set. However they should drop a non set epic"). Its last boss is its guardian (0.75× a dungeon's strength for his kind, being made harder).
- **The boss** (`docs/guardians.md`) stands with his escort in his own room, where WoW has him (`bossRoom` in `packs.ts`), and waits there for you. He's down, and it's over: his skull goes from the maps and a blue portal opens for home. What's still on the ground comes home with you, as far as your bag has room.
- **Loot** (Steve, 2026-12-24: "Dungeons 1-59, final boss drops an epic. Sub bosses drop a rare. Dungeons 60+, final boss drops a token and set piece, sub bosses drop a non set epic"), every time. The last boss of a place with a set leaves a token, a non-set piece **and**, 35% of the time (`end`; Steve, 2026-12-30: "Don't guarantee a drop from the final boss either - so it gives the excitement"; every time till then), if WoW's leaves any piece your class wears, that (Steve, 22:12: "bosses should drop a set piece and a non set piece. So it could be a set helmet and a non piece sword"). Tier 0's places, below 60, go by the second rule too ("Basically anything with a set piece should drop from the final boss. Other bosses a standalone" epic), but which pieces are whose is WoW's own since 2026-12-29 (`docs/set-drops.md`): any other boss who has one for your class leaves it 20% of the time besides his epic (`RIFT_LOOT.piece`; WoW's own rate is about that), or 35% if it's bracers, a belt or boots (`small`; Steve, 2026-12-30: "if the main pieces come easy those smaller items like bracers shouldn't be harder"), a rare elite who has one always, and a dungeon's ordinary mobs each of theirs 35% of the time over a full clear, spread evenly over its packs. Emalon's, Koralon's and Toravon's in the Vault of Archavon come once you've got as far as Ulduar, the Trial of the Crusader and Icecrown Citadel (it or the place before it beaten: `stepReached`). Where there's no set, any boss leaves a rare, or an epic 20% of the time (Steve, later that day: "Dungeons with no set: have bosses drop a rare with a chance of an epic"). The mobs' own drops are 15% likelier to be blue, and carry 15% more coin, a step (6% past 10).
- **Nothing comes back till you reset it** (Steve, 2026-12-30: "Mobs in instances shouldn't respawn until the instance is reset"): every mob, boss, escort and rare elite you've killed in a dungeon or raid stays dead, one of a pack too, whether you leave, fall, log out or go into another meanwhile. Each place is kept by itself (`Rift.slain`, `State.kept`) till **Reset instance** at the Meeting Stone. Only if an update lays the place out otherwise are its mobs back.
- **Set pieces and tokens** (Steve, 2026-12-24: "Have it so bosses drop a random piece for the set. They will also drop a token. Trade X tokens for a set piece. So always progressing"): a piece may come whether you've had it or not ("Even pieces that have been got can drop again, like in wow. Makes it that much sweeter the right piece drops"), from whoever WoW has leave it (above), and the last boss of any place with a set always leaves a **token** of it, straight to your purse (`State.recent.tokens`, the character's own; they take no room). **Four tokens** buy the piece of that set you choose, at the Meeting Stone: Set pieces on the set's page, where the ones you've found are ticked and each says who leaves it. It goes into your bag, so it needs room there. A token buys only its own set.
- **XP:** a dungeon's mobs give **0.35×** what they would outdoors (`RIFT.xp`; 0.3× till they were fewer and stronger, 2026-12-29), its bosses all of theirs: a whole one gives about a level at 20 and half of one near 60 (half what it did, levels taking twice as long: Steve 2026-12-30, dungeons "are primarily to get better gear, that will help with quests"). Questing levels you faster; a dungeon is for its gear (Steve, 2026-12-25: "Dungeons are a bit OP for xp. I've got a level and a half and the boss hasn't spawned yet"; the number is Claude's, measured with `scripts/playtest/rift.ts`).
- **Leaving:** the Hearthstone. It waits as you left it, the dead still dead, and so it does if you close the game; or start another (one at a time). No flying or walking out.
- **On the maps** (Steve, 2026-12-29: "Show sub boss locations on the mini map and map"; `bossesUp`, `sim.ts`): each boss before the last has a bronze skull on the mini map and the full map till he's down, the nearest at the mini map's edge if none is in it; the last's is red and bigger on both (Steve, 2026-12-29: "skull not sword"), at the mini map's edge till you're near. Tap one on the full map for his name.
- **Falling:** you run back from the way in; the dead stay dead, the boss is whole again.

### Bosses' own loot

Steve, 2026-12-24: "Don't introduce Legendaries yet. But yes add bosses classic loot". Outland and Northrend the same day ("Yes do it for tbc and wotlk"). Nearly every boss of the dungeons and raids leaves WoW's best-known weapons and shields of his own (`src/engine/bossLoot.ts`, `bossLootFar.ts`), only ever ones your class can use, each with its own model and picture. Who leaves which was checked against WoW's drop tables one by one (Steve, 2026-12-29: "check the standalone items for the right bosses too"): all who share a piece there leave it, a dungeon's rare elites have their own, and a piece whose owner isn't in the game stays with the last boss. No legendaries. (What follows is Claude's.)

- **Armour** (Steve, 2026-12-24: "Names, plus the iconic pieces modelled"): 695 pieces of it, listed boss by boss in `docs/boss-armour.md`: WoW's names, each drawn by itself after WoW's own model of it, and fifty famous helms, shoulders and chests modelled in the round.
- **How often** (`RIFT_LOOT`): three quarters of the non-set pieces bosses leave are one of their own (`own`), the rest any epic (or rare, where there's no set).
- **How good** (`bossItem`): a rare (1.5× a green's points) in the levelling dungeons, five levels above the dungeon's, and at Tier 0; past that an epic: a weapon, shield or orb with the points of the place's own set, armour between the set before's and its own. 60% go to your class's main attribute, the rest to Stamina.
- **At the Meeting Stone**: Drops on a place's page goes boss by boss, the last one's too (Steve, 2026-12-29: "show sub boss loot as well as main boss loot"): those of his own your class can use, ticked once you've had them (`Recent.arms`), and the set pieces he may leave before them; then the rare elites with something of their own, the ordinary mobs' set pieces (Other enemies), and which bosses leave only a random one (`dropsAt`, `src/ui/dungeonLeft.ts`). Of these only the set pieces count towards Completed: those somebody there leaves, so a place whose bosses leave none has none to find.
- **A Druid's staves**: the bosses' staves that were made for one in WoW (Hydrocane, Pillar of Ferocity and thirteen more: `both` in the tables) go to Druids as two-handers and to casters as ever.

| Boss | Leaves |
| --- | --- |
| Taragaman the Hungerer (Ragefire Chasm) | Cursed Felblade (one-handed sword) |
| Kresh (Wailing Caverns) | Kresh's Back (shield) |
| Verdan the Everliving (Wailing Caverns) | Living Root (staff) |
| Lord Pythas (Wailing Caverns) | Stinging Viper (one-handed mace) |
| Lord Serpentis (Wailing Caverns) | Venomstrike (bow) |
| Sneed's Shredder (The Deadmines) | Buzzer Blade (dagger) |
| Mr. Smite (The Deadmines) | Smite's Mighty Hammer (two-handed mace), Smite's Reaver (one-handed axe) |
| Captain Greenskin (The Deadmines) | Emberstone Staff (staff), Impaling Harpoon (spear) |
| Cookie (The Deadmines) | Cookie's Tenderizer (one-handed mace) |
| Edwin VanCleef (The Deadmines) | Cruel Barb (one-handed sword) |
| Razorclaw the Butcher (Shadowfang Keep) | Butcher's Cleaver (one-handed axe) |
| Commander Springvale (Shadowfang Keep) | Arced War Axe (two-handed axe) |
| Odo the Blindwatcher (Shadowfang Keep) | Odo's Ley Staff (staff) |
| Archmage Arugal (Shadowfang Keep) | Meteor Shard (dagger) |
| Lorgus Jett (Blackfathom Deeps) | Fallenroot Longbow (bow) |
| Twilight Lord Kelris (Blackfathom Deeps) | Rod of the Sleepwalker (staff) |
| Old Serra'kis (Blackfathom Deeps) | Bite of Serra'kis (dagger) |
| Aku'mai (Blackfathom Deeps) | Strike of the Hydra (two-handed sword) |
| Kam Deepfury (The Stockade) | Kam's Walking Stick (staff) |
| Bruegal Ironknuckle, a rare elite (The Stockade) | Prison Shank (dagger), Iron Knuckles (fist weapon) |
| Fallen Champion, a rare elite (Scarlet Monastery Graveyard) | Morbid Dawn (two-handed sword) |
| Azshir the Sleepless, a rare elite (Scarlet Monastery Graveyard) | Necrotic Wand (wand) |
| Viscous Fallout (Gnomeregan) | Hydrocane (staff) |
| Electrocutioner 6000 (Gnomeregan) | Electrocutioner Leg (one-handed sword) |
| Crowd Pummeler 9-60 (Gnomeregan) | Manual Crowd Pummeler (two-handed mace) |
| Mekgineer Thermaplugg (Gnomeregan) | Thermaplugg's Left Arm (two-handed axe), Thermaplugg's Central Core (shield) |
| Dark Iron Ambassador, a rare elite (Gnomeregan) | Glass Shooter (gun) |
| Aggem Thorncurse (Razorfen Kraul) | Death Prophet Spine (staff) |
| Overlord Ramtusk (Razorfen Kraul) | Corpsemaker (two-handed axe) |
| Agathelos the Raging (Razorfen Kraul) | Swinetusk Shank (dagger) |
| Charlga Razorflank (Razorfen Kraul) | Heart of Agamaggan (shield) |
| Blind Hunter, a rare elite (Razorfen Kraul) | Nightstalker Bow (bow) |
| Arcanist Doan (Scarlet Monastery Library) | Illusionary Rod (staff), Hypnotic Blade (dagger) |
| Herod (Scarlet Monastery Armory) | Ravager (two-handed axe) |
| Scarlet Commander Mograine (Scarlet Monastery Cathedral) | Aegis of the Scarlet Commander (shield), Mograine's Might (two-handed mace) |
| High Inquisitor Whitemane (Scarlet Monastery Cathedral) | Hand of Righteousness (one-handed mace) |
| Amnennar the Coldbringer (Razorfen Downs) | Coldrage Dagger (dagger), Plaguerot Sprig (wand) |
| Ragglesnout, a rare elite (Razorfen Downs) | X'caliboar (two-handed sword) |
| Galgann Firehammer (Uldaman) | Galgann's Firehammer (one-handed mace), Galgann's Fireblaster (gun) |
| Archaedas (Uldaman) | Stoneslayer (two-handed sword), Baelog's Shortbow (bow), Olaf's All Purpose Shield (shield), Stone Keeper Spire (staff) |
| Antu'sul (Zul'Farrak) | Sang'thraze the Deflector (one-handed sword), The Hand of Antu'sul (one-handed mace) |
| Witch Doctor Zum'rah (Zul'Farrak) | Zum'rah's Vexing Cane (staff) |
| Gahz'rilla (Zul'Farrak) | Gahz'rilla Fang (dagger) |
| Chief Ukorz Sandscalp (Zul'Farrak) | Jang'thraze the Protector (one-handed sword) |
| Noxxion (Maraudon) | Noxious Shooter (wand) |
| Celebras the Cursed (Maraudon) | Claw of Celebras (fist weapon) |
| Landslide (Maraudon) | Cloud Stone (orb) |
| Tinkerer Gizlock (Maraudon) | Inventor's Focal Sword (one-handed sword), Megashot Rifle (gun) |
| Rotgrip (Maraudon) | Gatorbite Axe (two-handed axe) |
| Princess Theradras (Maraudon) | Princess Theradras' Scepter (two-handed mace), Blade of Eternal Darkness (dagger) |
| Dreamscythe (The Temple of Atal'Hakkar) | Drakestone (orb), Smoldering Claw (spear) |
| Weaver (The Temple of Atal'Hakkar) | Drakestone (orb), Smoldering Claw (spear) |
| Morphaz (The Temple of Atal'Hakkar) | Drakestone (orb), Smoldering Claw (spear) |
| Hazzas (The Temple of Atal'Hakkar) | Drakestone (orb), Smoldering Claw (spear) |
| Avatar of Hakkar (The Temple of Atal'Hakkar) | Spire of Hakkar (staff) |
| Shade of Eranikus (The Temple of Atal'Hakkar) | Dragon's Call (one-handed sword), Dire Nail (dagger) |
| High Interrogator Gerstahn (Blackrock Depths) | Enthralled Sphere (orb) |
| Gorosh the Dervish (Blackrock Depths) | Flarethorn (dagger) |
| Pyromancer Loregrain (Blackrock Depths) | Kindling Stave (staff) |
| Houndmaster Grebmar (Blackrock Depths) | Houndmaster's Bow (bow), Houndmaster's Rifle (gun) |
| Phalanx (Blackrock Depths) | Bloodfist (fist weapon) |
| Magmus (Blackrock Depths) | Magmus Stone (orb) |
| Emperor Dagran Thaurissan (Blackrock Depths) | Ironfoe (one-handed mace), Dreadforge Retaliator (two-handed axe), Lefty's Brass Knuckle (fist weapon) |
| Shadow Hunter Vosh'gajin (Lower Blackrock Spire) | Blackcrow (crossbow) |
| Overlord Wyrmthalak (Lower Blackrock Spire) | Chillpike (spear), Trindlehaven Staff (staff), Relentless Scythe (two-handed sword), Burstshot Harquebus (gun) |
| Ghok Bashguud, a rare elite (Lower Blackrock Spire) | Bashguuder (one-handed mace), Hurd Smasher (fist weapon) |
| Crystal Fang, a rare elite (Lower Blackrock Spire) | Fang of the Crystal Spider (dagger) |
| Zevrim Thornhoof (Dire Maul East) | Satyr's Bow (bow) |
| Lethtendris (Dire Maul East) | Lethtendris's Wand (wand) |
| Alzzin the Wildshaper (Dire Maul East) | Fiendish Machete (one-handed sword) |
| Tendris Warpwood (Dire Maul West) | Stoneflower Staff (staff), Petrified Bark Shield (shield) |
| Immol'thar (Dire Maul West) | Blade of the New Moon (dagger) |
| Prince Tortheldrin (Dire Maul West) | Stoneshatter (crossbow), Xorothian Firestick (gun) |
| Captain Kromcrush (Dire Maul North) | Monstrous Glaive (spear) |
| Cho'Rush the Observer (Dire Maul North) | Mana Channeling Wand (wand) |
| King Gordok (Dire Maul North) | Barbarous Blade (two-handed sword), Treant's Bane (two-handed axe) |
| Warchief Rend Blackhand (Upper Blackrock Spire) | Dal'Rend's Sacred Charge (one-handed sword), Dal'Rend's Tribal Guardian (one-handed sword), Felstriker (dagger), Blackhand Doomsaw (spear) |
| General Drakkisath (Upper Blackrock Spire) | Draconian Deflector (shield), Blackblade of Shahram (two-handed sword) |
| Kirtonos the Herald (Scholomance) | Mirah's Song (one-handed sword) |
| Jandice Barov (Scholomance) | Barovian Family Sword (two-handed sword) |
| Doctor Theolen Krastinov (Scholomance) | Ancient Bone Bow (bow) |
| Lorekeeper Polkelt (Scholomance) | Ancient Bone Bow (bow) |
| The Ravenian (Scholomance) | Ancient Bone Bow (bow) |
| Instructor Malicia (Scholomance) | Ancient Bone Bow (bow) |
| Lord Alexei Barov (Scholomance) | Ancient Bone Bow (bow) |
| Lady Illucia Barov (Scholomance) | Ancient Bone Bow (bow) |
| Darkmaster Gandling (Scholomance) | Headmaster's Charge (staff), Witchblade (dagger) |
| Cannon Master Willey (Stratholme Main Gate) | Willey's Back Scratcher (fist weapon), Willey's Portable Howitzer (gun) |
| Balnazzar (Stratholme Main Gate) | Demonshear (two-handed sword), Hammer of the Grand Crusader (two-handed mace), Gift of the Elven Magi (dagger) |
| Skul, a rare elite (Stratholme Main Gate) | Skul's Ghastly Touch (wand) |
| Baroness Anastari (Stratholme Service Entrance) | Screeching Bow (bow) |
| Nerub'enkan (Stratholme Service Entrance) | Husk of Nerub'enkan (shield) |
| Ramstein the Gorger (Stratholme Service Entrance) | Slavedriver's Cane (staff) |
| Baron Rivendare (Stratholme Service Entrance) | Runeblade of Baron Rivendare (two-handed sword), Skullforge Reaver (one-handed sword), Bonescraper (dagger) |
| Stonespine, a rare elite (Stratholme Service Entrance) | Gargoyle Shredder Talons (fist weapon) |
| Garr (Molten Core) | Drillborer Disk (shield), Aurastone Hammer (one-handed mace), Brutality Blade (one-handed sword), Gutgore Ripper (dagger), Obsidian Edged Blade (two-handed sword) |
| Gehennas (Molten Core) | Crimson Shocker (wand), Sorcerous Dagger (dagger) |
| Baron Geddon (Molten Core) | Obsidian Edged Blade (two-handed sword) |
| Shazzrah (Molten Core) | Crimson Shocker (wand), Sorcerous Dagger (dagger) |
| Lucifron (Molten Core) | Crimson Shocker (wand), Sorcerous Dagger (dagger) |
| Magmadar (Molten Core) | Obsidian Edged Blade (two-handed sword), Striker's Mark (bow), Earthshaker (two-handed mace), Eskhandar's Right Claw (fist weapon), Eskhandar's Left Claw (fist weapon) |
| Golemagg the Incinerator (Molten Core) | Obsidian Edged Blade (two-handed sword), Staff of Dominance (staff), Azuresong Mageblade (one-handed sword), Blastershot Launcher (gun) |
| Sulfuron Harbinger (Molten Core) | Crimson Shocker (wand), Sorcerous Dagger (dagger), Shadowstrike (spear) |
| Majordomo Executus (Molten Core) | Core Hound Tooth (dagger), Finkle's Lava Dredger (two-handed mace) |
| Ragnaros (Molten Core) | Perdition's Blade (dagger), Bonereaver's Edge (two-handed sword), Spinal Reaper (two-handed axe), Malistar's Defender (shield) |
| Onyxia (Onyxia's Lair) | Deathbringer (one-handed axe), Vis'kag the Bloodletter (one-handed sword) |
| Razorgore the Untamed (Blackwing Lair) | Spineshatter (one-handed mace), The Untamed Blade (two-handed sword) |
| Vaelastrasz the Corrupt (Blackwing Lair) | Dragonfang Blade (dagger), Red Dragonscale Protector (shield) |
| Broodlord Lashlayer (Blackwing Lair) | Heartstriker (bow), Maladath, Runed Blade of the Black Flight (one-handed sword) |
| Firemaw (Blackwing Lair) | Drake Talon Cleaver (two-handed axe), Shadow Wing Focus Staff (staff), Claw of the Black Drake (fist weapon) |
| Ebonroc (Blackwing Lair) | Drake Talon Cleaver (two-handed axe), Shadow Wing Focus Staff (staff), Dragonbreath Hand Cannon (gun) |
| Flamegor (Blackwing Lair) | Drake Talon Cleaver (two-handed axe), Shadow Wing Focus Staff (staff), Dragon's Touch (wand), Herald of Woe (two-handed mace) |
| Chromaggus (Blackwing Lair) | Ashjre'thul, Crossbow of Smiting (crossbow), Chromatically Tempered Sword (one-handed sword), Claw of Chromaggus (dagger), Elementium Reinforced Bulwark (shield) |
| Nefarian (Blackwing Lair) | Ashkandi, Greatsword of the Brotherhood (two-handed sword), Crul'shorukh, Edge of Chaos (one-handed axe), Lok'amir il Romathis (one-handed mace), Staff of the Shadow Flame (staff) |
| High Priest Venoxis (Zul'Gurub) | Fang of Venoxis (dagger) |
| High Priestess Jeklik (Zul'Gurub) | Jeklik's Crusher (two-handed mace) |
| Gahz'ranka (Zul'Gurub) | Nat Pagle's Fish Terminator (staff), Tigule's Harpoon (spear) |
| Jin'do the Hexxer (Zul'Gurub) | Jin'do's Judgement (staff), Jin'do's Hexxer (one-handed mace) |
| High Priestess Arlokk (Zul'Gurub) | Arlokk's Grasp (fist weapon) |
| High Priest Thekal (Zul'Gurub) | Zulian Slicer (one-handed sword), Thekal's Grasp (fist weapon) |
| Gri'lek (Zul'Gurub) | Gri'lek's Carver (two-handed axe) |
| Hazza'rah (Zul'Gurub) | Thoughtblighter (wand) |
| Renataki (Zul'Gurub) | Renataki's Soul Conduit (one-handed sword), Pitchfork of Madness (spear) |
| Wushoolay (Zul'Gurub) | Wushoolay's Poker (dagger), Hoodoo Hunting Bow (bow) |
| High Priestess Mar'li (Zul'Gurub) | Mar'li's Touch (wand) |
| Bloodlord Mandokir (Zul'Gurub) | Halberd of Smiting (spear), Mandokir's Sting (bow), Warblade of the Hakkari (one-handed sword) |
| Hakkar (Zul'Gurub) | Ancient Hakkari Manslayer (one-handed axe), Warblade of the Hakkari (one-handed sword), Fang of the Faceless (dagger), Zin'rokh, Destroyer of Worlds (two-handed sword), Touch of Chaos (wand), Aegis of the Blood God (shield), Gurubashi Dwarf Destroyer (gun) |
| Kurinnaxx (Ruins of Ahn'Qiraj) | Qiraji Sacrificial Dagger (dagger) |
| General Rajaxx (Ruins of Ahn'Qiraj) | Manslayer of the Qiraji (two-handed sword) |
| Buru the Gorger (Ruins of Ahn'Qiraj) | Buru's Skull Fragment (shield) |
| Ayamiss the Hunter (Ruins of Ahn'Qiraj) | Stinger of Ayamiss (one-handed mace), Bow of Taut Sinew (bow) |
| Ossirian the Unscarred (Ruins of Ahn'Qiraj) | Crossbow of Imminent Doom (crossbow), Sand Polished Hammer (one-handed mace), Staff of the Ruins (staff) |
| The Prophet Skeram (Temple of Ahn'Qiraj) | Hammer of Ji'zhi (two-handed mace), Staff of the Qiraji Prophets (staff) |
| Lord Kri (Temple of Ahn'Qiraj) | Wand of Qiraji Nobility (wand) |
| Battleguard Sartura (Temple of Ahn'Qiraj) | Silithid Claw (fist weapon) |
| Fankriss the Unyielding (Temple of Ahn'Qiraj) | Ancient Qiraji Ripper (one-handed sword), Barb of the Sand Reaver (spear) |
| Viscidus (Temple of Ahn'Qiraj) | Sharpened Silithid Femur (one-handed sword) |
| Princess Huhuran (Temple of Ahn'Qiraj) | Huhuran's Stinger (bow) |
| Ouro (Temple of Ahn'Qiraj) | Wormscale Blocker (shield), Larvae of the Great Worm (gun) |
| Emperor Vek'nilash (Temple of Ahn'Qiraj) | Kalimdor's Revenge (two-handed sword) |
| C'Thun (Temple of Ahn'Qiraj) | Dark Edge of Insanity (two-handed axe), Death's Sting (dagger), Scepter of the False Prophet (one-handed mace) |
| Grand Widow Faerlina (Naxxramas) | Widow's Remorse (one-handed sword), The Widow's Embrace (one-handed mace) |
| Maexxna (Naxxramas) | Maexxna's Fang (dagger), Wraith Blade (one-handed sword) |
| Patchwerk (Naxxramas) | Severance (two-handed axe), The Plague Bearer (shield), Wand of Fates (wand) |
| Grobbulus (Naxxramas) | Midnight Haze (dagger), The End of Dreams (one-handed mace), Toxin Injector (gun) |
| Gluth (Naxxramas) | Claymore of Unholy Might (two-handed sword), Death's Bargain (shield) |
| Thaddius (Naxxramas) | Spire of Twilight (staff), The Castigator (one-handed mace) |
| Instructor Razuvious (Naxxramas) | Iblis, Blade of the Fallen Seraph (one-handed sword), Wand of the Whispering Dead (wand) |
| Thane Korth'azz (Naxxramas) | Corrupted Ashbringer (two-handed sword), Soulstring (bow), Maul of the Redeemed Crusader (two-handed mace) |
| Lady Blaumeux (Naxxramas) | Corrupted Ashbringer (two-handed sword), Soulstring (bow), Maul of the Redeemed Crusader (two-handed mace) |
| Sir Zeliek (Naxxramas) | Corrupted Ashbringer (two-handed sword), Soulstring (bow), Maul of the Redeemed Crusader (two-handed mace) |
| Baron Rivendare (Naxxramas) | Corrupted Ashbringer (two-handed sword), Soulstring (bow), Maul of the Redeemed Crusader (two-handed mace) |
| Noth the Plaguebringer (Naxxramas) | Hatchet of Sundered Bone (one-handed axe) |
| Loatheb (Naxxramas) | Brimstone Staff (staff), The Eye of Nerub (spear) |
| Sapphiron (Naxxramas) | The Face of Death (shield), Claw of the Frost Wyrm (fist weapon) |
| Kel'Thuzad (Naxxramas) | Gressil, Dawn of Ruin (one-handed sword), Kingsfall (dagger), Might of Menethil (two-handed mace), Nerubian Slavemaker (crossbow), Soulseeker (staff), Hammer of the Twisting Nether (one-handed mace), Doomfinger (wand), The Hungering Cold (one-handed sword) |
| Watchkeeper Gargolmar (Hellfire Ramparts) | Blood Knight Defender (shield) |
| Omor the Unscarred (Hellfire Ramparts) | Crystalfire Staff (staff) |
| Vazruden the Herald (Hellfire Ramparts) | Hellreaver (spear), Feltooth Eviscerator (dagger) |
| The Maker (The Blood Furnace) | Diamond-Core Sledgemace (one-handed mace) |
| Broggok (The Blood Furnace) | Legion Blunderbuss (gun) |
| Keli'dan the Breaker (The Blood Furnace) | Warsong Howling Axe (two-handed axe), Adamantine Repeater (crossbow), The Willbreaker (one-handed sword) |
| Rokmar the Crackler (The Slave Pens) | Calming Spore Reed (wand), Coilfang Needler (crossbow) |
| Quagmirran (The Slave Pens) | Bleeding Hollow Warhammer (one-handed mace), Phosphorescent Blade (one-handed sword) |
| Hungarfen (The Underbog) | Boggspine Knuckles (fist weapon) |
| The Black Stalker (The Underbog) | The Stalker's Fangs (dagger), The Black Stalk (wand), Endbringer (two-handed sword), Stormshield of Renewal (shield) |
| Pandemonius (Mana-Tombs) | Twinblade of Mastery (dagger), Creepjacker (fist weapon) |
| Nexus-Prince Shaffar (Mana-Tombs) | Ethereal Warp-Bow (bow), Grand Scepter of the Nexus-Kings (staff), Warp-Storm Warblade (one-handed sword) |
| Shirrak the Dead Watcher (Auchenai Crypts) | Shaarde the Lesser (one-handed sword), Claw of the Watcher (fist weapon) |
| Exarch Maladaar (Auchenai Crypts) | Ironstaff of Regeneration (staff), The Harvester of Souls (one-handed axe) |
| Lieutenant Drake (Old Hillsbrad Foothills) | Bloodskull Destroyer (one-handed mace) |
| Captain Skarloc (Old Hillsbrad Foothills) | Amani Venom-Axe (one-handed axe) |
| Epoch Hunter (Old Hillsbrad Foothills) | Time-Shifted Dagger (dagger), Reaver of the Infinites (two-handed axe) |
| Anzu (Sethekk Halls) | Talon of Anzu (dagger), The Boomstick (gun) |
| Talon King Ikiss (Sethekk Halls) | Crow Wing Reaper (two-handed axe), Terokk's Nightmace (one-handed mace), Terokk's Shadowstaff (staff) |
| Blackheart the Inciter (Shadow Labyrinth) | Wand of the Netherwing (wand) |
| Grandmaster Vorpil (Shadow Labyrinth) | Wrathfire Hand-Cannon (gun) |
| Murmur (Shadow Labyrinth) | Greatsword of Horrid Dreams (one-handed sword), Silvermoon Crest Shield (shield), Whispering Blade of Slaying (dagger) |
| Warbringer O'mrogg (The Shattered Halls) | Firemaul of Destruction (two-handed mace), Skyfire Hawk-Bow (bow), Runesong Dagger (dagger) |
| Warchief Kargath Bladefist (The Shattered Halls) | Nexus Torch (wand), Demonblood Eviscerator (fist weapon) |
| Mekgineer Steamrigger (The Steamvault) | Serpentcrest Life-Staff (staff), Recoilless Rocket Ripper X-54 (gun) |
| Warlord Kalithresh (The Steamvault) | Wrathtide Longbow (bow) |
| Chrono Lord Deja (The Black Morass) | Melmorta's Twilight Longbow (bow) |
| Aeonus (The Black Morass) | Bloodfire Greatstaff (staff), Latro's Shifting Sword (one-handed sword), Quantum Blade (two-handed sword) |
| Mechano-Lord Capacitus (The Mechanar) | Plasma Rat's Hyper-Scythe (spear) |
| Nethermancer Sepethrea (The Mechanar) | Stellaris (one-handed axe) |
| Pathaleon the Calculator (The Mechanar) | Edge of the Cosmos (one-handed sword), The Sun Eater (one-handed sword), Telescopic Sharprifle (gun) |
| High Botanist Freywinn (The Botanica) | Aegis of the Sunbird (shield), Stormreaver Warblades (fist weapon) |
| Warp Splinter (The Botanica) | Warpstaff of Arcanum (staff), Greatsword of Forlorn Visions (two-handed sword), Warp Splinter's Thorn (dagger) |
| Wrath-Scryer Soccothrates (The Arcatraz) | Emberhawk Crossbow (crossbow), Warmaul of Infused Light (two-handed mace) |
| Dalliah the Doomsayer (The Arcatraz) | Nether Core's Control Rod (wand), Reflex Blades (fist weapon) |
| Harbinger Skyriss (The Arcatraz) | Hungering Spineripper (dagger) |
| Selin Fireheart (Magisters' Terrace) | Sun-Forged Cleaver (one-handed axe), Jaded Crystal Dagger (dagger) |
| Priestess Delrissa (Magisters' Terrace) | Battle-Mace of the High Priestess (one-handed mace) |
| Attumen the Huntsman (Karazhan) | Steelhawk Crossbow (crossbow) |
| Moroes (Karazhan) | Emerald Ripper (dagger) |
| Maiden of Virtue (Karazhan) | Shard of the Virtuous (one-handed mace) |
| The Big Bad Wolf (Karazhan) | Big Bad Wolf's Paw (fist weapon), Wolfslayer Sniper Rifle (gun) |
| The Crone (Karazhan) | Blue Diamond Witchwand (wand), Legacy (two-handed axe) |
| Romulo and Julianne (Karazhan) | Blade of the Unrequited (dagger), Despair (two-handed sword) |
| Nightbane (Karazhan) | Dragonheart Flameshield (shield), Nightstaff of the Everliving (staff) |
| The Curator (Karazhan) | Staff of Infinite Mysteries (staff) |
| Shade of Aran (Karazhan) | Tirisfal Wand of Ascendancy (wand) |
| Terestian Illhoof (Karazhan) | Fool's Bane (one-handed mace) |
| Netherspite (Karazhan) | Spiteblade (one-handed sword) |
| Warchief Blackhand (Karazhan) | Triptych Shield of the Ancients (shield) |
| Prince Malchezaar (Karazhan) | Light's Justice (one-handed mace), Malchazeen (dagger), Nathrezim Mindblade (dagger), Sunfury Bow of the Phoenix (bow), Gorehowl (two-handed axe) |
| High King Maulgar (Gruul's Lair) | Hammer of the Naaru (two-handed mace) |
| Krosh Firehand (Gruul's Lair) | Hammer of the Naaru (two-handed mace) |
| Olm the Summoner (Gruul's Lair) | Hammer of the Naaru (two-handed mace) |
| Kiggler the Crazed (Gruul's Lair) | Hammer of the Naaru (two-handed mace) |
| Blindeye the Seer (Gruul's Lair) | Hammer of the Naaru (two-handed mace) |
| Gruul the Dragonkiller (Gruul's Lair) | Aldori Legacy Defender (shield), Axe of the Gronn Lords (two-handed axe), Bloodmaw Magus-Blade (one-handed sword) |
| Magtheridon (Magtheridon's Lair) | Aegis of the Vindicator (shield), Crystalheart Pulse-Staff (staff), Eredar Wand of Obliteration (wand), Glaive of the Pit (spear) |
| The Lurker Below (Serpentshrine Cavern) | Mallet of the Tides (one-handed mace) |
| Leotheras the Blind (Serpentshrine Cavern) | Fang of the Leviathan (one-handed sword) |
| Fathom-Lord Karathress (Serpentshrine Cavern) | World Breaker (two-handed mace) |
| Morogrim Tidewalker (Serpentshrine Cavern) | Luminescent Rod of the Naaru (wand) |
| Lady Vashj (Serpentshrine Cavern) | Fang of Vashj (dagger), Lightfathom Scepter (one-handed mace), Serpent Spine Longbow (bow) |
| Al'ar (Tempest Keep) | Netherbane (one-handed axe), Claw of the Phoenix (fist weapon), Talon of the Phoenix (fist weapon), Arcanite Steam-Pistol (gun) |
| High Astromancer Solarian (Tempest Keep) | Ethereum Life-Staff (staff), Heartrazor (dagger), Wand of the Forgotten Star (wand) |
| Kael'thas Sunstrider (Tempest Keep) | Rod of the Sun King (one-handed mace), The Nexus Key (staff), Twinblade of the Phoenix (two-handed sword) |
| Rage Winterchill (Hyjal Summit) | Tracker's Blade (dagger) |
| Anetheron (Hyjal Summit) | Bastion of Light (shield), Blade of Infamy (one-handed sword), Pillar of Ferocity (staff) |
| Kaz'rogal (Hyjal Summit) | Hammer of Atonement (one-handed mace), Kaz'rogal's Hardened Heart (shield) |
| Azgalor (Hyjal Summit) | Boundless Agony (dagger) |
| Archimonde (Hyjal Summit) | Antonidas's Aegis of Rapt Concentration (shield), Apostle of Argus (staff), Bristleblitz Striker (bow), Cataclysm's Edge (two-handed sword), Tempest of Chaos (one-handed sword) |
| High Warlord Naj'entus (The Black Temple) | Halberd of Desolation (spear), Rising Tide (one-handed axe), The Maelstrom's Fury (dagger) |
| Supremus (The Black Temple) | Legionkiller (crossbow), The Brutalizer (one-handed axe) |
| Shade of Akama (The Black Temple) | Blind-Seers Icon (orb) |
| Teron Gorefiend (The Black Temple) | Soul Cleaver (two-handed axe), Rifle of the Stoic Guardian (gun) |
| Gurtogg Bloodboil (The Black Temple) | Messenger of Fate (dagger), Wand of Prismatic Focus (wand) |
| Reliquary of Souls (The Black Temple) | Torch of the Damned (two-handed mace) |
| Mother Shahraz (The Black Temple) | Blade of Savagery (one-handed sword) |
| Illidan Stormrage (The Black Temple) | Black Bow of the Betrayer (bow), Bulwark of Azzinoth (shield), Crystal Spire of Karabor (one-handed mace), Shard of Azzinoth (dagger), Zhar'doom, Greatstaff of the Devourer (staff) |
| Akil'zon (Zul'Aman) | Rage (fist weapon), Tuskbreaker (gun) |
| Nalorakk (Zul'Aman) | Fury (fist weapon), Rage (fist weapon), Tuskbreaker (gun) |
| Halazzi (Zul'Aman) | Rage (fist weapon), Tuskbreaker (gun) |
| Jan'alai (Zul'Aman) | Rage (fist weapon), Tuskbreaker (gun) |
| Hex Lord Malacrass (Zul'Aman) | Heartless (one-handed sword) |
| Zul'jin (Zul'Aman) | Ancient Amani Longbow (bow), Blade of Twisted Visions (one-handed sword), Cleaver of the Unforgiving (one-handed axe), Dark Blessing (one-handed mace), Jin'rohk, the Great Apocalypse (two-handed sword) |
| Kalecgos (Sunwell Plateau) | Dragonscale-Encrusted Longblade (one-handed sword), Fang of Kalecgos (dagger) |
| Sathrovarr the Corruptor (Sunwell Plateau) | Dragonscale-Encrusted Longblade (one-handed sword), Fang of Kalecgos (dagger) |
| Brutallus (Sunwell Plateau) | Reign of Misery (one-handed mace) |
| Felmyst (Sunwell Plateau) | Grand Magister's Staff of Torrents (staff), Sword Breaker's Bulwark (shield) |
| Grand Warlock Alythess (Sunwell Plateau) | Archon's Gavel (one-handed mace), Golden Bow of Quel'Thalas (bow), Shiv of Exsanguination (dagger), Grip of Mannoroth (fist weapon) |
| Lady Sacrolash (Sunwell Plateau) | Archon's Gavel (one-handed mace), Golden Bow of Quel'Thalas (bow), Shiv of Exsanguination (dagger), Grip of Mannoroth (fist weapon) |
| M'uru (Sunwell Plateau) | Aegis of Angelic Fortune (shield), Muramasa (one-handed sword) |
| Entropius (Sunwell Plateau) | Aegis of Angelic Fortune (shield), Muramasa (one-handed sword) |
| Kil'jaeden (Sunwell Plateau) | Apolyon, the Soul-Render (two-handed sword), Crux of the Apocalypse (dagger), Golden Staff of the Sin'dorei (staff), Hammer of Sanctification (one-handed mace), Sunflare (dagger), Hand of the Deceiver (fist weapon) |
| Prince Keleseth (Utgarde Keep) | Wand of the San'layn (wand) |
| Skarvald the Constructor (Utgarde Keep) | Dagger of Betrayal (dagger), Arm Blade of Augelmir (fist weapon) |
| Dalronn the Controller (Utgarde Keep) | Dagger of Betrayal (dagger), Arm Blade of Augelmir (fist weapon) |
| Ingvar the Plunderer (Utgarde Keep) | Ingvar's Monolithic Cleaver (two-handed axe), Enraged Feral Staff (staff) |
| Ormorok the Tree-Shaper (The Nexus) | Drakonid Arm Blade (fist weapon) |
| Keristrasza (The Nexus) | Glacier Sharpened Vileblade (dagger), War Mace of Unrequited Love (one-handed mace), Bulwark of the Noble Protector (shield) |
| Krik'thir the Gatewatcher (Azjol-Nerub) | Cobweb Machete (dagger) |
| Hadronox (Azjol-Nerub) | Life-Staff of the Web Lair (staff) |
| Anub'arak (Azjol-Nerub) | Rod of the Fallen Monarch (wand), Crypt Lord's Deft Blade (one-handed sword) |
| Amanitar (Ahn'kahet: The Old Kingdom) | Amanitar Skullbow (crossbow) |
| Herald Volazj (Ahn'kahet: The Old Kingdom) | Wand of Ahn'kahet (wand), Staff of Sinister Claws (staff), Titanium Compound Bow (bow) |
| Novos the Summoner (Drak'Tharon Keep) | Summoner's Stone Gavel (one-handed mace), Cursed Lich Blade (one-handed sword) |
| The Prophet Tharon'ja (Drak'Tharon Keep) | Tharon'ja's Aegis (shield), Mojo Masked Crusher (two-handed mace) |
| Moragg (The Violet Hold) | Saliva Corroded Pike (spear) |
| Xevozz (The Violet Hold) | Riot Shield (shield) |
| Lavanthor (The Violet Hold) | The Key (one-handed axe), Prison Warden's Shotgun (gun) |
| Cyanigosa (The Violet Hold) | Jailer's Baton (staff) |
| Slad'ran (Gundrak) | Witch Doctor's Wildstaff (staff), Wand of Sseratus (wand) |
| Drakkari Colossus (Gundrak) | Drakkari Hunting Bow (bow) |
| Moorabi (Gundrak) | Fist of the Deity (fist weapon) |
| Maiden of Grief (Halls of Stone) | Hammer of Grief (two-handed mace) |
| Sjonnir The Ironshaper (Halls of Stone) | The Fleshshaper (dagger) |
| Loken (Halls of Lightning) | Ancient Measuring Rod (wand), Colossal Skull-Clad Cleaver (two-handed axe), Lightning Giant Staff (staff), Projectile Activator (gun) |
| Drakos the Interrogator (The Oculus) | Lifeblade of Belgaristrasz (dagger), The Interrogator (one-handed sword) |
| Varos Cloudstrider (The Oculus) | Cloudstrider's Waraxe (one-handed axe) |
| Mal'Ganis (The Culling of Stratholme) | Leeka's Shield (shield), Dreadlord's Blade (two-handed sword), Royal Crest of Lordaeron (shield), Greed (fist weapon), Pierce's Pistol (gun) |
| Gortok Palehoof (Utgarde Pinnacle) | Trophy Gatherer (bow) |
| Eadric the Pure (Trial of the Champion) | Peacekeeper Blade (one-handed sword), Aledar's Battlestar (one-handed mace) |
| Argent Confessor Paletress (Trial of the Champion) | Peacekeeper Blade (one-handed sword), Marrowstrike (spear) |
| The Black Knight (Trial of the Champion) | Spectral Kris (dagger), True-Aim Long Rifle (gun) |
| Bronjahm (The Forge of Souls) | Lucky Old Sun (one-handed mace) |
| Devourer of Souls (The Forge of Souls) | Tower of the Mouldering Corpse (staff), Heartshiver (dagger), Seethe (one-handed sword) |
| Forgemaster Garfrost (Pit of Saron) | Surgeon's Needle (dagger) |
| Scourgelord Tyrannus (Pit of Saron) | Protector of Frigid Souls (shield), Engraved Gargoyle Femur (staff), Rimefang's Claw (one-handed sword), Rimebane Rifle (gun) |
| Falric (Halls of Reflection) | Falric's Wrist-Chopper (one-handed axe), Soulsplinter (wand) |
| Marwyn (Halls of Reflection) | Splintered Door of the Citadel (shield), Orca-Hunter's Harpoon (spear) |
| Sartharion (The Obsidian Sanctum) | Staff of Restraint (staff), Crimson Steel (fist weapon) |
| Malygos (The Eye of Eternity) | Barricade of Eternity (shield), Greatstaff of the Nexus (staff), Hailstorm (one-handed sword), Ice Spire Scepter (one-handed mace) |
| Flame Leviathan (Ulduar) | Firesoul (one-handed sword), Ironsoul (two-handed mace), Kinetic Ripper (fist weapon), Golden Saronite Dragon (fist weapon) |
| Ignis the Furnace Master (Ulduar) | Relentless Edge (spear), Intensity (staff), Worldcarver (two-handed axe), Rifle of the Platinum Guard (gun) |
| Razorscale (Ulduar) | Razorscale Talon (one-handed sword), Veranus' Bane (gun) |
| XT-002 Deconstructor (Ulduar) | Golem-Shard Sticker (dagger), Pulsing Spellshield (shield), Twisted Visage (staff), Magnetized Projectile Emitter (gun) |
| Runemaster Molgeim (Ulduar) | Rune-Etched Nightblade (one-handed sword), Stormtip (dagger), Rapture (staff), The Masticator (fist weapon) |
| Stormcaller Brundir (Ulduar) | Rune-Etched Nightblade (one-handed sword), Stormtip (dagger), Rapture (staff), The Masticator (fist weapon) |
| Steelbreaker (Ulduar) | Rune-Etched Nightblade (one-handed sword), Stormtip (dagger), Rapture (staff), The Masticator (fist weapon) |
| Algalon the Observer (Ulduar) | Bulwark of Algalon (shield), Constellus (one-handed mace), Dreambinder (staff) |
| Kologarn (Ulduar) | Spire of Withering Dreams (staff), Giant's Bane (gun) |
| Auriaya (Ulduar) | Siren's Cry (bow), Stonerender (one-handed mace) |
| Freya (Ulduar) | Petrified Ivy Sprig (wand), The Lifebinder (staff), Unraveling Reach (staff) |
| Thorim (Ulduar) | Vulmir, the Northern Tempest (one-handed mace) |
| Hodir (Ulduar) | Constellus (one-handed mace), Northern Barrier (shield), Staff of Endless Winter (staff) |
| Mimiron (Ulduar) | Pulse Baton (one-handed mace), Insanity's Grip (fist weapon), Delirium's Touch (fist weapon) |
| General Vezax (Ulduar) | Shadowbite (dagger), Lotrafen, Spear of the Damned (spear), Scepter of Lost Souls (wand) |
| Yogg-Saron (Ulduar) | Abaddon (two-handed sword), Deliverance (crossbow), Devotion (staff), Earthshaper (two-handed mace), Touch of Madness (one-handed axe) |
| Lord Jaraxxus (Trial of the Crusader) | Orcish Deathblade (dagger), Lionhead Slasher (one-handed axe), Death's Head Crossbow (crossbow) |
| Gorgrim Shadowcleave (Trial of the Crusader) | Justicebringer (two-handed axe), Bastion of Purity (shield) |
| Fjola Lightbane (Trial of the Crusader) | Icefall Blade (dagger), Reckoning (two-handed sword), Enlightenment (staff), The Diplomat (gun), Widebarrel Flintlock (gun) |
| Eydis Darkbane (Trial of the Crusader) | Icefall Blade (dagger), Reckoning (two-handed sword), Enlightenment (staff), The Diplomat (gun), Widebarrel Flintlock (gun) |
| Anub'arak (Trial of the Crusader) | Blade of the Unbroken Covenant (one-handed sword), Hellion Glaive (spear), Archon Glaive (spear), Crusader's Glory (one-handed sword), Blackhorn Bludgeon (one-handed mace), Misery's End (one-handed mace), The Facebreaker (fist weapon), The Spinebreaker (fist weapon), BRK-1000 (gun), Fezzik's Autocannon (gun) |
| Lord Marrowgar (Icecrown Citadel) | Bone Warden's Splitter (one-handed axe), Bryntroll, the Bone Arbiter (two-handed axe), Frozen Bonespike (dagger) |
| Lady Deathwhisper (Icecrown Citadel) | Zod's Repeating Longbow (bow), Heartpierce (dagger), Nibelung (staff) |
| Deathbringer Saurfang (Icecrown Citadel) | Ramaladni's Blade of Culling (two-handed axe), Bloodvenom Blade (one-handed sword), Mag'hari Chieftain's Staff (staff) |
| Rotface (Icecrown Citadel) | Rib Spreader (dagger), Trauma (one-handed mace), Corpse-Impaling Spike (wand), Abomination Knuckles (fist weapon) |
| Festergut (Icecrown Citadel) | Gutbuster (one-handed mace), Distant Land (staff), Black Bruise (fist weapon) |
| Professor Putricide (Icecrown Citadel) | Flesh-Carving Scalpel (dagger), Rigormortis (one-handed sword) |
| Prince Valanar (Icecrown Citadel) | Hersir's Greatspear (spear), Soulbreaker (one-handed sword), Wand of Ruby Claret (wand), Keleseth's Seducer (fist weapon) |
| Prince Taldaram (Icecrown Citadel) | Hersir's Greatspear (spear), Soulbreaker (one-handed sword), Wand of Ruby Claret (wand), Keleseth's Seducer (fist weapon) |
| Prince Keleseth (Icecrown Citadel) | Hersir's Greatspear (spear), Soulbreaker (one-handed sword), Wand of Ruby Claret (wand), Keleseth's Seducer (fist weapon) |
| Sindragosa (Icecrown Citadel) | Lost Pavise of the Blue Flight (shield), Splintershard (fist weapon) |
| Valithria Dreamwalker (Icecrown Citadel) | Oxheart (two-handed mace), Nightmare Ender (wand), Sister Svalna's Aether Staff (staff), Dreamhunter's Carbine (gun) |
| Blood-Queen Lana'thel (Icecrown Citadel) | Bloodsipper (dagger), Icecrown Glacial Wall (shield), Dying Light (staff), Stakethrower (gun) |
| High Overlord Saurfang (Icecrown Citadel) | Neverending Winter (shield), Midnight Sun (dagger) |
| The Lich King (Icecrown Citadel) | Bloodsurge, Kel'Thuzad's Blade of Agony (one-handed sword), Fal'inrush, Defender of Quel'Thalas (crossbow), Glorenzelg, High-Blade of the Silver Hand (two-handed sword), Havoc's Call, Blade of Lordaeron Kings (one-handed axe), Oathbinder, Charge of the Ranger-General (spear), Royal Scepter of Terenas II (one-handed mace), Archus, Greatstaff of Antonidas (staff), Heaven's Fall, Kryss of a Thousand Lies (dagger), Pugius, Fist of Defiance (fist weapon) |

## The Lore Library
A building in every capital (Steve, 2026-12-27: "Remove lore library from main menu. Is there a library model we could put in cities to house it? It'd light up when a new entry is added"; `t_library_*`), opened by tapping it or by the big button at its door. It lights up whenever there's a place you can read of that wasn't there at your last look in (`profile.loreSeen`, each character's own), and what's new glows in the list till you read it or leave. In it (Steve, 2026-12-24: "I want a Lore Library where it has info about each zone, dungeon, boss"): every zone, dungeon and raid by region, in the order you come to them, each with its story and those of its bosses, with their pictures. Each opens as you unlock it ("Open as you unlock them, not beat"; `loreOpen`): a zone's once you've been there, a dungeon's or raid's, all its bosses included, once it's open at the Meeting Stone; the rest are listed with a lock and what opens them. Back is at the top of every page as well as the foot, held there with the title. At the Meeting Stone, a dungeon's page has the start of its story beside its picture, once it's open; tap it to read the rest and its bosses'.
The words are our own, on WoW's story: `src/ui/lore/places.ts` and `bosses.ts`. Names in them are written `{id}`, a zone's, a boss's or one of `PEOPLE`'s (`index.ts`), so they keep to the game's. A new zone or boss needs its words there (the types ask for them) and a boss his picture: `python3 -I scripts/companion_icons.py bosses <id>` into `public/bosses/`.

## Achievements
Character → **Achievements**. Each is worth points (10 unless said; harder ones 25, 50 or 100), and an earned one is announced in the banner. Each is the character's own: a new one, of any class, starts with none (Steve 2026-12-26: "New characters shouldn't have any achievements"). Nothing another character has done or found counts, so the two for every class are out while sharing is off (`SHARED`, `tuning.ts`; Steve 2026-12-26: "Scrap shared achievements and collectables for now").
Tapping one not yet earned shows how far along it is, and, where it asks for all of something (a continent's zones, a zone's rare elites, a set's pieces), each of them with what's left first. Progress comes from the lifetime stats (`src/ui/stats.ts`) and what the character has, so what was counted before an achievement came in counts towards it. Defined in `src/ui/achievements.ts`.
The regions are the four continents' zones, the dungeons (Outland's and Northrend's apart) and the raids, all read from the zones there are: a new zone, dungeon or raid gets its own achievements by itself, and a region with nothing in it yet isn't shown. A raid is a zone whose map says `raid`. Old bosses and foes that are in no zone any more aren't asked for.
Each asks for real progress, as most of WoW's do (Steve 2026-12-27: "Make all the cuts"): a new one should take hours or be one of WoW's own, never the first few of a count, a single zone boss, a raid's lesser boss or a hundred of one family, and **never not falling, nor a clock** (Steve 2026-12-30: "There should be no pressure when playing. It's all steady progress"). One cut is worth nothing any more to whoever had it.
In each category those earned come first, then the rest, both in the same set order (Steve 2026-12-24: "There should be a defined order that is followed"), the one you come to them in: the old world's zones and dungeons by level, its raids, then Outland's and Northrend's zones, dungeons and raids (`IN_ORDER`).

**Completion** (Steve 2026-12-30): after how many are earned comes the share in brackets, "8/554 (1.4%)", on the home screen, the Character screen and Achievements. Under the home screen's total time played is **Total completion**: 100% is twenty characters, one of every class on each side, each with every achievement it can have.
Each of the twenty is worth the same (`completion`, `src/ui/dashboard.ts`); of two of one class on one side the one further along counts. Neither is ever rounded up. So nobody may be asked for what they can't get (`achievements.test.ts`).

| Category | Achievements |
|---|---|
| Character | Reach level 10, 20, 30, 40 and 50; learn each riding; level 60 as your class; Exalted with 1, 5 (25), 10 (25) and 20 (50) factions, with each (25), with WoW's own groups of them (50), and with every one your side knows (100) |
| Exploration | Discover 50, 200 and 500 places; explore each zone, every zone of each region, and all of them (dungeons and raids aren't explored for one) |
| Quests | Hand in 50, 100, 250, 500, 1,000 and 2,500; the board's three together 10 and 100 times; one for every zone of each region that gives them (dungeons and raids don't), and of all; 25 in each |
| Bosses | Defeat each dungeon's last boss, each raid's (25) and Algalon; every one of each raid (25), of each region's zones, dungeons and raids (the raids' 100), and all; 50, 250 and 1,000 bosses |
| Villains | Defeat 50, 150 (25) and 300 (25) different ones; every one of each zone, of each continent (50), and of all (100): those your side fights |
| Rare Elites | Defeat 1, 10, 50, 100 and 250 different ones; every one of each zone that has two or more, of each region, and of all |
| Dungeons and Raids | Complete 10, 20 and each ten to 80 different places at the Meeting Stone (Tier 0.5's count apart), and every one (100); complete 50, 200 and 500 |
| Slayer | Defeat 10,000, 50,000 and 100,000 enemies; 100 of every family; 1,000 of each of the twelve big families; one of every kind of foe |
| Combat | Deal a billion and ten billion damage; 75,000 in one hit; defeat 15 within two seconds; 25,000 critical hits; dodge 1,000 blows; interrupt 100 spells; clear 2,500 camps |
| Loot | Pick up 2,500 items, 250 blues, 100 epics; open 25 and 100 chests; earn 25 and 250 gold from quests and bodies; buy every bag; wear blue or better, epic, or one class set in all eight armour slots |
| Collections | Find each of your class's 13 sets, and all; own 10 and 25 mounts, one of each kind sold, all sold, and every one there is for you, your trainer's too (100); find 1, 5, 15, 30, 75 and all 165 companions; 1, 5 and all 23 rare mounts; the five Qiraji Battle Tanks |

## Titles
Some achievements bring a **title** to wear with the name (Steve, 2026-12-24: "Add titles"). Pick one in Character → Collections → **Titles** (or tap the name on the Character screen, once one's earned); tap the one worn to take it off. It shows on the Character screen and on the character select's dais, never over the player's head (Steve, 2026-12-18). Defined in `src/ui/titles.ts`.
A title does nothing but look good. Each is worn by the character who earned it. Achievements earned before titles came in have theirs already. Every faction brings one too, once Exalted with it (Steve, 2026-12-25: "And reputations"), read from the standing itself. WoW's own title wherever it has one for much the same feat (its class orders', its raids', the Explorer, the Seeker, Loremaster, Jenkins), under our spelling of any name; the rest are ours.

| Title | Earned by |
|---|---|
| Battlelord *name* | Reach level 60 as a Warrior |
| Huntmaster *name* | Reach level 60 as a Hunter |
| Archmage *name* | Reach level 60 as a Mage |
| Shadowblade *name* | Reach level 60 as a Rogue |
| High Priest *name* | Reach level 60 as a Priest |
| Highlord *name* | Reach level 60 as a Paladin |
| Netherlord *name* | Reach level 60 as a Warlock |
| Archdruid *name* | Reach level 60 as a Druid |
| Farseer *name* | Reach level 60 as a Shaman |
| Deathlord *name* | Reach level 60 as a Death Knight |
| Pathfinder *name* | Discover 50 places |
| *name* the Explorer | Explore every zone |
| *name* the Dependable | Hand in all three of the board’s quests together 10 times |
| *name* the Seeker | Hand in 1,000 quests |
| Loremaster *name* | Hand in a quest for every zone |
| *name* the Bold | Defeat 50 bosses |
| *name* the Unstoppable | Defeat 1,000 bosses |
| Firelord *name* | Defeat Ragnaros in Molten Core |
| *name*, Blackwings’ Bane | Defeat Nefarian in Blackwing Lair |
| Scarab Lord *name* | Defeat every boss of Temple of Ahn'Qiraj |
| *name*, Conqueror of Naxxramas | Defeat every boss of Naxxramas |
| *name*, Champion of the Naaru | Defeat every boss of Tempest Keep |
| *name*, Hand of A’dall | Defeat every boss of The Black Temple |
| *name*, Defender of a Shattered World | Defeat the boss of every dungeon of Outland |
| *name*, Champion of the Frozen Wastes | Defeat the boss of every dungeon of Northrend |
| *name* of the Nightfall | Defeat Sartharion in The Obsidian Sanctum |
| *name* the Magic Seeker | Defeat Malygos in The Eye of Eternity |
| Starcaller *name* | Defeat Algalon the Observer in Ulduar |
| *name*, Champion of Ulduar | Defeat every boss of Ulduar |
| Grand Crusader *name* | Defeat every boss of Trial of the Crusader |
| *name* the Kingslayer | Defeat The Lich King in Icecrown Citadel |
| *name*, Bane of the Fallen King | Defeat every boss of Icecrown Citadel |
| Twilight Vanquisher *name* | Defeat Halion in The Ruby Sanctum |
| *name* the Conqueror | Defeat every boss of every raid |
| Headhunter *name* | Defeat 50 different rare elites |
| *name* the Insane | Defeat every rare elite |
| *name* the Patient | Complete 200 dungeons and raids |
| *name* the Light of Dawn | Complete every dungeon and raid at the Meeting Stone, Tier 0.5 and all |
| *name* the Merciless | Defeat 10,000 enemies |
| *name* the Bloodthirsty | Defeat 100,000 enemies |
| Dragonslayer *name* | Defeat 1,000 dragonkin |
| Demonslayer *name* | Defeat 1,000 demons of the Legion |
| *name* the Argent Defender | Defeat 1,000 undead |
| Salty *name* | Defeat 1,000 naga, gorlocs and creatures of the sea |
| *name* Jenkins | Defeat 15 enemies within two seconds |
| *name* the Mighty | Deal 75,000 damage in one hit |
| *name* the Untouchable | Dodge 1,000 blows |
| Spellbreaker *name* | Interrupt 100 spells |
| *name* the Hoarder | Pick up 2,500 items |
| *name* the Wealthy | Earn 250 gold from quests and fallen enemies |
| *name* the Magnificent | Find every piece of every one of your class’s sets |
| Zookeeper *name* | Find 30 companions |
| Stable Master *name* | Own 25 mounts |
| *name* the Beastlord | Find every rare mount |
| *name* the Diplomat | Become Exalted with 10 factions |
| *name* the Exalted | Become Exalted with 20 factions |
| Ambassador *name* | Become Exalted with each of your side's cities |
| *name* the Argent Champion | Become Exalted with the Argent Dawn and the Argent Crusade |
| *name*, Guardian of Cenarius | Become Exalted with the Cenarion Circle and the Cenarion Expeditioners |
| *name* of Stormwind | Become Exalted with Stormwind (the Alliance only) |
| *name* of Ironforge | Become Exalted with Ironforge (the Alliance only) |
| *name* of the Gnomeregan Exiles | Become Exalted with the Gnomeregan Exiles (the Alliance only) |
| *name* of Darnassus | Become Exalted with Darnassus (the Alliance only) |
| *name* of Orgrimmar | Become Exalted with Orgrimmar (the Horde only) |
| *name* of Thunder Bluff | Become Exalted with Thunder Bluff (the Horde only) |
| *name* of the Under City | Become Exalted with the Under City (the Horde only) |
| *name* of the League of Arathy | Become Exalted with the League of Arathy (the Alliance only) |
| *name* of the Stormpike Guard | Become Exalted with the Stormpike Guard (the Alliance only) |
| *name* of the Wildhammers | Become Exalted with the Wildhammers (the Alliance only) |
| *name* of the Steamwheedle Cartel | Become Exalted with the Steamwheedle Cartel |
| *name* of Timbermaw Hold | Become Exalted with Timbermaw Hold |
| *name* of the Thorium Brotherhood | Become Exalted with the Thorium Brotherhood |
| *name* of the Argent Dawn | Become Exalted with the Argent Dawn |
| *name* of the Cenarion Circle | Become Exalted with the Cenarion Circle |
| *name* of the Shen'dralar | Become Exalted with the Shen'dralar |
| *name* of the Hydraxian Lords | Become Exalted with the Hydraxian Lords |
| *name* of the Zandalari Tribe | Become Exalted with the Zandalari Tribe |
| *name* of the Bronze Brood | Become Exalted with the Bronze Brood |
| *name* of the Violet Eyes | Become Exalted with the Violet Eyes |
| *name* of Honor Hold | Become Exalted with Honor Hold (the Alliance only) |
| *name* of the Cenarion Expeditioners | Become Exalted with the Cenarion Expeditioners |
| *name* of Sporeggar | Become Exalted with Sporeggar |
| *name* of Lower City | Become Exalted with Lower City |
| *name* of the Ethereal Consortium | Become Exalted with the Ethereal Consortium |
| *name* of the Kurenay | Become Exalted with the Kurenay (the Alliance only) |
| *name* of Ogri'la | Become Exalted with Ogri'la |
| *name* of the Sha'tari | Become Exalted with the Sha'tari |
| *name*, Keeper of Time | Become Exalted with the Timekeepers |
| *name* of the Scales of Sand | Become Exalted with the Scales of Sand |
| *name* of the Netherwing | Become Exalted with the Netherwing |
| *name* of the Sha'tari Skyguard | Become Exalted with the Sha'tari Skyguard |
| *name* of the Wintersaber Trainers | Become Exalted with the Wintersaber Trainers |
| *name* of the Ashtongue Sworn | Become Exalted with the Ashtongue Sworn |
| *name* of the Shattered Sun | Become Exalted with the Shattered Sun |
| *name* of the Valiant Expedition | Become Exalted with the Valiant Expedition (the Alliance only) |
| *name* of the Explorers' Guild | Become Exalted with the Explorers' Guild (the Alliance only) |
| *name* of the Wyrmrest Pact | Become Exalted with the Wyrmrest Pact |
| *name* of the Kirin Tor | Become Exalted with the Kirin Tor |
| *name* of the Argent Crusade | Become Exalted with the Argent Crusade |
| *name* of the Gorloc Oracles | Become Exalted with the Gorloc Oracles |
| *name* of The Sons of Hodir | Become Exalted with The Sons of Hodir |
| *name* of the Ebon Blade | Become Exalted with the Ebon Blade |
| *name* of the Ashen Judgement | Become Exalted with the Ashen Judgement |
| *name* of the Darkspears | Become Exalted with the Darkspears (the Horde only) |
| *name* of the Defilers of Arathy | Become Exalted with the Defilers of Arathy (the Horde only) |
| *name* of the Frostwolf Clan | Become Exalted with the Frostwolf Clan (the Horde only) |
| *name* of Thrallmar | Become Exalted with Thrallmar (the Horde only) |
| *name* of the Mag'harr | Become Exalted with the Mag'harr (the Horde only) |
| *name* of the Warsong Offence | Become Exalted with the Warsong Offence (the Horde only) |

## Treasure chests
Every wild zone has 6 set spots where a treasure chest may stand (`chestSpots` in `src/engine/chests.ts`: open ground at the middle of a mob area, so it's guarded, kept off the roads, water, landmarks, the boss's lair, passes and the settlement, at least 45 m apart). At most one chest stands in a zone at a time (`State.chests`, kept with the character).
- Coming to a zone for the first time, and each time its wait runs out: a 60% chance a chest appears at one of its spots (never the spot the last one stood at, nor one within 40 m of you: `away`), else another wait.
- Nothing stands in it, stumps, trunks and big ferns included, and what stands between it and the camera turns to glass within 18 m of you (`BEHIND.chest`). Its model is kept from the start (`letGoProps`), never fetched as you come to it. Opened, it stays 10 s, and what it held has the banner before any achievement.
- It opens as you run over it (within 2 m), as items are picked up: one item, a green, or a blue 35% of the time (one in ten of those an epic), at your level, straight into your bag. With the bag full the item lands on the ground by it instead, there till you have room.
- Then the wait: 420 s, give or take 30%, counted wherever you are.
All in `CHEST` (`src/engine/tuning.ts`).

## Professions (built, switched off)

Built and tested, and out of the game until `PROFESSIONS.on` is `true` (`src/engine/tuning.ts`): till then no material comes, nothing shows
and nothing is saved. Rules `src/engine/professions.ts`, the spots `src/engine/gather.ts`, the screen `src/ui/professions.ts`; the census of
WoW's `docs/professions.md`. To try them in a test build, open the game at `#autotest-professions`.

- **Every character has all fourteen.** Nothing to choose or give up, no skill points and no ingredients to buy.
- **Materials** are shared by all of a player's characters and take no bag space. The old world's four tiers go by your level (5, 15, 30, 45);
  Outland's are tier 5 and Northrend's tier 6. They come from:
  - a **quest** handed in: 6 of its mobs' kind and 2 gems, shown on the quest board and the quest;
  - **mobs** in the zones: one of their kind from 12% of kills; a rare elite, named villain or quest boss leaves 3, and at 60 one rare material;
  - **veins, herbs and schools of fish**: up to 7, 7 and 4 in a zone, picked as you run by (2.4 m; fish 5 m), 2 to 4 each, a vein 35% of the time with a gem;
    back after 10 minutes. Gold dots on the maps;
  - **disenchanting** spare gear, one piece or all of it at once: 1 dust for a green, 3 for a blue, 8 for an epic.
  - Dungeons and raids give none.
- **Gathering ranks** come at 40, 150, 400, 900 and 2,000 gathered, each bringing in 10% more. A maker's rank is the best it has made.
- **What's made goes on a place, not a piece**: new gear never needs it doing again. It's kept for good, never runs out, and
  whatever has been made can be swapped back for nothing. The old world's can be made outright at the best tier your level allows; Outland's needs the
  one before, and Northrend's needs Outland's. **Make all** makes the best of everything you can afford.
- **Costs** by tier: 6, 8, 10, 14, 16, 20 of the main material, 2, 3, 3, 5, 5, 6 of the other, and coin.
- **Gear**: below 60, a rare for any slot at your level (a quarter dearer); at 60, WoW's famous crafted epics, 30 and 15 materials and 3 rare ones each.
- **Glyphs**: 12% more damage for a move, or 15% off the cooldown of one that does none; one set at level 15, two at 30, three at 50.
- **Philosopher's Stone**: turns 3 of a material into 1 of another of its tier.
- **Worth**: everything made is 21% more health and about a fifth more damage for every class, a little less than one tier of armour
  (`scripts/playtest/crafts.ts`). A first hour's questing brings in about 330 materials.

| Material | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Ore | Copper Ore | Iron Ore | Mithril Ore | Thorium Ore | Adamantite Ore | Saronite Ore |
| Leather | Light Leather | Heavy Leather | Thick Leather | Rugged Leather | Knothide Leather | Borean Leather |
| Cloth | Linen Cloth | Silk Cloth | Mageweave Cloth | Runecloth | Netherweave Cloth | Frostweave Cloth |
| Herb | Peacebloom | Kingsblood | Sungrass | Dreamfoil | Terocone | Lichbloom |
| Dust | Strange Dust | Vision Dust | Dream Dust | Illusion Dust | Arcane Dust | Infinite Dust |
| Gem | Tigerseye | Moss Agate | Citrine | Star Ruby | Living Ruby | Cardinal Ruby |
| Fish | Raw Brilliant Smallfish | Raw Bristle Whisker Catfish | Raw Mithril Head Trout | Raw Nightfin Snapper | Golden Darter | Dragonfin Angelfish |
| Rare | – | – | – | Living Essence | Primal Might | Frozen Orb |

What each makes, its best (tier 6) and its name at each tier; the lower tiers are worth 18%, 30%, 44%, 60% and 80% of it:

| Goes on | Profession | For | Best | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|---|
| Weapon | Enchanting | melee, Hunter | +5% damage | Minor Striking | Lesser Striking | Striking | Superior Striking | Major Striking | Superior Potency |
| Weapon | Enchanting | casters | +5% damage | Lesser Intellect | Winter's Might | Mighty Intellect | Spellpower | Major Spellpower | Mighty Spellpower |
| Weapon | Enchanting | all | 12% chance to burn for 45% of the blow | – | – | Fiery Weapon | – | Sunfire | Icebreaker |
| Weapon | Enchanting | all | 6% chance to heal 4.5% of health | – | – | – | Lifestealing | Battlemaster | Lifeward |
| Weapon | Enchanting | all | every 40 blows, heal 5% and 25% harder for 10 | – | – | – | Crusader | Mongoose | Berserking |
| Edge | Blacksmithing | melee | +2% crit | Rough Sharpening Stone | Heavy Sharpening Stone | Solid Sharpening Stone | Dense Sharpening Stone | Adamantite Sharpening Stone | Titanium Weapon Chain |
| Edge | Enchanting | casters | +2% crit | Minor Wizard Oil | Lesser Wizard Oil | Wizard Oil | Brilliant Wizard Oil | Superior Wizard Oil | Exceptional Wizard Oil |
| Edge | Engineering | Hunter | +2% crit | Crude Scope | Standard Scope | Deadly Scope | Sniper Scope | Khorium Scope | Heartseeker Scope |
| Goggles | Engineering | all | +1.2% crit | Flying Tiger Goggles | Green Tinted Goggles | Rose Colored Goggles | Master Engineer's Goggles | Deathblow X11 Goggles | Armored Titanium Goggles |
| Shoulders | Inscription | melee, Hunter | +3% damage | – | – | – | Lesser Inscription of the Axe | Greater Inscription of Vengeance | Master's Inscription of the Axe |
| Shoulders | Inscription | casters | +3% damage | – | – | – | Lesser Inscription of the Storm | Greater Inscription of Discipline | Master's Inscription of the Storm |
| Shoulders | Inscription | all | +3% health | – | – | – | Lesser Inscription of the Pinnacle | Greater Inscription of Warding | Master's Inscription of the Pinnacle |
| Chest | Enchanting | all | +6% health | Minor Health | Lesser Health | Greater Health | Major Health | Exceptional Health | Super Health |
| Chest | Enchanting | all | +2% damage, +3% health | – | – | Minor Stats | Greater Stats | Exceptional Stats | Powerful Stats |
| Armour kit | Leatherworking | all | +10% armour | Light Armor Kit | Heavy Armor Kit | Thick Armor Kit | Rugged Armor Kit | Heavy Knothide Armor Kit | Heavy Borean Armor Kit |
| Wrists | Enchanting | all | +3% health | Minor Stamina | Lesser Stamina | Stamina | Superior Stamina | Fortitude | Major Stamina |
| Hands | Enchanting | melee | +2% damage | – | Strength | Greater Strength | Assault | Major Strength | Crusher |
| Hands | Enchanting | Hunter | +2% damage | – | Agility | Greater Agility | Superior Agility | Major Agility | Crusher |
| Hands | Enchanting | casters | +2% damage | – | Frost Power | Fire Power | Shadow Power | Major Spellpower | Exceptional Spellpower |
| Belt | Blacksmithing | all | +2% health | – | – | – | – | – | Eternal Belt Buckle |
| Legs | Leatherworking | melee, Hunter | +3% damage | – | – | – | Cobrahide Leg Armor | Nethercobra Leg Armor | Icescale Leg Armor |
| Legs | Leatherworking | melee, Hunter | +5% health | – | – | – | Clefthide Leg Armor | Nethercleft Leg Armor | Frosthide Leg Armor |
| Legs | Tailoring | casters | +3% damage | – | – | – | Mystic Spellthread | Runic Spellthread | Brilliant Spellthread |
| Legs | Tailoring | casters | +5% health | – | – | – | Silver Spellthread | Golden Spellthread | Sapphire Spellthread |
| Feet | Enchanting | all | +3% health | Minor Stamina | Lesser Stamina | Stamina | Greater Stamina | Fortitude | Greater Fortitude |
| Feet | Enchanting | all | +6% run speed, +1.2% health | – | – | Minor Speed | – | Cat's Swiftness | Tuskarr's Vitality |
| Feet | Engineering | all | +10% run speed | – | – | Goblin Rocket Boots | – | Rocket Boots Xtreme | Nitro Boosts |
| Red gem | Jewelcrafting | melee | +3% damage | Bold Tigerseye | Bold Moonstone | Bold Citrine | Bold Star Ruby | Bold Living Ruby | Bold Cardinal Ruby |
| Red gem | Jewelcrafting | Hunter | +3% damage | Delicate Tigerseye | Delicate Moonstone | Delicate Citrine | Delicate Star Ruby | Delicate Living Ruby | Delicate Cardinal Ruby |
| Red gem | Jewelcrafting | casters | +3% damage | Runed Tigerseye | Runed Moonstone | Runed Citrine | Runed Star Ruby | Runed Living Ruby | Runed Cardinal Ruby |
| Yellow gem | Jewelcrafting | all | +1.8% crit | Smooth Malachite | Smooth Jade | Smooth Golden Pearl | Smooth Large Opal | Smooth Dawnstone | Smooth King's Amber |
| Blue gem | Jewelcrafting | all | +4% health | Solid Shadowgem | Solid Moss Agate | Solid Aquamarine | Solid Blue Sapphire | Solid Star of Elune | Solid Majestic Zircon |
| Meta gem | Jewelcrafting | all | +6% critical damage | – | – | – | – | Relentless Earthstorm Diamond | Relentless Earthsiege Diamond |
| Meta gem | Jewelcrafting | all | +2% attack speed, +2% run speed | – | – | – | – | Swift Skyfire Diamond | Swift Skyflare Diamond |
| Flask | Alchemy | melee, Hunter | +3% damage | Elixir of Lion's Strength | Elixir of Ogre's Strength | Elixir of Greater Agility | Elixir of the Mongoose | Flask of Relentless Assault | Flask of Endless Rage |
| Flask | Alchemy | casters | +3% damage | Elixir of Wisdom | Elixir of Firepower | Arcane Elixir | Flask of Supreme Power | Flask of Blinding Light | Flask of the Frost Wyrm |
| Flask | Alchemy | all | +5% health | Elixir of Minor Fortitude | Elixir of Fortitude | Elixir of Giants | Flask of the Titans | Flask of Fortification | Flask of Stoneblood |
| Meal | Cooking | all | +3% health | Brilliant Smallfish | Bristle Whisker Catfish | Mithril Head Trout | Baked Salmon | Fisherman's Feast | Fish Feast |
| Meal | Cooking | all | +3% attack speed, +5% resource regeneration | – | – | – | Nightfin Soup | Golden Fish Sticks | Firecracker Salmon |
| Bandages | First Aid | all | +60% health regeneration | Linen Bandage | Silk Bandage | Mageweave Bandage | Runecloth Bandage | Netherweave Bandage | Frostweave Bandage |
| Bag | Tailoring | all | 12 inventory slots | Linen Bag | Small Silk Pack | Mageweave Bag | Runecloth Bag | Netherweave Bag | Frostweave Bag |
| Trinket | Alchemy | all | 3 of a material for 1 of another | – | – | Philosopher's Stone | – | – | – |

| Epic | Era | For |
|---|---|---|
| Lionheart Helm | the old world | Warrior, Paladin, Death Knight |
| Stronghold Gauntlets | the old world | Warrior, Paladin, Death Knight |
| Nightfall | the old world | Warrior, Paladin, Death Knight |
| Persuader | the old world | Rogue, Druid, Warrior, Paladin, Death Knight |
| Breastplate of Kings | Outland | Warrior, Paladin, Death Knight |
| Lionheart Champion | Outland | Warrior, Paladin, Death Knight |
| Dragonstrike | Outland | Rogue, Druid, Warrior, Paladin, Death Knight |
| Brilliant Titansteel Helm | Northrend | Warrior, Paladin, Death Knight |
| Titansteel Destroyer | Northrend | Warrior, Paladin, Druid, Death Knight |
| Titansteel Shield Wall | Northrend | Warrior, Paladin |
| Titansteel Bonecrusher | Northrend | Warrior, Paladin, Death Knight |
| Titansteel Shanker | Northrend | Rogue |
| Titansteel Guardian | Northrend | Druid |
| Blood Tiger Breastplate | the old world | Rogue, Druid, Hunter |
| Primalstrike Vest | Outland | Rogue, Druid, Hunter |
| Windripper Leggings | Northrend | Rogue, Druid, Hunter |
| Black Dragonscale Breastplate | the old world | Shaman |
| Netherstrike Breastplate | Outland | Shaman |
| Stormhide Crown | Northrend | Shaman |
| Robe of the Archmage | the old world | Mage |
| Truefaith Vestments | the old world | Priest |
| Robe of the Void | the old world | Warlock |
| Spellfire Robe | Outland | Mage |
| Primal Mooncloth Robe | Outland | Priest |
| Frozen Shadoweave Robe | Outland | Warlock |
| Spellweave Robe | Northrend | Mage |
| Moonshroud Robe | Northrend | Priest |
| Ebonweave Robe | Northrend | Warlock |

## Mounts

264 of them, every one WoW has up to Wrath of the Lich King (`src/engine/mountList.ts`, the rules in `mounts.ts`; their looks in `src/ui/mountLooks.ts` and `mounts.ts`): 135 sold (35 of them for a faction's standing), 122 rare ones found (below) and 7 taught by a class's trainer. **The flying ones run** (Steve 2026-12-28: "Flying mounts will use their running animation and not fly in Questfall"): dragons, gryphons, wind riders and hippogryphs gallop on their feet, wings folded or half spread; what has no legs to run on (rays, dragonhawks, Al'ar, carpets, rockets, the broom, the machines) skims a hand's breadth off the ground. Those sold are each bought once on the **Mounts** tab at a city's market and kept for good. The market shows only mounts you have the riding for: no Mounts tab before Apprentice Riding, no swift ones before Journeyman. The one you ride is picked under Collections → Mounts; one just bought is ridden at once. Riding comes with no mount: the first is chosen at the market as the rest are, the shop opening on its Mounts tab till you have one. Whoever has one may ride it.

**Where they're sold, and to whom** (Steve 2026-12-28: "Ensure race reputation works like in wow. E.g. a human must be exalted with NE to get a sabre mount, and can only be bought in Darnassus, not stormwind"; `soldAt`, `repFor`, `mounts.ts`): only in the cities. A race's own are sold in its city alone: to its own people at once, to the rest of its side once **Exalted** with it, never to the other side. The market shows those you've yet to earn, with the standing they take. Any of the other side's bought or found before is kept.

| Mounts | Sold in | To others of its side |
|---|---|---|
| Humans' horses | Stormwind | Exalted with Stormwind |
| Dwarves' rams | Ironforge | Exalted with Ironforge |
| Gnomes' mechanostriders | Ironforge | Exalted with the Gnomeregan Exiles |
| Night Elves' sabers | Darnassus | Exalted with Darnassus |
| Draenei's elekks | The Exodar | Exalted with Exodar |
| Orcs' wolves | Orgrimmar | Exalted with Orgrimmar |
| Trolls' raptors | Orgrimmar | Exalted with the Darkspear Trolls |
| Tauren's kodos | Thunder Bluff | Exalted with Thunder Bluff |
| The Forsaken's skeletal horses | Undercity | Exalted with Undercity |
| Blood Elves' hawkstriders | Silvermoon City | Exalted with Silvermoon City |
| Gryphons (the Alliance's), wind riders (the Horde's) | Shattrath City, Dalaran; the Armored Snowy Gryphon and Armored Blue Wind Rider Dalaran alone | no standing |
| Winged Steed of the Ebon Blade (Death Knights') | Dalaran | no standing |
| Traveler's Tundra Mammoth, Armored Brown Bear | Dalaran | no standing, both sides |

**Reputation mounts** (Steve 2026-12-28, "Yes, mounts only"; "Match wow with all where you can"): 35 that WoW's factions sell, for the price of any swift one, at the standing WoW asks. They drop from nothing.

| Mounts | Standing | Sold in |
|---|---|---|
| Cobalt, Silver, Tan and White Riding Talbuk, and War Talbuk | Exalted with Kurenai (the Alliance) or The Mag'har (the Horde) | Shattrath City |
| Green, Purple, Red, Silver and Blue Riding Nether Ray | Exalted with the Sha'tari Skyguard | Shattrath City |
| Onyx, Azure, Cobalt, Purple, Veridian and Violet Netherwing Drake | Exalted with Netherwing | Shattrath City |
| Cenarion War Hippogryph | Exalted with the Cenarion Expedition | Shattrath City |
| Red Drake | Exalted with The Wyrmrest Accord | Dalaran |
| Ice Mammoth | Revered with The Sons of Hodir | Dalaran |
| Grand Ice Mammoth | Exalted with The Sons of Hodir | Dalaran |
| Green Proto-Drake | Revered with The Oracles | Dalaran |
| Swift Gray Steed, Swift Violet Ram, Turbostrider, Swift Moonsaber, Great Red Elekk; Swift Burgundy Wolf, Swift Purple Raptor, Great Golden Kodo, White Skeletal Warhorse, Swift Red Hawkstrider (the Argent Tournament's; its Champion's Seals are gold here) | Exalted with the city or people whose mount it is, its own people too | as that race's mounts |
| Winterspring Frostsaber (the Alliance's alone) | Exalted with the Wintersaber Trainers | Darnassus |

| | Needs | A mount costs | Speed |
|---|---|---|---|
| **Ordinary** (49) | Apprentice Riding: level 40, 2 gold | 50 silver | +60% |
| **Swift** (50) | Journeyman Riding: level 60, 8 gold | 2 gold | +100% |

| Kind | Ordinary | Swift |
|---|---|---|
| Horse | Brown Horse, Chestnut Mare, Black Stallion, Palomino, Pinto, White Stallion | Swift Brown Steed, Swift Palomino, Swift White Steed |
| Ram | White Ram, Gray Ram, Brown Ram, Black Ram, Frost Ram | Swift White Ram, Swift Gray Ram, Swift Brown Ram |
| Sabre | Striped Nightsaber, Spotted Frostsaber, Striped Frostsaber, Bengal Tiger, Striped Dawnsaber | Swift Frostsaber, Swift Mistsaber, Swift Stormsaber, Ancient Frostsaber, Nightsaber |
| Mechanostrider | Red Mechanostrider, Blue Mechanostrider, Green Mechanostrider, Unpainted Mechanostrider | Swift Green Mechanostrider, Swift White Mechanostrider, Swift Yellow Mechanostrider, Icy Blue Mechanostrider Mod A, White Mechanostrider Mod B |
| Wolf | Timber Wolf, Dire Wolf, Brown Wolf, Black Wolf, Arctic Wolf | Swift Timber Wolf, Swift Brown Wolf, Swift Gray Wolf, Red Wolf |
| Raptor | Violet Raptor, Emerald Raptor, Mottled Red Raptor, Turquoise Raptor | Swift Blue Raptor, Swift Olive Raptor, Swift Orange Raptor, Ivory Raptor |
| Skeletal Horse | Red Skeletal Horse, Blue Skeletal Horse, Brown Skeletal Horse, Black Skeletal Horse | Green Skeletal Warhorse, Purple Skeletal Warhorse, Ochre Skeletal Warhorse |
| Kodo | Brown Kodo, Gray Kodo, White Kodo | Great Brown Kodo, Great Gray Kodo, Great White Kodo, Green Kodo, Teal Kodo |
| Hawkstrider | Red Hawkstrider, Blue Hawkstrider, Black Hawkstrider, Purple Hawkstrider | Swift Green Hawkstrider, Swift Purple Hawkstrider, Swift Pink Hawkstrider |
| Elekk | Brown Elekk, Gray Elekk, Purple Elekk | Great Blue Elekk, Great Green Elekk, Great Purple Elekk |
| Mammoth | none | Traveler's Tundra Mammoth |
| Bear | none | Armored Brown Bear |
| Gryphon | Golden Gryphon, Ebon Gryphon, Snowy Gryphon | Swift Blue Gryphon, Swift Red Gryphon, Swift Green Gryphon, Swift Purple Gryphon, Armored Snowy Gryphon |
| Wind Rider | Tawny Wind Rider, Blue Wind Rider, Green Wind Rider | Swift Red Wind Rider, Swift Green Wind Rider, Swift Yellow Wind Rider, Swift Purple Wind Rider, Armored Blue Wind Rider |

The first six kinds, the Tauren's kodos, the Forsaken's skeletal horses, the Blood Elves' hawkstriders, the Draenei's elekks, the gryphons, the wind riders, the Traveler's Tundra Mammoth and the Armored Brown Bear are what WoW's vendors sell for gold; whatever they ask badges, seals or honour for drops instead (below).

All WoW's own, matched to them one by one (Steve 2026-12-23: a full census, and the 195 more of 2026-12-28; the tables and briefs are `mobs/mount_*/reference-brief.md` on the `models` branch). Each people's mounts wear their own armour (the great kodo's plates and horned mask, the skeletal warhorse's skirts and helm, the elekk's hood and tusk caps); of the first six kinds: The swift ones stand a little taller, each kind in armour of its own:

| Kind | Ordinary | Swift |
|---|---|---|
| Horse | A fleece-edged saddle on a blue cloth edged with gold | Steel on the face, neck, knees and hooves, bordered cloths, the legs bound |
| Ram | A green cloth | A jewelled brow plate, and a lapped crest from the horns to the saddle |
| Sabre | A ragged violet cloth, no bridle | A crested helm, and a great jewelled shield on each shoulder |
| Mechanostrider | A bare seat on a boxy, bolted hull | Long curved fins and four great exhausts |
| Wolf | A red seat on a pelt, no bridle | An iron mask, tusks, a spiked collar, bound shins |
| Raptor | A leather saddle, reins in a loop | A hide mask with a fan of feathers, plates down to the tail, thigh guards |

**The Paladin's, the Warlock's and the Death Knight's own** (Steve 2026-12-24, as WoW): their trainer teaches riding and a mount together, for what any ability of that level costs (`MONEY.train`), Train all included. They may still buy any mount the riding is good for. Whoever had already paid for the riding has the mount. **A class's mounts are its alone** (Steve 2026-12-28: "Class mounts should be reserved for that class"): nothing drops these, and of the two others WoW keeps for one class, the Winged Steed of the Ebon Blade is sold only to it and the Argent Charger drops only for it. No one else is shown them, and their collection, its achievements and what's left in a place are complete without them (`mountsFor`, `mayHave`): 203 for the Alliance and 199 for the Horde, a Warlock or Death Knight two more, a Paladin three.

| Class | Level 40 | Level 60 |
|---|---|---|
| Paladin | Warhorse, 3 silver, +60% | Charger, 6 silver 50 copper, +100% |
| Blood Elf Paladin | Thalassian Warhorse, 3 silver, +60% | Thalassian Charger, 6 silver 50 copper, +100% |
| Warlock | Felsteed, 3 silver, +60% | Dreadsteed, 6 silver 50 copper, +100% |
| Death Knight | none: Apprentice Riding, as anyone | Acherus Deathcharger, 6 silver 50 copper, +100% |

**Rare mounts** (Steve 2026-12-23: "Have the other rare mounts to be drops from their appropriate mobs at level 60"): WoW's that no vendor sells for gold: each from whoever leaves it there, or whose people ride it. From level 60 every kill of the enemy named has a **0.3%** chance of each of its mounts you haven't (`RARE_MOUNT`); a boss's is WoW's own, shown beside him (1% where WoW gives it whole for an achievement or a key). The Time-Lost Proto-Drake always leaves his in WoW, but is up once in days; ours is up far oftener, so his is 1%. One is yours at once and for good, never found twice by the same character, that character's alone (shared by all till 2026-12-26: `SHARED`), and can be ridden once you've the riding for its speed. Guardians' helpers and rivals drop none. Collections → Mounts lists them under Rare and says what each drops from.

| Mount | Speed | Drops from | Where |
|---|---|---|---|
| Swift Zulian Tiger | +100% | tigers | Stranglethorn Vale |
| Swift Razzashi Raptor | +100% | raptors | Stranglethorn Vale |
| Rivendare's Deathcharger | +100% | Baron Rivendare (2%) | Stratholme Service Entrance |
| Blue Qiraji Battle Tank, Red Qiraji Battle Tank, Yellow Qiraji Battle Tank, Green Qiraji Battle Tank, Black Qiraji Battle Tank | +100% | silithids | Silithus |
| Black War Steed | +100% | Scarlet Crusade Crusaders | anywhere |
| Black War Ram | +100% | Dwarves | anywhere |
| Black War Tiger, Swift Dawnsaber | +100% | Night Elves | anywhere |
| Black Battlestrider, Mekgineer's Chopper, Turbo-Charged Flying Machine | +100% | Leper Gnomes | anywhere |
| Black War Wolf | +100% | Orcs | anywhere |
| Black War Raptor | +100% | Trolls | anywhere |
| Black War Kodo | +100% | Tauren | anywhere |
| Red Skeletal Warhorse, Blue Skeletal Warhorse | +100% | the Forsaken | anywhere |
| Stormpike Battle Charger | +100% | Dwarves | Dun Morogh |
| Frostwolf Howler | +100% | Orcs | Grizzly Hills, Wintergrasp |
| Swift Warstrider | +100% | Blood Elves | anywhere |
| Black War Elekk | +100% | Draenei | anywhere |
| Venomhide Ravasaur | +100% | ravasaurs | Un'Goro Crater |
| Fiery Warhorse | +100% | Attumen the Huntsman (1%) | Karazhan |
| Raven Lord | +100% | Anzu (1%) | Sethekk Halls |
| Swift White Hawkstrider | +100% | Kael'thas Sunstrider (4%) | Magisters' Terrace |
| Amani War Bear | +100% | Zul'jin (1%) | Zul'Aman |
| Crimson Deathcharger, Invincible | +100% | The Lich King (1%) | Icecrown Citadel |
| Dark Riding Talbuk, Dark War Talbuk | +100% | talbuks | Nagrand |
| Wooly Mammoth | +100% | mammoths | anywhere |
| Black War Mammoth, Black War Bear | +100% | elementals | Wintergrasp |
| Grand Black War Mammoth | +100% | Archavon the Stone Watcher (1%) | Wintergrasp |
| White Polar Bear | +100% | bears | The Storm Peaks |
| Stormwind Steed, Ironforge Ram, Gnomeregan Mechanostrider, Exodar Elekk, Darnassian Nightsaber, Quel'dorei Steed, Swift Alliance Steed, Silver Covenant Hippogryph | +100% | Alliance champions | Trial of the Crusader |
| Crusader's White Warhorse, Crusader's Black Warhorse | +100% | Anub'arak (1%) | Trial of the Crusader |
| Orgrimmar Wolf, Darkspear Raptor, Thunder Bluff Kodo, Forsaken Warhorse, Silvermoon Hawkstrider, Sunreaver Hawkstrider, Swift Horde Wolf, Sunreaver Dragonhawk | +100% | Horde champions | Trial of the Crusader |
| Argent Charger (Paladins only), Argent Warhorse, Argent Hippogryph | +100% | the Argent Crusade | anywhere |
| Bronze Drake | +100% | Mal'Ganis (1%) | The Culling of Stratholme |
| Azure Drake, Blue Drake | +100% | Malygos (2%) | The Eye of Eternity |
| Albino Drake | +100% | drakes | Dragonblight |
| Black Drake, Twilight Drake | +100% | Sartharion (1%) | The Obsidian Sanctum |
| Onyxian Drake | +100% | Onyxia (1%) | Onyxia's Lair |
| Blue Proto-Drake | +100% | King Ymiron (1%) | Utgarde Pinnacle |
| Red Proto-Drake, Violet Proto-Drake | +100% | proto-drakes | anywhere |
| Black Proto-Drake, Plagued Proto-Drake | +100% | Kel'Thuzad (1%) | Naxxramas |
| Time-Lost Proto-Drake | +100% | the Time-Lost Proto-Drake (1%) | The Storm Peaks |
| Ironbound Proto-Drake, Rusted Proto-Drake, Mimiron's Head | +100% | Yogg-Saron (1%) | Ulduar |
| Blazing Hippogryph | +100% | Ragnaros (1%) | Molten Core |
| Red Dragonhawk, Blue Dragonhawk, Black Dragonhawk | +100% | dragonhawks | anywhere |
| Ashes of Al'ar | +100% | Kael'thas Sunstrider (2%) | Tempest Keep |
| Icebound Frostbrood Vanquisher, Bloodbathed Frostbrood Vanquisher | +100% | Sindragosa (1%) | Icecrown Citadel |
| Swift Nether Drake, Merciless Nether Drake, Vengeful Nether Drake, Brutal Nether Drake | +100% | nether drakes | anywhere |
| Deadly Gladiator's Frost Wyrm, Furious Gladiator's Frost Wyrm, Relentless Gladiator's Frost Wyrm, Wrathful Gladiator's Frost Wyrm | +100% | frost wyrms | Icecrown |
| Brewfest Ram, Brewfest Kodo | +60% | Dark Iron Dwarves | Blackrock Depths |
| Swift Brewfest Ram, Great Brewfest Kodo | +100% | Dark Iron Dwarves | Blackrock Depths |
| Magic Broom, Headless Horseman's Mount | +100% | the dead of the Scarlet Monastery | Scarlet Monastery Graveyard |
| Big Love Rocket | +60% | the Forsaken | anywhere |
| Spectral Tiger | +60% | tigers | anywhere |
| Swift Spectral Tiger | +100% | tigers | anywhere |
| Magic Rooster | +100% | tallstriders | anywhere |
| Big Blizzard Bear, Big Battle Bear, Brown Polar Bear, Black Polar Bear | +100% | bears | anywhere |
| X-51 Nether-Rocket | +60% | gan'arg | Netherstorm |
| X-51 Nether-Rocket X-TREME, X-53 Touring Rocket | +100% | gan'arg | Netherstorm |
| Celestial Steed | +100% | living constellations | anywhere |
| Wooly White Rhino | +100% | rhinos | anywhere |
| Swift Zhevra | +100% | zhevras | The Barrens |
| Mechano-hog | +100% | Goblins | anywhere |
| Flying Machine, Purple Mechanostrider, Red and Blue Mechanostrider, Fluorescent Green Mechanostrider | +60% | Leper Gnomes | anywhere |
| Flying Carpet | +60% | Ethereals | anywhere |
| Magnificent Flying Carpet | +100% | Ethereals | anywhere |
| Frosty Flying Carpet | +100% | the spellcasters of Icecrown | anywhere |
| Sea Turtle | +60% | turtles | anywhere |
| Primal Leopard | +60% | panthers | anywhere |
| Tawny Sabercat, Golden Sabercat | +60% | lionesses | anywhere |

The speed is the mount's, so an ordinary one is still 60% once you can ride swift ones. A character who could ride before there was a choice has the Brown Horse. The Hunter's or Warlock's pet keeps up with whichever you're on.

## Companions

Small creatures that follow you for show (`src/engine/companions.ts`): each character's own (Steve 2026-12-26; shared by all before: `SHARED`), one out at a time, summoned or dismissed under Collections → Companions, where those not found yet show only as dark silhouettes under a padlock (mounts too). Each tab has a section for those owned and one, shut at first, for those not, both kind by kind (mounts not owned under Ordinary, Swift and Rare). They don't fight, can't be hurt and give nothing. The first you get comes out by itself. (Not the Hunter's or Warlock's pet, which can be out beside one.)

All 165 of WoW's are here, from vanilla, The Burning Crusade and Wrath of the Lich King (`docs/companions.md`), and all are got the same way: 1 kill in about 133 of its own mob leaves it (`COMPANION`), until you have it. One WoW ties to a place or creature is there; one it sold, mailed or gave for a quest is left by the nearest kin of it, and 14 live only where one side goes.

| Kind | Companions, whose drop each is, and where if only there |
|---|---|
| Cats | Bombay Cat (panthers); Spectral Tiger Cub (tigers); Silver Tabby Cat (frostsabers, Zul'Drak); Orange Tabby Cat (cougars, Thousand Needles); Black Tabby Cat (mountain lions, Hillsbrad Foothills); White Kitten (frostsabers, Winterspring); Cornish Rex Cat (lynxes, Blade's Edge Mountains); Siamese Cat (lynxes, Netherstorm); Calico Cat (prowlers, Grizzly Hills); Jade Tiger (tigers, Stranglethorn Vale); Onyx Panther (panthers, Stranglethorn Vale); Zipao Tiger (tigers, Zul'Gurub) |
| Bears | Dun Morogh Cub (bears, Dun Morogh); Baby Blizzard Bear (bears, Winterspring); Panda Cub (bears, Grizzly Hills); Poley (bears, The Storm Peaks) |
| Other beasts | Worg Pup (worgs, Lower Blackrock Spire); Core Hound Pup (core hounds); Golden Pig (boars); Bananas (gorillas); Perky Pug (wolves, Ashenvale); Brown Rabbit (wolves, The Hinterlands); Snowshoe Rabbit (wolves, Dun Morogh and The Storm Peaks); Spring Rabbit (wolves, Crystalsong Forest); Brown Prairie Dog (wolves, Mulgore); Stinker (bears, Feralas); Wolpertinger (boars, Dun Morogh and Durotar); Elwynn Lamb (wolves, Elwynn Forest); Little Fawn (stags, Ashenvale); Winter Reindeer (elk, Dragonblight); Mr. Wiggles (boars, Elwynn Forest and Durotar); Silver Pig (boars, Redridge Mountains and Durotar); Lucky (boars, Dun Morogh and Mulgore); Peanut (elekks, Nagrand); Pint-Sized Pink Pachyderm (elekks, Shadowmoon Valley); Zergling (silithid, Silithus) |
| Winged | Great Horned Owl (owls, Teldrassil); Mulgore Hatchling (striders, Mulgore); Tirisfal Batling (bats, Tirisfal Glades); Gryphon Hatchling (gryphons); Hippogryph Hatchling (hippogryphs); Wind Rider Cub (wyverns); Hawk Owl (owls, Teldrassil); Westfall Chicken (vultures, Westfall); Ancona Chicken (vultures, Thousand Needles); Plump Turkey (hawks, Howling Fjord); Egbert (striders, Darkshore and The Barrens); Pengu (seals, Howling Fjord); Mr. Chilly (seals, Howling Fjord); Green Wing Macaw (Defias pirates, The Deadmines); Hyacinth Macaw (trolls, Stranglethorn Vale); Blood Parrot (pirates, Stranglethorn Vale); Cockatiel (pirates, Stranglethorn Vale); Senegal (pirates, Tanaris); Miniwing (bonelashers, Terokkar Forest); Tickbird Hatchling (gorlocs, Sholazar Basin); White Tickbird Hatchling (gorlocs, Borean Tundra); Golden Dragonhawk Hatchling (dragonhawks, Eversong Woods and Sunwell Plateau); Red Dragonhawk Hatchling (dragonhawks, Eversong Woods and Zul'Aman); Silver Dragonhawk Hatchling (dragonhawks, Zul'Aman); Blue Dragonhawk Hatchling (dragonhawks, Sunwell Plateau); Phoenix Hatchling (Blood Elves, Magisters' Terrace); Blue Moth (moths, Azuremyst Isle and Borean Tundra); White Moth (moths, Azuremyst Isle and Terokkar Forest); Yellow Moth (moths, Bloodmyst Isle and Blade's Edge Mountains); Red Moth (moths, Netherstorm); Firefly (stingers, Zangarmarsh); Vampiric Batling (bats, Karazhan); Tiny Sporebat (sporebats, Zangarmarsh); Nether Ray Fry (nether rays, Blade's Edge Mountains) |
| Whelps | Crimson Whelpling (whelps, Wetlands); Emerald Whelpling (whelps, Swamp of Sorrows and The Temple of Atal'Hakkar); Azure Whelpling (whelps, Winterspring); Dark Whelpling (black whelps); Netherwhelp (black whelps, Blade's Edge Mountains); Proto-Drake Whelp (protodrakes); Frosty (whelps, Icecrown); Onyxian Whelpling (black whelps, Onyxia's Lair); Tiny Green Dragon (green dragonkin, The Hinterlands); Tiny Red Dragon (dragonkin, Wetlands and The Ruby Sanctum); Essence of Competition (dragonkin, Ashenvale); Spirit of Competition (dragonkin, Swamp of Sorrows); Celestial Dragon (living constellations, Ulduar); Mana Wyrmling (phase hunters, Netherstorm); Shimmering Wyrmling (arcane serpents, Borean Tundra) |
| Raptors | Razormaw Hatchling (raptors, Wetlands); Leaping Hatchling (raptors, The Barrens); Deviate Hatchling (raptors, Wailing Caverns); Darting Hatchling (raptors, Dustwallow Marsh); Razzashi Hatchling (raptors, Stranglethorn Vale); Ravasaur Hatchling (raptors, Un'Goro Crater); Gundrak Hatchling (raptors, Zul'Drak); Obsidian Hatchling (raptors, Arathi Highlands) |
| Snakes and the like | Crimson Snake (adders); Cobra Hatchling (hooded serpents); Toothy (crocolisks); Tree Frog (murlocs, Swamp of Sorrows); Black Kingsnake (vipers, Wailing Caverns); Brown Snake (snakes, Swamp of Sorrows); Albino Snake (cobras, Gundrak); Chuck (crocolisks, Netherstorm); Muckbreath (crocolisks, Dustwallow Marsh); Snarly (crocolisks, Sholazar Basin); Speedy (turtles); Wood Frog (murlocs, Ashenvale); Jubling (Dark Iron dwarves, Blackrock Depths); Mojo (Amani trolls, Zul'Aman) |
| Vermin and shellfish | Giant Sewer Rat (kobolds); Durotar Scorpion (scorpids, Durotar); Smolderweb Hatchling (spiders, Lower Blackrock Spire); Strand Crawler (crabs); Magical Crawdad (makrura); Whiskers the Rat (kobolds, Arathi Highlands); Undercity Cockroach (the undead, Tirisfal Glades and Western Plaguelands) |
| Oddities | Murky (murlocs); Sprite Darter Hatchling (faerie dragons); Teldrassil Sproutling (treants, Teldrassil); Disgusting Oozeling (oozes); Frigid Frostling (ice elementals); Terky (murlocs, Borean Tundra); Gurky (murlocs, Dustwallow Marsh); Lurky (murlocs, Azshara); Murkimus the Gladiator (murlocs, Howling Fjord); Grunty (murlocs, Hillsbrad Foothills); Curious Oracle Hatchling (gorlocs, Sholazar Basin); Curious Wolvar Pup (wolvar, Sholazar Basin); Argent Squire (Argent champions, Trial of the Champion); Argent Gruntling (Argent champions, Trial of the Champion); Father Winter's Helper (yetis, Alterac Mountains); Winter's Little Helper (yetis, The Storm Peaks); Pandaren Monk (furbolgs, Grizzly Hills); Ethereal Soul-Trader (ethereals); Peddlefeet (succubi, Desolace); Mini Diablo (Felguards, Hellfire Peninsula); Mini Tyrael (Val'kyr, Icecrown); Willy (beholders); Lil' K.T. (cultists and knights, Naxxramas); Landro's Lichling (necromancers, Scholomance); Macabre Marionette (skeletons, Western Plaguelands); Ghostly Skull (ghosts, Dragonblight); Sen'jin Fetish (trolls, Zul'Drak); Enchanted Broom (ghosts, Karazhan); Dragon Kite (whelps, Borean Tundra); Tuskarr Kite (tuskarr, Dragonblight); Ammen Vale Lashling (lashers, Azuremyst Isle); Sinister Squashling (the undead, Scarlet Monastery Graveyard); Toxic Wasteling (oozes, Western Plaguelands); Tiny Snowman (ice elementals, Zul'Drak); Kirin Tor Familiar (manabeasts, Crystalsong Forest); Searing Scorchling (fire elementals, Searing Gorge); Spirit of Summer (naga, The Slave Pens) |
| Machines | Mechanopeep (Mechanized Sentries); Lil' Smoky (Arcane Nullifiers, Gnomeregan); Crashin' Thrashin' Robot (Mechano-Tanks); Mechanical Chicken (harvest golems, Westfall and Borean Tundra); Rocket Chicken (mechagnomes, The Storm Peaks); Mechanical Squirrel (leper gnomes, Gnomeregan); Tiny Walking Bomb (leper gnomes, Gnomeregan); Lifelike Toad (leper gnomes, Gnomeregan); Tranquil Mechanical Yeti (yetis, Winterspring); Clockwork Rocket Bot (robots, Borean Tundra); Blue Clockwork Rocket Bot (robots, Borean Tundra); Warbot (robots, Borean Tundra); Lil' XT (scrap robots, Ulduar); Mini Thor (scrap robots, Ulduar) |

## Enemies

**Sizes are WoW's** (Steve 2026-12-30: "All 5, size, and temper"): each kind's height (`HEIGHT`, `src/ui/models.ts`) is from WoW's own model and scale for it, eased past
about 3 m, as a phone sees 25 m across, and never over 7.2 m but for the great bosses: a devilsaur stands 6.2 m, a mountain giant 6, a frost giant 6.6, a gnoll 1.85, a kobold 1.45.
A kind WoW has bigger or smaller in one place is so here (`PLACE_SIZES`, `src/ui/placeSizes.ts`, made by `scripts/temper/sizes.py`; a third at most, only for the eye: reach and room taken go by the kind).
None is held back by hand (Steve 2026-12-31: "Undo any manual overrides"): crabs, gorillas, lions, silithids and the rest he'd once had made small are WoW's too, and a boss stands taller than his kind.
| Enemy | Health | Hit | Wind-up | XP | Notes |
|---|---|---|---|---|---|
| Venture Co. Laborer | 84 | 6 | 0.85 s | 2 | The jungle's (Venture Co., moved from the forest 2026-12-15, then from the red canyons 2026-12-17): a wiry green goblin with huge ears, a hooked nose and a toothy grin, in a mustard work vest, swinging a pickaxe; fast, in crews. Hitting it interrupts its swing |
| Blackwing Technician | 90 | 13 | 1 s | 3 | The goblin crews' caster (rust-orange vest, goggles, a satchel of bombs): keeps about 9 m away and hurls fireballs. Hitting it interrupts it |
| Timber Wolf | 66 | 5 | 0.7 s | 2 | Feralas': grey, very fast, in packs, a short bite. Hitting it interrupts it |
| Dust Devil | 200 | 13 | 0.85 s | 4 | The desert's air elementals: a hooded body of dust-laden wind on a vortex, streaks of wind wound round it, yellow eyes, clawed fists in iron bracers; quick, in twos and threes from the second tier on, a hard punch. Hitting it interrupts it |
| Cloud Serpent | 120 | 10 | 0.8 s | 3 | The red canyons' wind serpents, in twos and threes: always on the wing, a long green serpent hanging upright under big wings of scale-feathers paling to gold, a pale ridged belly, a crown of spiky plumes; it rears back and strikes in with a bite (1.7 m). Hitting it interrupts it |
| Elder Cloud Serpent | 250 | 18 | 1.1 s | 6 | The wind serpent drawn half as big again in lilac and white, among the serpents from the second tier on: keeps about 9 m away and breathes lightning. Can't be interrupted |
| Chillwind Chimaera | 320 | 18 | 1 s | 6 | The red canyons' chimaeras, one at first, then twos and threes: two-headed beasts always on the wing, as Stonetalon's, a black mane over the shoulders, long ridged horns, orange hide, cream fur and broad gold wings ragged at the edge; they rear back, then lunge, both heads snapping (2.6 m). Can't be interrupted |
| Thunder Lizard | 300 | 16 | 0.95 s | 5 | The Barrens' thunder lizards, in twos and threes: a heavy rhino of a lizard covered in big domed blue scales, with a double row of jade crystal plates down the back, a great horn on the nose, tusks and a spiked tail; lowers its head and butts (a 2.9 m reach), and from further off (up to 11 m) throws lightning from its horn as it comes on, never backing away. Hard to knock back. Can't be interrupted |
| Barrens Kodo | 360 | 18 | 1.05 s | 6 | The red canyons' kodos, in herds of two to four: huge and slow, a hump over the shoulders, a long low head with a great nose horn, two horns sweeping forward and the mouth hanging open; they leave you be until one of the herd is hit, then lower the head and swing the horns (a 2.8 m reach). Hard to knock back. Can't be interrupted |
| Chillwind Chimaera | 320 | 18 | 1 s | 6 | The red canyons' chimaeras, one at first, then twos and threes: two-headed beasts always on the wing, as Stonetalon's, a black mane over the shoulders, long ridged horns, orange hide, cream fur and broad gold wings ragged at the edge; they rear back, then lunge, both heads snapping (2.6 m). Can't be interrupted |
| Saltstone Basilisk | 260 | 16 | 1 s | 4 | The red canyons' basilisks, in twos to fours: a low six-legged lizard under a high dark shell spotted gold, teal crystals growing from it; rears back and snaps its jaws shut in a lunge (a 1.9 m reach). Slow. Can't be interrupted |
| Cliff Giant | 760 | 32 | 1.45 s | 9 | Azshara's mountain giants (the red canyons' until 2026-12-17), an elite: a hunched hulk of light grey stone over twice the knight's height, a long stone face under a fluted crown (deep sockets, a grimace of teeth, a beard in great locks down its chest), shaggy yellow-green moss over the shoulders and back and round the face, long arms ending in huge fists; always alone, and it comes for you on sight, as WoW's do (Steve 2026-12-30). Very slow; a huge overhead two-fisted slam (a 3.2 m reach), barely moved by knockback. Can't be interrupted |
| Elder Diemetradon | 250 | 15 | 0.9 s | 4 | Un'Goro Crater's sail-backed lizards, as Un'Goro's diemetradons (2026-12-17), in pairs and threes: squat and heavy on four sprawled legs, yellow-green blotched darker, a tall red-brown sail on stiff spines from the shoulders to the hips and a low fin down the tail, a blunt head with two pale tusks; bites (`scripts/blender/sailback.py`, the crocolisk's road). |
| Tar Lurker | 260 | 16 | 1.1 s | 4 | The jungle's tar beasts (Un'Goro's, parked by the Tar Pits until an Un'Goro zone ships), alone at first, in twos further in: a hunched hulk of glossy blue-black tar 3 m tall, cords round its forearms and thighs, green moss only on top (head, shoulders and back) sprouting pale flowers, a small sunken face with pale eyes and a beard of moss tendrils, long arms ending in three great hooked claws; a normal mob, not an elite: a slow two-armed clawing slam. Hitting it interrupts it |
| Fen Creeper | 260 | 16 | 1.1 s | 4 | Swamp of Sorrows's bog beasts, as the Wetlands' fen creepers (2026-12-17): the tar beast's body in deep blue with a teal mane of moss (a re-colour, `tarbeast-fen`). |
| Warpwood Moss Flayer | 520 | 25 | 1.3 s | 7 | A bog beast (Dire Maul's Warpwood moss flayers, Felwood's corrupted bog beasts), in Felwood: the tar beast's hunched hulk, 2.4 m (Steve: smaller) in a dark mossy hide, a deep green mane over its head and back with yellow flowers, a small sunken face with a moss beard, and great shards of crimson bark plating its arms and legs; a slow, heavy slam (2 m). Alone at first, then in pairs. Staggers only now and then |
| River Crocolisk | 210 | 14 | 0.9 s | 4 | The swamp's crocolisks, in twos and threes: long and low on six legs, green-grey down the sides, a duller green ribbed back between rows of tan spikes, a pale belly, a scowling head with whiskered jaws that lunge and snap (a 2.1 m reach). Can't be interrupted |
| Makrura Clacker | 200 | 13 | 0.85 s | 3 | The pirate cove's makrura, two to four together on the sand: lobster-men, squat on four splayed pointed legs under a great red-orange carapace spotted cream, a pale ridged belly, small hooded stalked eyes, horn-like antennae and a beard of feelers, two huge claws held low in front; crushes with both claws at once (2.1 m). Hitting it interrupts it |
| Makrura Shellhide | 290 | 17 | 1 s | 5 | The Reefclaws' heavy-shelled kind among the later camps, as the old world's horned makrura: a maroon shell ringed with spiked plates, great red horn antennae with glowing tips, small glowing eyes, four glowing tendrils hanging from the mouth, long hooked claws; slower, tougher, a longer crushing reach (2.1 m). Can't be interrupted |
| Snapjaw | 300 | 16 | 1 s | 5 | The pirate cove's snapjaw turtles, in twos and threes on the sand: blue and scaly under a tall yellow shell ringed by one pale ribbed roll and crowned with tiers of big triangular plates; a tall scowling head with an upturned nose, a gaping jaw with two splayed tusks and a chin spike, a lunging snap (2.1 m). Slow, and the shell shrugs off most knockback. Can't be interrupted |
| Silithid Swarmer | 150 | 11 | 0.85 s | 3 | The desert's silithid burrowers, in swarms of three and four: one great domed shell of overlapping orange bands with deep-blue flame markings, short chunky legs of serrated chitin plates, its head tucked under the front with hooked mandibles; a bladed stab (2 m). Hitting it interrupts it |
| Silithid Ravager | 320 | 19 | 1.05 s | 6 | The silithids' ambusher, leading the bigger swarms from the second tier on: high on long legs of broad serrated crimson chitin plates, wing covers standing in a tall spiked triangle, striped black, two serrated scythes held up like a mantis's; a slow, wide double cut (2.3 m). Can't be interrupted |
| Hazzali Stinger | 85 | 8 | 0.7 s | 2 | The silithids' wasp, hovering over the swarms: upright, facing you, its head on top, four spotted orange wings raised in a V, green flared shoulder plates over long black bladed arms spread wide, a dark banded abdomen hanging straight down to a needle sting; quick, darts in and stings. Hitting it interrupts it |
| Scorpid Hunter | 230 | 15 | 0.95 s | 4 | The desert's scorpids, in twos to fours: lilac shell with dark spots, huge pincers, the sting whipping over its head (a 1.6 m reach). Can't be interrupted |
| Green Recluse | 200 | 14 | 1 s | 4 | The smooth, long-legged spider, wherever WoW's zones have it, in that zone's colours: black with a red mark (Duskwood, Tirisfal, Howling Fjord), pale (the Hinterlands, Deadwind, the Western Plaguelands), amber (the Wetlands, Silithus), green (Dustwallow), blue glass (Searing Gorge, Lower Blackrock Spire), black and ember (Zul'Drak); a slow venomous lunge. Can't be interrupted |
| Wildthorn Lurker | 260 | 16 | 0.95 s | 5 | The spider with thick, spiky legs, in its zone's colours as WoW's: lime (Teldrassil, Stonetalon, the Swamp of Sorrows, Hillsbrad and the rest), grey (Ashenvale, Moonglade, Arathi), orange (Redridge, Dustwallow), dark red (Loch Modan, Silverpine, Azshara), bone (Icecrown); a heavy lunge. Can't be interrupted |
| Tarantula | 270 | 16 | 0.95 s | 5 | The round, shaggy spider: orange (Elwynn), molten (Searing Gorge), maroon (Silithus, Loch Modan); a heavy lunge. Can't be interrupted |
| Deviate Adder | 140 | 13 | 0.95 s | 4 | The swamp's adders, in twos and threes: a long banded ground snake (brick red, cream rings edged black), the front raised, a broad viper's head; draws back and lunges (a 1.9 m reach). Hitting it interrupts it |
| Emperor Cobra | 250 | 17 | 1 s | 5 | The swamp's hooded serpents, one or two with the adders: rears 2.6 m tall into a huge ribbed hood edged with a flame-coloured frill of spines, a crested lizard's head on top; draws the hood back and strikes down (a 2.3 m reach). Can't be interrupted |
| Rotting Dead | 150 | 11 | 1 s | 3 | The zombie, the Plaguelands': gaunt and green, long black hair, its mouth agape, a torn rust vest, shins bound in rags; slow and sturdy, shambling, both fists brought down overhead. Hitting it interrupts it |
| Rotting Ghoul | 100 | 9 | 0.7 s | 3 | The ghoul, the crypt's: quick and frail, hunched and long-armed, pale, its ribs bare, white hair hanging, long dark red claws, in packs; it lopes in and rakes with both claws (1.5 m). Lies on the floor in the crypt till you come close. Hitting it interrupts it |
| Wastewander Bandit | 95 | 8 | 0.8 s | 2 | The desert's: long dark hair and a chin beard, a tan vest open at the throat, puffed shoulders, arms bound in grey cloth, a short sword; quick, in gangs. Hitting it interrupts it |
| Buzzard | 90 | 8 | 0.75 s | 2 | The desert's carrion birds, in flocks: always on the wing, hovering on huge black wings, a bald red head over a cream ruff, long red legs; it rears up, then swoops in and rakes with its talons (1.6 m). Hitting it interrupts it |
| Roc | 280 | 17 | 1 s | 5 | The vulture drawn half as big again in crimson, from the third tier on, among the vulture flocks: a heavier, wider rake (2.1 m). Can't be interrupted |
| Irontree Stomper | 400 | 22 | 1.2 s | 6 | Feralas' treants, in groves of two to four: a walking tree the knight's height (Steve, 2026-12-15), olive-gold bark in long ridges, the trunk flaring at the foot into clawed roots, a long calm face of wood with glowing pale eyes in deep sockets and a beard of bark ridges round a small mouth, bare crooked branches rising from its crown, twigs at its wrists, three long claws on each hand, an amulet on a cord; slow, a clawed swipe (1.8 m). Can't be interrupted |
| Warpwood Tangler | 300 | 18 | 1.15 s | 6 | The groves' casters, from the second tier on: the stomper's build in dark brown bark, in leaf (violet clumps on its branches and wrists), amber eyes, glowing green vines wound round its arms; keeps back and hurls green bolts of the wild (10 m). Can't be interrupted |
| Venture Co. Shredder | 460 | 26 | 1.2 s | 7 | The goblin crews' logging walker, with them in the jungle from the first tier on (two in the last), as Classic's Stonetalon and Ashenvale shredders: a squat riveted tan cabin with a scowling face (a V brow, green lamp eyes, a glowing furnace grille with ivory tusks), a goblin pilot in the hatch on top, two exhaust stacks, horned shoulder pods with green lamps, a buzz saw on the right arm and a three-hook grapple on the left, huge pointed feet. Slow; a long, heavy saw chop (2.4 m). Can't be interrupted |
| Venture Co. Enforcer | 360 | 22 | 1.25 s | 5 | The goblins' heavy, the crew's hired muscle: drawn bigger, in spiked iron pauldrons and a breastplate, a spiked mace and a buckler. Can't be interrupted |
| Defias Cutpurse | 95 | 8 | 0.8 s | 2 | The forest's outlaws: a red cloth mask over the lower face, a laced brown vest, spiked steel shoulders, patched olive breeches, a sword; quick, in gangs. Hitting it interrupts it |
| Syndicate Footpad | 95 | 8 | 0.8 s | 2 | The Hinterlands' outlaws, as Arathi's Syndicate (2026-12-17): layered blue-black leathers, tall cuffed boots, an orange mask, a dagger. |
| Scarlet Crusader | 130 | 11 | 0.85 s | 4 | Western Plaguelands' zealot crusaders (the Scarlet Crusade), in their own area and at the Crimson Bastion: bare-faced and red-bearded, red plate over black mail, a long white tabard with a red flame, a sword and a round red shield. Hitting it interrupts it |
| Scarlet Chaplain | 100 | 14 | 1 s | 4 | With the crusaders: a red robe, silver shoulders swept up to points, gold spectacles, a wand with a green stone; keeps about 9 m back and throws holy fire. Hitting it interrupts it |
| Scarlet Fleet Defender | 135 | 12 | 0.85 s | 4 | The Scarlet Enclave's, by their ships at Light's Point: a red winged helm shut but for the eyes, bare arms, the flame tabard over mail, a sword |
| Scarlet Infantryman | 140 | 11 | 0.85 s | 4 | New Avalon's soldiers: bareheaded and brown-bearded, dull red shoulders, the flame tabard, sword and shield. In twos and threes with the medics |
| Scarlet Marksman | 100 | 13 | 1 s | 4 | With the fleet's defenders: a red cap and dark leathers under the tabard, a long rifle, a shot from about 9 m. Hitting them interrupts it |
| Scarlet Medic | 95 | 13 | 1 s | 4 | With the infantry: a woman in a red hood and a long white tabard, a gilt staff, holy fire from about 8 m. Hitting them interrupts it |
| Scarlet Miner | 115 | 11 | 0.95 s | 4 | At Havenshire Mine: bare to the waist, ginger-bearded, a yellow sack on the back, a pick |
| Scarlet Peasant | 95 | 9 | 0.9 s | 3 | On Havenshire's farms and at its mill: bare to the waist, black goatee, breeches burst at the knee, an axe |
| Scarlet Captain | 340 | 21 | 0.95 s | 8 | Rides alone, in red plate and a winged helm on a white-socked bay, with a barbed polearm |
| Havenshire Stallion | 210 | 15 | 0.95 s | 4 | The stables' horses, alone in the open country: they mind their own business till hit |
| Bloodsail Swashbuckler | 110 | 10 | 0.8 s | 3 | Azshara's pirates (the Bloodsail), in their own area and at Bloodsail Landing: a spotted crimson headscarf, an eye patch, a white shirt, crimson sash and breeches, a cutlass. Hitting it interrupts it |
| Bloodsail Mage | 95 | 13 | 1 s | 3 | With the buccaneers, as WoW's Bloodsail Mages: long black hair, a black robe with a crimson panel and gold, crimson sleeves, a driftwood staff with a sea-green orb; throws bolts of brine from about 9 m. Hitting it interrupts it |
| Defias Rogue Wizard | 90 | 13 | 1 s | 3 | The outlaws' renegade fire mages, with the cutthroats from the second tier on and at the mill: a black robe with a blue-grey cowl and panel, long pale hair, the red mask, a wooden stave; keep about 9 m back and throw fireballs. Hitting it interrupts it |
| Mage Hunter Initiate | 90 | 13 | 1 s | 3 | The Syndicate's casters, as the Syndicate's shadow mages (2026-12-17): a grey-haired woman in a violet robe, the city's eye in gold on the breast, a wand with a green stone. |
| Boulderfist Brute | 720 | 34 | 1.45 s | 10 | The forest's heaviest, worth two goblin bruisers: very slow, a huge, wide swing of an iron-bound maul; barely moved by knockback. Can't be interrupted |
| Boulderfist Magus | 420 | 22 | 1.2 s | 8 | The ogres' two-headed magi, with the ogres in the last tier and at the tower: slow, keep about 10 m back and hurl fireballs. Hitting it interrupts it |
| Pterrordax | 130 | 10 | 0.8 s | 3 | The jungle's pterrordaxes, in twos to fours: always on the wing, hovering on great tan membrane wings, burnt-orange skin over a cream belly, a tall swept-back crest and a long toothy beak gaping; it rears back with its wings high, then lunges in and snaps (2 m). Hitting it interrupts it |
| Duskbat | 80 | 7 | 0.7 s | 2 | The haunted woods' bats (the cave's until 2026-12-16), in flocks: always on the wing, hovering on huge wine-brown membrane wings, russet fur and a dark mane, tall ears, a pug snout and a gaping mouth of fangs; it rears back with its wings high, then lunges in and bites (1.5 m). Hitting it interrupts it |
| Vampiric Duskbat | 240 | 15 | 0.9 s | 5 | The bat drawn bigger in ash grey with pale pink wings, from the third tier on, among the bat flocks and in pairs: a heavier bite (1.9 m). Can't be interrupted |
| Skeletal Warrior | 120 | 9 | 0.95 s | 2 | The crypt's bare skeletons, a rusty sword in hand. Rise from the ground. Hitting it interrupts its swing |
| Skeletal Guardian | 390 | 24 | 1.3 s | 5 | The crypt's heavy: a bigger skeleton in a horned helm, spiked pauldrons and a navy tabard, a leaping falchion chop. Can't be interrupted: block, parry or charge it |
| Coyote | 80 | 6 | 0.7 s | 2 | The red canyons': the timber wolf in light brown, very fast, in packs, a little tougher than the forest's. Hitting it interrupts it |
| Silvermane Wolf | 90 | 7 | 0.7 s | 2 | The Hinterlands' (the Hinterlands' wolves): the timber wolf in silver-white, very fast, in packs, a touch tougher than the canyons'. Hitting it interrupts it |
| Worg | 200 | 13 | 0.75 s | 4 | The haunted woods' worgs, in packs of two to four: a wolf grown huge, a great black mane over the whole forequarters, thick forelegs, jaws agape, pale glowing eyes; quick, a lunging bite. Hitting it interrupts it |
| Plaguehound | 170 | 12 | 0.7 s | 4 | The Plaguelands' plague dogs (its darkhounds), in packs of two to four: a lean, deep-chested slate-grey hound on long legs, a long snout bared in a grin of teeth, tall swept-back ears, a ragged bone-white mane, glowing green rune circles on its shoulders and haunches, its paws wrapped in green plague fire; a snapping bite. Hitting it interrupts it |
| Felhound | 210 | 14 | 0.75 s | 5 | Felwood's demon hounds, in pairs, threes further in: a low orange-red scaly hound netted with dark cracks, an eyeless jaw full of teeth, two bone horns sweeping forward, a black-and-bone banded back with a fringe of quills and two tentacles arching over its head, each ending in a red star; quick, a savage bite. Hitting it interrupts it |
| Stitched Horror | 420 | 26 | 1.3 s | 6 | The abomination: a 3 m hulk of stitched dead flesh, its belly split open (ribs across the gash, guts spilling, an iron band riveted over it), a cleaver, a meat hook and a third arm with another cleaver; slow, with a heavy chop (2.1 m). The Plaguelands' brute, leading zombies. Staggers only a little when hit |
| Bile Spewer | 340 | 20 | 1.2 s | 6 | The Butcher's bile-bloated kin: sallow green hides, the gash and the boils on its back full of glowing bile; keeps about 9 m back and spits bile. Among the later abomination camps |
| Unliving Mossflayer | 170 | 13 | 0.85 s | 4 | A risen troll of the Mossrot tribe (the Plaguelands' Zul'Mashar trolls): broad and hunched, bleached skin bound in grave wraps from waist to shin, a short white crest, moss-green feet, a hide plate on one shoulder, eyes a dim green glow; rakes with both claws (1.6 m). Hitting it interrupts it |
| Mossflayer Cannibal | 120 | 16 | 1.05 s | 3 | One of the Mossrot living: a heavy green troll, a crimson crest, orange plates edged with fur, black and white bracers; casts bolts of green hex from about 9 m behind the shamblers. Hitting it interrupts it |
| Nightbane Worgen | 190 | 14 | 0.8 s | 4 | The haunted woods' worgen: hunched blue-grey wolf-men, a shaggy mane, huge clawed hands and a loincloth, in bands of two to five; a two-claw rake. Hitting it interrupts it |
| Nightbane Shadow Weaver | 140 | 15 | 1 s | 4 | The Nightbane's shadow-weavers: brown-furred, a bone collar, green light in both hands; keeps about 9 m back and hurls bolts of shadow. Hitting it interrupts it |
| Strigid Owl | 150 | 13 | 0.8 s | 3 | Moonwood's owls, in parliaments: always on the wing, hovering upright on long snowy wings barred grey-green, a big round head with a pale face, two glowing yellow eyes, white brows sweeping up into ear tufts and a big amber hooked beak, pale streamers under the tail; it rears back, then swoops and rakes with its talons (1.7 m). Hitting it interrupts it |
| Sprite Darter | 110 | 11 | 0.75 s | 3 | Moonwood's faerie dragons, in flights, leaving you be until one of the flight is hit: always on the wing, a little turquoise lizard with spotted back, yellow belly and a round frog-like head with big glossy eyes, orange cheek frills and crest, a curled spiral tail, on huge butterfly wings (orange-red to rose, a navy border with yellow spots and a crescent moon); rears back and darts in to bite. Hitting it interrupts it |
| Rogue Voidwalker | 260 | 13 | 1.05 s | 5 | Classic's voidwalker, called up by Felwood's satyr hellcallers (one beside each hellcaller, two and two further in; the Fel Circle's guards): a hulking demon of deep-blue shadow with no legs, its waist running down into a tail of smoke that floats it over the ground, a great humped back with the shoulders rising round a small low head (two pale eyes under a heavy brow), long thick arms with three-taloned hands, chunky bronze bracers set with green stones; slow and hard to shift, it clubs down with both fists (2.5 m). It finishes its swing when hit (poise) |
| Highborne Apparition | 150 | 13 | 0.75 s | 4 | Moonwood's Highborne ghosts, made of light rather than flesh (Steve: "more like energy"): a tall peaked cowl with no face, only two glowing eyes, a body of cyan light streaked in spirals and wound round with ribbons of light (Steve: "more swirly, but not like an elemental") drawn in at the waist and running down into a tail bound by three glowing bands that sweeps back low over the ground and curls up to a point like a wisp of smoke (it floats; no legs), long thin arms of light trailing streamers and ending in long talons; drawn self-lit and see-through; two to five together; a two-talon rake. Hitting it interrupts it |
| Crypt Fiend | 300 | 18 | 0.95 s | 6 | The Plaguelands' crypt fiends (the Scourge's raised nerubians, of the Plaguelands, Stratholme, Razorfen Downs and Naxxramas), alone, in pairs and threes: a gaunt hunched torso standing up out of a spider's body, six banded legs with round bone knee caps and hooked feet, a great dark shaggy abdomen behind, a grey hooded head of its own on a neck (a flat face, a cluster of six dark spider's eyes glowing green, a gem on the brow, two long furred mandibles hanging over the chest, a dark mane down its back); purple wrappings, an olive ribbed belly, a gold sash; big and slow to turn, a lunging rake of both talons |
| Stoneskin Gargoyle | 210 | 14 | 0.85 s | 4 | The Plaguelands' gargoyles (the Scourge's, of the Plaguelands, Stratholme and Naxxramas), in roosts of two to four: gaunt, hunched, long-armed fiends of cracked blue-grey stone, great dusky bat's wings held high, a bat's pug-nosed face with an underbite of fangs, big pointed ears, plague-green eyes, a shaggy white mane, a whip of a tail with a spade; quick on the ground, a two-claw rake |
| Wailing Death | 150 | 13 | 0.75 s | 4 | The Plaguelands' banshees: the pale ghost of an elven woman, green hair blown up and back, a wide gown of pleats ending in rags just off the ground (she floats; no legs), sleeves hanging open, a jewelled belt; in choirs of two to four; a two-claw rake. Hitting it interrupts it |
| Frayfeather Hippogryph | 230 | 15 | 0.9 s | 5 | Moonwood's hippogryphs, in flocks of two to four: a great raptor's head with a hooked beak, a swept crest and antlers, sapphire plumage on the neck and breast, green wings held high, taloned forelegs and a stag's tan hindquarters; a stabbing peck (2.1 m). Hitting it interrupts it |
| Snickerfang Hyena | 130 | 9 | 0.65 s | 3 | The Barrens' pack hunters, in packs of three to five: lanky and sloping, tawny with dark spots, a stiff dark crest down the neck, a black muzzle snarling with white teeth, dark stockings; weak alone, quick, a snapping bite. Hitting it interrupts it |
| Savannah Patriarch | 210 | 14 | 0.8 s | 4 | The Barrens' maned lions, leading the later prides: a golden cat with a great shaggy dark-brown mane of pointed locks running down the spine, a tufted tail, long sabre fangs and hooked claws; a pouncing bite. Hitting it interrupts it |
| Savannah Huntress | 160 | 11 | 0.7 s | 3 | The Barrens' lionesses, in prides of two to four: lean, tawny gold with a browner back and cream belly, sabre-fanged; quick, a pouncing bite. Hitting it interrupts it |
| Stranglethorn Tiger | 190 | 13 | 0.75 s | 4 | The jungle's tigers, in pairs and threes: a lean orange cat striped black, white-bellied, prowling low with long sabre fangs and hooked claws; a pouncing bite. Hitting it interrupts it |
| Frostsaber | 190 | 13 | 0.75 s | 4 | Winterspring's big cats, as Winterspring's frostsabers (2026-12-17): the tiger's body in a pale blue-white coat with slate stripes (`bigcat-frost`). |
| Razorbeak Gryphon | 280 | 17 | 0.95 s | 5 | The Hinterlands' gryphons, round the crags (by the Aerie and the standing stones): eagle before, lion behind, a white shaggy head and great golden beak, brown wings held high in a V; it rears up, wings thrown high, and lunges with beak and talons (a 2 m reach). Can't be interrupted |
| Panther | 150 | 10 | 0.7 s | 3 | The jungle's panthers, in pairs and threes (more further in): a sabre-fanged black cat with a blue sheen, prowling low, quick to close; a pouncing bite and swipe. Hitting it interrupts it |
| Mistvale Gorilla | 240 | 15 | 0.85 s | 4 | The jungle's gorillas, in troops of two or three: a blue-black ape with a colossal hump of shoulders, the small head sunk low before it under a tall crest of fur, a bare grey face of heavy brow, broad flat nose and an underbite of two great tusks; huge long arms shaggy at the forearms, pale knuckled hands; a big swinging punch. Hitting it interrupts it |
| Elder Mistvale Gorilla | 400 | 24 | 1.2 s | 6 | The gorillas' elders, leading the later troops: bigger, charcoal with a silver saddle over the hump and back, a white crest, beard and sideburns; brings both fists down in a slow crushing smash and finishes it whatever you do (poise) |
| Gray Bear | 260 | 16 | 0.85 s | 5 | The snowfields' bears, in pairs and threes: a great brown grizzly, hump-shouldered, snarling, quick for its bulk; a lunging bite. Hitting it interrupts it |
| Diseased Grizzly | 280 | 16 | 0.85 s | 5 | The Plaguelands' diseased bears and Felwood's Angerclaws, in pairs and threes: the grizzly in a sickly mauve-grey coat, crusted with blistered sores and raked down the flanks to the ribs, a little tougher; a lunging bite. Hitting it interrupts it |
| Mountain Yeti | 380 | 22 | 1.25 s | 5 | The snowfields' heavy, in twos and threes: a hulking white-furred ape with a bare blue face, chest and hands, a white beard, long ridged horns swept out sideways; a slow two-fisted smash. Can't be interrupted |
| Blackrock Grunt | 170 | 13 | 0.95 s | 3 | The forest's: hulking grey orcs, barefoot, in a harness of red straps, a great war axe, in warbands with the wolves they keep (the farmstead's squatters later on); an overhead chop (1.6 m). Hitting it interrupts it |
| Blackrock Warlock | 125 | 15 | 1.05 s | 3 | The orcs' warlocks, one in each warband: grey, topknotted, a plaited beard, a crimson-collared plum robe, a bone-headed cane; keep about 9 m back and hurl shadow bolts. Hitting it interrupts it |
| Leper Gnome | 80 | 8 | 0.75 s | 2 | The snowfields': small, sickly green gnomes, all but bald, in olive cloth, a short blade and a scrap of a shield, in gangs; quick and frail, an overhead chop (1.3 m). Hitting it interrupts it |
| Leprous Technician | 85 | 12 | 1 s | 3 | The leper gnomes' engineers, in the later gangs: two tufts of hair, one great yellow lens, white vest and black braces; keep about 9 m back and throw crackling sparks. Hitting it interrupts it |
| Leprous Defender | 170 | 11 | 0.95 s | 3 | The leper gnomes' armoured ones, from the second gang on: sealed in padded red rad suits under a round diving-bell helmet with a glowing green window; tougher and slower, a short sword's diagonal slash (1.4 m). Hitting it interrupts it |
| Riverpaw Gnoll | 110 | 10 | 0.85 s | 2 | The forest's: hunched, spotted hyena-men in ragged olive breeches with a crude cleaver, in packs of their own; an overhead chop (1.5 m). Hitting it interrupts it |
| Riverpaw Mystic | 95 | 13 | 1 s | 3 | The gnolls' shamans, in the later packs: hooded and feathered, keep about 9 m back and call down bolts of lightning. Hitting it interrupts it |
| Riverpaw Brute | 280 | 19 | 1.15 s | 5 | The gnolls' brutes, leading the later packs: bigger, in blue breeches and one steel shoulder, a two-handed iron maul brought down hard (2 m). Can't be interrupted |
| Eldreth Seether | 150 | 12 | 0.85 s | 4 | Moonwood's night elves, in patrols and war bands: quick, silver breastplate and shoulders, violet leggings, a two-bladed glaive swept down across (1.8 m). Hitting it interrupts it |
| Druid of the Fang | 110 | 14 | 1 s | 4 | The night elves' casters, in brown hooded robes with long green hair and a leafy staff, with the sentinels: keep about 9 m back and call down bolts of lightning. Hitting it interrupts it |
| Stormwind City Guard | 170 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Southshore Guard"): a mailed swordsman in the Alliance's blue tabard, an open helm with a blue plume and a kite shield; an overhead cut (1.9 m). Hitting it interrupts it |
| Alliance Archer | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Southshore Archer"): a leather-clad crossbowman in a mail hood and a white and blue tabard; keeps about 9 m back. Hitting it interrupts it |
| Ironforge Mountaineer | 190 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Mountaineer"): a red-bearded dwarf in a green hood and brown leathers, a stone hammer and a round shield; an overhead blow (1.7 m). Hitting it interrupts it |
| Alliance Rifleman | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Rifleman"): a dwarf in tan leathers, a flat cap and goggles, with a long rifle; keeps about 9 m back. Hitting it interrupts it |
| Gnomeregan Guard | 150 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Tinker Guard"): a small, pink-haired gnome in a steel cuirass and goggles, a short sword and a cog of a shield (1.6 m). Hitting it interrupts it |
| Gnomish Mage | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Mage"): a white-haired gnome in violet and gold robes, hurling frost from a wand; keeps about 9 m back. Hitting it interrupts it |
| Darnassus Sentinel | 155 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Sentinel"): the Sentinels: violet leathers, silver shoulders and a two-bladed glaive swept down across (1.9 m). Hitting it interrupts it |
| Druid of the Grove | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Druid"): a brown-hooded druid with a leafy staff, calling down lightning; keeps about 9 m back. Hitting it interrupts it |
| High Elf Guard | 160 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Swordsman"): a tall elf in green and gold, caped, a curved sword (1.9 m). Hitting it interrupts it |
| High Elf Ranger | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Ranger"): the same company's archer, with a recurved bow; keeps about 9 m back. Hitting it interrupts it |
| Exodar Peacekeeper | 190 | 13 | 0.9 s | 6 | The other side's towns and posts (each called after its own, "Astranaar Defender"): a broad, horned draenei in blue and brown, with a glowing mace (2.1 m). Hitting it interrupts it |
| Draenei Anchorite | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Anchorite"): a draenei in pale blue robes, calling down light from a crystal staff; keeps about 9 m back. Hitting it interrupts it |
| Orgrimmar Grunt | 170 | 14 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Grunt"): a bare-chested orc under great red spiked shoulders, a broad axe brought down hard (1.9 m). Hitting it interrupts it |
| Horde Shaman | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Shaman"): an orc in a grey wolf's hide, calling down lightning with a bone-headed staff; keeps about 9 m back. Hitting it interrupts it |
| Sen'jin Watcher | 155 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Watcher"): a blue troll with a red mohawk and a tall wooden shield; a long, narrow chop (2.2 m). Hitting it interrupts it |
| Horde Headhunter | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Headhunter"): a troll who throws axes; keeps about 8 m back. Hitting it interrupts it |
| Bluffwatcher | 215 | 16 | 1.1 s | 6 | The other side's towns and posts (each called after its own, "Astranaar Brave"): a huge brown Tauren in tribal straps, a double-headed axe swung in both hands (2.1 m). Hitting it interrupts it |
| Tauren Spiritwalker | 145 | 13 | 1 s | 6 | The other side's towns and posts (each called after its own, "Astranaar Spiritwalker"): a pale Tauren in hides and feathers, calling down lightning with a totem; keeps about 9 m back. Hitting it interrupts it |
| Deathguard | 170 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Deathguard"): a pale Forsaken in a dark purple hood and mail, a sword and a shield (1.9 m). Hitting it interrupts it |
| Forsaken Apothecary | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Apothecary"): a Forsaken in spiked shoulders and an apron, throwing flasks; keeps about 9 m back. Hitting it interrupts it |
| Silvermoon Guardian | 170 | 13 | 0.9 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Guardian"): a blood elf in red and gold leathers, a curved blade and a gold shield (1.9 m). Hitting it interrupts it |
| Blood Elf Magister | 115 | 13 | 1 s | 5 | The other side's towns and posts (each called after its own, "Astranaar Magister"): a blood elf in red robes, hurling fire from a staff; keeps about 9 m back. Hitting it interrupts it |
| Moonkin | 240 | 15 | 0.95 s | 5 | Moonwood's moonkin, in roosts: great pear-shaped owlbeasts on short legs, tan with a dark mantle hung with skulls, a cream belly of scaled feathers, a hooked yellow beak and tall antlers; wings hung with long white-tipped feathers, raking with the talons of both hands (3.1 m to the antler tips). Hitting it interrupts it |
| Primitive Owlbeast | 360 | 20 | 1.05 s | 7 | The Hinterlands' owlbeasts: the moonkin's body drawn bigger (3.6 m to the antler tips) in the Hinterlands' red and black, as Classic's Primitive and Vicious Owlbeasts: a blue-black mantle, face and antlers, flame-red arms and legs, a gold-to-orange belly, bone-white charms. A heavier, slower two-talon rake; hits barely shift it. Hitting it interrupts it |
| Moonkin Oracle | 150 | 15 | 1.05 s | 4 | The moonkin's oracles, blue and pale cyan with teal antlers and glowing charms, a moon orb in each hand, in the later roosts: keep about 9 m away and call down moonfire. Hitting it interrupts it |
| Bleakheart Satyr | 150 | 12 | 0.8 s | 4 | Felwood's Bleakheart satyrs, in covens: red, a brown pelt over the shoulders and goat legs, a beard to the breastbone, ringed horns swept back, great clawed hands, raking with both (2.8 m to the horn tips). Hitting it interrupts it |
| Imp | 80 | 11 | 0.85 s | 3 | Small pale-grey demons with long ridged horns swept back, broad ears and a grin of little teeth, their legs wreathed in yellow fire and a flame in one hand; in Felwood's later covens, by the satyrs' fel circle (a hellcaller with them, or a pack on their own): keep about 9 m away and throw firebolts. Hitting it interrupts it |
| Bleakheart Hellcaller | 115 | 14 | 1 s | 4 | The satyrs' casters, grey-white in a violet pelt, in the later covens: keep about 9 m away and hurl fireballs. Hitting it interrupts it |
| Dryad | 120 | 13 | 0.9 s | 4 | Moonwood's dryads, in glades: green-skinned maidens to the waist on a dappled fawn's body, red hair, little antlers, long ears, a top of autumn leaves, slim grey legs. Keeps about 9 m away and throws spears. Hitting it interrupts it |
| Dreadlord | 640 | 26 | 1 s | 9 | A dreadlord, one of the Legion's nathrezim lords, in Felwood, each with felguards at his command: tall and lean, great violet bat's wings held high, long horns swept back from a gaunt pale lilac face with glowing green eyes and fangs, long pointed ears; dark teal plate (huge spiked pauldrons with green gems, a high collar, bracers), a violet tabard with a skull, goat legs on cloven hooves. Rakes with long claws, both hands (2.5 m). Shrugs off most knockback; hitting him doesn't interrupt him |
| Felguard | 420 | 24 | 1.2 s | 6 | A felguard, the Burning Legion's foot soldier, Felwood's to come and by Felwood's fel circle for now: a tall, athletic blue demon (a tall waist plate up to his pecs) with glowing green eyes, a crest of red horns and two great spines rising behind his head, in blood-red plate trimmed in jagged gold (a huge spiked pauldron, spiked knees, flared greaves); a great axe brought down two-handed (2.4 m, a wide arc). Shrugs off most knockback; hitting him doesn't interrupt him |
| Succubus | 130 | 12 | 0.8 s | 4 | A succubus of the Burning Legion, in Felwood: a dark bob, small ringed horns, bat wings, a dark laced corset, plated shins on cloven hooves and a barbed tail; a long whip cracked down across from her shoulder (2.6 m, a narrow arc). Hitting it interrupts it |
| Twilight Avenger | 160 | 13 | 0.9 s | 3 | The Twilight's Hammer's fighters (our Twilight's Hammer), in Silithus, Searing Gorge, Blackrock Depths and Blackfathom: night elves with violet plaits, flame-red leathers and pointed shoulders, a spiked mace and a long pale shield, 1.45 m |
| Twilight Geomancer | 110 | 15 | 1.05 s | 3 | The Twilight's Hammer's casters, beside the zealots and in Darkshore: the risen dead in a wide violet robe with blue-grey panels, a headband and tall shoulders framed in gold horns: keep about 9 m away and throw fireballs. Hitting one interrupts it |
| Shadow Council Warlock | 115 | 15 | 1.05 s | 4 | The Shadow Council's warlocks (our Shadow Council), in Felwood, often by the Fel Circle: orc women in a brown hood, a dark bodice, blades of gold at the shoulder and a yellow and orange robe, a claw-headed wand in hand: keep about 9 m away and hurl shadow bolts. Hitting it interrupts it |
| Shadowsworn Enforcer | 150 | 12 | 0.85 s | 5 | The Shadow Council's heavies: orcs with a red topknot and a beard to the breast, great shoulders of quilted hide, rust-red breeches and black boots, swinging a mace. Hitting it interrupts it |
| Bleakheart Shadowstalker | 125 | 11 | 0.75 s | 4 | The satyrs' rogues, white in a magenta pelt, in the later covens: quick, stabbing with the claws of both hands. Hitting it interrupts it |
| Thistlefur Avenger | 230 | 15 | 1 s | 4 | Moonwood's furbolgs, in dens: great shaggy brown bear-folk, the head low between the shoulders, blue feathers behind the ears, a necklace of teeth and a stone-headed club, brought down overhead (1.9 m). Hitting it interrupts it |
| Deadwood Warrior | 230 | 15 | 1 s | 4 | Felwood's corrupted furbolgs, as Felwood's Deadwood tribe (2026-12-17): the Ravager in olive fur with orange feathers (`furbolg-deadwood`). |
| Thistlefur Totemic | 140 | 14 | 1.05 s | 4 | The furbolgs' shamans, a crest of feathers and a totem staff with a green crystal, in the later dens: keep about 9 m away and hurl lightning. Hitting it interrupts it |
| Young Threshadon | 300 | 18 | 1.05 s | 5 | The long-necked swimmers of Darkshore (teal, an orange crest), Dustwallow (olive, a rust crest) and Loch Modan (green, a violet crest), as WoW's threshers and threshadons, come up on the shore on four webbed legs: the neck draws back, jaws wide, and whips down 2.4 m in front of them. Can't be interrupted |
| Scarab | 140 | 11 | 0.85 s | 3 | Zul'Farrak's, Dire Maul North's (black, red flames) and Lower Blackrock Spire' (yellow, blue) beetles, as WoW's Scarabs, Carrion Swarmers and Spire Scarabs: a high domed shell in two wing cases, six bladed legs, hooked jaws. Rears up and stamps both front legs down, 1.6 m |
| Earthen Stonebreaker | 230 | 17 | 1 s | 4 | Uldaman's stone dwarves, as WoW's Earthen: a living statue in cracked grey stone, bald with a blue gem at the brow, a rust beard, carved bracers and belt, a white stone maul brought down in one swing. Hard to push back |
| Winterskorn Warrior | 250 | 17 | 1 s | 5 | Northrend's half-giants, as WoW's vrykul: a bare-chested red-bearded Viking half as tall again as a man, a bound topknot and a braided beard, crossed straps, fur-capped shoulders and boots, a bearded axe and a round plank shield. A heavy chop, 2.2 m |
| Winterskorn Shield-Maiden | 210 | 15 | 0.85 s | 4 | The vrykul's shield-maidens: tall and lean in a laced brown leather cuirass and tassets, a red stripe down each cheek, fair hair in a high tail, a broadsword and a round red shield. Quicker than the men, 2.1 m |
| Winterskorn Rune-Seer | 170 | 16 | 1.05 s | 4 | The vrykul's casters: a white beard braided to the belt, a tan robe with a strip of bronze runes, one tattooed shoulder bare, rings of blue light about the fists. Keep about 9 m away and hurl lightning. Hitting them interrupts the cast |
| Vargul Slayer | 280 | 19 | 1.15 s | 5 | Vrykul raised by the Scourge, as WoW's vargul: stooped, grey-violet and mottled, horned and tusked, an ember burning behind the ribs, a great notched axe swung in both hands, 2.4 m |
| Kvaldir Raider | 240 | 16 | 1 s | 5 | The drowned vrykul of the mists, as WoW's Kvaldir: pale sea-green, hair and beard of weed, barnacled straps, a corroded axe. 2.2 m |
| Wooly Mammoth | 440 | 21 | 1.15 s | 6 | Northrend's mammoths: a domed head with a topknot, a ridged trunk to the ground, great curling tusks, brown fur hung in skirts over grey legs. Leave you be until attacked; a swing of the tusks, 3.3 m |
| Wooly Rhino Bull | 380 | 20 | 1.05 s | 6 | The rhinos of the tundra and the basin, as WoW's: a mountain of pale fur over blue hide, the head near the ground, a great upswept horn and bony plates up the brow and neck. Hostile; a hook of the horn, 2.9 m |
| Shoveltusk Stag | 260 | 16 | 0.95 s | 5 | The fjord's moose, as WoW's Shoveltusks: black and shaggy with pale hindquarters, a mask of bleached bone rising into broad antlers, two shovel-ended tusks. Leave you be until attacked; a toss of the head, 2.3 m |
| Lake Frenzy | 120 | 11 | 0.7 s | 3 | The lakes' and rivers' biting fish, as WoW's frenzies: teal over orange, spiny fins like fans, a lure over an underslung jaw of teeth. In the water only: it comes for you if you wade in and gives you up once you're out (gold in the south, coral in Zangarmarsh) |
| Ravenous Jaws | 270 | 18 | 0.9 s | 6 | The sharks off Onslaught Harbor: mauve above, white below, the hammer head with a yellow eye at each end. In the water only, as the frenzies |
| Lagoon Eel | 170 | 13 | 0.75 s | 4 | Outland's lake eels: long and blue, a pink fin down the back (pale and shimmering in Terokkar). In the water only, as the frenzies |
| Lion Seal | 240 | 16 | 0.95 s | 6 | The fjord's lion seals: grey and tusked, hauled up on two clawed flippers, a mane of green spines. They keep to the shore |
| Eye of Culuthas | 300 | 20 | 1.05 s | 7 | A floating eye, as Netherstorm's Eye of Culuthas: a slate-blue lump with a crown of spikes, small eyes on stalks, a wide mouth of yellow teeth and dangling feelers (red at Death's Watch). Drifts off the ground; can't be interrupted |
| Deranged Indu'le Villager | 260 | 17 | 0.95 s | 6 | Tuskarr of Indu'le, driven mad: a walrus on two short legs, brown and stout, long tusks under a pale moustache, a bone blade |
| Wooly Rhino Calf | 150 | 10 | 0.85 s | 3 | The young of the rhinos (Nagrand's clefthoof the same), small beside the herd. Leave you be until attacked |
| Mammoth Calf | 170 | 11 | 0.9 s | 3 | The mammoths' young, with stubs for tusks. Leave you be until attacked |
| Shoveltusk Calf | 140 | 10 | 0.85 s | 3 | The shoveltusks' young. Leave you be until attacked |
| Arctic Grizzly Cub | 130 | 10 | 0.75 s | 3 | Dragonblight's white bear cubs. Leave you be until attacked |
| Converted Hero | 260 | 18 | 0.95 s | 7 | Icecrown's fallen champions, risen for the Scourge: a Blood Elf Paladin's red and gold, a green-lit blade |
| Agitated Orc Spirit | 170 | 14 | 0.95 s | 4 | The restless dead of Nagrand's Ring of Blood: an Orc, blue and see-through, axe in hand |
| Wandering Shadow | 170 | 14 | 0.85 s | 5 | A shadow with claws and no legs, dark smoke with pale eyes: Wintergrasp's, the Ghostlands' and Zul'Drak's |
| Iron Rune Steelguard | 280 | 17 | 1.1 s | 5 | The iron dwarves, as WoW's: broad as a door in black runed plate, iron-grey skin, a great silver beard. A hammer blow, 1.4 m |
| Iron Rune Stonecaller | 150 | 16 | 1.05 s | 4 | The iron dwarves' casters: the same broad iron body, brown-bearded, lightning in its fist. Keep about 9 m away and hurl lightning. Hitting them interrupts the cast |
| Drakkari Warrior | 170 | 14 | 0.9 s | 4 | Zul'Drak's ice trolls, as WoW's Drakkari: hulking and stooped, long heavy arms, vivid blue skin, a blue crest, tusks, purple and teal armour, a spiked mace and a shield. A chop, 2.3 m
| Drakkari Oracle | 135 | 15 | 1.05 s | 4 | Zul'Drak's troll seers: the Drakkari's hulking stoop in a pale robe, an orange crest, bronze bands. Keep about 9 m away and throw frost. Hitting them interrupts the cast |
| Snowdrift Jormungar | 260 | 17 | 1 s | 5 | The snowfields' burrowing worms, as WoW's jormungar: an orange ribbed belly under violet plates, spines down the back, pale tusks round the maw. A lunge, 2.7 m
| Sapphire Hive Wasp | 110 | 10 | 0.7 s | 3 | The basin's Sapphire Hive: the desert's Stinger in deep blue and violet, bigger, always on the wing. A quick sting, 2 m |
| Spore | 105 | 11 | 0.85 s | 3 | Howling Fjord's Spores of Vibrant Glade, as WoW's: a burr of long thorns adrift at chest height, yellow at the crown through orange to red, gold motes round it. Rears back and throws itself at you, 1.5 m. Hitting it interrupts it |
| Scourged Flamespitter | 175 | 17 | 1.05 s | 5 | Borean Tundra's, by Valiance Keep, as WoW's winged nerubians: a red-orange face with green eyes under a mane of bristles, two thick curled forelegs, torn olive wings hung with long black claws. Always in the air; spits a fireball, 9 m. Hitting it interrupts it |
| Niffelem Frost Giant | 780 | 32 | 1.45 s | 8 | The Storm Peaks' frost giants, an elite: grey-blue skin, a great blue beard, swept horns, an iron helm and hide kilt. Hostile; a slow overhead blow, 3 m. Grizzly Hills' Runed Giants, and Howling Fjord's Stone Giants among the Cliff Giants, are WoW's own: brown stone with firs growing off their backs, bushes and dead roots over a square jaw, blue eyes. Always alone, never a pack
| Ice Elemental | 330 | 20 | 1.25 s | 6 | Boulders of clear ice held in the air by a cyan light, as WoW's ice elementals: the Rock Elemental frozen. Shrug off blows as they swing; an overhead blow, 2.3 m |
| Magnataur Alpha | 560 | 25 | 1.25 s | 7 | Northrend's mammoth-centaurs, an elite: an ogre's bare chest rising out of a shaggy blue-grey body on four pillar legs, two great tusks curling from the jaw, a pale mane, iron-spiked bracers, a boulder bound to a tree for a maul. Hostile; a heavy chop, 3 m. Always alone, never a pack |
| Anub'ar Warrior | 260 | 17 | 0.95 s | 5 | The spider-folk of Azjol-Nerub, as WoW's nerubians: a plated abdomen slung between six long jointed legs, an upright armoured torso with two clawed arms, a crested head with mandibles and four green eyes. A rake of the claws, 2.3 m |
| Vicious Geist | 130 | 12 | 0.7 s | 3 | The Scourge's leapers, as WoW's geists: a gaunt crouched corpse in a sack hood with one torn eyehole, a hangman's noose trailing to its knees, bandaged arms, long claws. Quick, and hunts in packs; a swipe, 1.8 m |
| Val'kyr Battle-maiden | 230 | 19 | 1.05 s | 6 | The Lich King's choosers of the slain, as WoW's Val'kyr: an armoured woman in a winged helm that hides her eyes, hovering on great pale feathered wings, cold fire round her hands and feet. Keep about 9 m away and hurl shadow. Hitting them interrupts the cast |
| Snowfall Glade Wolvar | 170 | 14 | 0.85 s | 4 | Northrend's wolverine-folk, as WoW's wolvar: squat and thick-armed, badger-striped, fangs bared, under vast stitched leather pauldrons, a belt of teeth and a bone-tipped spear. A thrust, 2.2 m |
| Mistwhisper Oracle | 140 | 16 | 1.05 s | 4 | The frog-folk's bigger cousins, as WoW's gorlocs: nearly all mouth, round glowing eyes, long fin ears and whiskers, webbed claws on long arms, a lizard's tail. Keep about 9 m away and call lightning. Hitting them interrupts the cast |
| Proto-Drake | 420 | 21 | 1.05 s | 6 | The first dragons, as WoW's proto-drakes: glacial blue, walking on the knuckles of its wings, slabs of armour down a thick low back, a blunt head with an underslung jaw bristling with tusks. Hostile; a bite, 3.4 m. Always alone, never a pack |
| Bonechewer Backbreaker | 210 | 17 | 0.95 s | 5 | The orcs who drank the pit lord's blood, as WoW's fel orcs: skin gone red, spikes of bone burst through back and arms, tusks, burning eyes, dark red plate on the shoulders, a hooked axe. Hits hard and doesn't flinch; an axe chop, 2.1 m |
| Bonechewer Evoker | 165 | 18 | 1.05 s | 5 | The fel orcs' warlock: the same red orc in a purple robe and a collar of leaves, bone spikes through the cloth, green fire in both hands. Keep about 9 m away and throw fire. Hitting them interrupts the cast |
| Sunfury Guardsman | 180 | 15 | 0.8 s | 4 | Kael'thas's soldiers, as WoW's blood elves: tall and lean, long upswept ears, green-lit eyes, pale gold hair, red plate edged in gold with winged shoulders, a curved sword and a tall shield. Quick; a sword cut, 1.9 m |
| Sunfury Magister | 135 | 16 | 1.05 s | 4 | The blood elves' magisters: a long red and gold robe with a high collar, flame-red hair, gold spines at the shoulder, a bladed staff. Keep about 9 m away and throw fire. Hitting them interrupts the cast |
| Illidari Shadowstalker | 200 | 14 | 0.65 s | 6 | Illidan's pupils, as WoW's demon hunters: bare to the waist and blindfolded, dark tattoos over chest and arms, horns coming, long pale hair, a dark skirt worked in gold, a flaming crescent glaive in each hand. Fast; a sweep of both glaives, 2 m |
| Sethekk Guard | 160 | 14 | 0.85 s | 4 | Terokkar's bird-folk, as WoW's arakkoa: stooped under a mantle of green feathers and a long skirt, a great hooked beak, a crest of orange quills, red clawed hands, a curved blade. A slash, 1.9 m |
| Skettis Windwalker | 130 | 16 | 1.05 s | 4 | The arakkoa's sorcerers: the same stooped bird in violet feathers with a white crest and gold shoulder-horns, light at the claws. Keep about 9 m away and call lightning. Hitting them interrupts the cast |
| Ethereal Plunderer | 170 | 14 | 0.8 s | 4 | Traders and thieves of the Nether, as WoW's ethereals: a body of violet light held in by wrappings, a wound cowl with no face in it, spiked plate shoulders, a curved blade in each hand. A double cut, 1.9 m |
| Ethereum Nullifier | 140 | 16 | 1.05 s | 4 | The ethereals' mages: blue light in dark red wrappings, a long skirt, a staff. Keep about 9 m away and hurl shadow. Hitting them interrupts the cast |
| Murkblood Raider | 185 | 15 | 0.95 s | 4 | Draenei the orcs' red mist broke, as WoW's Broken: hunched and violet-skinned, feelers for a beard, a knobbed brow, two-toed feet, heavy grey plate on the arms, a notched cleaver. A chop, 2 m |
| Murkblood Oracle | 145 | 16 | 1.05 s | 4 | The Broken's seers: a tan hood and kilt, bound forearms, a staff with a violet crystal in its claws. Keep about 9 m away and call lightning. Hitting them interrupts the cast |
| Gan'arg Tinkerer | 120 | 11 | 0.8 s | 3 | The Legion's mechanics, as WoW's gan'arg: squat and long-armed under a pale hood with lappets down to the belt, one arm swapped for a metal claw lit with fel, a hammer in the other. A knock with the hammer, 1.7 m |
| Mo'arg Doomsmith | 330 | 20 | 1.15 s | 6 | The gan'arg's masters, as WoW's mo'arg: a great pale belly on short legs, goggles, a claw for one hand and a drill for the other, fel vials along the shoulder. Slow and heavy; a blow of the drill, 2.5 m |
| Fear Fiend | 340 | 21 | 1.1 s | 6 | Horned and winged demons with a second mouth, as WoW's terrorfiends: green hide, ragged wings held high, knotted bronze on the shoulders, and across the belly a glowing maw with eyes above it. A swipe of the claws, 2.8 m |
| Unstable Voidwraith | 190 | 15 | 0.85 s | 5 | The void given long arms, as WoW's voidwraiths: a gaunt indigo-black torso cracked with light, white eyes, hooked fingers to the ground, and below the ribs only trailing shreds. A rake, 2.4 m |
| Crystal Flayer | 200 | 16 | 0.85 s | 5 | Blade's Edge's crystal-eaters, as WoW's rock flayers: grey and hunched on long hind legs, scythes for forearms, blue crystals sprouting from the back, a round mouth of teeth. A cut with both scythes, 2.2 m |
| Fungal Giant | 400 | 21 | 1.25 s | 6 | Zangarmarsh's walking caps, as WoW's fungal giants: a violet mushroom for a head with a fringe of gills for a mouth, blue flesh, pale spore sacs over the shoulders, root-fingered hands to the knee. Slow; a heavy swing, 3.2 m |
| Raging Colossus | 460 | 23 | 1.35 s | 7 | Rock and crystal got up and walking, as WoW's colossi: black boulders fitted into a giant's shape, stone spines up from the shoulders, teal crystal glowing in the joints. Slow; a two-fisted blow, 2.8 m |
| Quillfang Ravager | 170 | 15 | 0.8 s | 4 | Hellfire's worst neighbour, as WoW's ravagers: a horse's head full of fangs on an upright neck of plates, four stilted scythe legs, a mane of black quills down the back. Quick; a bite, 2 m |
| Hulking Helboar | 190 | 15 | 0.9 s | 4 | Boars the fel got into, as WoW's helboars: raw red hide going black at the legs, long black spines raked back off the shoulders, four tusks, a purple snout. A toss of the head, 2.2 m |
| Clefthoof Bull | 430 | 21 | 1.15 s | 6 | Nagrand's great shaggy herds, as WoW's clefthoofs: a rhinoceros's bulk under brown wool, ridge on ridge of horn down the neck, a blunt nose-horn. Leave them be and they'll do the same; a toss of the head, 3.4 m |
| Talbuk Stag | 180 | 14 | 0.95 s | 4 | Nagrand's antelope, as WoW's talbuks: grey-violet and dark-striped, a white ruff to the knee, two ringed horns swept up and back. Leave them be and they'll do the same; a butt, 2 m |
| Wild Elekk | 460 | 22 | 1.2 s | 6 | The draenei's elephants, as WoW's elekks: blue-grey, two straight horns standing off the brow and two tusks sweeping forward, fin-like ears, a short trunk. Leave them be and they'll do the same; a sweep of the tusks, 3.3 m |
| Windroc Hunter | 130 | 12 | 0.75 s | 3 | Nagrand's eagles, as WoW's windrocs: brown, white-headed, yellow-beaked, always on the wing. A stab of the beak, 1.8 m |
| Warp Stalker | 185 | 15 | 0.8 s | 4 | Lizards that step through the air, as WoW's warp stalkers: pale blue scales banded dark, a fan of violet spines from brow to tail, a wide mouth. A snap, 2.2 m |
| Nether Ray | 150 | 13 | 0.85 s | 4 | Things that swim in the Nether, as WoW's nether rays: a violet shell of overlapping plates open at the front, a small fanged head peering out of it, dark fins, a tail with three bulbs. Always in the air; a bite, 1.9 m |
| Netherwing Drake | 420 | 21 | 1.05 s | 6 | Deathwing's eggs, hatched in the Nether, as WoW's nether drakes: teal scales, violet wings, a fan of tall horns off the skull and blades down the neck, white eyes. Hostile; a bite, 2.9 m |
| Sporebat | 110 | 10 | 0.75 s | 3 | Zangarmarsh's drifters, as WoW's sporebats: a teal hood of flesh spotted with yellow, two orange eyes, broad fins for wings, a long violet tail that branches and ends in glowing bulbs. Always in the air; a nip, 1.7 m |
| Marsh Walker | 230 | 16 | 0.95 s | 5 | Stilt-legged grazers of the lakes, as WoW's marsh walkers: a small striped body high on four banded legs, a crown of feelers, two glowing sacs slung underneath. Leave them be and they'll do the same; a peck, 2.5 m |
| Royal Teromoth | 105 | 10 | 0.75 s | 3 | Terokkar's great moths, as WoW's teromoths: a cream-furred body, combed antennae, a horn on the brow, blue wings veined dark and edged yellow. Always in the air; a bite, 1.6 m |
| Mire Hydra | 400 | 20 | 1.1 s | 6 | Three heads on one bad temper, as WoW's hydras: Aku'mai's body in marsh green and yellow. Hostile; a bite, 3.5 m |
| Core Hound | 330 | 20 | 1 s | 6 | A rare elite's body only, as WoW's core hounds: two heads on one plated bulk of black rock, molten in the cracks, its back on fire. A bite, 2.4 m |
| Colossus of Zora | 340 | 21 | 1.1 s | 6 | A rare elite's body only, as WoW's silithid colossi: a humped, banded carapace over a hooked snout, two scythes held out before it, six spikes for legs. A slash, 2.5 m |
| Mana Wyrm | 130 | 12 | 0.8 s | 4 | As WoW's mana wyrms, a finned ribbon of a dragon ending in one great coil: violet in Netherstorm (Nether Beasts, Phase Hunters), teal in Dragonblight (Arcane Wyrms). Always in the air; a bite, 1.8 m |
| Anubisath Guardian | 360 | 22 | 1.15 s | 6 | A rare elite's body only, as WoW's anubisaths: a jackal-headed colossus of black stone in a white headcloth and gold. A blow, 3 m |
| Eredar Deathbringer | 340 | 21 | 1.05 s | 6 | A rare elite's body only, as WoW's man'ari: brick red and bare-chested, a crest of bone, violet steel on shoulders and arms, cloven hooves. A blow, 2.6 m |
| Sunblade Dragonhawk | 150 | 13 | 0.8 s | 4 | The blood elves' own beasts, as WoW's dragonhawks: a serpent's body in magenta with a golden belly, a hawk's beak and crest, two pairs of violet and blue wings. Always in the air; a bite, 1.9 m |
| Frostbrood Destroyer | 520 | 24 | 1.15 s | 7 | The Lich King's dragons, as WoW's frost wyrms: bones and frayed wing leather raised off Dragonblight's floor, blue fire in the ribs and the skull. Hostile; a bite, 3.7 m |
| Tempest Revenant | 230 | 17 | 0.9 s | 5 | A storm that put on armour, as WoW's revenants: a hooded helm and great pauldrons with lightning where the body should be. Quick for its size; a chop, 2.2 m |
| Brittle Revenant | 300 | 19 | 1.15 s | 5 | A revenant of the frozen rock, as WoW's: broken stone and ice in old plate, slow and hard to knock about. A chop, 2.4 m |
| Seething Revenant | 230 | 18 | 1 s | 5 | A revenant of the hot vents, as WoW's: a furnace burning inside black plate. A chop, 2.4 m |
| Water Revenant | 230 | 17 | 1 s | 5 | A revenant of the lakes, as WoW's water revenants: a wave held in plate. A chop, 2.4 m |
| Death Knight Initiate | 260 | 19 | 0.95 s | 5 | The Lich King's knights, as WoW's initiates of Acherus: a dark hood with cold eyes in it, spiked slabs of pauldron, a bronze skull at the belt, a wide runeblade. Hits hard and doesn't flinch; a chop, 2.2 m |
| Frosthorn Ram | 190 | 14 | 0.95 s | 4 | The rams of the fjord and the peaks, as WoW's Frosthorns: white and shaggy, with violet ringed horns curled right round and out past the jaw. Leave them be and they'll do the same; a butt, 2 m |
| Agam'ar | 210 | 15 | 0.95 s | 4 | The quillbacks' boars in Razorfen Kraul, as WoW's Agam'ar: rust-brown, a blue-black crest, steel strapped over brow, back and haunches. A hooking toss of the tusks, 1.8 m. Can't be interrupted |
| Imperial Eagle | 130 | 11 | 0.75 s | 3 | Northrend's eagles, in each zone's colours: cream (the Storm Peaks' Stormcrests), brown with a white head (Grizzly Hills' Imperial Eagles, Howling Fjord), dark brown (Sholazar's Goretalon Rocs), black with oil (Borean Tundra's hawks). Always in the air; a snap of the beak, 1.7 m |
| Auchenai Vindicator | 230 | 17 | 0.95 s | 5 | The draenei who stayed with their dead and lost their wits, as WoW's Auchenai: a broad blue man on hooves, a horned plate for a brow, feelers for a beard, a brown and gold robe with a blue front, a mace alight. Doesn't flinch; a chop, 2.1 m |
| Auchenai Soulpriest | 165 | 18 | 1.05 s | 5 | The crypts' priests, as WoW's: a slight blue woman with ram's horns in a sky-blue robe edged white, a crystal staff, shadow about one hand. Keep about 9 m away and throw shadow. Hitting them interrupts the cast |
| Wretched Bruiser | 130 | 12 | 0.7 s | 4 | Blood elves starved of magic, as WoW's Wretched: chalk pale, gaunt, bent nearly to the floor, black claws, green crystals through the skin. Quick and frail; a claw, 1.6 m |
| Durnholde Sentry | 200 | 15 | 0.85 s | 4 | Blackmoore's garrison, as WoW's Durnholde guards: a steel breastplate over mail, blue shoulders, steel boots, red whiskers. A sword cut, 2 m |
| Spiteful Temptress | 330 | 20 | 1 s | 6 | The Legion's priestesses of war, as WoW's shivarra: tall, blue, six arms with a blade in each, a towering crown with green fire in it. Wide cuts; 2.6 m |
| Unbound Devastator | 330 | 22 | 1.1 s | 6 | Winged captains of the Legion, as WoW's doomguards: blue-black, on hooves, dark plate edged with gold, a green stone on the breast. Hits hard and doesn't flinch; a chop, 3 m |
| Tempest-Forge Peacekeeper | 340 | 21 | 1.2 s | 6 | The naaru's guardians turned to Kael'thas's work, as WoW's: plates of carved stone held in the air round a star, winged shoulders, crystal elbows; blue in the keeps, orange in the Arcatraxx, green at the Terraces. Slow and hard to knock about; a blow, 2.8 m |
| Greater Bogstrok | 240 | 16 | 0.95 s | 5 | The pens' crab-men, as WoW's bogstrok: pointed legs, one claw as big as the rest of them, spiny shoulders, orange feelers. Hard shells; a pinch, 2.1 m |
| Underbog Lurker | 260 | 17 | 1.1 s | 5 | The bog on its feet, as WoW's Underbog Lurkers: a hunched heap of root and moss with fungus grown over it. Slow; a blow, 2.3 m |
| Fen Ray | 180 | 14 | 0.85 s | 4 | Dark blue rays that walk on the tips of their long arms, as WoW's fen rays: a tall hollow back, a yellow light through the belly, a gaping mouth between two sickles, a whip of a tail. A bite, 1.9 m |
| Underbat | 150 | 12 | 0.75 s | 4 | Eyeless green flyers, as WoW's Underbats: a long neck curled over a hood of skin lit pink and orange from inside, thin arms, two dangling legs. Always in the air; a bite, 1.8 m |
| Tempest-Forge Patroller | 190 | 15 | 0.95 s | 5 | An orchid on the move, as WoW's frayers: three broad speckled petals round a horned throat, two thorny arms, roots like claws. A lash, 2.1 m |
| Protean Horror | 200 | 15 | 0.85 s | 5 | What the prison was built to hold, as WoW's Protean Horrors: a legless trunk dragged on two strong arms, three tails behind, a head that's all mouth under a crest of horn. A bite, 1.9 m |
| Death Watcher | 320 | 20 | 1.1 s | 6 | A head and nothing else, as big as a cart, as WoW's Death Watchers: slabs of shell over the brow, one great eye among small ones, a wide grin of long teeth, tentacles hanging. Green, violet and tan. A bite, 2.4 m |
| Shattered Hand Warhound | 200 | 14 | 0.75 s | 4 | The fel orcs' hounds, as WoW's Warhounds: black and shaggy, a mask and collar of spiked bone, a red saddle. A bite, 1.8 m |
| Infinite Saboteur | 210 | 16 | 0.9 s | 5 | Dragonkin from the wrong end of time, as WoW's Infinite flight: the dragonspawn in black scale split by pale lightning, dark steel for its gold. A cut, 2.2 m |
| Infinite Chronomancer | 165 | 17 | 1.05 s | 5 | The Infinite flight's casters: the hooded wyrmkin in the same black. Keep about 9 m away and throw shadow bolts. Hitting them interrupts the cast |
| Ymirjar Warrior | 270 | 19 | 0.95 s | 6 | King Ymiron's chosen dead, as WoW's Ymirjar: vrykul gone blue-grey, in black iron and wolf fur, horns on the helm. Hits hard and doesn't flinch; a chop, 2.3 m |
| Ymirjar Necromancer | 190 | 19 | 1.05 s | 6 | The Ymirjar's seers, as WoW's: tall dead women in dark robes and bone. Keep about 9 m away and throw shadow. Hitting them interrupts the cast |
| Titanium Siegebreaker | 290 | 19 | 0.95 s | 6 | The vrykul as the titans first made them, as WoW's iron vrykul: men of dark riveted metal with a light behind the eyes. Slow to hurt, never flinches; a blow, 2.3 m |
| Unrelenting Construct | 280 | 18 | 1.15 s | 6 | The titans' caretakers, as WoW's constructs: square-cut stone with runes alight in the breast, great fists. Slow and hard to knock about; a blow, 2.7 m |
| Dark Rune Giant | 480 | 24 | 1.4 s | 8 | Loken's iron giants, as WoW's Dark Rune Giants: a tower of black plate with a furnace showing at the seams. Always alone; a slow overhead blow, 3.8 m |
| Anub'ar Crusher | 420 | 23 | 1.25 s | 8 | The nerubians' living rams, as WoW's Anub'ar Crushers: a great split teal shell as tall as a cart, two violet shields beside a low horned head, four legs on black hooves. Always alone; a wide stamp, 3.1 m |
| Forgotten One | 340 | 21 | 1.15 s | 7 | The old gods' servants, as WoW's Faceless Ones: a wall of grey-violet flesh with no face, feelers where the mouth should be, one arm a trunk of tentacles. Always alone; a sweep, 2.8 m |
| Drakkari Earthshaker | 330 | 21 | 1.1 s | 6 | The Drakkari's dire trolls, as WoW's: twice a troll's width, white-furred shoulders, long tusks, fists like boulders. Doesn't flinch; a blow, 2.7 m |
| Plague Walker | 360 | 21 | 1.2 s | 7 | Scourge giants sewn from flesh, as WoW's Plague Walkers: a long stooped body, skin split over the bone, one arm longer than the other. Always alone; a swing, 3 m |
| Argent Lightwielder | 230 | 17 | 0.85 s | 5 | Argent Crusade's champions, as WoW's: silver plate, a white tabard with the gold sun, a mace and shield. A blow, 2 m |
| Argent Priestess | 170 | 17 | 1.05 s | 5 | The Crusade's confessors, as WoW's: white robes edged gold, a hood back, a staff with the sun on it. Keep about 9 m away and throw holy fire. Hitting them interrupts the cast |
| Soulguard Reaper | 260 | 20 | 0.95 s | 6 | The Forge of Souls' harvesters, as WoW's Soulguard Reapers: a hooded thing in torn dark plate, a scythe longer than you. Wide cuts; 2.5 m |
| Centrifuge Construct | 300 | 19 | 1.1 s | 6 | The Oculus's engines, as WoW's Centrifuge Constructs: rings and plates of blue and violet metal turning round a bright core. Slow and hard to knock about; a blow, 2.5 m |
| Ruins Dweller | 210 | 17 | 0.8 s | 6 | Eck's brood in Gundrak's drowned halls, as WoW's Ruins Dwellers: a banded lizard on two legs, more than half of it head, orange fins fanned at the crown and cheeks, an underbite of long teeth, spiked whiskers. A bite, 1.9 m |
| Spectral Footman | 220 | 17 | 0.9 s | 6 | What Frostmourne kept of its soldiers, as WoW's Spectral Footmen: a helmed man in plate, blue and thin enough to see the wall through. A blow, 2 m. Drowned, betrayed and slain people elsewhere are the same, each in its own body and called by its own name: Cursed Marines and Sailors, Haunted Servitors, Tortured Sentinels and Druids, Spectral Corpses and Marauders, Purgation Isle's Cursed Paladins, Cursed Justicars and Condemned Monks |
| Ghostly Marauder | 240 | 16 | 1 s | 5 | The Magram dead of Desolace's Valley of Bones, see-through: a horse's body, black mohawk in a violet band; the Marauder in rose and violet scales with two hatchets, the Ghostly Raider bare-chested with a bow on him. 2.9 m |
| Phantom Mage | 160 | 17 | 1.05 s | 6 | A mage the sword took, as WoW's Phantom Mages: long hair, a dark robe edged pale gold, blue light through it. On Purgation Isle, a Writhing Mage. Keeps about 9 m away and throws frost. Hitting it interrupts the cast |
| Ghostly Priest | 170 | 17 | 1.05 s | 6 | A priest of Quel'Thalas the sword took, as WoW's Ghostly Priests: an elf in sea-green, long-robed, see-through. On Purgation Isle, a Condemned Cleric or Acolyte. Keeps about 9 m away and throws shadow. Hitting it interrupts the cast |
| Crystalline Shardling | 260 | 18 | 1.05 s | 6 | What broke off Krystallus, as WoW's Crystalline Shardlings: a stone man half a giant's height, dark brown with an orange glint. A blow, 2.2 m |
| Flamewaker Protector | 300 | 20 | 0.95 s | 7 | Ragnaros's own guard, as WoW's Flamewakers: a serpent's tail for legs, fire-yellow scales over violet belly plates, tall banded horns and spines all down the arms and back, a short blade. A chop, 2.3 m |
| Flamewaker Priest | 230 | 20 | 1.05 s | 7 | The Flamewakers' priests: the same serpent, orange-red over dark grey. Keeps about 9 m away and throws fire. Hitting it interrupts the cast |
| Molten Giant | 480 | 25 | 1.25 s | 9 | The mountain's walkers, as WoW's Molten Giants: black rock over a body of lava, great shoulders and fists, a small head sunk between them, the cracks burning. A blow of both fists, 3 m |
| Lava Annihilator | 330 | 21 | 1.05 s | 7 | As WoW's Lava Annihilators and Firesworn: hewn blocks of dark stone hung in the air in a man's shape, red-hot where they nearly meet, banded wrists. A blow, 2.4 m |
| Death Talon Wyrmguard | 340 | 21 | 1 s | 8 | Nefarian's household guard, as WoW's Death Talon Wyrmguards: a black drakonid upright on great clawed feet, crowned with horns, in violet plate edged with bronze, a long tail behind, a broad curved blade. A chop, 2.9 m |
| Death Talon Captain | 380 | 22 | 1.1 s | 8 | The Death Talons' winged dragonspawn, as WoW's Death Talon Captains: four-legged, black-scaled, orange wings held high, a horned helm and a heavy blade. A chop, 3 m |
| Withered Mistress | 210 | 18 | 1.05 s | 7 | Jin'do's dead, as WoW's Withered Mistresses: a tall troll woman wound from crown to foot in grey grave cloth, loose ends trailing, white hair. Keeps about 9 m away and throws shadow. Hitting her interrupts the cast |
| Gurubashi Blood Drinker | 290 | 20 | 0.9 s | 7 | The blood god's fighters, as WoW's Gurubashi Blood Drinkers and Champions: tall trolls with sea-blue skin, in red leather. A long thrust, 2.3 m |
| Gurubashi Axe Thrower | 230 | 18 | 0.95 s | 7 | The same trolls in bronze and brown. Keeps about 9 m away and throws axes. Hitting him interrupts the throw |
| Hakkari Priest | 220 | 19 | 1.05 s | 7 | The blood god's priests: sea-green trolls in a brown robe edged with yellow. Keeps about 9 m away and throws shadow. Hitting him interrupts the cast |
| Gurubashi Berserker | 430 | 24 | 1.15 s | 8 | Dire trolls, slate-skinned and streaked with violet, taller than the walls they mind. A blow of the fists, 2.7 m |
| Son of Hakkar | 250 | 19 | 0.85 s | 7 | The blood god's winged serpents: scarlet from crest to tail, and the Soulflayers among them the blue of deep water. A bite, 2 m |
| Qiraji Warrior | 360 | 22 | 1 s | 8 | As WoW's Qiraji Warriors: a hulk under a horned black collar edged in gold, a pale face sunk in it, plum plates, one arm a great pincer, the other two hooked blades. A sweep, 2.6 m |
| Qiraji Swarmguard | 240 | 18 | 0.8 s | 7 | As WoW's Qiraji Swarmguards: a veiled woman in pink silk, four clear wings, a second pair of arms ending in thorns, clawed feet clear of the ground. The Needlers of the Ruins wear blue. Quick; a slash, 2.2 m |
| Qiraji Mindslayer | 280 | 17 | 1.05 s | 8 | As WoW's Qiraji Mindslayers: a mottled beetle's hood standing over a small face and folded arms, long feelers, a dark skirt over six jointed legs. The Brainwashers among them are green. Keeps about 9 m away and throws shadow. Hitting it interrupts the cast |
| Obsidian Destroyer | 440 | 24 | 1.15 s | 9 | As WoW's Obsidian Destroyers: a lion's body and a man's trunk cut from blue-black stone, a golden cat's mask under a striped hood, a carved gold belt, wings of stone feathers tipped with gold. A blow, 3.3 m |
| Eye Tentacle | 220 | 20 | 1.1 s | 6 | C'Thun's lookouts: a grey stalk up through a ring of teeth, a lidded eye on the end of it. Rooted: it throws shadow at whoever it can see |
| Claw Tentacle | 300 | 23 | 1.1 s | 6 | And his reach: a collared trunk with one great claw at the top of it. Rooted: it strikes anything within 3.4 m |
| Naxxramas Cultist | 220 | 19 | 1.05 s | 7 | Faerlina's congregation, as WoW's Naxxramas Cultists: bald men in tall violet-blue robes edged in silver; the Acolytes among them are white-haired, in black. Keeps about 9 m away and throws shadow. Hitting him interrupts the cast |
| Patchwork Golem | 430 | 24 | 1.2 s | 8 | As WoW's Patchwork Golems and Bile Retchers: three or four bodies sewn into one, a third arm out of the back, a hook, a cleaver and a chain. The Golems are green, the Retchers blue. A chop, 2.7 m |
| Living Monstrosity | 340 | 22 | 1 s | 8 | As WoW's Living Monstrosities: a flesh beast all shoulders and long arms, grey-pink, its head hung low. A swipe, 2.5 m |
| Necro Knight | 280 | 21 | 1.05 s | 8 | As WoW's Necro Knights: a skeleton with blue fire for hair, spiked black shoulders and boots, a torn violet cloth, a sword of ice. Keeps about 9 m away and throws shadow. Hitting it interrupts the cast |
| Death Knight Captain | 380 | 23 | 1.05 s | 8 | As WoW's Death Knight Captains: an oxkin in black plate edged with bone and gold, a crown of spikes round his shoulders, hooves in pale fur, a great dark red blade. A sweep, 2.7 m |
| Dark Touched Warrior | 300 | 21 | 0.95 s | 7 | As WoW's Dark Touched Warriors: dark plate from helm to heel, a runed blade. A cut, 2.3 m |
| Bony Construct | 200 | 18 | 0.75 s | 6 | As WoW's Bony Constructs: ribs and long shins the yellow of old teeth, horns on the shoulders, a blade bound on where each hand was. Quick; a stab, 1.9 m |
| Unholy Axe | 230 | 20 | 0.9 s | 7 | As WoW's Unholy Axes: a great runed axe that swings itself, a two-pronged spike at its head and fire at its back. A chop, 2.3 m |
| Death Knight Cavalier | 360 | 22 | 0.95 s | 8 | As WoW's Death Knight Cavaliers: a horned knight on a black charger, a pale crest down its neck, its feet burning white. Fast; a cut from the saddle, 2.8 m |
| Phantom Guest | 230 | 18 | 0.9 s | 6 | Medivh's last party, still going, as WoW's Phantom Guests: gentlemen in tailcoats and breeches you can see through, and among them the Attendants and Valets who wait on them. A blow, 2 m |
| Spectral Patron | 200 | 18 | 1.05 s | 6 | The ladies of the tower, as WoW's Spectral Patrons and Wanton Hostesses: ball gowns to the floor and hair pinned up, all of it see-through. Keeps about 9 m away and throws shadow. Hitting her interrupts the cast |
| Spectral Performer | 250 | 20 | 0.95 s | 7 | The company of the tower's Opera, as WoW's: the Strawman, the Tinhead, Roar the lion and Dorothea, waiting behind the scenes for their cue. A blow, 2.1 m |
| Spectral Charger | 250 | 20 | 0.95 s | 6 | Out of the tower's stables, as WoW's Spectral Chargers and Stallions: the bones of a horse in rotted purple tack. Fast; a kick, 2.2 m |
| Phase Hound | 240 | 20 | 0.8 s | 6 | The beasts got into the servants' quarters, as WoW's Phase Hounds and Dreadbeasts: a maned hound, slate blue, or pink with a teal mane. Fast; a bite, 2.1 m |
| Arcane Protector | 460 | 25 | 1.2 s | 9 | The Menagerie's keepers, as WoW's Arcane Protectors: violet plates and boots with nothing between them but light, a shield of a chest, wings of stone at the shoulders. Slow; a fist, 3.1 m |
| Homunculus | 170 | 16 | 0.7 s | 5 | Terestian's failures, as WoW's Homunculi: a hunched little demon, all ears and grin. Quick; a claw, 1.7 m |
| Dragon Turtle | 470 | 25 | 1.2 s | 8 | The great turtles of the temple's cisterns, as WoW's Dragon Turtles: a shell of stacked slate over pale ribs, four pillars of orange scale, a tall neck white down the front, a crested beak. A bite, 3.6 m |
| Amani Lynx | 330 | 20 | 0.75 s | 6 | The Amani's lynxes, as WoW's: sandy, white below, a rust ruff standing over the shoulders, long ears laid back, a white beard. A bite, 2 m |
| Amani Bear | 520 | 26 | 0.95 s | 8 | The Amani's black bears in war gear, as WoW's: a red shell and saddle, green shields, long tusks down both flanks, a masked brow, a brazier burning over the rump. A swipe, 2.5 m |
| Doomfire Destroyer | 620 | 28 | 1.2 s | 9 | The Sunwell's Doomfire Destroyers, as WoW's: black rock split with fire, a burning face in the chest, fire at the shoulders. A two-handed smash, 3.4 m |
| Shadowsword Guardian | 640 | 29 | 1.3 s | 9 | The Shrine's own fel reavers, as WoW's Shadowsword Guardians: black iron, a green furnace in the belly, drums for fists. A two-handed smash, 3.4 m |
| Nexus Lord | 320 | 21 | 0.95 s | 7 | Malygos's mages, as WoW's Nexus Lords: a three-pointed collar taller than her head, blue and copper, a grey skirt striped red and cream, a jagged sword of violet crystal. A chop, 2.4 m |
| Scion of Eternity | 260 | 18 | 1.05 s | 7 | Malygos's men, as WoW's Scions of Eternity: the same high collar, barbed shoulders in blue and copper, a red beard in two bound braids, a steel staff alight with ice. Bolts of frost |
| Power Spark | 140 | 16 | 0.8 s | 5 | Sparks off the ley lines, as WoW's Power Sparks: a knot of white light with blue streams wheeling round it. A lash, 1.8 m |
| Frost Warder | 320 | 20 | 1.15 s | 7 | Toravon's wardens, as WoW's Frost Warders: a stone revenant gone blue with ice. A swing, 2.2 m |
| Storm Tempered Keeper | 360 | 22 | 1.2 s | 8 | Ulduar's stone wardens, as WoW's Storm Tempered Keepers: a giant of veined grey stone in a dark mail cowl, blue eyes, a long mail apron. A blow of the fist, 2.6 m |
| XD-175 Compactobot | 330 | 21 | 1.15 s | 7 | The scrapyard's walkers, as WoW's XD-175 Compactobots: two headlamps, brass shells for shoulders, a bowl of a belly, a wrecking ball and a drill. A swing of the ball, 2.5 m |
| Clockwork Mechanic | 210 | 17 | 0.95 s | 6 | Mimiron's gnomes of iron, as WoW's Clockwork Sappers: great lit eyes, a moustache, a split crest, light along their joints. A punch, 1.6 m |
| Arachnopod Destroyer | 340 | 21 | 1.1 s | 8 | Mimiron's walkers, as WoW's Arachnopod Destroyers: a pot of orange iron on six jointed legs with yellow spikes for feet, a mechagnome in a tall cap on top. A stab with two feet, 2.6 m |
| Boomer XP-500 | 150 | 18 | 0.8 s | 5 | Walking bombs, as WoW's Boomer XP-500s: a black bomb with a lit fuse on two iron boots, two lamps under it. A butt, 1.5 m |
| Crusher Tentacle | 270 | 24 | 1.2 s | 8 | Yogg-Saron's arms, as WoW's Crusher Tentacles: a pale trunk out of the floor under teal scales, a burr of spines on its end. A slam, 3.6 m; rooted |
| Living Constellation | 250 | 19 | 1 s | 7 | Algalon's stars, as WoW's Living Constellations: a blue star in a lattice of small ones joined by lines of light. Bolts of starlight |
| Mangrove Ent | 350 | 21 | 1.2 s | 8 | Freya's trees, as WoW's Mangrove Ents: the old wood's treant in full yellow leaf at its boughs and wrists. A swing, 2.5 m |
| Snobold Vassal | 180 | 17 | 0.9 s | 5 | Gormok's riders, as WoW's Snobold Vassals: a kobold of the ice with a great pink snout, whiskers and a beard, a bowl of meat and icicles on the back, boards on the feet. A pick, 1.7 m |
| Stormwind Champion | 360 | 22 | 1.1 s | 8 | The Horde's warriors, as WoW's Narrhok Steelbreaker: an oxkin in tan and bronze plate, a horned helm, a barrel of a shoulder either side with a spike on it, white hooves. A great axe, 2.8 m |
| Undercity Champion | 230 | 19 | 1.05 s | 7 | The Horde's warlocks, as WoW's Harkzog: an orc in a purple robe under two tall horned shoulders and a spiked hood. Bolts of shadow |
| Silvermoon Champion | 290 | 20 | 0.9 s | 7 | The Horde's paladins, as WoW's Malithas Brightblade: an elf in red and gold plate with a crested helm. A blade of green light, 2.2 m |
| Darnassus Champion | 230 | 19 | 0.75 s | 7 | The Horde's rogues, as WoW's Maz'dinah: a troll in black and red leather, a spiked helm, shoulders tipped with yellow light. Two knives, 1.9 m |
| Exodar Champion | 210 | 19 | 1.05 s | 7 | The Horde's priests, as WoW's Caiphus the Stern: a dead man in a long blue and orange robe, a bone mask and a horned hood, long pale claws. Bolts of shadow |
| The Damned | 300 | 20 | 1 s | 7 | The spire's rank and file, as WoW's The Damned: a big armoured skeleton with blue fire in it. It holds the lower halls |
| Servant of the Throne | 320 | 21 | 1.1 s | 7 | The gate's guards, as WoW's Servant of the Throne: a skeleton in runed grey plate, long spikes on the shoulders, a teal cloth from the belt. Its bare hands, 2.2 m |
| Deathspeaker Zealot | 230 | 18 | 0.85 s | 6 | Lady Deathwhisper's faithful, as WoW's Deathspeaker Zealot. A blade, 1.9 m |
| Cult Adherent | 200 | 18 | 1.05 s | 6 | Lady Deathwhisper's casters, as WoW's Cult Adherent: a violet robe and hood, a clawed staff. Bolts of shadow |
| Plague Scientist | 170 | 17 | 1 s | 5 | Professor Putricide's staff, as WoW's Plague Scientist: a leper gnome with a shock of white hair, great green goggles and a pack of pipes. Throws plague |
| Pustulating Horror | 520 | 26 | 1.3 s | 10 | What the Plagueworks makes, as WoW's Pustulating Horror: a slab of flesh swollen with green pustules. Its fists, 3.2 m |
| Darkfallen Blood Knight | 310 | 21 | 0.95 s | 7 | The blood queen's guards, as WoW's Darkfallen Blood Knight: a pale elf in burning gold and red plate over a long mail skirt. A blade with fire in it, 2.2 m |
| Darkfallen Archmage | 220 | 17 | 1.05 s | 7 | The blood queen's mages, as WoW's Darkfallen Archmage: an elf in black and scarlet, a stole of red plates down the front. Fireballs |
| Darkfallen Tactician | 240 | 20 | 0.75 s | 7 | The blood queen's knives, as WoW's Darkfallen Tactician: an elf in brown leather, spikes standing off the shoulders. Two lit daggers, 1.9 m |
| Frostwing Whelp | 170 | 17 | 0.85 s | 5 | Sindragosa's young, as WoW's Frostwing Whelp: a whelp's bones with a cold light in the ribs and eyes. Spits frost |
| Fleshbeast | 430 | 24 | 1.1 s | 8 | What came through while nobody was minding the door, as WoW's Fleshbeasts: a hill of muscle on two long arms, a mouth from chin to brow, plates of bone up its back, tails for legs. Red, the Greater ones blue. A bite, 2.8 m |
| Lair Brute | 480 | 26 | 1.15 s | 9 | Gruul's doormen, as WoW's Lair Brutes: an ogre the colour of a furnace, in brass plates and furs. A great chop, 2.9 m |
| Hellfire Warder | 260 | 21 | 1.05 s | 7 | Magtheridon's gaolers, as WoW's Hellfire Warders: orc women in a red hood, a laced bodice and a long olive skirt, a mace of gold. Keeps about 9 m away and throws shadow. Hitting her interrupts the cast |
| Hellfire Channeler | 230 | 17 | 1.05 s | 8 | The five who keep him under, as WoW's Hellfire Channelers: orc women under a wide pale hat, in violet robes hung with red, a long blade at hand. Keeps about 9 m away and throws shadow. Hitting her interrupts the cast |
| Gronn-Priest | 230 | 17 | 1.05 s | 8 | They pray to him, as WoW's Gronn-Priests: a two-headed ogre, orange, in black and violet cloth. Keeps about 9 m away and throws shadow. Hitting him interrupts the cast |
| Shore Strider | 700 | 31 | 1.4 s | 8 | The coasts' sea giants (Feralas, Azshara, Tanaris), as WoW's Striders, an elite: blue-green and scaled, a long beard of kelp, finned ears, scallop shells for shoulder plates, an ochre sash hung with weed, a bronze-bound hammer. Hostile, unlike the mountain giants; same slow overhead blow, 3.2 m. Always alone, never a pack |
| Lost One Muckdweller | 175 | 14 | 0.95 s | 3 | The Swamp of Sorrows' broken people, as WoW's Lost Ones: stooping, pot-bellied and lavender, a long drooping face ending in feelers, lit yellow eyes under a leather hood with one horn, bandaged forearms, cloven feet, a spiked club brought down overhand |
| Barrens Giraffe | 230 | 15 | 1.05 s | 4 | The Barrens' giraffes, as WoW's: patched orange on cream, white below the knee, two black horns swept back, a stiff mane down a neck as long as its legs; 4.3 m to the horns. Leaves you be till hit, then swings its head |
| Bloodhound | 135 | 12 | 0.75 s | 3 | Blackrock Depths' Bloodhounds: lean, crimson, charcoal-legged, a crest of flame from brow to shoulders, long fangs. Quick, in packs; a bite |
| Arcane Aberration | 210 | 14 | 0.9 s | 4 | Dire Maul West's raw magic, as WoW's Arcane Aberrations and Mana Remnants: a smooth glowing hunch, white and violet at the crown, blue below, black bracers with pink crystals, drawn to a point over mist. Sweeps a claw |
| Mechano-Tank | 290 | 19 | 1.15 s | 5 | Gnomeregan's Mechano-Tanks: a green car of a hull on four clawed legs, headlamps and a gun in front, a boiler with a brass funnel behind, a leper gnome at the wheel. Rears up and drives both front claws down, 2.2 m |
| Mechanized Sentry | 150 | 13 | 0.8 s | 3 | Gnomeregan's Mechanized Sentries: a red clockwork ostrich, two great green lamps over a brass beak, exhausts fanned for a tail. Quick; a peck, 1.8 m |
| Arcane Nullifier X-21 | 240 | 17 | 1.05 s | 5 | Gnomeregan's Arcane Nullifiers and Techbot: a steel barrel of a walker, one yellow lamp, pipes over its shoulders, two pincer arms and two small ones. Swings a pincer, 1.9 m |
| Highperch Wyvern | 260 | 17 | 0.95 s | 5 | Stonetalon's and Thousand Needles' wild wyverns, as WoW's Pridewing and Highperch: a spotted lion with a dark mane and a pale snarling face, torn bat's wings held high, a ringed scorpion's tail arched over its back. Rears up, then lunges with jaws and claws, 2.2 m. Can't be interrupted |
| War Golem | 330 | 21 | 1.25 s | 6 | The Blackrock dwarves' war golems and Uldaman's stone keepers, as WoW's: a dwarf king's face carved low between great shoulders, a slab of a beard, huge square hands, thick riveted soles, glowing rune bands. Copper in Searing Gorge, black in the Burning Steppes, blue iron in Blackrock Depths, pale stone elsewhere. Lifts both fists, then brings them down in front, 2.6 m. Can't be interrupted |
| Bloodpetal Lasher | 160 | 13 | 0.95 s | 4 | Walking man-eating orchids, as WoW's bloodpetals and lashers: a ribbed stalk on splayed roots, four big petals round a burst of spikes, two thorny vine arms. Crimson and magenta; green in the Wailing Caves, gold in Maraudon. Draws both vines up, then whips them down in front, a wide sweep of 2.2 m. Hitting it interrupts it |
| Rock Borer | 210 | 15 | 1 s | 4 | Burrowing worms, as WoW's borers and dredge strikers: reared up from a ringed tail, pale plates down the front, a beaked face under a pointed cowl. Slate; red in Ragefire Chasm, teal in the Sunken Temple, green in Desolace. Coils back, then stabs from 2.2 m. Hitting it interrupts it |
| Zhevra Runner | 180 | 14 | 0.95 s | 4 | The Barrens' unicorn zebras, as WoW's: cream with red-brown stripes, a ridged horn, a shaggy dark mane and chin tuft, dark stockings. Leaves you be till hit. Can't be interrupted |
| Wild Buck | 190 | 15 | 1.05 s | 4 | Moonwood's deer, in herds of their own: a slim russet stag with a dark shaggy mane hanging from the throat, a long face with big dark eyes and a great bushy crown of leaf-bladed antlers; fast, a hard antler charge. Leaves you be till one of its herd is hit. Can't be interrupted |
| Mottled Raptor | 90 | 7 | 0.65 s | 2 | The red canyons': very fast biters, in packs. Hitting it interrupts it |
| Tainted Ooze | 120 | 9 | 0.85 s | 3 | The swamp's oozes, in twos and threes: a slumped, glossy green mound leaning forward like a slug over a wide lobed puddle, a fanged skull half-sunk in its crown, bone spines down its back, a sword hilt and arrows stuck in it from those it ate; rears back and slams down (a 1.6 m reach). Slow. Hitting it interrupts it |
| Jade Ooze | 120 | 9 | 0.85 s | 3 | The Hinterlands' oozes, as the Hinterlands' jade oozes (2026-12-17): the Tainted Ooze in bright jade (`ooze-jade`). |
| Black Ooze | 170 | 12 | 0.9 s | 4 | The Tainted Ooze in black, banded silver, a little bigger and tougher: among the swamp's oozes from the second tier on. Hitting it interrupts it |
| Murloc Coastrunner | 95 | 8 | 0.8 s | 2 | The swamp's: hunched frog-fish folk with a crest of fins and a mouthful of needle teeth, in shoals of three to six; a quick jab of a fishing spear (1.5 m). Hitting it interrupts it |
| Murloc Oracle | 95 | 12 | 1 s | 3 | The murlocs' casters, in the later shoals: blue, with a clam-topped staff and a glowing pearl; keep about 9 m away and fling bolts of seawater. Hitting it interrupts it |
| Crimson Whelp | 85 | 11 | 0.95 s | 3 | The dragon peaks': small dragons that keep about 8 m away and spit fire |
| Black Broodling | 85 | 11 | 0.95 s | 3 | Burning Steppes' whelps since 2026-12-17 (Steve: black there, as Blackrock's brood; the red ones went to the Swamp of Sorrows, as Grim Batol's): the whelp in black scales (`whelp-black`). |
| Bloodfeather Harpy | 120 | 10 | 0.85 s | 2 | The red canyons': pale women in flocks, hovering, their arms great black-feathered wings, long black talons, a wide two-winged swipe. Hitting it interrupts it |
| Bloodfeather Sorceress | 105 | 14 | 1 s | 3 | The harpies' casters: keeps about 9 m back among the flock and throws bolts of lightning |
| Azure Drake | 400 | 23 | 1.25 s | 5 | The dragon peaks' heavy: a hard, wide bite. Can't be interrupted |
| Black Drake | 400 | 23 | 1.25 s | 5 | Burning Steppes' drakes, black as Blackrock's brood (2026-12-17; `drake-black`). |
| Chromatic Drakonid | 300 | 19 | 1.15 s | 5 | The dragon peaks': hulking dragonkin in pairs and threes further in, a wide glaive cut. Can't be interrupted |
| Black Dragonspawn | 240 | 17 | 0.95 s | 5 | The dragonspawn (2026-12-23, `dragonspawn.py`): a dragon's body on four clawed legs, an upright trunk with a bare horned head, gold-rimmed shoulder plates, a scimitar. In their flight's colours by zone (`FLIGHTS` in `tuning.ts`): red in the Wetlands' zone, blue in Azshara's and Winterspring's, black in the Burning Steppes', Dustwallow's and Blackrock Spire's, green everywhere else. |
| Black Wyrmkin | 160 | 17 | 1.1 s | 4 | Their casters: hooded, a staff with a green gem; keep about 9 m away and throw Wyrm Bolts, fire from the red and black, frost from the blue, lightning from the green. Hitting it interrupts it. |
| Green Scalebane | 320 | 20 | 1.2 s | 6 | Their heavies: plated head to claw, a tall helm fanned with spines, a long glaive; slow, and at the head of a pack. |
| Rage Talon Dragonspawn | 300 | 19 | 1.15 s | 5 | Burning Steppes' drakonids, black as Blackrock's (2026-12-17; `drakonid-black`). |
| Rage Talon Flamescale | 170 | 18 | 1.1 s | 4 | The broodguards' casters: hooded, a staff with a burning orb; keep back and cast fireballs from range |
| Rage Talon Fire Tongue | 170 | 18 | 1.1 s | 4 | Burning Steppes' drakonid casters, black as Blackrock's (2026-12-17; `drakonidcaster-black`). |
| Dark Iron Dwarf | 280 | 17 | 1.1 s | 5 | The dragon peaks' dwarves: short and broad in dark mail and scale, a steel dome of a helm, a great orange beard, a round shield and a square hammer; barely knocked back. Hitting it interrupts it |
| Dark Iron Geologist | 150 | 16 | 1.05 s | 4 | The ironguards' fire casters: orange mane and beard, a green eyeglass, grey leathers, a long staff; keep back and cast fireballs from range |
| Burning Exile | 190 | 12 | 0.9 s | 2 | The dragon peaks': a brute of living flame (a broad burning chest, black-bronze bracers, a tail of fire), in twos and threes; a hard punch. Hitting it interrupts it |
| Molten War Golem | 460 | 26 | 1.4 s | 5 | The dragon peaks': floating slabs of basalt veined with lava, further in; a slow two-fisted slam, very hard to move. Can't be interrupted |
| Infernal | 420 | 24 | 1.3 s | 6 | Felwood's, often by the Infernal Crater: a demon of separate grey boulders held together by fel fire, each stone glowing green where it faces the joint, a small skull sunk between huge shoulder stones under a crown of green flame, a Y of fel light down its chest; one alone at first, then beside the satyrs' hellcallers, two together further in. A slow two-fisted smash; can't be interrupted |
| Deathguard Elite | 160 | 13 | 0.95 s | 3 | As WoW's Deathguards: the free risen dead in a violet hood, a shaggy grey mantle, pale spiked shoulders and scale mail, bones breaking through at elbow and knee; a cleaver (1.6 m), in bands of three or more. Hitting it interrupts it |
| Scholomance Necromancer | 120 | 15 | 1.05 s | 4 | A living cultist of the plague (after Classic's Cult of the Damned), among the Plaguelands' skeletons and zombies: a woman in a red hood and a gold gown, blades of dark steel at the shoulder, a spear in one hand and a ring of green fire in the other. She stands among the dead she raised (they lie in the ground, she doesn't), keeps about 9 m back and throws shadow bolts. Hitting it interrupts it |
| Naxxramas Acolyte | 115 | 15 | 1 s | 3 | The deathless's casters, in the later bands: stooped, in a straps-and-skullcap harness, spiked copper shoulders, a wide black robe with a violet panel, a flask in hand; keep about 9 m away and throw flasks of green plague. Hitting it interrupts it |
| Deathstalker | 125 | 11 | 0.75 s | 3 | The deathless's rogues, from the first bands on: blue-white and gaunt, bones bare at elbow and knee, a strapped grey vest and violet breeches, a cleaver in each hand; quick, a quick stab. Hitting it interrupts it |
| Kolkar Marauder | 240 | 16 | 1 s | 5 | The Barrens': a man in red leather plates and a spiked cap on a horse's body with shaggy fetlocks, in war bands; rears up as the sword goes back and stamps down as it lands (2.1 m, a wide arc). Quick. Can't be interrupted |
| Kolkar Windchaser | 150 | 15 | 1 s | 4 | The centaurs' casters, in the later war bands: pale lilac, fair-haired, blue feathers and long striped bracers; keep about 9 m away and hurl bolts of lightning. Hitting it interrupts it |
| Kolkar Mauler | 340 | 24 | 1.2 s | 7 | The centaurs' brutes, in the later war bands: bald with a topknot, blue leather from breast to fetlock, and a maul like a tree stump; rears as it goes up and slams it down (2.3 m, a wide arc). Slow. Can't be interrupted |
| Harvest Golem | 220 | 15 | 0.95 s | 4 | Elwynn Forest's rogue harvest golems, in twos and threes: a stout iron farm machine dressed as a scarecrow (patched olive burlap shirt, green trousers, a stiff mustard yoke, a floppy hat, glowing red eyes) with three long scythe claws on each hand; a slow, wide two-claw slash |
| Harvest Watcher | 320 | 20 | 1.05 s | 6 | The bigger, tougher harvest golem, among the later threshers: the same machine in a brick-red shirt and plum trousers; a heavier slash, and it doesn't flinch |
| Mountain Boar | 125 | 10 | 0.85 s | 2 | Elwynn Forest's: low, heavy-fronted boars with a tall black crest and a great pair of tusks, in sounders of three to five; a dip of the head and a hooking toss of the tusks. Hitting it interrupts it |
| Carrion Grub | 150 | 11 | 0.95 s | 3 | The Plaguelands' carrion grubs, in broods of three and four: a fat golden maggot about 1.4 m long and knee-high, eleven ridged segments, a blunt eyeless head with a round pink sucker of a mouth ringed with teeth and two hooked mandibles; slow, rears up and lunges with a bite. The Plaguelands' grubs, here till that zone ships. Hitting it interrupts it |
| Carrion Devourer | 260 | 17 | 1 s | 5 | The bigger, tougher grub among the later broods: the same maggot half as big again, in amber and blood-brown. Hitting it interrupts it |
| Plagued Swine | 140 | 10 | 0.85 s | 2 | The Plaguelands' plagued boars, in sounders of three to five: the boar corpse-grey, dark hollows round its eyes, its ribs bare through rotted hide, a few sores; a dip of the head and a hooking toss of the tusks. Hitting it interrupts it |
| Plainstrider | 115 | 9 | 0.85 s | 2 | The Barrens' plainstriders: big flightless birds, an egg of a body on long banded legs, a long red-and-blue neck, a tall blue casque and a hooked beak, in flocks of two to five; leave you be till one of their flock is hit, then rear the neck back and stab down with the beak (1.6 m). Hitting it interrupts it |
| Bloodscalp Headhunter | 140 | 12 | 0.9 s | 3 | The jungle's trolls: lanky, stooped and tusked, sky-blue with a red crest, a stone club and a planked shield, in war bands of three to six; a chop that reaches 2.2 m. Hitting it interrupts it |
| Bloodscalp Axe Thrower | 110 | 12 | 0.9 s | 3 | In the Bloodscalp war bands, a bound topknot and maroon leathers: keeps about 8 m away and hurls spinning axes. Hitting it interrupts it |
| Bloodscalp Witch Doctor | 110 | 15 | 1.05 s | 3 | In the later Bloodscalp war bands: a tall bristled mask, a red skirt hemmed with fur; keeps about 9 m away and casts bolts of green hex. Hitting it interrupts it |
| Witherbark Headhunter | 150 | 13 | 0.9 s | 3 | The Hinterlands' forest trolls: broad and pale green, bald and white-bearded, in dark studded leathers with a stone club; a little tougher. Hitting it interrupts it |
| Witherbark Axe Thrower | 120 | 13 | 0.9 s | 3 | With the Vilebranch headhunters: green-crested, orange shoulders; hurls spinning axes from about 8 m. Hitting it interrupts it |
| Witherbark Witch Doctor | 120 | 15 | 1.05 s | 3 | The Hinterlands', from the second tier on: broad and green under a tall bristled mask, a great tan skirt, casting hexes from about 9 m. Hitting it interrupts it |
| Sandfury Shadowhunter | 150 | 13 | 0.85 s | 3 | The desert's trolls, from the second tier on: lean, masked and hooded, wide leather shoulders, a great curved blade; quicker. Hitting it interrupts it |
| Sandfury Witch Doctor | 120 | 16 | 1.05 s | 3 | With the Sandfury headhunters: a woman in blue plaits and a lavender skirt; casts bolts of green hex from about 9 m. Hitting it interrupts it |
| Frostmane Headhunter | 150 | 13 | 0.85 s | 3 | Winterspring's ice trolls (Frostmane), in their own area and at Frostmane Hollow: broad, bright blue, a tall blue crest, a dark vest, an axe of ice. Hitting it interrupts it |
| Frostmane Seer | 120 | 15 | 1.05 s | 3 | With the Frostmane headhunters: broad and blue, a great crest, a dark gown edged in teal, throwing bolts of frost from about 9 m. Hitting it interrupts it |
| Ravasaur | 95 | 7 | 0.65 s | 2 | The jungle's: quick hunters in packs, a snapping lunge. Hitting it interrupts it |
| Tyrant Devilsaur | 540 | 28 | 1.3 s | 8 | The jungle's: a hunter, alone or leading raptors; a slow, huge bite. Can't be interrupted |
| Grimtotem Brute | 300 | 20 | 1.15 s | 4 | The red canyons': hulking, hunched bull-folk (Classic's Grimtotem) with charcoal fur, a bone-white painted face, great horns and a stone maul, in twos to fives; a huge overhead two-handed slam (2.1 m). Can't be interrupted |
| Grimtotem Geomancer | 170 | 16 | 1.05 s | 4 | The red canyons' tauren shamans, in banded violet robes with a red woven panel and a wand, in the later Grimtotem bands: keep about 9 m away and hurl lightning. Hitting it interrupts it |
| Razormane Quilboar | 120 | 11 | 0.9 s | 3 | The red canyons': hunched boar-folk brutes with a crest of quills, tusks and a thorn club, in war bands of three to six; an overhead club chop (1.5 m). Hitting it interrupts it |
| Razormane Geomancer | 110 | 14 | 1 s | 3 | The red canyons' quillback casters, in black robes worked in gold, in the later war bands: keep about 9 m away and hurl glowing rocks. Hitting it interrupts it |
| Stonesplinter Skullthumper | 130 | 12 | 0.95 s | 3 | The cave's troggs: squat, brown, long-armed brutes with knuckles near the ground, a great hooked face, dark hair down the back, stones in the shoulders, a leather loincloth and a stone club; in bands of three to six; an overhead club chop (1.6 m) |
| Stonesplinter Geomancer | 105 | 13 | 1 s | 3 | The troggs' earth-casters, slate-blue with white stone, a hide mantle and a rough stone in the fist, in the later trogg bands: keep about 9 m away and hurl rocks. Hitting it interrupts it |
| Kobold Miner | 85 | 8 | 0.85 s | 2 | The cave's: small, hunched, pink-skinned rat-folk with a candle on the head, whiskers, a red shirt, a pack on the back and a pickaxe, quick, in gangs of three to six; an overhead pick chop (1.35 m). Hitting it interrupts it |
| Rock Elemental | 330 | 20 | 1.25 s | 5 | The cave's living stone: floating slabs of sandstone, a little head crowned with a flame, great stone forearms banded with glowing runes; in ones to threes further in, a slow overhead slam. Can't be interrupted |
| Kobold Geomancer | 90 | 12 | 1 s | 3 | The cave's kobold casters, in the later kobold gangs: keep about 9 m away and hurl glowing rocks. Hitting it interrupts it |
| Water Elemental | 240 | 15 | 0.95 s | 4 | The pirate cove's water elementals, in the shallows: a heavy-shouldered body of sea water on a spout, crests breaking off it, gold bracers; in twos and threes, a hard punch. Can't be interrupted |
| Daggerspine Siren | 120 | 15 | 1.05 s | 3 | The pirate cove's: slim teal naga sirens, an orange fin on spines from brow to tail, a short staff, among the tidewardens; keep about 9 m away and hurl bolts of seawater |
| Shore Crawler | 190 | 13 | 0.9 s | 3 | The pirate cove's crabs, in twos and threes on the sand: a wide tan shell with a row of points along its edge, long pale legs, eyestalks, one big pincer and one small that snap down together (a 1.8 m reach). Passive: they leave you be until you hit one (then its camp comes). Can't be interrupted |
| Daggerspine Shorehunter | 150 | 12 | 0.95 s | 3 | The pirate cove's: serpent-folk on coiled tails, in twos to fours out in the shallows, a long trident thrust (1.9 m). Hitting it interrupts it |
| Arcane Wyrm | 1550 | 36 | 1.6 s | 60 | The body the great dragons are built on, never met by itself: a huge, wide bite. Can't be interrupted |
| Lich | 1000 | 26 | 1.2 s | 60 | The body WoW's liches are built on, never met by itself: keeps about 9 m away and hurls fireballs. Can't be interrupted |
| Hogger | 1100 | 24 | 1.1 s | 60 | Elwynn Forest's guardian. **Rushing Charge** (from 5 m or further, 1.2×, every 12 s); **Head Crack** (4 m all round, 1.4× a blow, 1.4 s to come, every 11 s); **Eating** (below 50% health, a 3 s cast for 6% of it back, every 25 s); **Summon Minions** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Stitches | 1450 | 30 | 1.35 s | 60 | Duskwood's guardian. **Aura of Rot** (5 m all round, 1× a blow, 1.6 s to come, every 9 s); **Frenzy** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| King Bangalash | 1150 | 24 | 0.85 s | 60 | Stranglethorn Vale's guardian. **Leaping Rush** (from 4.5 m or further, 1.3×, every 9 s); **Mangle** (3.4 m all round, 1.5× a blow, 1.2 s to come, every 10 s); **Call of the Pride** (2 run in at 35% health). Blows can't be interrupted |
| Son of Arugal | 1200 | 26 | 0.95 s | 60 | Silverpine Forest's guardian. **Arugal's Gift** (a 2 s cast, 1.4×, every 11 s); **Pounce** (from 5 m or further, 1.1×, every 12 s); **Bloodlust** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Fozruk | 1550 | 33 | 1.5 s | 60 | Arathi Highlands's guardian. **Ground Tremor** (6 m all round, 1.2× a blow, 1.8 s to come, every 10 s); **Trample** (4 m all round, 1× a blow, 1.2 s to come, every 14 s). Blows can't be interrupted |
| King Mosh | 1350 | 31 | 1.45 s | 60 | Un'Goro Crater's guardian. **Terrifying Roar** (6.5 m all round, 0.9× a blow, 1.7 s to come, every 13 s); **Trample** (4.5 m all round, 1.2× a blow, 1.3 s to come, every 11 s); **Enrage** (below 25% health: 1.25× as hard and as fast). Blows can't be interrupted |
| Vagash | 1300 | 26 | 1.3 s | 60 | Dun Morogh's guardian. **Glacial Roar** (5.5 m all round, 1.1× a blow, 1.6 s to come, every 10 s); **Charge** (from 5 m or further, 1.1×, every 13 s). Blows can't be interrupted |
| Margol the Rager | 1400 | 28 | 1.15 s | 60 | Searing Gorge's guardian. **Chained Bolt** (a 2 s cast, 1.3×, every 9 s); **Thunderclap** (5 m all round, 1.1× a blow, 1.4 s to come, every 12 s); **Rage** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Arikara | 1150 | 24 | 1 s | 60 | Thousand Needles's guardian. **Lightning Bolt** (a 1.8 s cast, 1.3×, every 7 s); **Enrage** (below 35% health: 1.35× as hard and as fast). Blows can't be interrupted |
| Arra'chea | 1500 | 28 | 1.25 s | 60 | Mulgore's guardian. **Rushing Charge** (from 6 m or further, 1.3×, every 10 s); **Thunderclap** (5.5 m all round, 1.1× a blow, 1.5 s to come, every 11 s). Blows can't be interrupted |
| Brumeran | 1350 | 28 | 1.2 s | 60 | Winterspring's guardian. **Lightning Breath** (a 1.8 s cast, 1.4×, every 8 s); **Wing Buffet** (5 m all round, 0.9× a blow, 1.3 s to come, every 13 s); **Enrage** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Chieftain Zul'Marosh | 1100 | 23 | 1.2 s | 60 | Eversong Woods' guardian. **Cleave** (3.6 m all round, 1.4× a blow, 1.3 s to come, every 9 s); **Frenzy** (below 30% health: blows 1.3×). Blows can't be interrupted |
| Dar'Khan Drathir | 1150 | 25 | 1.1 s | 60 | The Ghostlands' guardian: casts from 6 m. **Shadow Bolt Volley** (1.4× a blow, a 1.9 s cast, every 8 s); **Shadow Nova** (5 m all round, 1.1× a blow, 1.6 s to come, every 12 s). Blows can't be interrupted |
| Warlord Sriss'tiz | 1150 | 23 | 1.2 s | 60 | Azuremyst Isle's guardian. **Tidal Slam** (4.6 m all round, 1.2× a blow, 1.5 s to come, every 10 s); **Frenzy** (below 30% health: blows 1.3×). Blows can't be interrupted |
| Sironas | 1250 | 25 | 1.1 s | 60 | Bloodmyst Isle's guardian. **Immolate** (1.3× a blow, a 1.8 s cast, every 8 s); **Uppercut** (3.4 m all round, 1.4× a blow, 1.2 s to come, every 11 s); **Feeding on the Coil** (below 50% health, a 2.8 s cast for 6% of it back, every 25 s). Blows can't be interrupted |
| High Inquisitor Valroth | 1200 | 25 | 1.1 s | 60 | The Scarlet Enclave's guardian. **Inquisitor's Penance** (a 1.9 s cast, 1.4×, every 9 s); **Scarlet Punishment** (4.4 m all round, 1.2× a blow, 1.5 s to come, every 12 s); **Renew** (below 50% health, a 2.6 s cast for 6% of it back, every 24 s). Hitting him interrupts his casts |
| Oakenscowl | 1200 | 25 | 1.35 s | 60 | Teldrassil's guardian. **Grasping Roots** (5 m all round, 1.1× a blow, 1.6 s to come, every 11 s); **Regrowth** (below 60% health, a 2.6 s cast for 6% of it back, every 25 s). Blows can't be interrupted |
| Besseleth | 1200 | 25 | 1.05 s | 60 | Stonetalon Mountains's guardian. **Venom Sting** (a 1.8 s cast, 1.3×, every 8 s); **Web** (4.5 m all round, 1.2× a blow, 1.5 s to come, every 12 s). Blows can't be interrupted |
| Murkdeep | 1150 | 23 | 0.95 s | 60 | Darkshore's guardian. **Tidal Slam** (4.5 m all round, 1.2× a blow, 1.4 s to come, every 10 s); **Sunder Armor** (3.4 m all round, 1.4× a blow, 1.2 s to come, every 13 s). Blows can't be interrupted |
| Edana Hatetalon | 1150 | 25 | 1 s | 60 | Feralas's guardian. **Chain Lightning** (a 1.8 s cast, 1.3×, every 8 s); **Lightning Cloud** (5 m all round, 1.1× a blow, 1.6 s to come, every 12 s). Blows can't be interrupted |
| Foe Reaper 4000 | 1400 | 28 | 1.2 s | 60 | Westfall's guardian. **Reaping Whirl** (4.5 m all round, 1.3× a blow, 1.5 s to come, every 10 s); **Overdrive** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Ol' Sooty | 1250 | 25 | 0.95 s | 60 | Loch Modan's guardian. **Rushing Charge** (from 5 m or further, 1.2×, every 11 s); **Sundering Swipe** (3.6 m all round, 1.4× a blow, 1.2 s to come, every 10 s). Blows can't be interrupted |
| Maggot Eye | 1100 | 23 | 1 s | 60 | Tirisfal Glades's guardian. **Curse of Thule** (a 1.8 s cast, 1.3×, every 9 s); **Life Harvest** (below 55% health, a 2.8 s cast for 6% of it back, every 25 s). Blows can't be interrupted |
| Zaricotl | 1150 | 25 | 0.95 s | 60 | Badlands's guardian. **Swoop** (from 4.5 m or further, 1.3×, every 9 s); **Wing Buffet** (4.5 m all round, 1× a blow, 1.3 s to come, every 12 s). Blows can't be interrupted |
| Volchan | 1550 | 33 | 1.5 s | 60 | Burning Steppes's guardian. **Fire Nova** (5 m all round, 1.1× a blow, 1.6 s to come, every 9 s); **Flamecrack** (6.5 m all round, 1.2× a blow, 1.9 s to come, every 15 s). Blows can't be interrupted |
| Deadwind Ogre Mage | 1200 | 25 | 1.3 s | 60 | Deadwind Pass's guardian. **Arcane Blast** (a 2 s cast, 1.5×, every 10 s); **Bloodlust** (below 35% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Sharptalon | 1250 | 26 | 1 s | 60 | Ashenvale's guardian. **Swoop** (from 5 m or further, 1.2×, every 10 s); **Pierce Armor** (4 m all round, 1.3× a blow, 1.3 s to come, every 11 s). Blows can't be interrupted |
| Zalazane | 1100 | 22 | 1.1 s | 60 | Durotar's guardian. **Shrink** (a 1.8 s cast, 1.3×, every 10 s); **Healing Wave** (below 60% health, a 2.6 s cast for 6% of it back, every 25 s); **Raise Dead** (2 run in at 95% health). Blows can't be interrupted |
| Deathclasp | 1400 | 28 | 1.15 s | 60 | Silithus's guardian. **Knock Away** (5 m all round, 1.2× a blow, 1.4 s to come, every 10 s); **Poison** (a 1.8 s cast, 1.2×, every 9 s). Blows can't be interrupted |
| Lord Banehollow | 1350 | 28 | 1.1 s | 60 | Felwood's guardian. **Carrion Swarm** (5.5 m all round, 1.1× a blow, 1.6 s to come, every 11 s); **Shadow Shock** (a 1.8 s cast, 1.3×, every 9 s); **Summon Empowered Felhunter** (1 run in at 70%, 35% health). Blows can't be interrupted |
| Mutanus the Devourer | 1350 | 27 | 1.1 s | 60 | Wailing Caverns's guardian. **Thundercrack** (5 m all round, 1.2× a blow, 1.5 s to come, every 10 s); **Terrify** (6 m all round, 0.9× a blow, 1.7 s to come, every 15 s); **Devour** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Balnazzar | 1450 | 30 | 1.15 s | 60 | Stratholme Main Gate's guardian. **Mind Blast** (a 1.8 s cast, 1.4×, every 8 s); **Psychic Scream** (6 m all round, 0.9× a blow, 1.6 s to come, every 13 s); **Fury of the Legion** (below 25% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Emberstrife | 1250 | 24 | 1.5 s | 60 | Dustwallow Marsh's guardian. **Flame Breath** (a 2 s cast, 1.4×, every 9 s); **Tail Sweep** (6 m all round, 1× a blow, 1.6 s to come, every 13 s); **Enrage** (below 25% health: 1.15× as hard and as fast). Blows can't be interrupted |
| Azuregos | 1350 | 29 | 1.5 s | 60 | Azshara's guardian. **Manastorm** (6.5 m all round, 1.1× a blow, 1.8 s to come, every 12 s); **Frost Breath** (a 2 s cast, 1.4×, every 9 s); **Enrage** (below 25% health: 1.25× as hard and as fast). Blows can't be interrupted |
| Shade of Eranikus | 1350 | 29 | 1.5 s | 60 | The Temple of Atal'Hakkar's guardian. **War Stomp** (6 m all round, 1× a blow, 1.7 s to come, every 12 s); **Acid Breath** (a 2 s cast, 1.4×, every 9 s); **Thrash** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Alzzin the Wildshaper | 1300 | 24 | 1 s | 60 | Dire Maul East's guardian. **Knock Away** (4.5 m all round, 1.2× a blow, 1.3 s to come, every 11 s); **Wither** (a 1.8 s cast, 1.3×, every 10 s); **Wild Regeneration** (below 50% health, a 2.6 s cast for 6% of it back, every 25 s); **Come, Minions!** (4 run in at 50% health). Blows can't be interrupted |
| Overlord Wyrmthalak | 1350 | 28 | 1.25 s | 60 | Lower Blackrock Spire's guardian. **Sweeping Slam** (5 m all round, 1.3× a blow, 1.5 s to come, every 10 s); **Frenzy** (below 30% health: 1.3× as hard and as fast); **The Overlord's Defense** (2 run in at 50% health). Blows can't be interrupted |
| Somnus | 1350 | 29 | 1.5 s | 60 | Swamp of Sorrows's guardian. **Acid Breath** (a 2 s cast, 1.4×, every 9 s); **Wing Flap** (6 m all round, 1× a blow, 1.6 s to come, every 12 s). Blows can't be interrupted |
| Edwin VanCleef | 1350 | 23 | 0.85 s | 60 | The Deadmines's guardian. **Whirling Cutlasses** (4 m all round, 1.3× a blow, 1.3 s to come, every 10 s); **Lunge** (from 4.5 m or further, 1.2×, every 12 s); **Cornered** (below 30% health: 1.25× as hard and as fast); **VanCleef's Allies** (2 run in at 50% health). Blows can't be interrupted |
| Herod | 1350 | 29 | 1.2 s | 60 | Scarlet Monastery Armory's guardian. **Rushing Charge** (from 5 m or further, 1.2×, every 12 s); **Whirlwind** (5 m all round, 1.4× a blow, 1.6 s to come, every 11 s); **Frenzy** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Archmage Arugal | 1100 | 23 | 1.1 s | 60 | Shadowfang Keep's guardian. **Void Bolt** (a 2 s cast, 1.5×, every 9 s); **Thundershock** (5 m all round, 1.1× a blow, 1.5 s to come, every 12 s). Blows can't be interrupted |
| General Drakkisath | 1450 | 29 | 1.2 s | 60 | Upper Blackrock Spire's guardian. **Flamestrike** (6 m all round, 1.2× a blow, 1.7 s to come, every 11 s); **Conflagration** (a 2 s cast, 1.4×, every 10 s); **Rage** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Bazil Thredd | 1300 | 24 | 0.9 s | 60 | The Stockade's guardian. **Smoke Bomb** (4.5 m all round, 1.1× a blow, 1.4 s to come, every 11 s); **Battle Shout** (below 35% health: 1.25× as hard and as fast). Blows can't be interrupted |
| Caliph Scorpidsting | 1400 | 25 | 0.9 s | 60 | Tanaris's guardian. **Sand Step** (from 4.5 m or further, 1.2×, every 12 s); **Scorpid Venom** (a 1.8 s cast, 1.3×, every 10 s). Blows can't be interrupted |
| Nathanos Blightcaller | 1400 | 28 | 0.95 s | 60 | Eastern Plaguelands's guardian. **Thrown Axe** (a 1.6 s cast, 1.4×, every 9 s); **Blight** (5 m all round, 1.2× a blow, 1.6 s to come, every 12 s). Blows can't be interrupted |
| Arcanist Doan | 1100 | 23 | 1.1 s | 60 | Scarlet Monastery Library's guardian. **Arcane Explosion** (4 m all round, 1× a blow, 1.3 s to come, every 9 s); **Detonation** (7 m all round, 1.8× a blow, 2.6 s to come, every 17 s). Blows can't be interrupted |
| High Inquisitor Whitemane | 1150 | 23 | 1.1 s | 60 | Scarlet Monastery Cathedral's guardian. **Holy Smite** (a 2 s cast, 1.5×, every 9 s); **Heal** (below 60% health, a 2.8 s cast for 6% of it back, every 22 s). Blows can't be interrupted |
| Darkmaster Gandling | 1200 | 25 | 1.1 s | 60 | Scholomance's guardian. **Shadow Bolt** (a 2 s cast, 1.5×, every 9 s); **Harsh Lesson** (5 m all round, 1.2× a blow, 1.6 s to come, every 12 s); **Rise!** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Gath'Ilzogg | 1400 | 26 | 1.05 s | 60 | Redridge Mountains's guardian. **Shield Rush** (from 5 m or further, 1.2×, every 12 s); **Sundering Blow** (4 m all round, 1.3× a blow, 1.4 s to come, every 10 s). Blows can't be interrupted |
| Chieftain Nek'rosh | 1400 | 29 | 1.2 s | 60 | Wetlands's guardian. **Long Cut** (5.5 m all round, 1.3× a blow, 1.6 s to come, every 10 s); **Battle Shout** (below 35% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Warlord Krom'zar | 1350 | 28 | 1.05 s | 60 | The Barrens's guardian. **Lance Charge** (from 6 m or further, 1.3×, every 10 s); **Trample** (4.5 m all round, 1.1× a blow, 1.4 s to come, every 12 s); **Battle Shout** (below 30% health: 1.25× as hard and as fast). Blows can't be interrupted |
| Mug'thol | 1550 | 32 | 1.35 s | 60 | Alterac Mountains's guardian. **Ground Slam** (5.5 m all round, 1.3× a blow, 1.7 s to come, every 11 s); **Crown of Will** (a 2 s cast, 1.3×, every 13 s). Blows can't be interrupted |
| King Gordok | 1550 | 34 | 1.4 s | 60 | Dire Maul North's guardian. **Berserker Charge** (from 5.5 m or further, 1.2×, every 13 s); **War Stomp** (6 m all round, 1.2× a blow, 1.7 s to come, every 11 s); **Mortal Strike** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Taragaman the Hungerer | 1250 | 25 | 1.25 s | 60 | Ragefire Chasm's guardian. **Fire Nova** (5.5 m all round, 1.3× a blow, 1.6 s to come, every 10 s); **Uppercut** (from 5 m or further, 1.2×, every 13 s). Blows can't be interrupted |
| Helcular | 1150 | 24 | 1.1 s | 60 | Hillsbrad Foothills's guardian. **Shadow Bolt** (a 2 s cast, 1.5×, every 9 s); **The Rod's Gift** (below 50% health, a 2.8 s cast for 6% of it back, every 24 s); **Raise Dead** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Bloodmage Thalnos | 1100 | 23 | 1.1 s | 60 | Scarlet Monastery Graveyard's guardian. **Flame Spike** (5 m all round, 1.3× a blow, 1.7 s to come, every 11 s); **Shadow Bolt** (a 2 s cast, 1.5×, every 9 s). Blows can't be interrupted |
| Chief Ukorz Sandscalp | 1400 | 29 | 1.15 s | 60 | Zul'Farrak's guardian. **Wide Slash** (5 m all round, 1.3× a blow, 1.5 s to come, every 10 s); **Leap** (from 5 m or further, 1.1×, every 12 s); **Frenzy** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Charlga Razorflank | 1150 | 24 | 1.1 s | 60 | Razorfen Kraul's guardian. **Chain Bolt** (a 2 s cast, 1.5×, every 9 s); **Renew** (below 60% health, a 2.8 s cast for 6% of it back, every 24 s); **Bramble Burst** (5 m all round, 1.1× a blow, 1.7 s to come, every 13 s). Blows can't be interrupted |
| Emperor Dagran Thaurissan | 1500 | 31 | 1.2 s | 60 | Blackrock Depths's guardian. **Hand of Thaurissan** (a 2 s cast, 1.4×, every 9 s); **Hammerfall** (5.5 m all round, 1.3× a blow, 1.7 s to come, every 12 s); **Avatar of Flame** (below 35% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Prince Tortheldrin | 1400 | 30 | 0.9 s | 60 | Dire Maul West's guardian. **Whirlwind** (5 m all round, 1.4× a blow, 1.5 s to come, every 10 s); **Arcane Blast** (a 2 s cast, 1.4×, every 11 s); **Thrash** (below 30% health: 1.25× as hard and as fast). Blows can't be interrupted |
| Araj the Summoner | 1250 | 26 | 1.1 s | 60 | Western Plaguelands's guardian. **Frostbolt** (a 2 s cast, 1.5×, every 9 s); **Frost Nova** (5.5 m all round, 1.2× a blow, 1.7 s to come, every 12 s); **Summon Berserkers** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Amnennar the Coldbringer | 1150 | 25 | 1.1 s | 60 | Razorfen Downs's guardian. **Frostbolt** (a 1.9 s cast, 1.5×, every 8 s); **Frost Nova** (6 m all round, 1.3× a blow, 1.6 s to come, every 11 s); **Summon Frost Spectres** (3 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Lord Kazzak | 1550 | 33 | 1.25 s | 60 | Blasted Lands's guardian. **Shadow Volley** (6 m all round, 1.3× a blow, 1.7 s to come, every 10 s); **Void Bolt** (a 2 s cast, 1.4×, every 12 s); **Capture Soul** (below 50% health, a 2.8 s cast for 5% of it back, every 26 s); **Supreme** (below 25% health: 1.35× as hard and as fast). Blows can't be interrupted |
| Lord Azrethoc | 1350 | 22 | 1.2 s | 60 | Desolace's guardian. **Bellow** (5.5 m all round, 1.2× a blow, 1.6 s to come, every 10 s); **Rush** (from 5 m or further, 1.2×, every 13 s); **Enrage** (below 30% health: 1.15× as hard and as fast). Blows can't be interrupted |
| Mekgineer Thermaplugg | 1700 | 29 | 1.25 s | 60 | Gnomeregan's guardian. **Steam Blast** (5.5 m all round, 1.3× a blow, 1.7 s to come, every 11 s); **Knock Away** (from 5 m or further, 1.2×, every 13 s); **Rocket** (a 2 s cast, 1.4×, every 12 s); **Activate Bomb** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Vile Priestess Hexx | 1100 | 24 | 1.1 s | 60 | The Hinterlands's guardian. **Shadow Word: Pain** (a 2 s cast, 1.5×, every 9 s); **Greater Heal** (below 60% health, a 2.8 s cast for 6% of it back, every 24 s). Blows can't be interrupted |
| Omen | 1550 | 30 | 1.1 s | 60 | Moonglade's guardian. **Starfall** (6 m all round, 1.3× a blow, 1.7 s to come, every 11 s); **Pounce** (from 5 m or further, 1.2×, every 12 s); **Both Heads** (below 30% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Aku'mai | 1500 | 29 | 1.3 s | 60 | Blackfathom Deeps's guardian. **Poison Cloud** (6 m all round, 1.2× a blow, 1.7 s to come, every 10 s); **Venom Spit** (a 2 s cast, 1.3×, every 12 s); **Frenzied Rage** (below 35% health: 1.3× as hard and as fast). Blows can't be interrupted |
| Archaedas | 1550 | 32 | 1.4 s | 60 | Uldaman's guardian. **Ground Tremor** (6 m all round, 1.3× a blow, 1.7 s to come, every 10 s); **Hammer Rush** (from 5 m or further, 1.2×, every 14 s); **Awaken Earthen Guardian** (2 run in at 66%, 33% health). Blows can't be interrupted |
| Old Crystalbark | 1550 | 31 | 1.4 s | 60 | Borean Tundra's guardian. **Uncontrollable Energy** (6 m all round, 1.3× a blow, 1.8 s to come, every 10 s); **Crystal Sap** (below 50% health, a 3 s cast for 6% of it back, every 25 s). Blows can't be interrupted |
| Perobas the Bloodthirster | 1400 | 29 | 0.95 s | 60 | Howling Fjord's guardian. **Pounce** (from 5 m or further, 1.2×, every 10 s); **Bloodthirst** (below 55% health, a 2.6 s cast for 6% of it back, every 24 s); **Enrage** (below 30%, 1.3× a blow and quicker). Blows can't be interrupted |
| Thel'zan the Duskbringer | 1450 | 30 | 1.1 s | 60 | Dragonblight's guardian. **Frostbolt** (a 1.8 s cast, 1.4×, every 8 s); **Frost Nova** (5.5 m all round, 1.1× a blow, 1.6 s to come, every 12 s). Blows can't be interrupted |
| Ursoc | 1650 | 32 | 1.15 s | 60 | Grizzly Hills's guardian. **Overwhelm** (4.2 m all round, 1.4× a blow, 1.3 s to come, every 10 s); **Barrelling Momentum** (from 5 m or further, 1.3×, every 12 s); **Roaring Cacophony** (7 m all round, 1× a blow, 1.8 s to come, every 17 s); **Blood Frenzy** (below 30%, 1.3× a blow and quicker). Blows can't be interrupted |
| Overlord Drakuru | 1500 | 31 | 1.1 s | 60 | Zul'Drak's guardian. **Shadow Bolt** (a 1.8 s cast, 1.4×, every 9 s); **Blight Crystal** (5.5 m all round, 1.2× a blow, 1.6 s to come, every 12 s); **Overlord** (below 25%, 1.3× a blow and quicker). Blows can't be interrupted |
| King Krush | 1650 | 34 | 1.4 s | 60 | Sholazar Basin's guardian. **Rushing Charge** (from 6 m or further, 1.3×, every 11 s); **Tail Sweep** (5 m all round, 1.2× a blow, 1.4 s to come, every 10 s); **Ferocity** (below 30%, 1.3× a blow and quicker). Blows can't be interrupted |
| Time-Lost Proto-Drake | 1550 | 32 | 1.2 s | 60 | The Storm Peaks's guardian. **Time Shift** (a 1.8 s cast, 1.4×, every 8 s); **Time Lapse** (6 m all round, 1.2× a blow, 1.6 s to come, every 12 s); **Turn Back** (below 45% health, a 3 s cast for 7% of it back, every 28 s). Blows can't be interrupted |
| The Black Knight | 1650 | 34 | 1.15 s | 60 | Icecrown's guardian. **Obliterate** (4.2 m all round, 1.4× a blow, 1.4 s to come, every 9 s); **Death Grip** (from 5 m or further, 1.1×, every 12 s); **Death and Decay** (6.5 m all round, 1.1× a blow, 1.9 s to come, every 16 s); **Army of the Dead** (4 run in at 50% health). Blows can't be interrupted |
| Vyragosa | 1500 | 31 | 1.2 s | 60 | Crystalsong Forest's guardian. **Frost Breath** (a 1.8 s cast, 1.4×, every 8 s); **Frost Cleave** (5 m all round, 1.2× a blow, 1.4 s to come, every 11 s); **Enrage** (below 30%, 1.25× a blow and quicker). Blows can't be interrupted |
| Archavon the Warder | 1850 | 36 | 1.55 s | 60 | Wintergrasp's guardian. **Stomp** (6.5 m all round, 1.3× a blow, 1.8 s to come, every 10 s); **Rock Shards** (a 1.8 s cast, 1.3×, every 8 s); **Crushing Leap** (from 6 m or further, 1.2×, every 14 s); **Berserk** (below 25%, 1.3× a blow and quicker). Blows can't be interrupted |
| Princess Theradras | 1550 | 31 | 1.35 s | 60 | Maraudon's guardian. **Dust Field** (6 m all round, 1.3× a blow, 1.7 s to come, every 10 s); **Boulder** (a 2 s cast, 1.5×, every 11 s). Blows can't be interrupted |
| Baron Rivendare | 1600 | 33 | 1.15 s | 60 | Stratholme Service Entrance's guardian. **Ride Down** (from 5 m or further, 1.3×, every 11 s); **Unholy Aura** (5.5 m all round, 1.2× a blow, 1.6 s to come, every 12 s); **Shadow Bolt** (a 2 s cast, 1.4×, every 13 s); **Raise Dead** (4 run in at 65%, 35% health). Blows can't be interrupted |
| Fel Reaver | 1850 | 36 | 1.55 s | 60 | Hellfire Peninsula's guardian: **War Stomp**, **Belching Smog**, **Ground Tremor**. Blows can't be interrupted |
| Boglash | 1550 | 31 | 1.2 s | 60 | Zangarmarsh's guardian: **Chain Lightning**, **Static Field**, **Trample**. Blows can't be interrupted |
| Terokk | 1600 | 33 | 1.05 s | 60 | Terokkar Forest's guardian: **Shadow Bolt Volley**, **Cleave**, **Chosen One**, **Divine Shield**. Blows can't be interrupted |
| Durn the Hungerer | 1850 | 36 | 1.5 s | 60 | Nagrand's guardian: **War Stomp**, **Charge**, **Decrepit Hunger**. Blows can't be interrupted |
| Grulloc | 1800 | 35 | 1.45 s | 60 | Blade's Edge's guardian: **Bone Crunch**, **Hurl Boulder**, **Grow**. Blows can't be interrupted |
| Dimensius the All-Devouring | 1700 | 34 | 1.35 s | 60 | Netherstorm's guardian: **Shadow Spiral**, **Shadow Vault**, **Devour**, **Spawn of Dimensius** (4 run in at 75%, 40% health). Blows can't be interrupted |
| Doomwalker | 1950 | 37 | 1.6 s | 60 | Shadowmoon Valley's guardian: **Overrun**, **Earthquake**, **Chain Lightning**, **Crush Armor**. Blows can't be interrupted |
| Vazruden the Herald | 1650 | 33 | 1.25 s | 60 | Hellfire Ramparts's guardian: **Fireball**, **Cone of Fire**, **Bellowing Roar**, **Nazan** (1 run in at 40% health). Blows can't be interrupted |
| Keli'dan the Breaker | 1450 | 29 | 1.1 s | 60 | The Blood Furnace's guardian: **Shadow Bolt Volley**, **Burning Nova**. Blows can't be interrupted |
| Warchief Kargath Bladefist | 1700 | 34 | 1.05 s | 60 | The Shattered Halls's guardian: **Blade Dance**, **Bladefist**, **Bloodlust**, **Shattered Hand Assassins** (2 run in at 90%, 60%, 30% health). Blows can't be interrupted |
| Quagmirran | 1650 | 33 | 1.4 s | 60 | The Slave Pens's guardian: **Acid Spray**, **Uppercut**, **Poison Volley**. Blows can't be interrupted |
| The Black Stalker | 1500 | 30 | 1.15 s | 60 | The Underbog's guardian: **Chain Lightning**, **Static Charge**, **Spore Striders** (3 run in at 65%, 35% health). Blows can't be interrupted |
| Warlord Kalithresh | 1650 | 33 | 1.15 s | 60 | The Steamvault's guardian: **Head Crack**, **Impale**, **Warlord's Rage**. Blows can't be interrupted |
| Nexus-Prince Shaffar | 1450 | 29 | 1.1 s | 60 | Mana-Tombs's guardian: **Frostbolt**, **Frost Nova**, **Ethereal Beacon** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Exarch Maladaar | 1550 | 30 | 1.15 s | 60 | Auchenai Crypts's guardian: **Ribbon of Souls**, **Soul Scream**, **Stolen Soul**, **Summon Avatar** (1 run in at 25% health). Blows can't be interrupted |
| Talon King Ikiss | 1450 | 29 | 1.1 s | 60 | Sethekk Halls's guardian: **Arcane Explosion**, **Arcane Volley**. Blows can't be interrupted |
| Murmur | 1900 | 36 | 1.5 s | 60 | Shadow Labyrinth's guardian: **Sonic Boom**, **Murmur's Touch**, **Resonance**. Blows can't be interrupted |
| Epoch Hunter | 1550 | 31 | 1.2 s | 60 | Old Hillsbrad Foothills's guardian: **Sand Breath**, **Wing Buffet**. Blows can't be interrupted |
| Aeonus | 1750 | 34 | 1.4 s | 60 | The Black Morass's guardian: **Sand Breath**, **Cleave**, **Time Stop**. Blows can't be interrupted |
| Pathaleon the Calculator | 1450 | 29 | 1.05 s | 60 | The Mechanar's guardian: **Arcane Torrent**, **Mana Tap**, **Arcane Bolt**, **Summon Nether Wraiths** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Warp Splinter | 1700 | 34 | 1.45 s | 60 | The Botanica's guardian: **War Stomp**, **Arcane Volley**, **Drink the Saplings**, **Summon Saplings** (3 run in at 70%, 40% health). Blows can't be interrupted |
| Harbinger Skyriss | 1650 | 32 | 1.2 s | 60 | The Arcatraz's guardian: **Mind Rend**, **Fear**, **Harbinger's Illusion** (1 run in at 66%, 33% health). Blows can't be interrupted |
| Kael'thas Sunstrider | 1700 | 33 | 1.05 s | 60 | Magisters' Terrace's guardian: **Pyroblast**, **Flame Strike**, **Gravity Lapse**, **Sunblade Guard**, **Summon Phoenix** (1 run in at 90%, 50% health). Blows can't be interrupted |
| Ingvar the Plunderer | 1700 | 34 | 1.15 s | 60 | Utgarde Keep's guardian: **Smash**, **Staggering Roar**, **Annhylde's Call**. Blows can't be interrupted |
| King Ymiron | 1850 | 35 | 1.15 s | 60 | Utgarde Pinnacle's guardian: **Dark Slash**, **Bane**, **Spirit Strike**, **Summon Avenging Spirits** (4 run in at 33% health). Blows can't be interrupted |
| Keristrasza | 1650 | 33 | 1.4 s | 60 | The Nexus's guardian: **Crystalfire Breath**, **Intense Cold**, **Crystallize**. Blows can't be interrupted |
| Ley-Guardian Eregos | 1700 | 33 | 1.4 s | 60 | The Oculus's guardian: **Arcane Volley**, **Planar Shift**, **Enraged Assault**, **Ley-Whelps** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Anub'arak | 1800 | 35 | 1.35 s | 60 | Azjol-Nerub's guardian: **Pound**, **Impaling Spines**, **Leeching Swarm**, **Carrion Beetles**, **Carrion Beetles** (4 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Herald Volazj | 1650 | 31 | 1.3 s | 60 | Ahn'kahet's guardian: **Mind Flay**, **Shadow Bolt Volley**, **Shiver**, **Insanity** (1 run in at 66%, 33% health). Blows can't be interrupted |
| The Prophet Tharon'ja | 1600 | 32 | 1.15 s | 60 | Drak'Tharon Keep's guardian: **Lightning Breath**, **Curse of Life**, **Poison Cloud**. Blows can't be interrupted |
| Cyanigosa | 1700 | 33 | 1.35 s | 60 | The Violet Hold's guardian: **Blizzard Breath**, **Arcane Vacuum**, **Tail Sweep**. Blows can't be interrupted |
| Gal'darah | 1650 | 33 | 1.05 s | 60 | Gundrak's guardian: **Stampede**, **Whirling Slash**, **Rhino's Blood**. Blows can't be interrupted |
| Sjonnir The Ironshaper | 1650 | 32 | 1.1 s | 60 | Halls of Stone's guardian: **Lightning Ring**, **Chain Lightning**, **Forged Iron** (3 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Loken | 1850 | 35 | 1.35 s | 60 | Halls of Lightning's guardian: **Lightning Nova**, **Arc Lightning**, **Pulsing Shockwave**. Blows can't be interrupted |
| Mal'Ganis | 1700 | 33 | 1.1 s | 60 | The Culling of Stratholme's guardian: **Mind Blast**, **Carrion Swarm**, **Sleep**, **Vampiric Touch**. Blows can't be interrupted |
| The Black Knight | 1600 | 32 | 1.05 s | 60 | Trial of the Champion's guardian: **Icy Touch**, **Death's Respite**, **No Flesh Left**, **Army of the Dead** (4 run in at 66% health). Blows can't be interrupted |
| Devourer of Souls | 1650 | 32 | 1.25 s | 60 | The Forge of Souls's guardian: **Phantom Blast**, **Wailing Souls**, **Well of Souls**, **Unleashed Souls** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Scourgelord Tyrannus | 1700 | 34 | 1.1 s | 60 | Pit of Saron's guardian: **Forceful Smash**, **Icy Blast**, **Unholy Power**. Blows can't be interrupted |
| Marwyn | 1600 | 32 | 1.05 s | 60 | Halls of Reflection's guardian: **Obliterate**, **Well of Corruption**, **Shared Suffering**. Blows can't be interrupted |
| Lord Marrowgar | 3000 | 45 | 1.25 s | 60 | One of Icecrown Citadel's bosses: **Bone Storm**, **Coldflame**. Blows can't be interrupted |
| Lady Deathwhisper | 2850 | 44 | 1.15 s | 60 | One of Icecrown Citadel's bosses: **Shadow Bolt**, **Death and Decay**, **Frostbolt Volley**, **Rise Up, Servants** (2 run in at 70%, 35% health). Blows can't be interrupted |
| High Overlord Saurfang | 2900 | 45 | 1.05 s | 60 | One of Icecrown Citadel's bosses: the Gunship Battle, three boarders at a time and nine to sink her, over by rocket pack to thaw your cannons at 67%, 33% (docs/raid-encounters.md); the Horde's own meet Muradin Bronzebeard and The Skybreaker. Blows can't be interrupted |
| Valithria Dreamwalker | 2900 | 44 | 1.2 s | 60 | One of Icecrown Citadel's bosses: she's never hurt; slay those who come for her to heal her from 50% to 100% (docs/raid-encounters.md). Blows can't be interrupted |
| Deathbringer Saurfang | 3050 | 46 | 1.1 s | 60 | One of Icecrown Citadel's bosses: **Blood Nova**, **Boiling Blood**, **Rune of Blood**, **Call Blood Beasts** (2 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Festergut | 3050 | 45 | 1.25 s | 60 | One of Icecrown Citadel's bosses: **Pungent Blight**, **Gaseous Blight**, **Vile Gas**. Blows can't be interrupted |
| Rotface | 3050 | 45 | 1.25 s | 60 | One of Icecrown Citadel's bosses: **Slime Spray**, **Mutated Infection**, **Ooze Flood**, **Sticky Oozes** (2 run in at 70%, 35% health). Blows can't be interrupted |
| Professor Putricide | 3150 | 46 | 1.1 s | 60 | One of Icecrown Citadel's bosses: **Malleable Goo**, **Choking Gas Bomb**, **Slime Puddle**, **Unstable Experiment** (2 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Prince Valanar | 2750 | 43 | 1.05 s | 60 | One of Icecrown Citadel's bosses: **Kinetic Bomb**, **Empowered Shock Vortex**, **Invocation of Blood**. Blows can't be interrupted |
| Prince Keleseth | 2650 | 43 | 1.05 s | 60 | One of Icecrown Citadel's bosses: **Shadow Lance**, **Shadow Resonance**, **Dark Nucleus**. Blows can't be interrupted |
| Prince Taldaram | 2700 | 43 | 1.05 s | 60 | One of Icecrown Citadel's bosses: **Conjure Flame**, **Glittering Sparks**, **Vampire's Step**. Blows can't be interrupted |
| Blood-Queen Lana'thel | 3200 | 46 | 1.1 s | 60 | One of Icecrown Citadel's bosses: **Bloodbolt Whirl**, **Twilight Bloodbolt**, **Swarming Shadows**, **Vampiric Bite**. Blows can't be interrupted |
| Sister Svalna | 2750 | 43 | 1.1 s | 60 | One of Icecrown Citadel's bosses: **Impaling Spear**, **Caress of Death**, **Revive Champion** (2 run in at 95% health). Blows can't be interrupted |
| Sindragosa | 3500 | 47 | 1.3 s | 60 | One of Icecrown Citadel's bosses: **Frost Breath**, **Blistering Cold**, **Ice Tomb**. Blows can't be interrupted |
| The Lich King | 4200 | 48 | 1.15 s | 60 | Icecrown Citadel's guardian: **Remorseless Winter**, **Soul Reaper**, **Defile**, **Summon Val'kyr** (1 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Gormok the Impaler | 2750 | 43 | 1.2 s | 60 | One of Trial of the Crusader's bosses: **Impale**, **Staggering Stomp**, **Rising Anger** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Dreadscale | 2550 | 42 | 1.1 s | 60 | One of Trial of the Crusader's bosses: **Molten Spew**, **Fire Spit**, **Burning Bile**. Blows can't be interrupted |
| Acidmaw | 2550 | 42 | 1.1 s | 60 | One of Trial of the Crusader's bosses: **Acidic Spew**, **Acid Spit**, **Paralytic Toxin**. Blows can't be interrupted |
| Icehowl | 3000 | 45 | 1.3 s | 60 | One of Trial of the Crusader's bosses: **Furious Charge**, **Massive Crash**, **Arctic Breath**. Blows can't be interrupted |
| Lord Jaraxxus | 3050 | 46 | 1.2 s | 60 | One of Trial of the Crusader's bosses: **Fel Fireball**, **Legion Flame**, **Fel Lightning**, **Infernal Eruption** (1 run in at 70%, 35% health). Blows can't be interrupted |
| Gorgrim Shadowcleave | 2700 | 45 | 1 s | 60 | One of Trial of the Crusader's bosses: the Faction Champions, six of the other side's fourteen at once, two of them healers (docs/raid-encounters.md). Blows can't be interrupted |
| Fjola Lightbane | 2700 | 43 | 1.05 s | 60 | One of Trial of the Crusader's bosses: **Light Vortex**, **Surge of Light**, **Twin Spike**. Blows can't be interrupted |
| Eydis Darkbane | 2700 | 43 | 1.05 s | 60 | One of Trial of the Crusader's bosses: **Dark Vortex**, **Surge of Darkness**, **Twin Spike**. Blows can't be interrupted |
| Anub'arak | 3700 | 46 | 1.25 s | 60 | Trial of the Crusader's guardian: **Impale**, **Leeching Swarm**, **Freezing Slash**, **Nerubian Burrowers** (2 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Flame Leviathan | 2700 | 42 | 1.2 s | 60 | One of Ulduar's bosses: **Flame Vents**, **Battering Ram**, **Missile Barrage**. Blows can't be interrupted |
| Ignis the Furnace Master | 2750 | 43 | 1.3 s | 60 | One of Ulduar's bosses: **Flame Jets**, **Scorch**, **Activate Constructs** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Razorscale | 2700 | 43 | 1.15 s | 60 | One of Ulduar's bosses: **Flame Breath**, **Devouring Flame**, **Wing Buffet**. Blows can't be interrupted |
| XT-002 Deconstructor | 2850 | 44 | 1.35 s | 60 | One of Ulduar's bosses: **Tympanic Tantrum**, **Gravity Bomb**, **New Toys** (3 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Steelbreaker | 2600 | 43 | 1.25 s | 60 | One of Ulduar's bosses: **High Voltage**, **Fusion Punch**, **Static Disruption**. Blows can't be interrupted |
| Runemaster Molgeim | 2450 | 41 | 1.1 s | 60 | One of Ulduar's bosses: **Rune of Death**, **Shield of Runes**, **Rune of Summoning** (3 run in at 70%, 40% health). Blows can't be interrupted |
| Stormcaller Brundir | 2350 | 40 | 1.05 s | 60 | One of Ulduar's bosses: **Overload**, **Chain Lightning**, **Lightning Whirl**. Blows can't be interrupted |
| Kologarn | 2900 | 45 | 1.4 s | 60 | One of Ulduar's bosses: **Shockwave**, **Focused Eyebeam**, **Stone Rubble**. Blows can't be interrupted |
| Auriaya | 2700 | 42 | 1.05 s | 60 | One of Ulduar's bosses: **Terrifying Screech**, **Sonic Screech**, **Guardian Swarm** (3 run in at 80%, 50%, 25% health). Blows can't be interrupted |
| Hodir | 2850 | 44 | 1.35 s | 60 | One of Ulduar's bosses: **Flash Freeze**, **Icicle**, **Frozen Blows**. Blows can't be interrupted |
| Thorim | 2900 | 45 | 1.2 s | 60 | One of Ulduar's bosses: **Chain Lightning**, **Unbalancing Strike**, **Lightning Charge**. Blows can't be interrupted |
| Freya | 2800 | 42 | 1.1 s | 60 | One of Ulduar's bosses: **Sunbeam**, **Nature's Fury**, **Allies of Nature** (3 run in at 80%, 60%, 40%, 20% health). Blows can't be interrupted |
| Mimiron | 3000 | 45 | 1.25 s | 60 | One of Ulduar's bosses: **Shock Blast**, **Plasma Blast**, **Laser Barrage**, **Assault Bots** (3 run in at 70%, 45%, 20% health). Blows can't be interrupted |
| General Vezax | 3050 | 46 | 1.25 s | 60 | One of Ulduar's bosses: **Shadow Crash**, **Surge of Darkness**, **Searing Flames**. Blows can't be interrupted |
| Algalon the Observer | 3500 | 46 | 1.2 s | 60 | One of Ulduar's bosses: **Big Bang**, **Cosmic Smash**, **Quantum Strike**, **Living Constellations** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Yogg-Saron | 3950 | 46 | 1.4 s | 60 | Ulduar's guardian: **Lunatic Gaze**, **Death Ray**, **Deafening Roar**, **Crusher Tentacles** (1 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Tenebron | 2350 | 40 | 1.2 s | 60 | One of The Obsidian Sanctum's bosses: **Shadow Breath**, **Shadow Fissure**, **Hatch the Clutch** (3 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Shadron | 2400 | 41 | 1.2 s | 60 | One of The Obsidian Sanctum's bosses: **Shadow Breath**, **Gift of Twilight**, **Shadow Fissure**. Blows can't be interrupted |
| Vesperon | 2450 | 42 | 1.15 s | 60 | One of The Obsidian Sanctum's bosses: **Twilight Torment**, **Shadow Breath**, **Shadow Fissure**. Blows can't be interrupted |
| Sartharion | 3500 | 46 | 1.3 s | 60 | The Obsidian Sanctum's guardian: **Flame Breath**, **Flame Tsunami**, **Tail Lash**, **Berserk**. Blows can't be interrupted |
| Malygos | 3800 | 46 | 1.3 s | 60 | The Eye of Eternity's guardian: **Arcane Breath**, **Vortex**, **Surge of Power**, **Power Sparks** (3 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Koralon the Flame Watcher | 2800 | 44 | 1.25 s | 60 | One of Vault of Archavon's bosses: **Burning Fury**, **Meteor Fists**, **Flaming Cinder**. Blows can't be interrupted |
| Emalon the Storm Watcher | 2750 | 43 | 1.25 s | 60 | One of Vault of Archavon's bosses: **Lightning Nova**, **Chain Lightning**. Blows can't be interrupted |
| Toravon the Ice Watcher | 2850 | 44 | 1.3 s | 60 | One of Vault of Archavon's bosses: **Whiteout**, **Freezing Ground**, **Frozen Mallet**. Blows can't be interrupted |
| Archavon the Stone Watcher | 3500 | 46 | 1.35 s | 60 | Vault of Archavon's guardian: **Crushing Leap**, **Stomp**, **Rock Shards**, **Berserk**. Blows can't be interrupted |
| Saviana Ragefire | 2550 | 43 | 1.15 s | 60 | One of The Ruby Sanctum's bosses: **Flame Breath**, **Conflagration**, **Enrage**. Blows can't be interrupted |
| Baltharus the Warborn | 2600 | 44 | 1.05 s | 60 | One of The Ruby Sanctum's bosses: **Blade Tempest**, **Repelling Wave**, **Cleave**. Blows can't be interrupted |
| General Zarithrian | 2650 | 44 | 1.15 s | 60 | One of The Ruby Sanctum's bosses: **Cleave Armor**, **Intimidating Roar**, **Onyx Flamecallers** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Halion | 3850 | 47 | 1.3 s | 60 | The Ruby Sanctum's guardian: **Dark Breath**, **Meteor Strike**, **Twilight Cutter**, **Tail Lash**. Blows can't be interrupted |
| Akil'zon | 2300 | 39 | 1.1 s | 60 | One of Zul'Aman's bosses: **Gust of Wind**, **Call Lightning**, **Electrical Storm**. Blows can't be interrupted |
| Nalorakk | 2500 | 42 | 1.15 s | 60 | One of Zul'Aman's bosses: **Surge**, **Brutal Swipe**, **Shape of the Bear**. Blows can't be interrupted |
| Jan'alai | 2450 | 40 | 1.1 s | 60 | One of Zul'Aman's bosses: **Flame Breath**, **Fire Bombs**, **Hatch All Eggs** (3 run in at 80%, 35% health). Blows can't be interrupted |
| Halazzi | 2500 | 42 | 1 s | 60 | One of Zul'Aman's bosses: **Saber Lash**, **Earth Shock**, **Spirit of the Lynx** (2 run in at 70%, 40% health). Blows can't be interrupted |
| Hex Lord Malacrass | 2600 | 41 | 1.1 s | 60 | One of Zul'Aman's bosses: **Spirit Bolts**, **Siphon Soul**, **Drain Power**. Blows can't be interrupted |
| Zul'jin | 3300 | 45 | 1.05 s | 60 | Zul'Aman's guardian: **Whirlwind**, **Creeping Paralysis**, **Lightning Storm**, **Shape of the Dragonhawk**. Blows can't be interrupted |
| Kalecgos | 2700 | 42 | 1.3 s | 60 | One of Sunwell Plateau's bosses: **Frost Breath**, **Arcane Buffet**, **Tail Lash**. Blows can't be interrupted |
| Sathrovarr the Corruptor | 2550 | 42 | 1.1 s | 60 | One of Sunwell Plateau's bosses: **Curse of Boundless Agony**, **Shadow Bolt**, **Corrupting Strike**. Blows can't be interrupted |
| Brutallus | 2900 | 46 | 1.25 s | 60 | One of Sunwell Plateau's bosses: **Meteor Slash**, **Burn**, **Stomp**. Blows can't be interrupted |
| Felmyst | 2850 | 43 | 1.3 s | 60 | One of Sunwell Plateau's bosses: **Gas Nova**, **Fog of Corruption**, **Unyielding Dead** (4 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Grand Warlock Alythess | 2100 | 41 | 1.05 s | 60 | One of Sunwell Plateau's bosses: **Conflagration**, **Blaze**. Blows can't be interrupted |
| Lady Sacrolash | 2100 | 42 | 0.95 s | 60 | One of Sunwell Plateau's bosses: **Shadow Nova**, **Confounding Blow**. Blows can't be interrupted |
| M'uru | 2600 | 42 | 1.25 s | 60 | One of Sunwell Plateau's bosses: **Negative Energy**, **Darkness**, **Void Sentinels** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Entropius | 2600 | 44 | 1.15 s | 60 | One of Sunwell Plateau's bosses: **Singularity**, **Negative Energy**, **Collapse**. Blows can't be interrupted |
| Kil'jaeden | 3900 | 47 | 1.25 s | 60 | Sunwell Plateau's guardian: **Legion Lightning**, **Fire Bloom**, **Darkness of a Thousand Souls**, **Summon Shield Orb** (2 run in at 85%, 55%, 25% health). Blows can't be interrupted |
| High Warlord Naj'entus | 2450 | 41 | 1.15 s | 60 | One of The Black Temple's bosses: **Impaling Spine**, **Needle Spine**, **Tidal Burst**. Blows can't be interrupted |
| Supremus | 2700 | 43 | 1.3 s | 60 | One of The Black Temple's bosses: **Hateful Strike**, **Molten Flame**, **Fixated**, **Volcano**. Blows can't be interrupted |
| Shade of Akama | 2400 | 40 | 1 s | 60 | One of The Black Temple's bosses: **Shadow Cleave**, **Broken Bonds**, **Ashtongue Defenders** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Teron Gorefiend | 2550 | 42 | 1.1 s | 60 | One of The Black Temple's bosses: **Crushing Shadows**, **Incinerate**, **Shadow of Death**, **Shadowy Constructs** (3 run in at 70%, 40% health). Blows can't be interrupted |
| Gurtogg Bloodboil | 2700 | 44 | 1.25 s | 60 | One of The Black Temple's bosses: **Bloodboil**, **Arcing Smash**, **Fel Rage**. Blows can't be interrupted |
| Reliquary of Souls | 2650 | 42 | 1.2 s | 60 | One of The Black Temple's bosses: **Aura of Suffering**, **Deaden**, **Soul Scream**, **Enslaved Souls** (3 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Mother Shahraz | 2600 | 43 | 1.05 s | 60 | One of The Black Temple's bosses: **Saber Lash**, **Fatal Attraction**, **Sinful Beam**, **Frenzy**. Blows can't be interrupted |
| Gathios the Shatterer | 1800 | 40 | 1.05 s | 60 | One of The Black Temple's bosses: **Consecration**, **Hammer of Justice**. Blows can't be interrupted |
| High Nethermancer Zerevor | 1600 | 39 | 1.05 s | 60 | One of The Black Temple's bosses: **Flamestrike**, **Blizzard**. Blows can't be interrupted |
| Lady Malande | 1600 | 38 | 1.05 s | 60 | One of The Black Temple's bosses: **Empowered Smite**, **Circle of Healing**. Blows can't be interrupted |
| Veras Darkshadow | 1700 | 40 | 0.9 s | 60 | One of The Black Temple's bosses: **Deadly Poison**, **Vanish**. Blows can't be interrupted |
| Illidan Stormrage | 3600 | 46 | 1.05 s | 60 | The Black Temple's guardian: **Shear**, **Flame Crash**, **Eye Blast**, **The Demon Within**, **Flames of Azzinoth** (2 run in at 65% health). Blows can't be interrupted |
| Hydross the Unstable | 2300 | 39 | 1.15 s | 60 | One of Serpentshrine Cavern's bosses: **Water Tomb**, **Vile Sludge**, **Mark of Corruption**, **Spawn of Hydross** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| The Lurker Below | 2450 | 40 | 1.3 s | 60 | One of Serpentshrine Cavern's bosses: **Spout**, **Whirl**, **Geyser**, **Coilfang Ambushers** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Leotheras the Blind | 2400 | 41 | 0.95 s | 60 | One of Serpentshrine Cavern's bosses: **Whirlwind**, **Chaos Blast**, **Insidious Whisper**, **The Demon Within**. Blows can't be interrupted |
| Fathom-Lord Karathress | 2400 | 40 | 1.15 s | 60 | One of Serpentshrine Cavern's bosses: **Cataclysmic Bolt**, **Sear Nova**, **Blessing of the Tides**. Blows can't be interrupted |
| Morogrim Tidewalker | 2600 | 42 | 1.3 s | 60 | One of Serpentshrine Cavern's bosses: **Tidal Wave**, **Watery Grave**, **Earthquake**, **Tidewalkers** (4 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Lady Vashj | 3200 | 43 | 1.15 s | 60 | Serpentshrine Cavern's guardian: **Shock Blast**, **Entangle**, **Forked Lightning**, **Static Charge**, **To Me, My Children** (2 run in at 75%, 55%, 35% health). Blows can't be interrupted |
| Al'ar | 2500 | 40 | 1.1 s | 60 | One of Tempest Keep's bosses: **Flame Quills**, **Flame Patch**, **Dive Bomb**, **Rebirth**, **Embers** (2 run in at 70%, 40% health). Blows can't be interrupted |
| Void Reaver | 2650 | 42 | 1.4 s | 60 | One of Tempest Keep's bosses: **Pounding**, **Arcane Orb**, **Knock Away**. Blows can't be interrupted |
| High Astromancer Solarian | 2300 | 39 | 1.1 s | 60 | One of Tempest Keep's bosses: **Wrath of the Astromancer**, **Blinding Light**, **Arcane Missiles**, **Solarium Agents** (3 run in at 75%, 45% health). Blows can't be interrupted |
| Thaladred the Darkener | 1700 | 40 | 1.1 s | 60 | One of Tempest Keep's bosses: **Psychic Blow**, **Rend**, **Fixed Gaze**. Blows can't be interrupted |
| Lord Sanguinar | 1700 | 39 | 1 s | 60 | One of Tempest Keep's bosses: **Bellowing Roar**, **Crimson Hammer**, **Blood for Blood**. Blows can't be interrupted |
| Grand Astromancer Capernian | 1550 | 38 | 1.05 s | 60 | One of Tempest Keep's bosses: **Conflagration**, **Arcane Burst**. Blows can't be interrupted |
| Master Engineer Telonicus | 1750 | 39 | 1.05 s | 60 | One of Tempest Keep's bosses: **Bomb**, **Remote Toy**, **Shrapnel**. Blows can't be interrupted |
| Kael'thas Sunstrider | 3300 | 43 | 1.1 s | 60 | Tempest Keep's guardian: **Pyroblast**, **Flamestrike**, **Gravity Lapse**, **Power Beyond**, **Phoenix** (1 run in at 80%, 60%, 40% health). Blows can't be interrupted |
| Rage Winterchill | 2350 | 39 | 1.15 s | 60 | One of Hyjal Summit's bosses: **Death & Decay**, **Frost Nova**, **Icebolt**. Blows can't be interrupted |
| Anetheron | 2450 | 41 | 1.1 s | 60 | One of Hyjal Summit's bosses: **Carrion Swarm**, **Sleep**, **Vampiric Aura**, **Towering Infernal** (1 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Kaz'rogal | 2550 | 43 | 1.2 s | 60 | One of Hyjal Summit's bosses: **Malevolent Cleave**, **War Stomp**, **Mark of Kaz'rogal**. Blows can't be interrupted |
| Azgalor | 2700 | 43 | 1.3 s | 60 | One of Hyjal Summit's bosses: **Rain of Fire**, **Howl of Azgalor**, **Cleave**, **Doom** (1 run in at 70%, 40% health). Blows can't be interrupted |
| Archimonde | 3400 | 45 | 1.35 s | 60 | Hyjal Summit's guardian: **Finger of Death**, **Air Burst**, **Doomfire**, **Fear**. Blows can't be interrupted |
| Hyakiss the Lurker | 1500 | 33 | 1 s | 60 | One of Karazhan's bosses: **Hyakiss's Web**, **Acidic Fangs**. Blows can't be interrupted |
| Shadikith the Glider | 1500 | 33 | 0.95 s | 60 | One of Karazhan's bosses: **Sonic Burst**, **Dive**, **Wing Buffet**. Blows can't be interrupted |
| Rokad the Ravager | 1550 | 35 | 0.95 s | 60 | One of Karazhan's bosses: **Ravage**, **Pounce**. Blows can't be interrupted |
| Attumen the Huntsman | 2100 | 38 | 1.05 s | 60 | One of Karazhan's bosses: **Shadow Cleave**, **Berserker Charge**, **Intangible Presence**. Blows can't be interrupted |
| Moroes | 1950 | 37 | 0.9 s | 60 | One of Karazhan's bosses: **Garrote**, **Gouge**, **Frenzy**. Blows can't be interrupted |
| Maiden of Virtue | 2150 | 37 | 1.15 s | 60 | One of Karazhan's bosses: **Repentance**, **Holy Ground**, **Holy Wrath**. Blows can't be interrupted |
| The Big Bad Wolf | 2050 | 39 | 1 s | 60 | One of Karazhan's bosses: **Run Away, Little One**, **Terrifying Howl**, **Wide Swipe**. Blows can't be interrupted |
| The Crone | 1950 | 36 | 1.1 s | 60 | One of Karazhan's bosses: **Chain Lightning**, **Cyclone**. Blows can't be interrupted |
| Romulo and Julianne | 1950 | 37 | 0.95 s | 60 | One of Karazhan's bosses: **Backward Lunge**, **Poisoned Thrust**, **Daring**. Blows can't be interrupted |
| The Curator | 2350 | 39 | 1.25 s | 60 | One of Karazhan's bosses: **Hateful Bolt**, **Arcane Infusion**, **Evocation**, **Astral Flares** (2 run in at 85%, 65%, 45%, 25% health). Blows can't be interrupted |
| Shade of Aran | 2050 | 36 | 1.1 s | 60 | One of Karazhan's bosses: **Flame Wreath**, **Arcane Explosion**, **Frostbolt**, **Circular Blizzard**, **Conjured Elementals** (2 run in at 40% health). Blows can't be interrupted |
| Terestian Illhoof | 2050 | 37 | 1.1 s | 60 | One of Karazhan's bosses: **Shadow Bolt**, **Sacrifice**, **Kil'rek and Friends** (3 run in at 85%, 60%, 35% health). Blows can't be interrupted |
| Netherspite | 2350 | 39 | 1.25 s | 60 | One of Karazhan's bosses: **Netherbreath**, **Void Zone**, **Nether Burn**, **Nether Infusion**. Blows can't be interrupted |
| Warchief Blackhand | 2200 | 41 | 1.1 s | 60 | One of Karazhan's bosses: **Vicious Strike**, **Weapon Deflection**. Blows can't be interrupted |
| Nightbane | 2500 | 41 | 1.3 s | 60 | One of Karazhan's bosses: **Charred Earth**, **Bellowing Roar**, **Smoking Blast**, **Rain of Bones** (3 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Prince Malchezaar | 2900 | 42 | 1.2 s | 60 | Karazhan's guardian: **Enfeeble**, **Shadow Nova**, **Gorehowl**, **All Realities** (1 run in at 85%, 65%, 45%, 25% health). Blows can't be interrupted |
| Krosh Firehand | 1750 | 36 | 1.15 s | 60 | One of Gruul's Lair's bosses: **Greater Fireball**, **Blast Wave**. Blows can't be interrupted |
| Olm the Summoner | 1700 | 35 | 1.15 s | 60 | One of Gruul's Lair's bosses: **Death Coil**, **Dark Decay**, **Wild Fel Stalker** (1 run in at 75%, 40% health). Blows can't be interrupted |
| Kiggler the Crazed | 1650 | 35 | 1.1 s | 60 | One of Gruul's Lair's bosses: **Lightning Bolt**, **Greater Polymorph**, **Arcane Explosion**. Blows can't be interrupted |
| Blindeye the Seer | 1650 | 34 | 1.15 s | 60 | One of Gruul's Lair's bosses: **Prayer of Healing**, **Greater Power Word: Shield**. Blows can't be interrupted |
| High King Maulgar | 2300 | 42 | 1.2 s | 60 | One of Gruul's Lair's bosses: **Arcing Smash**, **Whirlwind**, **Flurry**, **Berserker Charge**. Blows can't be interrupted |
| Gruul the Dragonkiller | 3000 | 43 | 1.35 s | 60 | Gruul's Lair's guardian: **Shatter**, **Cave In**, **Hurtful Strike**, **Growth**. Blows can't be interrupted |
| Magtheridon | 3100 | 43 | 1.35 s | 60 | Magtheridon's Lair's guardian: **Blast Nova**, **Quake**, **Cleave**, **The Walls Tremble**. Blows can't be interrupted |
| Anub'Rekhan | 2150 | 38 | 1.15 s | 60 | One of Naxxramas's bosses: **Impale**, **Locust Swarm**, **Crypt Guards** (1 run in at 75%, 40% health). Blows can't be interrupted |
| Grand Widow Faerlina | 1950 | 36 | 1 s | 60 | One of Naxxramas's bosses: **Poison Bolt Volley**, **Rain of Fire**, **Frenzy**. Blows can't be interrupted |
| Maexxna | 2150 | 38 | 1.1 s | 60 | One of Naxxramas's bosses: **Web Spray**, **Necrotic Poison**, **Enrage**, **Spiderlings** (2 run in at 80%, 60%, 40%, 20% health). Blows can't be interrupted |
| Noth the Plaguebringer | 1950 | 35 | 1.1 s | 60 | One of Naxxramas's bosses: **Curse of the Plaguebringer**, **Cripple**, **Rise, My Soldiers!** (4 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| Heigan the Unclean | 1950 | 36 | 1.1 s | 60 | One of Naxxramas's bosses: **Eruption**, **Decrepit Fever**, **Spell Disruption**. Blows can't be interrupted |
| Loatheb | 2350 | 39 | 1.3 s | 60 | One of Naxxramas's bosses: **Necrotic Aura**, **Inevitable Doom**, **Spores** (1 run in at 80%, 60%, 40%, 20% health). Blows can't be interrupted |
| Instructor Razuvious | 2100 | 42 | 1.15 s | 60 | One of Naxxramas's bosses: **Disrupting Shout**, **Unbalancing Strike**, **Jagged Knife**. Blows can't be interrupted |
| Gothik the Harvester | 1950 | 36 | 1.1 s | 60 | One of Naxxramas's bosses: **Shadow Bolt**, **Harvest Soul**, **The Unrelenting** (2 run in at 85%, 65%, 45%, 25% health). Blows can't be interrupted |
| Thane Korth'azz | 1950 | 38 | 1.1 s | 60 | One of Naxxramas's bosses: **Meteor**, **Trample**, **Mark of Korth'azz**. Blows can't be interrupted |
| Lady Blaumeux | 1850 | 36 | 1.1 s | 60 | One of Naxxramas's bosses: **Void Zone**, **Shadow Bolt**, **Mark of Blaumeux**. Blows can't be interrupted |
| Sir Zeliek | 1850 | 36 | 1.1 s | 60 | One of Naxxramas's bosses: **Holy Wrath**, **Holy Bolt**, **Mark of Zeliek**. Blows can't be interrupted |
| Baron Rivendare | 2150 | 40 | 1.05 s | 60 | One of Naxxramas's bosses: **Unholy Shadow**, **Deathcharge**, **Mark of Rivendare**, **Unholy Aura**. Blows can't be interrupted |
| Patchwerk | 2700 | 44 | 1.2 s | 60 | One of Naxxramas's bosses: **Hateful Strike**, **Frenzy**. Blows can't be interrupted |
| Grobbulus | 2300 | 39 | 1.25 s | 60 | One of Naxxramas's bosses: **Poison Cloud**, **Slime Spray**, **Mutating Injection**, **Fallout Slimes** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Gluth | 2250 | 40 | 1.15 s | 60 | One of Naxxramas's bosses: **Decimate**, **Mortal Wound**, **Zombie Chow**, **Enrage**, **Dinner** (4 run in at 80%, 50% health). Blows can't be interrupted |
| Stalagg | 1850 | 39 | 1.1 s | 60 | One of Naxxramas's bosses: **Power Surge**, **War Stomp**. Blows can't be interrupted |
| Feugen | 1850 | 38 | 1.1 s | 60 | One of Naxxramas's bosses: **Static Field**, **War Stomp**. Blows can't be interrupted |
| Thaddius | 2700 | 42 | 1.35 s | 60 | One of Naxxramas's bosses: **Polarity Shift**, **Chain Lightning**, **Berserk**. Blows can't be interrupted |
| Sapphiron | 2900 | 42 | 1.35 s | 60 | One of Naxxramas's bosses: **Frost Breath**, **Blizzard**, **Life Drain**, **Icebolt**. Blows can't be interrupted |
| Kel'Thuzad | 3100 | 42 | 1.3 s | 60 | Naxxramas's guardian: **Frostbolt**, **Shadow Fissure**, **Frost Blast**, **Soldiers of the Frozen Wastes** (4 run in at 85%, 60%, 35% health). Blows can't be interrupted |
| High Priest Venoxis | 1800 | 33 | 1.1 s | 60 | One of Zul'Gurub's bosses: **Holy Nova**, **Venom Spit**, **Serpent Form**, **Summon Parasitic Serpent** (2 run in at 25% health). Blows can't be interrupted |
| High Priestess Jeklik | 1750 | 33 | 1.05 s | 60 | One of Zul'Gurub's bosses: **Sonic Burst**, **Swoop**, **Great Heal**, **Bloodseeker Bats** (4 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| High Priestess Mar'li | 1750 | 33 | 1.1 s | 60 | One of Zul'Gurub's bosses: **Poison Volley**, **Enveloping Webs**, **Hatch Eggs** (3 run in at 80%, 55%, 30% health). Blows can't be interrupted |
| High Priest Thekal | 1900 | 35 | 1.05 s | 60 | One of Zul'Gurub's bosses: **Mortal Cleave**, **Tiger's Pounce**, **Tiger Form**, **Zulian Tigers** (2 run in at 60%, 30% health). Blows can't be interrupted |
| High Priestess Arlokk | 1850 | 35 | 0.95 s | 60 | One of Zul'Gurub's bosses: **Whirlwind**, **Ravage**, **Zulian Prowlers** (2 run in at 80%, 60%, 40%, 20% health). Blows can't be interrupted |
| Bloodlord Mandokir | 2000 | 36 | 1.1 s | 60 | One of Zul'Gurub's bosses: **Charge**, **Threatening Gaze**, **Overpower**. Blows can't be interrupted |
| Gri'lek | 1850 | 36 | 1.25 s | 60 | One of Zul'Gurub's bosses: **Avatar**, **Ground Tremor**, **Entangling Roots**. Blows can't be interrupted |
| Hazza'rah | 1700 | 33 | 1.1 s | 60 | One of Zul'Gurub's bosses: **Chain Burn**, **Sleep**, **Nightmare Illusions** (3 run in at 75%, 45%, 20% health). Blows can't be interrupted |
| Renataki | 1700 | 36 | 0.9 s | 60 | One of Zul'Gurub's bosses: **Ambush**, **Thousand Blades**, **Frenzy**. Blows can't be interrupted |
| Wushoolay | 1700 | 34 | 1.1 s | 60 | One of Zul'Gurub's bosses: **Forked Lightning**, **Lightning Cloud**, **Chain Lightning**. Blows can't be interrupted |
| Gahz'ranka | 2000 | 35 | 1.25 s | 60 | One of Zul'Gurub's bosses: **Frost Breath**, **Massive Geyser**, **Slam**. Blows can't be interrupted |
| Jin'do the Hexxer | 1900 | 34 | 1.1 s | 60 | One of Zul'Gurub's bosses: **Hex**, **Delusions of Jin'do**, **Powerful Healing Ward**, **Shades of Jin'do** (3 run in at 70%, 40% health). Blows can't be interrupted |
| Hakkar | 2800 | 40 | 1.35 s | 60 | Zul'Gurub's guardian: **Blood Siphon**, **Corrupted Blood**, **Cause Insanity**, **Sons of Hakkar** (3 run in at 66%, 33% health). Blows can't be interrupted |
| Kurinnaxx | 1950 | 35 | 1.1 s | 60 | One of Ruins of Ahn'Qiraj's bosses: **Sand Trap**, **Mortal Wound**, **Frenzy**. Blows can't be interrupted |
| General Rajaxx | 2050 | 36 | 1.15 s | 60 | One of Ruins of Ahn'Qiraj's bosses: **Thundercrash**, **Backhand**, **Wave upon Wave** (2 run in at 85%, 65%, 45%, 25% health). Blows can't be interrupted |
| Moam | 2100 | 36 | 1.3 s | 60 | One of Ruins of Ahn'Qiraj's bosses: **Arcane Eruption**, **Trample**, **Mana Fiends** (3 run in at 60%, 30% health). Blows can't be interrupted |
| Buru the Gorger | 1950 | 36 | 1.2 s | 60 | One of Ruins of Ahn'Qiraj's bosses: **Gathering Speed**, **Creeping Plague**, **Hatchlings** (1 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Ayamiss the Hunter | 1850 | 34 | 1 s | 60 | One of Ruins of Ahn'Qiraj's bosses: **Stinger Spray**, **Poison Cloud**, **Larvae** (4 run in at 70%, 40% health). Blows can't be interrupted |
| Ossirian the Unscarred | 2700 | 41 | 1.35 s | 60 | Ruins of Ahn'Qiraj's guardian: **War Stomp**, **Curse of Tongues**, **Strength of Ossirian**. Blows can't be interrupted |
| The Prophet Skeram | 1650 | 28 | 1.1 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Arcane Explosion**, **Earth Shock**, **Split Images** (2 run in at 75%, 50%, 25% health). Blows can't be interrupted |
| Lord Kri | 1750 | 34 | 1.1 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Toxic Volley**, **Cleave**, **Toxic Vapors**. Blows can't be interrupted |
| Princess Yauj | 1700 | 33 | 1.1 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Fear**, **Great Heal**. Blows can't be interrupted |
| Vem | 1850 | 37 | 1.15 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Berserker Charge**, **Knockdown**, **Vengeance**. Blows can't be interrupted |
| Battleguard Sartura | 1900 | 36 | 0.95 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Whirlwind**, **Sundering Cleave**. Blows can't be interrupted |
| Fankriss the Unyielding | 2000 | 37 | 1.1 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Mortal Wound**, **Entangle**, **Spawn of Fankriss** (1 run in at 80%, 60%, 40%, 20% health). Blows can't be interrupted |
| Viscidus | 2000 | 34 | 1.3 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Poison Bolt Volley**, **Toxic Slime**, **Globs of Viscidus** (3 run in at 70%, 40%, 15% health). Blows can't be interrupted |
| Princess Huhuran | 1950 | 35 | 1 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Wyvern Sting**, **Acid Spit**, **Berserk**. Blows can't be interrupted |
| Emperor Vek'nilash | 2150 | 38 | 1.15 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Unbalancing Strike**, **Uppercut**, **Heal Brother**, **Mutate Bug** (3 run in at 60%, 30% health). Blows can't be interrupted |
| Emperor Vek'lor | 2050 | 35 | 1.1 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Shadow Bolt**, **Blizzard**, **Arcane Burst**, **Explode Bug** (4 run in at 60%, 30% health). Blows can't be interrupted |
| Ouro | 2200 | 38 | 1.3 s | 60 | One of Temple of Ahn'Qiraj's bosses: **Sand Blast**, **Sweep**, **Boulder**, **Dirt Mounds** (5 run in at 60%, 20% health). Blows can't be interrupted |
| C'Thun | 3000 | 41 | 1.4 s | 60 | Temple of Ahn'Qiraj's guardian: **Eye Beam**, **Dark Glare**, **Giant Claw**, **Eye Tentacles** (3 run in at 80%, 50%, 20% health). Blows can't be interrupted |
| Lucifron | 1750 | 33 | 1.15 s | 60 | One of Molten Core's bosses: **Impending Doom**, **Shadow Shock**. Blows can't be interrupted |
| Magmadar | 2000 | 35 | 1.15 s | 60 | One of Molten Core's bosses: **Lava Breath**, **Panic**, **Frenzy**. Blows can't be interrupted |
| Gehennas | 1750 | 33 | 1.15 s | 60 | One of Molten Core's bosses: **Rain of Fire**, **Shadow Bolt**. Blows can't be interrupted |
| Garr | 2000 | 34 | 1.3 s | 60 | One of Molten Core's bosses: **Antimagic Pulse**, **Stone Slam**. Blows can't be interrupted |
| Baron Geddon | 1850 | 34 | 1.15 s | 60 | One of Molten Core's bosses: **Inferno**, **Living Bomb**, **Armageddon**. Blows can't be interrupted |
| Shazzrah | 1700 | 32 | 1.1 s | 60 | One of Molten Core's bosses: **Arcane Explosion**, **Gate**, **Counterspell**. Blows can't be interrupted |
| Sulfuron Harbinger | 1800 | 33 | 1.1 s | 60 | One of Molten Core's bosses: **Flame Spear**, **Demoralizing Shout**, **Dark Mending**. Blows can't be interrupted |
| Golemagg the Incinerator | 2100 | 36 | 1.35 s | 60 | One of Molten Core's bosses: **Pyroblast**, **Earthquake**. Blows can't be interrupted |
| Majordomo Executus | 1950 | 34 | 1.1 s | 60 | One of Molten Core's bosses: **Aegis of the Firelord**, **Blast Wave**. Blows can't be interrupted |
| Ragnaros | 2800 | 40 | 1.4 s | 60 | Molten Core's guardian: **Wrath of Ragnaros**, **Magma Blast**, **Elemental Fire**, **Sons of Flame** (4 run in at 66%, 33% health). Blows can't be interrupted |
| Razorgore the Untamed | 1900 | 34 | 1.15 s | 60 | One of Blackwing Lair's bosses: **War Stomp**, **Fireball Volley**, **The Hatchery Guard** (3 run in at 70%, 35% health). Blows can't be interrupted |
| Vaelastrasz the Corrupt | 2100 | 35 | 1.35 s | 60 | One of Blackwing Lair's bosses: **Flame Breath**, **Burning Adrenaline**, **Tail Sweep**. Blows can't be interrupted |
| Broodlord Lashlayer | 1950 | 36 | 1.1 s | 60 | One of Blackwing Lair's bosses: **Blast Wave**, **Mortal Strike**, **Knock Away**. Blows can't be interrupted |
| Firemaw | 1800 | 33 | 1.25 s | 60 | One of Blackwing Lair's bosses: **Shadow Flame**, **Flame Buffet**, **Wing Buffet**. Blows can't be interrupted |
| Ebonroc | 1800 | 33 | 1.25 s | 60 | One of Blackwing Lair's bosses: **Shadow Flame**, **Shadow of Ebonroc**, **Wing Buffet**. Blows can't be interrupted |
| Flamegor | 1850 | 34 | 1.2 s | 60 | One of Blackwing Lair's bosses: **Shadow Flame**, **Fire Nova**, **Frenzy**. Blows can't be interrupted |
| Chromaggus | 2200 | 36 | 1.15 s | 60 | One of Blackwing Lair's bosses: **Incinerate**, **Frost Burn**, **Corrosive Acid**, **Frenzy**. Blows can't be interrupted |
| Oggleflint | 1000 | 22 | 1.05 s | 60 | One of Ragefire Chasm's bosses: **Cleave**, **Strike**. Blows can't be interrupted |
| Jergosh the Invoker | 850 | 19 | 1.05 s | 60 | One of Ragefire Chasm's bosses: **Immolate**, **Curse of Weakness**. Blows can't be interrupted |
| Bazzalan | 950 | 21 | 0.95 s | 60 | One of Ragefire Chasm's bosses: **Sinister Strike**, **Poison**. Blows can't be interrupted |
| Lady Anacondra | 850 | 19 | 1.05 s | 60 | One of Wailing Caverns's bosses: **Lightning Bolt**, **Healing Touch**. Blows can't be interrupted |
| Lord Cobrahn | 950 | 21 | 0.95 s | 60 | One of Wailing Caverns's bosses: **Lightning Bolt**, **Poison**, **Healing Touch**, **Cobrahn Serpent Form**. Blows can't be interrupted |
| Kresh | 1250 | 23 | 1.1 s | 60 | One of Wailing Caverns's bosses: **Bite**, **Trample**. Blows can't be interrupted |
| Lord Pythas | 950 | 21 | 0.95 s | 60 | One of Wailing Caverns's bosses: **Thunderclap**, **Lightning Bolt**, **Healing Touch**. Blows can't be interrupted |
| Skum | 1300 | 26 | 1.1 s | 60 | One of Wailing Caverns's bosses: **Chained Bolt**, **Gore**. Blows can't be interrupted |
| Lord Serpentis | 950 | 21 | 0.95 s | 60 | One of Wailing Caverns's bosses: **Lightning Bolt**, **Healing Touch**. Blows can't be interrupted |
| Verdan the Everliving | 1250 | 28 | 1.4 s | 60 | One of Wailing Caverns's bosses: **Grasping Vines**, **Slam**. Blows can't be interrupted |
| Rhahk'Zor | 1250 | 28 | 1.4 s | 60 | One of The Deadmines's bosses: **Rhahk'Zor Slam**, **Strike**. Blows can't be interrupted |
| Sneed's Shredder | 1250 | 28 | 1.4 s | 60 | One of The Deadmines's bosses: **Terrify**, **Distracting Pain**. Blows can't be interrupted |
| Sneed | 850 | 19 | 0.85 s | 60 | One of The Deadmines's bosses: **Disarm**, **Gouge**. Blows can't be interrupted |
| Gilnid | 850 | 19 | 0.85 s | 60 | One of The Deadmines's bosses: **Molten Metal**, **Melt Ore**. Blows can't be interrupted |
| Mr. Smite | 1150 | 25 | 1.2 s | 60 | One of The Deadmines's bosses: **Smite Stomp**, **Smite Slam**, **Thrash**. Blows can't be interrupted |
| Cookie | 900 | 20 | 0.85 s | 60 | One of The Deadmines's bosses: **Acid Splash**, **Cookie's Cooking**. Blows can't be interrupted |
| Captain Greenskin | 850 | 19 | 0.85 s | 60 | One of The Deadmines's bosses: **Cleave**, **Poisoned Harpoon**. Blows can't be interrupted |
| Rethilgore | 1050 | 23 | 0.9 s | 60 | One of Shadowfang Keep's bosses: **Soul Drain**, **Rend**. Blows can't be interrupted |
| Razorclaw the Butcher | 1050 | 23 | 0.9 s | 60 | One of Shadowfang Keep's bosses: **Butcher Drain**, **Cleave**, **Rend**. Blows can't be interrupted |
| Baron Silverlaine | 950 | 21 | 0.95 s | 60 | One of Shadowfang Keep's bosses: **Veil of Shadow**, **Strike**. Blows can't be interrupted |
| Commander Springvale | 1150 | 24 | 1.1 s | 60 | One of Shadowfang Keep's bosses: **Hammer of Justice**, **Holy Light**. Blows can't be interrupted |
| Odo the Blindwatcher | 1050 | 23 | 0.9 s | 60 | One of Shadowfang Keep's bosses: **Howling Rage**. Blows can't be interrupted |
| Fenrus the Devourer | 1000 | 22 | 0.8 s | 60 | One of Shadowfang Keep's bosses: **Toxic Saliva**, **Pounce**. Blows can't be interrupted |
| Wolf Master Nandos | 1050 | 23 | 0.9 s | 60 | One of Shadowfang Keep's bosses: **Call Bleak Worg**, **Rend**. Blows can't be interrupted |
| Ghamoo-ra | 1250 | 23 | 1.1 s | 60 | One of Blackfathom Deeps's bosses: **Trample**, **Bite**. Blows can't be interrupted |
| Lady Sarevess | 850 | 19 | 1.05 s | 60 | One of Blackfathom Deeps's bosses: **Forked Lightning**, **Frost Nova**. Blows can't be interrupted |
| Gelihast | 900 | 20 | 0.85 s | 60 | One of Blackfathom Deeps's bosses: **Net**, **Cleave**. Blows can't be interrupted |
| Lorgus Jett | 1150 | 24 | 1.1 s | 60 | One of Blackfathom Deeps's bosses: **Lightning Bolt**, **Lightning Shield**. Blows can't be interrupted |
| Old Serra'kis | 1200 | 25 | 1.15 s | 60 | One of Blackfathom Deeps's bosses: **Leech Pulse**, **Bite**. Blows can't be interrupted |
| Twilight Lord Kelris | 850 | 19 | 1.05 s | 60 | One of Blackfathom Deeps's bosses: **Mind Blast**, **Sleep**. Blows can't be interrupted |
| Targorr the Dread | 1150 | 24 | 1.1 s | 60 | One of The Stockade's bosses: **Thrash**, **Enrage**. Blows can't be interrupted |
| Kam Deepfury | 1150 | 24 | 1.1 s | 60 | One of The Stockade's bosses: **Shield Slam**, **Shield Wall**. Blows can't be interrupted |
| Hamhock | 1250 | 28 | 1.4 s | 60 | One of The Stockade's bosses: **Chain Lightning**, **Bloodlust**. Blows can't be interrupted |
| Dextren Ward | 950 | 21 | 0.95 s | 60 | One of The Stockade's bosses: **Frightening Shout**, **Strike**. Blows can't be interrupted |
| Techbot | 1150 | 24 | 1.15 s | 60 | One of Gnomeregan's bosses: **Battle Net**, **Patch**. Blows can't be interrupted |
| Grubbis | 1000 | 22 | 1.05 s | 60 | One of Gnomeregan's bosses: **Ground Slam**, **Strike**. Blows can't be interrupted |
| Viscous Fallout | 1150 | 22 | 1.05 s | 60 | One of Gnomeregan's bosses: **Toxic Volley**, **Radiation**. Blows can't be interrupted |
| Electrocutioner 6000 | 1150 | 23 | 1.05 s | 60 | One of Gnomeregan's bosses: **Chain Bolt**, **Megavolt**, **Shock**. Blows can't be interrupted |
| Crowd Pummeler 9-60 | 1150 | 24 | 1.15 s | 60 | One of Gnomeregan's bosses: **Crowd Pummel**, **Trample**, **Arcing Smash**. Blows can't be interrupted |
| Roogug | 850 | 19 | 1.05 s | 60 | One of Razorfen Kraul's bosses: **Lightning Bolt**, **Summon Earth Rumbler**. Blows can't be interrupted |
| Aggem Thorncurse | 1000 | 22 | 1.05 s | 60 | One of Razorfen Kraul's bosses: **Summon Boar Spirit**, **Chain Heal**, **Strike**. Blows can't be interrupted |
| Death Speaker Jargba | 1150 | 24 | 1.1 s | 60 | One of Razorfen Kraul's bosses: **Shadow Bolt**, **Dominate Mind**. Blows can't be interrupted |
| Overlord Ramtusk | 1150 | 24 | 1.1 s | 60 | One of Razorfen Kraul's bosses: **Thunderclap**, **Whirling Barrage**. Blows can't be interrupted |
| Agathelos the Raging | 1150 | 24 | 1 s | 60 | One of Razorfen Kraul's bosses: **Rushing Charge**, **Rampage**, **Enrage**. Blows can't be interrupted |
| Interrogator Vishas | 950 | 21 | 0.95 s | 60 | One of Scarlet Monastery Graveyard's bosses: **Immolate**, **Interrogate**. Blows can't be interrupted |
| Houndmaster Loksey | 1150 | 24 | 1.1 s | 60 | One of Scarlet Monastery Library's bosses: **Battle Shout**, **Strike**, **Bloodlust**. Blows can't be interrupted |
| High Inquisitor Fairbanks | 850 | 19 | 1.05 s | 60 | One of Scarlet Monastery Cathedral's bosses: **Curse of Blood**, **Fear**, **Heal**. Blows can't be interrupted |
| Scarlet Commander Mograine | 1150 | 24 | 1.1 s | 60 | One of Scarlet Monastery Cathedral's bosses: **Crusader Strike**, **Hammer of Justice**. Blows can't be interrupted |
| Tuten'kash | 1300 | 26 | 1.1 s | 60 | One of Razorfen Downs's bosses: **Web Spray**, **Curse of Tuten'kash**, **Virulent Poison**. Blows can't be interrupted |
| Mordresh Fire Eye | 850 | 19 | 1.05 s | 60 | One of Razorfen Downs's bosses: **Fireball**, **Fire Nova**. Blows can't be interrupted |
| Glutton | 1250 | 28 | 1.4 s | 60 | One of Razorfen Downs's bosses: **Thrash**, **Frenzy**. Blows can't be interrupted |
| Revelosh | 1000 | 22 | 1.05 s | 60 | One of Uldaman's bosses: **Chain Lightning**, **Lightning Bolt**. Blows can't be interrupted |
| Ironaya | 1250 | 28 | 1.4 s | 60 | One of Uldaman's bosses: **War Stomp**, **Arcing Smash**, **Knock Away**. Blows can't be interrupted |
| Ancient Stone Keeper | 1250 | 28 | 1.4 s | 60 | One of Uldaman's bosses: **Sand Storms**, **Slam**. Blows can't be interrupted |
| Galgann Firehammer | 1150 | 24 | 1.1 s | 60 | One of Uldaman's bosses: **Flame Lash**, **Fire Nova**, **Flame Shock**. Blows can't be interrupted |
| Grimlok | 1000 | 22 | 1.05 s | 60 | One of Uldaman's bosses: **Chain Bolt**, **Strike**, **Bloodlust**. Blows can't be interrupted |
| Antu'sul | 1150 | 24 | 1.1 s | 60 | One of Zul'Farrak's bosses: **Summon Sul'lithuz Broodling**, **Healing Wave of Antu'sul**, **Strike**. Blows can't be interrupted |
| Theka the Martyr | 950 | 21 | 0.95 s | 60 | One of Zul'Farrak's bosses: **Fevered Plague**, **Theka Transform**. Blows can't be interrupted |
| Witch Doctor Zum'rah | 850 | 19 | 1.05 s | 60 | One of Zul'Farrak's bosses: **Shadow Bolt**, **Shadow Bolt Volley**, **Healing Wave**. Blows can't be interrupted |
| Nekrum Gutchewer | 950 | 21 | 0.95 s | 60 | One of Zul'Farrak's bosses: **Fevered Plague**, **Strike**. Blows can't be interrupted |
| Shadowpriest Sezz'ziz | 850 | 19 | 1.05 s | 60 | One of Zul'Farrak's bosses: **Shadow Bolt**, **Psychic Scream**, **Heal**. Blows can't be interrupted |
| Hydromancer Velratha | 850 | 19 | 1.05 s | 60 | One of Zul'Farrak's bosses: **Shadow Bolt**, **Crashing Wave**, **Healing Wave**. Blows can't be interrupted |
| Gahz'rilla | 1300 | 26 | 1.1 s | 60 | One of Zul'Farrak's bosses: **Freeze Solid**, **Icicle**, **Gahz'rilla Slam**. Blows can't be interrupted |
| Noxxion | 1150 | 22 | 1.05 s | 60 | One of Maraudon's bosses: **Toxic Volley**, **Uppercut**. Blows can't be interrupted |
| Razorlash | 1150 | 25 | 1.2 s | 60 | One of Maraudon's bosses: **Cleave**, **Puncture**, **Thrash**. Blows can't be interrupted |
| Lord Vyletongue | 1150 | 24 | 1.1 s | 60 | One of Maraudon's bosses: **Multi-Shot**, **Smoke Bomb**, **Blink**. Blows can't be interrupted |
| Celebras the Cursed | 850 | 19 | 1.05 s | 60 | One of Maraudon's bosses: **Wrath**, **Corrupt Forces of Nature**, **Entangling Roots**, **Twisted Tranquility**. Blows can't be interrupted |
| Landslide | 1250 | 28 | 1.4 s | 60 | One of Maraudon's bosses: **Trample**, **Knock Away**, **Landslide**. Blows can't be interrupted |
| Tinkerer Gizlock | 850 | 19 | 0.85 s | 60 | One of Maraudon's bosses: **Bomb**, **Goblin Dragon Gun**, **Flash Bomb**. Blows can't be interrupted |
| Rotgrip | 1300 | 26 | 1.1 s | 60 | One of Maraudon's bosses: **Fatal Bite**, **Puncture**, **Lunge**. Blows can't be interrupted |
| Atal'alarion | 1250 | 28 | 1.4 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Ground Tremor**, **Sweeping Slam**. Blows can't be interrupted |
| Dreamscythe | 1200 | 25 | 1.15 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Acid Breath**, **Wing Flap**. Blows can't be interrupted |
| Weaver | 1200 | 25 | 1.15 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Acid Breath**, **Wing Flap**. Blows can't be interrupted |
| Jammal'an the Prophet | 850 | 19 | 1.05 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Flamestrike**, **Hex of Jammal'an**, **Healing Wave**. Blows can't be interrupted |
| Morphaz | 1200 | 25 | 1.15 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Acid Breath**, **Wing Flap**. Blows can't be interrupted |
| Hazzas | 1200 | 25 | 1.15 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Acid Breath**, **Wing Flap**. Blows can't be interrupted |
| Avatar of Hakkar | 1200 | 25 | 1.15 s | 60 | One of The Temple of Atal'Hakkar's bosses: **Cause Insanity**, **Lash**, **Curse of Tongues**. Blows can't be interrupted |
| High Interrogator Gerstahn | 850 | 19 | 1.05 s | 60 | One of Blackrock Depths's bosses: **Shadow Word: Pain**, **Psychic Scream**, **Mana Burn**. Blows can't be interrupted |
| Lord Roccor | 1150 | 25 | 1.2 s | 60 | One of Blackrock Depths's bosses: **Ground Tremor**, **Flame Shock**, **Earth Shock**. Blows can't be interrupted |
| Houndmaster Grebmar | 1150 | 24 | 1.1 s | 60 | One of Blackrock Depths's bosses: **Demoralizing Shout**, **Pummel**, **Bloodlust**. Blows can't be interrupted |
| Gorosh the Dervish | 1150 | 24 | 1.1 s | 60 | One of Blackrock Depths's bosses: **Whirlwind**, **Mortal Strike**, **Bloodlust**. Blows can't be interrupted |
| Grizzle | 1250 | 28 | 1.4 s | 60 | One of Blackrock Depths's bosses: **Ground Tremor**, **Cleave**, **Frenzy**. Blows can't be interrupted |
| Eviscerator | 1050 | 23 | 0.9 s | 60 | One of Blackrock Depths's bosses: **Vicious Rend**, **Shadow Bolt**. Blows can't be interrupted |
| Ok'thor the Breaker | 1150 | 25 | 1.2 s | 60 | One of Blackrock Depths's bosses: **Arcane Explosion**, **Arcane Bolt**. Blows can't be interrupted |
| Anub'shiah | 1300 | 26 | 1.1 s | 60 | One of Blackrock Depths's bosses: **Shadow Bolt**, **Enveloping Web**, **Curse of Weakness**. Blows can't be interrupted |
| Hedrum the Creeper | 1000 | 22 | 0.8 s | 60 | One of Blackrock Depths's bosses: **Baneful Poison**, **Web Explosion**. Blows can't be interrupted |
| Pyromancer Loregrain | 850 | 19 | 1.05 s | 60 | One of Blackrock Depths's bosses: **Molten Blast**, **Flame Shock**. Blows can't be interrupted |
| Lord Incendius | 1150 | 22 | 1.05 s | 60 | One of Blackrock Depths's bosses: **Fire Storm**, **Fiery Burst**, **Mighty Blow**. Blows can't be interrupted |
| Warder Stilgiss | 850 | 19 | 1.05 s | 60 | One of Blackrock Depths's bosses: **Frostbolt**, **Frost Nova**. Blows can't be interrupted |
| Fineous Darkvire | 1150 | 24 | 1.1 s | 60 | One of Blackrock Depths's bosses: **Holy Strike**, **Kick**, **Holy Light**. Blows can't be interrupted |
| Bael'Gar | 1250 | 28 | 1.4 s | 60 | One of Blackrock Depths's bosses: **Magma Splash**, **Summon Spawn of Bael'Gar**, **Slam**. Blows can't be interrupted |
| General Angerforge | 1150 | 24 | 1.1 s | 60 | One of Blackrock Depths's bosses: **Sundering Strike**, **Hamstring**, **Call for Help**, **Enrage**. Blows can't be interrupted |
| Golem Lord Argelmach | 850 | 19 | 1.05 s | 60 | One of Blackrock Depths's bosses: **Chain Lightning**, **Lightning Shield**, **Shock**. Blows can't be interrupted |
| Hurley Blackbreath | 1150 | 24 | 1.1 s | 60 | One of Blackrock Depths's bosses: **Flame Breath**, **Strike**, **Drunken Rage**. Blows can't be interrupted |
| Phalanx | 1250 | 28 | 1.4 s | 60 | One of Blackrock Depths's bosses: **Thunderclap**, **Mighty Blow**, **Fireball Volley**. Blows can't be interrupted |
| Ribbly Screwspigot | 850 | 19 | 0.85 s | 60 | One of Blackrock Depths's bosses: **Gouge**, **Hamstring**. Blows can't be interrupted |
| Plugger Spazzring | 850 | 19 | 0.85 s | 60 | One of Blackrock Depths's bosses: **Shadow Bolt**, **Immolate**, **Curse of Tongues**. Blows can't be interrupted |
| Ambassador Flamelash | 1150 | 25 | 1.2 s | 60 | One of Blackrock Depths's bosses: **Fire Blast**, **Burning Spirits**. Blows can't be interrupted |
| Doom'rel | 850 | 19 | 1.05 s | 60 | One of Blackrock Depths's bosses: **Shadow Bolt Volley**, **Immolate**, **Curse of Weakness**. Blows can't be interrupted |
| Magmus | 1250 | 28 | 1.4 s | 60 | One of Blackrock Depths's bosses: **War Stomp**, **Fiery Burst**. Blows can't be interrupted |
| Highlord Omokk | 1250 | 28 | 1.4 s | 60 | One of Lower Blackrock Spire's bosses: **War Stomp**, **Knock Away**, **Enrage**. Blows can't be interrupted |
| Shadow Hunter Vosh'gajin | 950 | 21 | 0.95 s | 60 | One of Lower Blackrock Spire's bosses: **Hex**, **Cleave**, **Curse of Blood**. Blows can't be interrupted |
| War Master Voone | 1150 | 24 | 1.1 s | 60 | One of Lower Blackrock Spire's bosses: **Throw Axe**, **Mortal Strike**, **Cleave**, **Snap Kick**. Blows can't be interrupted |
| Mother Smolderweb | 1150 | 24 | 1 s | 60 | One of Lower Blackrock Spire's bosses: **Crystallize**, **Mother's Milk**, **Summon Spire Spiderling**. Blows can't be interrupted |
| Urok Doomhowl | 1250 | 28 | 1.4 s | 60 | One of Lower Blackrock Spire's bosses: **Intimidating Roar**, **Rend**, **Strike**. Blows can't be interrupted |
| Quartermaster Zigris | 1150 | 24 | 1.1 s | 60 | One of Lower Blackrock Spire's bosses: **Shoot**, **Stun Bomb**, **Drink Healing Potion**. Blows can't be interrupted |
| Halycon | 1000 | 22 | 0.8 s | 60 | One of Lower Blackrock Spire's bosses: **Rend**, **Thrash**. Blows can't be interrupted |
| Gizrul the Slavener | 1000 | 22 | 0.8 s | 60 | One of Lower Blackrock Spire's bosses: **Fatal Bite**, **Infected Bite**, **Enrage**. Blows can't be interrupted |
| Pyroguard Emberseer | 1150 | 22 | 1.05 s | 60 | One of Upper Blackrock Spire's bosses: **Fire Nova**, **Pyroblast**, **Flame Buffet**. Blows can't be interrupted |
| Solakar Flamewreath | 1300 | 26 | 1.1 s | 60 | One of Upper Blackrock Spire's bosses: **War Stomp**, **Hatch Eggs**, **Strike**. Blows can't be interrupted |
| Goraluk Anvilcrack | 1150 | 24 | 1.1 s | 60 | One of Upper Blackrock Spire's bosses: **Backhand**, **Head Crack**, **Strike**. Blows can't be interrupted |
| Warchief Rend Blackhand | 1150 | 24 | 1.1 s | 60 | One of Upper Blackrock Spire's bosses: **Whirlwind**, **Mortal Strike**, **Cleave**, **Enrage**. Blows can't be interrupted |
| Gyth | 1200 | 25 | 1.15 s | 60 | One of Upper Blackrock Spire's bosses: **Corrosive Acid**, **Freeze**, **Flame Breath**. Blows can't be interrupted |
| The Beast | 1300 | 26 | 1.1 s | 60 | One of Upper Blackrock Spire's bosses: **Flamebreak**, **Berserker Charge**, **Fireball**, **Terrifying Roar**. Blows can't be interrupted |
| Zevrim Thornhoof | 1150 | 25 | 1.2 s | 60 | One of Dire Maul East's bosses: **Intense Pain**, **Sacrifice**. Blows can't be interrupted |
| Hydrospawn | 1150 | 22 | 1.05 s | 60 | One of Dire Maul East's bosses: **Massive Geyser**, **Riptide**, **Summon Hydroling**. Blows can't be interrupted |
| Lethtendris | 850 | 19 | 1.05 s | 60 | One of Dire Maul East's bosses: **Void Bolt**, **Shadow Bolt Volley**, **Immolate**. Blows can't be interrupted |
| Tendris Warpwood | 1250 | 28 | 1.4 s | 60 | One of Dire Maul West's bosses: **Trample**, **Uppercut**, **Grasping Vines**. Blows can't be interrupted |
| Illyanna Ravenoak | 850 | 19 | 1.05 s | 60 | One of Dire Maul West's bosses: **Multi-Shot**, **Volley**, **Immolation Trap**. Blows can't be interrupted |
| Magister Kalendris | 850 | 19 | 1.05 s | 60 | One of Dire Maul West's bosses: **Mind Blast**, **Mind Flay**, **Shadow Word: Pain**. Blows can't be interrupted |
| Immol'thar | 1300 | 26 | 1.1 s | 60 | One of Dire Maul West's bosses: **Trample**, **Infected Bite**, **Eye of Immol'thar**, **Frenzy**. Blows can't be interrupted |
| Guard Mol'dar | 1250 | 28 | 1.4 s | 60 | One of Dire Maul North's bosses: **Shield Bash**, **Shield Charge**, **Frenzy**. Blows can't be interrupted |
| Stomper Kreeg | 1250 | 28 | 1.4 s | 60 | One of Dire Maul North's bosses: **War Stomp**, **Whirlwind**, **Booze Spit**, **Drunken Rage**. Blows can't be interrupted |
| Guard Fengus | 1250 | 28 | 1.4 s | 60 | One of Dire Maul North's bosses: **Knock Away**, **Shield Charge**, **Frenzy**. Blows can't be interrupted |
| Guard Slip'kik | 1250 | 28 | 1.4 s | 60 | One of Dire Maul North's bosses: **Strike**, **Knock Away**, **Frenzy**. Blows can't be interrupted |
| Captain Kromcrush | 1250 | 28 | 1.4 s | 60 | One of Dire Maul North's bosses: **Mortal Cleave**, **Frightening Shout**, **Call Reavers**, **Enrage**. Blows can't be interrupted |
| Cho'Rush the Observer | 1150 | 25 | 1.2 s | 60 | One of Dire Maul North's bosses: **Chain Lightning**, **Arcane Explosion**, **Healing Wave**. Blows can't be interrupted |
| Kirtonos the Herald | 1150 | 25 | 1.2 s | 60 | One of Scholomance's bosses: **Shadow Bolt Volley**, **Swoop**, **Wing Flap**. Blows can't be interrupted |
| Jandice Barov | 850 | 19 | 1.05 s | 60 | One of Scholomance's bosses: **Curse of Blood**, **Shadow Strike**. Blows can't be interrupted |
| Rattlegore | 1150 | 25 | 1.2 s | 60 | One of Scholomance's bosses: **War Stomp**, **Knock Away**, **Strike**. Blows can't be interrupted |
| Marduk Blackpool | 1150 | 24 | 1.1 s | 60 | One of Scholomance's bosses: **Shadow Bolt Volley**, **Cleave**, **Defiling Aura**. Blows can't be interrupted |
| Vectus | 850 | 19 | 1.05 s | 60 | One of Scholomance's bosses: **Blast Wave**, **Flamestrike**, **Fire Shield**. Blows can't be interrupted |
| Ras Frostwhisper | 1150 | 25 | 1.2 s | 60 | One of Scholomance's bosses: **Chill Nova**, **Frostbolt Volley**, **Knock Away**. Blows can't be interrupted |
| Instructor Malicia | 850 | 19 | 1.05 s | 60 | One of Scholomance's bosses: **Corruption**, **Call of the Grave**, **Flash Heal**. Blows can't be interrupted |
| Doctor Theolen Krastinov | 1150 | 24 | 1.1 s | 60 | One of Scholomance's bosses: **Rend**, **Backhand**, **Enrage**. Blows can't be interrupted |
| Lorekeeper Polkelt | 1150 | 25 | 1.2 s | 60 | One of Scholomance's bosses: **Corrosive Acid**, **Noxious Catalyst**, **Volatile Infection**. Blows can't be interrupted |
| The Ravenian | 1250 | 28 | 1.4 s | 60 | One of Scholomance's bosses: **Trample**, **Sundering Cleave**, **Knock Away**. Blows can't be interrupted |
| Lord Alexei Barov | 1150 | 24 | 1.1 s | 60 | One of Scholomance's bosses: **Immolate**, **Veil of Shadow**. Blows can't be interrupted |
| Lady Illucia Barov | 850 | 19 | 1.05 s | 60 | One of Scholomance's bosses: **Shadow Shock**, **Curse of Agony**, **Silence**. Blows can't be interrupted |
| The Unforgiven | 1150 | 22 | 1.05 s | 60 | One of Stratholme Main Gate's bosses: **Frost Nova**, **Frost Armor**. Blows can't be interrupted |
| Timmy the Cruel | 950 | 21 | 0.95 s | 60 | One of Stratholme Main Gate's bosses: **Ravenous Claw**, **Thrash**, **Enrage**. Blows can't be interrupted |
| Cannon Master Willey | 1150 | 24 | 1.1 s | 60 | One of Stratholme Main Gate's bosses: **Shoot**, **Knock Away**, **Pummel**, **Call Riflemen**. Blows can't be interrupted |
| Malor the Zealous | 1150 | 24 | 1.1 s | 60 | One of Stratholme Main Gate's bosses: **Ground Smash**, **Head Crack**, **Holy Light**. Blows can't be interrupted |
| Archivist Galford | 850 | 19 | 1.05 s | 60 | One of Stratholme Main Gate's bosses: **Fire Nova**, **Pyroblast**, **Burning Winds**. Blows can't be interrupted |
| Baroness Anastari | 1150 | 25 | 1.2 s | 60 | One of Stratholme Service Entrance's bosses: **Banshee Wail**, **Banshee Curse**, **Silence**. Blows can't be interrupted |
| Nerub'enkan | 1300 | 26 | 1.1 s | 60 | One of Stratholme Service Entrance's bosses: **Encasing Webs**, **Pierce Armor**, **Raise Undead Scarab**. Blows can't be interrupted |
| Maleki the Pallid | 850 | 19 | 1.05 s | 60 | One of Stratholme Service Entrance's bosses: **Frostbolt**, **Ice Tomb**, **Drain Life**. Blows can't be interrupted |
| Magistrate Barthilas | 1250 | 28 | 1.4 s | 60 | One of Stratholme Service Entrance's bosses: **Draining Blow**, **Crowd Pummel**, **Furious Anger**. Blows can't be interrupted |
| Ramstein the Gorger | 1250 | 28 | 1.4 s | 60 | One of Stratholme Service Entrance's bosses: **Trample**, **Knockout**, **Flurry**. Blows can't be interrupted |
| Watchkeeper Gargolmar | 1150 | 24 | 1.1 s | 60 | One of Hellfire Ramparts's bosses: **Mortal Wound**, **Surge**, **Retaliation**. Blows can't be interrupted |
| Omor the Unscarred | 1250 | 28 | 1.4 s | 60 | One of Hellfire Ramparts's bosses: **Shadow Bolt**, **Treacherous Aura**, **Shadow Whip**, **Summon Fiendish Hound**. Blows can't be interrupted |
| The Maker | 1250 | 28 | 1.4 s | 60 | One of The Blood Furnace's bosses: **Exploding Beaker**, **Acid Spray**, **Domination**. Blows can't be interrupted |
| Broggok | 1250 | 28 | 1.4 s | 60 | One of The Blood Furnace's bosses: **Poison Cloud**, **Poison Bolt**, **Slime Spray**. Blows can't be interrupted |
| Grand Warlock Nethekurse | 850 | 19 | 1.05 s | 60 | One of The Shattered Halls's bosses: **Death Coil**, **Shadow Fissure**, **Dark Spin**. Blows can't be interrupted |
| Blood Guard Porung | 1150 | 24 | 1.1 s | 60 | One of The Shattered Halls's bosses: **Cleave**, **Charge**. Blows can't be interrupted |
| Warbringer O'mrogg | 1250 | 28 | 1.4 s | 60 | One of The Shattered Halls's bosses: **Blast Wave**, **Thunderclap**, **Beatdown**, **Burning Maul**. Blows can't be interrupted |
| Mennu the Betrayer | 1150 | 24 | 1.1 s | 60 | One of The Slave Pens's bosses: **Lightning Bolt**, **Corrupted Nova Totem**, **Mennu's Healing Ward**. Blows can't be interrupted |
| Rokmar the Crackler | 1150 | 25 | 1.2 s | 60 | One of The Slave Pens's bosses: **Grievous Wound**, **Water Spit**, **Frenzy**. Blows can't be interrupted |
| Hungarfen | 1250 | 28 | 1.4 s | 60 | One of The Underbog's bosses: **Foul Spores**, **Acid Geyser**, **Slam**. Blows can't be interrupted |
| Ghaz'an | 1300 | 26 | 1.1 s | 60 | One of The Underbog's bosses: **Acid Breath**, **Acid Spit**, **Tail Sweep**, **Enrage**. Blows can't be interrupted |
| Swamplord Musel'ek | 1150 | 24 | 1.1 s | 60 | One of The Underbog's bosses: **Aimed Shot**, **Multi-Shot**, **Knock Away**. Blows can't be interrupted |
| Hydromancer Thespia | 1150 | 25 | 1.2 s | 60 | One of The Steamvault's bosses: **Lightning Cloud**, **Lung Burst**. Blows can't be interrupted |
| Mekgineer Steamrigger | 1150 | 24 | 1.15 s | 60 | One of The Steamvault's bosses: **Saw Blade**, **Super Shrink Ray**, **Electrified Net**, **Summon Steamrigger Mechanics**. Blows can't be interrupted |
| Pandemonius | 1250 | 28 | 1.4 s | 60 | One of Mana-Tombs's bosses: **Void Blast**, **Dark Shell**. Blows can't be interrupted |
| Tavarok | 1250 | 28 | 1.4 s | 60 | One of Mana-Tombs's bosses: **Earthquake**, **Arcing Smash**, **Crystal Prison**. Blows can't be interrupted |
| Yor | 1300 | 26 | 1.1 s | 60 | One of Mana-Tombs's bosses: **Double Breath**, **Stomp**. Blows can't be interrupted |
| Shirrak the Dead Watcher | 1250 | 28 | 1.4 s | 60 | One of Auchenai Crypts's bosses: **Focus Fire**, **Attract Magic**, **Carnivorous Bite**. Blows can't be interrupted |
| Darkweaver Syth | 1150 | 25 | 1.2 s | 60 | One of Sethekk Halls's bosses: **Chain Lightning**, **Flame Shock**, **Shadow Shock**. Blows can't be interrupted |
| Anzu | 1150 | 25 | 1.2 s | 60 | One of Sethekk Halls's bosses: **Paralyzing Screech**, **Flesh Rip**, **Spell Bomb**, **Summon Brood of Anzu**. Blows can't be interrupted |
| Ambassador Hellmaw | 1250 | 28 | 1.4 s | 60 | One of Shadow Labyrinth's bosses: **Corrosive Acid**, **Fear**, **Strike**. Blows can't be interrupted |
| Blackheart the Inciter | 1250 | 28 | 1.4 s | 60 | One of Shadow Labyrinth's bosses: **Charge**, **War Stomp**, **Incite Chaos**. Blows can't be interrupted |
| Grandmaster Vorpil | 850 | 19 | 1.05 s | 60 | One of Shadow Labyrinth's bosses: **Rain of Fire**, **Shadow Bolt Volley**, **Summon Void Traveler**. Blows can't be interrupted |
| Lieutenant Drake | 1150 | 24 | 1.1 s | 60 | One of Old Hillsbrad Foothills's bosses: **Mortal Strike**, **Whirlwind**, **Frightening Shout**. Blows can't be interrupted |
| Captain Skarloc | 1150 | 24 | 1.1 s | 60 | One of Old Hillsbrad Foothills's bosses: **Consecration**, **Holy Light**, **Hammer of Justice**. Blows can't be interrupted |
| Chrono Lord Deja | 1150 | 25 | 1.2 s | 60 | One of The Black Morass's bosses: **Arcane Blast**, **Arcane Discharge**, **Time Lapse**. Blows can't be interrupted |
| Temporus | 1250 | 28 | 1.4 s | 60 | One of The Black Morass's bosses: **Mortal Wound**, **Wing Buffet**, **Hasten**. Blows can't be interrupted |
| Gatewatcher Gyro-Kill | 1250 | 28 | 1.4 s | 60 | One of The Mechanar's bosses: **Saw Blade**, **Stream of Machine Fluid**, **Shadow Power**. Blows can't be interrupted |
| Gatewatcher Iron-Hand | 1250 | 28 | 1.4 s | 60 | One of The Mechanar's bosses: **Hammer Punch**, **Jackhammer**, **Stream of Machine Fluid**. Blows can't be interrupted |
| Mechano-Lord Capacitus | 1150 | 24 | 1.15 s | 60 | One of The Mechanar's bosses: **Head Crack**, **Nether Charge**, **Polarity Shift**. Blows can't be interrupted |
| Nethermancer Sepethrea | 850 | 19 | 1.05 s | 60 | One of The Mechanar's bosses: **Frost Attack**, **Dragon's Breath**, **Summon Raging Flames**. Blows can't be interrupted |
| Commander Sarannis | 1150 | 24 | 1.1 s | 60 | One of The Botanica's bosses: **Arcane Devastation**, **Arcane Resonance**, **Summon Reinforcements**. Blows can't be interrupted |
| High Botanist Freywinn | 850 | 19 | 1.05 s | 60 | One of The Botanica's bosses: **Tranquility**, **Tree Form**, **Plant Seedlings**. Blows can't be interrupted |
| Thorngrin the Tender | 1150 | 25 | 1.2 s | 60 | One of The Botanica's bosses: **Hellfire**, **Sacrifice**, **Enrage**. Blows can't be interrupted |
| Laj | 1150 | 25 | 1.2 s | 60 | One of The Botanica's bosses: **Allergic Reaction**, **Lash**, **Summon Thorn Lasher**. Blows can't be interrupted |
| Zereketh the Unbound | 1150 | 25 | 1.2 s | 60 | One of The Arcatraz's bosses: **Shadow Nova**, **Seed of Corruption**, **Void Zone**. Blows can't be interrupted |
| Dalliah the Doomsayer | 1250 | 28 | 1.4 s | 60 | One of The Arcatraz's bosses: **Whirlwind**, **Shadow Wave**, **Heal**. Blows can't be interrupted |
| Wrath-Scryer Soccothrates | 1250 | 28 | 1.4 s | 60 | One of The Arcatraz's bosses: **Charge**, **Felfire Shock**, **Knock Away**. Blows can't be interrupted |
| Selin Fireheart | 1150 | 24 | 1.1 s | 60 | One of Magisters' Terrace's bosses: **Fel Explosion**, **Drain Life**, **Mana Rage**. Blows can't be interrupted |
| Vexallus | 1150 | 25 | 1.2 s | 60 | One of Magisters' Terrace's bosses: **Chain Lightning**, **Arcane Shock**, **Overload**, **Summon Pure Energy**. Blows can't be interrupted |
| Priestess Delrissa | 1250 | 28 | 1.4 s | 60 | One of Magisters' Terrace's bosses: **Shadow Word: Pain**, **Flash Heal**, **Psychic Scream**. Blows can't be interrupted |
| Prince Keleseth | 850 | 19 | 1.05 s | 60 | One of Utgarde Keep's bosses: **Frost Tomb**, **Shadow Bolt**, **Summon Skeletons**. Blows can't be interrupted |
| Skarvald the Constructor | 1150 | 25 | 1.2 s | 60 | One of Utgarde Keep's bosses: **Charge**, **Stone Strike**, **Enrage**. Blows can't be interrupted |
| Dalronn the Controller | 850 | 19 | 1.05 s | 60 | One of Utgarde Keep's bosses: **Shadow Bolt**, **Debilitate**, **Summon Skeletons**. Blows can't be interrupted |
| Svala Sorrowgrave | 1150 | 25 | 1.2 s | 60 | One of Utgarde Pinnacle's bosses: **Call Flames**, **Sinister Strike**, **Ritual of the Sword**. Blows can't be interrupted |
| Gortok Palehoof | 1250 | 28 | 1.4 s | 60 | One of Utgarde Pinnacle's bosses: **Arcing Smash**, **Impale**, **Withering Roar**. Blows can't be interrupted |
| Skadi the Ruthless | 1150 | 25 | 1.2 s | 60 | One of Utgarde Pinnacle's bosses: **Whirlwind**, **Poisoned Spear**, **Crush**. Blows can't be interrupted |
| Commander Kolurg | 1150 | 24 | 1.1 s | 60 | One of The Nexus's bosses: **Charge**, **Whirlwind**, **Frightening Shout**. Blows can't be interrupted |
| Commander Stoutbeard | 1150 | 24 | 1.1 s | 60 | One of The Nexus's bosses: **Charge**, **Whirlwind**, **Frightening Shout**. Blows can't be interrupted |
| Grand Magus Telestra | 850 | 19 | 1.05 s | 60 | One of The Nexus's bosses: **Firebomb**, **Ice Nova**, **Gravity Well**. Blows can't be interrupted |
| Anomalus | 1250 | 28 | 1.4 s | 60 | One of The Nexus's bosses: **Spark**, **Charge Rifts**, **Create Rift**. Blows can't be interrupted |
| Ormorok the Tree-Shaper | 1250 | 28 | 1.4 s | 60 | One of The Nexus's bosses: **Crystal Spikes**, **Trample**, **Frenzy**. Blows can't be interrupted |
| Drakos the Interrogator | 1250 | 28 | 1.4 s | 60 | One of The Oculus's bosses: **Thundering Stomp**, **Unstable Sphere**, **Magic Pull**. Blows can't be interrupted |
| Varos Cloudstrider | 1150 | 25 | 1.2 s | 60 | One of The Oculus's bosses: **Energize Cores**, **Arcane Volley**, **Amplify Magic**. Blows can't be interrupted |
| Mage-Lord Urom | 850 | 19 | 1.05 s | 60 | One of The Oculus's bosses: **Empowered Arcane Explosion**, **Frostbomb**, **Time Bomb**. Blows can't be interrupted |
| Krik'thir the Gatewatcher | 1150 | 25 | 1.2 s | 60 | One of Azjol-Nerub's bosses: **Mind Flay**, **Curse of Fatigue**, **Swarm**, **Frenzy**. Blows can't be interrupted |
| Hadronox | 1300 | 26 | 1.1 s | 60 | One of Azjol-Nerub's bosses: **Acid Cloud**, **Web Grab**, **Pierce Armor**, **Leech Poison**. Blows can't be interrupted |
| Elder Nadox | 1150 | 25 | 1.2 s | 60 | One of Ahn'kahet: The Old Kingdom's bosses: **Brood Plague**, **Berserk**, **Summon Swarmers**. Blows can't be interrupted |
| Prince Taldaram | 850 | 19 | 1.05 s | 60 | One of Ahn'kahet: The Old Kingdom's bosses: **Conjure Flame Sphere**, **Bloodthirst**, **Embrace of the Vampyr**. Blows can't be interrupted |
| Jedoga Shadowseeker | 850 | 19 | 1.05 s | 60 | One of Ahn'kahet: The Old Kingdom's bosses: **Cyclone Strike**, **Lightning Bolt**, **Thundershock**. Blows can't be interrupted |
| Amanitar | 1250 | 28 | 1.4 s | 60 | One of Ahn'kahet: The Old Kingdom's bosses: **Bash**, **Venom Bolt Volley**, **Entangling Roots**. Blows can't be interrupted |
| Trollgore | 1250 | 28 | 1.4 s | 60 | One of Drak'Tharon Keep's bosses: **Crush**, **Corpse Explode**, **Infected Wound**, **Summon Invaders**. Blows can't be interrupted |
| Novos the Summoner | 1150 | 25 | 1.2 s | 60 | One of Drak'Tharon Keep's bosses: **Arcane Blast**, **Blizzard**, **Wrath of Misery**, **Summon Minions**. Blows can't be interrupted |
| King Dred | 1300 | 26 | 1.1 s | 60 | One of Drak'Tharon Keep's bosses: **Grievous Bite**, **Bellowing Roar**, **Mangling Slash**, **Raptor Call**. Blows can't be interrupted |
| Erekem | 1150 | 25 | 1.2 s | 60 | One of The Violet Hold's bosses: **Lightning Bolt**, **Chain Heal**, **Stormstrike**. Blows can't be interrupted |
| Moragg | 1250 | 28 | 1.4 s | 60 | One of The Violet Hold's bosses: **Ray of Pain**, **Ray of Suffering**, **Optic Link**. Blows can't be interrupted |
| Ichoron | 1150 | 25 | 1.2 s | 60 | One of The Violet Hold's bosses: **Water Bolt Volley**, **Water Blast**, **Frenzy**. Blows can't be interrupted |
| Xevozz | 1150 | 25 | 1.2 s | 60 | One of The Violet Hold's bosses: **Arcane Barrage Volley**, **Arcane Buffet**, **Arcane Power**. Blows can't be interrupted |
| Lavanthor | 1300 | 26 | 1.1 s | 60 | One of The Violet Hold's bosses: **Flame Breath**, **Firebolt**, **Cauterizing Flames**. Blows can't be interrupted |
| Zuramat the Obliterator | 1250 | 28 | 1.4 s | 60 | One of The Violet Hold's bosses: **Shroud of Darkness**, **Void Shift**, **Summon Void Sentry**. Blows can't be interrupted |
| Slad'ran | 1150 | 25 | 1.2 s | 60 | One of Gundrak's bosses: **Poison Nova**, **Venom Bolt**, **Powerful Bite**, **Summon Constrictors**. Blows can't be interrupted |
| Drakkari Colossus | 1250 | 28 | 1.4 s | 60 | One of Gundrak's bosses: **Mighty Blow**, **Mojo Volley**, **Surge**. Blows can't be interrupted |
| Moorabi | 1150 | 25 | 1.2 s | 60 | One of Gundrak's bosses: **Ground Tremor**, **Numbing Shout**, **Determined Stab**, **Mojo Frenzy**. Blows can't be interrupted |
| Eck the Ferocious | 1300 | 26 | 1.1 s | 60 | One of Gundrak's bosses: **Eck Spring**, **Eck Spit**, **Eck Bite**, **Eck Berserk**. Blows can't be interrupted |
| Krystallus | 1250 | 28 | 1.4 s | 60 | One of Halls of Stone's bosses: **Ground Slam**, **Boulder Toss**, **Ground Spike**. Blows can't be interrupted |
| Maiden of Grief | 1250 | 28 | 1.4 s | 60 | One of Halls of Stone's bosses: **Storm of Grief**, **Shock of Sorrow**, **Pillar of Woe**. Blows can't be interrupted |
| General Bjarngrim | 1150 | 25 | 1.2 s | 60 | One of Halls of Lightning's bosses: **Intercept**, **Whirlwind**, **Mortal Strike**. Blows can't be interrupted |
| Volkhan | 1250 | 28 | 1.4 s | 60 | One of Halls of Lightning's bosses: **Shattering Stomp**, **Heat**, **Temper**. Blows can't be interrupted |
| Ionar | 1150 | 25 | 1.2 s | 60 | One of Halls of Lightning's bosses: **Ball Lightning**, **Static Overload**, **Disperse**. Blows can't be interrupted |
| Meathook | 1250 | 28 | 1.4 s | 60 | One of The Culling of Stratholme's bosses: **Disease Expulsion**, **Constricting Chains**, **Frenzy**. Blows can't be interrupted |
| Salramm the Fleshcrafter | 850 | 19 | 1.05 s | 60 | One of The Culling of Stratholme's bosses: **Shadow Bolt**, **Explode Ghoul**, **Steal Flesh**, **Summon Ghouls**. Blows can't be interrupted |
| Chrono-Lord Epoch | 1150 | 25 | 1.2 s | 60 | One of The Culling of Stratholme's bosses: **Wounding Strike**, **Time Warp**, **Curse of Exertion**. Blows can't be interrupted |
| Infinite Corruptor | 1250 | 28 | 1.4 s | 60 | One of The Culling of Stratholme's bosses: **Corrupting Blight**, **Void Strike**. Blows can't be interrupted |
| Marshal Jacob Alerius | 1150 | 24 | 1.1 s | 60 | One of Trial of the Champion's bosses: **Intercept**, **Bladestorm**, **Mortal Strike**. Blows can't be interrupted |
| Ambrose Boltspark | 850 | 19 | 1.05 s | 60 | One of Trial of the Champion's bosses: **Fireball**, **Blast Wave**. Blows can't be interrupted |
| Colosos | 1150 | 24 | 1.1 s | 60 | One of Trial of the Champion's bosses: **Chain Lightning**, **Healing Wave**, **Hex of Mending**. Blows can't be interrupted |
| Jaelyne Evensong | 950 | 21 | 0.95 s | 60 | One of Trial of the Champion's bosses: **Lightning Arrows**, **Multi-Shot**. Blows can't be interrupted |
| Lana Stouthammer | 950 | 21 | 0.95 s | 60 | One of Trial of the Champion's bosses: **Eviscerate**, **Fan of Knives**, **Poison Bottle**. Blows can't be interrupted |
| Mokra the Skullcrusher | 1150 | 24 | 1.1 s | 60 | One of Trial of the Champion's bosses: **Intercept**, **Bladestorm**, **Mortal Strike**. Blows can't be interrupted |
| Eressea Dawnsinger | 850 | 19 | 1.05 s | 60 | One of Trial of the Champion's bosses: **Fireball**, **Blast Wave**. Blows can't be interrupted |
| Runok Wildmane | 1150 | 24 | 1.1 s | 60 | One of Trial of the Champion's bosses: **Chain Lightning**, **Healing Wave**, **Hex of Mending**. Blows can't be interrupted |
| Zul'tore | 950 | 21 | 0.95 s | 60 | One of Trial of the Champion's bosses: **Lightning Arrows**, **Multi-Shot**. Blows can't be interrupted |
| Deathstalker Visceri | 950 | 21 | 0.95 s | 60 | One of Trial of the Champion's bosses: **Eviscerate**, **Fan of Knives**, **Poison Bottle**. Blows can't be interrupted |
| Eadric the Pure | 1150 | 24 | 1.1 s | 60 | One of Trial of the Champion's bosses: **Radiance**, **Hammer of the Righteous**, **Vengeance**. Blows can't be interrupted |
| Argent Confessor Paletress | 850 | 19 | 1.05 s | 60 | One of Trial of the Champion's bosses: **Holy Smite**, **Holy Fire**, **Renew**, **Summon Memory**. Blows can't be interrupted |
| Bronjahm | 1150 | 25 | 1.2 s | 60 | One of The Forge of Souls's bosses: **Magic's Bane**, **Corrupt Soul**, **Soulstorm**. Blows can't be interrupted |
| Forgemaster Garfrost | 1250 | 28 | 1.4 s | 60 | One of Pit of Saron's bosses: **Throw Saronite**, **Permafrost**, **Chilling Wave**, **Deep Freeze**. Blows can't be interrupted |
| Ick | 1250 | 28 | 1.4 s | 60 | One of Pit of Saron's bosses: **Mighty Kick**, **Poison Nova**, **Toxic Waste**. Blows can't be interrupted |
| Krick | 850 | 19 | 0.85 s | 60 | One of Pit of Saron's bosses: **Shadow Bolt**, **Explosive Barrage**. Blows can't be interrupted |
| Falric | 1150 | 25 | 1.2 s | 60 | One of Halls of Reflection's bosses: **Quivering Strike**, **Defiling Horror**, **Impending Despair**, **Hopelessness**. Blows can't be interrupted |
| Nefarian | 2800 | 40 | 1.35 s | 60 | Blackwing Lair's guardian: **Shadow Flame**, **Bellowing Roar**, **Veil of Shadow**, **The Bone Constructs** (4 run in at 20% health). Blows can't be interrupted |
| Onyxia | 2700 | 39 | 1.35 s | 60 | Onyxia's Lair's guardian: **Deep Breath**, **Wing Buffet**, **Bellowing Roar**, **Onyxian Whelps** (6 run in at 65%, 40% health). Blows can't be interrupted |
| Skeletal Mage | 135 | 16 | 1.1 s | 3 | Keeps about 9 m away and throws slow, heavy fireballs |
| Rival Warrior | 900 | 18 | 0.8 s | 16 | A rival adventurer (melee); his moves under Rival adventurers |
| Rival Hunter | 760 | 16 | 0.8 s | 16 | A rival adventurer (shoots); his moves under Rival adventurers |
| Rival Rogue | 720 | 13 | 0.6 s | 16 | A rival adventurer (melee); his moves under Rival adventurers |
| Rival Mage | 760 | 21 | 0.9 s | 16 | A rival adventurer (casts); his moves under Rival adventurers |
| Rival Priest | 780 | 18 | 0.9 s | 16 | A rival adventurer (casts); his moves under Rival adventurers |
| Rival Warlock | 780 | 18 | 0.95 s | 16 | A rival adventurer (casts); his moves under Rival adventurers |
| Rival Shaman | 800 | 18 | 0.9 s | 16 | A rival adventurer (casts); his moves under Rival adventurers |
| Rival Druid | 900 | 15 | 0.8 s | 16 | A rival adventurer (melee); his moves under Rival adventurers |

- **Mob levels**, as in WoW: yours, held inside the zone's range (Zone levels); in a dungeon yours, a boss 3 above and his escort 2. Each level gives ×1.5 health, ×1.35 damage and ×1.6 XP every six levels. The level shows to the left of the
  health bar (always shown while it's up; a quest-yellow sword beside it marks the mobs the quest you're on asks for, or
  the boss while he's up), coloured by the gap to yours, and the gap changes the fight both ways by
  **12% a level** (your damage × 1.12^(you − it), its damage to you × 1.12^(it − you)):

  | Colour | Its level | Your damage | Its damage | XP |
  |---|---|---|---|---|
  | Grey | 10+ below | up to ×3 | down to ×0.25 | none (a grey quest gives a twentieth) |
  | Green | 3–9 below | ×1.4–2.8 | ×0.36–0.71 | much less (−12% a level, to a tenth) |
  | White | within 2 | ×0.8–1.25 | ×0.8–1.25 | about the same |
  | Red | 3–9 above | ×0.36–0.71 | ×1.4–2.8 | more (+15% a level out in a zone, to ×2.2; in a dungeon +5%, to ×1.3) |
  | Skull (no number) | 10+ above | ×0.25 | ×4 | — you won't live to see it |

  With your level's power keeping pace (×1.5 damage every six levels), a fight with mobs of your own level takes
  about the same hits at every level. Camp mobs have three times the health they had, bosses
  twice. Quests have their zone's level, and their XP goes by the same colours.

- At most **7** enemies attack at once, fanned out round you; the rest stand behind them, waiting their turn.
- Every attack shows a red wedge on the ground where it will land.

