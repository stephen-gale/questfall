# How each ability looks

Every ability has its own look (Steve, 2026-12-24: "Do a review of all ability effects and see where we can add or improve the visuals"),
after a picture of WoW's own. The pictures are Blizzard's and aren't kept here: the names are warcraft.wiki.gg's files.

- What each does as it's used, flies, lands and lasts: `CAST`, `FLIGHT`, `LAND`, `LASTS` and `AURA` in `src/ui/skillLooks.ts`, by the ability's own name.
- The shapes they're made of (one draw for all of them, one more for lightning, drains and shafts of light): `src/ui/marks.ts`; spells in flight: `Comets` in `burst.ts`.
- Gold is written oranger than it looks (`0xffa226`): these colours add up, and a true gold turns lemon over grass.
- To see any of them: `node scripts/playtest/cast.cjs <dist> <out> <class,..> [ability,..|all] [scale]` takes five pictures of each (`__cast(id)` under `#autotest`).
- Whether a spell flies, and what the caster's body does, is WoW's own spell table's to say (Steve 2026-12-31, of Smite): `Spell.dbc`'s speed and `SpellVisual.dbc`'s missile, and the animation in its cast kit (`SpellCastDirected`: a hand put out at the target; `SpellCastOmni`: both raised). One with no missile goes in `DIRECT` (`tuning.ts`), and is cast from the free hand (`palm`, `skillMoves.ts`; `CastHand`, `ik.ts`), what shines in it `PALM` (`skillLooks.ts`). One that does fly leaves the same hand; a melee class's own bolt is a skill with `flies` (`skills.ts`). Every class was checked so on 2026-12-31. Not WoW's: Hammer of Justice thrown (Steve's).
- A new ability needs its row here and in `LAND` (`skillLooks.test.ts`).

## Warrior

| Ability | Ours | WoW's picture |
|---|---|---|
| Heroic Strike | two red cuts and a red flash | Heroic Strike (Archives Foil) TCG Card.png |
| Charge | dust and a ring where he sets off, a pale flash and waves where he hits | Charge TCG.jpg |
| Cleave | three green sweeps in front, a green flash on each | Cleave TCG.jpg |
| Rend | a dark red cut, blood; blood drips while it lasts | Eye of Rend TCG.jpg |
| Thunder Clap | lightning, white rings and broken ground | Thunder Clap (2011 Class Starter Horde Warrior) TCG Card.png |
| Overpower | a gold cut and a big gold flash | Overpower TCG Card.png |
| Execute | a great dark red cut, blood, the ground scorched | Execute TCG.jpg |
| Pummel | a flash; the spell's circle cracks across | Pummel TCG.jpg |
| Whirlwind | three steel sweeps all round and a gust, at once | Sweeping Strikes TCG.jpg |
| Victory Rush | an orange cut, orange motes rising off him | Victory Rush TCG.jpg |
| Mortal Strike | the biggest red cut, blood, the ground scorched | Mortal Strike TCG.jpg |
| Heroic Leap | a gold ring, broken ground | Heroic Leap (2011 Class Starter Alliance Warrior) TCG Card.png |
| Intimidating Shout | red waves of sound, red skulls going out | none found: from its icon and how it is described |
| Concussion Blow | a great yellow flash and a shock ring | Concussion Blow TCG Card.png |
| Bladestorm | red-hot sweeps, two winds of steel | Bladestorm TCG.jpg |

## Hunter

| Ability | Ours | WoW's picture |
|---|---|---|
| Arcane Shot | a violet streak and flash | Arcane Shot TCG.jpg |
| Concussive Shot | an orange streak, a shock ring; its target tinged blue while slowed | none found: from its icon and how it is described |
| Multi-Shot | a fan of green streaks | Multi-Shot TCG.jpg |
| Serpent Sting | a green streak and bubbles; they rise while it lasts | Serpent Sting (Class Starter 2010) TCG Card.png |
| Frost Trap | a ring of ice | none found: from its icon and how it is described |
| Rapid Fire | a whirl of gold round her and a golden ring till the last quick shot | Jotunheim Rapid-Fire Harpoon.jpg |
| Kill Shot | a long red streak, a great red flash, blood | none found: from its icon and how it is described |
| Scatter Shot | a flash and dust; the spell's circle cracks | Scatter Shot TCG.jpg |
| Aimed Shot | a long gold streak, a great gold flash | Aimed Shot TCG.jpg |
| Explosive Shot | a burning arrow, a burst of flames and scorched ground | Explosive Shot TCG.jpg |
| Kill Command | two red claw marks and blood | Kill Command.jpg |
| Volley | arrows raining on faintly lit ground | Volley TCG.jpg |
| Disengage | dust and wind where she stood, an icy streak and crystals | Disengage TCG.jpg |
| Bestial Wrath | red waves; the pet glows red till its last bite | Bestial Wrath.jpg |
| Chimera Shot | a green streak, violet claws, venom | Chimera Shot TCG.jpg |

## Mage

| Ability | Ours | WoW's picture |
|---|---|---|
| Fire Blast | fire bursting on the target itself, a flash and flames | Fire Blast TCG.jpg |
| Frostbolt | a shard of ice bursting into crystals | Frostbolt (Assault on Icecrown Citadel) TCG.jpg |
| Arcane Missiles | violet darts, violet flashes | Arcane Missiles TCG.jpg |
| Fireball | flames breaking out on the target, on them while it lasts | WR Ogre Mage Ignite statue.png |
| Frost Nova | a ring of ice | Frost Nova (Assault on Icecrown Citadel) TCG.jpg |
| Ice Lance | a long shard, a double burst of crystals | Ice Lance TCG.jpg |
| Pyroblast | the great fireball, flames round her as she throws it, a ring of fire and scorched ground | Pyroblast TCG.jpg |
| Counterspell | a violet ray; the spell's circle cracks | Counterspell (2011 Class Starter Alliance Mage) TCG Card.png |
| Cone of Cold | frost rolling out, crystals along the ground, ice breaking up | Cone of Cold TCG.jpg |
| Mana Shield | a violet bubble that flares as it's struck | Mana Shield TCG.jpg |
| Blizzard | ice falling on frozen ground | Blizzard TCG.jpg |
| Scorch | a small bolt of fire, a short flare on the target | WoW's icon, `spell_fire_soulburn` |
| Blink | a violet swirl and light where she stood | Blink TCG.jpg |
| Flamestrike | a pillar of fire and a field of flames | Flamestrike TCG.jpg |
| Presence of Mind | violet light rising, violet arcs round her till her last bolt | Presence of Mind TCG.jpg |
| Meteor | the burning rock, flames and broken ground | Living Meteor.jpg |

## Rogue

| Ability | Ours | WoW's picture |
|---|---|---|
| Sinister Strike | a steel cut and a little blood | Sinister Strike TCG.jpg |
| Cheap Shot | a puff of shadow where the Rogue left, a yellow flash | none found: from its icon and how it is described |
| Blade Flurry | two crossed steel sweeps, a crossed cut on each | Blade Flurry TCG.jpg |
| Garrote | a thin steel-blue cut, a little blood; blood drips while it lasts | Garrote.jpg |
| Fan of Knives | fourteen knives flying out | Fan of Knives TCG.jpg |
| Riposte | two crossed cuts, steel and pale gold | Divine Riposte TCG Card.png |
| Eviscerate | two crossed red cuts and a lot of blood | Eviscerate TCG.jpg |
| Kick | a flash; the spell's circle cracks | Blackout Kick.jpg |
| Instant Poison | green bubbles as it's put on, green drops falling from the blades while it lasts and flung off each enemy struck | (no picture looked up) |
| Vanish | a burst of grey smoke, and you're dark and see-through till you strike | (no picture looked up) |
| Ambush | shadow round the Rogue, a long violet cut | Ambush HS.jpg |
| Envenom | two crossed green cuts, venom bubbling | Envenom TCG.jpg |
| Gouge | a short steel cut, a yellow flash | Gouge TCG.jpg |
| Shadowstep | shadow opening at both ends, a violet cut | Shadowstep Signature HS.jpg |
| Slice and Dice | gold cuts, gold arcs round the Rogue while it lasts | Slice and Dice TCG.jpg |
| Killing Spree | crossed cuts and blood on each, one after another | Killing Spree TCG.jpg |

## Priest

| Ability | Ours | WoW's picture |
|---|---|---|
| Mind Blast | a violet swirl at the target's head | Mind Blast TCG Crop.jpg |
| Smite | light in her outstretched hand; light bursting on the target itself, a shaft and a sun, nothing flying to it | WoW's spell table: no missile, `HolySmite_Low_Chest` |
| Power Word: Shield | a shaft and a sun, then the golden bubble till broken | WoW's icon and spell table |
| Holy Nova | a sun breaking out round her, a ring to its reach, motes of healing | Holy Nova TCG.jpg |
| Shadow Word: Pain | a dark swirl on the target; wisps on them while it lasts | Shadow Word Pain TCG.jpg |
| Psychic Scream | violet waves, six skulls going out | Psychic Scream Comic.jpg |
| Mind Flay | violet strands drawn from the target | Melt Face TCG.jpg |
| Holy Fire | a shaft of light and golden flames on the target itself | Crest of Holy Fire.jpg |
| Silence | a violet ray; the spell's circle cracks | Cover of Silence TCG Card.png |
| Devouring Plague | a whirl of shadow with green in it on the target, bubbles while it lasts | Devouring Plague HS.jpg |
| Flash Heal | a golden shaft and motes rising | Flash Heal (2011 Class Starter Alliance Priest) TCG Card.png |
| Mind Sear | shadow falling on dark ground | Mind Sear HS.jpg |
| Shadow Word: Death | a violet swirl and a great skull rising | Shadow Word- Death TCG.jpg |
| Penance | three rays, a sun, motes on her | Blackhorn's Penance.jpg |
| Power Infusion | golden light, golden arcs round her till her last bolt | Power Infusion TCG.jpg |
| Halo | two great golden rings | Dausegne's Dissonant Halo lfr.png |

## Warlock

| Ability | Ours | WoW's picture |
|---|---|---|
| Shadow Bolt | a dark orb, a violet swirl | Shadow Bolt TCG.jpg |
| Death Coil | a green-ringed orb, a green skull | Death Coil (Warlock) TCG Crop.jpg |
| Rain of Fire | fireballs out of the sky | Rain of Fire HS.jpg |
| Corruption | a green whirl on the target; bubbles while it lasts | Corruption TCG.jpg |
| Howl of Terror | violet waves, green-eyed skulls | none found: from its icon and how it is described |
| Shadowburn | violet fire breaking out on the target | Shadowburn TCG.jpg |
| Drain Soul | blue-violet strands drawn from the target, a pale skull | Drain Essence TCG.jpg |
| Spell Lock | a green ray; the spell's circle cracks | none found: from its icon and how it is described |
| Immolate | flames on the target while it lasts | Immolate TCG.jpg |
| Drain Life | green strands drawn to the Warlock, green motes | A satyr draining life essence.jpg |
| Curse of Agony | a violet swirl and skull; wisps while it lasts | Curse of Agony HS.jpg |
| Seed of Corruption | a green swirl bursting, a green ring | Seed of Corruption TCG Card.png |
| Chaos Bolt | a great green fireball, green flames | Chaos Bolt TCG.jpg |
| Soul Fire | the biggest fireball, a ring of fire | none found: from its icon and how it is described |
| Inferno | a green meteor, green flames and burning ground | Arcane Inferno TCG Card.png |

## Shaman

| Ability | Ours | WoW's picture |
|---|---|---|
| Lightning Bolt | lightning from hand to target | Lightning Bolt TCG.jpg |
| Frost Shock | crystals bursting on the target; it is tinged blue | Frost Shock TCG.jpg |
| Chain Lightning | lightning from one to the next | Chain Lightning (Rank 3) HS.jpg |
| Flame Shock | flames on the target while it lasts | Flame Shock HS.jpg |
| Stormstrike | lightning out of the sky on the target, two blue cuts | WoW's icon and spell table |
| Earthbind Totem | the totem on broken earth, a ring at each pulse | Earthbind Totem TCG.jpg |
| Earth Shock | a yellow-green flash on the target, stones flung up | Earth Shock TCG.jpg |
| Elemental Mastery | lightning out of the sky on him, a blue ring till it is spent | none found: from its icon and how it is described |
| Wind Shear | wind round the target; the spell's circle cracks | Wind Shear TCG.jpg |
| Magma Totem | flames at the totem, burning ground | Magma Totem (Molten Core).jpg |
| Healing Stream Totem | drops of water rising, a blue pool | Healing Stream Totem TCG.jpg |
| Lava Burst | a lump of molten rock, flames and stones | Lava Burst TCG Card.png |
| Windfury Weapon | wind round the Shaman, pale blue arcs till the last bolt | Windfury Weapon.jpg |
| Thunderstorm | seven bolts out of the sky | Thunderstorm TCG.jpg |
| Healing Wave | a blue shaft, ripples and drops rising | Healing Wave TCG.jpg |
| Earthquake | ground cracked open and glowing, rocks bursting up | Earthquake.jpg |

## Paladin

| Ability | Ours | WoW's picture |
|---|---|---|
| Judgement | a hand held out; a golden hammer coming down, a sun | Jin'do's Judgement TCG.jpg |
| Hammer of Justice | the thrown hammer, then a hammer over the target | Hammer of Justice (Assault on Icecrown Citadel) TCG.jpg |
| Seal of Command | a shaft and a hammer of light, a golden ring till the last blow | Seal of Command TCG.jpg |
| Consecration | golden light running along cracks in the ground | Consecration TCG.jpg |
| Holy Wrath | a shaft on him and six round him | Holy Wrath TCG.jpg |
| Hammer of Wrath | a golden hammer thrown, a shaft of light, a sun and a ring where it lands | Hammer of Wrath TCG.jpg |
| Rebuke | a flash; the spell's circle cracks | Rebuke HS.jpg |
| Flash of Light | a golden shaft, a sun, motes rising | Flash of Light HS.jpg |
| Divine Storm | golden sweeps and four hammers turning | Divine Storm TCG.jpg |
| Avenger's Shield | a shield flying from one to the next | Avenger's Shield TCG.jpg |
| Exorcism | a shaft of light, a sun, golden flames | Sha of Anger TBoS.jpg |
| Crusader Strike | two crossed golden cuts | Crusader Strike TCG.jpg |
| Divine Shield | a golden bubble that flares as it's struck | Divine Shield WoW.jpg |
| Avenging Wrath | golden wings till the last blow | Liadrin Avenging Wrath HS.jpg |

## Druid

| Ability | Ours | WoW's picture |
|---|---|---|
| Claw | orange claw marks | Claw, Claw, Bite TCG Card.png |
| Pounce | two sets of claw marks and dust | Pounce HS.jpg |
| Swipe | claw marks on each, orange sweeps | Swipe TCG.jpg |
| Rake | red claw marks, blood; blood drips while it lasts | Rake HS.jpg |
| Demoralizing Roar | waves of sound and dust | Demoralizing Roar TCG.jpg |
| Shred | two sets of claw marks crossing, blood | Shred TCG.jpg |
| Ferocious Bite | jaws snapping shut, blood | none found: from its icon and how it is described |
| Bash | a great flash; the spell's circle cracks | Bash (Heroes of Azeroth) TCG Card.png |
| Mangle | the widest claw marks, a flash, blood | none found: from its icon and how it is described |
| Rip | dark red claw marks, a lot of blood | Nether Rip TCG.jpg |
| Frenzied Regeneration | a green shaft and leaves rising | none found: from its icon and how it is described |
| Thrash | red claw marks all round | Skull Thrash.jpg |
| Wild Charge | gold claw marks and dust | none found: from its icon and how it is described |
| Savage Roar | orange waves, orange arcs round the Druid till the last blow | Savage Roar TCG.jpg |
| Berserk | a red roar, a ring round her till the last Mangle | Berserk Elemental Reforged.png |

## Death Knight

Our own class: no pictures to match.

| Ability | Ours |
|---|---|
| Death Grip | a pale green rope of light from the hand, a whirl where it takes hold, dust where the enemy stood |
| Frost Strike | an ice-blue cut and frost |
| Heart Strike | a wide bone-white sweep |
| Plague Strike | a sickly green cut; green drips while it lasts |
| Hungering Cold | a ring of frost and ice crystals |
| Rune Strike | a pale violet cut |
| Soul Reaper | a heavy dark red cut |
| Mind Freeze | a flash; the spell's circle cracks |
| Death Strike | a red cut, red motes drawn back |
| Death and Decay | fouled green ground with skulls rising |
| Bone Shield | a bone-white bubble and rings till broken |
| Howling Blast | a burst of ice on the target |
| Obliterate | an ice-blue cut and a rune ring |
| Death Coil | a green-ringed orb flying from the hand, a green whirl, green drips after |
| Army of the Dead | stones and shades thrown up round them, bone-white rings |
