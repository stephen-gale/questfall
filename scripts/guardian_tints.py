#!/usr/bin/env python3
"""The rift guardians' coats (docs/guardians.md): a mob's own atlas recoloured for the elite or boss who shares its body.

    node scripts/atlas.mjs <dir> abomination tiger ...     (each mob's atlas out of its GLB, as <dir>/<mob>.webp)
    python3 scripts/guardian_tints.py <dir> [name ...]     (writes public/models/g-<name>.webp; azure, emerald, nether: the companions' whelp-<name>.webp)

Each coat is a list of (which texels, the colours they take): the texels by hue (degrees), saturation and value, their
shading kept, as a ramp from its darkest to its lightest colour. Colours are read off the Classic in-game pictures
listed in docs/guardians.md.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / 'public' / 'models'


def pick(hsv, hue=None, sat=(0, 1), val=(0, 1)):
    """The texels whose hue lies in `hue` (from, to; may wrap past 360), and saturation and value in their ranges."""
    h, s, v = hsv
    m = (s >= sat[0]) & (s <= sat[1]) & (v >= val[0]) & (v <= val[1])
    if hue:
        a, b = hue
        m &= (h >= a) & (h <= b) if a <= b else (h >= a) | (h <= b)
    return m


def ramp(v, stops):
    """The colour for each brightness `v` (0 to 1), along `stops` (hex, darkest first, evenly spaced)."""
    c = np.array([[int(x[i:i + 2], 16) for i in (0, 2, 4)] for x in stops], float)
    at = np.linspace(0, 1, len(c))
    return np.stack([np.interp(v, at, c[:, k]) for k in range(3)], -1)


# Two coats worn by more than one of Northrend's mobs (below).
IRON = [(dict(hue=(340, 21), sat=(.55, 1)), ['080e1a', '1c3450', '3c6488', '80a8c4'], 1),
        (dict(hue=(21, 34), sat=(.6, 1), val=(.75, 1)), ['6c7884', 'b4c0cc', 'f0f6fc'], .95),
        (dict(hue=(31, 60), sat=(.3, 1)), ['145c94', '40b4f0', 'd0f4ff'], 1),
        (dict(sat=(0, .3), val=(.1, 1)), ['0c1014', '30383e', '606c74', 'a4b0b8'], 1.05)]
DRAKKARI = [(dict(hue=(185, 215), sat=(.2, 1)), ['16262a', '40666a', '7ea4a2', 'c0dcd4'], .95),
            (dict(hue=(340, 16), sat=(.45, 1)), ['180a28', '48206c', '8c4cb4', 'e0b8ff'], 1.05),
            (dict(hue=(40, 52), sat=(.4, 1)), ['5c3c08', 'c88c1c', 'ffdc68'], 1)]
# name: (the mob whose atlas, [(texels, ramp, brightness gain)])
COATS = {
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
    # Besseleth: orange and black, a lime mark.
    'besseleth': ('spider', [
        (dict(hue=(200, 320), val=(.05, 1)), ['080404', '3a1206', 'c85a12', 'f09030'], 1.5),
        (dict(hue=(340, 15), sat=(.8, 1), val=(.5, 1)), ['2a4408', '7ab018', 'c0f040'], 1)]),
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
    # The Drowned Glassworks' (docs/raids.md). The Kilnfather: soot-black clinker, the fire in him burnt up to white and blue.
    'kilnfather': ('infernal', [
        (dict(hue=(40, 180), sat=(.3, 1)), ['0c1c5a', '2a6ae0', '9adcff', 'ffffff'], 1.1),
        (dict(), ['060608', '1c1a20', '3c363c', '6a605e'], .95)]),
    # Slagmaw: cold slag, his fire gone violet-pink.
    'slagmaw': ('firehound', [
        (dict(hue=(345, 60), sat=(.55, 1), val=(.45, 1)), ['3a0830', 'b02078', 'ff70b0', 'ffe0f0'], 1),
        (dict(), ['08080c', '24242e', '4c4a58', '84808e'], 1)]),
    # Foreman Brannoch: a white apron and brass.
    'brannoch': ('ironguard', [
        (dict(hue=(340, 25), sat=(.5, 1)), ['3a362e', '8a8270', 'd0c8b0', 'f4eedc'], 1.3),
        (dict(sat=(0, .22)), ['2a1a04', '7a5414', 'c89430', 'f4d880'], 1)]),
    # Sister Cullet: silver and ice blue, as a mirror.
    'cullet': ('firebinder', [
        (dict(hue=(335, 40), sat=(.55, 1)), ['1a2a3c', '5a86a8', 'b0d8ec', 'f4fcff'], 1.3),
        (dict(sat=(0, .22)), ['20242c', '6a7480', 'b8c4d0', 'ffffff'], 1.1)]),
    # The Colossus: bottle glass, dark in the thick of it, bright at the edges.
    'colossus': ('wargolem', [(dict(), ['021a10', '0a5a34', '34b070', 'c8ffdc'], 1)]),
    # The Hushed Eyrie's. Mother Vesperine: evening violet, her wings gone to a pale rose grey.
    'vesperine': ('wyrm', [
        (dict(hue=(14, 40), sat=(.6, 1), val=(.55, 1)), ['4a3a5c', '8a6e94', 'c8a6b8', 'f4dede'], 1),
        (dict(hue=(340, 50), val=(0, .55)), ['0c0818', '241a44', '4a3a78', '8674b0'], 1.5)]),
    # Old Clinker: tarnished brass, his wings moth-eaten cream.
    'clinker': ('drake', [(dict(hue=(340, 24), sat=(.5, 1)), ['1c1004', '5a3c10', '9c7428', 'd8b868'], 1.1)]),
    # The Tithe-Taker: iron grey, everything he's taken in gold.
    'tithetaker': ('scalebane', [
        (dict(hue=(52, 90), sat=(.3, 1)), ['0c0e12', '2c323c', '5a6472', '98a4b4'], 1.1),
        (dict(hue=(90, 180), sat=(.3, 1)), ['0e1014', '343a44', '6a7484', 'a8b4c4'], 1.2),
        (dict(hue=(325, 20), sat=(.3, 1)), ['0c1c10', '1c4a28', '3a8048', '80c088'], 1.2)]),
    # The Bellwarden: verdigris, as an old bell.
    'bellwarden': ('drakonid', [(dict(hue=(340, 28), sat=(.4, 1)), ['06181a', '1c5450', '44968a', 'a0dccc'], 1.3)]),
    # Nurse Ashlily: dove grey and lavender.
    'ashlily': ('wyrmkin', [
        (dict(hue=(50, 90), sat=(.3, 1)), ['3c3428', '8c7e6c', 'd0c4b0', 'fff8ea'], 1.2),
        (dict(hue=(90, 180), sat=(.3, 1)), ['24202e', '5e5670', '9a90b0', 'dcd4ea'], 1.2),
        (dict(hue=(325, 15), sat=(.3, 1)), ['3a4048', '8a949e', 'ccd4da', 'ffffff'], 1.5)]),
    # The Unfinished Temple's. The Late God: warm sandstone, gold leaf where the giant's moss was.
    'lategod': ('giant', [
        (dict(hue=(60, 110), sat=(.3, 1)), ['2c1a04', '6a4a10', 'a8802c', 'd8b860'], .85),
        (dict(sat=(0, .3)), ['1c1614', '4c4038', '7c6c5c', 'b0a08a'], .9)]),
    # The Quarry Queen: white marble, veined.
    'quarryqueen': ('basilisk', [(dict(hue=(60, 200), sat=(.2, 1)), ['20242e', '565e6c', '8c94a2', 'c8d0da'], 1)]),
    # Haulmaster Obo: rust red, the silver of his back gone to stone dust.
    'obo': ('silverback', [
        (dict(sat=(0, .3), val=(0, .5)), ['1a0804', '54200e', '8c4020', 'c47848'], 1.5),
        (dict(sat=(0, .3), val=(.5, 1)), ['8a7a60', 'b8a888', 'dccfb0', 'f6eed8'], 1)]),
    # Surveyor Zanjeko: chalked white, ochre cloth.
    'zanjeko': ('trollhexer', [
        (dict(hue=(185, 220), sat=(.2, 1)), ['4a5048', '8e9688', 'c8ccbc', 'f4f4e8'], 1.05),
        (dict(hue=(345, 12), sat=(.55, 1)), ['1c2a10', '3e6020', '6c9a34', 'b0d470'], 1.1)]),
    # Mortar-Treader: caked in dry mortar, plates of raw brick.
    'mortartreader': ('thunderlizard', [
        (dict(hue=(130, 185), sat=(.25, 1)), ['3a0e06', '8a3018', 'c45c34', 'f0a078'], 1),
        (dict(hue=(185, 240)), ['1c1a18', '4a463e', '7a7466', 'b0aa98'], 1.05)]),
    # The Borrowed City's. The King: gilded, over royal purple.
    'borrowedking': ('scorpid', [
        (dict(hue=(255, 345), val=(.55, 1)), ['7a4a08', 'c88c1c', 'f4c848', 'fff4b8'], 1),
        (dict(hue=(255, 345), val=(0, .55)), ['12061e', '34104e', '5c2484', '8a48b0'], 1.4)]),
    # The Magistrate: black gown, a white wig of a crest.
    'magistrate': ('silithidreaver', [
        (dict(hue=(315, 12), sat=(.35, 1)), ['08080c', '24242e', '4a4a58', '8c8c9c'], 1),
        (dict(hue=(15, 45), sat=(.4, 1)), ['5a5248', 'a89e90', 'e0d8cc', 'ffffff'], 1.1)]),
    # Madam Husk: peach silk and bone.
    'husk': ('cryptfiend', [
        (dict(hue=(250, 300), sat=(.25, 1)), ['3c1216', '94404a', 'd88880', 'ffd8c4'], 1.25),
        (dict(hue=(60, 110), sat=(.2, 1)), ['4a4030', '9a8a68', 'd8c8a0', 'fff4d8'], 1.2)]),
    # The Lamplighter: soot, lit from inside.
    'lamplighter': ('silithidwasp', [(dict(hue=(130, 175), sat=(.25, 1)), ['1c0a04', '7a2c04', 'f08818', 'ffe890'], 1.05)]),
    # Old Delver: grave dirt, his plates grey as headstones.
    'delver': ('borer', [
        (dict(hue=(270, 330), sat=(.08, 1), val=(.45, 1)), ['2c2418', '5c4c34', '8a7654', 'b8a47c'], .9),
        (dict(hue=(220, 270)), ['12100c', '3a342a', '6a6252', 'a09880'], 1.3)]),
    # Holdfast's. The Castellan: the garrison's old blue, gone the colour of cloud.
    'castellan': ('crusader', [
        (dict(hue=(335, 12), sat=(.6, 1)), ['0c1830', '24446c', '5a86b0', 'b0d4ec'], 1.15),
        (dict(hue=(12, 32), sat=(.3, .75), val=(.55, 1)), ['3a4a50', '7a9094', 'b4c8c4', 'e4f0e8'], 1)]),
    # Quartermaster Tallow: candle-fat yellow.
    'tallow': ('plaguebrewer', [(dict(hue=(80, 170), sat=(.08, 1)), ['3a2c0c', '88702c', 'd0b868', 'fff0c0'], 1.2)]),
    # Sergeant Nought: brick red coat.
    'nought': ('gravewarden', [(dict(hue=(250, 300), sat=(.2, 1)), ['1c0406', '5c1418', '9c3030', 'd87060'], 1.4)]),
    # Drummer Pell: a drummer's scarlet, faded to rose.
    'pell': ('banshee', [(dict(hue=(195, 260), sat=(.08, 1)), ['3c0c1c', '9c3850', 'e08c98', 'fff0ee'], 1)]),
    # Old Battery: gun bronze, powder-burnt.
    'battery': ('gargoyle', [
        (dict(hue=(255, 330)), ['100a06', '3c2010', '7a4820', 'c48c4c'], 1.6),
        (dict(hue=(195, 255)), ['14120e', '4a4030', '8c7a54', 'd0bc8c'], 1.2)]),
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
    # Alzzin: green skin, rust-red fur and mane.
    'alzzin': ('satyr', [
        (dict(hue=(345, 9), sat=(.45, 1)), ['0e2014', '2e5638', '5e8a5c', '9cb88c'], 1.15),
        (dict(hue=(10, 50), sat=(.35, 1)), ['240c04', '7a3410', 'c4661e', 'f0a458'], 1.25)]),
    # Northrend's ordinary mobs who share a body with an older one (2026-12-23).
    # The iron dwarves: dark iron, silver beards, runes lit blue.
    'irondwarf': ('ironguard', IRON), 'ironrunner': ('firebinder', IRON),
    # The Drakkari: grey-teal skin, violet crests, purple and gold cloth.
    'drakkari': ('troll', DRAKKARI), 'drakkarioracle': ('trollhexer', DRAKKARI),
    # Jormungar: glacier-blue plates, a pale ice belly, cyan glints.
    'jormungar': ('borer', [
        (dict(hue=(20, 60), sat=(.6, 1)), ['0c5c78', '30c8e8', 'c8fcff'], 1),
        (dict(hue=(255, 325), sat=(.05, .5), val=(.45, 1)), ['2c4c60', '5c8ca4', 'a0ccdc', 'dcf4fc'], .95),
        (dict(hue=(200, 325), val=(.05, 1)), ['04101c', '14486c', '3c8cb4', '98d8ec'], 1.35)]),
    # Sapphire wasps: deep blue shells, violet undersides.
    'sapphirewasp': ('silithidwasp', [
        (dict(hue=(120, 175), sat=(.15, 1)), ['040c2c', '1438a4', '3c7cf0', 'b8e0ff'], 1),
        (dict(hue=(5, 45), sat=(.35, 1)), ['2c1050', '7844b8', 'd0a4f4'], 1)]),
    # Frost giants: blue skin of ice, beards and brows of frost.
    'frostgiant': ('giant', [
        (dict(hue=(60, 110), sat=(.4, 1)), ['3c6484', '80b0cc', 'c8e8f4', 'f4fcff'], .95),
        (dict(val=(.12, 1)), ['0c2440', '2c6494', '64a8d0', 'b4e0f4'], 1.05)]),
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
    'nether': [(RED, ['12062c', '4a1c96', '9a4af0', 'f0a8ff'], 1.2)],
}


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
        m = pick(hsv, **which) & ~done
        out[m] = ramp(np.clip(hsv[2][m] * gain, 0, 1), stops)
        done |= m
    return Image.fromarray(np.dstack([out, a[..., 3]]).round().astype('uint8')).convert('RGB' if im.mode == 'RGB' else 'RGBA')


if __name__ == '__main__':
    folder, names = Path(sys.argv[1]), sys.argv[2:] or list(COATS)
    for n in [n for n in names if n in WHELPS] or ([] if sys.argv[2:] else WHELPS):
        coat(folder / 'whelp.webp', WHELPS[n]).save(OUT / f'whelp-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'whelp-{n}.webp').stat().st_size // 1024, 'KB')
    for n in [n for n in names if n in COATS]:
        mob, rules = COATS[n]
        coat(folder / f'{mob}.webp', rules).save(OUT / f'g-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'g-{n}.webp').stat().st_size // 1024, 'KB')
