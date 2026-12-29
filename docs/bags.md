# The bags

Steve, 2026-12-28: "The bag icons don't look like genuine wow bags. Do a census of wow bags and collect the most iconic ones to use for our icons, or ones bought from vendors. Start with a basic red pouch, then work your way up. A different colour for each level will help with visual differentiation."

Painted by `scripts/icons/bags.py` (`python3 scripts/icons/paint.py bags`) into `public/bags/`; names, slots and prices are `BAG` in `src/engine/tuning.ts`. WoW's pictures are for looking at only and never go in this repo.

## Ours

| Bag | WoW's picture | What had to be found on ours |
|---|---|---|
| Small Brown Pouch (6 slots in WoW) | `inv_misc_bag_09` | flap slanting up to the right, its lip dipping to a pearl stud; gusset seam down the front; every edge piped in pale hide; brown belt behind |
| Green Leather Bag (8) | `inv_misc_bag_03` | tipped, its dark left side showing; pale sea-green flap with sharp shoulders and a round lip; round amber button on a rose toggle; great red stitches along the foot |
| Large Blue Sack (10) | `inv_misc_bag_10_blue` | fat and squat; deep folds running to a neck at the upper right; russet cord with a hanging end; ruffled mouth |
| Large Knapsack (12) | `inv_misc_bag_07_red` | lid orange on top, folded over red to a cream stud; pale seam down its corner with stitches by it; a pocket on each side |
| Traveler's Backpack (16) | `inv_misc_bag_08` | close up: golden hide; great square silver buckle with rounded corners, red-brown leather in it, its pin over the rim at the lower left; strap down from the upper right, its rounded end below; pointed flap piped along its foot; brown side pocket with a pale edge and lacing; dark gusset with tabs down the left |
| Mooncloth Bag (16) | `inv_misc_bag_14` | stiff box tipped to its side; two turquoise panels piped in white, a dark seam inside each, a zigzag dart down them, pearls at the corners; indigo side with a rolled pocket, lilac bands and marks; plum foot; pocket on the far side |
| Netherweave Bag (16) | `inv_misc_bag_23_netherweave` | violet belly; deep purple flap edged in gold, embroidered in gold and lilac thread, one thread winding down each side in three curls, beads between, its halves mirrored (Steve: a pattern, never holes, not too light, its edges curved); gold crescent and pin hung on a loop; gold thread laced round its edge; a burst of cord loops with hanging ends, more at its foot; side open at the top, a bronze tube and a dark stone in silver there; blue-violet strap |

Each is drawn bigger in its picture than the one before (Steve 2026-12-29: "or it's as if they go down in size again which is confusing as bag space increases"): the first three whole with room round them, the knapsack filling its ring, the last three cropped by it (`zoom`, the number after the three glows in each `show`).

Steve chose these and their sizes the same day (8, 12, 16, 20, 24, 28, 32 slots here), replacing a first pick of five. A colour each: brown, green, blue, red, gold, turquoise, violet.

What strays, on purpose: each has a faint glow of its own colour behind it, as our other icons do; the blue sack is a little taller than WoW's and stands smaller in its picture, and the backpack's buckle is square, not WoW's half-round (all Steve's).

## The census

Every bag for anything (not the ammunition, soul and profession bags) from WoW, The Burning Crusade and Wrath of the Lich King, by the picture it uses: 82 bags, 44 pictures. From warcraft.wiki.gg's list of bags and each bag's own page; the pictures seen at wow.zamimg.com.

| Picture | Bags (slots) | Ours |
|---|---|---|
| `inv_box_01` | Sturdy Lunchbox (12) |  |
| `inv_box_04` | Darkmoon Storage Box (16) |  |
| `inv_misc_bag_01` | Linen Bag (6), Gnoll Hide Sack (8) |  |
| `inv_misc_bag_02` | Red Linen Bag (6), Red Leather Bag (8) |  |
| `inv_misc_bag_03` | Green Leather Bag (8) | **Green Leather Bag**, bag 2 |
| `inv_misc_bag_04` | Sunstrider Book Satchel (4), Courier's Bag (6) |  |
| `inv_misc_bag_05` | Empty Draenei Supply Pouch (4), Blue Leather Bag (8), Murloc Skin Bag (10) |  |
| `inv_misc_bag_06` | White Leather Bag (8) |  |
| `inv_misc_bag_07` | Small Silk Pack (10) |  |
| `inv_misc_bag_07_black` | Black Silk Pack (10), Deviate Hide Pack (10), Journeyman's Backpack (14) |  |
| `inv_misc_bag_07_blue` | Nolkai's Bag (8) |  |
| `inv_misc_bag_07_green` | Green Silk Pack (10) |  |
| `inv_misc_bag_07_red` | Large Knapsack (12) | **Large Knapsack**, bag 4 |
| `inv_misc_bag_08` | Fel Steed Saddlebags (10), Traveler's Backpack (16) | **Traveler's Backpack**, bag 5 |
| `inv_misc_bag_09` | Small Brown Pouch (6), Brown Leather Satchel (8) | **Small Brown Pouch**, bag 1 |
| `inv_misc_bag_09_black` | Small Black Pouch (6) |  |
| `inv_misc_bag_09_blue` | Small Blue Pouch (6) |  |
| `inv_misc_bag_09_green` | Small Green Pouch (6) |  |
| `inv_misc_bag_09_red` | Magister's Pouch (4), Small Red Pouch (6) |  |
| `inv_misc_bag_10` | Penny Pouch (1), Handmade Leather Bag (4), Old Blanchy's Feed Pouch (4), Kodo Hide Bag (6), Old Moneybag (6), Captain Sanders' Booty Bag (8), Handmade Leather Bag (8), Old Blanchy's Feed Pouch (8), Woolen Bag (8), Heavy Brown Bag (10), Large Brown Sack (10), Huge Brown Sack (12) |  |
| `inv_misc_bag_10_black` | Large Rucksack (10), Deathweave Bag (12), Mageweave Bag (12) |  |
| `inv_misc_bag_10_blue` | Wizbang's Gunnysack (6), Gunnysack of the Night Watch (10), Large Blue Sack (10) | **Large Blue Sack**, bag 3 |
| `inv_misc_bag_10_green` | Green Woolen Bag (8), Large Green Sack (10), Ooze-covered Bag (10) |  |
| `inv_misc_bag_10_red` | Red Woolen Bag (8), Large Red Sack (10), Red Mageweave Bag (12) |  |
| `inv_misc_bag_11` | Troll-Hide Bag (14) |  |
| `inv_misc_bag_12` | Snakeskin Bag (10), Tattered Hexcloth Sack (20) |  |
| `inv_misc_bag_13` | Demon Hide Sack (16), Bottomless Bag (18), Sun Touched Satchel (20) |  |
| `inv_misc_bag_14` | Mooncloth Bag (16), Panther Hide Sack (18) | **Mooncloth Bag**, bag 6 |
| `inv_misc_bag_17` | Thawpelt Sack (14), Halaani Bag (18), Supply Bag (18) |  |
| `inv_misc_bag_19` | Explorer's Knapsack (14), Runecloth Bag (14) |  |
| `inv_misc_bag_20` | Wayfarer's Knapsack (16) |  |
| `inv_misc_bag_21` | Draenic Leather Pack (14) |  |
| `inv_misc_bag_22` | Onyxia Hide Backpack (18), Enlarged Onyxia Hide Backpack (22) |  |
| `inv_misc_bag_23_netherweave` | Netherweave Bag (16) | **Netherweave Bag**, bag 7 |
| `inv_misc_bag_24_netherweave_imbued` | Imbued Netherweave Bag (18) |  |
| `inv_misc_bag_25_mooncloth` | Primal Mooncloth Bag (20) |  |
| `inv_misc_bag_26_spellfire` | Papa's New Bag (20), Dragon Hide Bag (22), Papa's Brand New Bag (22) |  |
| `inv_misc_bag_27` | "Gigantique" Bag (22) |  |
| `inv_misc_bag_28_halloween` | Jack-o'-Lantern (18) |  |
| `inv_misc_bag_enchantedmageweave` | Frostweave Bag (20) |  |
| `inv_misc_bag_enchantedrunecloth` | Pit Lord's Satchel (20), Glacial Bag (22) |  |
| `inv_misc_food_59` | Pumpkin Bag (16) |  |
| `inv_misc_ornatebox` | Jewelry Box (6) |  |
| `inv_misc_shadowegg` | Portable Hole (24) |  |
