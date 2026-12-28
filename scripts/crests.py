"""Paints each faction's crest (src/engine/reputation.ts) into public/crests/<id>.webp: its emblem in raised metal, bone, stone or
glowing crystal, sewn on a hanging banner of its WoW tabard's colours. The emblems are put together from game-icons.net's glyphs
(CC BY 3.0: credited in the game's Credits, `CREST_AUTHORS` in src/ui/reputation.ts) and a few shapes of our own.
What each shows in WoW: docs/reputations.md. Needs numpy, scipy, Pillow and resvg-py.
  python3 scripts/crests.py <clone of github.com/game-icons/icons> [name ...]      (OUT=<dir> to look first)"""
import io, math, os, re, sys
import numpy as np
import resvg_py
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons'))
from kit import fbm, noise, ramp, rgb, smooth

W, H, UP = 200, 230, 2  # the picture's size, and how many times bigger it's painted
w, h = W * UP, H * UP
PX, PY = np.meshgrid((np.arange(w) + .5) / w * 200, (np.arange(h) + .5) / h * 230)  # (in the picture's own units, y down)
PX, PY = PX.astype(np.float32), PY.astype(np.float32)

# Shapes of our own, on the glyphs' 512 square.
OWN = {
  'disc': 'M256 16a240 240 0 1 0 .1 0z',
  'ring': 'M256 16a240 240 0 1 0 .1 0zM256 76a180 180 0 1 1-.1 0z',
  'thin': 'M256 16a240 240 0 1 0 .1 0zM256 50a206 206 0 1 1-.1 0z',
  'crescent': 'M40 250C70 90 190 30 256 30s186 60 216 220C410 140 330 104 256 104S102 140 40 250z',  # (over a tree, points down)
  'sickle': 'M330 20C190 30 70 130 70 262s120 226 262 230C240 450 190 360 190 256S240 66 330 20z',
  'eye': 'M20 256C90 140 170 96 256 96s166 44 236 160C422 372 342 416 256 416S90 372 20 256zM256 150a106 106 0 1 0 .1 0z',
  'iris': 'M256 186a70 70 0 1 0 .1 0z',
  'tall': 'M256 20l110 236-110 236-110-236z',
  # The draenei's seal: a ring in four pieces about a leaf-shaped heart.
  'oval': 'M244 24C158 30 92 122 90 244h58c4-84 42-146 96-152zM268 24v68c54 6 92 68 96 152h58C420 122 354 30 268 24zM90 268c2 122 68 214 154 220v-68c-54-6-92-68-96-152zM364 268c-4 84-42 146-96 152v68c86-6 152-98 154-220z',
  'seed': 'M256 150c-30 32-44 68-44 106s14 74 44 106c30-32 44-68 44-106s-14-74-44-106z',
}
# What an emblem is made of: its shades from dark to light, how bright its shine, and how much it glows.
STUFF = {
  'gold': (('#3a1c04', '#a5660f', '#eeb52e', '#fff3b0'), .9, 0), 'silver': (('#20242e', '#737d8e', '#c4ccd6', '#ffffff'), .9, 0),
  'iron': (('#0c0d12', '#33363f', '#686e7a', '#c6ccd6'), .7, 0), 'copper': (('#2c0f06', '#8f4420', '#d98850', '#ffdcb4'), .8, 0),
  'bone': (('#4a3a28', '#b39a74', '#ecdfc0', '#fffdf0'), .25, 0), 'stone': (('#26221e', '#756a5c', '#b8ab98', '#ece2d0'), .15, 0),
  'wood': (('#200f06', '#5e3516', '#9a6230', '#d8a468'), .2, 0), 'red': (('#2c0404', '#8e1410', '#dc3424', '#ffa080'), .4, 0),
  'black': (('#030304', '#14131a', '#2c2a34', '#77788a'), .6, 0), 'teal': (('#04201e', '#0f6a62', '#35b8a4', '#c0fff0'), .4, 0),
  'green': (('#0a1c06', '#2c661c', '#6cb23c', '#dcf8a0'), .3, 0), 'violet': (('#1c0830', '#5e2a96', '#a868e0', '#f2dcff'), .5, 0),
  'blue': (('#061430', '#1d4c98', '#4c94e4', '#d4f0ff'), .5, 0), 'fur': (('#1c1008', '#5c3a1e', '#96683a', '#d8b080'), .1, 0),
  'fire': (('#a01c04', '#f0600c', '#ffb428', '#fff8c0'), .1, .75), 'ice': (('#1c5c96', '#62b4ec', '#baeaff', '#ffffff'), .6, .45),
  'arcane': (('#7c1cb0', '#d054f0', '#f6a8ff', '#ffffff'), .5, .7), 'fel': (('#0c5c34', '#26c47c', '#8cffb8', '#f4ffe8'), .5, .6),
  'light': (('#c08820', '#ffd860', '#fff4bc', '#ffffff'), .5, .8), 'sky': (('#0c5a78', '#24b4cc', '#90f4f0', '#ffffff'), .5, .6),
}
# faction: cloth, what trims it, then its emblem from the back: (shape, stuff, size, x, y, turned, mirrored); x and y from the middle, 100 to the edge.
def L(shape, stuff, size=100, x=0, y=0, turn=0, flip=False): return (shape, stuff, size, x, y, turn, flip)
def pair(shape, stuff, size, x=0, y=0, turn=0): return [L(shape, stuff, size, -x, y, -turn, True), L(shape, stuff, size, x, y, turn)]
CRESTS = {
  # The old world.
  'kingsreach': ('#1b3a9c', 'gold', [L('lorc/lion', 'gold', 136)]),
  'ironforge': ('#b4481a', 'gold', [L('disc', 'wood', 122), L('lorc/peaks', 'silver', 84, 0, 4), L('ring', 'gold', 136)]),
  'gnomeregan': ('#4a2f86', 'copper', [L('lorc/gear-hammer', 'copper', 142)]),
  'darnassus': ('#4c2c86', 'silver', [L('lorc/beech', 'silver', 104, 0, 18), L('crescent', 'silver', 140, 0, -6)]),
  'orgrimmar': ('#a01c12', 'iron', [*pair('lorc/battered-axe', 'iron', 122, 4, 2), L('delapouite/orc-head', 'bone', 84, 0, 4)]),
  'thunderbluff': ('#9c5a2a', 'bone', [L('disc', 'bone', 138), L('lorc/bull', 'wood', 98, 0, 4)]),
  'undercity': ('#38217a', 'silver', [L('lorc/cracked-mask', 'bone', 126)]),
  'silvermoon': ('#a81616', 'gold', [L('lorc/condor-emblem', 'gold', 138)]),
  'tranquillien': ('#44306e', 'gold', [L('sickle', 'silver', 134, 4), L('lorc/feather', 'gold', 104, 10, 2)]),
  'exodar': ('#5a2496', 'copper', [L('oval', 'copper', 142), L('seed', 'arcane', 142)]),
  'darkspear': ('#146058', 'copper', [L('delapouite/tribal-shield', 'bone', 138)]),
  'arathor': ('#c08a10', 'silver', [L('delapouite/dolmen', 'stone', 130, 0, 4)]),
  'stormpike': ('#8e1524', 'gold', [L('thin', 'silver', 144), L('lorc/crossed-axes', 'gold', 122)]),
  'wildhammer': ('#2c4e22', 'copper', [L('delapouite/griffin-symbol', 'gold', 134)]),
  'steamwheedle': ('#6a5418', 'gold', [L('lorc/cog', 'gold', 138), L('disc', 'iron', 96), L('delapouite/goblin-head', 'green', 96, 0, 2)]),
  'timbermaw': ('#4a5a22', 'bone', [*pair('lorc/feather', 'bone', 72, 32, -24, 20), L('sparker/bear-face', 'fur', 112, 0, 8), L('tall', 'arcane', 34, 0, -18)]),
  'wintersaber': ('#24565e', 'silver', [L('lorc/snowflake-2', 'ice', 146), L('delapouite/saber-toothed-cat-head', 'silver', 112, 0, 4)]),
  'thorium': ('#40241e', 'copper', [L('carl-olsen/flame', 'fire', 118, 0, -16), L('lorc/anvil', 'iron', 114, 0, 28)]),
  'argentdawn': ('#16283c', 'silver', [L('lorc/barbed-sun', 'silver', 140), L('delapouite/polar-star', 'silver', 118), L('disc', 'gold', 28)]),
  'cenarion': ('#1c5a3a', 'silver', [L('sickle', 'silver', 138, 2), L('lorc/linden-leaf', 'green', 96, 16, 4)]),
  'shendralar': ('#4e2478', 'gold', [L('delapouite/polar-star', 'arcane', 82, 0, -34), L('lorc/open-book', 'bone', 120, 0, 22)]),
  'hydraxian': ('#123c86', 'silver', [L('disc', 'ice', 60, 24, -34), L('lorc/big-wave', 'sky', 126, 0, 12)]),
  'zandalar': ('#1a5e48', 'gold', [*pair('lorc/feather', 'red', 76, 34, -34, 6), L('lorc/totem-mask', 'gold', 116, 0, 8)]),
  'nozdormu': ('#6a430e', 'gold', [L('lorc/batwing-emblem', 'copper', 150, 0, 0), L('lorc/sands-of-time', 'gold', 104, 0, 4)]),
  # Outland.
  'violeteye': ('#6c1a86', 'silver', [L('lorc/white-tower', 'silver', 134, 0, 2), L('eye', 'gold', 84, 0, 10), L('iris', 'arcane', 84, 0, 10)]),
  'honorhold': ('#34508e', 'gold', [*pair('lorc/broadsword', 'gold', 134), L('lorc/locked-fortress', 'silver', 98, 0, 2)]),
  'thrallmar': ('#26242a', 'red', [L('carl-olsen/flame', 'fire', 104, 0, -20), L('lorc/bull-horns', 'iron', 128, 0, 16)]),
  'expedition': ('#5e4316', 'copper', [L('lorc/laurels', 'green', 144), L('lorc/stag-head', 'bone', 106, 0, 0)]),
  'sporeggar': ('#273a7e', 'copper', [*pair('lorc/mushroom-gills', 'teal', 62, 42, 34, 14), L('lorc/spotted-mushroom', 'sky', 116, 0, -4)]),
  'lowercity': ('#7c1c3e', 'gold', [L('lorc/sunrise', 'gold', 132, 0, -12), L('delapouite/village', 'bone', 104, 0, 20)]),
  'consortium': ('#3c1656', 'silver', [L('thin', 'silver', 144), L('lorc/crystal-growth', 'arcane', 96, 0, -2)]),
  'maghar': ('#7e2018', 'bone', [L('lorc/desert-skull', 'bone', 134)]),
  'kurenai': ('#667036', 'violet', [L('lorc/linked-rings', 'violet', 128), L('tall', 'ice', 54)]),
  'ogrila': ('#23462e', 'copper', [L('lorc/crystal-growth', 'fel', 132, 0, -12), L('delapouite/ogre', 'copper', 92, 0, 20)]),
  'shatar': ('#5c2678', 'gold', [L('lorc/barbed-sun', 'gold', 142), L('lorc/crystal-cluster', 'light', 112)]),
  'keepers': ('#8e5410', 'gold', [L('thin', 'gold', 144), L('lorc/dragon-head', 'gold', 98, 4, 2)]),
  'scale': ('#76521a', 'gold', [L('lorc/ouroboros', 'gold', 144), L('lorc/sands-of-time', 'light', 66)]),
  'skyguard': ('#8a3a14', 'gold', [L('delapouite/manta-ray', 'teal', 128, 0, 10), L('lorc/winged-emblem', 'gold', 76, 0, -42)]),
  'netherwing': ('#1a3052', 'silver', [L('delapouite/spiked-dragon-head', 'violet', 134)]),
  'ashtongue': ('#1c3632', 'iron', [L('thin', 'iron', 144), L('lorc/cultist', 'sky', 112)]),
  'shatteredsun': ('#2a2630', 'gold', [L('lorc/winged-shield', 'silver', 144), L('lorc/sun', 'light', 70, 0, -4)]),
  # Northrend.
  'valiance': ('#1c4080', 'gold', [L('delapouite/caravel', 'gold', 134)]),
  'warsong': ('#74140f', 'iron', [L('lorc/battered-axe', 'silver', 134)]),
  'explorers': ('#5a3420', 'gold', [*pair('delapouite/war-pick', 'iron', 138), L('disc', 'wood', 82), L('lorc/compass', 'gold', 98)]),
  'wyrmrest': ('#8a1818', 'gold', [L('lorc/steelwing-emblem', 'gold', 150, 0, 4), L('lorc/white-tower', 'bone', 88, 0, -4)]),
  'kirintor': ('#5c2a94', 'gold', [L('delapouite/polar-star', 'gold', 148), L('disc', 'violet', 84), L('eye', 'silver', 104), L('iris', 'arcane', 104)]),
  'argentcrusade': ('#8c94a8', 'gold', [L('lorc/barbed-sun', 'gold', 142), L('delapouite/polar-star', 'silver', 132), L('disc', 'light', 28)]),
  'oracles': ('#225a56', 'gold', [L('lorc/frog', 'green', 122, 0, 12), L('disc', 'light', 42, 0, -46)]),
  'hodir': ('#24507a', 'silver', [L('lorc/snowflake-2', 'ice', 144), L('lorc/horned-helm', 'silver', 98)]),
  'ebonblade': ('#1e1c30', 'silver', [*pair('lorc/rune-sword', 'ice', 134), L('lorc/crowned-skull', 'bone', 90)]),
  'ashenverdict': ('#262e46', 'silver', [*pair('lorc/broadsword', 'silver', 138), L('delapouite/polar-star', 'ice', 92)]),
  'defilers': ('#56661a', 'bone', [L('lorc/crossed-bones', 'bone', 138), L('lorc/chewed-skull', 'fel', 88)]),
  'frostwolf': ('#1f529c', 'silver', [L('lorc/snowflake-1', 'ice', 142), L('lorc/wolf-head', 'silver', 118, 2, 0)]),
}


def glyph(repo, shape):
    if shape in OWN: return OWN[shape]
    svg = open(os.path.join(repo, shape + '.svg')).read()
    return ' '.join(d for d in re.findall(r'<path[^>]*\sd="([^"]+)"', svg) if d != 'M0 0h512v512H0z')


def mask(d, size, x, y, turn, flip):
    """The shape where it goes on the banner, 0 to 1."""
    k = size / 512; f = -1 if flip else 1
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 230"><g transform="translate({100 + x} {112 + y}) rotate({turn}) scale({k * f} {k}) translate(-256 -256)"><path fill-rule="nonzero" d="{d}"/></g></svg>'
    return np.asarray(Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg, width=w, height=h)))).convert('RGBA'), np.float32)[..., 3] / 255


def over(img, col, a): return img * (1 - a[..., None]) + col * a[..., None]
def soft(a, r): return ndi.gaussian_filter(a, r * UP)


def lit(hgt):
    """How each part of a raised surface takes the light (from the upper left), and its shine."""
    gy, gx = np.gradient(hgt); n = np.sqrt(gx * gx + gy * gy + 1)
    d = (gx * .52 + gy * .62 + .59) / n  # (y down: what slopes up to the lower right faces the light)
    return d, np.clip(d, 0, 1) ** 16


def raised(m, stuff, seed, deep=5.0):
    """A shape in relief: rounded at its edges, worn on its face."""
    (cs, shine, glow) = STUFF[stuff]
    dist = ndi.distance_transform_edt(m > .5) / UP
    hgt = np.sqrt(np.clip(1 - (1 - np.clip(dist / deep, 0, 1)) ** 2, 0, 1)) * deep * UP * .85
    grain = fbm(PX / 9, PY / 9, seed, 4) - .5
    d, s = lit(soft(hgt, .5) + grain * 2.2)
    ys = PY[m > .5]; top, foot = (ys.min(), ys.max()) if len(ys) else (0, 230); up = (PY - top) / max(20, foot - top) + (PX - 100) / 400
    sheen = .26 - .5 * up + shine * .16 * np.exp(-((up - .36) / .07) ** 2)  # (brighter above, and a gleam across what's polished)
    t = np.clip(.02 + d * .84 + grain * .22 + sheen, 0, 1)
    if glow: t = np.clip(t * (1 - glow * .5) + glow * .5 * np.clip(.35 + dist / 9, 0, 1), 0, 1)
    c = ramp(t, *zip((0, .34, .68, 1), cs))
    return c + (s * shine * .55)[..., None] * rgb(cs[3])


def banner(cloth, trim, seed):
    """The banner on its rod: folds, weave, a paler middle, an edge of metal thread."""
    foot = 206 - np.abs(PX - 100) * .42 + 1.5 * np.sin(PX / 9)
    inside = np.minimum(np.minimum(PX - 20, 180 - PX), np.minimum(PY - 16, (foot - PY) * .92))
    a = smooth(-.5, .5, inside)
    sway = PX + 5 * np.sin(PY / 46 + seed)
    folds = .5 + .5 * np.sin(sway / 11.5 + 1.2 * noise(PX / 60, PY / 90, seed)); deep = smooth(30, 200, PY)
    hgt = folds * (4 + 5 * deep) + (fbm(PX / 26, PY / 40, seed + 3, 3) - .5) * 7
    d, _ = lit(hgt * UP * .8)
    base = rgb(cloth); mid = np.exp(-((PX - 100) ** 2 + (PY - 100) ** 2) / 4600)
    lum = (.42 + .95 * (d - .2)) * (.72 + .7 * mid) * (1.05 - .3 * smooth(110, 210, PY)) * (1 - .55 * np.exp(-np.clip(PY - 16, 0, 99) / 9))
    weave = 1 + .07 * np.sin(PX * 2.1) * np.sin(PY * 2.1) + .16 * (fbm(PX / 5, PY / 5, seed + 9, 3) - .5)
    img = base * (lum * weave * 1.5)[..., None] + .02 * mid[..., None]
    band = smooth(3.2, 4.2, inside) * (1 - smooth(9.2, 10.2, inside)); line = smooth(12.6, 13.2, inside) * (1 - smooth(14.2, 14.8, inside))
    metal = raised(band, trim, seed, 3) * (.72 + .5 * d)[..., None]
    img = over(img, img * .25, soft(band, 2) * .75); img = over(img, metal, band); img = over(img, metal, line * .7)
    return img, a


def paint(repo, name):
    cloth, trim, layers = CRESTS[name]; seed = sum(map(ord, name)) % 50
    img, a = banner(cloth, trim, seed); emblem = np.zeros((h, w), np.float32)
    for i, (shape, stuff, size, x, y, turn, flip) in enumerate(layers):
        m = mask(glyph(repo, shape), size, x, y, turn, flip); glow = STUFF[stuff][2]
        shade = ndi.shift(soft(m, 3.2), (3.4 * UP, 2.4 * UP), order=1)
        img = img * (1 - .72 * np.clip(shade, 0, 1))[..., None]
        edge = np.clip(soft(ndi.grey_dilation(m, size=(UP * 3 + 1,) * 2), .5), 0, 1)
        if glow: img = img + (soft(m, 9) * .55 * glow + soft(m, 3) * .4 * glow)[..., None] * rgb(STUFF[stuff][0][1])
        img = over(img, rgb(STUFF[stuff][0][0]) * .22, edge * (1 - .55 * glow)); img = over(img, raised(m, stuff, seed + 7 * i), m)
        emblem = np.maximum(emblem, m)
    # Its rod, with a knob at each end, and the dark edge round it all.
    rod = np.maximum(smooth(-.5, .5, np.minimum(6 - np.abs(PY - 14), 88 - np.abs(PX - 100))), smooth(-.5, .5, 9 - np.minimum(np.hypot(PX - 13, PY - 14), np.hypot(PX - 187, PY - 14))))
    img = img * (1 - .6 * np.clip(ndi.shift(soft(rod, 2.5), (5 * UP, 0), order=1), 0, 1))[..., None]
    a = np.maximum(a, rod); img = over(img, rgb('#0a0806'), np.clip(soft(ndi.grey_dilation(rod, size=(UP * 2 + 1,) * 2), .4), 0, 1)); img = over(img, raised(rod, trim, seed + 5, 6), rod)
    out = np.clip(soft(ndi.grey_dilation(a, size=(UP * 4 + 1,) * 2), .5), 0, 1); img = over(np.broadcast_to(rgb('#070608'), img.shape), img, a)
    rgba = np.dstack([np.clip(img, 0, 1) ** (1 / 2.2), out]); rgba[..., :3] *= out[..., None]
    small = rgba.reshape(H, UP, W, UP, 4).mean((1, 3)); small[..., :3] /= np.maximum(small[..., 3:], 1e-4)
    return Image.fromarray((np.clip(small, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    repo, names = sys.argv[1], sys.argv[2:] or list(CRESTS); to = os.environ.get('OUT', 'public/crests'); os.makedirs(to, exist_ok=True)
    for n in names: paint(repo, n).save(f'{to}/{n}.webp', quality=86, method=6)
    print('by', ', '.join(sorted({l[0].split('/')[0] for c in CRESTS.values() for l in c[2] if '/' in l[0]})))
