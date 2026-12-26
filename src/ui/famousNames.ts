// The names a new character is offered: famous Warcraft characters of their own race, class and sex (Steve 2026-12-23; every name
// held to its class, 2026-12-26, after a Human Rogue was offered Arthas, Tirion and Uther), each one's three checked on
// warcraft.wiki.gg. One word each, as a character's name is in WoW: the part they're best known by (Whitemane, not Sally).
import type { ClassId } from '../engine/loot';
import { bornAs, type RaceId, type Sex } from './races';

/** By race, then class: the men, then the women. A name is in one class only of its race: whoever is known for another class never
 *  goes here. After a `/`, the few added where WoW has hardly any: its people of that race with no class said, or for a Death Knight our own. */
const FAMOUS: Record<RaceId, Partial<Record<ClassId, readonly [he: string, she: string]>>> = {
  human: {
    knight: [
      'Varian Lothar Danath Llane Daelin Halford Keeshan Thoras Thoradin Falrevere Jonathan Marcus Windsor Blackridge Barean Herod Falconcrest Korfax',
      'Lorna Lorena Veronica Revshon Dorana Alison Gariel Gwen Joanna Bridgette Deni Bethany Elaynea Lyria Valea',
    ],
    paladin: [
      'Uther Arthas Turalyon Tirion Bolvar Alexandros Renault Taelan Gavinrad Saidan Tyrosus Gryan Maximillian Travard Grayson Eligor Leeroy Jorad Bridenbrad Duthorian',
      'Brigitte Taelia Katherine Mara Janet Cathela Ada Fiona Mariel Julia Aelyse Whitney Kelissa Corselle Lucia Raquel Cariel Joan Lilyana',
    ],
    rogue: [
      'Mathias Edwin Flynn Jorach Tethys Tony Marzon Elling Flint Harold Tapoke Morgan Osborne Duncon Fardel Firallon Jorik Weldon Coulston Yancey',
      'Vanessa Tess Pathonia Loren Jessi Beve Irieth Callie Morgaine Avelina Yana Kia Raven Shelly Kirsta Elaine Mavis Keryn Eriah Harla Mareen',
    ],
    priest: [
      'Anduin Benedictus Fairbanks Isillien Landgren Farthing Paxton Valroth Crowley Cassius Sarno Kristoff Romulus Hylan Leander Halbin Revil',
      'Whitemane Paletress Natalie Laurena Azil Mariella Ysida Lazaril Fairbell Gerstahn Demetria Almyra Brienna Evniki Josetta Anetta Eris Patrice Mayara Tyriona',
    ],
    mage: [
      'Khadgar Medivh Rhonin Antonidas Arugal Vargoth Doan Alturus Nielas Pentarus Cedric Ashcrombe Hugarin Koegler Timear Drenden Zaldimar Margoss Crevan',
      "Jaina Aegwynn Modera Jandice Corla Callisto Angela Loania Celindra Hagatha Endora Noriko Kath'leen Balinda Ashe Elandra Surena",
    ],
    warlock: [
      'Strahad Zardeth Caius Vitus Gakin Kanrethad Demitrian Dalronn Morganth Raszel Alexander Damien Doane Azennios Bronjahm Phineas Remen Caden Fenrick Jubahl',
      'Drusilla Darbel Kira Menara Evelyn Demisette Cylina Sulan Helena Jalane Redia Selendre Ursula Lorraine Violetta Mia Deborah Iven Isabella Lucretia Amie Laera',
    ],
    dreadknight: [
      'Thassarian Darion Thorval Rivendare Falric Marwyn Zeliek Razuvious Attumen Salanar Orbaz Morlen Stefan Selterus Raemien Ormus',
      'Blaumeux Anne Wilona Yvette Adelaide / Morwenna Isaura Ravelle Hestra',
    ],
  },
  dwarf: {
    knight: [
      'Magni Muradin Kurdran Khardros Madoran Angerforge Thaelin Yorg Stoutbeard Vanndar Duggan Theldren Grondel Aegrim Loggi Cayden Yorus Brannigan Hjalmar Gerogg Daggin',
      'Halga Aerin Audra Signilda Innes Nance Umi Flurga',
    ],
    paladin: [
      'Gidwin Orik Dalfors Brandur Baenan Koruth Azar Bromos Magnus Fraweth Beldruk Hereward Tunadil Fineous Krohm Valgar Narm Osgar',
      'Tiza Elda Janela Thelsia Ansela Lena Helda Elva Neve Delma Gilda Nella Dreya',
    ],
    archer: [
      'Hemet Talin Einar Garl Harkyn Joren Grif Glirin Grent Rufus Mirren Gremni Tordrin Regnus Dalgrun Thorgas Dargh Olmin Maddok Thorfin Ulfir',
      'Yorla Enohar Daera Junni Lorna Noreen Airyn Caddy Belda Helga Catherine Cannary Briona Einris',
    ],
    rogue: [
      'Lorcan Dirk Horghast Minchar Smudge Hulfdan Gorick Solm Turp Russel Dashel Cliff Owynn Onin Hogral Ormyr',
      'Hulda Lana Bruma Galda Brula / Alexia Reyna Keelin Karna Bronwyn Tawny',
    ],
    priest: [
      'Rohan Branstock Grimmin Slaghammer Anund Zimrel Maxan Alasdair Anthar Glorin Toldren Broxast Theodrus Grigory',
      'Moira Murta Penny Jessi Disha Betild Braenna Baerla Maethra Branven Honora Ingrid Imme',
    ],
    dreadknight: [
      "Korth'azz Crudbeard Delvar Morgus Balehammer Dramnur Ultan Tavid Torin Dagnar",
      'Tamakeen Hildr Taga Bryndla / Skaldis Morgra Thrudda Ulfrun',
    ],
    shaman: [
      'Mackay Berrin Iain Faldor Rendel Halbin Bolner Baldruc Durgan Dorn Govrum Fingall Fraggar Telmin Teo Khurgorn Mulric Olren Conall',
      'Mylra Yrsa Raedra Dalga Grenhild Ailsa Dordra Ebba Gwinolen Roshene Fern',
    ],
  },
  nightelf: {
    knight: [
      "Jarod Kur'talos Tortheldrin Mar'alith Benjari Randolph Lylandor Arminon Marius Endolar Lonadin Halsteth Yumanis Darnath Trelan Landuen Thelar Elendilad Dalan",
      "Su'ura Pained Arias'ta Rendow Rissa Alyissia Kyra Sildanair Elanaria Dorinar Hanaeria Illenya Kalandra",
    ],
    archer: [
      'Ellias Dorion Alenndaar Danlaar Talan Baristolth Jasso Brand Dazalar Kaerbrus Tannon Valarian',
      "Shandris Emmarel Lyalia Raene Alyssia Kathrena Illyanna Namuria Kariel Jaelyne Isari Denalea Sandrya Yathae Jeen'ra Glynda Delwynna Shindrell Starlys Kamatari Jocaste",
    ],
    rogue: [
      "Erion Rell Kelorn Frahun Ro'minate Arantir Jannok Jenri Danel Jen'thael Kialon Gravin Kilandric Kenral",
      "Lynore Lonika Kyrai Mia Cyn Caelvana Zelena Elia Elariel Nihil Kippa Illiyana Veruca Keynira Syurna Tsu'zee Nitrana Avaya",
    ],
    priest: [
      "Vaeldrin Thel'danis Zamael Sal'shanan Ellandras Iridil Kalendris Herrathos Draeken Delaras Tal'Kierthan",
      'Tyrande Lasara Dejahna Shalasyr Daleera Norana Anara Natalia Jandria Haidene Laurna Alinya Gracina Driana Isalien Belysra Shiromar Dentaria Kyleen Amara Marinda',
    ],
    druid: [
      "Malfurion Fandral Broll Naralex Mathrengyl Quintis Anren Arvell Raelas Thaeldus Erelas Thal'darah Telaron Lyros Daetan Denatharion Mardant Terenthis Rashan Thundris Kerlonian",
      'Thisalee Elerethe Rayne Elise Koroleth Alana Vassandra Leyara Sylendra Arthorn Lyessa Koda Thayreen Lintharel Teshara Arathandris Becanna Leona Amurra',
    ],
    dreadknight: [
      '/ Vaelorn Thessarin Caladrel Morvaine Ilthoras Senvaris Aedrion Naevoric Orlathil Duskaran Velisar',
      'Vylenna / Shaelora Velthessa Nocturiel Ysmerra Thalyndra Sorrowen Ilmeriel Umbraine',
    ],
  },
  gnome: {
    knight: [
      'Linken Tread Miles Greywand Sprocket Ahbramis Steamcrank Bilban Tallybolt Salty',
      'Daphne Parvink Ginnwin Karty Dessee / Willa Dizzy Jinky Gila Trixy Millie',
    ],
    mage: [
      'Millhouse Windle Gaxim Zooti Zazzo Erbag Gabbo Cohlien Fib Marryk Dink Nozzlespring Grindle Ambrose Oric Thunker Bort Noozle Nittlebur Frazzle Milstaff',
      "Breanni Kinndy Lalla Turi Katy Tipsi Bloodrose Indus Cleary Weinhaus Scuttle Gimlet Raena Tari Midge Scrapsy M'ila Moni Rumi",
    ],
    rogue: [
      'Jorrix Lowping Fenthwick Slamp Snevik Lupas Filius Gilen Burghy Brink Fink Springslip',
      'Kelsey Moxie Trini Yili Linzi Bixie Kymba Annywn Lottie Syndee Hildie Saran Lily Jeniba',
    ],
    warlock: [
      'Alamar Plugger Zelifrax Wilfred Niby Laphandrus Gaklik Galius Spackle Gimrizz Tog Thistleheart Briarthorn Humbolt Lago',
      'Lulubelle Serissa Dannie Marketa Jillums Babagaya Solbin Tavi Wren Rykki Kayt',
    ],
    dreadknight: [
      'Sever Galdon Maul / Grimble Cogsworn Fizmort Nixwick Dreadle Tockley Mizzgrave Bolbin Snicket',
      'Arly / Mortina Nettle Cinderly Hexabel Glumma Frostina Tombelle',
    ],
  },
  deathless: {
    knight: [
      'Leonid Derek Galen Marcus Darnell Barnabas Malor Austil Walsh Frandis Rutherford Willey Tallow Dannal Baltus Eugene Christoph Louis',
      'Darthalia Lynnia Jeztor Karla Angela Eula Allison Olivia',
    ],
    mage: [
      'Godfrey Herbert Sarilus Dalar Galford Ataeric Garrick Pierce Elliott Lexington Pratt Bethor Cain Ethan Herschel Thurston Thom',
      'Mertle Ginselle Aurora Stasia Vicky Volida Isabella Lux Larah Candice Vivianne Levia Exaura Birgitte Noel',
    ],
    rogue: [
      'Rifen Rofilian Moroes Alexi Belmont Reigol Keever Desmond Mennet Razor Rohan Charles Walter Calvin Volo Giles Alpheus David Lawrence Henry',
      'Lilian Kiryn Eliza Rane Ella Vera Estelle Marion Carolyn Zem',
    ],
    priest: [
      'Faol Trevor Roland Chadwick Paul Malach Micah Talbadar Malod Dietrich Marnal Martin Allister Ashbury Beryl Norlath Malakai Caiphus Duesten Sarvis Lazarus',
      'Calia Cecille Ulna Vivienne Sorrow Arienne Claressa Elinor Phaedra Priscilla Hayli Cozwynn Odessa Laresa Genevere Muerta Malia',
    ],
    warlock: [
      'Blarus Gehl Malcin Rowe Tehd Nisstyr Nadagast Godrick Delano Carendin Keldor Denton Jensen Luther Mataus Rupert Jorah Ageron Gerard Richard',
      'Jubeka Gina Selenora Anastasia Maressa Natalie Simone Venya Jezelle Hildagard Martha Bellandra Morairania Isabel Agathe Kayla Ingrid Demonia',
    ],
    dreadknight: [
      'Arete Marduk Vandel Blackstone Damion Floren Cyril Enoch Vereth Olaf Aaron Benjamin Karloff',
      'Razza Grendel Vanessa Morlia Detheca Delilah Danielle Morticia Ina Claget Minerva',
    ],
  },
  orc: {
    knight: [
      "Garrosh Saurfang Grommash Durotan Eitrigg Dal'rend Nazgrim Broxigar Kargath Orgrim Galvangar Goretooth Nazgrel Gorfax Mor'ghor Kilrogg Blackhand Mankrik Orkus Byrok Golmash",
      "Geya'rah Kagra Zaela Krenna Hatchet Usha Gorgonna Draka Yazra Zorna Thura Na'Shra Breka Bruna Tojara Grezla Zanda Nekora Gazra Motina",
    ],
    archer: [
      "Fenris Hatock Zigris Uthrok Kron Jalog Malgar Rokash Karn Ar'tor Nagtar Tarmod Trothar Thotar Rok'tar Ormak Tednug Murdunk Kragg Kilag",
      "Shokia Tovra Nakeeta Suhrakka Bal'ra Rumelda Karga Mania Ger'hel Vahi Yoske Akumi Kula Korla Nathoka",
    ],
    rogue: [
      "Gordul Rokaro Kaplak Gorat Rak'gor Krun Ukos Kilrath Kareth Darsok Rwag Ormok Gest Omril Rokar Karthog Rendrol Therzok Malrok Androk",
      "Garona Ka'la Kintara Masha Grelwaz Qwilla Thega Kagtha Rawonda",
    ],
    warlock: [
      "Gul'dan Teron'gor Neeru Drak'thul Arnak Klass Rakmar Ritssyn Kohor Magril Fel'dan Zevrost Keli'dan Gazz'uz Ur'dan Jugkar Ilkrud Ulathek Ogzor Nethekurse Vorpil",
      "Sevine Marez Mordak Durag Al'arr Neth'raza Mirket Arga Zureetha Giselda Utroka Hagra Kitha Runa Greshka Talah",
    ],
    shaman: [
      "Thrall Drek'Thar Ner'zhul Rehgar Yukha Zhanak Utok Ogrik Kal'gor Jaruk Grillok Palkar Kranal Swart Kalthar Krogar Lagar Haromm Galekk Sauranok",
      "Aggralan Geyah Kardris Rulkan Seereth Lokra Shagara Jedoga Shuja Sadana Sergra Narvra Kettara Mahka Terga Gorma Murgha Gar'lua Zulga Artesh Mallia",
    ],
    dreadknight: [
      "Crok Mukkral Charg Kaz Gorgrim Dak'hal Korgaz Tore Sipe Gahark",
      'Korvisha Torwa Nerwalla Rike / Vorgusha Skarla Ghazra Urmoka',
    ],
  },
  troll: {
    knight: [
      "Zul'jin Dazar Volrath Zungam Ukorz Uru'zin Jintha Thresh'jin Ana'thek Nimar Sandarr Ruuzlu Jo'zolo Heb'Jin Vok'fon Battok Zanga Voone Daakara",
      "Zul'jarra Zarama Zar'ri Bim'ini / Marukai Tula Ravika Una Jandi Zurjaya",
    ],
    archer: [
      "Hekazi Zengu Zin'Jun Ju'loa Malkhor Mat'talor Voll Vol'tar Rala Zul'tore Rangiro Zunjo Markhor Vol'tris Udabu Hana'zua Xor'juul Zerillis",
      "Ruj'kah Zathra Patlaa Zan'ji Ortezza Sian'dur Kuzari Tamanji Ha'ti Jamai Jen'shan Ren'Zuli Kil'ja Mokuja Zajera Mom'zula",
    ],
    rogue: [
      "Khar'vaxal Jes'rimon Ku'nanji Falthir Tak'arili Legati Ubunti Witherheart Shenthul Zando'zan Ya'mon Zath Ba'so Munalti Razi Haz'waz Zelaztro Vaz'rek Temanu",
      "Maz'dinah Zaelatha Nisstina Zuwana / Kasha Norkani Gombana Mimbihi Sijambi Teha",
    ],
    priest: [
      "Sen'jin Jammal'an Thekal Venoxis Raal Gara'jal Zentimo Hekima Haraka Kol'jun Zabra Ur'kyo Zuru Sezz'ziz Zumolo Sha'zul Golomojo Orglum X'yera Zayus Junda",
      "Talanji Arlokk Mar'li Jeklik Yazma Kilnara Qiaga Shai Tunari Juvess Hai'watna Parata Udum'bra Baj'ura",
    ],
    mage: [
      "Uthel'nay Ta'zinni Zi'mo Tu'aka Bomsanchu Soratha Un'Thuwa Jor'guva Caz'lek Ku'ash Thuul Jo'mah Tigowa Zan'chi Ta'zo Raz'kil",
      "Xantili Bo'ja Phloem Kulratha Juwanamana Barafu Mijala Pakina Jakunda Marah Veesha Amira Deino Zirazi Sawemba Mai'ah Enyo",
    ],
    shaman: [
      "Vol'jin Zekhan Zuni Ta'mil Ohodo Man'ye Bath'rah Zur'ak Jin'zakk Nezzliok Je'neu Yenniku Jor'kil Searn Umbu Tarak Zin'tar Rakkaha Gyran'zul Doyo'da Gadra",
      "Norsala Nekali Sheya Vanatha Gez'li Cona Raitea Fazerra Doru Maywiki Velratha Janidi Sian'tsu Won'sa Bwemba Vanira",
    ],
    dreadknight: [
      "Abu'gar Zubashi Zor'be Uzo Tanjin Yazmo Ton'raro Lono'tai",
      "Len'te / Zal'mara Voshenka Juzanda Mor'zila Kalzira Tazinka Uz'jari Sezziba",
    ],
  },
  tauren: {
    knight: [
      'Cairne Baine Gamon Ironhoof Tagar Rau Grundig Arnak Kanati Narrhok Tuho Gauros Hellak Karn Tarakor Kel Ruk Tarm Gann Sark',
      'Mayla Mosha Ker Kanuama / Nawa Eruna Tala Sheza Dela Nalya Aska',
    ],
    archer: [
      "Nalmus Holt Loren Pao'lek Galamav Hono Jorn Nohi So'Lar Ohlorn Torwa Lanka Taluka Kwahu Hara'len Yaw Roon Urek Lohk Caruk Skorn",
      'Senani Tundra Fawne Apata Masha Vateya Kary Ootasa Sikwa Mahren Magzinga Honu',
    ],
    druid: [
      'Hamuul Tholo Tonga Guff Muyoh Mor Degar Tahu Bor Xarantaur Ruul Turak Kona Gart Kar Tor Nalpak Rulfe Konu Humak',
      'Choluna Matoclaw Bashana Hunaka Maybess Nita Crenna Cadi Muyani Mara Celadine Harene Adrine Winnoa Namida Tamila Nara Tiala',
    ],
    shaman: [
      'Muln Shotoa Oreg Duarn Gotura Trand Jevan Julan Korga Kador Melgromm Merok Runok Beram Narm Kurog Sagorne Meko Lonan Tigor Truk',
      'Magatha Lakota Leza Thurloga Tulra Kova Torra Ravenfeather Islen Cloudtamer Lenka Tara Yona Tawn Moanah Sahi Mahala Siln',
    ],
    dreadknight: [
      "Rantuko Omasum Aurochs Kaln Loqh'wa Tigar / Ashhorn Tornak Greyhoof Bonemane",
      'Kilga Tipa Kaasa / Wahkeena Morhala Ashnawa Taskiya Nahlenka',
    ],
  },
  draenei: {
    knight: [
      'Larohir Restalaan Behomat Telaamon Ahonan Kiruud Kore Jonru Orelis Ankor Daeun Oscaar Gaardoun',
      'Kazi Ruada Miall Hunara Mijiri Akaani / Coraa Rajess Zhanaa Tristia Shaani',
    ],
    paladin: [
      "Maraad Saruan Boros Falstaav Romuul Kavaan Kuros Sedai Aesom Aurelon Karsius Nasuun Adyen Aluumen Krethos Kaylaan Larethor Iravar Baatul Mo'mor Romnar",
      'Yrel Xayann Fareeya Valunei Iriska Jol Corin Jaelaana Adrielle Senn Sorli Icia Rukua Onaala Katroi Loranea Illona Ursi Bemora Edhri',
    ],
    archer: [
      'Acteon Arepheon Baraat Deremiis Killac Vord Erohaan Paarun Bova Arcus Yoro Maruul Turannos Vorian Aarko Jonaa Zolaar Kyresh',
      'Kaalya Naielle Anaeli Laara Velanya Chel Zmora Keilnei Shaniri Zera Inala Paalu Irva Kima Bintook Aveua',
    ],
    priest: [
      'Ahuurn Avuun Caedmos Almonen Delan Tyrgon Truuen Obadei Barada Fallat Izmir Rolc Laanda Kairthos Gesslar Durem Alendar Zalduun Paetheus Ramdor',
      'Ishanah Nyami Askara Elana Islara Ayuri Karja Enaara Fateema Thaalia Tuulani Traska Tessa Leysha Aedraa Iridi Emirrin Lanna Yazmina Taliah',
    ],
    mage: [
      "Loraan Harnan Romiir Semid Lennah Vel'domis Raluhi Kauper",
      "Edirah Valustraa Lunaraa Iorioa Feleene Laluu Kallipssa Dominika Loraala Y'mera Tysha Bati Tamuura Azunla Glania Alya Valaatu Halice Maraa Alora",
    ],
    shaman: [
      'Nobundo Erunak Mennu Naladu Tuluun Apoko Chakaa Javad Droha Mahfuun Eykenen Uylaru Taalos Lakaan Haalum Colosos Sophurus Lorvarius Hobahken',
      'Sulaa Alaria Janai Krelna Valoren Umbrua Yevaa Lopaa Liani Jalara Amalia Navea Leena Mariahn Velaada Disidra Kylanda Nambria Talaa',
    ],
    dreadknight: [
      'Vaelen Aronen Latanu / Khalaar Oruvan Saadros Mehnuun Dravaan Tolmarus Ezenaar',
      'Setaal Deiza Colarra Pikrea Makaaria / Nuraavi Velmuura Shadraa',
    ],
  },
  bloodelf: {
    archer: [
      'Halduron Aerthas Daelin Daellis Oninath Mithdran Swiftglade Ryael Delvinar Silvershadow Aesin Orestes Julyen Moorgoth Larkspur',
      'Vereesa Alleria Belonis Selone Hannovia Zandine Nimi Tana Caledra Laeni Lilatha Sallina Kieupid Davinia Elsia Elleane Jalinde Natacha Marillion Derithela',
    ],
    rogue: [
      'Ralsir Zelanis Belloc Veras Kagani Avokor Thalodien Sinthar Nerisen Alcor Kariel Myrokos Keltus Relorin Zaen Jaeth',
      "Valeera Elara Narsilla Cel Tannaria Asira Aila Firea Kel'istra Anara Darlia Fenissa Vivalia Ariiya",
    ],
    priest: [
      "Kath'mar Ponaris Rammal Galell Torias Lotheolan Aldrae Tyelis Korthalon Falon Taloren Keltan Enathae",
      'Arena Belestra Lorthuna Alesso Ossela Alorah Aurora Zenobia Malande Ruthia Alyson Leanine Ismara Synrae',
    ],
    mage: [
      "Kael'thas Rommath Aethas Talithar Anasterian Astalor Belo'vir Ralen Arlethal Nallorath Sheynathren Thalen Yurias Aertin Vandril Pathaleon Varenthas Krelas Solannas Inethven",
      'Miura Malynea Elsharin Kaelynara Elysiana Ethylar Zaedana Elmarine Sathera Aurosalia Asarina Julia Telestra Iruvia Esara Rathaella Narinth Capernian Solarian Lynnore',
    ],
    warlock: [
      'Uriah Zanien Keelen Nolric Keyanomir Vendellin Celoenus Torian Raest Alamma Fanorad Lethias Azael Letherio Virim Matero Malothas Kerraelon',
      'Shinfel Rosalyn Elynara Talionia Ellrys Yasmine Elithys Lethtendris Daestra Arial Aeda Malys Nadia Lithiel Vera',
    ],
    paladin: [
      'Ithelis Jesthenis Solanar Argaron Bachi Osselan Vranesh Matis Ashra Mehlar Rulen Talthis Bloodvalor Isimode Faesrol Merhean Melhen Pyreanor Rasean Gathios',
      'Liadrin Salandria Kelantir Rhydalla Cyssa Yula Ellendra Daelya Andrissa Seleria Noellene Emeline Liandra Danne Saedelin Alundra Lyanae Ashlainne Auriel',
    ],
    dreadknight: [
      '/ Caelthis Sorandiel Vaelissar Terendis Ildranas Morvaeth Saranthil Quelorin Aerendas Theradiel Lysanthor',
      'Kolara Korralin Doria / Nyssarel Morvanna Selthiel Ashriane Veldessa',
    ],
  },
};

/** The names for a race, class and sex. A race the class no longer allows (an older character's) has the class's names from every race. */
export const famousNames = (cls: ClassId, race: RaceId, sex: Sex = bornAs(cls)): string[] => {
  const of = (r: RaceId) => (FAMOUS[r][cls]?.[sex === 'he' ? 0 : 1] ?? '').split(' ').filter(n => n && n !== '/');
  const own = of(race);
  return own.length ? own : [...new Set((Object.keys(FAMOUS) as RaceId[]).flatMap(of))];
};
/** A random name for a new character, a famous one of their race, class and sex (not `not`, the one just shown). */
export const randomName = (cls: ClassId, race: RaceId, sex: Sex = bornAs(cls), not = '') => {
  const l = famousNames(cls, race, sex).filter(n => n !== not);
  return l[Math.floor(Math.random() * l.length)];
};
