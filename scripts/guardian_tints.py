#!/usr/bin/env python3
"""The rift guardians' coats (docs/guardians.md): a mob's own atlas recoloured for the elite or boss who shares its body.

    node scripts/atlas.mjs <dir> abomination tiger ...     (each mob's atlas out of its GLB, as <dir>/<mob>.webp)
    python3 scripts/guardian_tints.py <dir> [name ...]     (writes public/models/g-<name>.webp; azure, emerald, nether: the companions' whelp-<name>.webp;
                                                            PETS: theirs too, pet-<name>.webp)

Each coat is a list of (which texels, the colours they take): the texels by hue (degrees), saturation and value, their
shading kept, as a ramp from its darkest to its lightest colour. Colours are read off the Classic in-game pictures
listed in docs/guardians.md.
"""
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / 'public' / 'models'


def pick(hsv, hue=None, sat=(0, 1), val=(0, 1), cells=None):
    """The texels whose hue lies in `hue` (from, to; may wrap past 360), and saturation and value in their ranges."""
    h, s, v = hsv
    m = (s >= sat[0]) & (s <= sat[1]) & (v >= val[0]) & (v <= val[1])
    if hue:
        a, b = hue
        m &= (h >= a) & (h <= b) if a <= b else (h >= a) | (h <= b)
    if cells:             # (only these of the 8 by 4 swatches of KayKit's atlas: column, row)
        H, W = h.shape
        at = np.zeros(h.shape, bool)
        for c, r in cells: at[r * H // 4:(r + 1) * H // 4, c * W // 8:(c + 1) * W // 8] = True
        m &= at
    return m


def ramp(v, stops):
    """The colour for each brightness `v` (0 to 1), along `stops` (hex, darkest first, evenly spaced)."""
    c = np.array([[int(x[i:i + 2], 16) for i in (0, 2, 4)] for x in stops], float)
    at = np.linspace(0, 1, len(c))
    return np.stack([np.interp(v, at, c[:, k]) for k in range(3)], -1)


# The spiders' parts: the spiky one's legs, pale bands, jaws and claws; the widow's marks and shell; the shaggy one's fur.
LEG, CREAM, MAW, HOOK = dict(hue=(62, 130), sat=(.3, 1)), dict(hue=(20, 62), sat=(.04, 1)), dict(hue=(330, 20), sat=(.2, 1)), dict(hue=(230, 330), sat=(.1, 1))
MARK, SHELL, FURRED = dict(hue=(335, 20), sat=(.5, 1)), dict(hue=(200, 320), val=(.02, 1)), dict(hue=(335, 32), sat=(.3, 1), val=(.13, 1))
FEATHER, WYRM = dict(hue=(20, 60), sat=(0, .64)), dict(hue=(190, 235), sat=(.3, 1))
TROLL, VIOLET, TEAL = dict(hue=(200, 228), sat=(.45, 1)), dict(hue=(229, 285), sat=(.2, 1)), dict(hue=(165, 199), sat=(.3, 1))
SEA = ['0c2438', '2c6c8c', '64a8c0', 'b4e0e4']
CLOAK, RUST, GILT = dict(hue=(24, 48), sat=(.12, .6), val=(.15, 1)), dict(hue=(340, 28), sat=(.5, 1)), dict(hue=(29, 60), sat=(.55, 1))
HIVE, COMB, MINT = dict(hue=(320, 360), sat=(.2, 1)), dict(hue=(12, 50), sat=(.35, 1), val=(.3, 1)), dict(hue=(130, 175), sat=(.2, 1))
BLACK = ['060608', '24242c', '6c6c78']

# name: (the mob whose atlas, [(texels, ramp, brightness gain)])
COATS = {
    # Serpentshrine, the Eye, Hyjal: the Coilfang naga, Greyheart, Tidewalkers and lurkers; the Crimson Hand, the astromancers, the phoenix-hawks; the Scourge.
    # Zul'Aman's: the Amani, green under red and green crests; the Sunwell's: the Sunblade in black, the Shadowsword lit green, the Legion.
    'gurubashi_amani': ('drakkari', [(TROLL, ['142808', '406c28', '7ca44c', 'b8d084'], .72), (VIOLET, ['1c0404', '8c1410', 'e83820', 'ff7c50'], 1.5), (TEAL, ['1c1c3c', '444890', '8488c4'], 1.1)]),
    'gurubashaxe_amani': ('drakkari', [(TROLL, ['141c08', '58701c', '9cac3c', 'd4dc7c'], .72), (VIOLET, ['042008', '107c1c', '38d840', '98f880'], 1.5), (TEAL, ['082c34', '1c7480', '5cc0c0'], 1.15)]),
    'hakkaripriest_amani': ('drakkarioracle', [(TROLL, ['142808', '406c28', '7ca44c', 'b8d084'], .72), (CLOAK, ['200c24', '583068', '94589c', 'c08cc0'], .95), (RUST, ['08204c', '1864b4', '48b0f0'], 1), (GILT, ['4c2408', 'c06c1c', 'f8c058'], 1.1)]),
    'hakkaripriest_flame': ('drakkarioracle', [(TROLL, ['142808', '406c28', '7ca44c', 'b8d084'], .72), (CLOAK, ['280808', '781c18', 'b84430', 'e08c60'], .95), (RUST, ['280404', 'a01c10', 'f04c28'], 1), (GILT, ['4c3408', 'd09020', 'fce878'], 1.1)]),
    'gurubashberserker_amani': ('diretroll', [(dict(hue=(290, 345), sat=(.3, 1)), ['200808', '9c2014', 'e06030'], 1), (dict(sat=(.02, .3), val=(.3, 1)), ['142808', '446c28', '80a84c', 'b8d080'], .72), (dict(hue=(345, 20), sat=(.5, 1)), ['0c1030', '2c3878', '5c70b8'], 1)]),
    'bloodelf_sunblade': ('bloodelf', [(dict(hue=(340, 25), sat=(.45, 1)), ['080608', '241c20', '58484c'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['2c1008', '94441c', 'd89058'], 1)]),
    'bloodelf_shadowsword': ('bloodelf', [(dict(hue=(340, 25), sat=(.45, 1)), ['1c0404', '5c1410', 'a03c24'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['0c3004', '4ca818', 'c0ff58'], 1.1)]),
    'bloodelfcaster_sunblade': ('bloodelfcaster', [(dict(hue=(340, 25), sat=(.45, 1)), ['100406', '440c10', '901c1c'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['3c1c08', 'b05c20', 'f0a858'], 1)]),
    'bloodelfcaster_shadowsword': ('bloodelfcaster', [(dict(hue=(340, 25), sat=(.45, 1)), ['100820', '38206c', '70509c'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['0c3004', '4ca818', 'c0ff58'], 1.1)]),
    'arcaneguard_sunblade': ('arcaneguard', [(dict(sat=(.12, 1)), ['040804', '101c10', '2c5c20', '90e048'], 1), (dict(sat=(0, .12)), ['0c100c', '2c382c', '708068'], 1)]),
    'dragonhawk_sunblade': ('dragonhawk', [(dict(hue=(340, 28), sat=(.3, 1)), ['200834', '6c2c8c', 'b060b8'], 1), (dict(hue=(28.01, 65), sat=(.3, 1)), ['0c3458', '2890a8', '90f0dc'], 1)]),
    'corehound_cataclysm': ('corehound', [(dict(hue=(0, 40), sat=(.2, 1), val=(.05, .75)), ['140c1c', '40304c', '786484', 'a890a8'], 1)]),
    'deathwatcher_chaos': ('deathwatcher', [(dict(sat=(.12, 1)), ['0c2420', '3c7468', '7cb49c', 'c0e4c8'], 1)]),
    'reaverguard': ('felreaver', [(dict(hue=(62, 150), sat=(.35, 1), val=(.25, 1)), ['3c4808', 'b0c828', 'f0ff90'], 1), (dict(sat=(0, .34)), ['0c0c08', '2c2c20', '6c6440', 'b0a068'], 1.1)]),
    'homunculus_volatile': ('homunculus', [(dict(sat=(.12, 1)), ['280404', '8c1c10', 'dc4c28', 'ff9858'], 1)]),
    'felmyst': ('frostwyrm', [(dict(hue=(90, 230), sat=(.03, 1)), ['042018', '0c6450', '38b48c', 'a0f0c0'], 1.7), (dict(hue=(0, 89), sat=(.02, .4)), ['1c1c10', '5c5c3c', 'a8a478', 'e4e0b4'], 1)]),
    # The Black Temple's.
    'naga_coilskar': ('naga', [(dict(hue=(150, 215), sat=(.2, 1)), ['0c2430', '1c6c70', '6cc4a0'], 1), (dict(hue=(20, 55), sat=(.4, 1)), ['4c5404', 'b8b82c', 'f0ec84'], 1)]),
    'waterelemental_aqueous': ('waterelemental', [(dict(hue=(160, 215)), ['081404', '24480c', '5c8c1c', 'c8e070'], 1), (dict(hue=(25, 60), sat=(.4, 1)), ['0c2c18', '2c6c44', '80c090'], 1)]),
    'felorc_shadowmoon': ('felorc', [(dict(hue=(0, 22), sat=(.6, 1)), ['3c1008', '9c4020', 'dc8850'], 1.1), (dict(sat=(0, .2), val=(.12, .85)), ['240608', '7c1418', 'd04438'], 1.1), (dict(hue=(0, 45), sat=(.2, .6)), ['140c14', '342838', '70586c'], 1.2)]),
    'felorccaster_dragonmaw': ('felorccaster', [(dict(hue=(240, 300), sat=(.25, 1)), ['141c0c', '3c4c24', '949c58'], 1.2)]),
    'broken_ashtongue': ('broken', [(dict(hue=(0, 45), sat=(.25, 1)), ['3c0c10', 'a02c30', 'e8a860'], 1.1), (dict(hue=(225, 285), sat=(.15, 1)), ['2c3448', '7c8cb0', 'c8d4e8'], 1)]),
    'brokenseer_ashtongue': ('brokenseer', [(dict(hue=(15, 50), sat=(.2, 1)), ['280c38', '743494', 'c488d8'], 1.1), (dict(hue=(225, 285), sat=(.15, 1)), ['2c3448', '7c8cb0', 'c8d4e8'], 1)]),
    'banshee_soul': ('banshee', [(dict(hue=(190, 270)), ['0c3050', '3898d8', 'b0f0ff'], 1)]),
    'succubus_pain': ('succubus', [(dict(hue=(255, 320), sat=(.2, 1), val=(.45, 1)), ['50343c', 'c4a09c', 'f8e4dc'], 1), (dict(hue=(160, 190), sat=(.3, 1)), ['3c0810', 'a02030', 'ec6c5c'], 1)]),
    'satyrrogue_boneslicer': ('satyrrogue', [(dict(hue=(195, 235), sat=(.25, 1)), ['200838', '5c2ca0', 'a070e0'], 1)]),
    'satyrrogue_defiler': ('satyrrogue', [(dict(hue=(195, 235), sat=(.25, 1)), ['300408', '9c1c1c', 'e86848'], 1)]),
    'bloodelfcaster_battlemage': ('bloodelfcaster', [(dict(hue=(340, 25), sat=(.45, 1)), ['100c10', '30242c', '705864'], 1.1)]),
    'bloodelfcaster_archon': ('bloodelfcaster', [(dict(hue=(340, 25), sat=(.45, 1)), ['5c5440', 'c8bc98', 'fffce8'], 1.1)]),
    'shahraz': ('shivarra', [(dict(hue=(200, 231), sat=(.45, 1)), ['2c1c24', '7c6068', 'bc9ca0', 'e4ccc8'], 1.1), (dict(hue=(231, 262)), ['0c080c', '2a2024', '5a4a46'], 1.2), (dict(hue=(100, 150)), ['3a2c0c', 'a8883c', 'f4e4a0'], 1.1), (dict(hue=(36, 70), sat=(.3, 1)), ['4a2c08', 'b07c30', 'f0c46c'], 1.1), (dict(hue=(330, 35), sat=(.25, 1)), ['0c0608', '46121a', '8c2a24'], 1.15), (dict(hue=(75, 100), sat=(.3, 1), val=(.75, 1)), ['7a50c0', 'c8a8f0', 'f4ecff'], 1)]),
    'hydross': ('waterelemental', [(dict(hue=(160, 215)), ['04241f', '0c5e52', '229a86', '9ce8dc'], 1), (dict(hue=(25, 60), sat=(.4, 1)), ['3c3010', '8c7c2c', 'd4c464'], 1)]),
    'morogrim': ('seagiant', [(dict(hue=(165, 215)), ['140c44', '3a30b0', '6a68e0', 'a4acf8'], 1), (dict(hue=(62, 160)), ['24040c', '6c0c28', 'a82448'], 1.1), (dict(hue=(340, 24), sat=(.15, 1)), ['1c1838', '383470', '8c7838', 'd4b45c'], 1)]),
    'voidreaver': ('felreaver', [(dict(hue=(62, 150), sat=(.35, 1), val=(.25, 1)), ['1c1480', '4c48f0', 'a4a8ff'], 1), (dict(sat=(0, .34)), ['0c0a18', '342c54', '6c6494', 'a8a4cc'], 1.2)]),
    'kaelthass': ('kaelthas', [(dict(hue=(340, 25), sat=(.45, 1)), ['240204', '8c1010', 'e04828'], 1)]),
    'winterchill': ('amnennar', [(dict(hue=(225, 285), sat=(.25, 1)), ['3c2c78', '7c68bc', 'c4b8ec'], 1.15)]),
    'anetheron': ('dreadlord', [(dict(hue=(268, 330), sat=(.4, 1)), ['4c1c04', 'c06810', 'f0a83c'], 1.2), (dict(hue=(240, 285), sat=(0, .4)), ['3c1c10', '94583c', 'd09c78'], 1), (dict(hue=(150, 210)), ['140c14', '3c2c40', '8c7c94'], 1.1)]),
    'naga_shatterer': ('naga', [(dict(hue=(150, 215), sat=(.2, 1)), ['08143c', '1c4484', '5c94d4'], 1), (dict(hue=(20, 55), sat=(.4, 1)), ['082c6c', '1c78d0', '7cc8f8'], 1)]),
    'naga_serpentguard': ('naga', [(dict(hue=(150, 215), sat=(.2, 1)), ['0c2814', '2c6c34', '7cb464'], 1), (dict(hue=(20, 55), sat=(.4, 1)), ['5c1c08', 'c8601c', 'f8b458'], 1)]),
    'naga_honor': ('naga', [(dict(hue=(150, 215), sat=(.2, 1)), ['0c2c50', '2878ac', '84c8e4'], 1), (dict(hue=(20, 55), sat=(.4, 1)), ['5c5c04', 'c8c81c', 'f4f470'], 1)]),
    'nagacaster_priestess': ('nagacaster', [(dict(hue=(265, 325), sat=(.35, 1)), ['0c4c2c', '1cac64', '7cf4b0'], 1), (dict(hue=(150, 215), sat=(.2, 1)), ['280c54', '5c2ca0', 'a474e0'], 1)]),
    'nagacaster_screamer': ('nagacaster', [(dict(hue=(150, 215), sat=(.2, 1)), ['4c140c', 'b0402c', 'e8b050'], 1)]),
    'nagacaster_witch': ('nagacaster', [(dict(hue=(265, 325), sat=(.35, 1)), ['04383c', '0c8c94', '64dce0'], 1), (dict(hue=(150, 215), sat=(.2, 1)), ['3c3408', '94842c', 'e0d068'], 1)]),
    'tideseer_depth': ('tideseer', [(dict(hue=(140, 225), sat=(.3, 1)), ['3c5408', 'a4c41c', 'f0f05c'], 1), (dict(hue=(40, 60), sat=(.5, 1)), ['6c0c04', 'e02c14', 'ff7c50'], 1)]),
    'tideseer_shaman': ('tideseer', [(dict(hue=(140, 225), sat=(.3, 1)), ['7c2408', 'e87428', 'ffc070'], 1), (dict(hue=(40, 60), sat=(.5, 1)), ['280c54', '6c2cc0', 'b070f8'], 1)]),
    'tideseer_hydro': ('tideseer', [(dict(hue=(140, 225), sat=(.3, 1)), ['7c4c44', 'dca498', 'ffe0d8'], 1), (dict(hue=(40, 60), sat=(.5, 1)), ['5c0408', 'c41c1c', 'f46450'], 1)]),
    'broken_technician': ('broken', [(dict(hue=(0, 45), sat=(.25, 1)), ['101c5c', '2c50c4', '7ca4f8'], 1.1), (dict(hue=(225, 285), sat=(.15, 1)), ['201c44', '5c549c', 'a09cd4'], 1)]),
    'brokenseer_tidecaller': ('brokenseer', [(dict(hue=(15, 50), sat=(.2, 1)), ['18141c', '504858', 'a89cb0'], 1), (dict(hue=(225, 285), sat=(.15, 1)), ['38284c', '88689c', 'd0b0dc'], 1)]),
    'boglurker_shrine': ('boglurker', [(dict(hue=(60, 130)), ['04180c', '0c4c2c', '2c9458'], 1.6), (dict(hue=(290, 350), sat=(.15, 1)), ['2c0c3c', '883c94', '9cd4b8'], 1)]),
    'fungalgiant_colossus': ('fungalgiant', [(dict(hue=(200, 330), sat=(.12, 1)), ['1c1410', '5c4838', '8c8458', 'c4c088'], 1.2), (dict(hue=(150, 199), sat=(.05, 1)), ['2c3c14', '6c8434', 'd8f0a0'], 1)]),
    'marshstrider_coilfang': ('marshstrider', [(dict(hue=(170, 215)), ['040c0c', '1c3c34', '5c8c70', 'b4ecc0'], 1)]),
    'bloodelf_crimson': ('bloodelf', [(dict(hue=(28, 62), sat=(.3, 1)), ['1c0808', '5c1c1c', 'a84038'], 1), (dict(hue=(340, 15), sat=(.5, 1)), ['14080c', '44141c', '90242c'], 1)]),
    'bloodelf_bloodwarder': ('bloodelf', [(dict(hue=(28, 62), sat=(.3, 1)), ['1c1428', '504470', 'a498c4'], 1)]),
    'bloodelfcaster_novice': ('bloodelfcaster', [(dict(hue=(340, 25), sat=(.45, 1)), ['1c0c3c', '4c2c84', '8c6cc4'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['5c1c0c', 'b84c28', 'f09c60'], 1)]),
    'bloodelfcaster_scryer': ('bloodelfcaster', [(dict(hue=(340, 25), sat=(.45, 1)), ['141c40', '38488c', '8ca0dc'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['3c2c5c', '9080c0', 'e8dcff'], 1)]),
    'dragonhawk_phoenix': ('dragonhawk', [(dict(hue=(170, 262), sat=(.2, 1)), ['7c0414', 'e8242c', 'ff7c50', 'ffd0a0'], 1), (dict(hue=(263, 345), sat=(.2, 1)), ['3c0410', 'a01c30', 'f05c70'], 1)]),
    'ghoul_hyjal': ('ghoul', [(dict(hue=(100, 190), sat=(.05, .5)), ['2c3438', '8ca4a4', 'dce8e0'], 1.1), (dict(hue=(340, 20), sat=(.5, 1)), ['3c0418', 'a01848', 'd84878'], 1)]),
    'necromancer_shadowy': ('necromancer', [(dict(hue=(230, 300), sat=(.18, 1)), ['3c0404', 'b01814', 'f05038'], 1.5), (dict(hue=(301, 345), sat=(.5, 1)), ['3c1470', '7c40c8', 'c090ff'], 1)]),
    # Karazhan, Gruul's Lair: the two-headed council, the brutes, the tower's hounds, bats, spiders, drakes and the skeletal horses of its stables.
    'gruull': ('grulloc', [(dict(hue=(15, 50), sat=(.4, 1), val=(.2, 1)), ['3c0806', 'a02418', 'd84c34', 'f8a07c'], 1), (dict(hue=(230, 345), sat=(.05, 1)), ['0c0606', '30201c', '5c4034', '8c6850'], 1.5), (dict(hue=(345, 15), sat=(.3, 1)), ['140808', '3c2018', '6c4030', '9c6c50'], 1.3)]),
    'kroshh': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['300604', '8c1c10', 'd03c24', 'f47c54'], 1), (dict(hue=(345, 12), sat=(.4, 1)), ['140a0a', '382020', '644038'], 1.1), (dict(hue=(20, 50), sat=(.5, 1)), ['48281c', '94705c', 'd8c0a8'], 1)]),
    'olmm': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['120c10', '3a2c34', '64505a', '94808a'], 1), (dict(hue=(345, 12), sat=(.4, 1)), ['2c0430', '7c1080', 'c43cc0'], 1.1)]),
    'kigler': ('ogremage', [(dict(hue=(195, 245), sat=(.2, .62)), ['5c90d0', 'a4ccf4', 'dcf0ff', 'ffffff'], 1.1), (dict(hue=(195, 245), sat=(.2, 1)), ['102c6c', '2c64b4', '5894dc', 'a4d0f8'], 1.05), (dict(hue=(345, 12), sat=(.4, 1)), ['0c2410', '205c2c', '4c9850'], 1.1)]),
    'blindeyes': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['6c3c20', 'c08858', 'f0c490', 'ffecc8'], 1.05)]),
    'gronnpriest': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['5c2c0c', 'a8642c', 'd89848', 'f8cc88'], 1.1), (dict(hue=(345, 12), sat=(.4, 1)), ['0c0414', '2c1040', '8c2cb0'], 1)]),
    'lairbrute': ('gordokk', [(dict(hue=(8, 30), sat=(.2, .56), val=(.45, 1)), ['8c1c0c', 'c8401c', 'ec7834', 'ffb060'], 1), (dict(hue=(345, 7), sat=(.5, 1)), ['4c2c08', 'a87420', 'f0c058', 'fff0b0'], 1.2)]),
    'phasehound': ('firehound', [(dict(hue=(20, 60), sat=(.6, 1)), ['1c1828', '4c4660', '8c84a0', 'c4bcd4'], .9), (dict(hue=(340, 20), sat=(.6, 1)), ['303850', '7480a8', 'a8b4d8', 'dce4fc'], 1.25)]),
    'dreadbeast': ('firehound', [(dict(hue=(20, 60), sat=(.6, 1)), ['04181c', '10444c', '2c7880', '64b0b0'], .9), (dict(hue=(340, 20), sat=(.6, 1)), ['3c2444', '8c5c94', 'c494c8', 'f0ccec'], 1.25)]),
    'rokadd': ('firehound', [(dict(hue=(20, 60), sat=(.6, 1)), ['a03804', 'e07c04', 'f8bc10', 'ffd830'], 1), (dict(hue=(340, 20), sat=(.6, 1)), ['30040c', '8c1418', 'c83028', 'e86848'], 1.1)]),
    'bigbadwolf': ('worgen', [(dict(hue=(200, 250), sat=(.2, 1)), ['08080c', '24242c', '54545e', 'a09ca0'], 1.2), (dict(hue=(255, 300), sat=(.35, 1), val=(0, .7)), ['3c1c04', '94581c', 'd8984c'], 1.7)]),
    'nightbayne': ('frostwyrm', [(dict(hue=(195, 240), sat=(.22, 1)), ['240800', '8c3404', 'e88018', 'ffd060'], 1.7), (dict(sat=(0, 1)), ['060404', '1c1614', '443832', '8c7460'], 1.1)]),
    'netherspight': ('netherdrake', [(dict(hue=(236, 290), sat=(.2, 1)), ['082c4c', '1c7c9c', '58c8d8', 'b8fcff'], 1.2), (dict(hue=(140, 235), sat=(.1, 1)), ['0c2054', '2c64ac', '68acdc', 'c8f4ff'], 1.3)]),
    'spider_coldmist': ('spider', [(MARK, ['4c94c8', 'a4e4ff', 'ffffff'], 1.2), (SHELL, ['103c70', '2c84c8', '64c0f0', 'd0f8ff'], 1.9), (dict(val=(.02, 1)), ['1c4c80', '4c9cd4', 'a0dcf8'], 1.4)]),
    'hyakkis': ('spider', [(MARK, ['684751', '886872', '9e8b92'], 1.2), (SHELL, ['251e1b', '514539', '726354', '928479'], 1.9), (dict(val=(.02, 1)), ['2f2420', '5b4c42', '85766a'], 1.4)]),
    'bat_shadow': ('bat', [(dict(hue=(340, 30), sat=(.45, 1)), ['040408', '14121c', '2c2838', '585068'], 1.7), (dict(sat=(0, .45)), ['040406', '18161e', '3c3848'], 1)]),
    'shadikkith': ('bat', [(dict(hue=(340, 30), sat=(.45, 1)), ['3c2444', '94708c', 'd8acc0', 'ffe4ec'], 1.7), (dict(sat=(0, .45)), ['241c2c', '6c6078', 'bcb0c8'], 1.1)]),
    'spectralcharger': ('mount_bones', [(dict(hue=(215, 245), sat=(.5, 1)), ['1c0830', '4c2874', '8c5cb8'], 1), (dict(hue=(15, 60), sat=(.45, 1)), ['20281c', '586850', '98a88c'], 1), (dict(hue=(15, 60), sat=(.05, .449)), ['4c5450', '98a49c', 'e0ece0'], 1)]),
    # Naxxramas: Anub'Rekhan in royal blue and salmon, Loatheb straw and tan, Sapphiron deep blue; its crypt fiends, bats, spiders and dead.
    'anubrekhan': ('anubarak', [(dict(hue=(80, 225), sat=(.2, 1)), ['04061c', '16206c', '3040bc', '6c8cf0'], 1.7), (dict(hue=(20, 79), sat=(.12, 1)), ['3c1408', '984424', 'e08050', 'ffc498'], 1.15)]),
    'lothebb': ('boglurker', [(dict(hue=(40, 130), sat=(.25, 1)), ['1c1004', '5c4014', '9c7430', 'd8b468'], 1.5), (dict(hue=(321, 350), sat=(.2, .62)), ['2c1808', '7c5028', 'ac7c48', 'd0a470'], .8), (dict(hue=(290, 350), sat=(.4, 1)), ['3c0810', '902430', 'd8542c', 'ffa050'], 1.15)]),
    'saphiron': ('frostwyrm', [(dict(hue=(90, 230), sat=(.03, 1)), ['060a28', '182c78', '3c5cbc', '88b4f0'], 1.8), (dict(hue=(0, 89), sat=(.02, .4)), ['0c1434', '344c8c', '7c98cc', 'd4e4fc'], 1.15)]),
    'cryptfiend_teal': ('cryptfiend', [(dict(hue=(235, 300), sat=(.25, 1)), ['04181c', '0c4c50', '1c8078', '68c4ac'], 1.1)]),
    'cryptfiend_red': ('cryptfiend', [(dict(hue=(235, 300), sat=(.25, 1)), ['1c0410', '5c1030', '98204c', 'd06c80'], 1.1), (dict(hue=(235, 300), sat=(.02, .25)), ['3c281c', '9c7450', 'd8ac7c', 'f8dcb4'], 1)]),
    'fleshgiant_stitched': ('fleshgiant', [(dict(hue=(220, 300), sat=(.2, 1)), ['100c08', '3c2c1c', '64502f', '94784c'], 1), (dict(hue=(0, 45), sat=(0, .5)), ['1c180c', '58503c', '9c9068', 'dcd0a0'], 1)]),
    'naxxknight': ('trialknight', [(dict(hue=(345, 40), sat=(.6, 1), val=(.3, 1)), ['083048', '2094c0', '80e0f8', 'f0ffff'], 1.05), (dict(sat=(0, .55)), ['141014', '443a40', '80706c', 'd0c0b4'], 1.45)]),
    'gargoyle_stoneskin': ('gargoyle', [(dict(hue=(190, 260), sat=(.02, 1)), ['14243c', '4c7898', '98c0d4', 'e4f4f8'], 1.55)]),
    'grub_green': ('grub', [(dict(hue=(15, 65), sat=(.35, 1)), ['082008', '186c1c', '34a434', '98e070'], 1)]),
    'bat_frenzied': ('bat', [(dict(hue=(340, 30), sat=(.45, 1)), ['240c18', '843850', 'd86c80', 'ffb4b8'], 1.7), (dict(sat=(0, .45)), ['100c14', '3c3040', '74606c'], 1)]),
    'lurker_violet': ('spiderlurker', [(dict(hue=(0, 360), sat=(.02, 1)), ['14041c', '501460', '943094', 'd878cc'], 1.1)]),
    # Zul'Gurub's trolls, from the Drakkari's bodies: sea-blue skin, in blood red (Blood Drinkers), bronze (Axe Throwers), brown and yellow (Hakkari Priests).
    'gurubashi': ('drakkari', [(TROLL, SEA, .68), (VIOLET, ['1c0404', '6c1410', 'b02c20', 'e06c48'], 1.5), (TEAL, ['3c1008', '9c3c18', 'e09048'], 1.1)]),
    'gurubashaxe': ('drakkari', [(TROLL, SEA, .68), (VIOLET, ['1c1008', '5c3c1c', '986c34', 'd0a45c'], 1.6), (TEAL, ['482808', 'c08020', 'ffd060'], 1.15)]),
    'hakkaripriest': ('drakkarioracle', [(TROLL, ['0c2830', '24707c', '58b0b0', 'a8e4d8'], .68), (CLOAK, ['1c1006', '4c3010', '7c5220', 'ac7c38'], .95), (RUST, ['280c08', '6c1c18', 'a03828'], 1), (GILT, ['4c3c08', 'c0a420', 'f8ec78'], 1.1)]),
    'venoxis': ('drakkarioracle', [(TROLL, ['0c1c14', '2c5c3c', '5c9464', 'a4d49c'], .68), (CLOAK, ['060a08', '14261c', '2c4c30', '5c8848'], .95), (RUST, ['040605', '10201a', '2c5040'], 1), (GILT, ['1c4008', '64b41c', 'ccff60'], 1.1)]),
    'marlii': ('drakkarioracle', [(TROLL, ['102428', '2c5c60', '5c9490', 'a4ccc0'], .68), (CLOAK, ['08060c', '1c1426', '382850', '64487c'], .95), (RUST, ['08060c', '241838', '503470'], 1), (GILT, ['2c3808', '88a01c', 'd4e44c'], 1.1)]),
    'thekall': ('drakkarioracle', [(TROLL, ['142c3c', '40788c', '84b4c0', 'cce8e8'], .8), (CLOAK, ['240c04', '7c3808', 'd07018', 'f8a83c'], 1), (RUST, ['0c0604', '2c140c', '5c2c14'], 1), (GILT, ['501404', 'c03810', 'f88030'], 1.1)]),
    'hazzarah': ('drakkarioracle', [(TROLL, ['142440', '40649c', '7ca0cc', 'c4dcf0'], .68), (CLOAK, ['0c0c20', '24244c', '444480', '7474b0'], .95), (RUST, ['300806', '901c14', 'd04c30'], 1.1), (GILT, ['4c2008', 'b8641c', 'f4b04c'], 1.1)]),
    'renatakki': ('drakkari', [(TROLL, ['10244c', '386cb0', '70a4dc', 'c0e0fc'], .68), (VIOLET, ['06081c', '142050', '2c4490'], 1.3), (TEAL, ['3c0606', 'b01c14', 'f05c38'], 1.1)]),
    'gurubashberserker': ('diretroll', [(dict(hue=(290, 345), sat=(.3, 1)), ['1c0c20', '542048', '843c6c'], 1), (dict(sat=(.02, .3), val=(.3, 1)), ['101c24', '34505c', '5c8090', '94b8c0'], .68), (dict(hue=(345, 20), sat=(.5, 1)), ['201008', '5c3818', '9c6c30'], 1)]),
    'grilek': ('diretroll', [(dict(hue=(290, 345), sat=(.3, 1)), ['0c2008', '30601c', '6ca034'], 1), (dict(sat=(.02, .3), val=(.3, 1)), ['161c0e', '48563a', '7c8e60', 'bccc98'], .72)]),
    'jeklikk': ('terrorfiend', [(dict(hue=(90, 150), sat=(.35, 1)), ['060c10', '16303a', '305c64', '64a49c'], 1.05), (dict(hue=(20, 60), sat=(.2, 1)), ['0c0a10', '2c2834', '64586c'], 1)]),
    # Its serpents, raptors and winged serpents; Gahz'ranka.
    'sonofhakkar': ('windserpent', [(dict(hue=(85, 170), sat=(.3, 1)), ['300404', '9c1010', 'e03020', 'ff8c60'], 1.4), (dict(hue=(35, 84), sat=(.2, 1)), ['3c1408', 'b08c60', 'e8dcac', 'fff8d8'], 1.05)]),
    'soulflayer': ('windserpent', [(dict(hue=(85, 170), sat=(.3, 1)), ['060a18', '1c2c54', '3c5890', '88a8d4'], 1.35), (dict(hue=(35, 84), sat=(.2, 1)), ['0c1018', '3c4c68', '7488a8'], 1)]),
    'serpent_razzashi': ('serpent', [(dict(hue=(140, 200), sat=(.2, 1)), ['101408', '3c4820', '6c7c3c', 'a4b068'], 1.6), (dict(hue=(0, 42), sat=(.7, 1)), ['200c06', '6c2c14', 'a85028', 'd88850'], 1)]),
    'raptor_razzashi': ('raptor', [(dict(hue=(270, 330), sat=(.12, 1)), ['200406', '78181a', 'b8382c', 'e87c58'], 1), (dict(hue=(170, 269), sat=(.2, 1)), ['041c24', '146478', '48b0b4'], 1.1)]),
    'gahzranka': ('akumei', [(dict(sat=(0, .2)), ['101c08', '486024', '90b04c', 'dcf09c'], 1.05), (dict(hue=(15, 50), sat=(.3, 1)), ['3c4818', 'a0b050', 'f0f4b0'], 1.1)]),
    # Ahn'Qiraj: Ossirian blue and gold; Viscidus; the hives' colours, by the Ruins and the Temple.
    'ossiriann': ('anubisath', [(dict(hue=(150, 215), val=(0, .5)), ['061c38', '105494', '2c90cc', '88dcf0'], 1.6), (dict(hue=(25, 60), sat=(.35, 1)), ['6c3c08', 'e0a020', 'fff080'], 1.15)]),
    'viscidius': ('ooze', [(dict(hue=(80, 150), sat=(.4, 1)), ['04382c', '10906c', '40d0a0', 'a8f4dc'], .8), (dict(hue=(40, 79), sat=(.1, 1)), ['4c3c14', 'c4a858', 'fff0b8'], 1.1)]),
    'ooze_flesh': ('ooze', [(dict(hue=(80, 150), sat=(.4, 1)), ['0a100c', '26382c', '4c6450', '88a084'], .95)]),
    'reaver_green': ('silithidreaver', [(HIVE, ['041c18', '0c7c64', '28c89c', '9cf4d0'], 1), (dict(hue=(12, 45), sat=(.3, 1)), ['3c2814', '9c7848', 'dcc494'], 1)]),
    'reaver_yellow': ('silithidreaver', [(HIVE, ['3c2804', 'b88c08', 'f0c81c', 'fff08c'], 1), (dict(hue=(12, 45), sat=(.3, 1)), ['3c1008', 'a03018', 'e07048'], 1)]),
    'silithid_brown': ('silithid', [(COMB, ['200e0a', '643828', '9c6850', 'd4a890'], 1), (dict(hue=(200, 260), sat=(.3, 1)), ['0c0606', '241410', '442820'], 1)]),
    'silithid_teal': ('silithid', [(COMB, ['04201c', '0c7468', '30b8a4', 'a0f0e0'], 1), (dict(hue=(200, 260), sat=(.3, 1)), ['040808', '101c1c', '243c38'], 1)]),
    'silithid_red': ('silithid', [(COMB, ['28060a', '84182c', 'c43848', 'f08c84'], 1), (dict(hue=(200, 260), sat=(.3, 1)), ['0c0406', '240c10', '401820'], 1)]),
    'wasp_white': ('silithidwasp', [(MINT, ['1c1c20', '74747c', 'b8b8bc', 'f4f4f4'], 1), (COMB, ['28343a', 'a8d0cc', 'ecfcf4'], 1.1)]),
    'wasp_violet': ('silithidwasp', [(MINT, ['1c0420', '5c1450', '983078', 'd878ac'], 1)]),
    'wasp_brown': ('silithidwasp', [(MINT, ['1c0e06', '5c3c20', '986c40', 'd0a878'], 1), (COMB, ['0c2c24', '509c80', 'b8ecd0'], 1.1)]),
    'scorpid_grey': ('scorpid', [(dict(hue=(260, 330), sat=(.12, 1), val=(.7, 1)), ['3c3c3c', '6c7068', 'a8a89c', 'dcd8cc'], .95), (dict(hue=(240, 330), sat=(.12, 1)), ['200806', '902010', 'e04820'], 1.3)]),
    'scarab_pink': ('scarab', [(dict(hue=(345, 20), sat=(.6, 1)), ['3c0428', '901464', 'd83ca0'], 1), (dict(hue=(150, 230)), ['16161e', '484858', '84849c', 'c4c4d8'], 1.3)]),
    'grub_feeder': ('grub', [(dict(hue=(25, 60), sat=(.4, 1)), ['1c1010', '5c4440', '907470', 'c8aca0'], .95)]),
    # The old world's raids: Baron Geddon white-hot, Razorgore's orange wings, Broodlord's paler plate, the three black drakes of Blackwing Lair, Onyxia's warders in red plate.
    'geddonn': ('golemling', [(dict(hue=(0, 58), sat=(.55, 1)), ['8c2002', 'd84e06', 'f88010', 'ffb838'], .9), (dict(sat=(0, .55), val=(0, .75)), ['1c0c06', '6c3c14', 'c08838'], 1.1)]),
    'razorgorr': ('talonwing', [(dict(hue=(0, 30), sat=(.7, 1), val=(.3, 1)), ['3c0e08', '96280f', 'c84a1c', 'e07c40'], 1.0), (dict(val=(0, .3)), ['080504', '1e1410', '4c3428'], 2.2)]),
    'lashlayar': ('talonguard', [(dict(hue=(290, 345), sat=(.3, 1)), ['1c0812', '48142a', '782a46', 'a85a70'], 1.15), (dict(hue=(15, 50), sat=(.2, .7), val=(.4, 1)), ['281810', '5c3c28', '94684a', 'c89c78'], .95)]),
    'firemawe': ('drake', [(dict(hue=(0, 60), sat=(0, .74), val=(.45, 1)), ['5c1004', 'a82808', 'd84410', 'f07428'], .85), (dict(hue=(35, 70), sat=(.2, .7)), ['3c1406', '8c3c14', 'c87034'], 1.0), (dict(sat=(.3, 1)), ['060405', '1a1012', '4a2420', 'a04028'], 1.15)]),
    # Northrend's dungeons' coats: the Nexus's crystal frayer and keeper, Azjol-Nerub's cave beast, Volkhan's slag, the Oculus's azure drakes, Krystallus's shardlings.
    'frayer_crystal': ('frayer', [
        (dict(hue=(70, 260), sat=(.08, 1), val=(0, .35)), ['06302c', '14746c', '3cb8a4'], 2.0), (dict(hue=(70, 260), sat=(.08, 1)), ['0c5c58', '38b4a4', 'a0f4dc', 'f0fffa'], 1.0)]),
    'treant_crystal': ('treant', [(dict(), ['101c38', '3c5c94', '86b0e0', 'e4f6ff'], 1.25)]),
    'fungalgiant_cave': ('fungalgiant', [
        (dict(hue=(265, 340), sat=(.12, 1), val=(.45, 1)), ['3a140c', 'a8443c', 'e88074'], 1.0), (dict(hue=(265, 340), sat=(.12, 1)), ['3c1020', 'a04860', 'e08c98'], 1.8),
        (dict(hue=(200, 264), sat=(.1, 1)), ['241208', '6c4024', 'a87848', 'd0a878'], 1.1), (dict(hue=(150, 199), sat=(.1, .75)), ['2c1a0c', '7c5430', 'b88c58'], 1.2)]),
    'rockelemental_slag': ('rockelemental', [(dict(sat=(0, .42)), ['070608', '1c1a1e', '3c3a40', '7a7478'], .8), (dict(hue=(10, 60), sat=(.42, 1), val=(0, .5)), ['c03008', 'ff7020', 'ffb050'], 2.0)]),
    'drake_azure': ('drake', [(dict(sat=(.18, 1)), ['04101c', '144a7c', '3c9cd8', 'b0ecff'], 1.1)]),
    'shardling': ('giant', [(dict(), ['140a06', '4c2814', '945028', 'e8a050'], 1.0)]),
    # Frostmourne's ghosts (the Halls of Reflection): the footman steel blue, the mage dark blue edged pale gold, the priest sea-green.
    'spectralfootman': ('crusader', [(dict(), ['06141e', '1c4a62', '5c9cb4', 'c8f4ff'], 1.1)]),
    'phantommage': ('argentpriest', [
        (dict(hue=(20, 62), sat=(.4, 1)), ['1c2418', '6c7c4c', 'c8d490'], 1.1), (dict(), ['040c18', '16304c', '4478a0', 'a8dcf4'], .85)]),
    'ghostlypriest': ('bloodelfcaster', [
        (dict(hue=(25, 62), sat=(.4, 1)), ['0c2c14', '4c8c50', 'c0f4a8'], 1.1), (dict(), ['061a18', '1c5c58', '5cb4a0', 'd4fff0'], 1.2)]),
    # Outland's dungeons. Quagmirran: the bog lord in moss and mud, no violet; the Black Stalker: a strider gone black and lime.
    'quagmirran': ('fungalgiant', [
        (dict(hue=(265, 340), sat=(.12, 1)), ['14180c', '4a5226', '8c8f4c', 'c8c98c'], 1.1),
        (dict(hue=(200, 264), sat=(.1, 1)), ['141c1c', '48605a', '86a091', 'c2d2b8'], 1),
        (dict(hue=(150, 199), sat=(.1, .75)), ['10160e', '34442c', '5c6e46', '8c9c6a'], 1.1)]),
    'blackstalker': ('marshstrider', [
        (dict(hue=(150, 200), sat=(.2, 1), val=(0, .62)), ['08080c', '22242c', '4c5058'], 1.1),
        (dict(hue=(150, 200), sat=(.2, 1), val=(.62, 1)), ['3a5a14', '86b428', 'c8f060'], .95),
        (dict(hue=(330, 30), sat=(.2, 1)), ['4a0a50', 'b030c0', 'f090ff'], 1.2)]),
    # Stitches: the abomination in raw pink flesh, no plague green.
    'stitches': ('abomination', [
        (dict(hue=(75, 160), sat=(.45, 1)), ['3a0a10', '8a2430', 'c04a54'], .9),
        (dict(hue=(250, 345), sat=(.03, .35), val=(.25, 1)), ['2a1218', '8a5058', 'd8a09c', 'f2cabd'], 1)]),
    # King Bangalash: a white tiger, black-striped.
    'bangalash': ('tiger', [(dict(hue=(5, 45), sat=(.3, 1), val=(.3, 1)), ['20242c', '9aa2ae', 'eef2f8', 'ffffff'], 1.12)]),
    # Son of Arugal: slate-blue hide, ochre wraps.
    'arugalson': ('worgen', [
        (dict(hue=(205, 250), sat=(.2, 1)), ['0a0e16', '2c3c54', '5c7696', '92a8c0'], 1.25),
        (dict(hue=(255, 300), sat=(.35, 1), val=(0, .55)), ['1c1608', '6a5a24', 'a89240'], 1.7)]),
    # Fozruk: pale blue-grey stone under bright moss.
    'fozruk': ('giant', [
        (dict(sat=(0, .3), val=(.22, 1)), ['2c343c', '66727e', '98a4ae', 'ccd4da'], .95),
        (dict(hue=(60, 110), sat=(.4, 1)), ['1a2c08', '46701a', '7aa038'], .9)]),
    # King Mosh: tan and brown, dark back, a yellow-green belly.
    'mosh': ('trex', [
        (dict(hue=(345, 28), sat=(.5, 1), val=(.3, 1)), ['140e08', '40301c', '6e5434', '9a7c50'], .85),
        (dict(hue=(28, 60), sat=(.1, .5), val=(.45, 1)), ['3a3414', '8a7e3a', 'c4b660', 'dcd48a'], .95)]),
    # Vagash: near-black indigo fur.
    'vagash': ('yeti', [
        (dict(hue=(190, 250), val=(0, 1)), ['0a0a14', '23233a', '45456a', '6a6a92'], .62),
        (dict(sat=(0, .12), val=(.6, 1)), ['0a0a14', '23233a', '45456a', '6a6a92'], .62)]),
    # Margol: dark olive-grey hide, smoky grey plates.
    'margol': ('thunderlizard', [
        (dict(hue=(190, 240), sat=(.15, 1)), ['0c0e0c', '2c322c', '565c4c', '86886c'], 1.1),
        (dict(hue=(140, 189), sat=(.25, 1)), ['2a3440', '6c7c8c', 'aebccc', 'e2eaf0'], 1)]),
    # Arikara: scarlet and orange, a golden belly.
    'arikara': ('windserpent', [
        (dict(hue=(85, 170), sat=(.3, 1)), ['3a0604', 'b02410', 'f0601c', 'ffc050'], 1.35),
        (dict(hue=(35, 84), sat=(.2, 1)), ['4a2606', 'c07818', 'f6c04a', 'ffe8a0'], 1.1)]),
    # Arra'chea: a dark umber-grey kodo.
    'arrachea': ('kodo', [(dict(hue=(10, 45), sat=(.3, 1)), ['120e0c', '3c322c', '6c5c50', '98867a'], .95)]),
    # Brumeran: storm-blue hide, pale ice wings.
    'brumeran': ('chimaera', [
        (dict(hue=(20, 55), sat=(.5, 1), val=(.45, 1)), ['3a5a74', '86b4c8', 'c8e8e8', 'f0fcf8'], 1),
        (dict(hue=(340, 19), sat=(.3, 1)), ['0c1a34', '24487c', '4a82b8', '9ccce4'], 1.7),
        (dict(hue=(200, 260), sat=(.2, 1)), ['0e1c38', '2a5488', '5a98c8', 'b0dcf0'], 1.9)]),
    # Oakenscowl: red-orange bark, mossed green where the light catches it.
    'oakenscowl': ('treant', [
        (dict(hue=(35, 75), sat=(.2, 1), val=(.62, 1)), ['0c2a0c', '1c6420', '3c9c34', '8cd05c'], 1),
        (dict(hue=(35, 75), sat=(.2, 1)), ['200804', '7a2c10', 'c85a24', 'f0a060'], 1.05)]),
    # The eagles: brown with a white head (Imperial Eagle; atlas.mjs rareeagle:head,neck_2,neck_1,jaw), dark all over (Goretalon Roc), black with oil (Oil-covered Hawk).
    'eagle_imperial': ('rareeagle', [(dict(FEATHER, part=1), ['6c6058', 'c4b8ac', 'f4ece4'], 1.2), (FEATHER, ['0a0604', '24160e', '3e2818', '5c4028'], 1)]),
    'eagle_goretalon': ('rareeagle', [(FEATHER, ['080404', '1c0f0a', '321c10', '4c3018'], 1)]),
    'eagle_oiled': ('rareeagle', [(FEATHER, ['040406', '101014', '24242c', '4c4c58'], 1)]),
    # The Agam'ar: rust, blue-black bristles. Mana wyrms: teal (Arcane Wyrm), violet and magenta (Phase Hunter).
    'warboar': ('rarewarboar', [(dict(hue=(5, 40), sat=(.35, 1)), ['1c140c', '58401f', '8a6638', 'b08c58'], .95)]),
    'manawyrm_arcane': ('manawyrm', [(dict(WYRM, sat=(.2, .56)), ['083848', '147c90', '48c0c0'], .8), (dict(WYRM, val=(0, .8)), ['041c30', '084c78', '1080a4'], 1.1), (WYRM, ['0c7888', '20b4b4', '9cf0e0'], .8)]),
    'manawyrm_phase': ('manawyrm', [(dict(WYRM, sat=(.2, .56)), ['1c1040', '40287c', '7448b4'], .8), (dict(WYRM, val=(0, .88)), ['140c2c', '342468', '5c3ca8'], 1), (WYRM, ['5c1c94', 'a828c8', 'f070ff'], .85)]),
    # Besseleth: orange and black, a lime mark (the spiky spider, as the Deepmoss are).
    'besseleth': ('spiderlurker', [(LEG, ['200c04', '943408', 'e06818', 'ffb050'], 1.05), (CREAM, ['6c2c08', 'e08c38', 'ffe0a0'], 1), (MAW, ['2a4408', '7ab018', 'c0f040'], 1.3), (HOOK, BLACK, 1.1)]),
    # The spiders' coats, one a zone: Wildthorn grey (Ashenvale), Darkfang orange, Cliff Lurker red and black; the widows' pale (Witherbark),
    # amber (Leech Stalker), green (Darkmist), blue glass (Spire Spider, Glassweb), ember (Trapdoor Crawler); tarantulas orange (Forest Spider), molten.
    'lurker_lime': ('spiderlurker', [(LEG, ['183004', '4c8c08', '8cd01c', 'd4ff60'], 1.05), (CREAM, ['2c5008', '78b01c', 'e8f4a0'], 1), (HOOK, BLACK, 1.1)]),
    'lurker_grey': ('spiderlurker', [(LEG, ['101414', '383e3a', '666c62', '9c9c8c'], 1.05), (CREAM, ['302824', '74685c', 'b8ac98'], 1), (HOOK, BLACK, 1.1)]),
    'lurker_orange': ('spiderlurker', [(LEG, ['200c04', '9c3408', 'e06014', 'ff9c40'], 1.05), (CREAM, ['6c2408', 'dc7c2c', 'ffd890'], 1), (HOOK, BLACK, 1.1)]),
    'lurker_red': ('spiderlurker', [(LEG, ['080404', '280a06', '641808', 'a83c14'], 1.05), (CREAM, ['1c0a08', '782014', 'e89880'], 1), (HOOK, BLACK, 1.1)]),
    'spider_pale': ('spider', [(MARK, ['1c4c50', '4c8c8c', 'b0dcd0'], 1.1), (SHELL, ['242838', '5c607c', 'a0a4b8', 'e4e8f0'], 1.6)]),
    'spider_amber': ('spider', [(MARK, ['6c3408', 'd89030', 'ffdc80'], 1.2), (SHELL, ['341408', '94481c', 'd08038', 'f8c880'], 1.7)]),
    'spider_green': ('spider', [(MARK, ['4c5c08', 'b4c828', 'f0ff80'], 1.2), (SHELL, ['081c06', '205414', '4c8c28', 'a8d468'], 1.55)]),
    'spider_glass': ('spider', [(MARK, ['5880b8', 'b0d8f8', 'f4ffff'], 1.2), (SHELL, ['101c48', '2c549c', '5c94d4', 'c0ecff'], 1.7)]),
    'spider_ember': ('spider', [(MARK, ['6c1804', 'e05808', 'ff9420'], .9), (SHELL, ['0c0806', '30180e', '603420', 'a47048'], 1.5)]),
    'tarantula_orange': ('tarantula', [(FURRED, ['481404', 'c04c0c', 'f48424', 'ffc060'], 1.5)]),
    'tarantula_lava': ('tarantula', [(dict(hue=(330, 40), sat=(.2, 1), val=(.3, 1)), ['4c0c00', '9c2c00', 'd05c04', 'f09c20'], 1.1), (dict(), ['080404', '1c100c', '38241c'], 1.6)]),
    # Murkdeep: bright blue, yellow fins.
    'murkdeep': ('murloc', [
        (dict(hue=(75, 190), sat=(.3, 1)), ['0a2a5a', '1c74c0', '3cb8ec', 'a4f0fc'], 1.15),
        (dict(hue=(345, 74), sat=(.75, 1), val=(.5, 1)), ['7a4a04', 'dc9a14', 'ffd838', 'fff4a0'], 1)]),
    # Edana Hatetalon: fair skin, red hair, red and gold feathers.
    'edana': ('harpy', [
        (dict(hue=(200, 245), sat=(.12, .5), val=(.45, 1)), ['7a4a38', 'c88e70', 'ecc0a0', 'fce0c8'], 1),
        (dict(hue=(165, 225), sat=(.4, 1)), ['5a1206', 'b83412', 'e8782a', 'f8c860'], 1.05),
        (dict(hue=(226, 262), sat=(.4, 1)), ['2a0606', '7a1810', 'c03a1c'], 1.2)]),
    # Foe Reaper 4000: slate-blue overalls over the straw.
    'foereaper': ('harvestgolem', [
        (dict(hue=(48, 120), sat=(.08, .62)), ['10161c', '30424f', '527088', '86a2b4'], 1.05),
        (dict(hue=(15, 34), sat=(.4, 1)), ['0c0806', '30241c', '5c4838'], 1)]),
    # Ol' Sooty: soot-black, a pale muzzle.
    'sooty': ('bear', [(dict(hue=(8, 45), sat=(.42, 1)), ['06070a', '1c2028', '3a414e', '6c7686'], 1.05)]),
    # Maggot Eye: a rotting gnoll, dirty cream with raw sores.
    'maggoteye': ('gnoll', [
        (dict(hue=(5, 36), sat=(.5, 1), val=(.2, .62)), ['2a1014', '6a2a34', '94504c'], 1.2),
        (dict(hue=(20, 55), sat=(.3, 1)), ['1e1a0e', '4e4a2c', '84804e', 'b0a878'], .85)]),
    # Zaricotl: blue-black, red where the light catches the feathers.
    'zaricotl': ('vulture', [(dict(hue=(200, 260), sat=(.12, 1)), ['04060e', '14284a', '8a2020', 'e05038'], 1.7)]),
    # Volchan: a giant of molten rock under grey ash.
    'volchan': ('giant', [
        (dict(sat=(0, .3)), ['0c0302', '4a0c04', 'b82c06', 'ff8420'], .92),
        (dict(hue=(60, 110), sat=(.3, 1)), ['100e0c', '2c2826', '56504c', '8c8680'], .9)]),
    # The Deadwind ogre mages: slate skin, green cloth.
    'twinmage': ('ogremage', [
        (dict(hue=(205, 240), sat=(.3, 1)), ['0e1626', '263e60', '44648c', '7492b4'], .9),
        (dict(hue=(345, 10), sat=(.5, 1)), ['0a1c10', '1e4a2c', '3c7a48'], 1.1)]),
    # Sharptalon: bright royal blue, sea-green feathers.
    'sharptalon': ('hippogryph', [
        (dict(hue=(198, 240), sat=(.3, 1)), ['04081c', '0c2ca0', '2460f0', '68b4ff'], 1.3),
        (dict(hue=(150, 197), sat=(.3, 1)), ['043a3a', '0a8a80', '34d8a4', 'a8ffd4'], 1.15)]),
    # Zalazane: pale blue skin, orange-red and maroon cloth.
    'zalazane': ('trollhexer', [
        (dict(hue=(185, 215), sat=(.25, 1)), ['1c3c50', '4c88a8', '8cc0d8', 'cce6ee'], 1.05),
        (dict(hue=(345, 15), sat=(.5, 1)), ['240810', '6a1c1c', 'd83a18', 'ff7a38'], 1.1)]),
    # Emberstrife: black-red scales, burning orange wings.
    'emberstrife': ('wyrm', [
        (dict(hue=(0, 25), sat=(.3, 1), val=(0, .5)), ['0a0203', '3a0c0a', '80200f'], 1.7),
        (dict(hue=(5, 35), sat=(.6, 1), val=(.5, 1)), ['7a1c04', 'e05408', 'ff9a28', 'ffd070'], 1)]),
    # Deathclasp: crimson shell, bone white where it's worn.
    'deathclasp': ('scorpid', [(dict(hue=(255, 345)), ['140204', '560a10', '962420', 'd8a890'], .9)]),
    # Azuregos: blue scales, white wings, a lilac belly.
    'azuregos': ('wyrm', [
        (dict(hue=(0, 28), sat=(.3, 1), val=(0, .5)), ['040a20', '1a3a98', '4478dc', '94bcf4'], 1.8),
        (dict(hue=(5, 30), sat=(.6, 1), val=(.5, 1)), ['3c58a0', '9cb4e4', 'dce8fa', 'ffffff'], 1),
        (dict(hue=(29, 60), sat=(.3, 1)), ['2c2c5c', '8484c0', 'ccc6ec'], 1.2)]),
    # Lord Banehollow: grey-mauve skin, black plate edged in gold, crimson wings.
    'banehollow': ('dreadlord', [
        (dict(hue=(265, 310), sat=(.5, 1)), ['24040e', '801238', 'd03c68'], 1.3),
        (dict(hue=(165, 205), sat=(.2, 1), val=(.45, 1)), ['3a2a10', '94702c', 'dcb868'], 1),
        (dict(hue=(165, 215), sat=(.2, 1), val=(0, .45)), ['08060a', '2a1c24', '54384a'], 2),
        (dict(hue=(235, 264), sat=(.1, .45)), ['1e1626', '4e4258', '8a7a92'], 1)]),
    # Balnazzar: ashen skin, violet wings, plate edged in burnished orange.
    'balnazzar': ('dreadlord', [
        (dict(hue=(265, 310), sat=(.5, 1)), ['18042a', '5a0c94', 'a43ce0'], 1.3),
        (dict(hue=(165, 205), sat=(.2, 1), val=(.45, 1)), ['4a2408', 'b46a1c', 'f4ac50'], 1),
        (dict(hue=(165, 215), sat=(.2, 1), val=(0, .45)), ['08040c', '241030', '4c2468'], 2),
        (dict(hue=(235, 264), sat=(.1, .45)), ['16141c', '46424e', '827e8a'], 1)]),
    # Mutanus: a corpse-white murloc, red fins.
    'mutanus': ('murloc', [
        (dict(hue=(75, 190), sat=(.3, 1)), ['2c3036', '6c7278', 'a6aaaa', 'd6d2ca'], 1),
        (dict(hue=(20, 74), sat=(.7, 1), val=(.5, 1)), ['5a0a08', 'c02018', 'f04a30'], 1)]),
    # The Shade of Eranikus: a green dragon gone pale as mist.
    'eranikus': ('wyrm', [
        (dict(hue=(0, 28), sat=(.3, 1), val=(0, .5)), ['04180c', '14582e', '3ca060', '98e4a8'], 1.8),
        (dict(hue=(5, 30), sat=(.6, 1), val=(.5, 1)), ['0c4424', '38a060', '88e4a0', 'd8ffdc'], 1),
        (dict(hue=(29, 60), sat=(.3, 1)), ['1c3c20', '80b070', 'd8f0b0'], 1.2)]),
    # Somnus: leaf-green scales, yellow wings with orange at their edges.
    'somnus': ('wyrm', [
        (dict(hue=(0, 28), sat=(.3, 1), val=(0, .5)), ['041206', '14481c', '34883a', '80c860'], 1.7),
        (dict(hue=(5, 30), sat=(.6, 1), val=(.5, 1)), ['8a3a08', 'e08a20', 'fcd050', 'fff0a0'], 1),
        (dict(hue=(29, 60), sat=(.3, 1)), ['3a3a10', '98983c', 'dcdc80'], 1.2)]),
    # Northrend's (Steve, 2026-12-23), after their Wrath pictures. Old Crystalbark: grey-brown bark, violet leaves and lilac crystal.
    'crystalbark': ('treant', [
        (dict(hue=(160, 210), sat=(.2, 1)), ['7a2a9c', 'd878f4', 'ffe0ff'], 1),
        (dict(val=(0, .42)), ['0e0a14', '4a1c7c', '7c34b8', 'a45ce0'], 1.9),
        (dict(), ['2a2024', '6c5a5c', 'a8948c', 'd4c4ba'], 1)]),
    # Perobas: grey fur, brown leather.
    'perobas': ('worgen', [
        (dict(hue=(205, 250), sat=(.2, 1)), ['14161a', '4a4e56', '868c94', 'c4c8cc'], 1.35),
        (dict(hue=(255, 300), sat=(.35, 1), val=(0, .55)), ['1e1008', '6a3c1c', 'a86c38'], 1.6)]),
    # Thel'zan: violet robes, pale bone, dull gold.
    'thelzan': ('araj', [
        (dict(hue=(330, 14), sat=(.5, 1)), ['140c28', '46327c', '8068b8'], 1),
        (dict(hue=(15, 55), sat=(.05, .45), val=(.4, 1)), ['3a4430', '98a47c', 'd8dcb8', 'f4f4dc'], 1),
        (dict(hue=(190, 230), sat=(.4, 1)), ['0a3a4c', '30a8b8', 'b0f4f4'], 1)]),
    # Ursoc: raw red-brown hide.
    'ursoc': ('bear', [(dict(hue=(8, 45), sat=(.2, 1)), ['1c0606', '5c1a14', '943428', 'c0644c'], 1.15)]),
    # Drakuru: teal skin, brown plate, an orange crest.
    'drakuru': ('mossflayer', [
        (dict(hue=(8, 24), sat=(.55, 1), val=(.35, 1)), ['7a2008', 'd85c1c', 'ffa04c'], 1.3),
        (dict(hue=(60, 130), sat=(.3, 1)), ['3c1c0c', '7c4424', 'b07848'], 1),
        (dict(hue=(25, 59), sat=(.08, .5), val=(.2, .85)), ['04201e', '125048', '2c8878', '6cc0a8'], 1.1)]),
    # King Krush: leaf green, dark-striped, a pale belly.
    'krush': ('trex', [
        (dict(hue=(345, 28), sat=(.5, 1), val=(.3, 1)), ['0c2004', '2c5c0c', '62981c', 'a4cc3c'], .95),
        (dict(hue=(28, 60), sat=(.1, .5), val=(.45, 1)), ['5c5c34', 'a8a870', 'dcdcac', 'f0f0d0'], .95)]),
    # The Time-Lost Proto-Drake: tarnished gold, dusky pink wings.
    'timelost': ('drake', [
        (dict(hue=(8, 45), sat=(0, .62), val=(.42, 1)), ['4c241c', 'a4684c', 'd09c78', 'ecc8a4'], 1),
        (dict(hue=(340, 45), sat=(.4, 1)), ['1c1404', '7c5c0c', 'd0a01c', 'ffe060'], 1.6)]),
    # The Black Knight: black plate, red-lit.
    'blackknight': ('gravewarden', [
        (dict(hue=(255, 300), sat=(.2, 1)), ['08080c', '1e1e28', '3a3a48', '5c5c6c'], 1.3),
        (dict(hue=(80, 160)), ['16161c', '484854', '84848c'], .8),
        (dict(hue=(20, 60), sat=(.5, 1), val=(.5, 1)), ['5c0404', 'd81808', 'ff6030'], 1)]),
    # Vyragosa: turquoise scales, cream wings.
    'vyragosa': ('drake', [
        (dict(hue=(8, 45), sat=(0, .62), val=(.42, 1)), ['7c6c48', 'c8b88c', 'ecdcb4', 'fff8e0'], 1),
        (dict(hue=(340, 45), sat=(.4, 1)), ['04242c', '0c6c78', '28b4b8', '98f0e8'], 1.7)]),
    # Archavon: slate and frost-blue stone, no moss.
    'archavon': ('giant', [
        (dict(hue=(60, 110), sat=(.4, 1)), ['2c1c10', '6c5038', 'a88c68'], .9),
        (dict(val=(.12, 1)), ['0c1014', '38444c', '74868c', 'b4c4c4'], .95)]),
    # Outland's. Dimensius: void-violet, his bindings dark crimson and silver.
    'dimensius': ('voidwalker', [
        (dict(hue=(190, 290), sat=(.15, 1)), ['04020c', '1a1040', '44289c', 'a884ff'], 1),
        (dict(hue=(10, 60), sat=(.3, 1)), ['24040c', '78182c', 'c04858', 'f0d8dc'], 1)]),
    # Alzzin: green skin, rust-red fur and mane.
    'alzzin': ('satyr', [
        (dict(hue=(345, 9), sat=(.45, 1)), ['0e2014', '2e5638', '5e8a5c', '9cb88c'], 1.15),
        (dict(hue=(10, 50), sat=(.35, 1)), ['240c04', '7a3410', 'c4661e', 'f0a458'], 1.25)]),
    # Outland's guardians on its mobs' bodies: Boglash glowing white and indigo, Terokk black-plumed with a violet crest.
    'boglash': ('marshstrider', [
        (dict(hue=(165, 215), sat=(.15, 1)), ['0c1440', '2c54a8', '70c8f0', 'f0ffff'], 1.15)]),
    'terokk': ('arakkoa', [
        (dict(hue=(85, 185), sat=(.15, 1)), ['08060e', '1e1830', '40345c', '7c6ca0'], 1.1),
        (dict(hue=(10, 45), sat=(.6, 1), val=(.4, 1)), ['2c1060', '7838d0', 'c890ff', 'f0dcff'], 1)]),
    # Outland's hydras (Aku'mei's body) in marsh green, and its mobs' other coats, one a zone as WoW's.
    'hydra': ('akumei', [
        (dict(hue=(5, 45), sat=(.55, 1), val=(.3, 1)), ['3c2c08', '947018', 'd8b838', 'f4e890'], 1),
        (dict(sat=(0, 1)), ['0c1c10', '2c5230', '5c8c4c', 'a8c878'], 1)]),
    'eagle': ('rareeagle', [(dict(hue=(32, 60), sat=(.6, 1), val=(.45, 1)), ['7a4a10', 'd89820', 'ffd860'], 1), (dict(val=(.02, 1)), ['6c5c54', 'b8a08c', 'ecd8c0', 'fff6e8'], 1.5)]),  # (the Stormcrest Eagle's cream)
    'kobold_snow': ('kobold', [  # (the snobolds: a violet-pink muzzle, blue eyes, an olive shirt, icicles for wax)
        (dict(cells=[(2, 0), (2, 1), (3, 1), (2, 2)]), ['1c1826', '4a4258', '8a8098', 'c8c0d0'], 1.2), (dict(cells=[(4, 3)]), ['2c1c34', '5c4064', '94789c'], 1.2),
        (dict(cells=[(0, 0), (1, 0), (4, 1), (4, 2)]), ['4c3048', '94687c', 'd49cac', 'f0ccd4'], 1), (dict(cells=[(0, 2), (0, 3)]), ['3c78a8', '8cc8e8', 'd8f4ff'], 1.1),
        (dict(cells=[(6, 1)], hue=(5, 60), sat=(.4, 1)), ['0c3c74', '1c84d0', '74dcff'], 1), (dict(cells=[(3, 2), (4, 0)]), ['1c2010', '4c5428', '808a4c'], 1.6)]),
    'windroc_kaliri': ('windroc', [(dict(hue=(10, 42), sat=(.3, 1), val=(0, .85)), ['080a16', '1c2444', '3c4c80', '8c9cc8'], 1.15)]),
    'talbuk_tan': ('talbuk', [(dict(hue=(225, 300), sat=(.1, 1), val=(.2, 1)), ['2c1a10', '7c5030', 'bc8854', 'e8c898'], 1.1)]),
    'ravager_dark': ('ravager', [
        (dict(hue=(340, 25), sat=(.3, 1)), ['0c0a18', '2c2448', '564878', '9484b4'], 1.15)]),
    'warpstalker_red': ('warpstalker', [
        (dict(hue=(185, 218), sat=(.2, 1), val=(.38, 1)), ['400a0c', '902420', 'c84c34', 'f0a070'], 1),
        (dict(hue=(205, 245), sat=(.3, 1), val=(0, .5)), ['503808', 'b08418', 'e8c040', 'fce890'], 1.8)]),
    'bloodelf_green': ('bloodelf', [(dict(hue=(338, 14), sat=(.62, 1)), ['04180e', '0c4a30', '208058', '70c494'], 1.05)]),
    'bloodelfcaster_green': ('bloodelfcaster', [(dict(hue=(338, 12), sat=(.72, 1)), ['04180e', '0c4a30', '208058', '70c494'], 1.05)]),
    'netherdrake_black': ('netherdrake', [
        (dict(hue=(165, 215), sat=(.1, 1)), ['0c0c08', '2c2c1c', '6c6430', 'd8c070'], 1.05),
        (dict(hue=(215, 290), sat=(.2, 1)), ['1c1008', '6c3c0c', 'd88c20', 'ffd070'], 1)]),
    # Northrend's ordinary mobs who share a body with an older one (2026-12-23).
    # Sapphire wasps: deep blue shells, violet undersides.
    'sapphirewasp': ('silithidwasp', [
        (dict(hue=(120, 175), sat=(.15, 1)), ['040c2c', '1438a4', '3c7cf0', 'b8e0ff'], 1),
        (dict(hue=(5, 45), sat=(.35, 1)), ['2c1050', '7844b8', 'd0a4f4'], 1)]),
    # Ice elementals: clear pale ice, lit cyan inside.
    'iceelemental': ('rockelemental', [
        (dict(hue=(15, 55), sat=(.6, 1), val=(.7, 1)), ['1888b8', '50d8f4', 'dcffff'], 1),
        (dict(hue=(10, 60), sat=(.05, 1)), ['1c4c78', '4c8cbc', '8cc4e0', 'd8f4fc'], 1.1),
        (dict(val=(.08, 1)), ['0c1c44', '2c5c98', '78b4dc'], 1.4)]),
}
# The companions' whelpling coats (src/engine/companions.ts), the red whelp's hide and wings turned: written as whelp-<name>.webp.
RED = dict(hue=(335, 42), sat=(.42, 1))
WHELPS = {
    'azure': [(RED, ['0a1236', '1c4490', '3f8ae0', 'a8e0ff'], 1.15)],
    'emerald': [(RED, ['06240e', '14642a', '35ac46', 'b4f08a'], 1.15)],
    'nether': [(RED, ['04201c', '0c6a58', '2cc49c', 'b8ffe0'], 1.2)], # (the Netherwhelp's teal)
}

# The other companions' coats, each after its picture in the census of WoW's (docs/companions.md): pet-<name>.webp.
HIDE, STRIPE, FUR = dict(hue=(230, 345), sat=(.12, 1)), dict(hue=(140, 229), sat=(.15, 1)), dict(hue=(5, 60), sat=(.15, 1))
PETS = {
    'crimsonsnake': ('snake', [(dict(hue=(20, 60), val=(.3, 1)), ['3a0606', '9a1c14', 'd84430'], .9), (dict(sat=(0, .3)), ['200404', '7a1410', 'c03024'], 1)]),
    'dunmoroghcub': ('bear', [(FUR, ['0a0808', '2a2220', '54443c', '84705e'], 1)]),
    'mulgorehatchling': ('strider', [(dict(hue=(150, 260), val=(.3, 1)), ['3a1428', 'a03c70', 'e880ac', 'ffc4d8'], 1.1)]),
    'durotarscorpion': ('scorpid', [(dict(hue=(230, 345), sat=(.1, 1)), ['1c1206', '7a5414', 'd0a030', 'ffe48c'], 1)]),
    'hornedowl': ('owl', [(dict(), ['1c0c04', '7a3c10', 'd08030', 'f8d8a0'], 1)]),
    'sproutling': ('treant', [(dict(hue=(25, 75)), ['100c14', '3a3048', '6c5c80', 'a898b8'], 1)]),
    'razormaw': ('raptor', [(HIDE, ['3a1c04', 'b06a10', 'f0b030', 'ffe890'], 1.05), (STRIPE, ['3a1404', '7a3408', 'b85c14'], 1.1)]),
    'leaping': ('raptor', [(HIDE, ['0a1a1c', '1e4648', '3e7878', '90bcb4'], 1.05), (STRIPE, ['060a0c', '101c20', '28383c'], 1.1)]),
    'deviate': ('raptor', [(HIDE, ['2a0818', '7a1c40', 'c04468', 'f0a0ac'], 1.05), (STRIPE, ['14060e', '3c1028', '6a2044'], 1.1)]),
    'darting': ('raptor', [(HIDE, ['3a1004', 'b04410', 'f08030', 'ffc88c'], 1.05), (STRIPE, ['1a2024', '3c4a50', '6a7c84'], 1.1)]),
    'razzashi': ('raptor', [(HIDE, ['2c0404', '981410', 'd83c24', 'ffa080'], 1.05), (STRIPE, ['140404', '340c0c', '5c1c18'], 1.1)]),
    'ravasaur': ('raptor', [(HIDE, ['08200a', '1c6420', '44a834', 'b4e07c'], 1.05), (STRIPE, ['0a1408', '1c3014', '344c20'], 1.1)]),
    'gundrak': ('raptor', [(HIDE, ['081c34', '1c5c90', '44a4cc', 'b0e4f0'], 1.05), (STRIPE, ['3a1404', '9a4010', 'e07c28'], 1.1)]),
    'worgpup': ('worg', [(dict(sat=(0, .3), val=(.04, .8)), ['180c06', '5c3c24', 'a47c54', 'e0c09c'], 1.35)]),
    'smoulderweb': ('spider', [(dict(), ['0c2c4c', '3c88c0', '9cdcf4', 'f0ffff'], 1.9)]),
    'oozeling': ('ooze', [(dict(hue=(60, 160), sat=(.45, 1)), ['02180a', '0a4a1c', '1c7c30', '58b858'], 1)]),
    'smoky': ('gnomebot', [(dict(hue=(195, 290)), ['14140c', '3c3e28', '747450', 'b8b484'], 1.1)]),
    'strandcrawler': ('crab', [(dict(hue=(180, 260), sat=(.3, 1)), ['3a0a04', 'b83410', 'f47028', 'ffc080'], 1), (dict(hue=(200, 290)), ['5a2010', 'd07848', 'ffd0a0'], 1)]),
    'toothy': ('crocolisk', [(dict(hue=(20, 140)), ['1c1404', '6a5010', 'c09c28', 'f0dc80'], 1.3)]),
    'cobra': ('serpent', [(dict(hue=(130, 200), sat=(.2, 1)), ['0a1040', '2440a0', '4c80dc', 'a4c8ff'], 1.4)]),
    'murky': ('murloc', [(dict(hue=(75, 190), sat=(.3, 1)), ['0c2040', '2c62a8', '64a4dc', 'c4e4f8'], 1.05), (dict(hue=(345, 30), sat=(.75, 1), val=(.5, 1)), ['7a3404', 'e07c14', 'ffb838', 'ffe8a0'], 1)]),
    'blizzardbear': ('bear', [(FUR, ['3c5478', '9cb8d8', 'e0f0fc', 'ffffff'], 1.4)]),
    'goldenpig': ('boar', [(dict(), ['4a2804', 'b87808', 'ffc820', 'fff4a0'], 1.35)]),
    'spectraltiger': ('tiger', [(dict(hue=(5, 45), sat=(.3, 1), val=(.3, 1)), ['144878', '48a0e0', 'a8e4ff', 'f0ffff'], 1.05), (dict(sat=(0, .35), val=(.4, 1)), ['7cc0e8', 'd0f4ff', 'ffffff'], 1), (dict(), ['0c2c64', '1c5098', '3478c0'], 1.5)]),
    'frosty': ('whelp', [(dict(hue=(0, 60), sat=(.3, 1), val=(.62, 1)), ['1c5c84', '50b8e8', 'd8ffff'], 1), (RED, ['10141c', '3c4858', '7c90a4', 'd4e4ec'], 1.35)]),
}


def part(src, shape):
    """The texels of the bones atlas.mjs was asked for (`<mob>:head,jaw`), a little over their edges."""
    H, W = shape
    im = Image.new('L', (W, H))
    draw = ImageDraw.Draw(im)
    for t in json.loads(src.with_suffix('.part.json').read_text()):
        p = [(u * W, v * H) for u, v in t]
        draw.polygon(p, fill=255)
        draw.line(p + p[:1], fill=255, width=3)
    return np.asarray(im) > 0


def coat(src, rules):
    im = Image.open(src)
    a = np.asarray(im.convert('RGBA')).astype(float)
    rgb = a[..., :3]
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = np.where(mx > mn, mx - mn, 1)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    h = np.where(mx > mn, h, 0)
    hsv = (h, np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0), mx / 255)
    out = rgb.copy()
    done = np.zeros(mx.shape, bool)
    for which, stops, gain in rules:
        m = pick(hsv, **{k: x for k, x in which.items() if k != 'part'}) & ~done
        if which.get('part'): m &= part(src, mx.shape)
        out[m] = ramp(np.clip(hsv[2][m] * gain, 0, 1), stops)
        done |= m
    return Image.fromarray(np.dstack([out, a[..., 3]]).round().astype('uint8')).convert('RGB' if im.mode == 'RGB' else 'RGBA')


if __name__ == '__main__':
    folder, names = Path(sys.argv[1]), sys.argv[2:] or list(COATS)
    for n in [n for n in names if n in WHELPS] or ([] if sys.argv[2:] else WHELPS):
        coat(folder / 'whelp.webp', WHELPS[n]).save(OUT / f'whelp-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'whelp-{n}.webp').stat().st_size // 1024, 'KB')
    for n in [n for n in names if n in PETS] or ([] if sys.argv[2:] else PETS):
        mob, rules = PETS[n]
        coat(folder / f'{mob}.webp', rules).save(OUT / f'pet-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'pet-{n}.webp').stat().st_size // 1024, 'KB')
    for n in [n for n in names if n in COATS]:
        mob, rules = COATS[n]
        coat(folder / f'{mob}.webp', rules).save(OUT / f'g-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'g-{n}.webp').stat().st_size // 1024, 'KB')
