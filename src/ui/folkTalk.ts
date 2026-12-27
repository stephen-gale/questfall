// What the townsfolk say (Steve 2026-12-27): now and then a line over someone's head as you pass, about the zone's troubles or the boss you've just
// beaten, and a greeting in their own people's way when you tap them. Short, true of the zone whichever side you're on, places and mobs by WoW's names.
import type { City } from '../engine/sides';

/** What each people says when you speak to them, WoW's own greetings where they have them. */
const GREETINGS: Record<string, string[]> = {
  human: ['Well met.', 'Greetings.', "King's honour, friend.", 'Light be with you.'],
  dwarf: ['Hello there.', 'Aye?', 'Well met!', 'Keep yer feet on the ground.'],
  gnome: ['Salutations!', 'Honoured, I\'m sure.', 'My, you\'re a tall one!'],
  nightelf: ['Ishnu-alah.', 'Elune-adore.', 'Elune be praised.', 'Goddess watch over you.'],
  highelf: ["Bal'a dash.", 'Anaria shola.'],
  draenei: ['Each day is a blessing.', 'The Light embrace you.', 'Archenon poros.'],
  broken: ['The Light embrace you.', 'We remember.'],
  orc: ['Throm-Ka.', "Lok'tar!", 'Strength and honour.'],
  troll: ["How you doin', mon?", 'Stay away from da voodoo.', 'Relax, mon.'],
  tauren: ['Hail.', 'Walk with the Earth Mother.', 'Peace, friend.'],
  deathless: ['Dark Lady watch over you.', 'What is it?', 'Beware the living.'],
  bloodelf: ["Bal'a dash, malanore.", "Anar'alah belore.", 'The Eternal Sun guides us.'],
  goblin: ['Time is money, friend.', 'What can I do for ya?', 'Yo.'],
};
const EBON = ['Suffer well.', 'What is it, Death Knight?'];
export const greeting = (kind: string, n: number) => { const of = /^folk_ebon_/.test(kind) ? EBON : GREETINGS[kind.split('_')[2]] ?? GREETINGS.human; return of[Math.abs(n) % of.length]; };

/** What a guard says instead. */
const WATCH = ['All quiet so far.', 'Stay out of trouble.', 'Move along.', 'Another long watch.'];
/** Of whoever you've just beaten. */
const SLAIN = ['They say @ is dead.', '@, dead at last!', 'You\'re the one who slew @?', 'I\'ll sleep sounder with @ gone.'];

/** What's on people's minds in each zone and city. */
export const TALK: Record<string, string[]> = {
  plains: ['The Riverpaw gnolls are getting bolder.', "Kobolds again, down in the Fargodeep Mine.", 'Mind the Murlocs by Crystal Lake.'],
  haunted: ['Lock your door after dark.', 'Something howled last night. Close, too.', "Nobody's come back from Raven Hill."],
  westfall: ['The Defias run Moonbrook now.', 'Those Harvest Watchers used to bring in the crop.', 'Dust, gnolls and thieves.'],
  redridge: ['The Blackrock orcs hold Stonewatch Keep.', 'The gnolls have the hills to themselves.', "Good fishing in Lake Everstill, but for the Murlocs."],
  dunmorogh: ['The troggs came up out of Gnomeregan.', 'Wendigos! In my own cellar, near enough.', "There's trolls up at Frostmane Hold."],
  lochmodan: ['Troggs all over Ironband\'s Excavation.', 'Keep an eye on the Stonewrought Dam.', 'Never swim in the loch. Crocolisks.'],
  wetlands: ['The Dragonmaw still hold the gates.', "I haven't been dry in a month.", 'Raptors in the marsh again.'],
  arathi: ['The Syndicate took Northfold Manor.', 'Ogres in Boulderfist Hall, too many to count.', 'The wind never stops up here.'],
  hillsbrad: ['The Syndicate is still in Durnholde Keep.', 'There are yetis in those caves.', 'Naga on the shore at night.'],
  alterac: ['Ogres in the Ruins of Alterac.', 'The Syndicate holds Strahnbrad.', 'Look, Dalaran, behind its magic.'],
  hinterlands: ["The Vilebranch trolls are stirring in Jintha'Alor.", 'Did you hear the drums?', "Don't climb down to the shore alone."],
  silverpine: ['The worgen come out of Shadowfang Keep.', "Don't stop in Pyrewood Village after dark.", 'The Rot Hide gnolls dig up the dead.'],
  tirisfal: ['The Scarlet Crusade shows no mercy.', "The dead won't lie still in Agamand Mills.", 'Those bats grow bigger every year.'],
  plague: ["Andorhal belongs to the Scourge.", "Don't drink the water.", 'The cauldrons are still smoking.'],
  epl: ['The Scourge never sleeps.', 'Stratholme is still burning.', "I've forgotten what a blue sky looks like."],
  badlands: ['Dust in my boots, dust in my supper.', 'Ogres on the road again.', 'Dragons in Lethlor Ravine. Real ones.'],
  searinggorge: ['The Dark Iron dwarves never stop digging.', "It's hot enough to fry an egg on my helm.", "Don't slip into The Cauldron."],
  peaks: ['The Blackrock orcs march again.', 'Black dragons, over the pillar of ash.', 'The ground shook this morning.'],
  swamp: ["Leave the sunken temple alone.", 'Everything here bites.', 'Green dragons, in the mist.'],
  blastedlands: ['Nobody goes near the Dark Portal.', "The demons don't tire. We do.", 'Felguards in the Tainted Scar.'],
  deadwind: ["There's a light on in Karazhan.", 'No birds here. Have you noticed?', "The ogres won't go near the tower either."],
  jungle: ['The Bloodscalp have taken another traveller.', "Something's stirring in Zul'Gurub.", 'Tigers, trolls and pirates. Lovely spot.'],
  teldrassil: ['The Gnarlpine have lost their minds.', 'The spiders in Shadowthread Cave are growing.', 'The great tree is not well.'],
  darkshore: ['The dead walk in Ameth\'Aran.', 'Even the bears are sick.', 'Naga have come up out of the sea.'],
  moonwood: ['Satyrs in the forest again.', 'The furbolgs will not listen any more.', 'Fire Scar Shrine is lost to the demons.'],
  canyons: ['The Venture Co. is felling Windshear Crag.', 'Harpies took the Charred Vale.', 'Watch the ledges for wyverns.'],
  barrens: ['The quilboar raided another caravan.', 'Has anyone seen Mankrik\'s wife?', 'You can walk all day and still be in the Barrens.'],
  durotar: ['Quilboar on the ridge again.', 'The Burning Blade meets in secret.', 'Harpies in the Drygulch Ravine.'],
  mulgore: ['The Venture Co. digs where it should not.', 'The Bristlebacks grow bold.', 'Harpies have fouled the wells.'],
  thousandneedles: ['The Grimtotem push folk off the bluffs.', 'The Galak centaurs took the canyon floor.', "Don't look down."],
  desolace: ['The centaur clans are at war again.', 'Kodo go to the graveyard to die.', 'Demons in the Mannoroc Coven.'],
  forest: ['The Gordunni ogres have the ruins.', 'Yetis! As big as a house.', 'Something hums under the Writhing Deep.'],
  dustwallow: ['Dragons in the Wyrmbog.', "The inn burnt down. Nobody's saying who.", 'Lost a boot to the mud. And a crocolisk.'],
  desert: ['The Southsea pirates want our water.', 'Sand trolls, out by Zul\'Farrak.', "Don't sit down out there. Scorpids."],
  crater: ['If you hear it before you see it, run.', 'The devilsaurs hunt in Terror Run.', "Don't step in the tar."],
  silithus: ['The hives are stirring.', 'Something whispers behind the Scarab Wall.', "Twilight's Hammer, camped in the sand."],
  cove: ['The naga hold the ruins below.', 'Blue dragons, hunting mages.', 'Few come this far along the coast.'],
  felwood: ['The trees here bleed green.', 'The Shadow Council keeps to Jaedenar.', "Don't touch the pools."],
  snow: ['Mind the yetis up at Ice Thistle.', 'The frostsabers hunt at dusk.', "The dead still walk at Lake Kel'Theril."],
  moonglade: ['Tread softly here.', 'The druids still sleep below.', 'Remulos watches over us all.'],
  borean: ["The Scourge keeps coming out of Temple City.", 'The blue dragons have gone mad.', 'I can\'t feel my toes.'],
  howlingfjord: ['Vrykul! Tall as a house.', 'Utgarde Keep has woken up.', 'Listen to that wind.'],
  dragonblight: ['Dragons come here to die.', 'Naxxramas, right over our heads.', 'The dead dug all night.'],
  grizzly: ['The furbolgs of Grizzlemaw are at war.', 'Worgen, up at Bloodmoon Isle.', 'The iron dwarves are digging for something.'],
  zuldrak: ['The trolls are killing their own gods.', 'The Scourge took the lower tiers.', "They'd slay a god for its blood."],
  sholazar: ["Something's always hungry here.", 'The wolvar and the gorlocs never tire of fighting.', 'Warm, for Northrend.'],
  stormpeaks: ['That was thunder. I think.', 'The iron giants are marching to Ulduar.', "Don't look at the frost wyrms."],
  icecrown: ['He watches us from the Citadel.', 'Another gate to take tomorrow.', 'The dead get up again if you leave them.'],
  crystalsong: ['Even the trees are crystal here.', 'The dead still sing in the Forlorn Woods.', 'Look up. A whole city.'],
  wintergrasp: ['The fortress changes hands every week.', 'The elementals fight for nobody.', 'Keep your head down.'],
  hellfire: ['The fel orcs never stop coming.', 'The sky is broken here.', "Don't stand under the citadel."],
  zangarmarsh: ['The naga are draining the marsh.', 'Mushrooms taller than towers.', 'The lakes sink lower every day.'],
  terokkar: ['Do not go near the Bone Wastes.', 'The arakkoa worship something dark.', 'Auchindoun is full of the dead.'],
  nagrand: ['The Boulderfist ogres raid at night.', 'This is how it all looked, once.', 'Nesingwary passed through. Hide the clefthoofs.'],
  bladesedge: ['Gronn. You feel them before you see them.', 'Mind the spikes.', 'Ravens talk here. They lie, too.'],
  netherstorm: ['Another piece of land floated off.', "The manaforges are tearing it all apart.", 'Ethereals. Count your coin twice.'],
  shadowmoon: ['The volcano never rests.', 'Illidan watches from the Black Temple.', 'Fel fire fell on the road last night.'],
  enclave: ['The Scarlet Crusade will break.', 'New Avalon burns.', 'The Lich King watches.'],
  eversong: ['The Wretched grow desperate.', 'Keep well away from the Dead Scar.', 'Always spring, and yet.'],
  ghostlands: ["Dar'Khan's servants still hold Deatholme.", 'The Amani are back in the hills.', 'Nothing grows straight here now.'],
  azuremyst: ['The crystals have changed the beasts.', 'We fell a long way.', 'The Stillpine are good neighbours.'],
  bloodmyst: ['Even the bears have turned red.', 'Blood Elves, in the Vector Coil.', 'Every shard we clear, another glows.'],
};
export const CITY_TALK: Record<City, string[]> = {
  kingsreach: ['They say the Defias were stonemasons once.', 'Fresh bread in the Trade District!', 'The harbour bells kept me up again.', 'The road to Goldshire is safe enough. Mostly.', 'Did you see the gryphons this morning?'],
  ironforge: ['The Great Forge never goes cold.', 'Another round, I say.', "Mind the lava, it's hot.", 'Dark Irons. Never trust one.'],
  darnassus: ['The Temple is quiet tonight.', 'Ten thousand years, and still it changes.', 'Teldrassil whispers in its sleep.'],
  exodar: ['We will mend her yet.', 'The naaru still sing, if you listen.', 'This world has been kind to us.'],
  orgrimar: ['For the Horde!', 'The drums start early here.', 'Zug zug.', 'Who left a kodo in the drag?'],
  thunderbluff: ['The lifts are steady. Do not jump.', 'The wind is from the plains today.', 'The spirits are restless.'],
  undercity: ['Do not fall in the canal. Or do.', 'The apothecaries need volunteers.', 'I almost miss sleeping.'],
  silvermoon: ['The Sunwell will shine again.', 'Is that what they wear abroad?', 'Half the city still lies in ruins.'],
  shattrath: ["The Light of A'dal keeps us.", 'Aldor or Scryer? Best not to ask.', 'More refugees came in last night.'],
  dalaran: ['Mind the edge.', 'Someone turned the innkeeper into a sheep.', 'You get used to the floating.'],
};

/** Something for one of them to say: `n` any number; `slain` whoever you've just beaten, if that's the news. */
export function lineFor(place: { zone: string; city?: City }, guard: boolean, n: number, slain?: string): string {
  if (slain) return SLAIN[n % SLAIN.length].replace('@', slain);
  const of = (place.city && CITY_TALK[place.city]) ?? TALK[place.zone] ?? WATCH;
  return guard && n % 2 ? WATCH[(n >> 1) % WATCH.length] : of[(n >> 1) % of.length];
}
