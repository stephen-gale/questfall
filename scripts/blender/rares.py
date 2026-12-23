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


@form('wolf/wolf.glb')
def rarewolf():
    """The Death Howl and Lupos: moon-white and frost blue, a mane of ice, long fangs."""
    R.coat((dict(sat=(0, .45)), ['20344c', '5c8cb0', 'b4dcf0', 'ffffff'], 1.5)); R.lamp('glow', (.25, .8, 1))
    R.glow('ice', (.45, .82, 1), .5); R.swatch('ice2', '4c84bc', 'f4fcff'); R.swatch('fang', '9c9484', 'ffffff'); R.swatch('fur', '6c9cc0', 'ffffff')
    R.swell({'Torso3': 1, 'Torso2': .7, 'Neck1': 1, 'Neck2': .7}, (0, -1.0, 1.7), (1.25, 1.08, 1.16)); R.swell({'Head': 1}, (0, -1.7, 1.95), 1.12)
    for i, y in enumerate(np.linspace(-1.75, .3, 11)):
        L = 1.0 * (1 - abs(i - 4) / 10)
        for x in ((0, .22, -.22) if i % 2 else (.11, -.11)): R.crystal('ice' if (i + (x > 0)) % 2 else 'ice2', R.top(x, y), L * (1 - abs(x)), .085, (x * 1.6, .75, 1), .85, 5, .6)
    for s in BOTH:
        for i in range(4): R.feather('fur', R.side(s, -1.55 + .14 * i, 1.6 - .1 * i), (s * .4, .3, -1), .5, .16, (0, 1, 0), t=.05)
        R.spike('fang', R.on('Head', (s * .13, -2.62, 1.86)), .42, .055, (0, -.1, -1), 1, curl=(0, .15, 0))
        for i in range(2): R.crystal('ice', R.side(s, -1.1 + .2 * i, .75), .3, .05, (s * .6, .7, .5), .8, 5, .6)


@form('boar/boar.glb')
def rareboar():
    """Bellygrub and Agathelos: rust and gold, four great tusks, a black crest twice as tall, a gold ring in the snout."""
    R.coat((dict(hue=(0, 60), sat=(.05, .5)), ['3c1404', '9c4c14', 'e09438', 'ffdc90'], 1.1), (dict(sat=(0, .06), val=(.4, 1)), ['9c4c14', 'e09438', 'ffe4a4'], 1.0))
    R.swatch('tusk', '80603c', 'fffbec', bands=4); R.swatch('gold', '7a4408', 'ffe070'); R.swatch('bristle', '0c0808', '5c2c18'); R.swatch('scar', '4c0c10', 'c84848')
    R.bulk({'Torso3': 1, 'Neck1': 1, 'Torso2': .8, 'Neck2': .6, 'Torso': .5}, lambda p, k: (p.x * (1 + .28 * k), p.y, p.z + max(0, p.z - 2.4) * .16 * k)); R.swell({'Head': 1}, (0, -3.7, 2.2), 1.15)
    for s in BOTH:
        R.horn('tusk', R.on('Head', (s * .72, -5.1, 1.35)), [(-s * .15, 0, -.1), (s * .55, -.25, .15), (s * .85, -.55, .8), (s * .62, -.7, 1.5)], .26, 8, 9)
        R.horn('tusk', R.on('Head', (s * .82, -4.45, 1.45)), [(-s * .15, 0, -.1), (s * .5, -.1, .15), (s * .8, -.35, .65), (s * .7, -.5, 1.15)], .21, 8, 8)
        for i in range(6): R.spike('bristle', R.top(s * (.35 + .08 * i), -2.6 + .3 * i), .9 - .08 * i, .1, (s * .7, .6, 1), .8, sides=4)
    for i, y in enumerate(np.linspace(-3.3, 1.2, 16)): R.feather('bristle', R.top(0, y), (0, .5, 1), 1.9 * (1 - abs(i - 6) / 13), .24, (0, 1, -.4), t=.1)
    q = R.on('Head', (0, -6.1, 1.35)); pts = [(math.cos(a) * .3, -.05, math.sin(a) * .32) for a in np.linspace(.5, 2 * math.pi + .5, 10)]
    R.K.tube(R.part('gold'), R.swatches['gold'], [q.p + V(*p) for p in pts], [.06] * 10, q.w, sides=5)
    for i in range(3): h = R.side(1, -.9 + .35 * i, 2.6); R.board('scar', h, (.05, .25, -1), (0, 1, 0), .9, .06, .06, (.2, 1, 1, .7, .1))


@form('bear/bear.glb')
def rarebear():
    """Old Grizzlegut: a bear so old the wood has grown on him: moss-black hide, a turf of moss, toadstools and boughs."""
    R.coat((dict(hue=(0, 60), sat=(.45, 1)), ['060c08', '18301c', '2c5030', '64885c'], 1.35), (dict(hue=(0, 60), sat=(.3, .45), val=(.12, 1)), ['1c2414', '5c6c38', 'a4ac70'], 1.0))
    R.swatch('moss', '1c3c10', '8cc844'); R.swatch('moss2', '2c4c18', 'c0dc64'); R.swatch('cap', '7c1410', 'ff6c44'); R.swatch('stalk', 'a08c68', 'fff4dc'); R.swatch('bough', '2c1c10', '9c7448', bands=3); R.glow('eye', (.65, 1, .25), .9); R.glow('spore', (.7, 1, .4), .6)
    R.swell({'Torso2': .8, 'Torso3': 1, 'Neck1': 1, 'Neck2': .8, 'Neck3': .5}, (0, -1.0, 1.5), (1.18, 1.05, 1.18)); g = np.random.default_rng(4)
    for i in range(46):
        y = g.uniform(-1.6, .8); x = g.uniform(-.5, .5); h = R.top(x, y); R.feather('moss' if i % 2 else 'moss2', h, (x * 1.5, .7, g.uniform(.1, .5)), g.uniform(.24, .4), .13, (1, 0, 0), t=.05)
    def stool(x, y, r):
        h = R.top(x, y)
        if not h: return
        w = (h.n + V(0, 0, 1.2)).normalized(); R.K.tube(R.part('stalk'), R.swatches['stalk'], [h.p - w * .05, h.p + w * r * 1.7], [r * .4, r * .3], h.w, sides=6); R.B.horn(R.part('cap'), R.swatches['cap'], [h.p + w * r * 1.4, h.p + w * r * 1.9, h.p + w * r * 2.4], r * 1.25, h.w, sides=8, squash=(1, 1))
    for x, y, r in ((.28, -.75, .2), (-.3, -.45, .17), (.12, -.1, .15), (-.12, .3, .19), (.34, .1, .12), (-.36, -1.1, .13)): stool(x, y, r)
    for s in BOTH:   # (boughs like antlers)
        h = R.on('Head', (s * .2, -1.95, 1.72)); R.horn('bough', h, [(0, 0, -.1), (s * .22, .05, .28), (s * .5, .0, .5), (s * .62, -.05, .92)], .075, 6, 7)
        for p, q in (((s * .22, .05, .28), (s * .1, -.12, .62)), ((s * .5, 0, .5), (s * .84, -.1, .62)), ((s * .56, 0, .7), (s * .4, .02, 1.02))): R.horn('bough', R.on('Head', tuple(h.p + V(*p))), [(0, 0, 0), tuple((V(*q) - V(*p)) * .5 + V(0, .03, 0)), tuple(V(*q) - V(*p))], .045, 5, 4)
        for i in range(3): R.sac('spore', R.side(s, -.9 + .5 * i, 1.35 + .1 * (i % 2)), .045, .3)
        for i in range(4): R.feather('moss', R.side(s, -1.3 + .3 * i, 1.0), (s * .15, .1, -1), .42, .11, (0, 1, 0), t=.04)


@form('lion/lion.glb')
def rarelion():
    """Echeyakee, the white mist: snow-white, a mane of black blades, sabre teeth, a collar of gold and turquoise."""
    R.coat((dict(hue=(10, 60)), ['28242c', '5c5468', '948ca4', 'c8c0d4'], 1.0), only=('mane', 'ruff')); R.coat((dict(hue=(10, 60), sat=(.1, 1), val=(.25, 1)), ['545870', 'b4bcd0', 'f0f4fc', 'ffffff'], 1.05))
    R.swatch('mane', '0c0a14', '6c6480'); R.swatch('sabre', '988460', 'fffdf0', bands=2); R.swatch('gold', '7a4408', 'ffe070', rim='fff4b0'); R.swatch('turq', '086068', '58f0dc'); R.glow('eye', (.3, .85, 1), .9)
    R.swell({'Torso3': 1, 'Torso2': .6, 'Neck1': .8}, (0, -.9, 1.5), (1.15, 1.05, 1.1))
    for i, y in enumerate(np.linspace(-1.95, .35, 13)):
        for x in ((0, .3, -.3) if i % 2 else (.15, -.15)): R.feather('mane', R.top(x, y), (x * 1.8, .7, .75), .62 * (1 - abs(i - 4) / 14) * (1 - abs(x) * .4), .11, (1, .2, 0), t=.05)
    for s in BOTH:
        R.horn('sabre', R.on('Head', (s * .13, -2.38, 1.22)), [(0, 0, .06), (s * .01, -.05, -.2), (s * .01, .0, -.42), (0, .1, -.6)], .06, 7, 6)
        for i in range(5): a = .35 + .5 * i; h = R.round_((0, -1.72, 1.35), (s * math.sin(a), -.35, -math.cos(a))); R.sac('turq' if i % 2 else 'gold', h, .11, .2)
        R.sac('eye', R.on('Head', (s * .165, -2.2, 1.52)), .035, 1)
    h = R.round_((0, -1.72, 1.35), (0, -.5, -1)); R.board('gold', h, (0, -.3, -1), (1, 0, 0), .42, .17, .06, (.5, 1, .9, .6, .1)); R.sac('turq', R.Hit(h.p + V(0, -.1, -.16), V(0, -1, 0), h.w) if h else None, .08, .2)


@form('vulture/vulture.glb')
def rarevulture():
    """Vultros: storm blue and white, a crest of long plumes, streamers for a tail, talons of gold."""
    R.coat((dict(hue=(340, 360), sat=(.5, 1)), ['7a4408', 'e0a020', 'ffe880'], 1.4), (dict(hue=(0, 15), sat=(.5, 1)), ['7a4408', 'e0a020', 'ffe880'], 1.4), (dict(hue=(180, 290)), ['04202c', '0c5c74', '2cb0bc', 'b4fcf0'], 2.7))
    R.lamp('glow', (1, .9, .2)); R.swatch('plume', '08485c', '9cfcec', bands=2); R.swatch('white', '6c98a8', 'ffffff'); R.swatch('gold', '7a4408', 'ffe070'); R.swatch('bone', '806c50', 'fffaec')
    R.swell({'head': 1, 'jaw': 1, 'neck_2': .5}, (0, -.35, 1.9), 1.25)
    for i in range(7): x = (i - 3) * .028; R.feather('white' if i % 2 else 'plume', R.on('head', (x, -.36 + .02 * abs(i - 3), 2.06)), (x * 9, .75, .7), .95 - .1 * abs(i - 3), .12, (1, 0, 0), t=.03)
    for i in range(5): x = (i - 2) * .06; R.feather('white' if i % 2 else 'plume', R.on('tail_1', (x, .85, .93)), (x * 2.4, 1, -.45), 1.15 - .14 * abs(i - 2), .1, (1, 0, 0), t=.02)
    for i in range(11): a = (i - 5) * .33; R.feather('white', R.round_((0, -.1, 1.62), (math.sin(a), -math.cos(a), .1)), (math.sin(a) * .7, -math.cos(a) * .7, -.7), .28, .09, (math.cos(a), math.sin(a), 0), t=.02)
    for s in BOTH:
        for i in range(6): R.feather('white', R.top(s * (.45 + .3 * i), .1), (s * .5, 1, .12), .5 + .04 * i, .11, (1, 0, 0), t=.02)
        for y in (-.18, -.1): R.spike('gold', R.on('toes.L' if s > 0 else 'toes.R', (s * .13, y, .0)), .2, .035, (s * .1, -.6, -.8), 1)
        R.spike('bone', R.on('chest', (s * .07, -.42, 1.42)), .16, .035, (s * .1, -.3, -1), 1)


@form('murloc/murloc.glb')
def raremurloc():
    """Old Murk-Eye, king of a shoal: pale violet, indigo fins, one eye blind, a crown of shell and coral, a trident."""
    R.coat((dict(hue=(0, 22), sat=(.7, 1)), ['1c0c50', '3c28a0', '7c68ec', 'c4b8ff'], 1.0), (dict(hue=(338, 360), sat=(.7, 1)), ['1c0c50', '3c28a0', '7c68ec', 'c4b8ff'], 1.0), (dict(hue=(22, 58), sat=(.55, 1)), ['7060b0', 'b0a4e0', 'd8d0f8'], .9), (dict(hue=(62, 150), sat=(.3, 1)), ['3c2c5c', '8474b0', 'c0b0e0', 'ece4ff'], 1.1), (dict(hue=(150, 200), sat=(.3, 1)), ['501850', 'a83c98', 'f084d0'], 1.2))
    R.swatch('fin', '200c58', '9c88ff', bands=3); R.swatch('shell', '9c6c60', 'fff0e0', bands=5); R.swatch('coral', 'a01848', 'ff90a8'); R.swatch('gold', '7a4408', 'ffe070'); R.swatch('blind', 'a8b0b8', 'ffffff'); R.swatch('scar', '5c1840', 'f0a0c0'); R.swatch('iron', '30444c', 'c8e8e8'); R.glow('pearl', (.7, .95, 1), .5)
    R.swell({'upperarm.l': .7, 'upperarm.r': .7, 'chest': 1, 'spine': .6}, (0, -.25, .85), (1.15, 1.12, 1.05))
    for i in range(9):   # (the crown: shells round the brow, coral between, a pearl before)
        a = (i - 4) * .42; d = (math.sin(a), -math.cos(a) * .9, 1.1); h = R.round_((0, -.45, 1.2), d)
        if i % 2: R.horn('coral', h, [(0, 0, -.03), (d[0] * .06, d[1] * .03, .12), (d[0] * .14, d[1] * .08, .26)], .03, 5, 4)
        else: R.spike('shell', h, .24, .07, (d[0], d[1] * .6, 1.6), .8, sides=6)
    R.sac('pearl', R.round_((0, -.45, 1.2), (0, -1, .95)), .07, .1)
    for i, y in enumerate(np.linspace(-.35, .4, 7)): R.feather('fin', R.top(0, y), (0, .55, 1), .62 - .05 * abs(i - 2), .11, (0, 1, -.4), t=.025)
    e = R.on('head', (-.27, -.58, 1.24)); R.sac('blind', R.Hit(e.p, V(-1, -.4, .1).normalized(), e.w), .12, .8); R.board('scar', R.Hit(V(-.33, -.68, 1.4), e.n, e.w), (-.05, .02, -1), (0, 1, 0), .34, .02, .03, (.3, 1, 1, .8, .2))
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(3): R.feather('fin', R.on(f'lowerarm.{b}', (s * (.58 + .09 * i), -.06, 1.12)), (s * .3, .4, 1), .3 - .05 * i, .08, (1, 0, 0), t=.02)
        R.spike('shell', R.on(f'upperarm.{b}', (s * .3, -.32, 1.02)), .3, .15, (s * .5, 0, 1), 1, sides=8)
    h = R.ends('Spear')[0]; x = h.n.cross(V(0, 1, 0)).normalized()
    for s in BOTH: R.horn('iron', R.Hit(h.p - h.n * .3, h.n, h.w), [(0, 0, 0), tuple(x * s * .15 + h.n * .06), tuple(x * s * .15 + h.n * .34)], .035, 6, 5)
    R.sac('gold', R.Hit(h.p - h.n * .32, h.n, h.w), .06, 1)


@form('kobold/kobold.glb')
def rarekobold():
    """Narg the Taskmaster: ash-grey hide, a great rack of candles down his back, spiked iron on his shoulders, a gold chain."""
    R.coat((dict(hue=(0, 15), sat=(.1, .5)), ['24242c', '58586c', '9090a4', 'c4c4d4'], 1.0), (dict(hue=(330, 360), sat=(.1, .9)), ['3c1424', '883c50', 'd08088'], 1.1), (dict(hue=(200, 240), sat=(.3, 1)), ['3c0808', '8c1c18', 'd04c34'], 1.7), (dict(hue=(80, 140), sat=(.3, 1)), ['5c0c0c', 'c03020', 'ff8c5c'], 1.1), (dict(hue=(15, 60), sat=(.3, .7), val=(.35, 1)), ['1c1410', '4c3828', '887058'], 1.0), only=('Head', 'Arm', 'Leg', 'Body', 'Ears', 'Tail', 'Kilt', 'Ruff', 'Candle', 'Sack'))
    R.lamp('flame', (1, .72, .2)); R.glow('fire', (1, .7, .18), .95); R.swatch('wax', 'a0301c', 'ffb890'); R.swatch('wax2', 'b0a080', 'fffae0'); R.swatch('iron', '1c2028', '98a4b4', rim='d0d8e0'); R.swatch('gold', '7a4408', 'ffe070'); R.swatch('wood', '2c1808', '8c5c34', bands=3)
    R.swell({'chest': 1, 'spine': .6, 'upperarm.l': .6, 'upperarm.r': .6}, (0, -.2, 1.0), (1.2, 1.15, 1.1)); R.swell({'hand.l': 1, 'lowerarm.l': .5}, (.75, -.24, 1.03), 1.2); R.swell({'lowerarm.r': 1}, (-.6, -.24, 1.03), 1.2)
    def candle(b, p, L, r, w, d=(0, 0, 1)):
        p, d = V(*p), V(*d).normalized(); R.K.tube(R.part(w), R.swatches[w], [p - d * .05, p + d * L], [r, r * .85], {b: 1}, sides=7); R.spike('fire', R.on(b, tuple(p + d * (L + .02))), .15, .045, tuple(d), 1, sides=6)
        for i in range(3): a = i * 2.1 + p.x * 9; R.spike(w, R.on(b, tuple(p + V(math.cos(a) * r * .9, math.sin(a) * r * .9, L * .9))), L * .5, r * .3, (0, 0, -1), 1, sides=4)
    for i, (x, z, L) in enumerate(((-.36, 1.5, .24), (-.2, 1.58, .36), (0, 1.62, .46), (.2, 1.58, .34), (.36, 1.5, .22))): candle('chest', (x, .36 - abs(x) * .3, z), L, .062, 'wax' if i % 2 else 'wax2')
    R.K.tube(R.part('wood'), R.swatches['wood'], [V(-.5, .26, 1.44), V(-.2, .36, 1.54), V(0, .38, 1.57), V(.2, .36, 1.54), V(.5, .26, 1.44)], [.055] * 5, {'chest': 1}, sides=6)
    for x, y, L in ((-.15, -.3, .16), (.16, -.28, .2)): candle('head', (x, y, 1.6), L, .045, 'wax2')
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; h = R.on(f'upperarm.{b}', (s * .33, -.24, 1.16)); R.K.ball(R.part('iron'), R.swatches['iron'], tuple(h.p), (.2, .2, .13), h.w, rings=5, sides=9)
        for i in range(3): R.spike('iron', R.on(f'upperarm.{b}', (s * (.26 + .1 * i), -.24, 1.25 - .03 * i)), .26, .05, (s * (.2 + .4 * i), 0, 1), 1)
        R.ring('iron', (s * .56, -.24, 1.03), (s * .7, -.24, 1.03), .17, .16, {f'lowerarm.{b}': 1}, 10)
    for i in range(9): a = (i - 4) * .3; R.sac('gold', R.round_((0, -.2, 1.0), (math.sin(a), -math.cos(a), -.1 - .35 * math.cos(a))), .05, .1)


@form('trogg/trogg.glb')
def raretrogg():
    """Boss Galgosh: slate violet, a white mane, pale crystal bursting out of his back, a boulder on a pole."""
    R.coat((dict(hue=(20, 45), sat=(.45, .75), val=(.45, 1)), ['1c1430', '4c3c74', '7c6cac', 'b8a8dc'], 1.0), (dict(hue=(12, 20), sat=(.45, .75), val=(.45, 1)), ['1c1430', '4c3c74', '7c6cac', 'b8a8dc'], 1.0), (dict(hue=(0, 12), sat=(.35, .9)), ['14182c', '2c3c64', '5478a0'], 1.3), (dict(hue=(240, 345), sat=(0, .4)), ['3c5c74', '9cc8dc', 'f4ffff'], 1.7))
    R.swatch('gem', '3c6cac', 'e8fcff'); R.glow('gem2', (.5, .85, 1), .55); R.swatch('mane', '8088a0', 'ffffff'); R.swatch('rock', '2c2c38', 'a4a4b4'); R.swatch('iron', '24282e', '9aa6b4', rim='d8e0e8'); R.swatch('gold', '7a4408', 'ffe070')
    R.swell({'chest': 1, 'spine': .8, 'upperarm.l': .8, 'upperarm.r': .8}, (0, -.2, .95), (1.3, 1.22, 1.12)); R.swell({'hand.l': 1, 'lowerarm.l': .6}, (.8, -.3, .98), 1.25)
    for i, (x, y, L) in enumerate(((0, -.12, .62), (.16, -.05, .5), (-.16, -.05, .54), (.07, .08, .42), (-.08, .1, .38))): R.cluster('gem2' if i % 2 else 'gem', R.top(x, y), L, .075, 4, .6, i, (x * 2, .5, 1), .7)
    for i in range(11): a = (i - 5) * .27; h = R.on('head', (math.sin(a) * .17, -.42 + .05 * abs(math.sin(a)), 1.22 + .13 * math.cos(a))); R.feather('mane', h, (math.sin(a) * .9, .55, math.cos(a) * .8), .32, .08, (math.cos(a), 0, -math.sin(a)), t=.03)
    for i in range(7): x = (i - 3) * .045; R.feather('mane', R.on('head', (x, -.69 + abs(x) * .4, .9)), (x * 2, -.12, -1), .3 - abs(x) * .9, .05, (1, 0, 0), t=.03)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(3): R.crystal('gem2' if i == 1 else 'gem', R.top(s * (.28 + .1 * i), -.33), .4 - .06 * i, .06, (s * (.3 + .3 * i), .3, 1), .8, 5, .5)
        R.ring('iron', (s * .56, -.31, .98), (s * .74, -.31, .98), .15, .17, {f'lowerarm.{b}': 1}, 10, .02)
    h = R.ends('Club')[0]; c = h.p - h.n * .02; R.K.ball(R.part('rock'), R.swatches['rock'], tuple(c), .27, h.w, rings=4, sides=6)
    for i in range(7): a = i * .9; d = V(math.cos(a), math.sin(a), math.cos(a * 2.3)).normalized(); R.crystal('gem' if i % 2 else 'gem2', R.Hit(c + d * .2, d, h.w), .24, .055, None, .4, 5, .5)


@form('zombie/zombie.glb')
def rarezombie():
    """A gravedigger's mistake: mustard flesh, boils alight with plague, his own headstone chained to his back, a spade."""
    R.coat((dict(hue=(125, 185), sat=(.25, 1)), ['2c2008', '7c6c1c', 'bcac40', 'e8dc84'], 1.05), (dict(hue=(255, 325), sat=(.4, 1)), ['1c1c14', '48483c', '807c68'], 1.5), (dict(hue=(200, 255), sat=(.1, 1)), ['140c08', '4c3020', '9c7450'], 1.7))
    R.lamp('glow', (.6, 1, .1)); R.glow('boil', (.62, 1, .08), .6); R.swatch('stone', '34383c', 'b4bcb8', rim='d4dcd4'); R.swatch('mark', '101418', '383c40'); R.swatch('iron', '24201c', 'a08c78'); R.swatch('moss', '1c3c10', '7cb43c'); R.swatch('wood', '3a2010', '9a6838', bands=4)
    R.swell({'spine': 1, 'hips': .5, 'chest': .7}, (0, -.03, .9), (1.35, 1.35, 1.05)); R.swell({'hand.l': 1, 'lowerarm.l': .5}, (.7, -.12, 1.18), 1.25)
    w = {'chest': .8, 'spine': .2}; q = V(0, .43, .72); R.board('stone', R.Hit(q, V(0, 1, 0), w), (0, .18, 1), (1, 0, 0), 1.35, .43, .17, (1, 1, 1, .97, .6))
    for a, d, x, L, k in (((0, .62, 1.3), (0, .18, 1), (1, 0, 0), .5, .04), ((-.17, .67, 1.62), (1, 0, 0), (0, .18, 1), .34, .04)): R.board('mark', R.Hit(V(*a), V(0, 1, 0), w), d, x, L, k, .05, (1, 1, 1, 1, 1))
    for i in range(7): R.feather('moss', R.Hit(V((i - 3) * .12, .64 + .03 * (i % 2), 1.68 - abs(i - 3) * .05), V(0, 0, 1), w), ((i - 3) * .2, .5, -.5), .24, .08, (1, 0, 0), t=.04)
    for s in BOTH: R.chain('iron', (s * .33, .38, 1.5), w, 8, .05, (-s * .55, -.75, -.5))
    g = np.random.default_rng(6)
    for i in range(12): a = g.uniform(0, 6.28); R.sac('boil', R.round_((0, -.05, g.uniform(.75, 1.25)), (math.cos(a), -abs(math.sin(a)), g.uniform(-.2, .3))), g.uniform(.03, .06), .5)
    for s in BOTH:
        for i in range(3): R.sac('boil', R.top(s * (.22 + .22 * i), -.12), .03 + .015 * (i % 3), .5)
    h = R.on('handslot.r', tuple(R.rig.matrix_world @ R.rig.data.bones['handslot.r'].head_local)); d = V(0, -1, 0); R.K.tube(R.part('wood'), R.swatches['wood'], [h.p - d * .5, h.p + d * .85], [.035, .035], h.w, sides=6); R.board('iron', R.Hit(h.p + d * .8, d, h.w), tuple(d), (1, 0, 0), .55, .2, .05, (.9, 1, 1, .8, .25))


@form('skeleton/skeleton.glb')
def rareskeleton():
    """The Skeletal Warlord: blood-red bones in gilded plate, a horned helm, a torn black cloak, a notched greatsword."""
    R.coat((dict(hue=(10, 60), sat=(.15, .75)), ['2c0404', '8c1c14', 'd84c34', 'ffa880'], 1.0)); R.lamp('glow', (.2, .9, 1))
    R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('white', '6c6c78', 'f8f8ff', rim='ffd860'); R.swatch('horn', '241410', 'e8d8b8', bands=4); R.swatch('cloak', '08060c', '3c2c4c'); R.swatch('steel', '2c343c', 'd0e0ec', rim='ffffff'); R.glow('gem', (.2, .9, 1), .7)
    R.cut(lambda p: True, ('Sword',)); hd = {'head': 1}
    R.ring('gold', (0, -.02, 2.02), (0, -.02, 2.1), .19, .185, hd, 12); R.K.ball(R.part('white'), R.swatches['white'], (0, -.01, 2.1), (.185, .195, .13), hd, rings=6, sides=12); R.board('white', R.on('head', (0, -.2, 2.08)), (0, -.02, -1), (1, 0, 0), .2, .032, .03, (1, 1, .9, .7, .4)); R.sac('gem', R.Hit(V(0, -.2, 2.1), V(0, -1, 0), hd), .035, .3)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .6, 'chest': .4}
        R.horn('horn', R.on('head', (s * .15, -.02, 2.1)), [(0, 0, 0), (s * .16, -.02, .02), (s * .27, -.06, .16), (s * .24, -.12, .36)], .06, 8, 7)
        for i, (x, z, r) in enumerate(((.27, 1.75, .19), (.37, 1.68, .165), (.46, 1.61, .14))): R.K.ball(R.part('white'), R.swatches['white'], (s * x, 0, z), (r * 1.05, r * 1.15, r * .72), u, rings=5, sides=10)
        for i in range(3): R.spike('gold', R.on(f'upperarm.{b}', (s * (.22 + .11 * i), 0, 1.86 - .06 * i)), .26 - .03 * i, .045, (s * (.15 + .3 * i), 0, 1), 1)
        R.ring('white', (s * .6, 0, 1.66), (s * .84, 0, 1.66), .085, .11, {f'lowerarm.{b}': 1}, 10, .015); R.ring('gold', (s * .84, 0, 1.66), (s * .88, 0, 1.66), .12, .12, {f'lowerarm.{b}': 1}, 10)
        R.ring('white', (s * .13, -.01, .2), (s * .13, -.01, .5), .085, .115, {f'lowerleg.{b}': 1}, 10, .015); R.spike('gold', R.on(f'lowerleg.{b}', (s * .13, -.1, .5)), .16, .06, (0, -.5, 1), 1)
        R.board('white', R.on('hips', (s * .17, -.02, 1.12)), (s * .35, 0, -1), (0, 1, 0), .4, .13, .035, (.8, 1, 1, .85, .4))
    R.board('gold', R.on('spine', (0, -.17, 1.2)), (0, 0, -1), (1, 0, 0), .42, .1, .03, (.9, 1, .9, .7, .2)); R.ring('gold', (0, 0, 1.12), (0, 0, 1.19), .25, .25, {'hips': 1}, 12)
    for i in range(5): x = (i - 2) * .13; w = {'chest': .7, 'spine': .3}; R.board('cloak', R.Hit(V(x, .15, 1.72), V(0, 1, 0), w), (x * .5, .22, -1), (1, 0, 0), 1.25 - .17 * (i % 2) - .08 * abs(i - 2), .085, .025, (.9, 1, 1, .85, .1))
    h = R.on('handslot.r', tuple(R.rig.matrix_world @ R.rig.data.bones['handslot.r'].head_local)); d = V(0, -1, 0); R.K.tube(R.part('horn'), R.swatches['horn'], [h.p - d * .2, h.p + d * .1], [.03, .03], h.w, sides=6); R.board('gold', R.Hit(h.p + d * .1 - V(0, 0, .19), d, h.w), (0, 0, 1), tuple(d), .38, .045, .07, (.6, 1, 1, 1, .6)); R.board('steel', R.Hit(h.p + d * .12, d, h.w), tuple(d), (0, 0, 1), 1.15, .1, .035, (.8, 1, .82, 1.1, .1))


@form('banshee/banshee.glb')
def rarebanshee():
    """A banshee queen: wine-dark gown, silver hair, a crown of black thorns, long ribbons of grave cloth."""
    R.coat((dict(), ['585c70', 'a8acc0', 'f0f0fc', 'ffffff'], .95), only=('Mane',)); R.coat((dict(), ['120210', '400a2c', '74184a', 'b04c80'], 1.0), only=('Gown', 'Sleeve', 'Belt', 'Body')); R.coat((dict(hue=(150, 260)), ['3c3458', '8c84b0', 'd0c8ec', 'f4f0ff'], 1.0))
    R.lamp('glow', (1, .2, .35)); R.swatch('thorn', '0c0810', '6c4870'); R.swatch('gold', '6c3c08', 'ffd860'); R.swatch('cloth', '18040c', 'a02860'); R.swatch('pale', '6c6484', 'f0e8ff'); R.glow('ruby', (1, .15, .3), .8)
    for i in range(11):
        a = (i - 5) * .33; L = .62 - .055 * abs(i - 5); p = (math.sin(a) * .39, -.04 - math.cos(a) * .4, 1.76); R.horn('thorn', R.on('head', p), [(0, 0, -.06), (p[0] * .12, p[1] * .12, L * .45), (p[0] * (.5 if i % 2 else .25), p[1] * .2, L)], .05, 6, 5)
    R.K.tube(R.part('gold'), R.swatches['gold'], [V(math.sin(a) * .41, -.04 - math.cos(a) * .42, 1.74) for a in np.linspace(-1.8, 1.8, 12)], [.032] * 12, {'head': 1}, sides=5); R.sac('ruby', R.Hit(V(0, -.47, 1.76), V(0, -1, 0), {'head': 1}), .07, .2)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(4): R.board('cloth', R.on(f'lowerarm.{b}', (s * (.5 + .1 * i), .08, 1.06)), (s * .15, .35, -1), (1, 0, 0), .85 - .1 * i, .06, .02, (.7, 1, 1, .9, .1))
        for i in range(3): R.spike('thorn', R.on(f'upperarm.{b}', (s * (.18 + .1 * i), 0, 1.18)), .34 - .05 * i, .045, (s * (.3 + .3 * i), .3, 1), 1)
        R.ring('gold', (s * .7, 0, 1.105), (s * .76, 0, 1.105), .115, .115, {f'lowerarm.{b}': 1}, 10)
    for i in range(9): a = (i - 4) * .3; R.board('cloth', R.Hit(V(math.sin(a) * .28, .05 + math.cos(a) * .22, 1.2), V(0, 1, 0), {'chest': .6, 'spine': .4}), (math.sin(a) * .5, .55 * math.cos(a) + .1, -1), (math.cos(a), -math.sin(a), 0), 1.35 - .2 * (i % 2), .075, .02, (.8, 1, 1, .8, .1))


@form('elemental/rockelemental.glb')
def rareelemental():
    """The Primordial Behemoth: pale stone under a mantle of turf, green crystal in its shoulders, runes alight."""
    R.coat((dict(hue=(0, 45), sat=(.05, .75)), ['181e22', '46525a', '76848a', 'a8b6b4'], .95)); R.lamp('glow', (.35, 1, .45), .8)
    R.swatch('grass', '1c4c10', '9cdc48'); R.swatch('grass2', '2c5c18', 'd4ec70'); R.swatch('gem', '0c7c4c', 'c0ffd4'); R.glow('gem2', (.25, 1, .5), .55); R.swatch('rock', '3c464c', 'a4b0b0'); R.swatch('flower', 'c05c18', 'fff0a0')
    R.swell({'chest': 1, 'spine': .6}, (0, 0, 1.05), (1.22, 1.3, 1.12)); R.swell({'hand.l': 1, 'lowerarm.l': .6}, (.85, 0, 1.1), 1.18); R.swell({'hand.r': 1, 'lowerarm.r': .6}, (-.85, 0, 1.1), 1.18)
    g = np.random.default_rng(8)
    for i in range(70):
        x, y = g.uniform(-.62, .62), g.uniform(-.28, .32); h = R.top(x, y)
        if h and h.p.z > 1.1: R.feather('grass' if i % 3 else 'grass2', h, (x * 1.4, y * 1.5, .75), g.uniform(.13, .24), .035, (g.uniform(-1, 1), g.uniform(-1, 1), 0), t=.02)
    for s in BOTH:
        for i, (x, y, L) in enumerate(((.46, .05, .55), (.62, 0, .42), (.36, .15, .4))): R.cluster('gem2' if i % 2 else 'gem', R.top(s * x, y), L, .065, 4, .6, i, (s * .6, .3, 1), .7)
        for i in range(4): R.spike('rock', R.top(s * (.75 + .1 * i), 0), .2, .07, (s * .4, .1, 1), .7, sides=4)
        for i in range(6): R.feather('grass', R.side(s, -.12 + .05 * i, 1.12) if i < 3 else R.top(s * (.6 + .08 * i), -.12), (s * .3, -.3, -1), .26, .045, (0, 1, 0), t=.02)
        b = 'l' if s > 0 else 'r'; q = R.middle(f'hand.{b}')
        for i in range(3): R.crystal('gem', R.Hit(q + V(s * .1, (i - 1) * .1, .08), V(s, 0, .4), {f'hand.{b}': 1}), .24, .045, None, .4, 5, .5)
    for i in range(5): h = R.front((i - 2) * .06, .98 + .05 * abs(i - 2)); R.feather('grass2', h, ((i - 2) * .1, -.3, -1), .3, .05, (1, 0, 0), t=.03)
    for i in range(7): h = R.top(g.uniform(-.5, .5), g.uniform(-.2, .2)); R.sac('flower', R.Hit(h.p + V(0, 0, .13), V(0, 0, 1), h.w) if h else None, .035, 0)


@form('satyr/satyr.glb')
def raresatyr():
    """Prince Raze: bone-white skin, magenta fur, a rack of tall ringed horns, gold and fel green at shoulder and brow."""
    R.coat((dict(hue=(0, 14), sat=(.72, 1)), ['5c4854', 'b8a0ac', 'f0e0e4', 'ffffff'], 1.25), (dict(hue=(330, 360), sat=(.25, 1)), ['2c0420', '780c54', 'd02c94', 'ff84cc'], 1.9), (dict(hue=(0, 14), sat=(.45, .72)), ['2c0420', '780c54', 'd02c94', 'ff84cc'], 1.6))
    R.lamp('glow', (.45, 1, .2)); R.swatch('horn', '2c1c24', 'f0d8c0', bands=7); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('fur', '4c0838', 'f050b0'); R.glow('fel', (.4, 1, .15), .7); R.swatch('cloth', '10240c', '4c9c2c')
    R.swell({'chest': 1, 'upperarm.l': .7, 'upperarm.r': .7}, (0, -.1, 1.25), (1.18, 1.12, 1.08))
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .7, 'chest': .3}
        R.horn('horn', R.on('head', (s * .16, -.2, 2.02)), [(0, 0, -.05), (s * .16, .06, .25), (s * .2, .2, .6), (s * .06, .34, .95)], .085, 8, 12)
        R.horn('horn', R.on('head', (s * .27, -.12, 1.94)), [(0, 0, 0), (s * .24, .04, .06), (s * .42, -.02, .26), (s * .38, -.12, .5)], .06, 7, 9)
        for i, (x, z, r) in enumerate(((.24, 1.42, .2), (.36, 1.37, .17))): R.K.ball(R.part('gold'), R.swatches['gold'], (s * x, -.12, z), (r, r * 1.1, r * .62), u, rings=5, sides=9)
        for i in range(3): R.spike('horn', R.on(f'upperarm.{b}', (s * (.22 + .11 * i), -.12, 1.53 - .04 * i)), .28 - .04 * i, .05, (s * (.3 + .3 * i), .1, 1), 1)
        R.sac('fel', R.on(f'upperarm.{b}', (s * .33, -.3, 1.42)), .065, 1)
        for i in range(4): R.feather('fur', R.on(f'lowerarm.{b}', (s * (.5 + .07 * i), -.02, 1.24)), (s * .3, .6, -.8), .34, .08, (1, 0, 0), t=.03)
        R.ring('gold', (s * .56, -.115, 1.265), (s * .7, -.115, 1.265), .15, .14, {f'lowerarm.{b}': 1}, 10)
    R.ring('gold', (0, -.03, .58), (0, -.03, .68), .29, .3, {'hips': 1}, 12); R.sac('fel', R.on('hips', (0, -.33, .63)), .08, 1)
    for i in range(3): R.board('cloth', R.on('hips', ((i - 1) * .11, -.3, .6)), ((i - 1) * .15, -.2, -1), (1, 0, 0), .5 - .08 * abs(i - 1), .07, .025, (.9, 1, 1, .8, .1))


@form('furbolg/furbolg.glb')
def rarefurbolg():
    """Chieftain Bloodmaw: blue-black, a war bonnet of flame-coloured feathers, a chain of teeth, carved poles on his back."""
    R.coat((dict(hue=(150, 210), sat=(.35, 1)), ['5c1404', 'c0440c', 'ff9c30', 'ffe080'], 1.1), (dict(hue=(10, 45), sat=(.5, 1)), ['0c1020', '283450', '50648c', '8ca0c0'], 1.15), (dict(hue=(10, 35), sat=(.3, .5)), ['58607c', 'a0acc0', 'dce4f0'], 1.0))
    R.swatch('red', '5c0c04', 'ff5c28', bands=1); R.swatch('orange', '8c3404', 'ffb840', bands=1); R.swatch('cream', '7a5a30', 'fff4d0', bands=2); R.swatch('tooth', '806c44', 'fffaec'); R.swatch('wood', '3c1c0c', 'b8743c', bands=5); R.swatch('paint', '086068', '48e8d8', bands=3); R.swatch('stone', '30343c', 'a8b0bc'); R.glow('eye', (1, .55, .1), .9)
    R.swell({'chest': 1, 'spine': .6}, (0, -.1, 1.05), (1.12, 1.12, 1.08))
    for row, (y, z, L) in enumerate(((-.46, 1.53, .55), (-.34, 1.5, .66))):
        n = 9 - row
        for i in range(n): a = (i / (n - 1) - .5) * 2.7; R.feather(('red', 'cream', 'orange')[(i + row) % 3], R.on('head', (math.sin(a) * .24, y, z + .1 * math.cos(a))), (math.sin(a) * .95, .4 + .25 * row, math.cos(a) + .1), L * (1 - .1 * (i % 2)), .1, (math.cos(a), 0, -math.sin(a)), t=.025)
    for i in range(9): a = (i - 4) * .3; R.spike('tooth', R.round_((0, -.1, 1.12), (math.sin(a), -math.cos(a), .12 - .3 * math.cos(a))), .15, .04, (math.sin(a) * .3, -.4, -1), .9)
    for s in BOTH:   # (carved poles, painted, a feather at each head)
        w = {'chest': 1}; p = V(s * .2, .36, .72); d = V(s * .22, .12, 1).normalized()
        R.K.tube(R.part('wood'), R.swatches['wood'], [p, p + d * .55, p + d * 1.1], [.045, .05, .055], w, sides=7); R.K.ball(R.part('paint'), R.swatches['paint'], tuple(p + d * 1.18), (.1, .1, .12), w, rings=5, sides=8)
        for i in range(3): R.feather(('orange', 'red', 'cream')[i], R.Hit(p + d * 1.27, d, w), (s * .3 + (i - 1) * .5, .25, .9), .36, .07, (1, 0, 0), t=.02)
        for t in BOTH: R.spike('tooth', R.Hit(p + d * 1.15 + V(t * .1, 0, 0), d, w), .18, .04, (t, 0, .5), 1)
        b = 'l' if s > 0 else 'r'
        for i in range(3): R.spike('tooth', R.top(s * (.36 + .11 * i), -.18), .22, .05, (s * (.3 + .2 * i), 0, 1), .8)
    h = R.ends('Club')[0]; R.K.ball(R.part('stone'), R.swatches['stone'], tuple(h.p - h.n * .1), .24, h.w, rings=4, sides=7)
    for i in range(9): a = i * .7; d = V(math.cos(a), math.sin(a), math.cos(a * 2.1)).normalized(); R.spike('tooth', R.Hit(h.p - h.n * .1 + d * .2, d, h.w), .2, .05)


@form('naga/naga.glb')
def rarenaga():
    """Lord Sakrasis: bright sea-blue under dark violet plate, a tall crest, spines at every joint, a golden trident."""
    R.coat((dict(hue=(130, 215), sat=(.15, 1)), ['04304c', '0c78a8', '34c8e8', 'b4fcff'], 1.35), (dict(hue=(60, 130), sat=(.1, .6)), ['04304c', '0c78a8', '34c8e8', 'b4fcff'], 1.1), (dict(hue=(12, 50), sat=(.7, 1)), ['1c0c40', '48249c', '9058f0', 'd8b0ff'], 1.0), (dict(hue=(12, 50), sat=(.5, .7)), ['3c5c80', '9ccce0', 'e8ffff'], 1.0), (dict(hue=(330, 360), sat=(.4, 1)), ['1c0c40', '48249c', '9058f0', 'd8b0ff'], 1.0))
    R.swatch('plate', '140c2c', '6c50b0', rim='d8b0ff'); R.swatch('spine', '1c0c40', 'c8a0ff', bands=3); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('fin', '1c1060', 'a878ff', bands=4); R.glow('rune', (.35, 1, .5), .7)
    R.swell({'chest': 1, 'spine': .6, 'upperarm.l': .7, 'upperarm.r': .7}, (0, -.08, 1.45), (1.25, 1.2, 1.05))
    for i in range(7): a = (i - 3) * .3; R.feather('fin', R.on('head', (math.sin(a) * .1, -.1 + .06 * abs(i - 3), 2.06)), (math.sin(a) * .8, .4, math.cos(a)), .85 - .08 * abs(i - 3), .11, (math.cos(a), 0, -math.sin(a)), t=.03)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .7, 'chest': .3}
        for i, (x, z, r) in enumerate(((.26, 1.67, .24), (.4, 1.6, .2), (.52, 1.53, .16))): R.K.ball(R.part('plate'), R.swatches['plate'], (s * x, -.13, z), (r, r * 1.15, r * .62), u, rings=5, sides=9)
        for i in range(5): R.spike('spine', R.on(f'upperarm.{b}', (s * (.2 + .1 * i), -.1, 1.82 - .055 * i)), .46 - .05 * i, .055, (s * (.25 + .28 * i), .15, 1), 1)
        R.sac('rune', R.on(f'upperarm.{b}', (s * .34, -.35, 1.66)), .06, 1); R.ring('gold', (s * .5, -.13, 1.485), (s * .7, -.13, 1.485), .15, .14, {f'lowerarm.{b}': 1}, 10)
        for i in range(3): R.feather('fin', R.on(f'lowerarm.{b}', (s * (.48 + .1 * i), -.02, 1.52)), (s * .5, .8, .5), .36, .09, (1, 0, 0), t=.02)
    R.board('plate', R.on('chest', (0, -.38, 1.66)), (0, -.02, -1), (1, 0, 0), .46, .2, .05, (.9, 1, .9, .65, .2)); R.sac('rune', R.on('chest', (0, -.42, 1.52)), .07, 1)
    for i in range(9): R.feather('fin', R.top(-.02 - .11 * max(0, i - 3), .3 + .11 * i), (0, .2, 1), .34 - .02 * i, .11, (0, 1, 0), t=.03)
    h = R.ends('Trident')[0]; x = h.n.cross(V(0, 0, 1)).normalized()
    for s in BOTH: R.horn('gold', R.Hit(h.p - h.n * .34, h.n, h.w), [(0, 0, 0), tuple(x * s * .24 + h.n * .02), tuple(x * s * .27 + h.n * .3), tuple(x * s * .16 + h.n * .62)], .045, 6, 7)
    R.spike('gold', h, .3, .06, tuple(h.n), 1)


@form('harpy/harpy.glb')
def rareharpy():
    """A matriarch: ivory plumage barred with black, dusky skin, a crown of bone and plumes, skulls at her neck."""
    R.coat((dict(hue=(325, 360), sat=(.6, 1)), ['0c0608', '34202c', '6c4c5c'], 1.4), (dict(hue=(10, 40), sat=(.6, 1)), ['5c3008', 'd09020', 'ffe070'], 1.0), (dict(hue=(225, 260), sat=(.3, 1)), ['100814', '30203c', '584468'], 1.6), (dict(hue=(205, 235), sat=(.08, .5), val=(.45, 1)), ['3c1c38', '805078', 'b888a8', 'e8c4d8'], 1.0), (dict(hue=(150, 230), sat=(.1, 1)), ['4c4450', 'a49a94', 'e4dcc8', 'fffaf0'], 1.25))
    R.swatch('pale', '6c6460', 'fffaf0', bands=1); R.swatch('black', '0c0810', '544460', bands=1); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('bone', '80684c', 'fff8e8'); R.swatch('hole', '140808', '2c1414'); R.glow('gem', (.8, .3, 1), .7)
    for i in range(9): a = (i - 4) * .3; R.feather(('pale', 'black', 'pale')[i % 3], R.on('head', (math.sin(a) * .3, -.1, 2.32 + .08 * math.cos(a))), (math.sin(a), .35, math.cos(a)), .75 - .07 * abs(i - 4), .1, (math.cos(a), 0, -math.sin(a)), t=.025)
    for i in range(7): a = (i - 3) * .42; R.spike('bone', R.on('head', (math.sin(a) * .39, -.05 - math.cos(a) * .4, 2.2)), .28 - .03 * abs(i - 3), .045, (math.sin(a) * .5, -math.cos(a) * .3, 1), 1)
    R.K.tube(R.part('gold'), R.swatches['gold'], [V(math.sin(a) * .4, -.05 - math.cos(a) * .42, 2.19) for a in np.linspace(-1.9, 1.9, 12)], [.03] * 12, {'head': 1}, sides=5); R.sac('gem', R.on('head', (0, -.48, 2.21)), .06, 1)
    for s in BOTH:
        for i in range(10): t = i / 9; b = ('upperarm', 'lowerarm', 'hand')[min(2, int(t * 3))] + ('.l' if s > 0 else '.r'); R.feather('black' if i % 2 else 'pale', R.on(b, (s * (.3 + .72 * t), .06 + .1 * t, 1.6)), (s * (.25 + .5 * t), 1, -.12), .85 + .5 * t, .12, (1, 0, 0), t=.025)
        b = 'l' if s > 0 else 'r'
        for i in range(4): R.feather('black' if i % 2 else 'pale', R.on(f'upperarm.{b}', (s * (.16 + .07 * i), -.02, 1.7)), (s * (.4 + .2 * i), .3, .8), .34, .09, (1, 0, 0), t=.025)
        R.ring('gold', (s * .56, 0, 1.605), (s * .7, 0, 1.605), .125, .125, {f'lowerarm.{b}': 1}, 10)
    for i in range(3):   # (skulls on a cord)
        c = V((i - 1) * .15, -.33 + .04 * abs(i - 1), 1.56 + .05 * abs(i - 1)); R.K.ball(R.part('bone'), R.swatches['bone'], tuple(c), (.075, .07, .08), {'chest': 1}, rings=5, sides=8)
        for s in BOTH: R.sac('hole', R.on('chest', tuple(c + V(s * .028, -.06, .005))), .022, 1)
    for i in range(7): x = (i - 3) * .09; R.feather('black' if i % 2 else 'pale', R.on('hips', (x, .25, 1.02)), (x * 2, 1, -.5), .95 - .08 * abs(i - 3), .1, (1, 0, 0), t=.025)


@form('ghoul/ghoul.glb')
def rareghoul():
    """The Ghoul Berserker: violet-grey, a wild black mane, iron driven into his back, broken chains, claws like sickles."""
    R.coat((dict(hue=(70, 170), sat=(.05, .5)), ['1c1428', '54446c', '9880b0', 'd4c0e4'], 1.15), (dict(hue=(10, 30), sat=(.45, .8)), ['0c0c10', '2c2c38', '5c5c70'], 1.2))
    R.lamp('glow', (1, .15, .1)); R.swatch('mane', '08060c', '4c3c5c'); R.swatch('iron', '1c1c22', '9098a8', rim='c8d0dc'); R.swatch('rust', '3c1408', 'b05c2c'); R.swatch('claw', '100c10', 'c83c30'); R.swatch('gore', '3c0408', 'c8202c')
    R.swell({'chest': 1, 'spine': .5, 'upperarm.l': .8, 'upperarm.r': .8}, (0, -.2, 1.1), (1.28, 1.2, 1.12)); R.swell({'hand.l': 1, 'lowerarm.l': .5}, (.9, -.3, 1.1), 1.25); R.swell({'hand.r': 1, 'lowerarm.r': .5}, (-.9, -.3, 1.1), 1.25)
    for i in range(15): a = (i - 7) * .24; R.feather('mane', R.on('head', (math.sin(a) * .2, -.38 + .03 * (i % 3), 1.45 + .16 * math.cos(a))), (math.sin(a) * .9, .9, .1 + .5 * math.cos(a)), .62 - .05 * (i % 3), .085, (math.cos(a), 0, -math.sin(a)), (0, .1, -.35), t=.03)
    for i, (y, L) in enumerate(((-.3, .5), (-.14, .62), (.02, .52), (.14, .38))):
        for s in BOTH: R.spike('iron', R.top(s * (.08 + .03 * (i % 2)), y), L, .055, (s * .45, .55, 1), .7, sides=4, squash=(1, .45))
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': 1}
        R.K.ball(R.part('iron'), R.swatches['iron'], (s * .3, -.32, 1.24), (.2, .2, .13), u, rings=5, sides=8)
        for i in range(3): R.spike('iron', R.on(f'upperarm.{b}', (s * (.22 + .1 * i), -.32, 1.34 - .03 * i)), .3 - .05 * i, .05, (s * (.2 + .35 * i), .1, 1), 1)
        R.ring('rust', (s * .76, -.3, 1.11), (s * .84, -.3, 1.11), .15, .15, {f'lowerarm.{b}': 1}, 10); R.chain('rust', (s * .8, -.3, .96), {f'lowerarm.{b}': 1}, 6, .045)
        for i in range(3): R.horn('claw', R.on(f'hand.{b}', (s * 1.12, -.4 + .1 * i, 1.06)), [(0, 0, 0), (s * .22, -.02, .02), (s * .42, -.04, -.12), (s * .5, -.04, -.32)], .04, 6, 6)
    for i in range(5): R.spike('gore', R.on('head', ((i - 2) * .06, -.66, 1.08)), .16, .025, (0, -.1, -1), 1)


@form('ogre/ogre.glb')
def rareogre():
    """A lord of ogres: storm-blue hide, a horned iron crown, spikes and skulls, a maul grown to match."""
    R.coat((dict(hue=(200, 245), sat=(.3, 1)), ['5c0c08', 'b8281c', 'ff7848'], 1.2), (dict(hue=(14, 36), sat=(.55, 1), val=(.3, 1)), ['101c30', '284468', '486c98', '7ca0c4'], 1.0))
    R.swatch('iron', '1c2028', '8c98a8', rim='c8d4e0'); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('horn', '2c2018', 'f4e4c4', bands=5); R.swatch('bone', '80684c', 'fff8e8'); R.swatch('hole', '140808', '2c1414'); R.swatch('fur', '2c180c', '9c6c40'); R.glow('gem', (1, .35, .1), .7)
    R.swell({'chest': 1, 'spine': .7}, (0, -.05, .95), (1.1, 1.12, 1.05))
    R.ring('gold', (0, -.3, 1.56), (0, -.29, 1.65), .235, .24, {'head': 1}, 12); R.sac('gem', R.on('head', (0, -.54, 1.66)), .05, 1)
    for i in range(7): a = (i - 3) * .55; R.spike('gold', R.on('head', (math.sin(a) * .23, -.29 - math.cos(a) * .23, 1.7)), .24 - .025 * abs(i - 3), .055, (math.sin(a) * .3, -math.cos(a) * .3, 1), 1, sides=4)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .7, 'chest': .3}
        R.horn('horn', R.on('head', (s * .2, -.3, 1.6)), [(0, 0, 0), (s * .2, 0, .04), (s * .36, -.08, .2), (s * .34, -.2, .42)], .075, 8, 8)
        for i, (x, z, r) in enumerate(((.33, 1.33, .29), (.49, 1.24, .23))): R.K.ball(R.part('iron'), R.swatches['iron'], (s * x, -.12, z), (r, r * 1.1, r * .62), u, rings=5, sides=10)
        for i in range(4): R.spike('horn', R.on(f'upperarm.{b}', (s * (.2 + .13 * i), -.12, 1.5 - .055 * i)), .36 - .04 * i, .065, (s * (.1 + .3 * i), 0, 1), 1)
        for i in range(5): R.feather('fur', R.on('chest', (s * (.1 + .07 * i), .12, 1.4)), (s * .3, .5, .2), .3, .1, (1, 0, 0), (0, .1, -.3), t=.04)
    for i in range(5):   # (a belt of skulls)
        a = (i - 2) * .42; c = V(math.sin(a) * .5, -.06 - math.cos(a) * .47, .53 + .02 * abs(i - 2)); w = {'hips': 1}; f = V(math.sin(a), -math.cos(a), 0); x = f.cross(V(0, 0, 1)); R.K.ball(R.part('bone'), R.swatches['bone'], tuple(c), (.09, .085, .1), w, rings=5, sides=8)
        for s in BOTH: R.sac('hole', R.on('hips', tuple(c + f * .075 + x * s * .035)), .026, 1)
    h = R.ends('Maul')[0]; o = next(o for o in R.mob if 'Maul' in o.name); c = h.p - h.n * .16; R.K.ball(R.part('iron'), R.swatches['iron'], tuple(c), .27, h.w, rings=4, sides=6)
    for i in range(10): a = i * .7; d = V(math.cos(a), math.sin(a), math.cos(a * 2.1)).normalized(); R.spike('horn', R.Hit(c + d * .22, d, h.w), .2, .055, sides=4)


@form('worg/worg.glb')
def rareworg():
    """The packlord: blood-rust fur, a black spined mane, bone plates bound on his back, an iron collar and its broken chain."""
    R.coat((dict(hue=(280, 340), sat=(0, .35), val=(0, .7)), ['140404', '581410', 'a43c24', 'e08850'], 1.35)); R.lamp('glow', (1, .85, .2))
    R.swatch('mane', '080606', '50282c'); R.swatch('bone', '6c5438', 'fff4dc', bands=3); R.swatch('iron', '1c2028', '98a4b4', rim='d0d8e0'); R.swatch('strap', '1c0c08', '6c3c24'); R.swatch('fang', '80684c', 'ffffff')
    R.swell({'Torso3': 1, 'Torso2': .6, 'Neck1': 1, 'Neck2': .7}, (0, -1.1, 1.6), (1.22, 1.05, 1.12)); R.swell({'Head': 1}, (0, -1.9, 1.8), 1.1)
    for i, y in enumerate(np.linspace(-1.85, .55, 17)):
        L = .7 * (1 - abs(i - 6) / 15)
        for x in ((0, .2, -.2) if i % 2 else (.1, -.1, .3, -.3)): R.spike('mane', R.top(x, y), L * (1 - abs(x) * .8), .07, (x * 1.8, .8, 1), .8, sides=4)
    for i, y in enumerate((-.9, -.5, -.1)):   # (plates of rib and shoulder blade, strapped)
        for s in BOTH:
            h = R.round_((0, y, 1.7), (s, 0, .75)); R.board('bone', h, (s * .55, .15, -.8), (0, 1, 0), .62 - .08 * i, .19, .07, (.7, 1, 1, .8, .3))
            if h: R.spike('bone', R.Hit(h.p + h.n * .05, h.n, h.w), .42 - .06 * i, .08, (s, .3, .6), .6)
    w = {'Neck2': .5, 'Neck1': .5}; R.ring('iron', (0, -1.62, 1.86), (0, -1.46, 1.8), .5, .54, w, 14)
    for i in range(9): a = i * 6.28 / 9; R.spike('iron', R.on('Neck2', (math.sin(a) * .5, -1.54, 1.83 + math.cos(a) * .5)), .28, .06, (math.sin(a), -.1, math.cos(a)), 1, sides=4)
    R.chain('iron', (.1, -1.62, 1.32), w, 7, .075)
    for s in BOTH: R.spike('fang', R.on('Head', (s * .1, -2.62, 1.72)), .34, .045, (0, -.1, -1), 1, curl=(0, .15, 0))


@form('felhound/felhound.glb')
def rarefelhound():
    """An old hunter of mages: night blue, fel crystal grown through his back, four feelers for two, a second row of horns."""
    R.coat((dict(hue=(0, 45), sat=(.5, 1)), ['0c1030', '28347c', '5870c8', 'a0b8ff'], 1.05), (dict(hue=(300, 360), sat=(.5, 1)), ['0c5c10', '3cd030', 'c0ff80'], 1.2))
    R.glow('fel', (.35, 1, .12), .7); R.swatch('gem', '0c7010', 'c4ff90'); R.swatch('horn', '141018', 'b0b8c8', bands=4); R.swatch('feel', '141838', 'b0f090', bands=6)
    R.swell({'Torso3': 1, 'Torso2': .6, 'Neck1': .8}, (0, -1.0, 1.5), (1.18, 1.05, 1.1))
    for s in BOTH:   # (the second pair of feelers, further out and back)
        h = R.top(s * .3, -.55); P = [(0, 0, -.05), (s * .3, .1, .55), (s * .85, -.1, .95), (s * 1.25, -.6, .8)]; R.horn('feel', h, P, .12, 8, 12)
        if h:
            for a in (-.8, 0, .8): R.spike('fel', R.Hit(h.p + V(*P[-1]) + V(0, .06, .01), h.n, h.w), .34, .075, (s * (.5 + .3 * math.cos(a)), -.6, math.sin(a)), 1)
        for i, y in enumerate((-1.25, -.85, .15, .55)): R.cluster('fel' if i % 2 else 'gem', R.top(s * .2, y), .75 - .12 * abs(i - 1.5), .1, 3, .5, i, (s * .7, .5, 1), .75)
        for i in range(3): R.sac('fel', R.side(s, -.8 + .42 * i, 1.55), .09, .3)
        for i in range(2): R.horn('horn', R.on('Head', (s * (.42 - .05 * i), -1.95 - .3 * i, 2.1 - .08 * i)), [(0, 0, -.06), (s * .3, -.05, .25), (s * .45, -.4, .42)], .11 - .02 * i, 7, 7)
        for i in range(4): R.spike('horn', R.side(s, -1.2 + .1 * i, 1.0 + .15 * i), .3, .06, (s, .5, .3), .7)


@form('silithid/silithid.glb')
def raresilithid():
    """Clutchmother Zavas: hornet yellow and black, a back of tall blades, a brood of glowing eggs behind."""
    R.coat((dict(hue=(200, 250), sat=(.2, 1)), ['080806', '1c1a14', '443c28'], 1.2), (dict(hue=(0, 14), sat=(.2, 1)), ['0c0a06', '2c2414', '5c4c24'], 1.4), (dict(hue=(14, 60), sat=(.4, 1)), ['4c3000', 'a07000', 'd89c08', 'ffcc30'], .95))
    R.lamp('glow', (.4, 1, .25)); R.glow('egg', (.55, 1, .3), .55); R.swatch('blade', '14100a', 'd8c448', bands=0); R.swatch('silk', '9c8c5c', 'fff8d0'); R.swatch('wing', '3c7c5c', 'd0fff0')
    R.swell({'Abdomen': 1}, (0, .5, .9), (1.2, 1.2, 1.22)); R.swell({'Head': 1}, (0, -1.0, .8), 1.12)
    for i, y in enumerate(np.linspace(-.6, 1.5, 8)): R.board('blade', R.top(0, y), (0, .45, 1), (0, 1, -.45), .95 - .1 * abs(i - 3), .15, .06, (1, .95, .8, .5, .05))
    for s in BOTH:
        for i, y in enumerate((-.4, .1, .6, 1.1)): R.spike('blade', R.round_((0, y, .9), (s, 0, .8)), .6 - .07 * i, .1, (s * .9, .5, .7), .7, sides=4, squash=(1, .5))
        for i in range(2): R.board('wing', R.top(s * .22, .0 + .2 * i), (s * (.55 + .2 * i), 1, .5 - .2 * i), (1, -.5 * s, 0), 1.5 - .3 * i, .28, .02, (.4, .8, 1, .9, .4))
        R.horn('blade', R.on('Head', (s * .3, -1.4, .75)), [(0, 0, 0), (s * .35, -.35, .02), (s * .3, -.8, -.05), (s * .02, -1.05, -.08)], .13, 7, 8)
    g = np.random.default_rng(2)
    for i in range(16): a = i * 2.4; el = -.2 + .055 * i; R.sac('egg' if i % 4 else 'silk', R.round_((0, 1.0, .95), (math.cos(a) * math.cos(el), .75 + .3 * math.sin(a), math.sin(el))), g.uniform(.13, .22), .3)


@form('treant/treant.glb')
def raretreant():
    """An Ancient Protector: in full blossom, brow to foot, silver bark, amber eyes, a beard of ivy."""
    R.coat((dict(hue=(20, 70), sat=(.2, 1)), ['1c1c24', '4c4c58', '84848c', 'bcbcc0'], 1.0)); R.lamp('glow', (1, .7, .15))
    R.swatch('leaf', '8c1c50', 'ff8cc0'); R.swatch('leaf2', 'b04878', 'ffd0e4'); R.swatch('leaf3', '6c1040', 'f05c9c'); R.glow('bloom', (1, .85, .45), .5); R.swatch('ivy', '143c20', '7cd06c')
    g = np.random.default_rng(12); L3 = ('leaf', 'leaf2', 'leaf3')
    for i in range(130):   # (a coat of leaves on the crown, shoulders, back)
        a = g.uniform(0, 6.28); el = g.uniform(-.1, 1.4); c = (0, .05, 1.3) if i % 3 else (0, 0, .75); d = (math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)); h = R.round_(c, d, 6)
        if not h or (h.p.y < -.12 and abs(h.p.x) < .26 and 1.0 < h.p.z < 1.75): continue   # (his face kept clear)
        R.feather(L3[i % 3], h, (d[0], d[1], g.uniform(-.5, .3)), g.uniform(.24, .38), .12, (-d[1], d[0], g.uniform(-.4, .4)), t=.03)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(12): x = .3 + .09 * i; bone = f'upperarm.{b}' if x < .7 else f'lowerarm.{b}' if x < 1.12 else f'hand.{b}'; R.feather(L3[i % 3], R.on(bone, (s * x, -.05 + .1 * (i % 2), 1.2)), (s * .3, .3 * (-1) ** i, .4 - .7 * (i % 2)), .34, .12, (0, 1, .3), t=.03)
        for i in range(8): bone = R.side(s, -.15 + .07 * i, .4); R.feather(L3[i % 3], bone, (s * .7, .2, -.6), .3, .11, (0, 1, 0), t=.03)
    for x, y, z in ((.3, .1, 2.0), (-.38, 0, 1.95), (.05, .15, 2.2), (.55, .05, 1.8), (-.6, .1, 1.85), (0, -.1, 2.05)):   # (clumps in the boughs)
        for k in range(9): a = k * 2.4; d = V(math.cos(a), math.sin(a), .8 - k * .18).normalized(); R.feather(L3[k % 3], R.on('head', tuple(V(x, y, z) + d * .05)), tuple(d), .3, .13, (-d.y, d.x, .2), t=.03)
        R.sac('bloom', R.on('head', (x, y - .1, z + .16)), .035, 1)
    for i in range(9): x = (i - 4) * .05; R.feather('ivy', R.on('head', (x, -.36 + abs(x) * .6, 1.18)), (x * 1.2, -.15, -1), .6 - abs(x) * 1.6, .06, (1, 0, 0), t=.03)
    for i in range(10): h = R.round_((0, 0, .9), (math.cos(i * 2.4), math.sin(i * 2.4), .3)); R.sac('bloom', h, .028, 0)


@form('goblin/goblin.glb')
def raregoblin():
    """Supervisor Fizsprocket: goggles alight, a boiler and two rockets on his back, a lantern, a wrench as long as he is."""
    R.coat((dict(hue=(66, 110), sat=(.4, 1)), ['3c2c04', '9c8c14', 'dcd038', 'fff890'], 1.1), (dict(hue=(30, 60), sat=(.55, 1), val=(.6, 1)), ['5c1008', 'c03018', 'ff7848'], 1.0), (dict(hue=(10, 30), sat=(.4, 1)), ['14181c', '38444c', '70808c'], 1.3))
    R.glow('lens', (.3, .95, 1), .9); R.swatch('brass', '5c3408', 'f8cc60', rim='fff0b0'); R.swatch('steel', '24282e', 'a8b4c0', rim='e0e8f0', bands=3); R.swatch('red', '5c0c08', 'f05030', bands=2); R.swatch('rubber', '0c0c10', '4c4c58'); R.glow('fire', (1, .5, .1), .9)
    w = {'chest': .8, 'spine': .2}
    R.K.tube(R.part('rubber'), R.swatches['rubber'], [V(math.sin(a) * .215, -.33 - math.cos(a) * .27, 1.47) for a in np.linspace(-3.0, 3.0, 14)], [.03] * 14, {'head': 1}, sides=5)
    for s in BOTH:
        c = V(s * .095, -.575, 1.47); R.ring('brass', tuple(c), tuple(c + V(s * .02, -.1, 0)), .09, .085, {'head': 1}, 10); R.sac('lens', R.on('head', tuple(c + V(s * .02, -.09, 0))), .07, 1, .6)
        p = V(s * .27, .3, .72); d = V(s * .06, .05, 1).normalized(); R.K.tube(R.part('red'), R.swatches['red'], [p, p + d * .75], [.12, .12], w, sides=9); R.B.horn(R.part('steel'), R.swatches['steel'], [p + d * .74, p + d * .9, p + d * 1.06], .125, w, sides=9, squash=(1, 1)); R.spike('fire', R.Hit(p - d * .02, -d, w), .3, .09, tuple(-d), 1, sides=6)
        for k in range(3): a = k * 2.09; q = V(math.cos(a), math.sin(a), 0); R.board('brass', R.Hit(p + d * .22 + q * .1, d, w), tuple(q * .6 - V(0, 0, 1)), tuple(q), .3, .09, .03, (.4, .9, 1, 1, .7))
        R.K.tube(R.part('brass'), R.swatches['brass'], [V(s * .12, .3, 1.3), V(s * .2, .34, 1.5), V(s * .16, .36, 1.62)], [.035, .035, .05], w, sides=6)
        b = 'l' if s > 0 else 'r'; R.ring('steel', (s * .6, -.17, 1.075), (s * .76, -.17, 1.075), .115, .125, {f'lowerarm.{b}': 1}, 10)
    R.K.tube(R.part('brass'), R.swatches['brass'], [V(0, .27, .7), V(0, .3, 1.32)], [.18, .18], w, sides=12); R.sac('steel', R.Hit(V(0, .3, 1.32), V(0, 0, 1), w), .18, .4); R.sac('lens', R.Hit(V(0, .46, 1.02), V(0, 1, 0), w), .08, .3)
    h = R.on('hand.l', (1.04, -.17, .9)); R.chain('brass', tuple(h.p), h.w, 2, .035); c = h.p - V(0, 0, .28); R.ring('brass', tuple(c + V(0, 0, .1)), tuple(c + V(0, 0, .14)), .1, .06, h.w, 8); R.sac('fire', R.Hit(c, V(0, 0, 1), h.w), .085, 1); R.ring('brass', tuple(c - V(0, 0, .13)), tuple(c - V(0, 0, .09)), .1, .1, h.w, 8)
    h = R.ends('Pick')[0]; x = h.n.cross(V(0, 0, 1)).normalized()
    for s in BOTH: R.horn('steel', R.Hit(h.p - h.n * .05, h.n, h.w), [(0, 0, 0), tuple(x * s * .16 + h.n * .08), tuple(x * s * .16 + h.n * .3), tuple(x * s * .05 + h.n * .42)], .06, 6, 7)


@form('centaur/centaur.glb')
def rarecentaur():
    """A khan of khans: a pale horse and dark rider, horned helm, gold barding, two war banners streaming at his back."""
    R.coat((dict(hue=(240, 345), sat=(0, 1), val=(0, .62)), ['6c6058', 'b8a898', 'ece0d0', 'ffffff'], 1.9), only=('Barrel', 'Leg', 'Tail')); R.coat((dict(hue=(12, 40), sat=(.3, .75)), ['24100c', '5c2c1c', '945438', 'c88860'], 1.0), (dict(hue=(0, 12), sat=(.5, 1)), ['08202c', '10586c', '30a8b4', '9cf0e8'], 1.2))
    R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('horn', '241810', 'f4e4c4', bands=5); R.swatch('flag', '083848', '34c4c8', bands=0); R.swatch('mark', '6c3c08', 'ffe070'); R.swatch('wood', '2c1808', '8c5c34', bands=5); R.swatch('hair', '0c0808', '4c3830'); R.swatch('steel', '2c343c', 'd0e0ec', rim='ffffff')
    R.ring('gold', (0, -.07, 2.56), (0, -.07, 2.7), .385, .36, {'head': 1}, 14); R.K.ball(R.part('steel'), R.swatches['steel'], (0, -.06, 2.68), (.35, .36, .2), {'head': 1}, rings=5, sides=12); R.board('gold', R.on('head', (0, -.45, 2.64)), (0, -.03, -1), (1, 0, 0), .3, .045, .04, (1, 1, .9, .7, .4)); R.spike('gold', R.on('head', (0, -.06, 2.86)), .26, .07, (0, 0, 1), 1, sides=6)
    for i in range(7): x = (i - 3) * .04; R.feather('hair', R.on('head', (x, .1, 2.86)), (x * 3, 1, .15), .75, .07, (1, 0, 0), (0, 0, -.5), t=.03)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .8, 'chest': .2}
        R.horn('horn', R.on('head', (s * .32, -.07, 2.66)), [(0, 0, 0), (s * .26, 0, .02), (s * .46, -.06, .2), (s * .42, -.16, .5)], .085, 8, 9)
        for i in range(3): R.spike('gold', R.on(f'upperarm.{b}', (s * (.3 + .12 * i), 0, 2.28 - .06 * i)), .3 - .03 * i, .055, (s * (.2 + .3 * i), 0, 1), 1)
        for i in range(4):   # (barding: scales of gilt down his flanks)
            for k in range(2): h = R.side(s, .05 + .32 * i, 1.25 - .2 * k); R.board('gold' if (i + k) % 2 else 'flag', h, (s * .25, 0, -1), (0, 1, 0), .3, .16, .03, (1, 1, 1, .8, .3))
        w = {'barrel': 1}; p = V(s * .2, .75, 1.3); d = V(s * .16, .28, 1).normalized(); R.K.tube(R.part('wood'), R.swatches['wood'], [p, p + d * 1.1, p + d * 2.0], [.035, .032, .028], w, sides=6); R.spike('gold', R.Hit(p + d * 1.98, d, w), .24, .055, tuple(d), 1, sides=4)
        for k in range(3): R.board('mark' if k == 1 else 'flag', R.Hit(p + d * (1.86 - .16 * k), d, w), (s * .3, 1, -.35 - .05 * k), tuple(d), 1.0 - .12 * k, .085, .02, (1, 1, .95, .8, .15))
    h = R.ends('Axe')[0]; h.w = {'handslot.r': 1}; c = V(-.86, -.85, 1.93)   # (the axe's second blade, and a spike)
    R.board('steel', R.Hit(c, V(1, 0, 0), h.w), (1, 0, .05), (0, 1, 0), .5, .26, .05, (.4, .6, .95, 1.25, 1.1)); R.spike('gold', R.Hit(c + V(-.05, -.25, 0), V(0, -1, 0), h.w), .5, .07, (0, -1, 0), 1, sides=4)


@form('gnoll/gnoll.glb')
def raregnoll():
    """An alpha (Redridge, Woodpaw): ash grey under black iron, a blood-red mane, a jawbone on each shoulder."""
    R.coat((dict(hue=(270, 330), sat=(0, 1), val=(0, .35)), ['3c0408', '980c14', 'e43424'], 2.0), (dict(hue=(10, 34), sat=(.3, 1), val=(.3, 1)), ['14181c', '363d45', '626a72', '989ea2'], .95), (dict(hue=(34, 60), sat=(.45, 1)), ['26282c', '54585e', '868a90'], .95), only=('Arm', 'Body', 'Ears', 'Head', 'Hump', 'Leg', 'Mane', 'Neck', 'Tail'))
    R.swatch('mane', '3c0408', 'f04830'); R.swatch('iron', '101216', '6c7480', rim='a8b4c0'); R.swatch('bone', '80684c', 'fff8e8'); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0')
    R.swell({'chest': 1, 'upperarm.l': .7, 'upperarm.r': .7}, (0, -.25, 1.05), (1.22, 1.15, 1.12))
    for i, y in enumerate(np.linspace(-.68, .2, 12)):
        for x in ((0,) if i % 2 else (.07, -.07)): R.spike('mane', R.top(x, y), .42 - .012 * abs(i - 4) * 2, .06, (x * 3, .5, 1), .8, sides=4)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .7, 'chest': .3}
        for i, (x, z, r) in enumerate(((.28, 1.12, .22), (.4, 1.06, .18))): R.K.ball(R.part('iron'), R.swatches['iron'], (s * x, -.34, z), (r, r * 1.1, r * .65), u, rings=5, sides=9)
        for i in range(5): a = (i - 2) * .5; R.spike('bone', R.on(f'upperarm.{b}', (s * (.32 + .13 * math.cos(a)), -.34 + .2 * math.sin(a), 1.18)), .26, .045, (s * .8, math.sin(a) * .5, .7), 1)
        R.ring('iron', (s * .5, -.31, .98), (s * .72, -.31, .98), .13, .15, {f'lowerarm.{b}': 1}, 9)
        for i in range(3): a = i * 2.1; R.spike('bone', R.on(f'lowerarm.{b}', (s * .62, -.31 + .13 * math.sin(a), .98 + .13 * math.cos(a))), .17, .035, (0, math.sin(a), math.cos(a)), 1)
        R.K.tube(R.part('gold'), R.swatches['gold'], [V(s * .33 + .045 * math.cos(a) * s, -.42, 1.27 + .045 * math.sin(a)) for a in np.linspace(0, 6.28, 9)], [.012] * 9, {'head': 1}, sides=4)
    for i in range(7): x = (i - 3) * .06; R.spike('bone', R.round_((0, -.3, 1.0), (x * 5, -1, -.1)), .13, .03, (x * 2, -.3, -1), .9)


@form('quilboar/quilboar.glb')
def rarequilboar():
    """A battleguard (Razorfen, Razormane): soot-black hide, gilded thornwork plate, a tattered standard over his quills."""
    R.coat((dict(hue=(280, 350), sat=(.08, .8)), ['141014', '3c3034', '6c5854', 'a08c80'], 1.05), (dict(hue=(10, 30), sat=(.3, .55), val=(.5, 1)), ['221614', '48302a', '6c4c42', '947464'], .9), (dict(hue=(10, 30), sat=(.55, 1)), ['380808', '8c1c14', 'd84c28', 'ffa060'], 1.2), only=('Arm', 'Body', 'Bulk', 'Ears', 'Face', 'Head', 'Quills'))
    R.swatch('gold', '5c3408', 'f0bc48', rim='fff0b0'); R.swatch('tusk', '8c7448', 'fffaec', bands=3); R.swatch('flag', '4c0808', 'd83020', bands=0); R.swatch('mark', '6c3c08', 'ffe070'); R.swatch('wood', '2c1808', '8c5c34', bands=5); R.swatch('thorn', '2c1c14', 'a07c50')
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .7, 'chest': .3}
        for i, (x, z, r) in enumerate(((.32, 1.28, .25), (.46, 1.2, .2))): R.K.ball(R.part('gold'), R.swatches['gold'], (s * x, -.17, z), (r, r * 1.1, r * .65), u, rings=5, sides=9)
        for i in range(5): R.horn('tusk', R.on(f'upperarm.{b}', (s * (.24 + .08 * i), -.26 + .05 * i, 1.42 - .05 * i)), [(0, 0, 0), (s * .1, -.02, .13), (s * .1, -.03, .3 - .03 * i)], .05, 6, 5)
        R.horn('tusk', R.on('head', (s * .15, -.76, 1.1)), [(0, 0, 0), (s * .16, -.1, .02), (s * .2, -.14, .22), (s * .1, -.12, .42)], .055, 7, 8)
        R.ring('gold', (s * .52, -.165, 1.07), (s * .72, -.165, 1.07), .15, .15, {f'lowerarm.{b}': 1}, 10)
    R.board('gold', R.round_((0, -.1, 1.12), (0, -1, 0)), (0, -.08, -1), (1, 0, 0), .42, .2, .05, (.9, 1, .9, .65, .2)); R.ring('gold', (0, -.03, .52), (0, -.03, .64), .42, .43, {'hips': .6, 'spine': .4}, 14)
    for i in range(7): a = (i - 3) * .42; R.spike('thorn', R.round_((0, 0, .58), (math.sin(a), -math.cos(a), 0)), .2, .045, (math.sin(a), -math.cos(a), .1), 1)
    w = {'chest': 1}; p = V(0, .3, .85); q = V(0, .42, 2.45); R.K.tube(R.part('wood'), R.swatches['wood'], [p, (p + q) / 2, q], [.045, .04, .035], w, sides=7); R.K.tube(R.part('wood'), R.swatches['wood'], [V(-.42, .4, 2.24), V(.42, .4, 2.24)], [.035, .035], w, sides=6)
    for i in range(5): x = (i - 2) * .155; R.board('mark' if i == 2 else 'flag', R.Hit(V(x, .41, 2.25), V(0, 1, 0), w), (x * .1, .1, -1), (1, 0, 0), .82 - .1 * abs(i - 1), .1, .03, (1, 1, 1, .95, .3))
    for s in BOTH: R.spike('tusk', R.Hit(V(s * .4, .4, 2.24), V(s, 0, 0), w), .24, .05, (s, 0, .5), 1)
    R.spike('tusk', R.Hit(q, V(0, 0, 1), w), .3, .06, (0, 0, 1), 1)


@form('orc/orc.glb')
def rareorc():
    """A warlord (Blackhand Elite, Bloodaxe Warmonger): ash-grey skin, black plate edged in ember, a horned helm, a pelt."""
    R.coat((dict(hue=(60, 120), sat=(.2, 1)), ['24221f', '5c5850', '94908a', 'c4c0b8'], 1.05), (dict(hue=(345, 15), sat=(.5, 1)), ['08080a', '1c1c22', '40404c', '74747f'], .9))
    R.swatch('plate', '0c0c10', '4c4c5c', rim='ff7828'); R.swatch('horn', '2c2018', 'f4e4c4', bands=5); R.swatch('fur', '1c0c08', '8c4c2c'); R.glow('ember', (1, .35, .05), .8); R.swatch('steel', '2c343c', 'd0e0ec', rim='ffffff'); R.swatch('flag', '3c0404', 'c82418', bands=0)
    R.swell({'chest': 1, 'upperarm.l': .6, 'upperarm.r': .6}, (0, -.1, 1.15), (1.12, 1.1, 1.05))
    R.K.ball(R.part('plate'), R.swatches['plate'], (0, -.17, 1.47), (.2, .23, .14), {'head': 1}, rings=6, sides=12); R.ring('plate', (0, -.18, 1.38), (0, -.18, 1.47), .205, .2, {'head': 1}, 12); R.board('plate', R.Hit(V(0, -.39, 1.45), V(0, -1, 0), {'head': 1}), (0, -.05, -1), (1, 0, 0), .15, .03, .03, (1, 1, .9, .7, .4))
    for i in range(5): R.spike('plate', R.Hit(V(0, -.33 + .09 * i, 1.58 + .02 * (2 - abs(i - 2))), V(0, 0, 1), {'head': 1}), .22, .045, (0, .3, 1), 1, sides=4)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .7, 'chest': .3}
        R.horn('horn', R.Hit(V(s * .17, -.18, 1.47), V(s, 0, 0), {'head': 1}), [(0, 0, 0), (s * .18, 0, .02), (s * .3, -.05, .16), (s * .26, -.12, .36)], .06, 8, 8)
        for i, (x, z, r) in enumerate(((.33, 1.36, .27), (.47, 1.26, .23), (.56, 1.15, .18))): R.K.ball(R.part('plate'), R.swatches['plate'], (s * x, -.15, z), (r, r * 1.1, r * .55), u, rings=5, sides=10)
        for i in range(3): R.spike('horn', R.on(f'upperarm.{b}', (s * (.26 + .13 * i), -.15, 1.5 - .06 * i)), .36 - .05 * i, .06, (s * (.15 + .3 * i), 0, 1), 1)
        R.sac('ember', R.on(f'upperarm.{b}', (s * .38, -.42, 1.33)), .05, 1); R.ring('plate', (s * .5, -.13, 1.07), (s * .72, -.13, 1.07), .175, .195, {f'lowerarm.{b}': 1}, 10)
    for i in range(16): a = (i - 7.5) * .2; h = R.round_((0, 0, 1.05), (math.sin(a), math.cos(a), .75 - .3 * (i % 2))); R.feather('fur', h, (math.sin(a) * .6, .5, -.8), .5 - .1 * (i % 2), .12, (1, 0, 0), t=.05)
    for i in range(3): x = (i - 1) * .17; R.board('flag', R.back(x, 1.0), (x * .4, .22, -1), (1, 0, 0), .78 - .08 * abs(i - 1), .1, .03, (1, 1, 1, .9, .25))
    R.board('plate', R.round_((0, -.05, 1.12), (0, -1, 0)), (0, -.05, -1), (1, 0, 0), .36, .2, .05, (.9, 1, .95, .7, .3)); R.sac('ember', R.round_((0, -.05, 1.02), (0, -1, 0)), .075, .1)
    c = V(-.87, -.68, .72); w = {'handslot.r': 1}
    for d in (V(0, .55, .83), V(0, -.55, -.83)): R.board('steel', R.Hit(c, d, w), tuple(d), (0, -.83, .55), .4, .2, .05, (.5, .7, .95, 1.25, 1.15))
    R.spike('ember', R.Hit(c + V(0, -.16, -.1), V(0, -.83, -.55), w), .3, .05, (0, -.83, -.55), 1, sides=4)


@form('troll/troll.glb')
def raretroll():
    """A berserker (Gurubashi): plum-dark, painted in white bone, a tall white crest, a tiki mask and totem feathers behind."""
    R.coat((dict(hue=(165, 230), sat=(.2, 1)), ['1c0c24', '4c2c5c', '805490', 'b08cc0'], 1.0), (dict(hue=(340, 15), sat=(.75, 1), val=(.3, 1)), ['7c7480', 'd0c8d0', 'ffffff'], 1.5), only=('Arm', 'Body', 'Ears', 'Face', 'Hand', 'Head', 'Leg', 'Mohawk'))
    R.swatch('white', '6c6070', 'ffffff', bands=0); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('tusk', '8c7448', 'fffaec', bands=3); R.swatch('wood', '3c1808', 'c87838', bands=4); R.swatch('plume', '0c4c34', '4ce8a0', bands=1); R.swatch('plume2', '8c1c04', 'ff8c2c', bands=1); R.glow('eye', (.3, 1, .5), .8)
    R.swell({'chest': 1, 'upperarm.l': .9, 'upperarm.r': .9, 'lowerarm.l': .6, 'lowerarm.r': .6}, (0, -.2, 1.08), (1.3, 1.2, 1.12)); 
    for b, x in (('l', 1.1), ('r', -1.1)): R.swell({f'hand.{b}': 1}, (x, -.17, 1.0), 1.2)
    for i, y in enumerate(np.linspace(-.44, .12, 9)): R.feather('white', R.top(0, y), (0, .35 + .1 * i, 1), .62 - .03 * abs(i - 3), .1, (0, 1, 0), t=.05)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': 1}
        R.horn('tusk', R.on('head', (s * .1, -.58, 1.17)), [(0, 0, 0), (s * .15, -.12, -.02), (s * .24, -.2, .16), (s * .17, -.2, .44)], .06, 7, 9)
        R.K.ball(R.part('wood'), R.swatches['wood'], (s * .34, -.24, 1.16), (.2, .2, .13), u, rings=5, sides=8)
        for i in range(4): R.feather(('plume', 'plume2')[i % 2], R.on(f'upperarm.{b}', (s * (.24 + .07 * i), -.24, 1.27)), (s * (.3 + .25 * i), .2, 1), .42, .08, (0, 1, 0), t=.025)
        for x0, x1 in ((.56, .66), (.7, .82)): R.ring('gold', (s * x0, -.2, 1.055), (s * x1, -.2, 1.055), .13, .135, {f'lowerarm.{b}': 1}, 9)
        for i in range(3): R.board('white', R.side(s, -.12 + .1 * i, .95 - .09 * i), (0, -.3, -1), (0, 1, 0), .16, .03, .015, (1, 1, 1, 1, .5))
    w = {'chest': 1}; c = V(0, .3, 1.02)   # (the mask, a long face of painted wood)
    R.board('wood', R.Hit(c + V(0, 0, .42), V(0, 1, 0), w), (0, .05, -1), (1, 0, 0), .92, .27, .11, (.8, 1, .95, .75, .4))
    for s in BOTH: R.sac('eye', R.Hit(c + V(s * .11, .08, .16), V(0, 1, 0), w), .06, .8); R.horn('tusk', R.Hit(c + V(s * .09, .08, -.2), V(0, 1, 0), w), [(0, 0, 0), (s * .1, .08, .02), (s * .14, .1, .2)], .04, 6, 5)
    R.board('gold', R.Hit(c + V(0, .07, .2), V(0, 1, 0), w), (0, .1, -1), (1, 0, 0), .26, .045, .06, (.5, .7, 1, 1.2, 1))
    for i in range(9): a = (i - 4) * .3; R.feather(('plume2', 'plume', 'white')[i % 3], R.Hit(c + V(math.sin(a) * .22, -.02, .38 + .06 * math.cos(a)), V(0, 0, 1), w), (math.sin(a), .25, math.cos(a)), .75 - .06 * abs(i - 4), .085, (math.cos(a), 0, -math.sin(a)), t=.025)


@form('abomination/abomination.glb')
def rareabomination():
    """A giant of the flesh works (Gordo, Knucklerot): drowned blue, iron staples and plates, a furnace in his belly, hooks and cleavers in his back."""
    R.coat((dict(hue=(0, 60), sat=(0, .12), val=(.2, 1)), ['081420', '1a384a', '32586a', '5c8894'], .85), (dict(hue=(255, 345), sat=(0, .4), val=(.2, 1)), ['08121e', '1a364c', '2e5670', '54829a'], .9), (dict(hue=(330, 360), sat=(.5, 1)), ['1c3c04', '5c9c0c', 'b4f030'], 1.2), only=('body', 'arm3', 'head', 'leg', 'guts'))
    R.glow('bile', (.5, 1, .1), .7); R.lamp('glow', (.6, 1, .15)); R.swatch('iron', '14161a', '788490', rim='b8c4cc'); R.swatch('rust', '3c1408', 'b8602c', bands=2); R.swatch('steel', '2c343c', 'd0dce4', rim='ffffff'); R.swatch('wood', '2c1808', '8c5c34', bands=4)
    R.swell({'spine': 1, 'chest': .7, 'hips': .5}, (0, 0, .85), (1.1, 1.12, 1.08))
    for i in range(7): x = (i % 4 - 1.5) * .11; R.sac('bile', R.front(x, .58 + .1 * (i // 4) + .03 * (i % 2)), .075, .6)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'; u = {f'upperarm.{b}': .8, 'chest': .2}
        h = R.round_((s * .42, -.05, 1.1), (s * .7, 0, 1)); R.K.ball(R.part('iron'), R.swatches['iron'], tuple(h.p), (.25, .27, .15), u, rings=5, sides=9)
        for i in range(4): a = i * 1.57 + .5; R.spike('rust', R.Hit(h.p + V(.13 * math.cos(a), .14 * math.sin(a), .08), h.n, u), .34, .055, (s * .5 + .5 * math.cos(a), .5 * math.sin(a), 1), 1, sides=4)
        R.ring('iron', (s * .8, -.1, 1.1), (s * .98, -.1, 1.1), .27, .25, {f'lowerarm.{b}': 1}, 11); R.chain('rust', (s * .9, -.1, .84), {f'lowerarm.{b}': 1}, 5, .06)
        for i in range(4): R.board('iron', R.side(s, -.2 + .12 * i, .62 + .06 * (i % 2)), (0, 0, -1), (0, 1, 0), .17, .025, .04, (1, 1, 1, 1, 1))
    g = np.random.default_rng(5)
    for i, (x, z, k) in enumerate(((-.28, 1.25, 0), (.05, 1.4, 1), (-.02, 1.0, 2), (.3, 1.05, 0), (-.34, .85, 1))):   # (what's been left in him)
        h = R.round_((x, 0, z - .15), (x * .6, 1, .55)); d = V(x * 1.2, .8, .9).normalized()
        if not h: continue
        R.shaft('wood', h, tuple(d), .5, .035); e = R.Hit(h.p + d * .5, d, h.w)
        if k == 0: R.horn('steel', e, [(0, 0, 0), tuple(d * .16), tuple(d * .22 + V(.2, 0, -.05)), (.22, 0, -.2)], .05, 6, 7)
        elif k == 1: R.board('steel', e, tuple(d.cross(V(1, 0, 0))), tuple(d), .34, .17, .04, (1, 1, 1, 1, .8))
        else: R.spike('steel', e, .34, .08, tuple(d), 1, sides=4)
    R.K.tube(R.part('rust'), R.swatches['rust'], [V(-.14, -.38, 1.42), V(-.05, -.5, 1.5), V(.05, -.5, 1.5), V(.14, -.38, 1.42)], [.03] * 4, {'head': 1}, sides=6)
    for i in range(5): R.spike('iron', R.top((i - 2) * .07, -.34), .2 - .02 * abs(i - 2), .035, ((i - 2) * .3, .1, 1), 1, sides=4)


@form('cryptfiend/cryptfiend.glb')
def rarecryptfiend():
    """The Nerubian Overseer: jet and gold, a tall frill of blades about the head, a hoard of silk-bound skulls on its back."""
    R.coat((dict(hue=(225, 330), sat=(.2, 1)), ['080608', '1c1418', '48303c', '8c6074'], .95), (dict(hue=(255, 310), sat=(0, .2), val=(.4, 1)), ['5c3404', 'c08818', 'ffd858', 'fff4b8'], 1.0), (dict(hue=(60, 110), sat=(.2, 1)), ['3c0404', '9c1010', 'f04028'], 1.3))
    R.lamp('glow', (1, .2, .1)); R.swatch('gold', '5c3404', 'ffd850', rim='fff4b0', bands=2); R.swatch('blade', '0c080c', '9c2c34'); R.swatch('silk', '8c8488', 'ffffff', bands=5); R.swatch('bone', '80684c', 'fff8e8'); R.swatch('hole', '140808', '2c1414'); R.glow('ruby', (1, .12, .1), .8)
    for i in range(11): a = (i - 5) * .3; R.spike('gold' if i % 2 else 'blade', R.Hit(V(math.sin(a) * .5, -.75 + .1 * abs(i - 5) * .3, 3.25 + .3 * math.cos(a)), V(math.sin(a), 0, math.cos(a)), {'Body': 1}), 1.15 - .1 * abs(i - 5), .13, (math.sin(a), .35, math.cos(a)), 1, sides=4, squash=(1, .5))
    for s in BOTH:
        for i in range(3): R.spike('gold', R.side(s, -.7 + .12 * i, 2.5 - .3 * i), .7 - .1 * i, .13, (s, -.1, .8), 1, sides=5)
        for i, nm in enumerate(('MidFrontLeg2', 'MidBackLeg2', 'BackLeg2')):
            b = nm + ('.L' if s > 0 else '.R'); m = R.middle(b, 'limbs')
            if m:
                for k in range(3): R.spike('gold', R.on(b, tuple(m + V(s * (.22 * (k - 1)), 0, .1))), .5, .08, (s * .3, 0, 1), 1)
    for x, y, z, r in ((0, 1.2, 2.15, .42), (.55, 1.0, 1.95, .33), (-.55, 1.15, 1.95, .36), (.3, 1.75, 2.05, .36), (-.3, 1.75, 1.95, .32), (0, 2.2, 1.85, .3)):   # (bound skulls)
        w = {'Abdomen': 1}; R.K.ball(R.part('bone'), R.swatches['bone'], (x, y, z + .28), (r, r * .95, r * 1.05), w, rings=6, sides=9); d = V(x * .6, 0, 0) + V(0, .55, .5); d.normalize(); q = d.cross(V(1, 0, .01)).normalized(); t = d.cross(q)
        for k in BOTH: R.sac('hole', R.Hit(V(x, y, z + .28) + d * r * .92 + t * k * r * .4, d, w), r * .26, .8)
        R.ring('silk', (x, y, z + .28 - r * .75), (x, y, z + .28 - r * .3), r * .8, r * 1.06, w, 9)
    R.sac('ruby', R.Hit(V(0, -1.38, 3.62), V(0, -1, .2), {'Body': 1}), .13, .6)


@form('gargoyle/gargoyle.glb')
def raregargoyle():
    """Effritus the statue: weathered white stone, mossed and cracked with cold light, a crown of broken horns, its plinth's chains."""
    R.coat((dict(hue=(180, 260), sat=(.05, 1)), ['24282a', '5c6468', '989e9c', 'd0d2c8'], 1.15), (dict(hue=(280, 340), sat=(.1, 1)), ['3c4448', '7c8488', 'b4b8b4'], 1.2), (dict(sat=(0, .12)), ['20281c', '4c5c3c', '88986c'], 1.0))
    R.lamp('glow', (.3, .85, 1)); R.glow('crack', (.3, .85, 1), .7); R.swatch('moss', '1c3c10', '84b44c'); R.swatch('stone', '4c5456', 'dcdcd0', bands=3); R.swatch('iron', '14161a', '6c7884', rim='a8b4bc')
    R.swell({'chest': 1, 'spine': .6, 'upperarm.l': .7, 'upperarm.r': .7}, (0, -.08, .95), (1.4, 1.35, 1.1)); R.swell({'head': 1}, (0, -.2, 1.18), 1.18)
    for i in range(6): a = (i - 2.5) * .42; R.horn('stone', R.on('head', (math.sin(a) * .11, -.24, 1.4 + .03 * math.cos(a))), [(0, 0, -.03), (math.sin(a) * .12, .04, .12), (math.sin(a) * .26, .14, .28 - .03 * abs(i - 2.5))], .045, 5, 4)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(4): R.spike('stone', R.on(f'upperarm.{b}', (s * (.2 + .07 * i), -.08, 1.12 - .02 * i)), .24, .05, (s * .6, .1, 1), 1, sides=4)
        R.ring('iron', (s * .6, -.13, .93), (s * .74, -.13, .93), .085, .085, {f'lowerarm.{b}': 1}, 8); R.chain('iron', (s * .67, -.13, .85), {f'lowerarm.{b}': 1}, 6, .035)
        for i in range(4): t = (.35 + .25 * i); R.horn('stone', R.on(f'wing2.{"L" if s > 0 else "R"}', (s * (.36 + .1 * i), .36, 1.42 + .14 * i)), [(0, 0, 0), (s * .03, .04, .12), (s * .1, .05, .24)], .035, 5, 4)
    g = np.random.default_rng(3)
    for i in range(34): a = g.uniform(0, 6.28); d = (math.cos(a), math.sin(a) + .3, g.uniform(.1, 1)); R.feather('moss', R.round_((0, 0, .95), d), (d[0], d[1], -.3), g.uniform(.08, .16), .05, (1, 0, .2), t=.03)
    for x, y, z in ((.06, 0, 1.02), (.1, 0, .95), (.05, 0, .88), (.11, 0, .81), (.07, 0, .74)): R.sac('crack', R.front(x, z), .022, .5); R.sac('crack', R.front(-x - .03, z - .04), .018, .5)
    for i in range(7): R.spike('stone', R.top(0, .02 + .025 * i), .2 - .015 * i, .045, (0, .8, 1), 1, sides=4)


@form('shredder/shredder.glb')
def rareshredder():
    """XT:9, a prototype: pale steel and hazard yellow, blue lamps, three smoking stacks, a second saw and a ram of blades."""
    R.coat((dict(hue=(345, 15), sat=(.5, 1)), ['5c3c00', 'd89808', 'ffd838', 'fff0a0'], 1.1), (dict(hue=(12, 60), sat=(.1, 1)), ['141c24', '364652', '5e7280', '98a8b4'], 1.05), only=('Cabin', 'Claw', 'Leg', 'Pod', 'Saw'))
    R.lamp('glow', (.2, .7, 1)); R.swatch('steel', '1c262e', '8c9ca8', rim='c8d4dc', bands=2); R.swatch('haz', '181818', 'ffc818', bands=4); R.glow('blue', (.2, .7, 1), .8); R.glow('fire', (1, .45, .08), .9); R.swatch('blade', '2c343c', 'b4c0c8', rim='e8f0f4')
    w = {'chest': 1}
    for i, x in enumerate((-.24, 0, .24)):
        p = V(x, .34, .95); q = V(x * 1.3, .5, 1.75 + .16 * (1 - abs(i - 1))); R.K.tube(R.part('steel'), R.swatches['steel'], [p, (p + q) / 2, q, q + V(0, 0, .06)], [.085, .08, .08, .11], w, sides=9); R.ring('haz', tuple(p.lerp(q, .55)), tuple(p.lerp(q, .72)), .1, .1, w, 9); R.spike('fire', R.Hit(q + V(0, 0, .03), V(0, 0, 1), w), .26, .075, (0, .15, 1), 1, sides=6)
    for s in BOTH:   # (the ram, and lamps over it)
        R.board('steel', R.Hit(V(0, -.46, .74), V(0, -1, 0), w), (s, .12, 0), (0, .1, 1), .44, .15, .06, (1, 1, 1, .9, .75))
        for i in range(3): R.spike('blade', R.Hit(V(s * (.07 + .15 * i), -.48 + .03 * i, .74), V(0, -1, 0), w), .32 - .03 * i, .06, (s * .15 * i, -1, .05), 1, sides=4)
        for i in range(3): R.horn('steel', R.top(s * (.4 + .1 * i), 0), [(0, 0, 0), (s * .1, 0, .14), (s * .1, -.04, .34)], .06, 7, 5)
        R.sac('blue', R.front(s * .24, 1.2), .06, .7); b = 'l' if s > 0 else 'r'; R.ring('haz', (s * .5, 0, 1.12), (s * .6, 0, 1.12), .16, .16, {f'lowerarm.{b}': 1}, 9)
    h = {'lowerarm.l': .4, 'hand.l': .6}; c = V(.98, 0, 1.36)   # (a second saw, over the claw)
    R.K.tube(R.part('steel'), R.swatches['steel'], [V(.72, 0, 1.2), V(.86, 0, 1.32), c], [.06, .05, .05], h, sides=6); R.ring('blade', tuple(c - V(0, .02, 0)), tuple(c + V(0, .02, 0)), .27, .27, h, 16); R.ring('haz', tuple(c - V(0, .045, 0)), tuple(c + V(0, .045, 0)), .1, .1, h, 9)
    for i in range(12): a = i * 6.28 / 12; d = V(math.cos(a), 0, math.sin(a)); R.spike('blade', R.Hit(c + d * .25, d, h), .13, .05, (math.cos(a + .5), 0, math.sin(a + .5)), 1, sides=4, squash=(1, .4))
    for i in range(8): a = i * .785; R.K.tube(R.part('blade'), R.swatches['blade'], [c, c + V(math.cos(a) * .26, 0, math.sin(a) * .26)], [.05, .06], h, sides=4)


@form('elemental/waterelemental.glb')
def rarewaterelemental():
    """A duke of the deep (Hydraxis): midnight blue, foam-white crests, a crown and shoulders of coral and pearl."""
    R.coat((dict(hue=(150, 230), sat=(.3, 1)), ['04083c', '0c1c84', '2c50d8', '9cc4ff'], .95), (dict(hue=(20, 60), sat=(.3, 1)), ['4c4c64', 'a8a8c8', 'f0f0ff'], 1.0))
    R.swatch('coral', '8c1030', 'ff7c74', bands=1); R.swatch('coral2', 'a04808', 'ffc05c', bands=1); R.swatch('foam', '3c70d8', 'f4ffff'); R.swatch('shell', '7c6c84', 'ffffff', bands=5); R.glow('pearl', (.7, .95, 1), .7)
    R.swell({'chest': 1, 'head': .6}, (0, 0, 1.2), (1.12, 1.15, 1.08))
    for b, x in (('l', .9), ('r', -.9)): R.swell({f'hand.{b}': 1, f'lowerarm.{b}': .6}, (x, 0, 1.08), 1.25)
    for i in range(9): a = (i - 4) * .36; c = R.on('head', (math.sin(a) * .26, -.05, 1.62 + .1 * math.cos(a))); R.horn('coral' if i % 2 == 0 else 'coral2', c, [(0, 0, -.06), (math.sin(a) * .12, 0, .14), (math.sin(a) * .18 + .04, .02, .32), (math.sin(a) * .34, .02, .5 - .04 * abs(i - 4))], .055, 6, 6); R.horn('coral' if i % 2 == 0 else 'coral2', R.on('head', tuple(c.p + V(math.sin(a) * .14, 0, .15))), [(0, 0, 0), (.09 * (-1) ** i, 0, .08), (.12 * (-1) ** i, 0, .2)], .035, 5, 4)
    for s in BOTH:
        b = 'l' if s > 0 else 'r'
        for i in range(6): x = .5 + .1 * (i % 4); R.horn(('coral', 'coral2')[i % 2], R.top(s * x, -.12 + .06 * i), [(0, 0, -.05), (s * .06, 0, .13), (s * (.02 + .12 * (i % 2)), .02, .28), (s * .16, .03, .42 - .03 * i)], .055, 6, 6)
        h = R.top(s * .52, -.14); 
        for i in range(5): a = (i - 2) * .38; R.board('shell', h, (s * .6 * math.cos(a) , -math.cos(a) * .5 , .5 + math.sin(a)), (0, 1, .4), .34, .08, .04, (.3, .7, 1, 1, .6))
        for i in range(5): R.feather('foam', R.on(f'lowerarm.{b}', (s * (.72 + .07 * i), .1, 1.24)), (s * .1, .9, .6), .42, .1, (1, 0, 0), t=.03)
    for i in range(7): a = i * .9; R.sac('pearl', R.round_((0, 0, 1.25), (math.sin(a), -abs(math.cos(a)) - .3, .1 * math.cos(a * 3))), .055, .7)
    for i in range(8): a = i * .785; R.feather('foam', R.Hit(V(math.cos(a) * .26, math.sin(a) * .26, .08), V(math.cos(a), math.sin(a), 0), {'root': 1}), (math.cos(a) * .7, math.sin(a) * .7, .9), .42, .13, (-math.sin(a), math.cos(a), 0), t=.03)


@form('makrura/makrura.glb')
def raremakrura():
    """A clawlord (Kril'mandar, Terrorclaw): plum-black shell, ember horns and feelers, blades round the rim, one great claw."""
    R.coat((dict(hue=(345, 50), sat=(.35, 1)), ['3c0c04', 'b83c08', 'ff8c28', 'ffd080'], 1.0), only=('Rim', 'Feeler', 'Antenna')); R.coat((dict(hue=(345, 40), sat=(.5, 1)), ['0c0414', '34143c', '6c3474', 'b070b0'], 1.05))
    R.swatch('horn', '6c1404', 'ffa03c', bands=3); R.swatch('shell', '14081c', '90509c', bands=2); R.swatch('barn', '6c6c60', 'f4f4e4', bands=2); R.swatch('hole', '1c1c1c', '3c3c38'); R.swatch('weed', '0c3c20', '5cc864'); R.glow('eye', (1, .55, .1), .8)
    R.swell({'hand.r': 1, 'lowerarm.r': .4}, (-.5, -.35, 1.02), 1.7); R.swell({'hand.l': 1}, (.5, -.35, 1.02), 1.15)
    for s in BOTH:
        R.horn('horn', R.on('head', (s * .08, -.22, 1.46)), [(0, 0, -.03), (s * .16, -.02, .16), (s * .24, -.1, .42), (s * .12, -.24, .62)], .06, 8, 9); R.sac('eye', R.on('head', (s * .165, -.345, 1.5)), .045, .8)
        for i in range(6): a = .25 + i * .42; R.spike('shell', R.round_((0, .03, 1.0), (s * math.sin(a + .5), -math.cos(a + .5), .05)), .36 - .03 * abs(i - 2), .075, (s * math.sin(a + .5), -math.cos(a + .5), .45), 1, sides=4)
        for i in range(3): R.horn('horn', R.round_((0, .05, 1.0), (s * (.35 + .12 * i), .1 + .35 * i, 1)), [(0, 0, -.03), (s * .06, .04, .16), (s * .14, .14, .34 - .04 * i)], .06, 6, 5)
    for i in range(6): x = (i - 2.5) * .055; R.K.tube(R.part('horn'), R.swatches['horn'], [V(x, -.38, 1.24), V(x * 1.7, -.48, 1.1), V(x * 2.1, -.5, .9), V(x * 1.8, -.46, .72 + .05 * abs(i - 2.5))], [.03, .032, .026, .006], {'head': 1}, sides=6)
    g = np.random.default_rng(6)
    for i in range(9):
        h = R.round_((0, .05, .95), (g.uniform(-1, 1), g.uniform(.2, 1), g.uniform(.1, .9)))
        if h: R.K.tube(R.part('barn'), R.swatches['barn'], [h.p - h.n * .02, h.p + h.n * .09], [.075, .045], h.w, sides=7); R.sac('hole', R.Hit(h.p + h.n * .085, h.n, h.w), .035, .6)
    for i in range(6): R.feather('weed', R.round_((0, .05, 1.0), (math.sin(i * 1.1), .5, .4)), (math.sin(i * 1.1) * .5, .3, -1), .4, .05, (1, 0, 0), t=.025)
    for i in range(5): R.spike('horn', R.on('hand.r', (-.72 - .02 * i, -.42 - .12 * i, 1.14)), .16, .04, (-.7, 0, .8), 1)


@form('imp/imp.glb')
def rareimp():
    """Pusillin: leaf-green, a crown too big for him, a stolen spellbook on his back and a great brass key."""
    R.coat((dict(sat=(0, .12), val=(.1, 1)), ['0c2c08', '2c7818', '60c030', 'c4f878'], .95), (dict(hue=(10, 30), sat=(.35, 1)), ['2c0834', '6c1c80', 'c050d8'], 1.3), only=('Arm', 'Body', 'Ears', 'Head', 'Leg', 'Neck', 'Tail', 'Kilt'))
    R.lamp('glow', (.75, .25, 1)); R.swatch('gold', '6c3c08', 'ffd860', rim='fff4b0'); R.swatch('book', '3c0c14', 'c03040', rim='ffd070'); R.swatch('page', '9c8454', 'fff8dc', bands=6); R.glow('rune', (.8, .35, 1), .8); R.swatch('wax', 'a88c5c', 'fffaec'); R.glow('flame', (1, .75, .2), 1); R.swatch('strap', '1c0c08', '7c4c30')
    R.ring('gold', (0, -.24, 1.57), (0, -.2, 1.68), .19, .22, {'head': 1}, 12); 
    for i in range(7): a = i * .9; R.spike('gold', R.Hit(V(math.sin(a) * .21, -.2 - math.cos(a) * .21, 1.66), V(0, 0, 1), {'head': 1}), .17, .05, (math.sin(a) * .3, -math.cos(a) * .3, 1), 1, sides=4); R.sac('rune', R.Hit(V(math.sin(a) * .205, -.22 - math.cos(a) * .205, 1.62), V(math.sin(a), -math.cos(a), 0), {'head': 1}), .03, .7)
    w = {'chest': 1}; c = V(0, .22, 1.02)   # (the book, as big as his back)
    for y in (0, .2): R.board('book', R.Hit(c + V(0, y, .32), V(0, 1, 0), w), (0, 0, -1), (1, 0, 0), .72, .3, .05, (1, 1, 1, 1, 1))
    R.board('page', R.Hit(c + V(.02, .1, .28), V(0, 1, 0), w), (0, 0, -1), (1, 0, 0), .64, .26, .15, (1, 1, 1, 1, 1))
    for i in range(5): a = i * 1.257; p = c + V(math.sin(a) * .13, .235, math.cos(a) * .13); q = c + V(math.sin(a + 2.51) * .13, .235, math.cos(a + 2.51) * .13); R.K.tube(R.part('rune'), R.swatches['rune'], [p, q], [.013, .013], w, sides=4)
    for s in BOTH: R.K.tube(R.part('strap'), R.swatches['strap'], [V(s * .17, .2, 1.18), V(s * .2, -.12, 1.27), V(s * .17, -.34, 1.08), V(s * .15, -.26, .85)], [.03] * 4, w, sides=5)
    for i, x in enumerate((-.2, .02, .22)):   # (candles on the book)
        p = c + V(x, .1, .32); L = .14 + .06 * (i % 2); R.K.tube(R.part('wax'), R.swatches['wax'], [p, p + V(0, 0, L)], [.045, .04], w, sides=7); R.spike('flame', R.Hit(p + V(0, 0, L), V(0, 0, 1), w), .13, .035, (0, 0, 1), 1)
    k = V(-1.05, -.18, 1.04); w = {'hand.r': 1}; R.K.tube(R.part('gold'), R.swatches['gold'], [k + V(0, .15, 0), k - V(0, .75, 0)], [.035, .035], w, sides=7)   # (the key)
    for i in range(3): a = i * 2.09 + .5; d = V(0, math.cos(a), math.sin(a)); o = k + V(0, .28, 0) + d * .1; R.K.tube(R.part('gold'), R.swatches['gold'], [o + V(0, math.cos(t) * .085, math.sin(t) * .085) for t in np.linspace(0, 6.28, 9)], [.025] * 9, w, sides=5)
    for y, L in ((-.72, .26), (-.58, .18)): R.board('gold', R.Hit(k + V(0, y, 0), V(0, 0, -1), w), (0, 0, -1), (0, 1, 0), L, .045, .04, (1, 1, 1, 1, 1))


@form('moonkin/moonkin.glb')
def raremoonkin():
    """Lunaclaw: white and midnight blue, a stag's rack of silver, the moon hung between, runestones alight."""
    R.coat((dict(hue=(12, 34), sat=(.7, 1), val=(.55, 1)), ['8c98b0', 'd4dcec', 'ffffff'], 1.0), (dict(hue=(8, 40), sat=(.3, 1)), ['0c1438', '24388c', '5478d0', 'b4d0ff'], 1.25), (dict(hue=(10, 40), sat=(0, .3), val=(0, .5)), ['0c1438', '24388c', '5478d0'], 1.2), only=('Body', 'Beard', 'Head', 'Wings'))
    R.lamp('glow', (.5, .85, 1)); R.swatch('silver', '3c4868', 'f0f8ff', rim='ffffff', bands=5); R.glow('moon', (.75, .92, 1), .85); R.swatch('blue', '101c50', '7ca4f0', bands=1); R.swatch('snow', '7c8cb0', 'ffffff', bands=1); R.swatch('stone', '2c3c50', 'a4c4d8'); R.glow('rune', (.4, .85, 1), .8)
    for s in BOTH:
        r = R.on('head', (s * .13, -.24, 1.5)); P = [V(0, 0, -.04), V(s * .24, .06, .24), V(s * .5, .04, .5), V(s * .52, -.06, .86), V(s * .36, -.12, 1.12)]; R.horn('silver', r, [tuple(p) for p in P], .065, 8, 12)
        for k, (i, d) in enumerate(((1, V(s * .34, -.1, .1)), (1, V(-s * .02, -.05, .36)), (2, V(s * .36, 0, .2)), (3, V(s * .3, 0, .26)), (2, V(-s * .08, -.12, .32)))): R.horn('silver', R.on('head', tuple(r.p + P[i])), [(0, 0, 0), tuple(d * .55), tuple(d + V(0, 0, .08))], .042, 6, 5)
        b = 'l' if s > 0 else 'r'
        for i in range(9): t = i / 8; bone = ('upperarm', 'lowerarm', 'hand')[min(2, int(t * 3))] + '.' + b; R.feather('snow' if i % 2 else 'blue', R.on(bone, (s * (.3 + .75 * t), .04, 1.12)), (s * (.2 + .35 * t), .55, -.9), .6 + .12 * t, .1, (1, 0, 0), t=.03)
        for i in range(5): R.feather('blue' if i % 2 else 'snow', R.top(s * (.12 + .08 * i), .02), (s * (.5 + .2 * i), .5, .9 - .15 * i), .36, .1, (0, 1, 0), t=.03)
    c = V(0, -.2, 2.2); w = {'head': 1}   # (the moon)
    A = np.linspace(.62, 5.66, 15); R.K.tube(R.part('moon'), R.swatches['moon'], [c + V(math.sin(a) * .24, 0, math.cos(a) * .24) for a in A], [.012 + .075 * math.sin((i / 14) * math.pi) for i in range(15)], w, sides=7)
    for s in BOTH: R.chain('silver', (s * .22, -.2, 2.14), w, 3, .03, (s, .1, .1))
    for i in range(7): a = (i - 3) * .36; h = R.round_((0, -.05, 1.02), (math.sin(a), -math.cos(a), .1 - .25 * math.cos(a))); R.sac('stone', h, .085, .3, .7); R.sac('rune', R.Hit(h.p + h.n * .05, h.n, h.w) if h else None, .045, .5)


if __name__ == '__main__':
    src, out, want = sys.argv[1], sys.argv[2], sys.argv[3:] or list(FORMS)
    for n in want:
        f, build = FORMS[n]; R.open_mob(f'{src}/{f}', n); build(); R.done(out)
