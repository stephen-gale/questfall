import type { EnemyType } from './tuning';
import type { GuardianMove } from './guardians';

/** The rare elites' own forms: a camp's rare (RARE in tuning.ts, `rareFor` in sim.ts) of one of these kinds isn't its kind
 *  drawn bigger but its family's matriarch, elder or giant: a body of its own (scripts/blender/rares.py), a name of its own
 *  and a signature move or two between its blows, as the zones' guardians have. Kinds with no form are drawn as they are. */
export interface RareForm { of: EnemyType[]; names: string[]; moves: GuardianMove[] }

export const RARE_FORMS = {
  // The old giant crocolisk (the Barrens' Deadmire): ivory, the spears of those who tried still in its back.
  rarecrocolisk: { of: ['crocolisk'], names: ['Old Spearback', 'Gravewater', 'Palejaw'], moves: [
    { kind: 'charge', name: 'Lunge', look: 'water', every: 14, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Tail Sweep', look: 'earth', every: 11, time: 1.4, radius: 4, hit: 1.4 }] },
  // The basilisks' matriarch (Crystal Spine, Rockhide): plum hide under a forest of violet crystal.
  rarebasilisk: { of: ['basilisk'], names: ['Mother Shardspine', 'Gloomgaze', 'Violetta the Unblinking'], moves: [
    { kind: 'nova', name: 'Crystal Burst', look: 'storm', every: 11, time: 1.5, radius: 4.5, hit: 1.4 }] },
  // The king crab (King Crawler, Emperor Crab): bottle green, one huge claw, barnacles and coral.
  rarecrab: { of: ['crab'], names: ['The Reef King', 'Barnaclaw', 'Old Pinch'], moves: [
    { kind: 'nova', name: 'Crushing Claw', look: 'water', every: 11, time: 1.4, radius: 4, hit: 1.5 }] },
  // The ironback (Ironback, Cranky Benj): ash white, slabs of stone towering off its shell.
  rareturtle: { of: ['turtle'], names: ['Slabshell', 'Grandfather Tide', 'Cragback'], moves: [
    { kind: 'heal', name: 'Withdraw', look: 'water', every: 24, time: 3, below: 0.5, share: 0.08 },
    { kind: 'nova', name: 'Shell Slam', look: 'earth', every: 12, time: 1.5, radius: 4, hit: 1.4 }] },
  // The brood mother (Mother Fang, the matriarchs): black and bone, her back hung with eggs, which hatch.
  rarespider: { of: ['spiderlurker'], names: ['Mother Skitter', 'The Egg-Bearer', 'Broodmother Nyx'], moves: [
    { kind: 'call', name: 'Hatch', look: 'venom', at: [0.65, 0.3], type: 'spiderlurker', n: 2 },
    { kind: 'bolt', name: 'Venom Spit', look: 'venom', every: 10, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 }] },
  // The raptors' matriarch (Razormaw, Goreclaw): amber, in a war bonnet of feathers.
  rareraptor: { of: ['raptor', 'velociraptor'], names: ['Mother Plumecrest', 'Redbonnet', 'Quillscream'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Shrill Cry', look: 'blood', below: 0.35, hit: 1.25 }] },
  // The thunderer (Groddoc, King Mukla): fire orange, black-maned, his shackles broken.
  raregorilla: { of: ['gorilla', 'silverback'], names: ['Chainbreaker', 'Old Emberback', 'Thunderfist'], moves: [
    { kind: 'nova', name: 'Thunderclap', look: 'storm', every: 11, time: 1.4, radius: 4.5, hit: 1.4 },
    { kind: 'enrage', name: 'Chest Pounding', look: 'blood', below: 0.35, hit: 1.25 }] },
  // The yetis' patriarch (Ice Thistle, Mezzir): grey with age, ram's horns, ice down his back.
  rareyeti: { of: ['yeti'], names: ['Grandfather Rime', 'Ramhorn', 'Hoarbeard'], moves: [
    { kind: 'charge', name: 'Horn Rush', look: 'frost', every: 13, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Icefall', look: 'frost', every: 12, time: 1.6, radius: 4.5, hit: 1.4 }] },
  // The dire hyena: wine red, a wall of quills, tusks and gold rings.
  rarehyena: { of: ['hyena'], names: ['Mother Cackle', 'Goldring', 'Quillmane'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'blood', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'enrage', name: 'Cackling Frenzy', look: 'blood', below: 0.4, hit: 1.3 }] },
  // Blackshell the Impenetrable: obsidian and bone, two tails.
  rarescorpid: { of: ['scorpid'], names: ['Twinsting', 'Obsidian Nettle', 'The Glass Reaver'], moves: [
    { kind: 'bolt', name: 'Burning Venom', look: 'fire', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Twin Sting', look: 'venom', every: 12, time: 1.4, radius: 4, hit: 1.4 }] },
  // The gargantuan ooze: violet, full of the bones and gear of what it has swallowed.
  rareooze: { of: ['ooze', 'tarooze', 'jadeooze'], names: ['The Glutton', 'Swallowall', 'Old Digest'], moves: [
    { kind: 'nova', name: 'Engulf', look: 'venom', every: 11, time: 1.6, radius: 4.5, hit: 1.4 },
    { kind: 'heal', name: 'Digest', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  // The elder thunder lizard (Owatanka, Thunderstomp): storm-black, tall crystals yellow as lightning.
  rarethunderlizard: { of: ['thunderlizard'], names: ['Skysplitter', 'Old Stormcrown', 'Boltspine'], moves: [
    { kind: 'bolt', name: 'Lightning Bolt', look: 'storm', every: 9, time: 1.8, hit: 1.2, shot: 'lightning', speed: 16 },
    { kind: 'nova', name: 'Thunderstomp', look: 'storm', every: 13, time: 1.5, radius: 5, hit: 1.4 }] },
  // The white wolf (Lupos, Death Howl): frost blue, a mane of ice.
  rarewolf: { of: ['wolf', 'canyonwolf', 'silvermane'], names: ['Winterhowl', 'Old Whitefang', 'The Pale Hunter'], moves: [
    { kind: 'charge', name: 'Pounce', look: 'frost', every: 12, time: 0.7, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Freezing Howl', look: 'frost', every: 13, time: 1.6, radius: 4.5, hit: 1.4 }] },
  // The great boar (Bellygrub, Agathelos): rust and gold, four tusks.
  rareboar: { of: ['boar'], names: ['Fourtusk', 'Lord Truffle', 'Goldsnout'], moves: [
    { kind: 'charge', name: 'Goring Rush', look: 'earth', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'enrage', name: 'Seeing Red', look: 'blood', below: 0.35, hit: 1.25 }] },
  // Old Grizzlegut: moss-black, the wood growing on him.
  rarebear: { of: ['bear'], names: ['Old Mossback', 'Toadstool', 'Grandmother Bramble'], moves: [
    { kind: 'nova', name: 'Ground Slam', look: 'earth', every: 12, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'heal', name: 'Regrowth', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  // The white lion (Echeyakee, Sian-Rotam): a black mane, sabre teeth.
  rarelion: { of: ['lion', 'lioness'], names: ['Snowmane', 'Sabrejaw', 'The White Mist'], moves: [
    { kind: 'charge', name: 'Leap', look: 'blood', every: 11, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Mighty Roar', look: 'storm', every: 14, time: 1.5, radius: 4.5, hit: 1.3 }] },
  // Vultros: storm blue, crested, streaming plumes behind.
  rarevulture: { of: ['vulture', 'roc'], names: ['Stormplume', 'Cloudshadow', 'Azure Talon'], moves: [
    { kind: 'charge', name: 'Swoop', look: 'storm', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Wing Buffet', look: 'storm', every: 13, time: 1.4, radius: 4.5, hit: 1.3 }] },
  // Old Murk-Eye: pale violet, one eye blind, a crown of shell and coral.
  raremurloc: { of: ['murloc'], names: ['King Glubgurgle', 'Old Milk-Eye', 'Mrrgl the Crowned'], moves: [
    { kind: 'call', name: 'Aaaaaughibbrgubugbugrguburgle!', look: 'water', at: [0.5], type: 'murloc', n: 2 },
    { kind: 'nova', name: 'Tidal Sweep', look: 'water', every: 11, time: 1.4, radius: 4.2, hit: 1.4 }] },
  // Narg the Taskmaster: ash grey, a rack of candles on his back.
  rarekobold: { of: ['kobold'], names: ['Boss Tallowback', 'Ninewicks', 'Overseer Snub'], moves: [
    { kind: 'nova', name: 'Hot Wax', look: 'fire', every: 11, time: 1.5, radius: 4, hit: 1.4 },
    { kind: 'call', name: 'Get back to work!', look: 'fire', at: [0.5], type: 'kobold', n: 2 }] },
  // Boss Galgosh: slate violet, pale crystal bursting from his back, a boulder on a pole.
  raretrogg: { of: ['trogg'], names: ['Boss Grumgosh', 'Crystalgut', 'Ogmosh the Deep'], moves: [
    { kind: 'nova', name: 'Boulder Slam', look: 'earth', every: 10, time: 1.6, radius: 4.2, hit: 1.6 }] },
  // A plague carrier, his own headstone on his back.
  rarezombie: { of: ['zombie'], names: ['Here Lies Tom', 'Digger Mortlock', 'The Unburied'], moves: [
    { kind: 'nova', name: 'Bursting Boils', look: 'venom', every: 11, time: 1.6, radius: 4.2, hit: 1.4 },
    { kind: 'heal', name: 'Rise Again', look: 'venom', every: 25, time: 3, below: 0.4, share: 0.1 }] },
  // The Skeletal Warlord: blood-red bones in gilded plate.
  rareskeleton: { of: ['minion'], names: ['Warlord Redbone', 'Captain Marrow', 'The Crimson Oath'], moves: [
    { kind: 'charge', name: 'Death March', look: 'blood', every: 13, time: 0.9, from: 5, hit: 1.1 },
    { kind: 'nova', name: 'Reaping Arc', look: 'blood', every: 11, time: 1.4, radius: 4, hit: 1.5 }] },
  // A queen among banshees: wine dark, crowned with thorns.
  rarebanshee: { of: ['banshee'], names: ['The Thorn Queen', 'Lady Mourncrown', 'Isolde the Bereft'], moves: [
    { kind: 'bolt', name: 'Heartache', look: 'frost', every: 9, time: 1.7, hit: 1.2, shot: 'shadow', speed: 12 },
    { kind: 'nova', name: 'Wail of the Queen', look: 'frost', every: 13, time: 1.6, radius: 4.8, hit: 1.4 }] },
  // The mossy giants of stone (Primordial Behemoth, Baron Kazum): pale rock under turf, green crystal.
  rareelemental: { of: ['rockelemental'], names: ['The Green Hill', 'Mosscrown', 'Old Bedrock'], moves: [
    { kind: 'nova', name: 'Earthquake', look: 'earth', every: 12, time: 1.7, radius: 5, hit: 1.5 },
    { kind: 'heal', name: 'Take Root', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  // A prince of satyrs (Prince Raze, Lord Melenas): bone white, magenta-furred, a rack of ringed horns.
  raresatyr: { of: ['satyr', 'satyrrogue'], names: ['Prince Mirthless', 'Lord Velvethorn', 'The Laughing Prince'], moves: [
    { kind: 'bolt', name: 'Fel Fire', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'fireball', speed: 12 },
    { kind: 'nova', name: 'Cruel Revels', look: 'venom', every: 13, time: 1.5, radius: 4.5, hit: 1.4 }] },
  // The chieftains (Bloodmaw, Murgut, High Chief Winterfall): blue-black, a war bonnet, carved poles on his back.
  rarefurbolg: { of: ['furbolg'], names: ['Chief Thunderpaw', 'High Chief Tallpole', 'Old Honeyjaw'], moves: [
    { kind: 'nova', name: 'War Stomp', look: 'earth', every: 11, time: 1.5, radius: 4.5, hit: 1.4 },
    { kind: 'call', name: 'To me, my tribe!', look: 'earth', at: [0.5], type: 'furbolg', n: 2 }] },
  // The sea lords (Sakrasis, Shalzaru, Prince Nazjak): sea blue under violet plate, a golden trident.
  rarenaga: { of: ['naga'], names: ['Lord Sharaz', 'Prince Undertow', 'Vashkar the Drowner'], moves: [
    { kind: 'bolt', name: 'Forked Lightning', look: 'storm', every: 9, time: 1.7, hit: 1.2, shot: 'lightning', speed: 15 },
    { kind: 'nova', name: 'Riptide', look: 'water', every: 12, time: 1.5, radius: 4.8, hit: 1.4 }] },
  // The matriarchs (Serena Bloodfeather, Sister Riven): ivory barred with black, a crown of bone, skulls at her neck.
  rareharpy: { of: ['harpy'], names: ['Matriarch Palewing', 'Sister Shrike', 'Sorrowfeather'], moves: [
    { kind: 'charge', name: 'Swoop', look: 'blood', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Sisters!', look: 'storm', at: [0.55], type: 'harpy', n: 2 }] },
  // The Ghoul Berserker: violet-grey, a wild black mane, iron driven into his back.
  rareghoul: { of: ['ghoul'], names: ['Gorecrow', 'The Shackled Hunger', 'Ripjaw the Unfed'], moves: [
    { kind: 'charge', name: 'Frenzied Leap', look: 'blood', every: 11, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Ravenous', look: 'blood', below: 0.4, hit: 1.3 }] },
  // The clan lords (Boulderfist Lord, Gorlash): storm blue, crowned, a belt of skulls.
  rareogre: { of: ['ogre'], names: ['Lord Bonegut', 'Overlord Mugg', 'Big Chief Thud'], moves: [
    { kind: 'nova', name: 'Mighty Smash', look: 'earth', every: 11, time: 1.7, radius: 4.8, hit: 1.6 },
    { kind: 'enrage', name: 'Me Mad Now', look: 'blood', below: 0.35, hit: 1.25 }] },
  // The packlords: blood-rust, a black spined mane, bone plates, a broken chain.
  rareworg: { of: ['worg'], names: ['Packlord Redmaw', 'Chainfang', 'Old Bonecollar'], moves: [
    { kind: 'charge', name: 'Savage Pounce', look: 'blood', every: 11, time: 0.7, from: 5, hit: 1.2 },
    { kind: 'call', name: 'Howl of the Pack', look: 'blood', at: [0.5], type: 'worg', n: 2 }] },
  // An old hunter of mages: night blue, fel crystal through its back, four feelers.
  rarefelhound: { of: ['felhound'], names: ['Magebane', 'Runegorger', 'The Fourfold Hunger'], moves: [
    { kind: 'heal', name: 'Devour Magic', look: 'venom', every: 24, time: 3, below: 0.6, share: 0.08 },
    { kind: 'nova', name: 'Fel Eruption', look: 'venom', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  // The clutch mothers (Zavas, Lapress): hornet yellow, tall blades, eggs behind, which hatch.
  raresilithid: { of: ['silithid', 'silithidreaver'], names: ['Clutchmother Zizzik', 'The Gilded Hive', 'Queen Amberchitin'], moves: [
    { kind: 'call', name: 'Hatch', look: 'venom', at: [0.65, 0.3], type: 'silithid', n: 2 },
    { kind: 'bolt', name: 'Acid Spit', look: 'venom', every: 10, time: 1.8, hit: 1.2, shot: 'hex', speed: 11 }] },
  // The Ancient Protector: in full blossom, silver-barked, an ivy beard.
  raretreant: { of: ['treant'], names: ['Grandfather Blossom', 'The Blooming Elder', 'Evernight'], moves: [
    { kind: 'nova', name: 'Uproot', look: 'earth', every: 12, time: 1.6, radius: 4.8, hit: 1.4 },
    { kind: 'heal', name: 'New Leaf', look: 'venom', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  // Supervisor Fizsprocket: goggles alight, a boiler and two rockets on his back.
  raregoblin: { of: ['goblin'], names: ['Supervisor Boomsprocket', 'Rocketback Rix', 'Foreman Kaboom'], moves: [
    { kind: 'charge', name: 'Rocket Boost', look: 'fire', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Overpressure', look: 'fire', every: 13, time: 1.7, radius: 4.5, hit: 1.5 }] },
  // The khans (Hratha, Dez'hepah, Hezrul Bloodmark): a pale horse, a horned helm, banners at his back.
  rarecentaur: { of: ['centaur', 'centaurbrute'], names: ['Khan Palehoof', 'Khan of the Two Banners', 'Warlord Gharrak'], moves: [
    { kind: 'charge', name: 'Trample', look: 'earth', every: 11, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Great Cleave', look: 'blood', every: 12, time: 1.4, radius: 4.5, hit: 1.4 }] },
  // The alphas (Redridge, Woodpaw): ash grey under black iron, a blood-red mane.
  raregnoll: { of: ['gnoll', 'gnollbrute'], names: ['Alpha Redscruff', 'Jawcracker', 'Big Yellowtooth'], moves: [
    { kind: 'nova', name: 'Rending Sweep', look: 'blood', every: 11, time: 1.4, radius: 4.2, hit: 1.4 },
    { kind: 'call', name: 'Pack, to me!', look: 'blood', at: [0.5], type: 'gnoll', n: 2 }] },
  // The battleguards (Razorfen, Razormane): soot black in gilded plate, a standard over his quills.
  rarequilboar: { of: ['quilboar'], names: ['Bannerback Grunk', 'Captain Thorntusk', 'Old Goldhide'], moves: [
    { kind: 'charge', name: 'Tusk Rush', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Bursting Quills', look: 'blood', every: 12, time: 1.5, radius: 4.5, hit: 1.4 }] },
  // The warlords (Blackhand Elite, Bloodaxe Warmonger): ash-skinned, black plate edged in ember, a horned helm.
  rareorc: { of: ['orc'], names: ['Warlord Cinderjaw', 'Overlord Karnok', 'Emberhelm'], moves: [
    { kind: 'charge', name: 'Warpath', look: 'fire', every: 12, time: 0.9, from: 5, hit: 1.2 },
    { kind: 'nova', name: 'Ember Cleave', look: 'fire', every: 11, time: 1.4, radius: 4.2, hit: 1.5 }] },
  // The berserkers (Gurubashi, Skullsplitter): plum-dark, a tall white crest, a tiki mask on his back.
  raretroll: { of: ['troll', 'trollaxe', 'foresttroll', 'foresttrollaxe', 'sandtroll'], names: ['Zanzul the Masked', 'Jinrakka', 'Whitecrest Zulbo'], moves: [
    { kind: 'charge', name: 'Berserker Leap', look: 'blood', every: 11, time: 0.8, from: 5, hit: 1.2 },
    { kind: 'enrage', name: 'Berserk', look: 'blood', below: 0.4, hit: 1.3 }] },
  // The giants of the flesh works (Gordo, Knucklerot): drowned blue, stapled with iron, hooks left in his back.
  rareabomination: { of: ['abomination', 'abomspewer'], names: ['Uncle Hooks', 'The Leftovers', 'Big Bluebelly'], moves: [
    { kind: 'nova', name: 'Bile Burst', look: 'venom', every: 11, time: 1.6, radius: 4.8, hit: 1.4 },
    { kind: 'enrage', name: 'Play Rough', look: 'blood', below: 0.35, hit: 1.25 }] },
  // The Nerubian Overseer: jet and gold, a frill of blades, bound skulls on its back.
  rarecryptfiend: { of: ['cryptfiend'], names: ['Overseer Azjolek', 'The Skull-Weaver', 'Goldmandible'], moves: [
    { kind: 'bolt', name: 'Crypt Venom', look: 'venom', every: 9, time: 1.7, hit: 1.2, shot: 'hex', speed: 12 },
    { kind: 'nova', name: 'Locust Swarm', look: 'blood', every: 13, time: 1.6, radius: 4.8, hit: 1.4 }] },
  // The statues that wake (Effritus, Gish the Unmoving): white stone, mossed and cracked with cold light.
  raregargoyle: { of: ['gargoyle'], names: ['Stillwatch', 'Mosswing the Patient', 'Old Rainspout'], moves: [
    { kind: 'heal', name: 'Stone Slumber', look: 'earth', every: 24, time: 3, below: 0.5, share: 0.1 },
    { kind: 'charge', name: 'Falling Statue', look: 'earth', every: 12, time: 0.9, from: 5, hit: 1.3 }] },
  // The prototypes (XT:9): pale steel and hazard yellow, three stacks, a second saw.
  rareshredder: { of: ['shredder'], names: ['ZT:7', 'Prototype Bitey', 'The Lumbermaster 3000'], moves: [
    { kind: 'charge', name: 'Full Throttle', look: 'fire', every: 12, time: 0.9, from: 5, hit: 1.3 },
    { kind: 'nova', name: 'Twin Saws', look: 'storm', every: 11, time: 1.4, radius: 4.5, hit: 1.5 }] },
  // The dukes of the deep (Hydraxis, Aquementas): midnight blue, crowned in coral.
  rarewaterelemental: { of: ['waterelemental'], names: ['Duke Fathom', 'The Coral Regent', 'Lady Brinewake'], moves: [
    { kind: 'bolt', name: 'Pressure Jet', look: 'water', every: 9, time: 1.7, hit: 1.2, shot: 'waterbolt', speed: 13 },
    { kind: 'nova', name: 'Undertow', look: 'water', every: 12, time: 1.6, radius: 4.8, hit: 1.4 }] },
  // The clawlords (Kril'mandar, Terrorclaw): plum-black shell, ember horns, one great claw.
  raremakrura: { of: ['makrura', 'makrurabrute'], names: ['Clawlord Snipperax', 'Barnabrood', 'The Purple Pinch'], moves: [
    { kind: 'nova', name: 'Shearing Claw', look: 'water', every: 11, time: 1.4, radius: 4.2, hit: 1.5 },
    { kind: 'heal', name: 'Harden Shell', look: 'water', every: 25, time: 3, below: 0.5, share: 0.08 }] },
  // Pusillin: leaf-green, a crown too big for him, a stolen spellbook on his back.
  rareimp: { of: ['imp'], names: ['Pilferin', 'King Nibs', 'Snickerwick'], moves: [
    { kind: 'bolt', name: 'Stolen Spell', look: 'storm', every: 7, time: 1.6, hit: 1.2, shot: 'fireball', speed: 14 },
    { kind: 'call', name: 'Friends!', look: 'fire', at: [0.6, 0.3], type: 'imp', n: 2 }] },
  // Lunaclaw: white and midnight blue, the moon hung between silver antlers.
  raremoonkin: { of: ['moonkin'], names: ['Moonhorn', 'Hootsworth the Wise', 'Silverbough'], moves: [
    { kind: 'bolt', name: 'Moonfire', look: 'frost', every: 9, time: 1.7, hit: 1.2, shot: 'moonfire', speed: 14 },
    { kind: 'nova', name: 'Falling Stars', look: 'storm', every: 13, time: 1.7, radius: 5, hit: 1.4 }] },
} satisfies Record<string, RareForm>;
export type RareId = keyof typeof RARE_FORMS;
export const RARE_IDS = Object.keys(RARE_FORMS) as RareId[];

const FORM = new Map<EnemyType, RareId>(RARE_IDS.flatMap(id => (RARE_FORMS[id] as RareForm).of.map(t => [t, id] as [EnemyType, RareId])));
/** The form a rare elite of this kind takes, if it has one. */
export const rareForm = (t: EnemyType): RareId | undefined => FORM.get(t);
/** What a rare elite of this kind may be called (`names`: what any other is). */
export const rareNames = (t: EnemyType, names: string[]): string[] => { const f = FORM.get(t); return f ? RARE_FORMS[f].names : names; };
