# The cities' leaders and well-known people

Steve, 2026-12-28, of the review of what's missing from WoW, picked its second gap: the leaders and famous people of all ten cities. Ours had none: every
capital was full of nameless townsfolk. Who stands where is `src/engine/cityPeople.ts` (name and title exactly as WoW writes them); the figures are
`scripts/blender/cityfolk.py`, each the players' own body in his or her own clothes (`Hero`), but for General Marcus Jonathan on his horse (`enclavehorse.py`),
Farseer Nobundo (`outfolk.py`, the Broken's body) and G'eras (`sunfolk.py`). They only stand about, like the townsfolk: no quests, no words, no waving. Come within 11 m and
their names go up over them in green, the title under it (`drawFolkNames`, `main.ts`).

**How they were chosen.** From WoW's list to ours: every creature with a name of its own spawned in the ten cities in Wrath 3.3.5 (cmangos `wotlk-db`; about a
thousand), then each race's and faction's leader, those with a title of rank, and the ones players remember without one (Topper McNabb, Gamon, Haris Pilton). The
time is Wrath, as everywhere in the game: Varian is home, Sylvanas rules the Undercity, Thrall is Warchief.

**Beside WoW's.** Each was pictured on its own (Warcraft Wiki's pictures stay out of this public repository), built, and set beside the picture.

## The census

| City | Who | Title | Ours | What the picture shows | Verdict |
|---|---|---|---|---|---|
| Stormwind | King Varian Wrynn | King of Stormwind | `folk_varian_human` | a topknot, a fur collar, great eagle-headed shoulders, Shalamayne | matches; his skirt is shorter |
| Stormwind | Prince Anduin Wrynn | Prince of Stormwind | `folk_anduin_human` | a boy in a blue waistcoat and brown shorts | matches |
| Stormwind | Lady Jaina Proudmoore | Ruler of Theramore | `folk_jaina_human` | violet over white, a steel bodice, bare at the waist, a green crystal on her staff | matches |
| Stormwind | Master Mathias Shaw | Leader of SI:7 | `folk_shaw_human` | dark leather laced over with pale cord | matches |
| Stormwind | Archbishop Benedictus | - | `folk_benedictus_human` | a golden hood and gown, wide striped sleeves, a mace that shines | matches |
| Stormwind | General Marcus Jonathan | High Commander of Stormwind Defense | `folk_jonathan_human` | on a dapple grey with white feathers, bareheaded, red hair and beard, steel edged in blue, the blue and gold tabard, a hammer behind him | matches |
| Stormwind | Topper McNabb | - | `folk_topper_human` | a torn white shirt and yellow breeches cut short, barefoot, long brown hair | matches |
| Stormwind | Elling Trias | Master of Cheese | `folk_trias_human` | an eyepatch, a red waistcoat | matches |
| Stormwind | Ol' Emma | - | `folk_emma_human` | grey-haired, a pale blue blouse, a brown skirt | matches |
| Ironforge | King Magni Bronzebeard | Lord of Ironforge | `folk_magni_dwarf` | a beard to his belt, plates standing at his neck, a stone-headed hammer | matches |
| Ironforge | Royal Historian Archesonus | - | `folk_archesonus_dwarf` | a long scholar's coat of red and black, a monocle, her book | matches |
| Ironforge | High Tinker Mekkatorque | King of Gnomes | `folk_mekkatorque_gnome` | goggles, a gear on his brow, the cogwheel tabard over his plate, a wrench | matches; his picture is of WoW's hologram of him, so the colours are from his others |
| Ironforge | Tinkmaster Overspark | - | `folk_overspark_gnome` | spikes of pink hair, red goggles, his hammer | matches |
| Ironforge | High Explorer Magellas | Explorers' League | `folk_magellas_dwarf` | round spectacles, a green coat edged in fur | matches |
| Ironforge | High Priest Rohan | - | `folk_rohan_dwarf` | a grey plait of a beard, an orange robe, points of silver at his shoulders | matches |
| Darnassus | Tyrande Whisperwind | High Priestess of Elune | `folk_tyrande_nightelf` | a white gown worked in silver, the moon on her brow, her bow | matches |
| Darnassus | Chief Archaeologist Greywhisker | - | `folk_greywhisker_dwarf` | a monocle, a brown waistcoat, great white sleeves | matches |
| Darnassus | Arch Druid Fandral Staghelm | - | `folk_staghelm_nightelf` | bare to the waist, leaf-green and fur, a skirt winged with feathers | matches |
| Darnassus | Archmage Mordent Evenshade | The Highborne | `folk_mordent_nightelf` | a dark coat over blue, blue crystal on his staff | matches |
| The Exodar | Prophet Velen | - | `folk_velen_draenei` | the great gold frame behind his head, a white beard to his waist, violet gems hung from red shoulders | matches |
| The Exodar | O'ros | - | - | part of the city already: its name only | the landmark already |
| The Exodar | Farseer Nobundo | - | `folk_nobundo_broken` | a Broken in a blue hood and robe with wide sleeves, a crystal in his hand | matches |
| Orgrimmar | Thrall | Warchief | `folk_thrall_orc` | black plate edged in bronze, great gold-rimmed shoulders, the Doomhammer | matches |
| Orgrimmar | Vol'jin | - | `folk_voljin_troll` | a blaze of red hair, planks of wood for shoulders, painted leather breeches | matches |
| Orgrimmar | Eitrigg | - | `folk_eitrigg_orc` | an old orc, white topknot and beard, spiked red shoulders rimmed in steel | matches |
| Orgrimmar | Overlord Runthak | - | `folk_runthak_orc` | black steel framed in red from head to foot | matches |
| Orgrimmar | Gamon | - | `folk_gamon_tauren` | pale grey, dark-maned, an ochre jerkin, blue bands on his arms | matches |
| Orgrimmar | Neeru Fireblade | - | `folk_neeru_orc` | a red shirt over dark breeches, a black iron mace | matches |
| Orgrimmar | Zor Lonetree | Elder Far Seer | `folk_zor_orc` | the Elder Far Seer in pale hide laced with straps | matches |
| Thunder Bluff | Cairne Bloodhoof | High Chieftain | `folk_cairne_tauren` | white with age, bronze shoulders, a band of gold at his brow, his totem of a club | matches |
| Thunder Bluff | Sage Truthseeker | - | `folk_truthseeker_tauren` | brown-maned, the hide robe of orange and turquoise, a stone hammer | matches |
| Thunder Bluff | Magatha Grimtotem | Elder Crone | `folk_magatha_tauren` | black, white plaits, a hide robe trimmed in fur | matches |
| Thunder Bluff | Arch Druid Hamuul Runetotem | - | `folk_hamuul_tauren` | pale, brown-maned, a feathered staff | matches |
| Undercity | Lady Sylvanas Windrunner | Banshee Queen | `folk_sylvanas_bloodelf` | a dark red hood and torn cloak, plum leather edged in gold, skulls and feathers on her shoulders | matches |
| Undercity | Dark Ranger Anya | - | `folk_anya_nightelf` | a dark hood and cloak, two curved blades | matches |
| Undercity | Overseer Kraggosh | - | `folk_kraggosh_orc` | dark plate, the Horde's red tabard, an axe of two blades | matches |
| Undercity | Master Apothecary Faranell | - | `folk_faranell_deathless` | a black gown bordered in grey, a phial in either hand | matches |
| Undercity | Bethor Iceshard | - | `folk_bethor_deathless` | a magenta skirt, a white doublet, a wand alight | matches |
| Silvermoon City | Lor'themar Theron | Regent Lord of Quel'Thalas | `folk_lorthemar_bloodelf` | red and gold, a long tabard, spines of gold at the shoulder, one blind eye | matches; his picture is small, so his plate is plainer |
| Silvermoon City | Grand Magister Rommath | - | `folk_rommath_bloodelf` | a collar to his eyes, a red gown worked in gold, a blade of red crystal | matches |
| Silvermoon City | Halduron Brightwing | Ranger General | `folk_halduron_bloodelf` | blue scale, wolf-jawed shoulders set with light, a band at his brow | matches |
| Silvermoon City | Lord Solanar Bloodwrath | - | `folk_solanar_bloodelf` | black plate edged in red, a half helm, thorns up from the shoulder | matches |
| Silvermoon City | Knight-Lord Bloodvalor | - | `folk_bloodvalor_bloodelf` | dark violet hair, red plate rimmed in gold, a black tabard | matches |
| Shattrath City | A'dal | - | - | part of the city already: its name only | the landmark already |
| Shattrath City | Khadgar | Sons of Lothar | `folk_khadgar_human` | blue robes, broad white and gold wings of a collar, a white beard, his staff | matches |
| Shattrath City | Lady Liadrin | Blood Knight Matriarch | `folk_liadrin_bloodelf` | white steel winged at the shoulder, the Shattered Sun's black tabard, a notched blade | matches |
| Shattrath City | G'eras | - | `folk_geras_naaru` | a naaru of violet crystal: a crowned head of shards, wings and lances about a star, two long blades below | matches |
| Shattrath City | Ishanah | High Priestess of the Aldor | `folk_ishanah_draenei` | white-haired, blue and silver, wings of light from her shoulders, a golden mace | matches |
| Shattrath City | Voren'thal the Seer | - | `folk_vorenthal_bloodelf` | silver hair bound high, navy and gold, a white gown | matches |
| Shattrath City | Haris Pilton | Socialite | `folk_haris_bloodelf` | mirrored glasses, a navy waistcoat, red breeches cut short | matches |
| Shattrath City | Griftah | Amazing Amulets | `folk_griftah_troll` | orange and green from neck to ankle | matches; no tattoos on his chest |
| Dalaran | Rhonin | Leader of the Kirin Tor | `folk_rhonin_human` | red hair to his shoulders, the Kirin Tor's dark mail with its eyes, a staff of fire | matches |
| Dalaran | Vereesa Windrunner | Ranger General of the Silver Covenant | `folk_vereesa_highelf` | silver hair, the Silver Covenant's pale tabard over blue mail, thorned shoulders | matches |
| Dalaran | Archmage Vargoth | Kirin Tor | `folk_vargoth_human` | a magenta hat with a crooked point, a robe of rose and violet | matches |
| Dalaran | Archmage Modera | - | `folk_modera_human` | grey hair cut short, the Kirin Tor's violet tabard and eye, crystal shoulders, a crescent staff | matches |
| Dalaran | Archmage Lan'dalock | - | `folk_landalock_highelf` | long dark violet hair, the Kirin Tor's tabard over dark robes, a staff of violet runes | matches |
| Dalaran | Archmage Aethas Sunreaver | - | `folk_aethas_bloodelf` | a faceted helm hides his face, red crystal and gold | matches |
| Dalaran | Archmage Timear | - | `folk_timear_human` | black hair cut short, the Kirin Tor's tabard over dark robes, a staff of blue runes | matches |
| Dalaran | Jepetto Joybuzz | Toymaker | `folk_jepetto_gnome` | a crest of pink hair, whiskers like wings, a monocle | matches |
| Dalaran | Breanni | Pet Supplies | `folk_breanni_gnome` | two white-gold buns, a violet gown worked in gold | matches |

## Left out, and why

| Who | Why |
|---|---|
| Highlord Bolvar Fordragon, Lady Katrana Prestor, Varimathras | they had gone from their cities by Wrath |
| Garrosh Hellscream, High Overlord Varok Saurfang, Muradin Bronzebeard, Baine Bloodhoof, Krasus, Tirion Fordring | they stand in no city in Wrath |
| Grand Apothecary Putress, Khanok | only there for the battle for the Undercity |
| Grand Admiral Jes-Tereth, Renzik, Senator Barin Redstone, Advisor Belgrum, Rellian Greenspyre, Mokvar, Zardeth of the Black Claw, Keeper Bel'dugur, Magister Astalor Bloodsworn, Champion Vranesh, General Tiras'alan, Minigob Manabonk, Zidormi | known for one quest or errand; pictured, and the next to add if any are |
| Class trainers | ours are the buildings themselves |
| Bankers, auctioneers, innkeepers, merchants, battlemasters, stable masters, profession trainers and the rest | they keep shop or teach; the city's own townsfolk stand for them |
| Triggers, visuals, totems, critters | never seen as people |

## Adding one

A row in `cityPeople.ts`, a row in `cityfolk.py` (`man(...)`; a woman's name goes in `WOMAN` in `models.ts`), then
`HEROES=<sources>/mobs python scripts/blender/cityfolk.py - <out> folk_<name>_<race>`, the result into `mobs/cityfolk/` of `questfall-models`, `build-models.mjs` for that key
(it reads the list from `cityPeople.ts`), and a line here. `cityPeople.test.ts` fails until all are there. How tall they stand goes by the neck, not the crown (`standTall`, `folk.ts`), so a
crest, a hood or a staff doesn't make a small man of anyone; a leader WoW draws bigger is a row in `STATURE`.
