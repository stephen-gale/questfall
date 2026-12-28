#!/usr/bin/env python3
"""The mounts' other coats: a mount's own atlas recoloured, read off WoW's own model of each (by its display id: mobs/mount_*/reference-brief.md
on questfall-models).

    node scripts/mounts/atlas.mjs <dir> elekk drake mount_wolf ...     (each body's atlas out of its GLB, as <dir>/<mob>.webp)
    python3 scripts/mounts/coats.py <dir> [kind-coat ...]       (writes public/models/mount-<kind>-<coat>.webp)

A coat is the atlas it starts from (a body's in <dir>, or another coat already in public/models) and its rules, as in guardian_tints.py:
which texels, by hue, saturation and brightness (or by the part of the body: masks.py), and the colours they take from dark to light. The birds' are strips (strips.py).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]
from guardian_tints import OUT, coat
from strips import STRIPS

def of(kind, part, **more):
    """The texels of one part of a body, by its mask (masks.py)."""
    return dict(where=lambda shape: np.asarray(Image.open(Path(__file__).resolve().parent / 'masks' / f'{kind}-{part}.png').convert('L').resize(shape[::-1])) > 127, **more)
def _(hue=None, s0=0, s1=1, v0=0, v1=1): return dict(hue=hue, sat=(s0, s1), val=(v0, v1))
def c(s): return s.split()
ALL = _()
GOLD, CREAM = _((15, 60), .45, 1), _((15, 75), 0, .45)   # (the palomino's hide, and its mane, tail and the feather at its hooves)
HIDE, TUSK = _((170, 330)), _((5, 60), .12)              # an elekk's
FUR, KID = _((5, 45), .3), _((40, 300), 0, .3)           # a mammoth's
PELT = _((0, 40), .32)                                   # a bear's
QUILL, TAWNY, DOWN = _((5, 50), .4, 1, 0, .42), _((5, 50), .4, 1, .42), _(None, 0, .25)          # a gryphon's: brown feathers, gold hide and beak, white hackle
PINK, LION, MANE = _((320, 22), .1, .5, .4), _((18, 50), .4, 1, .38), _((330, 50), .3, 1, 0, .5)   # a wyvern's: wings, hide, mane
BLUE, TEAL, BARK = _((186, 250), .2), _((120, 185.9), .2), _((0, 60), .1)                        # a hippogryph's: feathers, wings, hind legs
SAIL, SCALE, HORNY = _((14, 60), .1, .52, .42), _((330, 14), .3), _((14.01, 50), .3)               # a drake's: wing skins, scales, feet and belly
NSAIL, NSCALE, NBACK = _((239, 320), .3), _((140, 199), .2), _((199.01, 238.9), .2)              # a nether drake's: wing skins, body, limbs
CLAW, PSAIL, PSCALE = _((150, 260), 0, .4, .5), _((190, 260), .2, .55, .2, .8), _((150, 260), .4)  # a proto-drake's: spines, wing skins, scales
RIB, COLD = _(None, 0, .34), _((160, 215), .34)          # a frost wyrm's: bones, the light in them
GLOW, FIN, RAY = _((292, 340), .3, .75, .55), _((240, 320), 0, .38, .5), _((235, 330), .25)      # a nether ray's
CORAL, VANE, EDGE = _((282, 345), .35), _((214, 281.9), .3), _((150, 213.9), .25)                # a dragonhawk's: body, wings, their edges
COAT = _((190, 245), .22, 1, .08)                        # the plain blue cat's (sabre-war)
PAINT, BRASS = _((345, 22), .45), _((22.01, 48), .5)     # a mechanostrider's
HIDER, BAND, PLUME = _((262, 335), .12), _((185, 261.9), .3), _((140, 184.9), .4)                # a raptor's: hide, stripes, feathers
KFUR = _((320, 40), .08, .5)

GREY = c('1c1e20 44484c 74787c a8acb0')
def elekk(h, t): return 'elekk', [(TUSK, c(t), .9), (HIDE, c(h), 1.1), (_(None, 0, .12, 0, .7), c(h), 1.1)]
def talbuk(r, beard, horn='0c0c10 2c2c34 50505a 84848c', feet='24242a 5c5c62 94949a c8c8cc', stripe='0c0c12 24242e 40404c 6c6c78'):
    return 'talbuk', [(of('talbuk', 'horns'), c(horn), 1), (of('talbuk', 'feet'), c(feet), 1.8), (of('talbuk', 'stripe'), c(stripe), .8), (_(None, 0, .1, .3), c(beard), .95), (ALL, c(r), .95)]
def mammoth(f, k): return 'mammoth', [(of('mammoth', 'tusks'), c('4c3818 9c8048 d0b878 f0e4b8'), .95), (FUR, c(f), 1.05), (KID, c(k), 1.1)]
def bear(p): return 'bear', [(PELT, c(p), 1.35)]
def gryphon(q, t, d, beak=None, claw=None): return 'gryphon', ([(of('gryphon', 'beak', val=(.12, 1)), c(beak), 1)] if beak else []) + ([(of('gryphon', 'claws'), c(claw), 1)] if claw else []) + [(QUILL, c(q), 1.7), (TAWNY, c(t), .9), (DOWN, c(d), .92)]
def wyvern(h, m, w, face): return 'wyvern', [(of('wyvern', 'face', hue=(5, 60), val=(.2, 1)), c(face), .95), (PINK, c(w), .9), (LION, c(h), .92), (MANE, c(m), 1.6)]
def hippo(b, t, k): return 'hippogryph', [(BLUE, c(b), 1.3), (TEAL, c(t), 1.5), (BARK, c(k), 1.6)]
def drake(s, w, f): return 'drake', [(SAIL, c(w), .88), (SCALE, c(s), 1.45), (HORNY, c(f), 1.2)]
def nether(s, b, w): return 'netherdrake', [(NSAIL, c(w), 1.1), (NSCALE, c(s), 1.4), (NBACK, c(b), 1.7)]
def proto(s, w, k='28282c 5c5c60 98948c d8d0c0', plates=None):
    return 'protodrake', [(of('protodrake', 'sail', hue=(150, 260)), c(w), 1.15)] + ([(of('protodrake', 'plates', hue=(150, 260)), c(plates), 1.5)] if plates else []) + [(CLAW, c(k), .9), (PSAIL, c(s), 1.3), (PSCALE, c(s), 1.9)]
def wyrm(b, glow='042c3c 0c6c8c 30b0d0 88e4f8'): return 'frostwyrm', [(of('frostwyrm', 'curl'), c('0c0a08 2a201a 54463a 8a7a68'), 1), (RIB, c(b), 1.25), (COLD, c(glow), 1)]
def ray(b, f, g): return 'netherray', [(GLOW, c(g), .85), (FIN, c(f), .8), (RAY, c(b), 1.1)]
def hawk(b, v, e): return 'dragonhawk', [(CORAL, c(b), 1), (VANE, c(v), 1), (EDGE, c(e), .9)]
def cat(p, low='mount-sabre-war', belly=None, claws=None): return low, ([(of('sabre', 'claws'), c(claws), 1.2)] if claws else []) + [(COAT, c(p), 1.7)] + ([(_(None, 0, .2, .3), c(belly), .92)] if belly else [])
def strider(p, b, m=GREY, toes=None): return 'mount_strider', [(of('strider', 'toes'), c(toes or b), 1.1), (PAINT, c(p), 1.05), (BRASS, c(b), .95), (_(None, 0, .2, .2), m if isinstance(m, list) else c(m), .85)]
def raptor(h, b, p=None, legs=None): return 'mount_raptor', ([(of('raptor', 'legs'), c(legs), 1.1)] if legs else []) + [(HIDER, c(h), 1), (BAND, c(b), 1.25)] + ([(PLUME, c(p), 1.1)] if p else [])
def kodo(h, blot=None): return 'mount_kodo', [(KFUR, c(h), 2.1)], blot
def wolf(f, gain=1.45): return 'mount_wolf', [(_(None, 0, .3), c(f), gain)]

COATS = {
    'horse-dark': ('mount_horse', [(_((0, 45), .3), c('0a0605 241a16 443630 786458'), 1)]),
    'horse-ash': ('mount-horse-white', [(ALL, c('060606 3c3838 6c6664 b0a8a4'), 1)]),
    'charger-slate': ('mount-horse-white', [(ALL, c('08080c 282a38 50546c 8c90a4'), 1)]),
    'charger-tan': ('mount-horse-palomino', [(GOLD, c('2c1c0c 6c5034 a88860 dcc49c'), 1)]),
    'charger-pale': ('mount-horse-white', [(ALL, c('1c1c1c 5c5c58 9c9c94 dcd8cc'), 1)]),
    'dreadhorse-fiery': ('mount-horse-palomino', [(GOLD, c('060704 14180d 272e1b 444c30'), .95), (CREAM, c('060603 16180b 2a2e18 545c30'), .9)]),
    'dreadhorse-horseman': ('mount-horse-palomino', [(GOLD, c('040308 0c0a14 1c1828 3c3650'), .95), (CREAM, c('040308 0c0a14 1c1828 3c3650'), .9)]),
    'dreadhorse-acherus': ('mount-horse-palomino', [(GOLD, c('08080c 201e2a 3a3848 666478'), .9), (CREAM, c('24242c 5c5c66 90909a c8c8cc'), .95)]),
    'dreadhorse-crimson': ('mount-horse-palomino', [(GOLD, c('08080c 201e2a 3a3848 666478'), .9), (CREAM, c('24242c 5c5c66 90909a c8c8cc'), .95)]),
    'invincible-invincible': ('mount-horse-palomino', [(GOLD, c('03070a 0c181e 1a3038 385864'), .95), (CREAM, c('040608 101a20 24343c 4c646c'), .9)]),
    'celestial-celestial': ('mount-horse-palomino', [(GOLD, c('081c5c 1c5cb8 48a0ec a8e4ff'), 1), (CREAM, c('183c94 4490e0 84ccfc dcf8ff'), 1)]),
    'zhevra-quel': ('zhevra', [(of('zhevra', 'horn'), c('2c1808 6c4420 9c6c3c c89c68'), .9), (of('zhevra', 'shins'), c('a8a094 c4bcb0 dcd4c8 ece6da'), 1.6), (of('zhevra', 'body', hue=(330, 60)), c('ccc4b8 d4ccc0 dcd6ca ece6dc'), 1), (_((345, 20), .4, 1, 0, .28), c('0a0a06 1c1a12 302c20 48442f'), 2.6)]),
    'zhevra-zebra': ('zhevra', [(of('zhevra', 'horn'), c('2c1808 6c4420 9c6c3c c89c68'), .9), (of('zhevra', 'bands'), c('0c0c12 181820 24242e 34343c'), 1), (of('zhevra', 'shins'), c('a8a49c c8c4bc dcd8d0 ece8e0'), 1.8), (_((345, 20), .3), c('06060a 14141c 24242e 34343c'), 1.8), (_((20, 60), 0, .3, .5), c('54504c 9c9890 d0ccc4 ece8e0'), 1)]),
    'ram-iron': ('mount-ram-dun', [(of('ram', 'horns'), c('0c0c0a 24241e 40403a 68665c'), 1), (ALL, c('1c1410 544438 8c7a66 c8baa4'), .95)]),
    'ram-violet': ('mount-ram-black', [(of('ram', 'horns'), c('1c2038 485078 7480ac a8b4dc'), .9), (ALL, c('0a0c10 24282e 484e56 8c9498'), 1.3)]),
    'ram-brewfest': ('mount_ram', [(of('ram', 'horns'), c('20140c 4c3828 74604c a08c74'), .9), (ALL, c('4c2c0c 8c5c24 bc9454 ece0c4'), .95)]),
    'ram-rose': ('mount_ram', [(of('ram', 'horns'), c('20140e 4c382c 746050 a08c7c'), .9), (ALL, c('342420 6c5450 a4908a e0d8cc'), .95)]),
    'sabre-dawn': ('mount_sabre', [(_((8, 40), .4, 1, .4), c('30301c 5c5834 8c8850 bcb888'), .9), (_((330, 30), .2, 1, 0, .4), c('0c0e08 20220f 3c401f 646a40'), 1.9)]),
    'sabre-darnassus': cat('0a0a16 1c1c30 36364e 646480', belly='1c1830 544c78 847ca8 b0a8d0'),
    'sabre-moon': cat('484870 8080a8 acaccc d8d8ec', belly='5c5c88 a09cc0 ccc8e0 f4f0fc', claws='043c44 0c7c88 28b4bc 80e8e8'),
    'sabre-ghost': cat('0828a0 1c5ce0 4ca4f8 b0e8ff', belly='1838a8 3c84e4 80c8fc dcf6ff', claws='04083c 0c1c8c 2444d0 6088f0'),
    'sabre-ancient': cat('807870 aca49a ccc6bc ece8e0', belly='948c80 c0b8ac dcd6cc f6f4f0'),
    'sabre-black': ('mount-sabre-night', [(_((230, 350), .06, 1), c('080608 1c181a 383032 645658'), 1.5)]),
    'sabre-sand': cat('341c0c 6c4420 9c6c38 c8a068'),
    'sabre-leopard': (*cat('5c3408 9c5c10 c88420 e8b048'), '#1c1006', 1500, 2, 4),
    'sabre-tawny': cat('3c1404 80340c b45820 e08c4c'),
    'sabre-golden': cat('4c3008 80581c ac7c2c d8b060'),
    'wolf-city': wolf('0a0c10 262a30 484e58 8c929c'), 'wolf-burgundy': wolf('0c0404 2c1614 543430 8c6c64'), 'wolf-warsong': wolf('060504 1c1610 342a20 604e3c'), 'wolf-red': wolf('2c0e02 8c4814 cc8c50 f0dcb8', 1.9),
    'raptor-darkspear': raptor('04141a 103c44 2c646c 6c9ca0', '020c1c 0a2448 184478 3c78a4', '08080c 1c1418 382830 604c50'),
    'raptor-royal': raptor('1c1020 503c48 8c706c bca898', '0c1c58 1c3c94 3060c0 5c94e0', '08305c 1068a8 28a0e0 80d8ff', '0c0620 28144c 442878 7454a8'),
    'raptor-ivory': raptor('5c5448 a89c8c dcd4c4 fcf8ee', '5c4c5c 948494 bcacb8 dcd0d4', '5c5c58 989890 c8c4bc f0ece4'),
    'raptor-venom': raptor('120c06 34241a 6c5430 b0905c', '04140e 0c3c34 1c7464 4cc0a4', '02201c 0a4c44 188070 40b8a0', '060404 140e0c 281c18 4c3a34'),
    'strider-city': strider('180828 3c1868 582c8c 8860bc', '2c1408 74401c a86c38 dca070', toes='10041c 2c1050 482070 7850a8'), 'strider-turbo': strider('300204 780a10 b01418 e04c40', '0a0a0c 1c1c20 343438 5c5c60'),
    'strider-icy': strider('04103c 0c2c84 2050b8 5c8ce0', '1c302c 4c6c64 7ca094 b4d0c4'), 'strider-cream': strider('3c2c14 7c6038 b09058 dcc490', '080402 1c120c 34241a 543c2c', '14181a 3c4644 687470 a0aca4'),
    'strider-purple': strider('200618 581444 802c64 b8649c', '04282c 14686c 2c9ca0 70d0d0', '2c1a06 6c4814 a47630 d8ac60'), 'strider-redblue': strider('041838 0c3c78 20609c 5c9cc8', '400800 8c1c08 c43c14 f07850'), 'strider-fluorescent': strider('3c3000 8c7800 c8b404 f4e450', '083004 1c7c0c 38b414 84f050'),
    'kodo-brown': kodo('2c2010 6c5838 a08c60 d0bc90', '#4c3424'), 'kodo-gray': kodo('24201c 605850 989084 c8c0b4', '#545038'), 'kodo-white': kodo('484038 9c9080 ccc0b0 ece4d8', '#807858'), 'kodo-green': kodo('141808 3c4420 6c7440 a0a870', '#343c18'), 'kodo-teal': kodo('0c1a1c 24403c 4c6c68 88a4a0', '#1c4048'),
    'kodo-greatbrown': kodo('1c100a 4c3020 7c5840 b09078'), 'kodo-greatgray': kodo('1c1814 544a40 8c8074 c0b4a8'), 'kodo-greatwhite': kodo('484440 98908a ccc4bc ece8e4'), 'kodo-bluff': kodo('14100a 40342a 6c5a4a a08c78'), 'kodo-golden': kodo('20180a 5c4820 8c7038 c0a468'), 'kodo-ale': kodo('0c0a08 2c2420 50443c 847468'),
    'elekk-brown': elekk('2c2010 6a5634 a48c5c d0c090', '3a2a2a 7a6058 b89a8c e0cbb8'), 'elekk-gray': elekk('1c1a1c 504a4a 8c8480 c4bcb4', '401c10 94543c cc8a64 f0c8a0'), 'elekk-purple': elekk('1c1020 4a3448 846a84 b8a0bc', '4c3828 98785c ccac88 f0dcc0'),
    'elekk-blue': elekk('101c28 2c4458 587488 98b0bc', '2c2c30 5c5c64 94949c ccccd0'), 'elekk-green': elekk('201820 504450 847480 b8a8ac', '282820 5c543c 98886c ccc0a0'), 'elekk-olive': elekk('1c1c10 4c4a2c 7c7850 b0a880', '282820 5c543c 98886c ccc0a0'),
    'elekk-war': elekk('140e0c 3c2c28 68504a 98807a', '2c1408 6c4424 a87c50 d8b488'), 'elekk-exodar': elekk('101a20 2c4044 546c70 90a8a8', '20201c 4c4838 807458 b8ac88'), 'elekk-red': elekk('180e14 3c2c38 685464 988894', '2c1408 6c4424 a87c50 d8b488'),
    'talbuk-cobalt': talbuk('0c0828 2c2878 5c68b8 a4b0e4', '2c3040 6c7488 a4acc0 dce0ec', '141a1c 343c40 5c6464 8c9494', '3c3c3c 74746c a4a49c d0d0c8', '0c0824 281c64 40309c 7468c4'), 'talbuk-silver': talbuk('140e20 403850 7c7490 c0bccc', '30343c 70767e a4aab0 dce0e4', '10141a 2c343c 4c565e 7c888c', '3c3c3c 74746c a4a49c d0d0c8', '1c1030 40285c 604880 8c78a8'), 'talbuk-tan': talbuk('140c06 543c1c 98743c d0a878', '2c2e30 686c6c 9ca0a0 d0d4d4', '14100e 3c302c 645450 948884', '1c1c1c 444442 6c6c6a a0a09c', '140c0a 34241c 5c4430 8c7050'), 'talbuk-white': talbuk('343438 8c8c88 c8c8c0 f0f0e8', '3c3c40 84848a bcbcc0 ececec', '10101c 2c2c40 4c4c64 7c7c94', '585858 9c9c98 ccccc8 f0f0ec', '101018 28283a 444458 747488'),
    'talbuk-warwhite': talbuk('343438 8c8c88 c8c8c0 f0f0e8', '3c3c40 84848a bcbcc0 ececec', '100830 2c1c80 5040c0 8c80f0', '585858 9c9c98 ccccc8 f0f0ec', '101018 28283a 444458 747488'), 'talbuk-dark': talbuk('08060c 1c1a24 383444 646074', '101014 34343c 585862 888890', '100c14 2c2834 4c4658 7c748c', '101014 2c2c34 4c4c54 7c7c84', '08060c 1c1824 342e40 5c5468'),
    'mammoth-ice': mammoth('24221f 605c56 94908a d0ccc6', '1c1c20 44444a 707076 a0a0a4'), 'mammoth-black': mammoth('080a08 1c1e1a 343630 5c5e50', '0a0c0a 1c2220 343c38 5c6460'),
    'bear-cinnamon': bear('2a0e04 74381a b87848 e8c498'), 'bear-black': bear('0e0c14 2a2832 545060 948ca0'), 'bear-white': bear('3c3424 8c8264 c0b896 ece4c8'), 'bear-blizzard': bear('38485c 8c9cb4 ccd4e0 fcfcff'), 'bear-battle': bear('08080e 1c1c28 363648 646078'),
    'rhino-white': ('rhino', [(_((180, 260), .12), c('1c100c 4c3228 785648 ac8c7c'), 1.4), (_((330, 60), .05, .4), c('2c2824 6c645c a09890 d8d0c8'), 1.1)]),
    'gryphon-ebon': gryphon('020605 08161a 143034 34585c', '240804 641c0e 983418 d07044', '040c0c 102628 244c4c 4c7c7c'), 'gryphon-snowy': gryphon('30303e 74748c a8a6be dcdae8', '343a48 6c768c 9ca4b8 d4d6e4', '646878 a0a4b4 d0d0da f6f6f8', '0c1c3c 24488c 4c78bc 98b8e4', '141418 3c3c42 68686e a0a0a4'),
    'wyvern-blue': wyvern('1c2c3c 4c6878 80a0b0 b4ccd0', '06080e 141a2c 2a3450 4c5c80', '2c2c48 585874 8484a4 bcbccc', '24343c 607c88 94b0b8 d0e0e0'), 'wyvern-green': wyvern('1c2c20 4c6854 80a088 b8ccb4', '100408 2c1018 481a28 743848', '442028 7c444c a87880 d0b0b0', '24382c 5c7c68 90b09c ccdccc'),
    'hippogryph-cenarion': hippo('020810 0c2038 1c4468 4c84a8', '200804 7c200c c84c1c f09868', '0a0a0c 24242a 484850 7c7c88'), 'hippogryph-argent': hippo('4c4438 a09078 dcd0b8 fcf8ec', '2c0c04 843818 d09070 f4dccc', '2c1004 7c3c10 b06c30 dca868'),
    'hippogryph-silver': hippo('2c484c 6c989c a4c4c4 e0f0ec', '2c2448 6c6098 9c94c4 d4d0e8', '040808 101c20 283c40 587078'), 'hippogryph-blazing': (lambda h: (h[0], [(of('hippogryph', 'face', hue=(120, 250), sat=(.2, 1)), c('100204 3c0c0e 64201c 8c3c30'), 1.3)] + h[1] + [(_(None, 0, .2, .3), c('0c0606 1c0c0a 3a1610 5c281a'), 1)]))(hippo('100204 340a0e 58181c 883430', '4c0c00 c04c04 f4a428 ffe890', '0c0404 2c1010 50201c 805044')),
    'drake-bronze': drake('180c02 4c300a 8c5c18 c89840', '3c220c 80582c b08c5c d8c0a0', '342008 6c5024 a88c54 dcc890'), 'drake-blue': drake('021c20 0c4c54 1c8c94 70ccc8', '4c3c30 988070 c8b8a4 ece4d8', '3c3428 80746c c0b0a0 ece4d4'),
    'drake-azure': drake('020614 061c4c 10488c 448cd0', '082c48 1c6494 4ca0cc a0d8f0', '0c1828 2c486c 5c84a8 a0c4dc'), 'drake-black': drake('040202 140808 2c120e 5c2c1c', '2c0c02 6c280c a45420 d89458', '301004 74300c b06024 dca060'),
    'drake-twilight': drake('04030e 100c3c 201870 4c48b0', '061830 143c68 2c6890 68a8c0', '08142c 18305c 305c88 6494b4'), 'drake-albino': drake('5c5444 a89c80 d8d0b4 fcf8ea', '5c2c08 b0702c dca468 f4dcb0', '104c44 40847c b8a070 ecd8ac'), 'drake-onyxian': drake('060408 1c1620 383040 706478', '180c34 3c2078 6848b0 a890dc', '2c1c1c 6c4c44 a47c6c d0b0a0'),
    'netherdrake-onyx': nether('08080c 201c2c 4c4860 a0a8c0', '040408 100e18 221e30 403c54', '060410 141024 2c2050 54408c'), 'netherdrake-azure': nether('042028 0c5464 209c9c 74e8dc', '02101c 08304c 105c80 3498b4', '021818 083c40 146864 40b098'), 'netherdrake-cobalt': nether('100c38 302c80 5c60c0 a0b8f8', '0a0620 24164c 402c7c 6c5cb0', '061024 102850 20487c 4878ac'),
    'netherdrake-purple': nether('160c30 3c2868 645098 9ca0ec', '0e061a 2c143c 482858 744880', '080820 181844 2c306c 5054a0'), 'netherdrake-veridian': nether('141c04 40500c 78802c e0c868', '081004 1c2c0c 344c1c 607c38', '100c04 342c08 685018 a87c34'), 'netherdrake-violet': nether('200a24 4c1c50 7c4488 bc88dc', '14041a 300e34 4c1c4c 743c70', '0c061c 24144c 402c78 7060b0'),
    'protodrake-red': proto('140402 480e08 802410 bc5430', '180a06 482416 744028 a87850', '1c1410 4c3a2c 7c6848 b09c74', '100604 34140c 5c2c18 8c5434'), 'protodrake-black': proto('040403 14100e 2c241c 54463a', '100a06 342010 5c3c20 94683c', '1c1008 5c3818 985c24 d09c50', '0a0604 24160c 442c18 744c2c'), 'protodrake-green': proto('021004 0c380a 1c6410 4c9c30', '081418 1c3c40 346464 6ca09c', '140810 40242c 6c4448 a47c74', '0c0408 2c121c 4c2430 7c4c54'),
    'protodrake-violet': proto('10040c 380828 640c44 983070', '180c0c 402420 684438 a07c68', '1c1c1c 444c48 707c74 a4b0a4', '080c0c 1c2828 384848 6c7c78'), 'protodrake-plagued': proto('14120c 443c28 787048 b0a87c', '140e1a 382c48 5c5070 9084a0', '2c240c 645828 988448 ccb874', '141008 3c3414 645828 988c50'), 'protodrake-timelost': proto('100a02 3c2c06 705410 ac8828', '180c08 40281c 6c4c38 a08064', '141c18 3c4c40 6c7c64 a4b090', '0c0a08 28241a 484434 7c7860'),
    'protodrake-ironbound': proto('08080c 1c1c26 383848 686880', '06101c 142c44 2c5474 5c8cac', '1c1c28 484858 787890 b0b0c4'), 'protodrake-rusted': proto('0c0604 2c1a12 583c2c 947058', '1c0c06 58280f 94481c cc7c40', '1c1410 4c3828 806450 b89c80'),
    'frostwyrm-deadly': wyrm('14100c 3c2e24 705844 a89078'), 'frostwyrm-furious': wyrm('1c1a20 504c58 8c8894 c8c4cc'), 'frostwyrm-relentless': wyrm('101c20 34505c 688c98 b0ccd0'), 'frostwyrm-wrathful': wyrm('100a14 382a44 685078 a088b0'), 'frostwyrm-icebound': wyrm('0c1418 283840 4c6874 84a0a8', '04141c 0c3444 206474 60a4b0'), 'frostwyrm-bloodbathed': wyrm('100a08 38261e 644838 987860'),
    'netherray-green': ray('040a14 0c2438 184458 38747c', '08141c 1c3c4c 3c6c78 7cb0b0', '3c4400 a0a800 e8e418 ffffa0'), 'netherray-red': ray('0a0608 1c1012 3c1814 702c20', '200604 641808 a43410 e88040', '102040 285088 60a0d8 c0e8ff'), 'netherray-silver': ray('10060a 2c1018 4c202a 7c404c', '180e10 442c2c 745454 b49890', '044014 189c3c 50e878 c0ffd0'), 'netherray-blue': ray('100806 30180e 54301e 885840', '141410 3c382c 6c6450 a8a084', '0c2050 2c60a8 68b0f0 d0f0ff'),
    'dragonhawk-red': hawk('401804 984808 d88828 f8c870', '3c0c02 901c08 d04810 f08838', '6c3404 c07418 ecac48 fce0a0'), 'dragonhawk-blue': hawk('1c0838 50208c 8440c8 c090f0', '0c1448 283ca0 4c6cd0 88a8f0', '0c4c5c 209c94 5cd4b8 c0f8e8'), 'dragonhawk-sunreaver': hawk('300406 780e14 b03028 dc8060', '200304 580a0e 901418 c43c30', '4c2006 a05c1c d8a040 f8d890'), 'dragonhawk-black': hawk('080806 1c1c12 3c3a24 6c6844', '060604 18180e 302e1c 5c5838', '3c1404 802c0c b85820 e09c50'),
    'turtle-sea': ('turtle', [(_((45, 60), .3, .55, .4), c('140e08 30241a 54402c 7c6448'), 1), (of('turtle', 'rim'), c('100e06 2c2c12 4c4a20 7c7440'), .9), (_((200, 235), .2), c('0a161a 24424a 4c7078 84a4a8'), 1.05), (_((170, 200), .1), c('24302c 5c6c5c 90a084 c4ccac'), .9), (_((45, 95), .35), c('0c1404 243408 44601c 7c9438'), 1)]),
    'drake-red': drake('200602 6c1c08 b04018 e88848', '3c1a0c 84502c b88850 e8cc98', '3c200c 8c6434 c8a870 f0e4c0'),
    'protodrake-blue': proto('02080e 08283c 145474 409cac', '10181c 344048 5c6c74 94a4a8', '1c3438 4c7c7c 84b8ac c4e4d4'),
    'netherray-purple': ray('080614 1c1440 342468 5c4c98', '10101a 2c2c44 505070 8c8cac', '4c1c5c 9434a4 d068dc f8b8ff'),
    'mammoth-wooly': mammoth('1c100a 4c3222 7c583e b4906e', '1c1c1c 444442 6c6c68 a0a098'),
    'bear-brown': bear('1c100a 4c3020 7c5638 b48c64'),
    'charger-dark': ('mount-horse-palomino', [(GOLD, c('0a0806 241c18 443830 786860'), 1), (CREAM, c('080606 1c1614 342c28 5c504a'), .9)]),
}

def blotched(im, colour, n=620, least=2.5, most=7):
    """A kodo's darker patches, or a leopard's spots, soft-edged, scattered over the hide alone."""
    hs = np.asarray(im.convert('HSV')).astype(int); k = im.width / 512; mask = Image.new('L', im.size); d = ImageDraw.Draw(mask); rnd = np.random.default_rng(4)
    for x, y in rnd.uniform(0, 1, (n, 2)) * im.width:
        r = rnd.uniform(least, most) * k
        for _i in range(3): a, b = rnd.normal(0, r * .5, 2); d.ellipse([x + a - r * .7, y + b - r * .6, x + a + r * .7, y + b + r * .6], fill=230)
    m = np.asarray(mask.filter(ImageFilter.GaussianBlur(k))) / 255 * ((hs[..., 1] > 20) & (hs[..., 2] > 40)); a = np.asarray(im.convert('RGB')).astype(float)
    dark = np.array([int(colour[i:i + 2], 16) for i in (1, 3, 5)]) * (0.45 + a.mean(-1, keepdims=True) / 190); return Image.fromarray((a * (1 - m[..., None]) + dark.clip(0, 255) * m[..., None]).round().astype('uint8'))

def striped(cols, px=256):
    h = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], float); t = np.linspace(1, 0, px)[:, None, None]; return Image.fromarray(np.concatenate([np.repeat(h(a) * (1 - t) + h(b) * t, px // 8, 1) for a, b in cols], 1).round().astype('uint8'))

if __name__ == '__main__':
    folder, names = Path(sys.argv[1]), sys.argv[2:]; want = lambda k: not names or any(k == a or k.startswith(a + '-') for a in names)
    for n in filter(want, COATS):
        base, rules, *blot = COATS[n]; src = OUT / f'{base}.webp'; im = coat(src if src.exists() else folder / f'{base}.webp', rules)
        (blotched(im, *blot) if blot and blot[0] else im).save(OUT / f'mount-{n}.webp', quality=88, method=6)
    for n in filter(want, STRIPS):
        if '-' in n: striped(STRIPS[n]).save(OUT / f'mount-{n}.webp', quality=92, method=6)
