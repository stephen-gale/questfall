#!/usr/bin/env python3
"""The rift guardians' coats (docs/guardians.md): a mob's own atlas recoloured for the elite or boss who shares its body.

    node scripts/atlas.mjs <dir> abomination tiger ...     (each mob's atlas out of its GLB, as <dir>/<mob>.webp)
    python3 scripts/guardian_tints.py <dir> [name ...]     (writes public/models/g-<name>.webp;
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
    # The smaller dungeons' other bosses (Steve 2026-12-28: "Yes do all"), each from WoW's own figure of him: docs/dungeon-bosses.md.
    'zevrim': ('satyr', [(dict(hue=(335, 359), sat=(.45, 1)), ['3c2c28', '8c7468', 'c0a898', 'ecdccc'], 1.0), (dict(hue=(5, 40), sat=(.15, 1)), ['300404', '8c0c0c', 'd02424', 'f87060'], 1.7), (dict(hue=(215, 290), sat=(.1, 1)), ['3c1c14', '7c4830', 'b07c58', 'e0b894'], 1)]),
    'hydrospawn': ('waterelemental', [(dict(hue=(170, 230), sat=(.15, 1)), ['042c24', '086850', '20a47c', '9cf0d0'], .85)]),
    'tendris': ('treant', [(dict(hue=(35, 75), sat=(.1, 1)), ['14180c', '3c4428', '68744c', '9cac78'], .95)]),
    'moldar': ('gordokk', [(dict(hue=(345, 14), sat=(.5, 1)), ['34180a', '84481c', 'c88438', 'f4c878'], 1.2), (dict(hue=(14, 42), sat=(.28, .7), val=(.45, 1)), ['34504c', '7c988c', 'b4c4ac', 'e4e8d0'], 1), (dict(sat=(0, .3), val=(.1, .45)), ['101820', '303c4c', '58687c', '94a4b4'], 1.1)]),
    'kreeg': ('ogre', [(dict(hue=(205, 250), sat=(.4, 1)), ['400c04', '9c2c10', 'dc5c28', 'f8a474'], 1.3)]),
    'kirtonos': ('gargoyle', [(dict(hue=(200, 320), sat=(.03, 1)), ['08080a', '242428', '4c4c54', '94949c'], .95)]),
    'rattlegore': ('bonyconstruct', [(dict(hue=(18, 55), sat=(.25, 1)), ['24180c', '6c5030', 'a48454', 'd8bc8c'], .95)]),
    'vectus': ('thalnus', [(dict(hue=(320, 355), sat=(.4, 1)), ['3c0818', '90203c', 'd04c68', 'f49cac'], 1.25), (dict(hue=(180, 260), sat=(.05, .6)), ['14181c', '444c54', '7c8890', 'c0ccd0'], 1.25)]),
    'rasfrostwhisper': ('amnennar', [(dict(hue=(200, 285), sat=(.25, 1)), ['20083c', '5c2c80', '9464b4', 'd0b0e0'], 1.05)]),
    'polkelt': ('zombie', [(dict(hue=(110, 175), sat=(.12, 1)), ['0c3418', '2c7c44', '64bc74', 'b8f0b8'], 1.05)]),
    'ravenian': ('feugenn', [(dict(hue=(180, 240), sat=(.03, .4), val=(.35, 1)), ['586060', '98a4a4', 'd0d8d8', 'fcfcfc'], 1)]),
    'unforgiven': ('apparition', [(dict(), ['040c30', '0c40a0', '2c90f4', 'c0f0fc'], .85)]),
    'timmy': ('ghoul', [(dict(hue=(20, 70), sat=(.1, .6)), ['382c24', '80685c', 'b8a498', 'e8dcd4'], 1)]),
    'anastari': ('banshee', [(dict(hue=(120, 170), sat=(.3, 1)), ['040408', '18161e', '38343f', '706c7c'], .9), (dict(hue=(255, 25), sat=(.02, .3), val=(.3, 1)), ['1c1a1c', '4a4440', '7c7268', '6ca4a8'], .95), (dict(hue=(200, 254), sat=(.01, .4), val=(.45, 1)), ['302858', '6c609c', 'a09ccc', 'd8d4f0'], .9)]),
    'nerubenkan': ('cryptfiend', [(dict(hue=(240, 310), sat=(.3, 1)), ['1c0428', '4c1060', '80309c', 'c084d4'], 1.05)]),
    'ramstein': ('abomination', [(dict(hue=(80, 130), sat=(.5, 1)), ['3c0808', '8c2820', 'c85c50', 'f0a898'], .9), (dict(hue=(230, 345), sat=(.02, .3), val=(.3, 1)), ['50382c', 'a08070', 'd4b8a4', 'f4e4d4'], 1)]),
    # Northrend's.
    'princekeleseth': ('valanar', [(dict(hue=(170, 199), sat=(.15, 1), val=(.6, 1)), ['4c1000', 'c84408', 'ff8c20', 'ffd890'], 1.0), (dict(hue=(170, 199), sat=(.15, 1), val=(0, .599)), ['0c0806', '34241c', '685044', 'a48c78'], .9), (dict(hue=(200, 260), sat=(.15, 1)), ['0c0806', '34241c', '685044', 'a48c78'], 1.1)]),
    'princetaldaram': ('valanar', [(dict(hue=(170, 199), sat=(.15, 1), val=(.6, 1)), ['4c1000', 'b83404', 'f87414', 'ffc870'], 1.0), (dict(hue=(170, 199), sat=(.15, 1), val=(0, .599)), ['100808', '3c2420', '744c44', 'b08878'], .9), (dict(hue=(200, 260), sat=(.15, 1)), ['100808', '3c2420', '744c44', 'b08878'], 1.1)]),
    'anomalus': ('voidwraith', [(dict(hue=(225, 275), sat=(.2, 1)), ['5030c0', '9c88f4', 'd8d4ff', 'ffffff'], 1.6)]),
    'drakos': ('talonwing', [(dict(hue=(325, 28), sat=(.3, 1)), ['080c24', '20346c', '4878b0', 'a4d8ec'], 1.1), (dict(hue=(29, 62), sat=(.2, 1)), ['1c3050', '5890b8', 'a0d4e4', 'e4f8fc'], 1.0)]),
    'corruptor': ('talonwing', [(dict(hue=(325, 28), sat=(.3, 1)), ['040608', '1c2022', '444a4c', '8c9c9c'], 1.0), (dict(hue=(29, 62), sat=(.2, 1)), ['0c2424', '3c7874', '94dcd4', 'e4fffa'], 1.0)]),
    'hadronox': ('rarebonespider', [(dict(), ['10140c', '3c4430', '6c7c5c', 'b4c09c'], .75)]),
    'trollgore': ('diretroll', [(dict(sat=(0, .149), val=(.2, 1)), ['0c3038', '246870', '4c9ca4', '8cc8cc'], .8), (dict(hue=(140, 240), sat=(.15, 1)), ['04202c', '18606c', '3c9ca4', '94d8d4'], 1.1), (dict(hue=(290, 359), sat=(.3, 1)), ['200418', '541040', '8c2c6c', 'cc74ac'], .8)]),
    'novos': ('amnennar', [(dict(hue=(200, 280), sat=(.2, 1)), ['180428', '4c1868', '8840a4', 'd094dc'], 1.05), (dict(hue=(0, 28), sat=(.2, 1)), ['3c2804', '94701c', 'dcb44c', 'fcec9c'], 1.0)]),
    'gortok': ('gormok', [(dict(hue=(0, 13), sat=(.35, 1)), ['1c0608', '581418', '902c28', 'c46c58'], .95), (dict(hue=(14, 40), sat=(.2, .84)), ['16161f', '44445a', '76768e', 'b4b4c8'], 1.0), (dict(hue=(200, 250), sat=(.1, 1)), ['101018', '30303e', '58586c', '9090a4'], .9)]),
    'eck': ('ruinsdweller', [(dict(hue=(36, 90), sat=(.45, 1), val=(0, .85)), ['08080e', '20222e', '444860', '80889c'], .95), (dict(hue=(36, 90), sat=(.1, .449), val=(.45, .9)), ['0c2c34', '1c6c74', '40a8a8', '98e4d8'], .8), (dict(hue=(12, 35), sat=(.4, 1)), ['04140e', '0c3c2c', '1c6c50', '58a888'], .8), (dict(hue=(36, 60), sat=(.6, 1), val=(.86, 1)), ['0c6c40', '28c87c', '70f8b0', 'd0ffe4'], 1)]),
    'kingdred': ('trex', [(dict(hue=(330, 28), sat=(.5, 1)), ['200604', '701c0c', 'a8481c', 'dc8c50'], .82)]),
    'erekem': ('arakkoamage', [(dict(hue=(200, 285), sat=(.2, 1)), ['080c28', '1c2c58', '38508c', '7c94cc'], 1.0), (dict(sat=(0, .149), val=(.45, 1)), ['401008', 'a0381c', 'e8906c', 'ffd8b0'], .95), (dict(hue=(0, 60), sat=(.3, 1)), ['3c1404', 'a04c10', 'e08c34', 'fcd08c'], 1.0)]),
    'ichoron': ('waterrevenant', [(dict(hue=(340, 60), sat=(.2, 1)), ['0c1c18', '2c4c40', '5c8470', 'a4c8ac'], 1.0), (dict(hue=(140, 210), sat=(.2, 1)), ['0c6c58', '28c8a0', '80f8d0', 'e4fff4'], 1.05)]),
    'zuramat': ('voidlord', [(dict(hue=(330, 28), sat=(.25, 1)), ['100c1c', '342c4c', '6c6488', 'b4acc8'], 1.0), (dict(sat=(0, .2), val=(.3, 1)), ['2c2c3c', '686878', 'a4a4b4', 'e0e0ec'], .9), (dict(hue=(225, 262), sat=(.7, 1), val=(.3, 1)), ['400010', 'a00838', 'e83068', 'ffb0c8'], 1.0)]),
    'maidengrief': ('maidenvirtue', [(dict(hue=(140, 200), sat=(.3, 1)), ['585450', 'aca8a4', 'e4e0dc', 'ffffff'], 1.6), (dict(sat=(0, .149), val=(.2, 1)), ['301408', '6c3c20', 'a0683c', 'd89c6c'], .8)]),
    'ionar': ('stormrevenant', [(dict(hue=(190, 250), sat=(.1, 1)), ['0c1024', '34406c', '6c84b8', 'c4dcf8'], 1.0), (dict(sat=(0, .149)), ['1c4c90', '4898e0', 'a4dcff', 'f4ffff'], 1.0)]),
    'meathook': ('patchwerck', [(dict(hue=(5, 45), sat=(.15, .62), val=(.4, 1)), ['4c3828', 'a88c70', 'dcc4a4', 'faecd4'], 1.0), (dict(hue=(345, 25), sat=(.63, 1), val=(.35, 1)), ['0c3c24', '2c8858', '6cc890', 'c4f4c0'], 1.0)]),
    'ick': ('fleshgiant', [(dict(hue=(335, 60), sat=(.08, .5)), ['30141c', '683444', '9c5c64', 'd09c94'], .85), (dict(hue=(61, 100), sat=(.15, .6)), ['30141c', '683444', '9c5c64', 'd09c94'], .85), (dict(hue=(61, 100), sat=(.61, 1)), ['5c3c04', 'b8841c', 'e8c050', 'fcec9c'], 1.0)]),
    'drakkaricolossus': ('drakkarigolem', [(dict(hue=(250, 340), sat=(.3, 1)), ['1c0828', '48205c', '7c4094', 'b880cc'], 1.0), (dict(hue=(300, 45), sat=(.1, .299)), ['14140c', '3c3828', '6c6850', 'a4a084'], 1.05)]),
    'salramm': ('dalronn', [(dict(hue=(25, 62), sat=(.45, 1)), ['2c2c04', '707414', 'b4b43c', 'e8e890'], .95)]),
    # Outland's.
    'rokmar': ('bogstrok', [(dict(hue=(240, 320), sat=(.15, 1)), ['14080a', '44242a', '74464a', 'ac8080'], 1.15), (dict(hue=(150, 200), sat=(.2, 1)), ['1c100c', '58342c', '8c5c4c', 'c49c88'], .85), (dict(hue=(10, 50), sat=(.5, 1)), ['401004', 'b04010', 'f08830', 'ffd890'], 1)]),
    'hungarfen': ('fungalgiant', [(dict(hue=(275, 330), sat=(.35, 1), val=(.35, 1)), ['0c2008', '2c5820', '609040', 'a8c878'], .95), (dict(hue=(200, 250), sat=(.2, 1), val=(.3, .85)), ['24281c', '58604a', '8c9478', 'c4ccb0'], .8), (dict(hue=(140, 199), sat=(.15, 1), val=(0, .7)), ['140e10', '3c2c30', '64505a', '988890'], .95), (dict(hue=(250, 330), sat=(.1, 1), val=(0, .5)), ['181808', '484420', '7c7840', 'b4b078'], 1.2)]),
    'ghazan': ('akumei', [(dict(sat=(0, .16), val=(.1, 1)), ['0c1804', '3c5010', '748420', 'b8c050'], .95), (dict(hue=(15, 45), sat=(.3, 1)), ['3c3004', '94841c', 'd0c040', 'f4ec94'], 1), (dict(hue=(0, 14), sat=(.4, 1)), ['083008', '1c8018', '50d030', 'c0ff88'], 1.3)]),
    'thespia': ('nagacaster', [(dict(hue=(150, 200), sat=(.3, 1)), ['043838', '10887c', '40d0a8', 'b0fcd8'], 1.05), (dict(hue=(15, 50), sat=(.4, 1)), ['482804', 'a86c0c', 'e0a030', 'f8dc84'], .95)]),
    'zereketh': ('voidwraith', [(dict(hue=(225, 275), sat=(.2, 1)), ['020208', '0a0828', '2418a8', '6c60ff'], .8)]),
    'vexallus': ('voidwraith', [(dict(hue=(225, 275), sat=(.2, 1)), ['3c78d8', '8cc8fc', 'd4f0ff', 'ffffff'], 1.7)]),
    'yor': ('immolthar', [(dict(hue=(200, 260), sat=(.15, 1)), ['080a18', '20283c', '485068', '8890a8'], 1)]),
    'syth': ('arakkoamage', [(dict(hue=(235, 280), sat=(.2, 1)), ['080c1c', '1c2c58', '38508c', '7c94c4'], .95), (dict(hue=(0, 360), sat=(0, .1), val=(.6, 1)), ['14242c', '2c4c4c', '5c8078', 'c89858'], .9)]),
    'thorngrin': ('satyr', [(dict(hue=(335, 359), sat=(.45, 1)), ['0c302c', '2c7c6c', '64bca4', 'b4ecd4'], 1.0), (dict(hue=(5, 40), sat=(.15, 1)), ['201c04', '6c6410', 'a89c28', 'd8d068'], 1.7), (dict(hue=(215, 290), sat=(.1, 1)), ['282410', '605830', '9c9460', 'd4cc9c'], 1)]),
    'laj': ('lasher', [(dict(hue=(280, 345), sat=(.2, 1)), ['1c2824', '48605a', '8ca49c', 'd4e4dc'], .95), (dict(hue=(346, 30), sat=(.3, 1)), ['080c0c', '202c2c', '404e4e', '788a88'], .95)]),
    'dalliah': ('shivarra', [(dict(hue=(205, 250), sat=(.35, 1)), ['100406', '341a1c', '603a38', '9c7068'], .95)]),
    'delrissa': ('shivarra', [(dict(hue=(205, 250), sat=(.35, 1)), ['100830', '3c2c80', '7058c0', 'b8a4f0'], 1.0)]),
    'soccothrates': ('wrathguard', [(dict(hue=(125, 175), sat=(.2, 1)), ['10183c', '2c3c84', '5878c4', 'a8d0f4'], 1.0), (dict(hue=(225, 265), sat=(.15, 1)), ['240c20', '64345c', '98648c', 'd0a0c4'], 1.0)]),
    'pandemonius': ('voidlord', [(dict(hue=(340, 20), sat=(.35, 1)), ['240c30', '5c306c', '9860a8', 'd8a8e4'], 1.0)]),
    'steamrigger': ('compactbot', [(dict(hue=(36, 60), sat=(.34, 1)), ['401404', 'b04c14', 'ec8c38', 'fcd08c'], 1.0), (dict(sat=(0, .33)), ['28282a', '6c6a68', 'aaa8a4', 'e8e6e0'], 1.0)]),
    'capacitus': ('compactbot', [(dict(hue=(36, 60), sat=(.34, 1)), ['2c1c48', '6c4c9c', 'a888d4', 'e4d0fc'], 1.0), (dict(sat=(0, .33)), ['20202c', '585868', '9898ac', 'dcdcec'], 1.0), (dict(hue=(0, 35), sat=(.4, 1)), ['7c28a0', 'c868f0', 'f0b4ff', 'ffffff'], 1.0)]),
    'solakar': ('scalebane', [(dict(hue=(60, 178), sat=(.2, 1)), ['1c0c08', '6c3014', 'b86c30', 'e8b068'], 1.05), (dict(hue=(300, 359), sat=(.2, 1)), ['2c0404', '801410', 'c0301c', 'ec7858'], 1.3)]),
    'roccor': ('rockelemental', [(dict(hue=(15, 62), sat=(.45, 1)), ['581002', '9c2c04', 'd05408', 'f08424'], .8), (dict(hue=(15, 60), sat=(.04, .45)), ['060608', '1c1a1e', '3c3840', '7c7884'], .95)]),
    'eviscerator': ('worgen', [(dict(hue=(200, 262), sat=(.12, 1)), ['1c2420', '5c6860', '98a094', 'd0d4c4'], 1.5), (dict(hue=(28, 62), sat=(.4, 1)), ['4c2008', '9c5418', 'd08c38', 'f0c474'], 1)]),
    'okthor': ('ogremage', [(dict(hue=(345, 15), sat=(.45, 1)), ['1c2c14', '3c5c30', '6c8c50', 'a4c080'], 1.05), (dict(hue=(200, 235), sat=(.3, 1)), ['102440', '3464a0', '6c9ccc', 'b4d8ec'], .95)]),
    'anubshiah': ('cryptfiend', [(dict(hue=(68, 110), sat=(.2, 1)), ['240c30', '5c2468', '8c4494', 'c080c0'], 1.2), (dict(hue=(235, 300), sat=(.25, 1)), ['04201e', '10504c', '2c847c', '7cc4b8'], 1.15)]),
    'smolderweb': ('spider', [(dict(hue=(345, 20), sat=(.5, 1)), ['0c2460', '2c5cb0', '6c9ce0', 'c0dcfc'], 1), (dict(cells=[(0, 0), (2, 0), (3, 0)]), ['04302c', '1c8070', '4cc0a0', 'b0f0d8'], 1.9), (dict(cells=[(1, 0)]), ['0c1c50', '284c9c', '5c88d0', 'b0d0f4'], 1.7)]),
    'incendius': ('golemling', [(dict(hue=(10, 62), sat=(.02, 1)), ['701400', 'c03c02', 'e87408', 'f8b428'], .75)]),
    'baelgar': ('moltengiant', [(dict(hue=(0, 45), sat=(.4, 1), val=(.35, 1)), ['4c0804', 'b01c08', 'f05414', 'ffb44c'], .95)]),
    'phalanx': ('wargolem', [(dict(hue=(5, 45), sat=(.3, 1)), ['140606', '3c1a18', '643834', 'a07464'], .9), (dict(hue=(300, 350), sat=(.2, 1)), ['18041a', '44103c', '702060', '9c4488'], .8)]),
    'flamelash': ('flamewaker', [(dict(hue=(30, 58), sat=(.4, 1)), ['5c2404', 'b86008', 'e49c1c', 'f4cc58'], .95)]),
    'omokk': ('gordokk', [(dict(hue=(345, 14), sat=(.5, 1)), ['34080a', '80201c', 'b84838', 'e49478'], 1.1)]),
    'halycon': ('worg', [(dict(hue=(230, 345), sat=(.04, 1), val=(.05, .3)), ['0c0a0c', '342820', '64503c', '94785c'], 3), (dict(hue=(230, 345), sat=(.02, 1), val=(.3, .8)), ['34343c', '6c6c78', 'a0a0ac', 'd4d4dc'], 1.2)]),
    'gizrul': ('worg', [(dict(hue=(230, 345), sat=(.02, 1), val=(.05, .8)), ['3c3c34', '94948a', 'd0d0c4', 'fcfcf4'], 2.6)]),
    'gyth': ('drake', [(dict(sat=(0, .48), val=(.62, 1)), ['40300c', '806430', 'b09450', 'd8c484'], .9), (dict(hue=(18, 62), sat=(.25, 1), val=(0, .62)), ['04302c', '1c7068', '58b0a0', 'b0e4d0'], 1.2), (dict(hue=(340, 18), sat=(.4, 1)), ['24040c', '701028', 'a82848', 'dc7484'], 1.1)]),
    'thebeast': ('magmadarr', [(dict(sat=(0, .2), val=(.2, 1)), ['101420', '3c4458', '6c7890', 'b0bccc'], 1.05), (dict(hue=(5, 25), sat=(.6, 1), val=(.3, .75)), ['0c0404', '40140c', '8c3014', 'e07424'], 1)]),
    'tutenkash': ('cryptfiend', [(dict(hue=(235, 300), sat=(.25, 1)), ['18062a', '4a1c74', '7c3cac', 'b884d4'], 1.05), (dict(hue=(40, 110), sat=(.2, 1)), ['2c2c14', '686434', 'a09858', 'd4cc94'], 1)]),
    'mordresh': ('minion', [(dict(cells=[(5, 0)]), ['04060c', '101828', '242e44', '44506c'], .9), (dict(hue=(18, 60)), ['54402c', 'a8906c', 'dcc8a0', 'fcf4d8'], 1)]),
    'glutton': ('abomination', [(dict(hue=(60, 110), sat=(.4, 1)), ['2c0838', '7c2494', 'b44ccc', 'e498f0'], .9), (dict(hue=(335, 12), sat=(.4, 1)), ['280838', '6c2088', 'a448c0', 'dc90ec'], 1.2), (dict(sat=(0, .3), val=(.2, 1)), ['24242a', '5c5c66', '94949c', 'c8c8cc'], .95)]),
    'revelosh': ('troggcaster', [(dict(hue=(226, 262), sat=(.42, 1)), ['041c2c', '0c4c68', '1c7898', '64b0c4'], 1.5), (dict(hue=(185, 262), sat=(.24, 1)), ['18141c', '48404c', '7c707c', 'b0a4ac'], .95), (dict(hue=(185, 262), sat=(0, .24)), ['343438', '88888c', 'd0d0d4', 'ffffff'], 1.05)]),
    'grimlok': ('trogg', [(dict(hue=(0, 22), sat=(.56, 1), val=(.38, 1)), ['041c2c', '0c4c68', '1c7898', '64b0c4'], 1.1), (dict(hue=(350, 40), sat=(.1, 1), val=(.34, 1)), ['18141c', '48404c', '7c707c', 'b0a4ac'], .85), (dict(hue=(350, 40), val=(.06, .34), cells=[(c, 0) for c in range(8)] + [(c, r) for c in (5, 6, 7) for r in (1, 2, 3)] + [(c, 1) for c in range(5)]), ['343438', '88888c', 'd0d0d4', 'ffffff'], 3), (dict(hue=(350, 40), val=(0, .34)), ['100c14', '48404c', '8c808c'], 1.6)]),
    'stonekeeper': ('wargolem', [(dict(hue=(315, 345), sat=(.3, 1)), ['0c3430', '1c6c60', '3ca08c', '8cd4bc'], 1.2), (dict(hue=(346, 45), sat=(.2, 1)), ['1c1810', '5c5440', '968c6c', 'd0c8a4'], 1.2)]),
    'gahzrilla': ('akumei', [(dict(sat=(0, .2)), ['0c3440', '3c8490', '84c8b8', 'd4f4dc'], 1.1), (dict(hue=(15, 50), sat=(.3, 1)), ['3c8c84', '88ccb4', 'c4f0d4', 'f0fff0'], 1), (dict(hue=(0, 14), sat=(.4, 1)), ['1c5458', '4c989c', '90ccc4'], 1.1)]),
    'razorlash': ('lasher', [(dict(hue=(300, 335), sat=(.3, 1)), ['0c5464', '2cb0bc', '84e4e0', 'f0fffc'], 1.3), (dict(hue=(336, 20), sat=(.3, 1)), ['04343c', '107c8c', '3cb8c0', 'a0ece4'], 1.2)]),
    'vyletongue': ('satyr', [(dict(hue=(335, 9), sat=(.4, 1)), ['0c0c2c', '342c74', '6058b0', '88b8d0'], 1.15), (dict(hue=(9, 45), sat=(.2, 1)), ['12061c', '381848', '603078', '9860a8'], 1.2)]),
    'landslide': ('giant', [(dict(hue=(60, 100), sat=(.3, 1)), ['3c6c74', '88b8bc', 'c8e8e8', 'ffffff'], 1.1), (dict(hue=(215, 262)), ['24343c', '64808c', 'a4bcc4', 'e4f0f4'], 1.25), (dict(sat=(0, .2)), ['3c4c54', '849ca4', 'c0d4d8', 'f8ffff'], 1.1)]),
    'rotgrip': ('crocolisk', [(dict(hue=(20, 110)), ['201a0e', '6c5c38', 'a89468', 'dccca0'], 1.5)]),
    'atalalarion': ('diretroll', [(dict(sat=(0, .16), val=(.4, 1)), ['3c0c04', '9c3c14', 'd06c30', 'f0a868'], .8), (dict(hue=(290, 345), sat=(.3, 1)), ['7c4c04', 'd8980c', 'fcd03c'], 1.05), (dict(hue=(346, 22), sat=(.5, 1)), ['3c1408', '7c2c14', 'b8582c'], 1)]),
    'greendrake': ('drake', [(dict(hue=(18, 60), sat=(.2, 1)), ['3c1c08', '88502c', 'c48850', 'e8c088'], .95), (dict(hue=(330, 17), sat=(.3, 1)), ['04200c', '0c5420', '248c3c', '78c870'], 1.4)]),
    'oggleflint': ('trogg', [(dict(hue=(0, 30), sat=(.6, 1), val=(.45, 1)), ['141a08', '3c4818', '748040', 'a8b068'], 1), (dict(hue=(0, 40), sat=(.1, .62), val=(.29, 1)), ['0c0a0c', '302c30', '5c5458', '8c8084'], .9), (dict(hue=(340, 40), sat=(.2, 1), val=(.04, .29)), ['3c0804', 'a82410', 'f05420', 'ff9850'], 2.6)]),
    'bazzalan': ('satyrrogue', [(dict(hue=(308, 346), sat=(.45, 1)), ['1c0c08', '4c2818', '7c4830', 'a87450'], 1), (dict(hue=(240, 285)), ['140c0a', '40281c', '78503a', 'a88060'], 1), (dict(hue=(286, 307)), ['5c0c08', 'a81c14', 'dc3c28', 'f87858'], 1.1), (dict(hue=(330, 30), sat=(0, .45)), ['5c0c08', 'a81c14', 'dc3c28', 'f87858'], 1)]),
    'kresh': ('turtle', [(dict(hue=(170, 230), sat=(.2, 1)), ['0c1c34', '20507c', '4488b4', '90c4dc'], 1.05), (dict(hue=(38, 90), sat=(.35, 1)), ['3c3810', '84803c', 'bcb468', 'e8e0a4'], 1)]),
    'sneedshredder': ('shredder', [(dict(sat=(0, .3), val=(.2, .9)), ['14120e', '4c443a', '84786a', 'c4b8a4'], 1.05)]),
    'skum': ('thunderlizard', [(dict(hue=(190, 235)), ['101818', '34423e', '5c6e68', '94a49c'], 1), (dict(hue=(140, 189)), ['3c4844', '7c8c84', 'b8c4b8', 'e4ece0'], 1)]),
    'verdan': ('bogbeast', [(dict(hue=(345, 20), sat=(.3, 1)), ['3c0814', '8c1c34', 'a83048', 'c86874'], .95), (dict(hue=(70, 160)), ['141814', '3c4840', '6c7c6c', 'a0ac98'], 1.9), (dict(hue=(30, 69)), ['14140e', '3c3a2c', '6c6850', 'a09c80'], 1.1)]),
    'rhahkzor': ('ogre', [(dict(hue=(200, 250), sat=(.2, 1)), ['3c0804', '98200c', 'd84018', 'f87840'], 1)]),
    'sneed': ('goblin', [(dict(hue=(60, 135), sat=(.2, 1)), ['24280a', '666c14', 'a0a02c', 'd4d064'], 1), (dict(hue=(30, 59), sat=(.3, 1)), ['14200c', '34481c', '5c6c34', '94a060'], .9)]),
    'gilnid': ('goblin', [(dict(hue=(60, 135), sat=(.2, 1)), ['24280a', '666c14', 'a0a02c', 'd4d064'], 1), (dict(hue=(30, 59), sat=(.3, 1)), ['20180e', '4c3c2c', '7c6854', 'ac9880'], 1)]),
    'cookie': ('murloc', [(dict(hue=(50, 170), sat=(.2, 1)), ['083c68', '1884c0', '48c8ec', 'c0f8ff'], 1.15), (dict(hue=(335, 20), sat=(.4, 1)), ['6c5408', 'd8b014', 'fce040', 'fff080'], .9)]),
    'rethilgore': ('worgen', [(dict(hue=(200, 268), sat=(.05, 1)), ['0c0604', '2c1a14', '5c3a2c', '946450'], 1.1)]),
    'odo': ('worgen', [(dict(hue=(200, 268), sat=(.05, 1)), ['06060c', '1c2034', '3c4464', '8088a8'], 1.15)]),
    'fenrus': ('wolf', [(dict(hue=(200, 260)), ['0c0808', '241a1c', '44343a', '746064'], 1), (dict(sat=(0, .2)), ['0a0608', '221619', '46343a', '8c787c'], .95)]),
    'ghamoora': ('turtle', [(dict(hue=(170, 230), sat=(.2, 1)), ['3c1808', '8c4420', 'c87444', 'f0b080'], 1), (dict(hue=(38, 90), sat=(.35, 1)), ['141c1e', '3c4c50', '687c80', 'a0b4b4'], 1)]),
    'sarevess': ('nagacaster', [(dict(hue=(145, 190), sat=(.25, 1)), ['4c1c08', 'a05418', 'd8a040', 'f4dc90'], .95), (dict(hue=(0, 60), sat=(.4, 1)), ['24083c', '5c1c9c', '8c3cd8', 'c080ff'], 1.1)]),
    'gelihast': ('murloc', [(dict(hue=(50, 170), sat=(.2, 1)), ['6c1c04', 'd8500c', 'fc8c30', 'ffc060'], .9), (dict(hue=(335, 20), sat=(.4, 1)), ['240850', '6420b8', '9450e8', 'c8a0ff'], 1.15)]),
    'serrakis': ('threshadon', [(dict(hue=(150, 200)), ['14240a', '44641c', '7ca034', 'bcd070'], 1.05), (dict(hue=(14, 60)), ['3c3c10', '94902c', 'd0c85c', 'f4f0a8'], 1.05)]),
    'hamhock': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['4c2808', 'a4641c', 'd89840', 'f8d088'], 1.05), (dict(hue=(345, 12), sat=(.4, 1)), ['0c1848', '1c3c98', '3c68d0', '80a4f4'], 1.1)]),
    'techbot': ('compactbot', [(dict(hue=(20, 60), sat=(.2, 1)), ['24241c', '646450', 'a0a080', 'dcdcb8'], 1.05)]),
    'pummeler': ('compactbot', [(dict(hue=(20, 60), sat=(.2, 1)), ['4c1c04', 'b04c0c', 'f0842c', 'ffc47c'], 1.15), (dict(sat=(0, .2), val=(.08, .5)), ['301404', '8c3c0c', 'd06c20', 'f0a460'], 1)]),
    'electrocutioner': ('arachnobot', [(dict(hue=(10, 59), sat=(.3, 1)), ['1c1a14', '504c38', '8c8868', 'c8c4a0'], 1)]),
    'grubbis': ('trogg', [(dict(hue=(0, 30), sat=(.6, 1), val=(.45, 1)), ['2c2808', '706818', 'aca438', 'd8d078'], 1), (dict(hue=(0, 40), sat=(.1, .62), val=(.29, 1)), ['28383a', '64807c', 'a0bcb4', 'd8ece4'], 1), (dict(hue=(340, 40), sat=(.2, 1), val=(.04, .29)), ['0c1808', '2c481c', '54743c', '8ca868'], 2.4)]),
    'fallout': ('waterelemental', [(dict(hue=(160, 215)), ['042c08', '0c7c1c', '40cc3c', 'c8ffb0'], .8), (dict(hue=(25, 60), sat=(.4, 1)), ['1c2024', '545c64', '949ca4', 'd4dce0'], 1)]),
    'roogug': ('earthcaller', [(dict(hue=(308, 360), sat=(.2, 1)), ['1c0c08', '603828', 'a87858', 'e8c8a8'], 1.7), (dict(hue=(225, 300), sat=(.1, 1)), ['3c2418', '8c6450', 'c89c80', 'ecc8ac'], 1.05), (dict(hue=(33, 60), sat=(.6, 1), val=(.5, 1)), ['240838', '5c20a0', '9048d0'], 1), (dict(hue=(20, 110), sat=(.05, .75), val=(.08, .6)), ['042008', '0c5418', '1c9834', '68d470'], 2.3)]),
    'aggem': ('quilboar', [(dict(hue=(205, 245), sat=(.3, 1)), ['0c0a0a', '3c3430', '7c6c60', 'c0b09c'], 1.35), (dict(hue=(55, 110), sat=(.15, 1)), ['240408', '6c1424', 'a42c40', 'd4646c'], 1.1), (dict(hue=(340, 30), sat=(.1, .7), val=(.1, .55)), ['240408', '701424', 'a83044', 'd86c74'], 1.5)]),
    'agathelos': ('boar', [(dict(hue=(5, 40)), ['28181a', '745458', 'b08c8c', 'dcc4bc'], 1.05), (dict(hue=(190, 230)), ['080808', '1c1c20', '38383e', '68686c'], 1)]),
    # The Blood Elves' and Draenei's first zones (Eversong Woods, Ghostlands, Azuremyst and Bloodmyst Isle), each mob from its own zone's picture.
    'srisstiz': ('naga', [(dict(hue=(150, 200), sat=(.25, 1)), ['0a1614', '26443c', '4c7466', '8cb0a0'], 1.1), (dict(hue=(5, 62), sat=(.6, 1)), ['0c4858', '28a8b8', '78f0f0', 'dcffff'], 1), (dict(hue=(22, 50), sat=(.15, .6)), ['1c4450', '5494a0', '9cd8dc'], 1)]),
    'lynx_springpaw': ('lynx', [(dict(hue=(8, 45), sat=(.14, 1)), ['300c06', '982c0c', 'dc501c', 'f88844'], 1)]),
    'murloc_grimscale': ('murloc', [(dict(hue=(50, 170), sat=(.2, 1)), ['1c1210', '4a342c', '7c6054', 'ac9080'], 1), (dict(hue=(335, 20), sat=(.4, 1)), ['1c0808', '4c1a1e', '7c3238', 'a85c58'], 1)]),
    'murloc_zombified': ('murloc', [(dict(hue=(50, 170), sat=(.2, 1)), ['4c5058', '9ca2a8', 'd8dcde', 'ffffff'], 1.25), (dict(hue=(335, 20), sat=(.4, 1)), ['500a08', 'a82018', 'd84030'], 1)]),
    'murloc_siltfin': ('murloc', [(dict(hue=(50, 170), sat=(.2, 1)), ['0a2450', '1c64b0', '44b0e8', 'a8ecff'], 1.1), (dict(hue=(335, 20), sat=(.4, 1)), ['2c4c08', '7cb81c', 'c8f040'], 1)]),
    'murloc_blacksilt': ('murloc', [(dict(hue=(50, 170), sat=(.2, 1)), ['5a1408', 'c84020', 'f88450', 'ffc8a0'], 1.1), (dict(hue=(335, 20), sat=(.4, 1)), ['24083c', '6c2cb0', 'b470f0'], 1)]),
    'tiger_nightstalker': ('tiger', [(dict(hue=(5, 50), sat=(.2, 1)), ['0c0806', '2c1c16', '503830', '786054'], 1), (dict(sat=(0, .2), val=(.4, 1)), ['1c1614', '786860', 'c0b0a4'], 1)]),
    'stag_moongraze': ('stag', [(dict(hue=(5, 60)), ['14303c', '4c8498', '94ccdc', 'e0faff'], 1.35)]),
    'ravager_specimen': ('ravager', [(dict(hue=(0, 20), sat=(.4, 1)), ['241c08', '74641a', 'b8bc3c', 'ecf480'], 1.15)]),
    'ravager_bloodmyst': ('ravager', [(dict(hue=(0, 20), sat=(.4, 1)), ['20201a', '646450', 'a4a688', 'e0e2c8'], 1.15), (dict(hue=(325, 360), sat=(.3, 1)), ['3c1008', 'a8381c', 'ec6c38'], 1.4)]),
    'whelp_veridian': ('whelp', [(dict(hue=(340, 16), sat=(.4, 1)), ['06180e', '1c4c30', '3c8054', '84bc90'], 1.2), (dict(hue=(16, 50), sat=(.4, 1)), ['403408', 'b09020', 'f0d84c', 'fff0a0'], 1)]),
    'naga_wrathscale': ('naga', [(dict(hue=(150, 200), sat=(.25, 1)), ['061c2c', '104c68', '2484a4', '68c8dc'], 1), (dict(hue=(5, 62), sat=(.6, 1)), ['083448', '1484a8', '48d0e8'], 1), (dict(hue=(22, 50), sat=(.15, .6)), ['183c54', '4c88a8', '94ccdc'], 1)]),
    'nagacaster_wrathscale': ('nagacaster', [(dict(hue=(150, 205), sat=(.2, 1)), ['061c34', '14507c', '3490bc', '84d4ec'], 1), (dict(hue=(0, 50), sat=(.5, 1)), ['1c1048', '4844ac', '9094f0'], 1)]),
    'naga_bloodcursed': ('naga', [(dict(hue=(150, 200), sat=(.25, 1)), ['400c14', 'a43838', 'e87860', 'ffc0a0'], 1.25), (dict(hue=(5, 62), sat=(.6, 1)), ['280860', '7024d0', 'bc7cff'], 1)]),
    'nagacaster_bloodcursed': ('nagacaster', [(dict(hue=(150, 205), sat=(.2, 1)), ['501410', 'c04c2c', 'f89060', 'ffd0b0'], 1.15), (dict(hue=(0, 50), sat=(.5, 1)), ['280860', '7424d8', 'c080ff'], 1)]),
    # The Faction Champions' Druids in their forms (docs/raid-encounters.md): the Night Elf's moonkin and the Tauren's, and both sides' Tree of Life.
    'moonkin_nightelf': ('moonkincaster', [(dict(hue=(216, 260), sat=(.45, 1)), ['04080c', '101c24', '24404c', '48707c'], 1.3), (dict(hue=(165, 215), sat=(.6, 1)), ['1c1018', '4c2c3c', '785064', 'a88498'], 1.15), (dict(hue=(165, 230), sat=(.02, .6)), ['1c201c', '6c7064', 'b4b49c', 'f0ecd8'], .95), (dict(hue=(80, 150), sat=(.3, 1)), ['302c24', '8c8474', 'dcd4c0'], 1.1)]),
    'moonkin_tauren': ('moonkincaster', [(dict(hue=(216, 260), sat=(.45, 1)), ['140a04', '3c2210', '6c4424', '94683c'], 1.3), (dict(hue=(165, 215), sat=(.6, 1)), ['2c1806', '7c4c14', 'b4782c', 'dcac5c'], 1.15), (dict(hue=(165, 230), sat=(.02, .6)), ['3c2c1c', '94785c', 'd4c4a8', 'fcf8ec'], .95), (dict(hue=(80, 150), sat=(.3, 1)), ['302c28', '888480', 'dcdcd8'], 1.1)]),
    'treant_life': ('treantcaster', [(dict(hue=(270, 330), sat=(.3, 1)), ['4c2c04', 'a86c0c', 'e0a820', 'fcdc60'], 1.2), (dict(hue=(20, 50), sat=(.1, .7)), ['2c1c08', '7c5824', 'b48c44', 'e4c880'], 1.2), (dict(hue=(90, 150), sat=(.3, 1)), ['3c2c08', '9c7c1c', 'dcbc3c'], 1)]),
    # The Skybreaker's Sergeants in their gilt plate, and the Blistering Zombies who come for Valithria (the same page).
    'guardhuman_gilt': ('guardhuman', [(dict(sat=(0, .3), val=(.12, 1)), ['3c2404', '9c6810', 'e0a828', 'fce490'], 1.1)]),
    'vargul_blistered': ('vargul', [(dict(hue=(255, 345), sat=(.1, 1), val=(.2, 1)), ['1c2408', '4c5c20', '7c8c3c', 'b4c468'], 1.1), (dict(hue=(200, 254), sat=(.04, 1), val=(.12, 1)), ['1c2408', '5c7420', '98c030', 'd8f860'], 1.1), (dict(hue=(10, 45), sat=(.3, .9), val=(.1, .7)), ['1c1034', '40287c', '6848ac', '9c80d4'], 1.2)]),
    'treant_tender': ('treant', [(dict(hue=(25, 65)), ['48341a', 'a08648', 'e0cc88', 'fff4c8'], 1.4)]),
    'treant_corrupted': ('treant', [(dict(hue=(25, 65)), ['2c302e', '7c827c', 'c4c8c0', 'f4f6f0'], 1.35), (dict(hue=(170, 200), sat=(.3, 1)), ['400410', 'c01030', 'ff5068'], 1)]),
    'owlbeast_irradiated': ('owlbeast', [(dict(hue=(330, 40), sat=(.55, 1)), ['481448', 'a848a0', 'e88ce0', 'ffd0fc'], 1.1), (dict(hue=(20, 55), sat=(.1, .55)), ['6c3c74', 'c090c4', 'f4d4f4'], 1), (dict(hue=(200, 270), sat=(.2, 1)), ['1c0c24', '482454', '845090'], 1.5)]),
    'moth_vale': ('moth', [(dict(hue=(15, 60), val=(.12, 1)), ['2c2c34', '7c7c88', 'c4c4d0', 'ffffff'], 1.1), (dict(hue=(190, 225), sat=(.3, 1)), ['3c404c', '9ca4b4', 'e0e4f0', 'ffffff'], 1.1)]),
    'bear_grizzled': ('bear', [(dict(hue=(10, 45), sat=(.2, 1)), ['280e08', '743a28', 'ac6a4c', 'dca888'], 1.25)]),
    'bat_mist': ('bat', [(dict(hue=(345, 30), sat=(.25, 1)), ['080606', '241414', '5c201c', 'a84038'], 1.3)]),
    'turtle_snapper': ('turtle', [(dict(hue=(170, 230), sat=(.2, 1)), ['0c180a', '36521e', '688a3c', 'b0cc80'], 1.25), (dict(hue=(38, 90), sat=(.35, 1)), ['281c0c', '785a2c', 'bc9850', 'e8d090'], 1)]),
    'manawyrm_serpent': ('manawyrm', [(dict(hue=(180, 235)), ['1c342a', '5c8874', 'a0c4b0', 'f0fff4'], .95)]),
    'arcaneguard_patroller': ('arcaneguard', [(dict(hue=(235, 275)), ['1c140e', '4c3a26', '80683e', 'c4a870'], 1.0), (dict(hue=(276, 330)), ['901c08', 'f05020', 'ffcc70'], 1), (dict(hue=(5, 40), sat=(.3, 1)), ['400c08', 'a02c18', 'e06030'], 1)]),
    'arcaneguard_reaver': ('arcaneguard', [(dict(hue=(235, 275)), ['141c28', '40546c', '7c98b0', 'd4e8f8'], 1.0), (dict(hue=(276, 330)), ['0c60a0', '48c8ff', 'd8f8ff'], 1), (dict(hue=(5, 40), sat=(.3, 1)), ['18140f', '4c4038', '84766c'], 1)]),
    'gnoll_blackpaw': ('gnoll', [(dict(hue=(10, 48), sat=(.15, 1)), ['181412', '54483e', '94867a', 'd0c4b4'], 1.05)]),
    'satyr_nazzivus': ('satyr', [(dict(hue=(335, 9), sat=(.4, 1)), ['140e48', '4440b0', '8c90f0', 'd0d4ff'], 1), (dict(hue=(9, 45), sat=(.2, 1)), ['18081f', '542070', '9c58b0'], 1.4)]),
    'waterelemental_fouled': ('waterelemental', [(dict(hue=(165, 210), sat=(.1, 1)), ['3c0414', 'b01840', 'f05c8c', 'ffd4e0'], 1), (dict(hue=(20, 55), sat=(.3, 1)), ['1c080c', '581c24', '984048'], 1)]),
    'foresttrollaxe_amani': ('foresttrollaxe', [(dict(hue=(50, 95), sat=(.25, 1)), ['1c3c14', '58903c', '9ccc6c', 'd8f4a8'], 1.1), (dict(hue=(140, 175), sat=(.3, 1)), ['240828', '6c1c74', 'b448b0'], 1.5), (dict(hue=(8, 30), sat=(.45, 1)), ['240814', '701c34', 'b04464'], 1), (dict(hue=(225, 250), sat=(.3, 1)), ['240814', '701c34', 'a83c58'], 1.2)]),
    'foresttroll_shadowpine': ('foresttroll', [(dict(hue=(85, 170), sat=(.06, 1)), ['143020', '3c8450', '80c878', 'c4f0a8'], 1.05), (dict(hue=(185, 230), sat=(0, .12), val=(.5, 1)), ['38104c', '7c2c9c', 'c070d8'], 1), (dict(hue=(235, 290), sat=(.15, 1)), ['240818', '6c1c3c', 'a84468'], 1.2)]),
    'foresttrollhexer_shadowpine': ('foresttrollhexer', [(dict(hue=(96, 150), sat=(.4, 1)), ['240838', '6c249c', 'b86ce0'], 1.1), (dict(hue=(60, 96), sat=(.3, 1)), ['1c3c14', '58903c', '9ccc6c', 'd8f4a8'], 1.1)]),
    'furbolg_bristlelimb': ('furbolg', [(dict(hue=(18, 50), sat=(.2, 1)), ['080606', '281e18', '5c4a38', 'a88c60'], 1.05), (dict(hue=(190, 225), sat=(.2, 1)), ['0c2c0c', '2c742c', '70bc58'], 1)]),
    'furbolgshaman_bristlelimb': ('furbolgshaman', [(dict(hue=(18, 52), sat=(.15, 1)), ['080605', '241c16', '4c3c2c', '94784c'], .9)]),
    'strider_timber': ('strider', [(dict(hue=(195, 240)), ['0a181a', '2c4a4c', '64888a', 'a8c4c0'], 1.3), (dict(sat=(0, .16), val=(.12, 1)), ['0c1a1a', '405856', '88a09a', 'c8d8d0'], 1.1), (dict(hue=(330, 15), sat=(.2, 1)), ['1c2c2c', '506c68', '90a8a0'], 1)]),
    'dragonhawk_crazed': ('dragonhawk', [(dict(hue=(160, 262), sat=(.2, 1)), ['982008', 'f07414', 'ffc838', 'fff0a0'], 1), (dict(hue=(262, 345), sat=(.2, 1)), ['501008', 'bc3410', 'f87c2c', 'ffc070'], 1.1)]),
    'wretched_thirsting': ('wretched', [(dict(hue=(195, 250), sat=(.35, 1)), ['200406', '6c1418', 'a83428', 'e07858'], 1.1)]),
    'tideseer_siltfin': ('tideseer', [(dict(hue=(70, 130), sat=(.3, 1)), ['0a2450', '1c64b0', '44b0e8', 'a8ecff'], 1.05), (dict(hue=(35, 60), sat=(.4, 1)), ['2c4c08', '88c020', 'd0f048'], 1)]),
    'tideseer_blacksilt': ('tideseer', [(dict(hue=(70, 130), sat=(.3, 1)), ['5a1408', 'c84020', 'f88450', 'ffc8a0'], 1.1), (dict(hue=(35, 60), sat=(.4, 1)), ['24083c', '6c2cb0', 'b470f0'], 1), (dict(hue=(185, 230), sat=(.3, 1)), ['400c08', '983020', 'e07850'], 1)]),
    'tideseer_grimscale': ('tideseer', [(dict(hue=(70, 130), sat=(.3, 1)), ['1c1210', '4a342c', '7c6054', 'ac9080'], 1.05), (dict(hue=(35, 60), sat=(.4, 1)), ['1c0808', '541c20', '8c3840'], 1), (dict(hue=(185, 230), sat=(.3, 1)), ['14100e', '40302a', '74605a'], 1)]),
    # Serpentshrine, the Eye, Hyjal: the Coilfang naga, Greyheart, Tidewalkers and lurkers; the Crimson Hand, the astromancers, the phoenix-hawks; the Scourge.
    # Zul'Aman's: the Amani, green under red and green crests; the Sunwell's: the Sunblade in black, the Shadowsword lit green, the Legion.
    'zarithrian': ('drakkisath', [(dict(hue=(340, 14), sat=(.55, 1)), ['3a0c04', 'b8380c', 'f08a20', 'ffd060'], 1.35)]),  # (WoW's own reuse of Drakkisath's model: his banner of flames)
    # Ulduar: Ignis is Koralon's model gone blacker, Steelbreaker Emalon's in blue iron; Molgeim and Brundir are iron with bronze about them.
    'ignis': ('flamewatcher', [(dict(sat=(0, .3)), ['0c0a0c', '30282a', '5c4e4a', '948478'], 0.95), (dict(hue=(0, 60), sat=(.3, 1)), ['140a08', '40241a', '74462e', 'b07c50'], 0.85)]),
    'steelbreaker': ('stormwatcher', [(dict(), ['0c0c10', '34343c', '66666c', 'a8a8a4'], 1.05)]),
    'molgeim': ('ironvrykul', [(dict(sat=(0, .35)), ['14100e', '4a3c32', '847062', 'c4b09c'], 1), (dict(hue=(15, 60), sat=(.35, 1)), ['1c0c08', '502818', '885038', 'c09070'], 1)]),
    'brundir': ('irondwarf', [(dict(sat=(0, .35)), ['101214', '3a3e42', '6c7074', 'b0b4b0'], 1.05), (dict(hue=(15, 60), sat=(.35, 1)), ['3c3c34', '74746a', 'a8a89a', 'dcdccc'], 1.1)]),
    'faceless_horror': ('faceless', [(dict(hue=(60, 180), sat=(.12, 1)), ['140c2c', '40306c', '7460a8', 'b8a8dc'], 1.05)]),
    # Icecrown Citadel: Svalna, colder and brighter than the Val'kyr she leads.
    'svalna': ('valkyr', [(dict(hue=(170, 260), sat=(.1, 1)), ['0c2c3c', '2c7c9c', '70c8e0', 'd8f8ff'], 1.1)]),
    # The Trial of the Crusader: Dreadscale all ember, Acidmaw all bile, the traitor king paler for his second death.
    'dreadscale': ('jormungar', [(dict(hue=(230, 340)), ['140818', '40204c', '6c3c6c', 'b07898'], 1), (dict(hue=(0, 60)), ['200c06', '5c2810', '9c4c20', 'd48448'], 1), (dict(hue=(180, 229)), ['1c3454', '4c7ca4', '88b8d8', 'd0ecfc'], 1)]),
    'acidmaw': ('jormungar', [(dict(hue=(230, 340)), ['0c1808', '26401c', '4c7034', '94b464'], 1), (dict(hue=(0, 60)), ['1c1408', '4c3c1c', '80683c', 'bca870'], 1), (dict(hue=(180, 229)), ['4c3818', '9c7c3c', 'd8b86c', 'fff0b8'], 1.05)]),
    'anubarakk': ('anubarak', [(dict(hue=(80, 225), sat=(.2, 1)), ['100c28', '38347c', '6c74c0', 'b8d4f8'], 1.05)]),
    'shivarra_pain': ('shivarra', [(dict(hue=(200, 231), sat=(.45, 1)), ['240c08', '6c2c1c', 'a4543c', 'dc9478'], 1.0), (dict(hue=(100, 150)), ['3c0608', 'a01c1c', 'e8684c'], 1.0)]),
    'infernal_felflame': ('infernal', [(dict(sat=(0, .35)), ['10100c', '34342c', '64645c', '9c9c90'], 0.95)]),
    'frostwarder': ('stonerevenant', [(dict(), ['061028', '1a4078', '3c78b8', '86b8e4'], 0.95)]),
    'gurubashi_amani': ('drakkari', [(TROLL, ['142808', '406c28', '7ca44c', 'b8d084'], .72), (VIOLET, ['1c0404', '8c1410', 'e83820', 'ff7c50'], 1.5), (TEAL, ['1c1c3c', '444890', '8488c4'], 1.1)]),
    'gurubashaxe_amani': ('drakkari', [(TROLL, ['141c08', '58701c', '9cac3c', 'd4dc7c'], .72), (VIOLET, ['042008', '107c1c', '38d840', '98f880'], 1.5), (TEAL, ['082c34', '1c7480', '5cc0c0'], 1.15)]),
    'hakkaripriest_amani': ('drakkarioracle', [(TROLL, ['142808', '406c28', '7ca44c', 'b8d084'], .72), (CLOAK, ['200c24', '583068', '94589c', 'c08cc0'], .95), (RUST, ['08204c', '1864b4', '48b0f0'], 1), (GILT, ['4c2408', 'c06c1c', 'f8c058'], 1.1)]),
    'hakkaripriest_flame': ('drakkarioracle', [(TROLL, ['142808', '406c28', '7ca44c', 'b8d084'], .72), (CLOAK, ['280808', '781c18', 'b84430', 'e08c60'], .95), (RUST, ['280404', 'a01c10', 'f04c28'], 1), (GILT, ['4c3408', 'd09020', 'fce878'], 1.1)]),
    'gurubashberserker_amani': ('diretroll', [(dict(hue=(290, 345), sat=(.3, 1)), ['200808', '9c2014', 'e06030'], 1), (dict(sat=(.02, .3), val=(.3, 1)), ['142808', '446c28', '80a84c', 'b8d080'], .72), (dict(hue=(345, 20), sat=(.5, 1)), ['0c1030', '2c3878', '5c70b8'], 1)]),
    'bloodelf_sunblade': ('bloodelf', [(dict(hue=(340, 25), sat=(.45, 1)), ['080608', '241c20', '58484c'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['2c1008', '94441c', 'd89058'], 1)]),
    'bloodelf_shadowsword': ('bloodelf', [(dict(hue=(28, 60), sat=(.3, 1), part=1), ['0c0608', '301418', '6c343c'], 1), (dict(hue=(340, 25), sat=(.45, 1)), ['1c0404', '5c1410', 'a03c24'], 1.1), (dict(hue=(28, 60), sat=(.4, 1)), ['0c3004', '4ca818', 'c0ff58'], 1.1)]),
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
    'banshee_soul': ('banshee', [(dict(hue=(225, 325)), ['0c3050', '3898d8', 'b0f0ff'], 1)]),
    'succubus_pain': ('succubus', [(dict(hue=(300, 336), sat=(.2, .75), val=(.4, 1)), ['50343c', 'c4a09c', 'f8e4dc'], 1), (dict(hue=(350, 22), sat=(.3, 1)), ['3c0810', 'a02030', 'ec6c5c'], 1)]),
    'satyrrogue_boneslicer': ('satyrrogue', [(dict(hue=(308, 346), sat=(.45, 1)), ['200838', '5c2ca0', 'a070e0'], 1)]),
    'satyrrogue_defiler': ('satyrrogue', [(dict(hue=(308, 346), sat=(.45, 1)), ['300408', '9c1c1c', 'e86848'], 1)]),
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
    'nagacaster_priestess': ('nagacaster', [(dict(hue=(5, 54), sat=(.55, 1), val=(.4, 1)), ['0c4c2c', '1cac64', '7cf4b0'], 1), (dict(hue=(145, 207), sat=(.25, 1)), ['280c54', '5c2ca0', 'a474e0'], 1)]),
    'nagacaster_screamer': ('nagacaster', [(dict(hue=(145, 207), sat=(.25, 1)), ['4c140c', 'b0402c', 'e8b050'], 1)]),
    'nagacaster_witch': ('nagacaster', [(dict(hue=(5, 54), sat=(.55, 1), val=(.4, 1)), ['04383c', '0c8c94', '64dce0'], 1), (dict(hue=(145, 207), sat=(.25, 1)), ['3c3408', '94842c', 'e0d068'], 1)]),
    'tideseer_depth': ('tideseer', [(dict(hue=(140, 290), sat=(.25, 1)), ['3c5408', 'a4c41c', 'f0f05c'], 1), (dict(hue=(40, 60), sat=(.5, 1)), ['6c0c04', 'e02c14', 'ff7c50'], 1)]),
    'tideseer_shaman': ('tideseer', [(dict(hue=(140, 290), sat=(.25, 1)), ['7c2408', 'e87428', 'ffc070'], 1), (dict(hue=(40, 60), sat=(.5, 1)), ['280c54', '6c2cc0', 'b070f8'], 1)]),
    'tideseer_hydro': ('tideseer', [(dict(hue=(140, 290), sat=(.25, 1)), ['7c4c44', 'dca498', 'ffe0d8'], 1), (dict(hue=(40, 60), sat=(.5, 1)), ['5c0408', 'c41c1c', 'f46450'], 1)]),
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
    'ghoul_hyjal': ('ghoul', [(dict(hue=(33, 200), sat=(0, .35)), ['2c3438', '8ca4a4', 'dce8e0'], 1.1), (dict(hue=(340, 20), sat=(.5, 1)), ['3c0418', 'a01848', 'd84878'], 1)]),
    'necromancer_shadowy': ('necromancer', [(dict(hue=(20, 45), sat=(.5, 1)), ['3c0404', 'b01814', 'f05038'], 1.5), (dict(hue=(46, 62), sat=(.3, 1)), ['3c1470', '7c40c8', 'c090ff'], 1)]),
    # Karazhan, Gruul's Lair: the two-headed council, the brutes, the tower's hounds, bats, spiders, drakes and the skeletal horses of its stables.
    'gruull': ('grulloc', [(dict(hue=(15, 50), sat=(.4, 1), val=(.2, 1)), ['3c0806', 'a02418', 'd84c34', 'f8a07c'], 1), (dict(hue=(230, 345), sat=(.05, 1)), ['0c0606', '30201c', '5c4034', '8c6850'], 1.5), (dict(hue=(345, 15), sat=(.3, 1)), ['140808', '3c2018', '6c4030', '9c6c50'], 1.3)]),
    'kroshh': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['300604', '8c1c10', 'd03c24', 'f47c54'], 1), (dict(hue=(345, 12), sat=(.4, 1)), ['140a0a', '382020', '644038'], 1.1), (dict(hue=(20, 50), sat=(.5, 1)), ['48281c', '94705c', 'd8c0a8'], 1)]),
    'olmm': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['120c10', '3a2c34', '64505a', '94808a'], 1), (dict(hue=(345, 12), sat=(.4, 1)), ['2c0430', '7c1080', 'c43cc0'], 1.1)]),
    'kigler': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['2c5494', '7cacdc', 'b4d8f4', 'ecf8ff'], .9), (dict(hue=(345, 12), sat=(.4, 1)), ['0c2410', '205c2c', '4c9850'], 1.1)]),
    'blindeyes': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['6c3c20', 'c08858', 'f0c490', 'ffecc8'], 1.05)]),
    'gronnpriest': ('ogremage', [(dict(hue=(195, 245), sat=(.2, 1)), ['5c2c0c', 'a8642c', 'd89848', 'f8cc88'], 1.1), (dict(hue=(345, 12), sat=(.4, 1)), ['0c0414', '2c1040', '8c2cb0'], 1)]),
    'lairbrute': ('gordokk', [(dict(hue=(8, 30), sat=(.2, .56), val=(.45, 1)), ['8c1c0c', 'c8401c', 'ec7834', 'ffb060'], 1), (dict(hue=(345, 7), sat=(.5, 1)), ['4c2c08', 'a87420', 'f0c058', 'fff0b0'], 1.2)]),
    'phasehound': ('firehound', [(dict(hue=(335, 13), sat=(.12, 1)), ['1c1828', '4c4660', '8c84a0', 'c4bcd4'], .9), (dict(hue=(13, 62), sat=(.5, 1)), ['303850', '7480a8', 'a8b4d8', 'dce4fc'], 1.25)]),
    'dreadbeast': ('firehound', [(dict(hue=(335, 13), sat=(.12, 1)), ['04181c', '10444c', '2c7880', '64b0b0'], .9), (dict(hue=(13, 62), sat=(.5, 1)), ['3c2444', '8c5c94', 'c494c8', 'f0ccec'], 1.25)]),
    'rokadd': ('firehound', [(dict(hue=(335, 13), sat=(.12, 1)), ['a03804', 'e07c04', 'f8bc10', 'ffd830'], 1), (dict(hue=(13, 62), sat=(.5, 1)), ['30040c', '8c1418', 'c83028', 'e86848'], 1.1)]),
    'bigbadwolf': ('worgen', [(dict(hue=(200, 268), sat=(.05, 1)), ['08080c', '24242c', '54545e', 'a09ca0'], 1.2), (dict(hue=(28, 54), sat=(.5, 1)), ['3c1c04', '94581c', 'd8984c'], 1)]),
    'nightbayne': ('frostwyrm', [(dict(hue=(165, 215), sat=(.38, 1)), ['060404', '1c1614', '443832', '8c7460'], 1),  # (the ram's horns charred too)
        (dict(hue=(195, 240), sat=(.22, 1)), ['240800', '8c3404', 'e88018', 'ffd060'], 1.7), (dict(sat=(0, 1)), ['060404', '1c1614', '443832', '8c7460'], 1.1)]),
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
    'ossiriann': ('anubisath', [(dict(hue=(205, 250), val=(0, .5)), ['061c38', '105494', '2c90cc', '88dcf0'], 1.6), (dict(hue=(25, 60), sat=(.35, 1)), ['6c3c08', 'e0a020', 'fff080'], 1.15)]),
    'viscidius': ('ooze', [(dict(hue=(80, 150), sat=(.4, 1)), ['04382c', '10906c', '40d0a0', 'a8f4dc'], .8), (dict(hue=(40, 79), sat=(.1, 1)), ['4c3c14', 'c4a858', 'fff0b8'], 1.1)]),
    'ooze_flesh': ('ooze', [(dict(hue=(80, 150), sat=(.4, 1)), ['0a100c', '26382c', '4c6450', '88a084'], .95)]),
    'reaver_green': ('silithidreaver', [(dict(hue=(28, 62), sat=(.5, 1), val=(.3, 1)), ['041c18', '0c7c64', '28c89c', '9cf4d0'], 1), (dict(hue=(335, 28), sat=(.3, 1)), ['3c2814', '9c7848', 'dcc494'], 1)]),
    'reaver_yellow': ('silithidreaver', [(dict(hue=(28, 62), sat=(.5, 1), val=(.3, 1)), ['3c2804', 'b88c08', 'f0c81c', 'fff08c'], 1), (dict(hue=(335, 28), sat=(.3, 1)), ['3c1008', 'a03018', 'e07048'], 1)]),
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
    # Northrend's dungeons' coats: the Nexus's crystal frayer and keeper, Azjol-Nerub's cave beast, Volkhan's slag, the Oculus's azure drakes, Krystallus's shardlings.
    'frayer_crystal': ('frayer', [
        (dict(hue=(70, 260), sat=(.08, 1), val=(0, .35)), ['06302c', '14746c', '3cb8a4'], 2.0), (dict(hue=(70, 260), sat=(.08, 1)), ['0c5c58', '38b4a4', 'a0f4dc', 'f0fffa'], 1.0)]),
    'treant_crystal': ('treant', [(dict(), ['101c38', '3c5c94', '86b0e0', 'e4f6ff'], 1.25)]),
    'fungalgiant_cave': ('fungalgiant', [
        (dict(hue=(265, 340), sat=(.12, 1), val=(.45, 1)), ['3a140c', 'a8443c', 'e88074'], 1.0), (dict(hue=(265, 340), sat=(.12, 1)), ['3c1020', 'a04860', 'e08c98'], 1.8),
        (dict(hue=(200, 264), sat=(.1, 1)), ['241208', '6c4024', 'a87848', 'd0a878'], 1.1), (dict(hue=(150, 199), sat=(.1, .75)), ['2c1a0c', '7c5430', 'b88c58'], 1.2)]),
    'rockelemental_slag': ('rockelemental', [(dict(sat=(0, .42)), ['070608', '1c1a1e', '3c3a40', '7a7478'], .8), (dict(hue=(10, 60), sat=(.42, 1), val=(0, .5)), ['c03008', 'ff7020', 'ffb050'], 2.0)]),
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
        (dict(hue=(200, 268), sat=(.05, 1)), ['0a0e16', '2c3c54', '5c7696', '92a8c0'], 1.25),
        (dict(hue=(28, 54), sat=(.5, 1)), ['1c1608', '6a5a24', 'a89240'], 1)]),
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
        (dict(hue=(345, 30), sat=(.6, 1), val=(.3, 1)), ['7a4a04', 'dc9a14', 'ffd838', 'fff4a0'], 1)]),
    # Maraudon's dryads and Moonwood's Thornguard: a moss-green hide, golden hair.
    'dryadthorn': ('dryad', [(dict(hue=(4, 30), sat=(.25, .66)), ['20280e', '56662c', '94a45c'], 1), (dict(hue=(4, 14), sat=(.7, 1)), ['4c3408', 'b0842c', 'ecc868'], 1)]),
    # Edana Hatetalon: fair skin, red hair, red and gold feathers.
    'edana': ('harpy', [
        (dict(hue=(200, 234), sat=(.04, .39), val=(.25, 1)), ['7a4a38', 'c88e70', 'ecc0a0', 'fce0c8'], 1),
        (dict(hue=(238, 264), sat=(.25, 1)), ['5a1206', 'b83412', 'e8782a', 'f8c860'], 1.05),
        (dict(hue=(210, 237), sat=(.4, 1), val=(0, .62)), ['2a0606', '7a1810', 'c03a1c'], 1.2)]),
    # Foe Reaper 4000: slate-blue overalls over the straw.
    'foereaper': ('harvestgolem', [
        (dict(hue=(48, 120), sat=(.08, .62)), ['10161c', '30424f', '527088', '86a2b4'], 1.05),
        (dict(hue=(15, 34), sat=(.4, 1)), ['0c0806', '30241c', '5c4838'], 1)]),
    # Ol' Sooty: soot-black, a pale muzzle.
    'sooty': ('bear', [(dict(hue=(8, 45), sat=(.42, 1)), ['06070a', '1c2028', '3a414e', '6c7686'], 1.05)]),
    # Maggot Eye: a rotting gnoll, dirty cream with raw sores.
    'maggoteye': ('gnoll', [
        (dict(hue=(5, 50), sat=(.44, 1), val=(.2, .8)), ['2a1014', '6a2a34', '94504c'], 1.1),
        (dict(hue=(13, 52), sat=(.08, .44), val=(.3, 1)), ['1e1a0e', '4e4a2c', '84804e', 'b0a878'], .85)]),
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
    # Deathclasp: crimson shell, bone white where it's worn.
    'deathclasp': ('scorpid', [(dict(hue=(255, 345)), ['140204', '560a10', '962420', 'd8a890'], .9)]),
    # Lord Banehollow: grey-mauve skin, black plate edged in gold, crimson wings.
    'banehollow': ('dreadlord', [
        (dict(hue=(265, 310), sat=(.5, 1)), ['24040e', '801238', 'd03c68'], 1.3),
        (dict(hue=(25, 50), sat=(.5, 1), val=(.3, 1)), ['3a2a10', '94702c', 'dcb868'], 1),
        (dict(hue=(145, 215), sat=(.2, 1)), ['08060a', '2a1c24', '54384a'], 1.2),
        (dict(hue=(255, 300), sat=(.05, .4)), ['1e1626', '4e4258', '8a7a92'], 1)]),
    # Balnazzar: ashen skin, violet wings, plate edged in burnished orange.
    'balnazzar': ('dreadlord', [
        (dict(hue=(265, 310), sat=(.5, 1)), ['18042a', '5a0c94', 'a43ce0'], 1.3),
        (dict(hue=(25, 50), sat=(.5, 1), val=(.3, 1)), ['4a2408', 'b46a1c', 'f4ac50'], 1),
        (dict(hue=(145, 215), sat=(.2, 1)), ['08040c', '241030', '4c2468'], 1.2),
        (dict(hue=(255, 300), sat=(.05, .4)), ['16141c', '46424e', '827e8a'], 1)]),
    # Mutanus: a corpse-white murloc, red fins.
    'mutanus': ('murloc', [
        (dict(hue=(75, 190), sat=(.3, 1)), ['2c3036', '6c7278', 'a6aaaa', 'd6d2ca'], 1),
        (dict(hue=(345, 30), sat=(.6, 1), val=(.3, 1)), ['5a0a08', 'c02018', 'f04a30'], 1)]),
    # Northrend's (Steve, 2026-12-23), after their Wrath pictures. Old Crystalbark: grey-brown bark, violet leaves and lilac crystal.
    'crystalbark': ('treant', [
        (dict(hue=(160, 210), sat=(.2, 1)), ['7a2a9c', 'd878f4', 'ffe0ff'], 1),
        (dict(val=(0, .42)), ['0e0a14', '4a1c7c', '7c34b8', 'a45ce0'], 1.9),
        (dict(), ['2a2024', '6c5a5c', 'a8948c', 'd4c4ba'], 1)]),
    # Perobas: grey fur, brown leather.
    'perobas': ('worgen', [
        (dict(hue=(200, 268), sat=(.05, 1)), ['14161a', '4a4e56', '868c94', 'c4c8cc'], 1.35),
        (dict(hue=(28, 54), sat=(.5, 1)), ['1e1008', '6a3c1c', 'a86c38'], 1)]),
    # Thel'zan: violet robes, pale bone, dull gold.
    'thelzan': ('araj', [
        (dict(hue=(330, 14), sat=(.5, 1)), ['140c28', '46327c', '8068b8'], 1),
        (dict(hue=(15, 55), sat=(.05, .45), val=(.4, 1)), ['3a4430', '98a47c', 'd8dcb8', 'f4f4dc'], 1),
        (dict(hue=(190, 230), sat=(.4, 1)), ['0a3a4c', '30a8b8', 'b0f4f4'], 1)]),
    # Ursoc: raw red-brown hide.
    'ursoc': ('bear', [(dict(hue=(8, 45), sat=(.2, 1)), ['1c0606', '5c1a14', '943428', 'c0644c'], 1.15)]),
    # Drakuru: teal skin, brown plate, an orange crest.
    'drakuru': ('mossflayer', [
        (dict(hue=(36, 56), sat=(0, .135), val=(.5, 1)), ['7a2008', 'd85c1c', 'ffa04c'], 1.3),
        (dict(hue=(340, 34), sat=(.12, 1)), ['3c1c0c', '7c4424', 'b07848'], 1),
        (dict(hue=(35, 130), sat=(.1, 1), val=(.1, 1)), ['04201e', '125048', '2c8878', '6cc0a8'], 1.1)]),
    # King Krush: leaf green, dark-striped, a pale belly.
    'krush': ('trex', [
        (dict(hue=(345, 28), sat=(.5, 1), val=(.3, 1)), ['0c2004', '2c5c0c', '62981c', 'a4cc3c'], .95),
        (dict(hue=(28, 60), sat=(.1, .5), val=(.45, 1)), ['5c5c34', 'a8a870', 'dcdcac', 'f0f0d0'], .95)]),
    # The Time-Lost Proto-Drake: tarnished gold, dusky pink wings.
    'timelost': ('protodrake', [
        (dict(hue=(195, 260), sat=(0, .4), val=(.4, 1)), ['4c241c', 'a4684c', 'd09c78', 'ecc8a4'], 1),
        (dict(hue=(150, 260), sat=(.1, 1)), ['1a1006', '5c4014', '9c7228', 'd8b060'], 1.2)]),
    # The Black Knight: black plate, red-lit.
    'blackknight': ('trialknight', [(dict(hue=(345, 40), sat=(.6, 1), val=(.3, 1)), ['180404', '6c1010', 'b82c20', 'ff8060'], 1), (dict(sat=(0, .55)), ['08080c', '1e1e28', '3a3a48', '74748a'], 1.2)]),
    # Archavon: slate and frost-blue stone, no moss.
    'archavon': ('stonewatcher', []),  # (his own body, as in the Vault)
    # Outland's. Dimensius: void-violet, his bindings dark crimson and silver.
    'dimensius': ('voidwalker', [
        (dict(hue=(190, 290), sat=(.15, 1)), ['04020c', '1a1040', '44289c', 'a884ff'], 1),
        (dict(hue=(10, 60), sat=(.3, 1)), ['24040c', '78182c', 'c04858', 'f0d8dc'], 1)]),
    # Alzzin: green skin, rust-red fur and mane.
    'alzzin': ('satyr', [
        (dict(hue=(338, 9), sat=(.45, 1)), ['0e2014', '2e5638', '5e8a5c', '9cb88c'], 1.15),
        (dict(hue=(14, 31), sat=(.5, 1)), ['240c04', '7a3410', 'c4661e', 'f0a458'], 1.25)]),
    # Outland's guardians on its mobs' bodies: Boglash glowing white and indigo, Terokk black-plumed with a violet crest.
    'boglash': ('marshstrider', [
        (dict(hue=(165, 215), sat=(.15, 1)), ['0c1440', '2c54a8', '70c8f0', 'f0ffff'], 1.15)]),
    'terokk': ('arakkoa', [
        (dict(hue=(85, 185), sat=(.15, 1)), ['08060e', '1e1830', '40345c', '7c6ca0'], 1.1),
        (dict(hue=(10, 45), sat=(.6, 1), val=(.4, 1)), ['2c1060', '7838d0', 'c890ff', 'f0dcff'], 1)]),
    # Outland's hydras (Aku'mai's body) in marsh green, and its mobs' other coats, one a zone as WoW's.
    'hydra': ('akumei', [
        (dict(hue=(5, 45), sat=(.55, 1), val=(.3, 1)), ['3c2c08', '947018', 'd8b838', 'f4e890'], 1),
        (dict(sat=(0, 1)), ['0c1c10', '2c5230', '5c8c4c', 'a8c878'], 1)]),
    'eagle': ('rareeagle', [(dict(hue=(32, 60), sat=(.6, 1), val=(.45, 1)), ['7a4a10', 'd89820', 'ffd860'], 1), (dict(val=(.02, 1)), ['6c5c54', 'b8a08c', 'ecd8c0', 'fff6e8'], 1.5)]),  # (the Stormcrest Eagle's cream)
    'kobold_snow': ('kobold', [  # (the snobolds: a violet-pink muzzle, blue eyes, an olive shirt, icicles for wax)
        (dict(hue=(4, 13), sat=(.8, 1), val=(.78, 1)), ['0c3c74', '1c84d0', '74dcff'], 1), (dict(hue=(2, 17), sat=(.6, 1), val=(.1, .77)), ['1c2010', '4c5428', '808a4c'], 1.2), (dict(hue=(335, 14), sat=(.2, .59)), ['4c3048', '94687c', 'd49cac', 'f0ccd4'], 1),
        (dict(hue=(90, 140), sat=(.2, 1)), ['3c78a8', '8cc8e8', 'd8f4ff'], 1.1), (dict(hue=(15, 45), sat=(.5, 1)), ['1c1826', '4a4258', '8a8098', 'c8c0d0'], 1.1)]),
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
    # The kinds nobody had checked for (2026-12-28; scripts/wow-maps/passed.txt), each from its own zone's picture.
    # Lake, Sawfin and Hooktooth Frenzies: blue flanks, a yellow face and belly, red-edged fins.
    'frenzy_gold': ('frenzy', [
        (dict(hue=(8, 50), sat=(.45, 1)), ['3c0c10', 'b4202c', 'f0b818', 'fff070'], 1.1),
        (dict(hue=(125, 172), sat=(.2, 1), val=(.45, 1)), ['5c3c04', 'c89410', 'f8d838', 'fff8a0'], 1),
        (dict(hue=(125, 200), sat=(.2, 1)), ['040c30', '1030a0', '2860e0', '80b8ff'], 1.3)]),
    # Drakkari Frenzies: coral, the back and fins violet.
    'frenzy_coral': ('frenzy', [
        (dict(hue=(8, 50), sat=(.45, 1)), ['401008', 'a83824', 'e87050', 'ffc0a0'], 1.1),
        (dict(hue=(125, 172), sat=(.2, 1), val=(.45, 1)), ['584048', 'a08088', 'd8b8b8', 'fff0e8'], 1),
        (dict(hue=(125, 200), sat=(.2, 1)), ['140c30', '382080', '6040b8', 'b098e8'], 1.3)]),
    # Shimmerscale Eels: dark green scales, pale ice fins.
    'eel_shimmer': ('eel', [
        (dict(hue=(215, 262), sat=(.45, 1)), ['04140c', '184030', '346850', '88b8a0'], 1.1),
        (dict(hue=(255, 340), sat=(.08, 1)), ['3c7c88', '7cc0c8', 'c0ecf0', 'f4ffff'], 1)]),
    # The Eyes of Culuthas: slate blue, violet eyes and crest.
    'beholder_blue': ('beholder', [
        (dict(hue=(335, 20), sat=(.35, 1)), ['0a1024', '28406c', '4c6c98', '90b4d0'], 1.1),
        (dict(hue=(340, 40), sat=(.05, .35), val=(0, .5)), ['140830', '402080', '7848b8', 'b088e8'], 1.2),
        (dict(sat=(0, .2), val=(.8, 1)), ['8020e0', 'c060ff', 'f0c0ff'], 1)]),
    # Arctic Grizzly Cubs: white.
    'bearcub': ('bear', [(dict(hue=(10, 45), sat=(.2, 1)), ['5c544c', 'a89c90', 'e0d8cc', 'fffaf0'], 1.3)]),
    # Agitated Orc Spirits: an orc in one pale blue.
    'orcspirit': ('orc', [(dict(), ['0c2438', '386888', '80b8d0', 'e8faff'], 1.1)]),
    # Wandering Shadows, Blightguards and the Eyes of Dar'Khan: black smoke, pale eyes.
    'shade': ('voidwraith', [(dict(sat=(0, .2), val=(.85, 1)), ['c0a020', 'f0d040', 'fff0a0'], 1), (dict(), ['060605', '1c1c18', '38372f', '5c5a4e'], 1)]),
    'bear_icepaw': ('bear', [(dict(hue=(10, 45), sat=(.2, 1)), ['3c3834', '948c80', 'd8d0c4', 'f8f4ec'], 1.3)]),
    'hydra_orange': ('akumei', [(dict(hue=(15, 45), sat=(.4, 1)), ['8c5c18', 'd8a040', 'f8d880'], 1), (dict(sat=(0, .25)), ['3c1404', '9c480c', 'e08424', 'f8c468'], 1.05)]),
    'rockelemental_jade': ('rockelemental', [(dict(hue=(20, 50), sat=(.7, 1), val=(.6, 1)), ['a83c04', 'f09018', 'ffe070'], 1), (dict(), ['04201c', '105048', '24947c', '74d0b0'], 1.1)]),
    'footpad_dalaran': ('footpad', [(dict(hue=(20, 42), sat=(.7, 1), val=(.35, 1)), ['3c0c58', '8024a8', 'b860d8'], 1), (dict(hue=(195, 260), sat=(.15, 1)), ['1c0830', '4c1878', '8038b0', 'd0b8dc'], 1.4)]),
    'durnholde_deserter': ('durnholde', [(dict(hue=(195, 260), sat=(.12, 1)), ['1c140c', '5c4830', '9c845c', 'dcd0b0'], 1.25)]),
    'ghoul_ravenclaw': ('ghoul', [(dict(), ['1c0404', '64140c', 'a83420', 'd89078'], 1.1)]),
    'lioness_crag': ('lioness', [(dict(hue=(15, 45), sat=(.35, 1)), ['54280a', '9c5c1c', 'c8842c', 'e8b860'], .92)]), # (spotted: SPOTS)
    'scarletpeasant_farmer': ('scarletpeasant', [(dict(hue=(10, 35), sat=(.15, 1), part=1), ['2c3c5c', '5078a0', 'a8c0d4', 'e8ecec'], .95), (dict(hue=(200, 260)), ['14100a', '40341c', '78683c', 'b0a070'], 1.3)]),
    'scarletpeasant_deckhand': ('scarletpeasant', [(dict(hue=(10, 35), sat=(.15, 1), part=1), ['6c1414', 'a83028', 'e0d0c0', 'fcf8f0'], 1), (dict(hue=(200, 260)), ['180806', '481c14', '84402c', 'b87850'], 1.3)]),
    'shivarra_destiny': ('shivarra', [(dict(hue=(195, 260), sat=(.3, 1)), ['14060a', '40141c', '782c34', 'b8686c'], 1.1), (dict(hue=(65, 130), sat=(.4, 1), val=(.7, 1)), ['b82404', 'f87010', 'ffd870'], 1)]),
    'lostone_tuurem': ('lostone', [(dict(hue=(15, 45), sat=(.5, 1)), ['0c0c18', '28284c', '4c4c84', '8088b4'], 1.1), (dict(hue=(25, 70), sat=(.1, .5)), ['0c1018', '2c3440', '545c70', '8c94a8'], 1)]),
    'clefthoofcalf': ('clefthoof', [(dict(), ['0c0604', '38201a', '6c4838', 'a88870'], 1)]),
    'chimaera_bladewing': ('chimaera', [(dict(hue=(20, 55), sat=(.35, 1)), ['1c2404', '586c0c', '98a828', 'dce070'], 1), (dict(hue=(200, 290), sat=(.05, 1)), ['0c1004', '2c3810', '586828', '94a050'], 1.3), (dict(hue=(335, 20), sat=(.3, 1)), ['140c04', '3c2c0c', '6c541c'], 1.3)]),
    'woodbandit_wyrmcult': ('woodbandit', [(dict(hue=(48, 110), sat=(.25, 1)), ['180608', '481418', '7c2c2c', 'a85c50'], 1.5), (dict(hue=(340, 10), sat=(.5, 1)), ['0c0808', '2c1818', '483030'], .9), (dict(hue=(200, 250), sat=(.05, 1)), ['14100e', '3c302c', '786458', 'b09c88'], 1)]),
    'fleshbeast_fiend': ('fleshbeast', [(dict(hue=(265, 325), sat=(.3, 1)), ['04060c', '141c30', '2c3850', '586884'], 1), (dict(hue=(325, 12), sat=(.4, 1)), ['0c0a14', '28243c', '6c2434', 'c03030'], .85)]),
    'golemling_fel': ('golemling', [(dict(hue=(5, 62), sat=(.45, 1)), ['082c02', '1c7004', '48b80c', 'a8f030'], .85)]),
    'gnomebot_sentry': ('gnomebot', [(dict(hue=(190, 250), sat=(.08, 1)), ['3c0c04', 'a83410', 'e87028', 'ffc080'], 1.2)]),
    'harvestgolem_collector': ('harvestgolem', [(dict(hue=(20, 160), sat=(.2, 1)), ['0c0e14', '282e3c', '4c5466', '8890a0'], .85), (dict(hue=(200, 225), sat=(.3, 1)), ['14181f', '343c4c', '5c6478'], 1)]),
    'rhinocalf': ('rhino', [(dict(hue=(195, 260), sat=(.1, 1)), ['1a120e', '463630', '766050', 'a69078'], 1.05), (dict(sat=(0, .3), val=(0, .72)), ['1a120e', '4c3a30', '806a58', 'b4a08a'], 1.1)]),
    'crusader_scourged': ('crusader', [(dict(hue=(340, 18), sat=(.5, 1)), ['040c24', '142c64', '2c549c', '80a0d0'], 1.1), (dict(hue=(8, 40), sat=(.15, .5), val=(.6, 1)), ['40483c', '84907c', 'b8c4b0'], .95)]),
    'turtle_sand': ('turtle', [(dict(hue=(185, 230), sat=(.2, 1)), ['34302a', '78705e', 'aca48c', 'dcd8c4'], 1.1), (dict(hue=(40, 90), sat=(.3, 1)), ['241c14', '5c4c3c', '907c68', 'c4b4a0'], 1)]),
    'vulture_crow': ('vulture', [(dict(hue=(345, 45), sat=(.25, 1)), ['060608', '181a20', '34363e', '5c6068'], .9), (dict(val=(0, .7)), ['040406', '101218', '282c34', '50545c'], 1)]),
    'drake_emerald': ('drake', [(dict(hue=(335, 25), sat=(.3, 1)), ['04240c', '0c6c34', '2cb468', '98f0b8'], 1.4), (dict(), ['0c3018', '3c8c58', '90dca0', 'e0ffe4'], 1.05)]),
    'plaguebrewer_technician': ('plaguebrewer', [(dict(hue=(225, 330), sat=(.12, 1)), ['0c1008', '2c3420', '58644a', '949c78'], 1.2), (dict(hue=(12, 40), sat=(.5, 1)), ['1c1408', '4c3c1c', '80682c'], 1)]),
    'mossflayer_drakuru': ('mossflayer', [(dict(hue=(300, 60), sat=(.03, 1)), ['081420', '1c4458', '40849c', '94c8d0'], 1.1)]),
    'ooze_mamtoth': ('ooze', [(dict(hue=(70, 140), sat=(.3, 1)), ['1c3050', '4c6c98', '88a8cc', 'd0e8f8'], 1)]),
    'runeconstruct_drakkari': ('runeconstruct', [(dict(hue=(190, 240), sat=(.4, 1)), ['60c8d8', 'b8f8ff', 'ffffff'], 1), (dict(), ['140c08', '442c20', '7c5844', 'b89880'], 1.15)]),
    'windserpent_quetz': ('windserpent', [(dict(hue=(80, 170), sat=(.3, 1)), ['0c0a0a', '3c3230', '9c8c7c', 'f0e8dc'], 1.25), (dict(hue=(30, 80), sat=(.2, 1)), ['544438', 'a89480', 'e4dccc'], 1)]),
    'satyrcaster_unbound': ('satyrcaster', [(dict(hue=(230, 290), sat=(.3, 1)), ['1c2034', '505c80', '98a4c8', 'e8ecfc'], 1.2)]),
    'serpent_sandfury': ('serpent', [(dict(hue=(0, 62), sat=(.45, 1)), ['04302c', '148070', '40d0b0', 'b0ffe4'], .95)]),
    'sapphirewasp': ('silithidwasp', [
        (dict(hue=(120, 175), sat=(.15, 1)), ['040c2c', '1438a4', '3c7cf0', 'b8e0ff'], 1),
        (dict(hue=(5, 45), sat=(.35, 1)), ['2c1050', '7844b8', 'd0a4f4'], 1)]),
    # Ice elementals: clear pale ice, lit cyan inside.
    'iceelemental': ('rockelemental', [
        (dict(hue=(15, 55), sat=(.6, 1), val=(.7, 1)), ['1888b8', '50d8f4', 'dcffff'], 1),
        (dict(hue=(10, 60), sat=(.05, 1)), ['1c4c78', '4c8cbc', '8cc4e0', 'd8f4fc'], 1.1),
        (dict(val=(.08, 1)), ['0c1c44', '2c5c98', '78b4dc'], 1.4)]),
}
# The other companions' coats, each after its picture in the census of WoW's (docs/companions.md): pet-<name>.webp.
HIDE, STRIPE, FUR = dict(hue=(230, 345), sat=(.12, 1)), dict(hue=(140, 229), sat=(.15, 1)), dict(hue=(5, 60), sat=(.15, 1))
PETS = {
    'crimsonsnake': ('snake', [(dict(hue=(20, 60), val=(.3, 1)), ['3a0606', '9a1c14', 'd84430'], .9), (dict(sat=(0, .3)), ['200404', '7a1410', 'c03024'], 1)]),
    'dunmoroghcub': ('bear', [(FUR, ['08080e', '20202e', '3a3a50', '6a6880'], 1)]),
    'mulgorehatchling': ('strider', [(dict(hue=(150, 260), val=(.3, 1)), ['3a1428', 'a03c70', 'e880ac', 'ffc4d8'], 1.1)]),
    'durotarscorpion': ('scorpid', [(dict(hue=(230, 345), sat=(.1, 1)), ['1c1206', '7a5414', 'd0a030', 'ffe48c'], 1)]),
    'hornedowl': ('owl', [(dict(), ['1c0c04', '7a3c10', 'd08030', 'f8d8a0'], 1)]),
    'sproutling': ('treant', [(dict(hue=(25, 75)), ['100c14', '3a3048', '6c5c80', 'a898b8'], 1)]),
    'worgpup': ('worg', [(dict(hue=(265, 355)), ['1c1610', '5e5040', 'a08a6c', 'ecd8bc'], 1.3)]),
    'smoulderweb': ('spider', [(dict(), ['0c2c4c', '3c88c0', '9cdcf4', 'f0ffff'], 1.9)]),
    'smoky': ('gnomebot', [(dict(hue=(195, 290)), ['1c180c', '6a6238', 'b4a86c', 'f0e8bc'], 1.35)]),
    'strandcrawler': ('crab', [(dict(hue=(20, 46), sat=(.45, 1)), ['3a0a04', 'b83410', 'f47028', 'ffc080'], 1), (dict(hue=(46, 200)), ['5a2010', 'd07848', 'ffd0a0'], 1)]),
    'cobra': ('serpent', [(dict(hue=(130, 200), sat=(.2, 1)), ['0a1040', '2440a0', '4c80dc', 'a4c8ff'], 1.4)]),
    'murky': ('murloc', [(dict(hue=(75, 190), sat=(.3, 1)), ['0c2040', '2c62a8', '64a4dc', 'c4e4f8'], 1.05), (dict(hue=(345, 30), sat=(.75, 1), val=(.5, 1)), ['7a3404', 'e07c14', 'ffb838', 'ffe8a0'], 1)]),
    'protowhelp': ('protodrake', [(dict(hue=(180, 270), sat=(.12, 1)), ['1c0402', '7a180c', 'd04420', 'ffa060'], 1.4)]),
    'windridercub': ('wyvern', [(dict(hue=(340, 60), sat=(.2, 1)), ['200608', '6c2024', 'b8504c', 'f0a894'], 1.15)]),
    'hippogryph': ('hippogryph', [(dict(hue=(170, 290), sat=(.2, 1)), ['06201c', '14685c', '30b09c', 'a0ecd8'], 1.3), (dict(hue=(5, 60), sat=(.2, 1)), ['3a1802', 'b05810', 'f49a30', 'ffdc90'], 1.2)]),
    'spectraltiger': ('tiger', [(dict(hue=(5, 45), sat=(.3, 1), val=(.3, 1)), ['144878', '48a0e0', 'a8e4ff', 'f0ffff'], 1.05), (dict(sat=(0, .35), val=(.4, 1)), ['7cc0e8', 'd0f4ff', 'ffffff'], 1), (dict(), ['0c2c64', '1c5098', '3478c0'], 1.5)]),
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
        m = pick(hsv, **{k: x for k, x in which.items() if k not in ('part', 'where')}) & ~done
        if which.get('part'): m &= part(src, mx.shape)
        if which.get('where'): m &= which['where'](mx.shape)
        out[m] = ramp(np.clip(hsv[2][m] * gain, 0, 1), stops)
        done |= m
    return Image.fromarray(np.dstack([out, a[..., 3]]).round().astype('uint8')).convert('RGB' if im.mode == 'RGB' else 'RGBA')


def spots(im, n, r, dark, over):
    """Dark broken rings (a leopard's) scattered over the texels whose brightness and saturation lie past `over`."""
    k = 3; big = im.convert('RGB').resize((im.width * k, im.height * k)); d = ImageDraw.Draw(big); rnd = np.random.default_rng(7); px = np.asarray(im.convert('HSV')); at = []
    for x, y in rnd.uniform(0, 1, (n * 12, 2)) * (im.width, im.height):
        if len(at) >= n: break
        if px[int(y), int(x), 1] < over[0] or px[int(y), int(x), 2] < over[1] or any((x - a) ** 2 + (y - b) ** 2 < (r * 2.7) ** 2 for a, b in at): continue
        at.append((x, y)); q = r * rnd.uniform(.75, 1.15) * k; a = rnd.uniform(0, 360); box = [x * k - q, y * k - q, x * k + q, y * k + q]
        d.arc(box, a, a + 150, fill=dark, width=max(2, int(q * .55))); d.arc(box, a + 190, a + 310, fill=dark, width=max(2, int(q * .55)))
    return big.resize(im.size, Image.LANCZOS)


SPOTS = {'lioness_crag': (420, 7, '#3c200c', (70, 110))}


if __name__ == '__main__':
    folder, names = Path(sys.argv[1]), sys.argv[2:] or list(COATS)
    for n in [n for n in names if n in PETS] or ([] if sys.argv[2:] else PETS):
        mob, rules = PETS[n]
        coat(folder / f'{mob}.webp', rules).save(OUT / f'pet-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'pet-{n}.webp').stat().st_size // 1024, 'KB')
    for n in [n for n in names if n in COATS]:
        mob, rules = COATS[n]
        im = coat(folder / f'{mob}.webp', rules)
        (spots(im, *SPOTS[n]) if n in SPOTS else im).save(OUT / f'g-{n}.webp', quality=88, method=6)
        print(n, (OUT / f'g-{n}.webp').stat().st_size // 1024, 'KB')
