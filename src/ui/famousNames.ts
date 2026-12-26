// The names a new character is offered: famous Warcraft characters of their own race and class (Steve 2026-12-23), each
// one's race, sex and class checked on warcraft.wiki.gg. One word each, as a character's name is in WoW: the part
// they're best known by (Whitemane, not Sally).
import type { ClassId } from '../engine/loot';
import { bornAs, type RaceId, type Sex } from './races';

/** By race, then class: men for the Warrior and Paladin, women for the rest (`bornAs`, races.ts). `he` and `she` are
 *  the race's other famous names, for a class with few of its own, and for one of the other sex. */
type RaceNames = Partial<Record<ClassId, string>> & Record<Sex, string>;
const FAMOUS: Record<RaceId, RaceNames> = {
  human: {
    dreadknight: "Corvane Aldwyr Mordane Hestric Osmere Radulf Tevrin Galdric Ravenor Brannock Severan Wulfram", // (our own)
    knight: 'Varian Genn Lothar Danath Darius Llane Garek Halford Keeshan Galen Aliden Korfax Jonathan Falrevere Tobias Herod Marcus Mardigan Falconcrest Barean',
    paladin: 'Uther Arthas Turalyon Tirion Bolvar Alexandros Darion Mograine Renault Taelan Gavinrad Saidan Tyrosus Gryan Maximillian Travard Grayson Eligor Leeroy Jorad Bridenbrad Zeliek',
    mage: "Jaina Aegwynn Modera Jandice Corla Callisto Angela Loania Celindra Hagatha Endora Noriko Kath'leen Balinda Ashe Elandra Myriam Surena",
    rogue: 'Vanessa Tess Amber Pathonia Loren Fern Jessi Beve Calia Irieth Callie Morgaine Avelina Yana Yvonia Kia',
    priest: 'Whitemane Calia Paletress Natalie Laurena Azil Mariella Ysida Lazaril Fairbell Gerstahn Mereldar Demetria Almyra Brienna Evniki',
    warlock: 'Darbel Tess Selendre Violetta Redia Sulan Iven Laera Lorraine Amie Isabella Lucretia Mia',
    he: 'Anduin Khadgar Medivh Nathanos Mathias Rhonin Antonidas Terenas Flynn Benedictus',
    she: 'Jaina Aegwynn Whitemane Calia Vanessa Tess Taelia Lorna Mia Katherine Brigitte Faerlina Marran Taretha Lucille Jandice',
  },
  dwarf: {
    dreadknight: "Durgrim Kaldrek Brokmar Hargrund Skorvald Thrumli Bolrik Grimvek Ostrund Varnok Halgrom", // (our own)
    knight: "Magni Muradin Kurdran Thaelin Fargo Vanndar Angerforge Theldren Khardros Madoran Duggan Yorg Grumbol Grondel Stoutbeard Stonehearth",
    paladin: "Gidwin Orik Korth'azz Dalfors Brandur Baenan Koruth Azar Bromos Magnus Fraweth Beldruk Hereward Tunadil",
    archer: 'Yorla Noreen Cannary Briona Catherine',
    rogue: 'Hulda Lana Brula',
    priest: 'Moira Betild Jessi Imme Ingrid Honora',
    shaman: 'Mylra Yrsa Raedra Dalga Grenhild Ailsa Dordra Ebba Gwinolen Roshene Fern',
    he: 'Brann Falstad Hemet Dagran Belgrum Gavan Keegan Carrick',
    she: 'Moira Mylra Modgud Laida Braggi Tabby Hilda Tiza Fanny Fenella Kristen Hegrid Aerin Coira Thelsia Grenda Elisa Aedh Khara Lestia',
  },
  nightelf: {
    dreadknight: "Vaelorn Thessarin Caladrel Morvaine Ilthoras Senvaris Aedrion Naevoric Orlathil Duskaran Velisar", // (our own)
    knight: "Jarod Tortheldrin Mar'alith Valstann Benjari Randolph Lylandor Arminon Lelior Marius Endolar Lonadin Halsteth Yumanis",
    archer: "Shandris Tyrande Emmarel Lyalia Raene Alyssia Asha Kathrena Illyanna Alandien Namuria Kariel Glayvianna Jaelyne Ariana Isari Denalea Sandrya",
    rogue: 'Lynore Lonika Kyrai Mia Cyn Caelvana Zelena Elia Elariel Nihil Kippa',
    priest: 'Tyrande Maiev Velinde Delas Lasara Astarii Dejahna Shalasyr Daleera Norana Anara Natalia Alathea Jandria Haidene Laurna Alinya Kaylessa Gracina',
    druid: 'Thisalee Elerethe Rayne Elise Koroleth Alana Vassandra Leyara Sylendra Arthorn Lyessa Koda Thayreen Lintharel Teshara Arathandris Becanna Leona Amurra',
    he: "Malfurion Illidan Broll Fandral Altruis Naralex Mordent Lysander Kur'talos Mathrengyl",
    she: "Tyrande Maiev Shandris Azshara Vashj Thisalee Delaryn Sira Cordana Arko'narin Marin Velinde Mirana Drelanim Shalis",
  },
  gnome: {
    dreadknight: "Grimble Cogsworn Fizmort Nixwick Dreadle Tockley Mizzgrave Bolbin Quillory Snicket Wizzen", // (our own)
    knight: 'Linken Tread Miles Greywand Sprocket Ahbramis',
    mage: "Breanni Kinndy Lalla Turi Katy Tipsi Bloodrose Indus Cleary Weinhaus Scuttle Gimlet Raena Tari Midge Scrapsy M'ila Moni Rumi",
    rogue: 'Kelsey Moxie Trini Yili Linzi Bixie Kymba Annywn Lottie Syndee',
    warlock: 'Wren Serissa Tavi Rykki Kayt',
    he: 'Gelbin Mekkatorque Millhouse Overspark Weavil Jepetto Oglethorpe Bizmo Noozle Windle Herk Pip',
    she: 'Kelsey Sapphronetta Addie Breanni Gila Moxie Fizzi Mittzi Kinndy Meridelle Linzy Emi Serena Rosey Trixy Tink Belbi',
  },
  deathless: {
    dreadknight: "Mortrand Cadavane Harrowick Sallow Gravenor Edrik Pallick Wendrel Tombry Osric Vellmar", // (our own)
    knight: 'Leonid Derek Galen Garek Landen Marcus Valimar Darnell Barnabas Malor Molina Jerias Austil Walsh',
    mage: 'Mertle Ginselle Lyandra Aurora Stasia Vicky Volida Isabella Lux Larah Candice',
    rogue: 'Lilian Kiryn Eliza Rane Angela Ella Vera',
    priest: 'Calia Aelthalyste Dejahna Ulna Vivienne Sorrow Arienne Claressa Elinor Phaedra Priscilla Hayli',
    warlock: 'Jubeka Gina Angela Selenora Anastasia Maressa Natalie Simone Venya',
    he: 'Nathanos Faol Putricide Koltira Varimathras Faranell Meryl Godfrey Belmont Putress Helcular Alexi',
    she: 'Sylvanas Lilian Calia Anya Velonara Delaryn Sira Jubeka Vellcinda Selina Kiryn Amalia Lyana Alina Clea Minerva',
  },
  orc: {
    dreadknight: "Gorvash Drakmar Krugath Morzug Thragul Urdakh Vorgrim Skarnok Zugrath Harkul Brogmar", // (our own)
    knight: "Grommash Thrall Saurfang Doomhammer Orgrim Eitrigg Nazgrim Durotan Rehgar Nazgrel Kargath Dal'rend Ariok Lantresor Mankrik Blackhand Kilrogg Orkus Nekros Gorn",
    archer: "Shokia Tovra Nakeeta Suhrakka Bal'ra Rumelda Karga Mania",
    rogue: "Garona Draka Ka'la Kintara Masha Grelwaz Qwilla",
    warlock: "Sevine Marez Mordak Durag Al'arr Neth'raza Mirkat Arga",
    shaman: "Kaz Shagara Jedoga Shuja Sadana Sergra Narvra Kettara Mahka Terga Gorma Murgha Gar'lua Zulga Artesh Mallia Narali Felora",
    he: "Gul'dan Drek'Thar Ner'zhul Zuluhed",
    she: 'Draka Garona Zaela Zakgra Hagara Gorgonna Thura Usha Gryshka Olgra Breka Moraka Azuka Griselda',
  },
  troll: {
    dreadknight: "Zekkaro Mojindo Tazumba Raj'koro Jinzari Vokandu Kez'tan Uzambi Hakando Zul'maro Taroka", // (our own)
    knight: "Zul'jin Volrath Zungam Ukorz Uru'zin Jintha Thresh'jin Ana'thek Nimar Kutube'sa Sandarr Ruuzlu Jo'zolo Heb'Jin",
    archer: "Ruj'kah Mutumba Vosh'gajin Zathra Patlaa Zan'ji Ortezza Sian'dur",
    mage: "Zen'tabra Xantili Tzadah Bo'ja Phloem Kulratha Juwanamana Ojin'ba Barafu Mijala Pakina Jakunda",
    rogue: "Maz'dinah Zaelatha",
    priest: "Talanji Arlokk Mar'li Jeklik Kilnara Qiaga Shai Tunari Juvess Hai'watna Parata Udum'bra Baj'ura",
    shaman: "Zen'tabra Norsala Tzadah Nekali Sheya Vanatha Gez'li Cona Raitea Fazerra",
    he: "Vol'jin Rokhan Sen'jin Rastakhan Zalazane Jin'do Zekhan Gadrin Griftah Mandokir",
    she: "Talanji Zul'jarra Arlokk Jeklik Mar'li Zen'tabra Loti Rakera Bwemba Kaja Tai'tasi Rata Khal'ak Zarama Lilaju Yamuna",
  },
  tauren: {
    dreadknight: "Ashhorn Tornak Mahuto Greyhoof Takoda Bonemane Harukko Nahkeem Wohali Stonebrow Kuruk", // (our own)
    knight: 'Cairne Baine Gamon Trag Ironhoof Tagar Rau Grundig Arnak Kanati Narrhok Tuho Ahmo Gauros Hellak Karn',
    archer: 'Senani Tundra Fawne',
    druid: 'Choluna Matoclaw Bashana Hunaka Maybess Nita Crenna Cadi Muyani Mara Celadine Harene Adrine Winnoa Namida Tamila',
    shaman: 'Magatha Lakota Leza Thurloga Tulra Kova Torra Ravenfeather Islen Cloudtamer Lenka Tara Yona Tawn Moanah',
    he: 'Hamuul Muln Huln Tahu Jorn Turak Perith Motega',
    she: 'Magatha Aponi Choluna Pawani Matoclaw Bashana Lakota Nala Isashi Leza Traeya Wunna Nawa Koya Nalya Shela Faala',
  },
  draenei: {
    knight: 'Behomat Kazi Ahonan Maraad Kore Hatuun Boros Romnar Akuun Menelaous Orelis Larohir',
    archer: 'Keilnei Vord Killac Deremiis Acteon Huntsa',
    mage: 'Edirah Valaatu Bati Harnan Semid',
    priest: "Ishanah Izmir Fallat Caedmos Zalduun Alathea Isel Viluaa Chellan Hama",
    paladin: 'Baatun Jol Kavaan Aurelon Maraad Nemuraan Othaar Hataaru Boros Adyen Nimaasus',
    shaman: 'Sulaa Hobahken Gurrag Tuluun Firmanvaar Vaaki Haferet Moala',
    dreadknight: "Khalaar Oruvan Saadros Mehnuun Dravaan Tolmarus Ezenaar Vorhaan Kelduros Ashuun Naruvos", // (our own)
    he: 'Velen Maraad Nobundo Hatuun Maladaar Restalaan Arechron Vindaar Durzion Phadalus',
    she: 'Yrel Ishanah Naielle Iridi Duna Isel Hama Emony Miall Akida Jihi Haferet Kylanda Loraala Esonea Memri Furgu Chellan',
  },
  bloodelf: {
    archer: 'Sallina Zandine Tana Oninath Vereesa Alleria Cymre Keyanomir',
    mage: "Zaedana Inethven Quithas Narinth Julia Lynnore Antheol Aesadonna Dawngrasp Isolde",
    rogue: 'Valeera Kariel Zelanis Elara Nerisen Addisyn Aleyah',
    priest: 'Arena Belestra Aldrae Lotheolan Ponaris Liadrin Kaerie',
    warlock: "Alamma Talionia Zanien Aleyda Voren'thal Kassandra",
    paladin: "Jesthenis Osselan Ithelis Bachi Vranesh Argaron Haeleth Solanar Drazial Astalor Adrenn Rommath",
    dreadknight: "Caelthis Sorandiel Vaelissar Terendis Ildranas Morvaeth Saranthil Quelorin Aerendas Theradiel Lysanthor", // (our own)
    he: "Lor'themar Halduron Rommath Kael'thas Aethas Astalor Koltira Drazial Dar'khan Anasterian",
    she: 'Liadrin Valeera Alleria Sylvanas Vereesa Lynnore Addisyn Aleyah Claemora Farisa Jazmin Kaerie Kassandra Katsin Lynessa Alundra Tyri Kyria Tarae',
  },
};

/** A class with fewer famous names of its own than this shares its race's others. */
export const ENOUGH = 10;
const split = (s = '') => s.split(' ').filter(Boolean);
/** The names for a race, class and sex: its own, and its race's others to fall back on (none where it has enough). A class's own names are
 *  all of the one sex: the other's are all its race has, of any class (but the Death Knight's, which are made up for them). */
export const famousNames = (cls: ClassId, race: RaceId, sex: Sex = bornAs(cls)): { own: string[]; rest: string[] } => {
  if (sex !== bornAs(cls)) {
    const others = (Object.keys(FAMOUS[race]) as (ClassId | Sex)[]).filter(k => k === sex || k !== 'he' && k !== 'she' && k !== 'dreadknight' && bornAs(k) === sex);
    return { own: [...new Set(others.flatMap(k => split(FAMOUS[race][k])))], rest: [] };
  }
  const own = split(FAMOUS[race][cls]);
  return { own, rest: own.length >= ENOUGH ? [] : split(FAMOUS[race][sex]).filter(n => !own.includes(n)) };
};
/** A random name for a new character, a famous one of their race and class (not `not`, the one just shown). Where the
 *  class has few, half the time its race's others. */
export const randomName = (cls: ClassId, race: RaceId, sex: Sex = bornAs(cls), not = '') => {
  const { own, rest } = famousNames(cls, race, sex), mine = own.filter(n => n !== not), others = rest.filter(n => n !== not);
  const l = mine.length && (!others.length || Math.random() < 0.5) ? mine : others;
  return l[Math.floor(Math.random() * l.length)];
};
