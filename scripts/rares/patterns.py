"""Coats that one colour a part can't give: painted by where each speck lies on the body (scripts/atlas.mjs <mob>@), after
coat() in coats.py. y is up, z before it. Each rare's colours are read off its own large picture."""
import json
import math
import numpy as np


def rgb(c):
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return a * (1 - t[:, None]) + b * t[:, None]


def grain(p, size, seed=0):
    q = p / size
    i = np.floor(q).astype(int)
    f = q - i
    f = f * f * (3 - 2 * f)
    out = 0
    for c in range(8):
        o = np.array([c & 1, c >> 1 & 1, c >> 2 & 1])
        k = i + o
        r = np.sin(k[:, 0] * 127.1 + k[:, 1] * 311.7 + k[:, 2] * 74.7 + seed * 19.3) * 43758.5453
        out = out + (r - np.floor(r)) * np.prod(np.where(o, f, 1 - f), -1)
    return out


def blots(p, step, seed=0):
    """How far each point is from the nearest of a loose crowd of dots, in steps, and that dot's own number (0..1)."""
    cell = np.floor(p / step).astype(int)
    near, which = np.full(len(p), 9.), np.zeros(len(p))
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                k = cell + (dx, dy, dz)
                r = np.stack([np.modf(np.abs(np.sin(k @ np.array(v) + seed)) * 43758.5453)[0] for v in ((127.1, 311.7, 74.7), (269.5, 183.3, 246.1), (113.5, 271.9, 124.6))], -1)
                d = np.linalg.norm((k + .2 + .6 * r) * step - p, axis=-1) / step
                which = np.where(d < near, r[:, 0], which)
                near = np.minimum(near, d)
    return near, which


def side(p):
    return np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], -1)


def lit(v, m):
    """What the old paint had of light and shade there, about 1."""
    return np.clip(v / max(np.quantile(v[m], .6) if m.any() else 1, .05), .5, 1.2)


# ---- The big cats ----
def cat(kind):
    def fn(P, N, C, v, s, h, B):
        head = np.isin(B, ['Head']) | np.char.startswith(B, 'Ear')
        keep = (head & (((v < .22) & (P[:, 1] < 1.0)) | ((s > .45) & ((h < 20) | (h > 330))))) | (~head & (P[:, 1] < .12) & (v < .25)) | (head & (P[:, 1] < .75) & (v < .5))
        up = ss(-.5, .7, N[:, 1])
        if kind == 'loque':       # cream, ringed all over in dark brown, his brow and cheeks alight
            out = mix(rgb('9c8c70'), rgb('d0c4a4'), up)
            d, k = blots(P + .05 * np.stack([grain(P, .08, e) - .5 for e in (1, 2, 3)], -1) * 2, .165, 3)
            ring = ss(.5, .44, d) * ss(.2, .28, d) * (np.sin(np.arctan2(P[:, 1] * 7, P[:, 2] * 7) * 3 + k * 20) > -.55) + ss(.16, .1, d) * (k > .6)
            out = mix(out, rgb('3c3024'), np.clip(ring, 0, 1) * np.where(head, .5, .9) * ss(.05, .3, P[:, 1]))
            x = np.abs(P[:, 0])
            z = P[:, 2]
            glow = head & (N[:, 1] > .1) & ((np.abs(x - .1 - .35 * np.abs(z - 2.1)) < .022) | (np.abs(x - .24 + .3 * (z - 2.0)) < .018)) & (z > 1.85) & (z < 2.4)
            out[glow] = rgb('5cf0ff')
        else:                     # Duskstalker: near black above, thick with white flecks; lilac-grey head, legs and belly
            low = np.clip(ss(.85, .55, P[:, 1]) + ss(-.1, -.7, N[:, 1]) + head * .8, 0, 1)
            out = mix(np.broadcast_to(rgb('26263a'), C.shape), rgb('8c86a4'), low)
            d, k = blots(P, .105, 5)
            out = mix(out, rgb('d8d8e8'), ss(.36, .26, d) * (1 - low) * .95)
            out = mix(out, rgb('e0dcec'), (head & (np.abs(P[:, 0]) < .05) & (N[:, 1] > .2)) * .7)
            out = out * (.8 + .3 * up)[:, None]
        return np.where(keep[:, None], C, out)
    return fn


def leopard(P, N, C, v, s, h, B):
    """The snow leopards' (campcoats): dark ovals thick on the back and head, wider apart down the flanks, none on belly, throat or paws."""
    head = np.isin(B, ['Head']) | np.char.startswith(B, 'Ear')
    tail = np.char.startswith(B, 'Tail')
    keep = (head & (((v < .22) & (P[:, 1] < 1.0)) | ((s > .45) & ((h < 20) | (h > 330))))) | (~head & (P[:, 1] < .12) & (v < .25)) | (head & (P[:, 1] < .75) & (v < .5))
    keep &= ~head | (P[:, 2] > P[head, 2].max() - .42)     # (not the tiger's bars on the cheeks)
    y, up = P[:, 1], ss(-.5, .7, N[:, 1])
    out = rgb('b4b8b0') * (1 - up[:, None]) + rgb('cccfc6') * up[:, None]
    white = np.clip(ss(.42, .2, y) + ss(-.25, -.75, N[:, 1]) * (~tail) + (head & (P[:, 1] < .98)) * ss(.95, .8, y) * .9 + (np.char.startswith(B, 'Neck') & (N[:, 1] < -.1)) * .8, 0, 1)
    out = mix(out, np.broadcast_to(rgb('f4f6f4'), C.shape), white)
    ink, warp = rgb('38504c'), np.stack([grain(P, .1, e) - .5 for e in (1, 2, 3)], -1) * .05
    long = P * np.array([1, 1, .72]) + warp                    # (drawn out along the body)
    big, k = blots(long, .165, 3)
    small, _ = blots(long, .11, 8)
    fine, _ = blots(P * np.array([1, 1, .8]) + warp * .5, .075, 4)
    back = (y + .12 * (grain(P, .13, 6) - .5) > 1.2) & (N[:, 1] > .25)
    spots = np.where(head, ss(.5, .38, fine), np.where(tail, ss(.56, .44, small), np.where(back, ss(.52, .4, small), ss(.37 + .1 * k, .24 + .1 * k, big))))
    out = mix(out, np.broadcast_to(ink, C.shape), spots * (1 - white) * .92)
    x, z = np.abs(P[:, 0]), P[:, 2]
    if head.any():                                             # (dark round the eyes and back over the cheeks)
        e = head & keep & (y > .8) & (v < .3)
        if e.any():
            c = np.array([x[e].mean(), y[e].mean(), z[e].mean()])
            d = np.linalg.norm((np.stack([x, y, z], -1) - c) / (.1, .07, .2), axis=-1)
            out = mix(out, np.broadcast_to(ink, C.shape), head * ss(1.1, .5, d) * .75)
    claws = ~head & keep
    out = out * (.9 + .12 * up)[:, None]
    return np.where(claws[:, None], C * np.array([.8, 1.05, 1.15]), np.where(keep[:, None], C, out))


# ---- Ravagers ----
def ravager(shell, brow, belly, flank, blade, tip, spine):
    def fn(P, N, C, v, s, h, B):
        shell_, brow_, belly_, flank_, blade_, tip_, spine_ = map(rgb, (shell, brow, belly, flank, blade, tip, spine))
        q = side(P)
        x, y, z = q.T
        n = grain(q, .11, 2)
        out = mix(np.broadcast_to(shell_, C.shape), shell_ * 1.35, n)
        trunk = np.isin(B, ['chest', 'neck', 'hips'])
        front = trunk & (N[:, 2] > .2) & (x < .34) & (z > -.25)
        # The flank between back and belly: a bright ragged band edged in black, spotted.
        band = trunk & (np.abs(N[:, 2] - .05 - .5 * (n - .5)) < .42) & ~front
        out[band] = mix(np.broadcast_to(flank_, C.shape), flank_ * .22, ss(.32, .24, blots(q, .13, 1)[0]))[band]
        edge = trunk & (np.abs(np.abs(N[:, 2] - .05 - .5 * (n - .5)) - .42) < .09)
        out[edge] = shell_ * .3
        rib = (y / .13) % 1
        out[front] = (belly_ * (.45 + .95 * np.sin(rib * math.pi) ** .6)[:, None])[front]
        # Head and brow lighter, the plate at the hips the same.
        crown = np.isin(B, ['head', 'jaw']) & (y < 2.62)
        out[crown] = mix(np.broadcast_to(shell_, C.shape), brow_, ss(.35, .6, n + .35 * N[:, 1] + .3 * (z > .3)))[crown]
        skirt = (B == 'hips') & (N[:, 2] > .1) & (y < 1.12)
        out[skirt] = mix(np.broadcast_to(brow_, C.shape), brow_ * .5, ss(.2, .8, np.abs(np.sin(x * 16 + y * 9))))[skirt]
        # The blades: bright from the knee, dark to the point, a pale ridge down each.
        legs = np.isin(B, ['f3.L', 'f3.R', 'b3.L', 'b3.R', 'a3.L', 'a3.R'])
        down = np.where(np.char.startswith(B, 'a'), ss(1.9, .5, y), ss(1.2, .25, y))
        out[legs] = (mix(np.broadcast_to(blade_, C.shape), tip_, np.clip(down + .5 * (grain(q * (4, 1, 4), .14, 6) - .5), 0, 1)) * np.where(np.abs(N[:, 0]) > .75, 1.25, .85)[:, None])[legs]
        # Spines and horns by the light and dark of the old paint: root to point.
        thorn = (trunk & (z < -.42 + .06 * y)) | (np.isin(B, ['head']) & (y > 2.6)) | (B == 'tail') | (trunk & (x > .44))
        out[thorn] = mix(np.broadcast_to(shell_ * .8, C.shape), spine_, ss(.0, .5, 1 - v))[thorn]
        eye = (v > .75) & (s < .35)
        return np.where(eye[:, None], C, out * lit(v, ~eye)[:, None] ** .5)
    return fn


# ---- Warp stalkers ----
def stalker(hide, fin, patch, eye):
    def fn(P, N, C, v, s, h, B):
        q = side(P)
        x, y, z = q.T
        teeth = (v > .6) & (s < .3)
        mouth = (h > 280) & (h < 350) & (s > .2) & (B == 'Head')
        spine = (y > 1.45) & ~np.isin(B, ['Head', 'Neck3'])
        n = grain(q, .09, 4)
        out = mix(np.broadcast_to(rgb(hide) * .6, C.shape), rgb(hide) * 1.25, ss(.2, .8, n * .6 + .4 * ss(-.4, .8, N[:, 1])))
        out = out * (1 - .35 * ((np.abs(np.sin(y * 24 + 3 * n)) < .22) & np.isin(B, ['Neck1', 'Neck2', 'Neck3', 'Head'])))[:, None]
        # Jagged bands round the shoulders, haunches and forelegs, and along the ridge.
        limb = np.char.find(B, 'Leg') >= 0
        w = grain(q, .16, 7)
        zig = np.abs(((y * 2.1 + z * .8 + .38 * w + .07 * np.sin(z * 40)) % .62) - .31)
        band = (limb & (y > .3) & (zig < .085) & (np.abs(N[:, 0]) > .15)) | (~limb & (y > 1.12) & (y < 1.5) & (np.char.find(B, 'Tor') + np.char.find(B, 'Back') > -2) & (zig < .1))
        rim = (limb & (y > .3) & (np.abs(zig - .1) < .018) & (np.abs(N[:, 0]) > .15))
        out[rim] *= .45
        out[band] = (rgb(patch) * (.75 + .5 * n)[:, None])[band]
        out[spine] = mix(np.broadcast_to(rgb(hide) * .8, C.shape), rgb(fin), ss(1.4, 1.9, y))[spine]
        tail = np.char.startswith(B, 'Tail')
        out = np.where(tail[:, None], mix(out, rgb(fin) * .8, ss(-1.6, -3, z)), out)
        paw = limb & (y < .22)
        out = np.where(paw[:, None], mix(out, rgb(fin) * .55, ss(.22, .05, y)), out)
        orb = (B == 'Head') & (v > .8) & (s < .2) & (y > 1.75) & (x > .3)
        out = np.where((teeth | mouth)[:, None], C, out)
        out[orb] = rgb(eye)
        return out
    return fn


# ---- Drakes ----
def drake(hide, belly, root, wing, band, club, bolts=None):
    def fn(P, N, C, v, s, h, B):
        q = side(P)
        x, y, z = q.T
        fingers = np.char.startswith(B, 'finger') | np.char.startswith(B, 'wing')
        web = fingers & (((h >= 16) & (h <= 48) & (s > .12) & (v > .4)) | ((s < .3) & (v > .5)))
        n = grain(q, .1, 3)
        l = np.clip(v / .55, .45, 1.2)
        out = mix(np.broadcast_to(rgb(hide) * .7, C.shape), rgb(hide) * 1.2, n) * l[:, None]
        trunk = np.isin(B, ['hips', 'chest', 'neck_0', 'neck_1', 'neck_2', 'neck_3', 'tail_0', 'tail_1', 'jaw'])
        under = trunk & (N[:, 2] * .8 - N[:, 1] * .75 > .35) & (x < .3)
        out = np.where(under[:, None], rgb(belly) * (.62 + .42 * np.sin(((y - z * .5) / .12 % 1) * math.pi))[:, None], out)
        # Bands round the wing's arm, the shins and forearms.
        arm = np.isin(B, ['wing1.L', 'wing1.R', 'upperarm.L', 'upperarm.R']) & ~web
        stripe = np.isin(B, ['wing1.L', 'wing1.R']) & ~web & (np.sin((y + x * .4) * 34) > .25)
        out = np.where(stripe[:, None], rgb(band) * l[:, None], out)
        claw = np.isin(B, ['hand.L', 'hand.R', 'fingers.L', 'fingers.R', 'foot.L', 'foot.R', 'toe.L', 'toe.R']) & (v > .15)
        out = np.where(claw[:, None], mix(out, rgb(club) * (.55 + .5 * (np.sin(y * 45) > 0))[:, None], np.full(len(v), .6)), out)
        end = np.isin(B, ['tail_5', 'tail_4']) & (z < -1.9)
        out = np.where(end[:, None], rgb(club) * (.45 + .75 * n)[:, None] * l[:, None], out)
        horn = (B == 'head') & (y > 2.95)
        out = np.where(horn[:, None], rgb(club) * l[:, None], out)
        far = ss(.9, 3.0, x + .3 * (grain(q, .3, 8) - .5))
        out = np.where(web[:, None], mix(np.broadcast_to(rgb(root), C.shape), rgb(wing), far) * (np.clip(l, .7, 1.1) * (.86 + .28 * grain(q * (1, 3, 3), .2, 9)))[:, None], out)
        if bolts:
            a = grain(q, .33, 11) + .25 * grain(q, .1, 12)
            out = np.where((np.abs(a - .62) < .013)[:, None], rgb(bolts), out)
        eye = (B == 'head') & (v > .7) & (s > .4)
        return np.where(eye[:, None], C, out)
    return fn


# ---- Wind serpents ----
def serpent(back, belly, lead, web, crest, tips=None):
    def fn(P, N, C, v, s, h, B):
        q = side(P)
        x, y, z = q.T
        w = np.char.startswith(B, 'wing')
        n = grain(q, .05, 2)
        front = ((h >= 35) & (h <= 77) & (s > .2) & ~w & ~np.isin(B, ['head', 'jaw'])) 
        out = rgb(back) * (.6 + .5 * n + .25 * ss(.3, .8, np.abs(np.sin(y * 60 + 4 * x / .1))))[:, None]
        out = np.where(front[:, None], rgb(belly) * (.6 + .5 * np.sin((y / .07 % 1) * math.pi))[:, None], out)
        fall = np.clip((1.72 + .82 * x - y) / .62, 0, 1)
        feather = mix(np.broadcast_to(rgb(lead), C.shape), rgb(web), ss(.15, .55, fall + .2 * (n - .5)))
        if tips:
            feather = mix(feather, rgb(tips), ss(.75, .98, fall + .15 * (n - .5)))
        out = np.where(w[:, None], feather, out)
        plume = (B == 'head') & ((y > 2.6) | (z < .02))
        out = np.where(plume[:, None], mix(np.broadcast_to(rgb(back), C.shape), rgb(crest), ss(2.5, 2.68, y)), out)
        eye = (B == 'head') & (v > .8) & (s < .45)
        l = np.clip(v / .5, .5, 1.2)
        return np.where(eye[:, None], C, out * l[:, None])
    return fn


PATTERNS = {
    'leopard': ('tiger', leopard),
    'loquenahak': ('tiger', cat('loque')), 'duskstalker': ('tiger', cat('dusk')),
    #                                      shell     brow      belly     flank     blade     its tip   spines
    'deathstrike': ('ravager', ravager('3c1c68', '5c3098', '5c1828', 'b02c34', '6c2c84', '54101c', '5c2488')),
    'kalixx': ('ravager', ravager('1c4028', '58a058', '24584c', 'c04420', 'a8a848', '3c2410', 'd84418')),
    'needlefang': ('ravager', ravager('387c34', '90cc70', 'b07c30', '24382c', '8cc048', '2c3c14', '58903c')),
    'azelisk': ('ravager', ravager('90201c', 'c86830', '5c0c20', 'd85028', 'c43c1c', '601010', 'a83c1c')),
    'venomspine': ('ravager', ravager('2c5420', '48883c', '7c6420', '2c3c18', '4c7c28', '30260c', '3c6c28')),
    'strixthebarbed': ('ravager', ravager('38145c', '502078', '480c20', 'a82828', '7c1c38', '3c0c20', '5c1c68')),
    'karapax': ('ravager', ravager('441850', 'd89848', '50206c', 'b03848', 'e08c38', '501430', '64306c')),
    'spinecrawl': ('ravager', ravager('28401c', '446428', '585c20', '202c14', '4c6420', '241c0c', '345020')),
    'vorticus': ('warpstalker', stalker('40302c', '8c1c1c', '90981c', 'ff4830')),
    'zormus': ('warpstalker', stalker('2c2448', '3c3054', '8c9c20', 'ffe830')),
    'gezan': ('warpstalker', stalker('64441c', 'a03818', 'a09c24', 'ff4830')),
    #                                hide      belly     wing root its reach arm bands claws and club
    'snarlflare': ('drake', drake('201c18', 'd08c2c', 'e09c34', 'c45010', '2c2420', '584030')),
    'indigos': ('drake', drake('18505c', '9c968c', '806c58', 'b49c84', '987058', 'a08c64')),
    'narillasanz': ('drake', drake('982414', 'ccb890', 'ccb896', 'b8906c', 'c89c7c', 'c09c68')),
    'hematos': ('drake', drake('2c1614', 'c87020', '2c100c', 'b83410', 'a8281c', 'd08c34')),
    'teremusthedevourer': ('drake', drake('281814', 'a85420', '30100c', '942c10', '94241c', 'b87830')),
    'jade': ('drake', drake('24601c', 'a08444', '344c18', 'c07c28', '5c7c34', 'b89858')),
    'brimgore': ('drake', drake('341820', 'b87c40', '481810', '984018', 'a83c20', 'c08c50')),
    'occulusthecorrupted': ('drake', drake('20242c', '2c3440', '242c34', '3c4c58', '2c343c', '343c48', bolts='8cd4f0')),
    'azurous': ('drake', drake('1c4c84', 'b8948c', 'a88880', 'c0a094', 'b07464', 'b8a088')),
    #                                         back      belly     wing edge its web   crest     feather tips
    'chiaa': ('windserpent', serpent('946c18', '483c38', '64481c', 'c0901c', '4c3830', '2c2014')),
    'skyshadow': ('windserpent', serpent('34281c', '503c28', '702c1c', 'b89018', 'a85424', '3c2014')),
    'anith': ('windserpent', serpent('b83818', '504c5c', '504858', '8c6058', 'c86024', 'd87044')),
    'hayoc': ('windserpent', serpent('b8b09c', '7c8094', 'b4a8b8', 'b8a4c0', 'c0b8a0', '948098')),
    'quetzl': ('windserpent', serpent('302844', '483040', 'c04c3c', '1c5060', 'c84838', '143440')),
    'azzeretheskyblade': ('windserpent', serpent('9c2c18', '887870', 'a03018', '6c4830', 'a84c28', '3c2c24')),
    'yukiko': ('windserpent', serpent('4c7818', '5c8430', '24340c', '344814', '3c5414', '1c280c')),
    'sparkwing': ('windserpent', serpent('1c4878', '2c5c90', '1c4070', '34749c', '3c8cc4', '70a0b0')),
    'ionis': ('windserpent', serpent('444824', '5c5838', '7c2c10', 'a07044', 'a88444', 'b89060')),
    'arashethis': ('windserpent', serpent('8c7844', '988c60', '8c7c4c', 'a0b498', '94c0a8', 'b8c8b0')),
}


def patterned(im_rgb, src_hsv, name, folder):
    """The rare's coat (h, w, 3; 0..255) with its pattern laid over."""
    body, fn = PATTERNS[name]
    j = json.loads((folder / f'{body}.place.json').read_text())
    hh, ww = im_rgb.shape[:2]
    b = (folder / f'{body}.place.bin').read_bytes()
    n = j['w'] * j['h']
    at, bone = np.frombuffer(b[:n * 24], np.float32).reshape(j['h'], j['w'], 6), np.frombuffer(b[n * 24:], np.int16).reshape(j['h'], j['w'])
    assert (hh, ww) == (j['h'], j['w']), (name, im_rgb.shape, j['w'], j['h'])
    on = bone >= 0
    h, s, v = (x[on] for x in src_hsv)
    out = im_rgb.copy()
    out[on] = fn(at[on][:, :3].astype(float), at[on][:, 3:].astype(float), im_rgb[on], v, s, h, np.array(j['names'])[bone[on]])
    for _ in range(5):      # (run on past each piece's edge)
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            near = np.roll(on, d, (0, 1)) & ~on
            out[near] = np.roll(out, d, (0, 1))[near]
            on = on | near
    return out
