# The bags

Steve, 2026-12-28: "The bag icons don't look like genuine wow bags. Do a census of wow bags and collect the most iconic ones to use for our icons, or ones bought from vendors. Start with a basic red pouch, then work your way up. A different colour for each level will help with visual differentiation."

Painted by `scripts/icons/bags.py` (`python3 scripts/icons/paint.py bags`) into `public/bags/`; names, slots and prices are `BAG` in `src/engine/tuning.ts`. WoW's pictures are for looking at only and never go in this repo.

## Ours

| Bag | WoW's picture | What had to be found on ours |
|---|---|---|
| Small Red Pouch (6 slots in WoW) | `inv_misc_bag_09_red` | round flap with a dipping, piped lip; pearl stud at its right; gusset seam down the front; piped side; brown belt behind |
| Blue Leather Bag (8) | `inv_misc_bag_05` | boxy, tipped, its left side showing; wide flap with sharp shoulders and a round lip; round blue button on a pale toggle; great turquoise stitches along the foot |
| Large Green Sack (10) | `inv_misc_bag_10_green` | fat and round; folds gathered to a neck at the upper right; twisted gold rope with a hanging end; ruffled mouth |
| Traveler's Backpack (16) | `inv_misc_bag_08` | golden hide; great silver D buckle with its prong, on a slanting strap with a rounded tip; flap with a pale edge; side pocket; saddle stitches |
| Imbued Netherweave Bag (18) | `inv_misc_bag_24_netherweave_imbued` | violet cloth; flap laced across in gold; gold hook; whipped edges; bow with hanging cords; vial at the left; the Nether behind |

What strays, on purpose: the Blue Leather Bag is a truer blue than WoW's slate, so no two bags are near in colour; the backpack is shown whole, where WoW's picture is a close-up of its buckle; its strap is redder.

The bags WoW's vendors sell everywhere (Small Brown Pouch, Brown Leather Satchel, Heavy Brown Bag, Huge Brown Sack) share two pictures, both brown, so they couldn't tell five levels apart.

## The census

Every bag for anything (not the ammunition, soul and profession bags) from WoW, The Burning Crusade and Wrath of the Lich King, by the picture it uses: 82 bags, 44 pictures. From warcraft.wiki.gg's list of bags and each bag's own page; the pictures seen at wow.zamimg.com.

| Picture | Bags (slots) | Ours |
|---|---|---|
| `inv_box_01` | Sturdy Lunchbox (12) |  |
| `inv_box_04` | Darkmoon Storage Box (16) |  |
| `inv_misc_bag_01` | Linen Bag (6), Gnoll Hide Sack (8) |  |
| `inv_misc_bag_02` | Red Linen Bag (6), Red Leather Bag (8) |  |
| `inv_misc_bag_03` | Green Leather Bag (8) |  |
| `inv_misc_bag_04` | Sunstrider Book Satchel (4), Courier's Bag (6) |  |
| `inv_misc_bag_05` | Empty Draenei Supply Pouch (4), Blue Leather Bag (8), Murloc Skin Bag (10) | **Blue Leather Bag**, bag 2 |
| `inv_misc_bag_06` | White Leather Bag (8) |  |
| `inv_misc_bag_07` | Small Silk Pack (10) |  |
| `inv_misc_bag_07_black` | Black Silk Pack (10), Deviate Hide Pack (10), Journeyman's Backpack (14) |  |
| `inv_misc_bag_07_blue` | Nolkai's Bag (8) |  |
| `inv_misc_bag_07_green` | Green Silk Pack (10) |  |
| `inv_misc_bag_07_red` | Large Knapsack (12) |  |
| `inv_misc_bag_08` | Fel Steed Saddlebags (10), Traveler's Backpack (16) | **Traveler's Backpack**, bag 4 |
| `inv_misc_bag_09` | Small Brown Pouch (6), Brown Leather Satchel (8) |  |
| `inv_misc_bag_09_black` | Small Black Pouch (6) |  |
| `inv_misc_bag_09_blue` | Small Blue Pouch (6) |  |
| `inv_misc_bag_09_green` | Small Green Pouch (6) |  |
| `inv_misc_bag_09_red` | Magister's Pouch (4), Small Red Pouch (6) | **Small Red Pouch**, bag 1 |
| `inv_misc_bag_10` | Penny Pouch (1), Handmade Leather Bag (4), Old Blanchy's Feed Pouch (4), Kodo Hide Bag (6), Old Moneybag (6), Captain Sanders' Booty Bag (8), Handmade Leather Bag (8), Old Blanchy's Feed Pouch (8), Woolen Bag (8), Heavy Brown Bag (10), Large Brown Sack (10), Huge Brown Sack (12) |  |
| `inv_misc_bag_10_black` | Large Rucksack (10), Deathweave Bag (12), Mageweave Bag (12) |  |
| `inv_misc_bag_10_blue` | Wizbang's Gunnysack (6), Gunnysack of the Night Watch (10), Large Blue Sack (10) |  |
| `inv_misc_bag_10_green` | Green Woolen Bag (8), Large Green Sack (10), Ooze-covered Bag (10) | **Large Green Sack**, bag 3 |
| `inv_misc_bag_10_red` | Red Woolen Bag (8), Large Red Sack (10), Red Mageweave Bag (12) |  |
| `inv_misc_bag_11` | Troll-Hide Bag (14) |  |
| `inv_misc_bag_12` | Snakeskin Bag (10), Tattered Hexcloth Sack (20) |  |
| `inv_misc_bag_13` | Demon Hide Sack (16), Bottomless Bag (18), Sun Touched Satchel (20) |  |
| `inv_misc_bag_14` | Mooncloth Bag (16), Panther Hide Sack (18) |  |
| `inv_misc_bag_17` | Thawpelt Sack (14), Halaani Bag (18), Supply Bag (18) |  |
| `inv_misc_bag_19` | Explorer's Knapsack (14), Runecloth Bag (14) |  |
| `inv_misc_bag_20` | Wayfarer's Knapsack (16) |  |
| `inv_misc_bag_21` | Draenic Leather Pack (14) |  |
| `inv_misc_bag_22` | Onyxia Hide Backpack (18), Enlarged Onyxia Hide Backpack (22) |  |
| `inv_misc_bag_23_netherweave` | Netherweave Bag (16) |  |
| `inv_misc_bag_24_netherweave_imbued` | Imbued Netherweave Bag (18) | **Imbued Netherweave Bag**, bag 5 |
| `inv_misc_bag_25_mooncloth` | Primal Mooncloth Bag (20) |  |
| `inv_misc_bag_26_spellfire` | Papa's New Bag (20), Dragon Hide Bag (22), Papa's Brand New Bag (22) |  |
| `inv_misc_bag_27` | "Gigantique" Bag (22) |  |
| `inv_misc_bag_28_halloween` | Jack-o'-Lantern (18) |  |
| `inv_misc_bag_enchantedmageweave` | Frostweave Bag (20) |  |
| `inv_misc_bag_enchantedrunecloth` | Pit Lord's Satchel (20), Glacial Bag (22) |  |
| `inv_misc_food_59` | Pumpkin Bag (16) |  |
| `inv_misc_ornatebox` | Jewelry Box (6) |  |
| `inv_misc_shadowegg` | Portable Hole (24) |  |
