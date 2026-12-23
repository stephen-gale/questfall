# Builds the rare elites' own forms (RARE_FORMS in src/engine/rares.ts): each family's matriarch, patriarch, elder or
# giant, from its ordinary mob: another coat, another build, and what sets it apart at a glance set on its skin
# (rarekit.py). Drawn from the pictures of the family's named elites in Classic, listed in docs/rares.md; the shapes added
# are our own.
#
#   python scripts/blender/rares.py <dir of mobs/ off the models branch> <out dir> <form ...>
#
# Writes <out>/<form>.glb (every clip), .blend and _kit.png.
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import rarekit as R
from gnollkit import V

FORMS = {}
def form(src):
    """A form's build, from this mob's GLB (under the models branch's mobs/)."""
    def take(f): FORMS[f.__name__] = (src, f); return f
    return take
BOTH = (1, -1)


@form('crocolisk/crocolisk.glb')
def rarecrocolisk():
    """Deadmire: a pale old giant, hunched and broad, the shafts of those who tried still standing in its back."""
    R.coat((dict(hue=(40, 175), sat=(.08, 1)), ['24170a', '8c6a3c', 'dcc088', 'fbf0d2'], 1.35))
    R.swatch('bone', '6a4a28', 'fff4d8', bands=3); R.swatch('plate', '4a3018', 'e8c888', rim='fff0c8'); R.swatch('wood', '3a2010', '8a5a30'); R.swatch('iron', '30343c', 'b8c0cc'); R.swatch('rag', '5a0c10', 'c83a30')
    R.bulk({'hips': 1, 'chest': 1, 'neck': .7, 'tail_0': .7, 'tail_1': .3}, lambda p, k: (p.x * (1 + .38 * k), p.y, p.z + max(0, p.z - .3) * .55 * k))
    R.swell({'head': 1, 'jaw': 1}, (0, -.95, .4), (1.22, 1.08, 1.2))
    for i, y in enumerate(np.linspace(-.62, 2.3, 15)):
        k = 1 - abs(i - 5) / 13
        for s in BOTH: R.spike('bone', R.top(s * (.16 - .008 * i), y), .3 * k, .075 * k, (s * .5, .55, 1), .7, sides=4, squash=(1, .5))
    for i, y in enumerate(np.linspace(-.5, .5, 5)):
        for s in BOTH: R.spike('plate', R.top(s * .36, y), .17, .08, (s * 1, .4, .6), .5, sides=4, squash=(1, .6))
    for s in BOTH:   # (tusks past the lip, brows)
        for y, L in ((-1.95, .2), (-1.6, .15)): h = R.side(s, y, .32); R.spike('bone', h, L, .04, (s * .5, -.2, 1), .8)
        R.spike('bone', R.top(s * .16, -1.0), .2, .06, (s * .4, .8, .7), .8)
    for x, y, d, L in ((.12, .1, (.35, .3, 1), .85), (-.2, -.25, (-.5, -.1, 1), .62), (.02, .75, (.1, .7, 1), .7)):
        h = R.top(x, y); R.shaft('wood', h, d, L, .024); e = h.p + V(*d).normalized() * L * .7; R.feather('rag', R.Hit(e, h.n, h.w), (.3 * (1 if x > 0 else -1), .5, -.7), .24, .09)


@form('basilisk/basilisk.glb')
def rarebasilisk():
    """The Crystal Spine Matriarch: plum hide, a forest of violet crystal down her back."""
    R.coat((dict(hue=(168, 195), sat=(.4, 1), val=(.55, 1)), ['3a0c80', '8a34f0', 'c890ff'], 1.0), (dict(hue=(40, 70), sat=(.3, 1)), ['400a30', 'a02070', 'e050a0'], 1.0), (dict(hue=(140, 200), sat=(.12, 1)), ['1c0818', '5c1c4c', '9c3c7c', 'cc78ac'], 1.25))
    R.lamp('glow', (1, .85, 1)); R.glow('crystal', (.56, .2, 1), .55); R.swatch('gem', '2a0a70', 'c89cff')
    R.bulk({'Body': 1, 'Abdomen': 1, 'Thorax': 1, 'Head': 1}, lambda p, k: (p.x * (1 + .1 * k), p.y, p.z + max(0, p.z - .8) * .22 * k))
    for i, (y, L) in enumerate(((-.75, .7), (-.35, 1.15), (.1, 1.45), (.55, 1.1), (.95, .75))): R.cluster('gem' if i % 2 else 'crystal', R.top(0, y), L, .15 + L * .05, 6, .6, i, (0, .45, 1), .75)
    for s in BOTH:
        for i, (y, L) in enumerate(((-.6, .5), (0, .65), (.6, .5))): R.cluster('crystal' if i % 2 else 'gem', R.round_((0, y, .95), (s, 0, .55)), L, .11, 4, .6, 9 + i, (s, .3, .8), .5)
        for i in range(3): R.crystal('gem', R.top(s * (.2 + .16 * i), -.98 + .05 * i), .5 - .08 * i, .075, (s * (.4 + .5 * i), .75, .7), .85)
    for i in range(5): R.crystal('crystal', R.top(0, 1.35 + i * .38), .52 - i * .07, .085 - i * .009, (0, .7, 1), .8)


@form('crab/crab.glb')
def rarecrab():
    """The king crab: bottle green, one claw grown huge, his shell a reef of barnacles, thorns and pink coral."""
    R.coat((dict(hue=(180, 262), sat=(.12, 1)), ['04180c', '0c5030', '2c9c5c', 'b4eca0'], 1.0))
    R.swatch('shell', '8a7c68', 'fff6e0', bands=2); R.swatch('hole', '20181c', '40302c'); R.swatch('coral', 'a01848', 'ff90a8'); R.swatch('coral2', 'b04810', 'ffc060'); R.swatch('thorn', '0a3c24', 'e8f4b0')
    R.swell({'FrontLeg3.R': 1, 'FrontLeg2.R': .35}, (-1.13, -1.36, .5), 1.5); R.bulk({'FrontLeg3.R': 1}, lambda p, k: (p.x, p.y, max(p.z, .01)))
    g = np.random.default_rng(7)
    for i in range(17): a, q = g.uniform(0, 6.28), g.uniform(.15, .75); R.barnacle('shell', 'hole', R.top(math.cos(a) * q * 1.05, .05 + math.sin(a) * q * .75), g.uniform(.075, .15))
    for i in range(6): R.barnacle('shell', 'hole', R.top(-1.2 + g.uniform(-.25, .25), -1.9 + g.uniform(-.45, .45)), g.uniform(.07, .12))
    def coral(c, x, y, H, n):   # (a branching bush of it)
        h = R.top(x, y)
        for i in range(n):
            a = i * 6.28 / n + x; k = g.uniform(.6, 1); tip = (math.cos(a) * H * .5 * k, math.sin(a) * H * .5 * k, H * k); m = tuple(t * .5 for t in tip); R.horn(c, h, [(0, 0, -.05), (m[0] * .7, m[1] * .7, m[2]), tip], .075, 5)
            R.horn(c, R.Hit(h.p + V(m[0] * .7, m[1] * .7, m[2]), h.n, h.w), [(0, 0, 0), (math.cos(a + 1) * H * .22, math.sin(a + 1) * H * .22, H * .26)], .05, 5)
    coral('coral', .42, .28, .62, 6); coral('coral2', -.46, .32, .46, 5); coral('coral', -.12, .6, .4, 4)
    for s in BOTH:
        for i, a in enumerate((-.35, 0, .35, .7, 1.05)): R.spike('thorn', R.round_((0, .05, .75), (s * math.cos(a), math.sin(a), .12)), .34, .09, (s * math.cos(a), math.sin(a), .35), .7)


@form('turtle/turtle.glb')
def rareturtle():
    """Ironback: ash-white hide, a violet rim, slabs of sea-green stone towering off his shell."""
    R.coat((dict(hue=(195, 250), sat=(.3, 1)), ['2c3034', '848c90', 'ccd2d0', 'f8faf4'], .95), (dict(hue=(45, 85), sat=(.35, 1)), ['0c3434', '2c7c78', '6cc0b0', 'c4f0dc'], .9), (dict(sat=(0, .34), val=(.3, 1)), ['3c1850', '9458b0', 'dca0dc', 'fff0fc'], 1.0))
    R.swatch('slab', '0c4444', 'b0f0dc', bands=2); R.swatch('slab2', '144c58', '80d0c8'); R.swatch('tusk', '7a6a50', 'fffaec'); R.swatch('weed', '143c14', '6cb440')
    for y, L, r in ((-1.0, .75, .34), (-.45, 1.15, .42), (.2, 1.35, .46), (.85, 1.05, .4), (1.4, .65, .3)): R.spike('slab', R.top(0, y), L, r, (0, .35, 1), .85, sides=4, squash=(1, .55))
    for s in BOTH:
        for y, L, r in ((-.85, .7, .28), (-.2, .9, .32), (.5, .85, .32), (1.1, .6, .27)): R.spike('slab2', R.top(s * .68, y), L, r, (s * .55, .25, 1), .7, sides=4, squash=(1, .55))
        R.spike('tusk', R.on('Head', (s * .4, -2.3, .85)), .75, .12, (s * .45, -.65, .8), 1, curl=(0, .1, .25))
        R.spike('tusk', R.on('Head', (s * .22, -2.3, 1.55)), .4, .1, (s * .2, -.5, 1), 1)
        for i in range(5): a = -1.1 + i * .6; h = R.side(s, a, .95); R.feather('weed', h, (s * .25, .1, -1), .55 + .12 * (i % 2), .16, (0, 1, 0), t=.05)


@form('spider/spiderlurker.glb')
def rarespider():
    """The brood mother: black and bone, her swollen back hung with glowing eggs."""
    R.coat((dict(hue=(60, 130), sat=(.3, 1)), ['4a4038', 'a89c88', 'e8e0cc', 'ffffff'], 1.1), (dict(hue=(230, 330), sat=(.1, 1)), ['14040a', '4c0c1c', '901c2c'], 1.6), (dict(), ['0a080c', '241e28', '4c4450', '8c8490'], 1.0))
    R.lamp('glow', (1, .12, .08)); R.glow('egg', (1, .62, .16), .75); R.swatch('silk', 'a8a090', 'ffffff'); R.swatch('hook', '1c0c10', 'd8c8b0'); R.swatch('hair', '08060a', 'b0a8a0')
    R.swell({'Abdomen': 1}, (0, 1.0, .9), (1.3, 1.22, 1.25))
    g = np.random.default_rng(3); c = (0, 1.55, 1.05)
    for i in range(24):
        a = i * 2.4; el = .15 + (i / 24) * 1.3; d = (math.cos(a) * math.cos(el), math.sin(a) * math.cos(el) + .1, math.sin(el)); h = R.round_(c, d); r = g.uniform(.14, .24); R.sac('egg' if i % 3 else 'silk', h, r, .3)
        if i % 3 == 0 and h: R.spike('silk', R.round_(c, (d[0] + .2, d[1], d[2])), .1, .1, None)
    for i in range(7): a = i * .9; R.feather('silk', R.round_(c, (math.cos(a), math.sin(a), .1)), (math.cos(a) * .6, math.sin(a) * .6, -.9), .6, .1, (-math.sin(a), math.cos(a), 0))
    for s in BOTH:
        R.spike('hook', R.on('Head', (s * .2, -.95, .62)), .75, .13, (s * .1, -.35, -1), 1, curl=(-s * .1, .2, 0))
        for i in range(4): R.spike('hair', R.top(s * (.12 + .1 * i), -.2 + .12 * i), .42, .05, (s * .6, .2, 1), .7)


@form('raptor/raptor.glb')
def rareraptor():
    """The Razormaw's mother: amber and umber, a war bonnet of feathers down her neck, a horn on her nose."""
    R.coat((dict(hue=(170, 215), sat=(.25, 1)), ['180c04', '4c2410', '7c4020'], 1.0), (dict(hue=(262, 325), sat=(.15, 1)), ['5c2404', 'c06410', 'f4a428', 'ffe49c'], 1.05))
    R.lamp('glow', (.5, 1, .3)); R.swatch('red', '5c0c0c', 'f04828', bands=1); R.swatch('cream', '7a5a30', 'fff4d0', bands=2); R.swatch('teal', '08383c', '38c4b8', bands=1); R.swatch('horn', '40280c', 'fff0cc', bands=3); R.swatch('hide', '2c1408', '8c4c20')
    R.swell({'Head': 1, 'Jaw': 1}, (0, -.98, 1.68), 1.18); R.swell({'Shoulders': .8, 'Torso': .6, 'Hips': .5}, (0, -.5, 1.05), (1.18, 1, 1.1))
    for row, (y, z, L) in enumerate(((-.98, 1.9, .56), (-.9, 1.74, .5), (-.8, 1.56, .44))):
        n = 7 - row
        for i in range(n):
            a = (i / (n - 1) - .5) * 2.5; d = (math.sin(a) * .9, .75, math.cos(a)); b = 'Head' if row == 0 else 'Neck'; h = R.on(b, (math.sin(a) * .1, y, z + math.cos(a) * .07)); R.feather(('red', 'cream', 'teal')[(i + row) % 3], h, d, L * (1 - .12 * (i % 2)), .15, (math.cos(a), 0, -math.sin(a)), (0, .16, -.1), t=.02)
    for i, y in enumerate(np.linspace(-.6, .9, 9)): R.feather(('red', 'cream', 'teal')[i % 3], R.top(0, y), (0, .75, .8), .32 - .018 * i, .11, (1, 0, 0) if i % 2 else (.8, .3, 0), t=.03)
    for s in BOTH:
        for i in range(4): R.feather(('teal', 'red')[i % 2], R.side(s, -.74 - i * .02, 1.0 - i * .05), (s * .55, .9, -.25 - .2 * i), .36, .1, (0, .3, 1), t=.02)
        for i in range(3): R.feather(('red', 'cream')[i % 2], R.side(s, -.05 + .09 * i, .74), (s * .5, .7, -.45), .32, .1, (0, .4, 1), t=.02)
        R.horn('horn', R.on('Head', (s * .12, -1.1, 1.95)), [(0, 0, -.03), (s * .1, .1, .12), (s * .14, .28, .18)], .045)
    R.horn('horn', R.on('Head', (0, -1.55, 1.9)), [(0, 0, -.05), (0, -.05, .14), (0, .04, .32)], .062)


@form('gorilla/gorilla.glb')
def raregorilla():
    """The Thunderer: a fire-orange ape with a black mane, broken shackles still on his wrists."""
    R.coat((dict(hue=(190, 290)), ['0a0a08', '28241c', '5c5040'], 1.5), only=('Crest', 'Beard')); R.coat((dict(hue=(180, 280)), ['06140e', '1c4c34', '5c9c6c'], 1.8), only=('Head', 'Jaw')); R.coat((dict(hue=(180, 280)), ['240a04', '783010', 'b45a24', 'e09c5c'], 1.7))
    R.swatch('mane', '0a0808', '4c3028'); R.swatch('iron', '24282e', '9aa6b4', rim='d8e0e8'); R.swatch('rust', '3c1c0c', 'b06030'); R.swatch('tusk', '806840', 'fff8e0'); R.swatch('gold', '7a4408', 'ffd860')
    for i, y in enumerate(np.linspace(-.5, .14, 9)):
        for x in ((-.1, .1) if i % 2 else (0, -.18, .18)):
            h = R.top(x, y); R.feather('mane', h, (x * 1.6, .55, .8), .34 - .012 * i, .15, (1, .2 * (x > 0), 0), (0, .25, -.2), t=.05)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(4): h = R.on('head', (s * (.1 + .012 * i), -.5 + .05 * i, 1.0 - .05 * i)); R.feather('mane', h, (s * .8, -.1, -.75), .26, .11, (0, 1, 0), t=.04)
        R.ring('iron', (s * .84, -.28, .95), (s * .97, -.28, .94), .205, .205, {f'wrist.{b}': .5, f'lowerarm.{b}': .5}, 12); R.chain('rust', (s * .9, -.28, .7), {f'wrist.{b}': 1}, 5, .05)
        R.spike('tusk', R.on('head', (s * .062, -.68, .93)), .15, .025, (s * .2, -.3, 1), 1)
        for i in range(3): R.spike('mane', R.top(s * (.42 + .1 * i), -.28), .2, .06, (s * .7, .35, .9), .8)


@form('yeti/yeti.glb')
def rareyeti():
    """The Patriarch: lilac and grey with age, ram's horns curled right round, icicles down his arms and back."""
    R.coat((dict(hue=(205, 250), sat=(.38, 1)), ['1c1030', '4c3478', '7c60ac', 'b498d4'], 1.3), (dict(sat=(0, .38), val=(.5, 1)), ['34304c', '686088', 'a098bc', 'd8d0ec'], .88))
    R.swatch('horn', '6c4c44', 'e8d4bc', bands=9); R.swatch('beard', '9890a8', 'ffffff'); R.glow('ice', (.5, .85, 1), .5); R.swatch('ice2', '5890c0', 'f0fcff')
    R.cut(lambda p: p.z > 1.3 and abs(p.x) > .1, ('Kit',)); R.swell({'chest': .8, 'upperarm.l': .6, 'upperarm.r': .6}, (0, 0, .95), (1.08, 1.15, 1.1))
    for s in BOTH:
        R.horn('horn', R.on('head', (s * .1, -.2, 1.37)), [(0, 0, 0), (s * .12, .02, .13), (s * .27, .08, .13), (s * .37, .1, 0), (s * .35, .02, -.14), (s * .24, -.1, -.19), (s * .17, -.2, -.12), (s * .22, -.27, -.02)], .1, 9, 18)
        for i, x in enumerate((.36, .5, .64, .78)): h = R.round_((s * x, -.09, 1.04), (0, .75, -.8)); R.crystal('ice', h, .3 - .03 * i, .04, (0, .25, -1), .7, 5, .7)
        for i in range(3): R.crystal('ice2' if i % 2 else 'ice', R.top(s * (.2 + .13 * i), .02), .36 - .05 * i, .055, (s * .6, .5, 1), .75, 5, .55)
    for i, (z, L) in enumerate(((1.12, .36), (.95, .42), (.78, .36), (.62, .28))): R.crystal('ice' if i % 2 else 'ice2', R.back(0, z), L, .065, (0, 1, .7), .8, 5, .55)
    for i in range(9): x = (i - 4) * .032; R.feather('beard', R.on('head', (x, -.36 + abs(x) * .4, 1.13)), (x * 1.5, -.16, -1), .46 - abs(x) * 1.9, .075, (1, 0, 0), t=.04)


@form('hyena/hyena.glb')
def rarehyena():
    """The dire matriarch: wine-red and black, a wall of quills on her shoulders, tusks and rings of gold."""
    R.coat((dict(hue=(12, 45), sat=(.35, 1), val=(.32, 1)), ['16040a', '480c1a', '78202a', 'b4584a'], .95))
    R.swatch('quill', '0c0608', '8c1c34', bands=0); R.swatch('quill2', '14080c', 'f0b870'); R.swatch('gold', '7a4408', 'ffe070'); R.swatch('tusk', '806840', 'fffaf0'); R.glow('eye', (.85, .3, 1), .9)
    R.swell({'Torso3': 1, 'Torso2': .7, 'Neck1': 1, 'Neck2': .8, 'Neck3': .5, 'FrontShoulder.L': .6, 'FrontShoulder.R': .6}, (0, -1.0, 1.5), (1.28, 1.05, 1.2)); R.swell({'Head': 1}, (0, -1.9, 1.62), 1.16)
    for i, y in enumerate(np.linspace(-1.85, .55, 17)):
        L = .85 * (1 - abs(i - 6) / 15)
        for x in ((0, -.16, .16) if i % 2 else (-.08, .08, -.26, .26)): R.spike('quill2' if (i + round(x * 50)) % 3 == 0 else 'quill', R.top(x, y), L * (1 - abs(x) * 1.2), .05, (x * 2.2, .62, 1), .85, sides=4)
    for s in BOTH:
        R.spike('tusk', R.on('Head', (s * .15, -2.42, 1.42)), .36, .055, (s * .5, -.35, .9), 1, curl=(0, 0, .15))
        for i in range(2): h = R.on('Ear2.L' if s > 0 else 'Ear2.R', (s * (.31 + .03 * i), -2.12, 1.93 - .1 * i)); R.chain('gold', h.p, h.w, 1, .085)


@form('scorpid/scorpid.glb')
def rarescorpid():
    """Blackshell: obsidian and bone, with two tails, each with a burning sting."""
    R.coat((dict(sat=(0, .2), val=(.72, 1)), ['8a7a60', 'e8dcc0', 'ffffff'], 1.0), (dict(hue=(250, 340)), ['08080c', '1c1c26', '40404e', '8a8a9c'], .85))
    R.lamp('glow', (1, .55, .1)); R.glow('sting', (1, .45, .06), .8); R.swatch('bone', '4a3c2c', 'fff6e0', bands=2); R.swatch('blade', '14141c', 'c8c8d8')
    T = {'Tail1': .45, 'Tail2': .8, 'Tail3': 1, 'Tail4': 1, 'Tail5': 1, 'Sting': 1}
    def swing(s):
        def f(p, k): a = math.radians(24 * s) * k; q = V(p.x, 0, p.z - .62); return (q.x * math.cos(a) + q.z * math.sin(a) + s * .1 * k, p.y, .62 + q.z * math.cos(a) - q.x * math.sin(a))
        return f
    bulb = R.middle('Sting', 'tail'); R.twin(T, [swing(1), swing(-1)]); R.swell({'FrontLeg3.L': 1, 'FrontLeg3.R': 1}, (0, -1.9, .55), (1.12, 1.15, 1.3))
    for s in BOTH:
        q = V(*swing(s)(bulb, 1)); h = R.on('Sting', q); h.n = V(0, 0, 0); R.sac('sting', h, .4); R.spike('sting', R.on('Sting', (q.x, q.y - .25, q.z - .15)), .6, .14, (0, -.7, -1), 1, curl=(0, .25, 0))
        for i, y in enumerate((-.6, -.2, .2, .6, 1.0)): R.spike('bone' if i % 2 else 'blade', R.top(s * .42, y), .5 - .04 * i, .1, (s * .8, .35, 1), .75, sides=4, squash=(1, .55))
        for i, y in enumerate((-1.5, -1.9, -2.3)): R.spike('bone', R.round_((s * 1.15, y, .55), (s, 0, .6)), .34, .08, (s, .3, .6), .5)
    for i, y in enumerate((-.75, -.35, .05, .45, .85)): R.spike('blade', R.top(0, y), .36, .1, (0, .5, 1), .75, sides=4, squash=(1, .55))


@form('ooze/ooze.glb')
def rareooze():
    """The Gargantuan: violet slime over the bones, ribs and gear of everything it has swallowed."""
    R.coat((dict(hue=(65, 160), sat=(.3, 1)), ['1c0438', '5c18a0', 'a84cf0', 'f0b8ff'], 1.0))
    R.swatch('bone', '5c4c50', 'fff4e4'); R.swatch('hole', '10060c', '28101c'); R.swatch('iron', '2c3038', 'c8d0dc', rim='f0f4fa'); R.swatch('wood', '3a2010', 'a06c38', bands=4); R.swatch('gold', '7a4408', 'ffe070'); R.glow('bubble', (.85, .4, 1), .5)
    R.bulk({'body1': 1, 'body2': 1, 'head': .8, 'body0': .5}, lambda p, k: (p.x * (1 + .22 * k), p.y * (1 + .12 * k), p.z * (1 + .1 * k)))
    for s in BOTH:   # (a giant's ribs arching out of its back)
        for i, y in enumerate((-.12, .1, .32, .52)): h = R.top(s * (.12), y); R.horn('bone', h, [(0, 0, -.1), (s * .22, .06, .3 - .04 * i), (s * .5, .1, .22 - .04 * i), (s * .62, .08, -.12)], .055, 6)
    def skull(h, r):
        if not h: return
        f = h.n; R.sac('bone', h, r, .55); x = f.cross(V(0, 0, 1)).normalized(); u = x.cross(f)
        for s in BOTH: R.sac('hole', R.Hit(h.p + f * r * .98 + x * s * r * .4 + u * r * .12, f, h.w), r * .3, .7)
        R.sac('hole', R.Hit(h.p + f * r * 1.05 - u * r * .3, f, h.w), r * .15, .7)
        for i in range(4): R.spike('bone', R.Hit(h.p + f * r * .8 + x * (i - 1.5) * r * .3 - u * r * .75, -u, h.w), r * .35, r * .13, sides=4)
    skull(R.round_((0, 0, .55), (.85, -.7, .15)), .17); skull(R.round_((0, 0, .5), (-.9, -.45, .1)), .15); skull(R.round_((0, 0, .5), (.7, .8, .2)), .16); skull(R.round_((0, .1, .4), (-.6, .9, 0)), .15)
    h = R.round_((0, 0, .6), (-1, .15, .45))   # (a round shield, a barrel, a sword)
    if h: a = h.n; R.ring('iron', h.p - a * .02, h.p + a * .05, .27, .25, h.w, 12); R.sac('wood', R.Hit(h.p, a, h.w), .24, .85); R.sac('gold', R.Hit(h.p + a * .06, a, h.w), .08, .5)
    h = R.round_((0, 0, .45), (1, .15, .2)); d = V(.8, .1, .6).normalized()
    if h: R.ring('wood', h.p - d * .1, h.p + d * .32, .17, .17, h.w, 10, .04); R.ring('iron', h.p + d * .02, h.p + d * .07, .205, .205, h.w, 10); R.ring('iron', h.p + d * .2, h.p + d * .25, .205, .205, h.w, 10); R.sac('hole', R.Hit(h.p + d * .24, d, h.w), .165, .9)
    h = R.top(.1, -.1); R.shaft('iron', h, (.25, -.1, 1), .5, .035); R.shaft('gold', R.Hit(h.p + V(.25, -.1, 1).normalized() * .42 - V(.14, 0, -.03), h.n, h.w), (1, 0, -.2), .28, .03)
    g = np.random.default_rng(5)
    for i in range(12): a = g.uniform(0, 6.28); R.sac('bubble', R.top(math.cos(a) * g.uniform(.45, .95), math.sin(a) * g.uniform(.45, .95)), g.uniform(.05, .1), .4)


@form('thunderlizard/thunderlizard.glb')
def rarethunderlizard():
    """The elder: black storm-cloud hide, tall crystals the yellow of lightning, a second pair of horns."""
    R.coat((dict(hue=(140, 189), sat=(.2, 1), val=(.45, 1)), ['8a4c04', 'f0a814', 'ffe858', 'ffffd0'], 1.0), (dict(hue=(190, 250), sat=(.12, 1)), ['0a0a10', '24242e', '484854', '84848c'], .95))
    R.lamp('glow', (1, .9, .3)); R.glow('bolt', (1, .74, .12), .65); R.swatch('gem', 'a05c08', 'fff47c'); R.swatch('horn', '2c241c', 'f4e4c0', bands=3)
    R.bulk({'Torso2': .8, 'Torso3': 1, 'Neck1': 1, 'Neck2': .5, 'Torso': .5}, lambda p, k: (p.x * (1 + .18 * k), p.y, p.z + max(0, p.z - 2) * .16 * k))
    for i, (y, L) in enumerate(((-3.0, 1.2), (-2.2, 2.1), (-1.2, 2.9), (-.1, 3.1), (1.0, 2.7), (2.0, 2.0), (2.9, 1.3))): R.cluster('bolt' if i % 2 else 'gem', R.top(0, y), L, .26 + L * .06, 5, .42, i, (0, .3, 1), .85)
    for s in BOTH:
        for i, (y, L) in enumerate(((-1.7, 1.2), (-.4, 1.4), (.9, 1.2), (1.9, .9))): R.crystal('gem' if i % 2 else 'bolt', R.top(s * .85, y), L, .24, (s * .9, .3, 1), .75)
        R.horn('horn', R.on('Head', (s * .7, -4.3, 2.55)), [(0, 0, -.1), (s * .45, -.1, .35), (s * .6, -.6, .75), (s * .45, -1.1, 1.0)], .24)
        for i in range(3): R.spike('horn', R.on('Head', (s * (.8 - .05 * i), -4.0 - .55 * i, 1.5 - .1 * i)), .6, .15, (s * 1, -.1, -.45), 1)


if __name__ == '__main__':
    src, out, want = sys.argv[1], sys.argv[2], sys.argv[3:] or list(FORMS)
    for n in want:
        f, build = FORMS[n]; R.open_mob(f'{src}/{f}', n); build(); R.done(out)
